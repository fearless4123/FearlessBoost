"""Steps beyond a single registry value: power plan, apps, network components, Defender, tasks."""

from __future__ import annotations

import re
from dataclasses import dataclass

from .model import State, Step

UNINSTALL = (r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall",
             r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall")


class _Switch(Step):
    """A target that is either on or off. Subclasses name the field and its two words."""

    field = "enabled"
    words = ("Enabled", "Disabled")

    def show(self, state: State) -> str:
        return self.words[0] if state[self.field] else self.words[1]


@dataclass(frozen=True)
class GamingPlanStep(Step):
    """A separate copy of Windows' Ultimate Performance plan. Existing plans are never edited."""

    source: str
    guid: str
    name: str
    ac_values: tuple[tuple[str, str, int], ...]
    accept: tuple[str, ...]

    kind = "power_plan"

    @property
    def desired(self) -> State:
        return {"guid": self.guid, "name": self.name, "existed": True}

    @property
    def target(self) -> dict:
        return {"setting": "active_plan"}

    def read(self, system) -> State:
        plans, guid = system.power_plans(), system.power_active()
        return {"guid": guid, "name": plans.get(guid, guid), "existed": self.guid in plans}

    def write(self, system, state: State) -> None:
        if state["guid"] == self.guid:
            if self.guid not in system.power_plans():
                system.power_duplicate(self.source, self.guid, self.name)
                for group, setting, value in self.ac_values:
                    system.power_set_ac(self.guid, group, setting, value)
            system.power_activate(self.guid)
            return
        system.power_activate(state["guid"])
        if not state["existed"] and self.guid in system.power_plans():
            system.power_delete(self.guid)

    def same(self, left: State, right: State) -> bool:
        return left["guid"] == right["guid"]

    def satisfied(self, state: State) -> bool:
        return state["guid"] == self.guid or state["name"] in self.accept

    def label(self) -> str:
        return "Active power plan"

    def show(self, state: State) -> str:
        return state["name"]


@dataclass(frozen=True)
class RemoveAppStep(_Switch):
    name: str

    kind, reversible = "app", False
    field, words = "installed", ("Installed", "Not installed")
    desired = {"installed": False}

    @property
    def target(self) -> dict:
        return {"app": self.name}

    def read(self, system) -> State:
        return {"installed": self.name in system.apps()}

    def write(self, system, state: State) -> None:
        system.app_remove(self.name)

    def label(self) -> str:
        return self.name


@dataclass(frozen=True)
class InstallStep(_Switch):
    """Install one fixed package from the winget source, which checks publisher hashes."""

    package: str
    display: str  # pattern of the name under "Installed apps"

    kind, reversible = "package", False
    field, words = "installed", ("Installed", "Not installed")
    desired = {"installed": True}

    @property
    def target(self) -> dict:
        return {"package": self.package}

    def read(self, system) -> State:
        names = (system.reg_get("HKLM", f"{root}\\{key}", "DisplayName")
                 for root in UNINSTALL for key in system.reg_subkeys("HKLM", root))
        return {"installed": any(re.search(self.display, str(found[1])) for found in names if found)}

    def write(self, system, state: State) -> None:
        system.winget_install(self.package)

    def label(self) -> str:
        return self.package


@dataclass(frozen=True)
class RemoveEdgeStep(_Switch):
    """Runs the product's own uninstaller."""

    product: str  # "edge" or "webview"

    kind, reversible = "edge", False
    field, words = "installed", ("Installed", "Not installed")
    desired = {"installed": False}

    @property
    def target(self) -> dict:
        return {"app": self.product}

    def read(self, system) -> State:
        return {"installed": bool(system.edge_installer(self.product))}

    def write(self, system, state: State) -> None:
        system.edge_uninstall(self.product)

    def label(self) -> str:
        return {"edge": "Microsoft Edge", "webview": "Microsoft Edge WebView2 Runtime"}[self.product]


@dataclass(frozen=True)
class BindingStep(_Switch):
    adapter: str
    component: str

    kind = "network_component"
    desired = {"enabled": False}

    @property
    def target(self) -> dict:
        return {"adapter": self.adapter, "component": self.component}

    def read(self, system) -> State:
        return {"enabled": system.bindings()[self.adapter][self.component]}

    def write(self, system, state: State) -> None:
        system.binding_set(self.adapter, self.component, bool(state["enabled"]))

    def label(self) -> str:
        return f"{self.adapter} : {self.component}"


@dataclass(frozen=True)
class TaskStep(_Switch):
    folder: str
    name: str

    kind = "scheduled_task"
    desired = {"enabled": False}

    @property
    def target(self) -> dict:
        return {"folder": self.folder, "task": self.name}

    def read(self, system) -> State:
        return {"enabled": system.tasks(self.folder)[self.name]}

    def write(self, system, state: State) -> None:
        system.task_set(self.folder, self.name, bool(state["enabled"]))

    def label(self) -> str:
        return self.folder + self.name


@dataclass(frozen=True)
class DefenderStep(Step):
    """A preference changed with Set-MpPreference. Tamper Protection may refuse it, and that is final."""

    name: str
    value: int

    kind = "defender"

    @property
    def desired(self) -> State:
        return {"value": self.value}

    @property
    def target(self) -> dict:
        return {"preference": self.name}

    def read(self, system) -> State:
        return {"value": system.defender_get(self.name)}

    def write(self, system, state: State) -> None:
        system.defender_set(self.name, state["value"])

    def label(self) -> str:
        return f"Microsoft Defender : {self.name}"

    def show(self, state: State) -> str:
        return str(state["value"])


@dataclass(frozen=True)
class FirewallStep(_Switch):
    profile: str

    kind = "firewall"
    desired = {"enabled": False}

    @property
    def target(self) -> dict:
        return {"profile": self.profile}

    def read(self, system) -> State:
        return {"enabled": system.firewall()[self.profile]}

    def write(self, system, state: State) -> None:
        system.firewall_set(self.profile, bool(state["enabled"]))

    def label(self) -> str:
        return f"Windows Firewall : {self.profile}"


@dataclass(frozen=True)
class BootNxStep(Step):
    kind = "boot"
    desired = {"value": "AlwaysOff"}

    @property
    def target(self) -> dict:
        return {"option": "nx"}

    def read(self, system) -> State:
        return {"value": system.boot_nx()}

    def write(self, system, state: State) -> None:
        system.boot_nx_set(state["value"])

    def label(self) -> str:
        return "Boot option : nx"

    def show(self, state: State) -> str:
        return state["value"] or "not set"
