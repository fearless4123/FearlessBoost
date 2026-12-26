"""The only module that writes to Windows.

Everything above this layer works against the methods of ``WindowsSystem``. Writes are
refused unless the instance was created with ``allow_writes=True``, which only happens
after the user approved a plan. Tests replace the whole class with an in-memory fake.
"""

from __future__ import annotations

import ctypes
import os
import re
import subprocess
import sys

try:
    import winreg
except ImportError:  # pragma: no cover - lets the pure logic be tested anywhere
    winreg = None

HIVES = ("HKCU", "HKLM")
REG_TYPES = ("REG_SZ", "REG_EXPAND_SZ", "REG_DWORD", "REG_QWORD", "REG_BINARY", "REG_MULTI_SZ")
GUID = re.compile(r"[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}")
CREATE_NO_WINDOW = 0x08000000


class WriteBlocked(RuntimeError):
    """A write was attempted on a read-only system object."""


class SystemCallFailed(RuntimeError):
    """A Windows tool reported a failure."""


def system32(name: str) -> str:
    """Absolute path of a System32 tool, so PATH can never decide what runs."""
    return os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32", name)


def run_tool(args: list[str], timeout: int = 60) -> str:
    """Run a fixed argument list without a shell and return its text output."""
    try:
        done = subprocess.run(
            args,
            capture_output=True,
            timeout=timeout,
            creationflags=CREATE_NO_WINDOW if sys.platform == "win32" else 0,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        raise SystemCallFailed(f"{os.path.basename(args[0])}: {error}") from error
    encoding = f"cp{ctypes.windll.kernel32.GetOEMCP()}" if sys.platform == "win32" else "utf-8"
    out = done.stdout.decode(encoding, "replace")
    if done.returncode != 0:
        detail = (done.stderr.decode(encoding, "replace") or out).strip()
        raise SystemCallFailed(f"{os.path.basename(args[0])} ({done.returncode}): {detail[:400]}")
    return out


class WindowsSystem:
    def __init__(self, allow_writes: bool = False):
        self._allow_writes = allow_writes

    def _need_write(self) -> None:
        if not self._allow_writes:
            raise WriteBlocked("This session is read-only.")

    # -- registry -----------------------------------------------------------------

    @staticmethod
    def _root(hive: str):
        return {"HKCU": winreg.HKEY_CURRENT_USER, "HKLM": winreg.HKEY_LOCAL_MACHINE}[hive]

    def _open(self, hive: str, path: str, access: int):
        return winreg.OpenKey(self._root(hive), path, 0, access | winreg.KEY_WOW64_64KEY)

    def reg_get(self, hive: str, path: str, name: str) -> tuple[str, object] | None:
        """Return (type, value), or None when the value does not exist."""
        try:
            with self._open(hive, path, winreg.KEY_READ) as key:
                value, kind = winreg.QueryValueEx(key, name)
        except FileNotFoundError:
            return None
        names = {getattr(winreg, t): t for t in REG_TYPES}
        if isinstance(value, bytes):
            value = value.hex()
        return names.get(kind, f"TYPE_{kind}"), value

    def reg_key_exists(self, hive: str, path: str) -> bool:
        try:
            with self._open(hive, path, winreg.KEY_READ):
                return True
        except OSError:
            return False

    def reg_subkeys(self, hive: str, path: str) -> list[str]:
        try:
            with self._open(hive, path, winreg.KEY_READ) as key:
                return [winreg.EnumKey(key, i) for i in range(winreg.QueryInfoKey(key)[0])]
        except OSError:
            return []

    def reg_values(self, hive: str, path: str) -> dict[str, object]:
        try:
            with self._open(hive, path, winreg.KEY_READ) as key:
                rows = [winreg.EnumValue(key, i) for i in range(winreg.QueryInfoKey(key)[1])]
        except OSError:
            return {}
        return {n: (v.hex() if isinstance(v, bytes) else v) for n, v, _ in rows}

    def reg_set(self, hive: str, path: str, name: str, kind: str, value: object) -> None:
        self._need_write()
        if kind not in REG_TYPES:
            raise ValueError(f"Unsupported registry type: {kind}")
        if kind == "REG_BINARY":
            value = bytes.fromhex(str(value))
        access = winreg.KEY_WRITE | winreg.KEY_WOW64_64KEY
        with winreg.CreateKeyEx(self._root(hive), path, 0, access) as key:
            winreg.SetValueEx(key, name, 0, getattr(winreg, kind), value)

    def reg_delete_value(self, hive: str, path: str, name: str) -> None:
        self._need_write()
        try:
            with self._open(hive, path, winreg.KEY_WRITE) as key:
                winreg.DeleteValue(key, name)
        except FileNotFoundError:
            pass

    def reg_delete_empty_key(self, hive: str, path: str) -> bool:
        """Delete a key only when it has no values and no subkeys."""
        self._need_write()
        try:
            with self._open(hive, path, winreg.KEY_READ) as key:
                if any(winreg.QueryInfoKey(key)[:2]):
                    return False
        except FileNotFoundError:
            return False
        winreg.DeleteKeyEx(self._root(hive), path, winreg.KEY_WOW64_64KEY, 0)
        return True

    # -- power plans --------------------------------------------------------------

    def power_plans(self) -> dict[str, str]:
        """Installed plans as {guid: name}."""
        plans = {}
        for line in run_tool([system32("powercfg.exe"), "/list"]).splitlines():
            match = GUID.search(line)
            if match:
                name = re.search(r"\((.*)\)", line)
                plans[match[0].lower()] = name[1] if name else match[0]
        return plans

    def power_active(self) -> str:
        match = GUID.search(run_tool([system32("powercfg.exe"), "/getactivescheme"]))
        if not match:
            raise SystemCallFailed("powercfg returned no active plan")
        return match[0].lower()

    def power_activate(self, guid: str) -> None:
        self._need_write()
        if not GUID.fullmatch(guid):
            raise ValueError("Invalid power plan identifier")
        run_tool([system32("powercfg.exe"), "/setactive", guid])

    # -- session ------------------------------------------------------------------

    def is_admin(self) -> bool:
        try:
            return bool(ctypes.windll.shell32.IsUserAnAdmin())
        except (AttributeError, OSError):
            return False

    def user_sid(self) -> str:
        match = re.search(r"S-1-[\d-]+", run_tool([system32("whoami.exe"), "/user", "/fo", "csv", "/nh"]))
        return match[0] if match else ""
