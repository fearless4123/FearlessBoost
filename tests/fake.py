"""In-memory Windows. Tests never read or change the computer they run on."""

import copy

from fearlessboost.core.system import SystemCallFailed, WriteBlocked


class FakeSystem:
    def __init__(self, admin=True, writable=True):
        self.admin, self.writable = admin, writable
        self.registry: dict[tuple[str, str], dict[str, tuple[str, object]]] = {}
        self.plans = {"381b4222-f694-41f0-9685-ff5bb260df2e": "Balanced",
                      "8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c": "High performance"}
        self.active = "381b4222-f694-41f0-9685-ff5bb260df2e"
        self.writes: list[tuple] = []
        self.fail_on: str | None = None  # name of a registry value whose write fails
        self.ignore: str | None = None  # name of a registry value Windows silently keeps

        self.packages: dict[str, bool] = {}
        self.nics: dict[str, dict[str, bool]] = {}
        self.defender = {"MAPSReporting": 2, "SubmitSamplesConsent": 1, "PUAProtection": 1, "DisableRealtimeMonitoring": 0}
        self.scheduled = {"Windows Defender Scheduled Scan": True, "Windows Defender Cleanup": True}
        self.edge_products = {"edge", "webview"}
        self.walls = {"Domain": True, "Private": True, "Public": True}
        self.nx, self.lasso = "OptIn", None
        self.tamper_protection, self.restore_points = False, True

    @classmethod
    def with_hardware(cls):
        """A Windows 11 computer with the devices and apps the reviewed settings look for."""
        from fearlessboost import reviewed
        system = cls()
        control = reviewed.CONTROL + "\\Class\\"
        for path, name, value in (
                (r"SOFTWARE\Microsoft\Windows NT\CurrentVersion", "CurrentBuildNumber", "26100"),
                (control + reviewed.NETWORK_CLASS + r"\0001", "ComponentId", r"PCI\VEN_8086"),
                (control + reviewed.NETWORK_CLASS + r"\0001", "*EEE", "1"),
                (control + reviewed.NETWORK_CLASS + r"\0002", "ComponentId", "ms_wan"),
                (control + reviewed.NETWORK_CLASS + r"\0002", "*EEE", "1"),
                (control + reviewed.DISPLAY_CLASS + r"\0000", "ProviderName", "NVIDIA"),
                (reviewed.ENUM + r"\PCI\VEN_10DE\1", "ClassGUID", reviewed.DISPLAY_CLASS),
                (r"SYSTEM\CurrentControlSet\Services\Tcpip\Parameters\Interfaces\{a}", "DhcpIPAddress", "192.0.2.5")):
            system.put("HKLM", path, name, "REG_SZ", value)
        device = reviewed.ENUM + r"\USB\VID_1\1\Device Parameters"
        system.put("HKLM", device, "EnhancedPowerManagementEnabled", "REG_DWORD", 1)
        system.put("HKLM", device, "SelectiveSuspendEnabled", "REG_BINARY", "01")
        system.packages = dict.fromkeys([*reviewed.APPS.values(), "Microsoft.XboxGamingOverlay",
                                         "Microsoft.DesktopAppInstaller", "Microsoft.WindowsStore",
                                         "Microsoft.VisualStudioCode", "Microsoft.ScreenSketch"], True)
        system.lasso = ("[ProcessDefaults]\r\nDefaultPriorities=other.exe,normal,cs2.exe,normal,*.exe,normal\r\n"
                        "DefaultAffinitiesEx=other.exe,0,0-3;6\r\n")
        system.nics = {"Ethernet": {"ms_tcpip": True, "ms_tcpip6": True, "ms_server": True}}
        return system

    def snapshot(self):
        return copy.deepcopy((self.registry, self.plans, self.active, self.nics, self.defender, self.scheduled,
                              self.walls, self.nx))

    def refresh(self):
        pass

    def _write(self, *what):
        if not self.writable:
            raise WriteBlocked("This session is read-only.")
        self.writes.append(what)

    def add_key(self, hive, path):
        parts = path.split("\\")
        for depth in range(1, len(parts) + 1):
            self.registry.setdefault((hive, "\\".join(parts[:depth]).lower()), {})

    def put(self, hive, path, name, kind, value):
        self.add_key(hive, path)
        self.registry[hive, path.lower()][name] = (kind, value)

    def reg_get(self, hive, path, name):
        return self.registry.get((hive, path.lower()), {}).get(name)

    def reg_key_exists(self, hive, path):
        return (hive, path.lower()) in self.registry

    def reg_subkeys(self, hive, path):
        prefix = path.lower() + "\\"
        return sorted(p[len(prefix):] for h, p in self.registry
                      if h == hive and p.startswith(prefix) and "\\" not in p[len(prefix):])

    def reg_values(self, hive, path):
        return {n: v for n, (_, v) in self.registry.get((hive, path.lower()), {}).items()}

    def reg_set(self, hive, path, name, kind, value):
        self._write("set", hive, path, name, value)
        if name == self.fail_on:
            raise PermissionError("Access is denied")
        if name != self.ignore:
            self.put(hive, path, name, kind, value)

    def reg_delete_value(self, hive, path, name):
        self._write("delete", hive, path, name)
        self.registry.get((hive, path.lower()), {}).pop(name, None)

    def reg_delete_empty_key(self, hive, path):
        self._write("delete_key", hive, path)
        if self.registry.get((hive, path.lower())) or self.reg_subkeys(hive, path):
            return False
        return self.registry.pop((hive, path.lower()), None) is not None

    def power_plans(self):
        return dict(self.plans)

    def power_active(self):
        return self.active

    def power_activate(self, guid):
        self._write("power", guid)
        if guid not in self.plans:
            raise SystemCallFailed("unknown plan")
        self.active = guid

    def power_duplicate(self, source, target, name):
        self._write("power_copy", target)
        self.plans[target] = name

    def power_set_ac(self, plan, group, setting, value):
        self._write("power_value", plan, setting, value)

    def power_delete(self, guid):
        self._write("power_delete", guid)
        del self.plans[guid]

    def apps(self):
        return dict(self.packages)

    def app_remove(self, name):
        self._write("app", name)
        del self.packages[name]

    def winget_available(self):
        return "Microsoft.DesktopAppInstaller" in self.packages

    def winget_install(self, package):
        self._write("winget", package)
        if package == "BitSum.ProcessLasso":
            self.put("HKLM", r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\ProcessLasso", "DisplayName",
                     "REG_SZ", "Process Lasso")
            return
        _, _, year, arch = package.split(".")
        self.put("HKLM", rf"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\{package}", "DisplayName", "REG_SZ",
                 f"Microsoft Visual C++ {year.rstrip('+')} Redistributable ({arch})")

    def edge_installer(self, product):
        return "setup.exe" if product in self.edge_products else ""

    def edge_uninstall(self, product):
        self._write(product)
        self.edge_products.remove(product)

    def lasso_path(self):
        return "prolasso.ini" if self.lasso is not None else ""

    def lasso_config(self):
        return self.lasso

    def lasso_save(self, text):
        self._write("lasso")
        self.lasso = text

    def firewall(self):
        return dict(self.walls)

    def firewall_set(self, profile, enabled):
        self._write("firewall", profile)
        self.walls[profile] = enabled

    def boot_nx(self):
        return self.nx

    def boot_nx_set(self, mode):
        self._write("nx", mode)
        self.nx = mode

    def bindings(self):
        return copy.deepcopy(self.nics)

    def binding_set(self, adapter, component, enabled):
        self._write("binding", adapter, component)
        self.nics[adapter][component] = enabled

    def defender_get(self, name):
        return self.defender[name]

    def defender_set(self, name, value):
        self._write("defender", name)
        if not self.tamper_protection:
            self.defender[name] = value

    def tasks(self, folder):
        return dict(self.scheduled)

    def task_set(self, folder, name, enabled):
        self._write("task", name)
        self.scheduled[name] = enabled

    def restore_point(self):
        if not self.restore_points:
            raise SystemCallFailed("System Protection is off")

    def is_admin(self):
        return self.admin

    def user_sid(self):
        return "S-1-5-21-1"
