"""In-memory Windows. Tests never read or change the computer they run on."""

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

    def is_admin(self):
        return self.admin

    def user_sid(self):
        return "S-1-5-21-1"
