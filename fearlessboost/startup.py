"""Startup Manager: list what opens with Windows and switch entries the way Task Manager does.

Entries are never deleted. Windows keeps an "approved" flag next to each entry, and only
that flag changes.
"""

from __future__ import annotations

import os
import re
from dataclasses import dataclass
from pathlib import Path

from .core.model import Action, RegistryStep

ACTION_ID = "startup.entry"
RUN = r"Software\Microsoft\Windows\CurrentVersion\Run"
RUN32 = r"Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Run"
APPROVED = r"Software\Microsoft\Windows\CurrentVersion\Explorer\StartupApproved"
# source -> (hive, key that lists the entries, approval subkey)
SOURCES = {
    "user": ("HKCU", RUN, "Run"),
    "machine": ("HKLM", RUN, "Run"),
    "machine32": ("HKLM", RUN32, "Run32"),
    "user_folder": ("HKCU", None, "StartupFolder"),
    "machine_folder": ("HKLM", None, "StartupFolder"),
}


@dataclass(frozen=True)
class StartupItem:
    source: str
    name: str
    command: str
    publisher: str
    state: str  # Enabled, Disabled

    @property
    def requires_admin(self) -> bool:
        return SOURCES[self.source][0] == "HKLM"


def _folder(source: str) -> Path:
    base = os.environ.get("APPDATA" if source == "user_folder" else "ProgramData", "")
    return Path(base) / r"Microsoft\Windows\Start Menu\Programs\Startup"


def _names(system, source: str) -> dict[str, str]:
    hive, path, _ = SOURCES[source]
    if path:
        return {name: str(value) for name, value in system.reg_values(hive, path).items() if name}
    try:
        return {f.name: str(f) for f in _folder(source).iterdir() if f.is_file() and f.name != "desktop.ini"}
    except OSError:
        return {}


def executable(command: str) -> str:
    """Best-effort path of the program inside a startup command line."""
    command = os.path.expandvars(command.strip())
    match = re.match(r'"([^"]+)"', command) or re.match(r"(.+?\.exe)\b", command, re.IGNORECASE)
    return match[1] if match else command


def items(system, publisher=lambda path: "") -> list[StartupItem]:
    found = []
    for source, (hive, _, approved) in SOURCES.items():
        for name, command in _names(system, source).items():
            flag = system.reg_get(hive, f"{APPROVED}\\{approved}", name)
            # Even first byte (02, 06) means enabled, odd (03, 07) disabled. No flag: enabled.
            disabled = bool(flag and flag[0] == "REG_BINARY" and flag[1] and int(flag[1][:2], 16) & 1)
            found.append(StartupItem(source, name, command, publisher(executable(command)),
                                     "Disabled" if disabled else "Enabled"))
    return sorted(found, key=lambda item: item.name.lower())


def action(params: dict) -> Action | None:
    """Build the reviewed action for one entry, or None when the parameters are not valid."""
    source, name, enable = params.get("source"), params.get("name"), params.get("enable")
    if source not in SOURCES or not isinstance(name, str) or not name or not isinstance(enable, bool):
        return None
    hive, _, approved = SOURCES[source]

    def steps(system):
        if name not in _names(system, source):
            return []
        value = ("02" if enable else "03") + "00" * 11
        return [_ApprovalStep(hive, f"{APPROVED}\\{approved}", name, "REG_BINARY", value)]

    return Action(
        id=ACTION_ID,
        title=f"{'Enable' if enable else 'Disable'} startup entry: {name}",
        summary="Changes whether this app opens when you sign in. The app itself is not changed.",
        benefit="Shorter sign-in and less background activity." if not enable else "The app opens at sign-in.",
        risk="Features that rely on the app running in the background may not work until you open it.",
        category="Startup",
        steps=steps,
        requires_admin=hive == "HKLM",
        restart="sign-in",
        params={"source": source, "name": name, "enable": enable},
    )


class _ApprovalStep(RegistryStep):
    """Compares only whether the entry is enabled: the rest of the flag is a timestamp.

    Undoing "no flag" writes an explicit "enabled" flag, as Task Manager does. Deleting it is
    not reliable, because some Windows versions write the deleted flag back.
    """

    @staticmethod
    def enabled(state) -> bool:
        return not state["exists"] or not int(str(state["value"])[:2] or "0", 16) & 1

    def same(self, left, right):
        return self.enabled(left) == self.enabled(right)

    def write(self, system, state):
        super().write(system, state if state["exists"] else
                      {"exists": True, "type": "REG_BINARY", "value": "02" + "00" * 11})

    def show(self, state):
        return "Enabled" if self.enabled(state) else "Disabled"
