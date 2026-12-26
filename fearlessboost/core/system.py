"""The only module that writes to Windows.

Everything above this layer works against the methods of ``WindowsSystem``. Writes are
refused unless the instance was created with ``allow_writes=True``, which only happens
after the user approved a plan. Tests replace the whole class with an in-memory fake.
"""

from __future__ import annotations

import ctypes
import glob
import json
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


APP_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9.\-]{2,79}")
WINGET_ID = re.compile(r"[A-Za-z0-9]+(?:\.[A-Za-z0-9+]+)+")
DEFENDER_SETTINGS = ("MAPSReporting", "SubmitSamplesConsent", "PUAProtection", "DisableRealtimeMonitoring")


def run_tool(args: list[str], timeout: int = 60, env: dict | None = None, encoding: str = "") -> str:
    """Run a fixed argument list without a shell and return its text output."""
    try:
        done = subprocess.run(
            args,
            capture_output=True,
            timeout=timeout,
            env=env,
            creationflags=CREATE_NO_WINDOW if sys.platform == "win32" else 0,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        raise SystemCallFailed(f"{os.path.basename(args[0])}: {error}") from error
    encoding = encoding or f"cp{ctypes.windll.kernel32.GetOEMCP()}" if sys.platform == "win32" else "utf-8"
    out = done.stdout.decode(encoding, "replace")
    if done.returncode != 0:
        detail = (done.stderr.decode(encoding, "replace") or out).strip()
        raise SystemCallFailed(f"{os.path.basename(args[0])} ({done.returncode}): {detail[:400]}")
    return out


def powershell(script: str, timeout: int = 90, **values: str) -> str:
    """Run a fixed script. Values travel as environment variables, so they are never parsed as code."""
    env = {k: v for k, v in os.environ.items() if k.upper() != "PSMODULEPATH"}  # PowerShell 7 paths break 5.1
    env.update({f"FB_{name}": value for name, value in values.items()})
    setup = ("$ErrorActionPreference='Stop'; $ProgressPreference='SilentlyContinue'; "
             "[Console]::OutputEncoding=[Text.Encoding]::UTF8; ")
    program = system32(r"WindowsPowerShell\v1.0\powershell.exe")
    return run_tool([program, "-NoProfile", "-NonInteractive", "-Command", setup + script], timeout, env, "utf-8")


class WindowsSystem:
    def __init__(self, allow_writes: bool = False):
        self._allow_writes = allow_writes
        self._cache: dict[str, object] = {}

    def refresh(self) -> None:
        """Forget slow readings. Called before every plan and after every write that uses PowerShell."""
        self._cache = {}

    def _query(self, script: str):
        cache = self._cache
        if script not in cache:
            cache[script] = json.loads(powershell(script) or "null")
        return cache[script]

    def _change(self, script: str, timeout: int = 180, **values: str) -> None:
        self._need_write()
        try:
            powershell(script, timeout, **values)
        finally:
            self.refresh()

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

    def power_duplicate(self, source: str, target: str, name: str) -> None:
        self._need_write()
        if not (GUID.fullmatch(source) and GUID.fullmatch(target)):
            raise ValueError("Invalid power plan identifier")
        run_tool([system32("powercfg.exe"), "/duplicatescheme", source, target])
        run_tool([system32("powercfg.exe"), "/changename", target, name])

    def power_set_ac(self, plan: str, group: str, setting: str, value: int) -> None:
        self._need_write()
        if not all(GUID.fullmatch(g) for g in (plan, group, setting)):
            raise ValueError("Invalid power plan identifier")
        run_tool([system32("powercfg.exe"), "/setacvalueindex", plan, group, setting, str(int(value))])

    def power_delete(self, guid: str) -> None:
        self._need_write()
        if not GUID.fullmatch(guid):
            raise ValueError("Invalid power plan identifier")
        run_tool([system32("powercfg.exe"), "/delete", guid])

    # -- apps and components ------------------------------------------------------

    def apps(self) -> dict[str, bool]:
        """Store apps of this user as {package name: can be removed}."""
        rows = self._query("ConvertTo-Json -Compress @(Get-AppxPackage | Where-Object {-not $_.IsFramework} | "
                           "Select-Object Name, @{n='Free'; e={-not $_.NonRemovable}})")
        return {row["Name"]: row["Free"] for row in rows or []}

    def app_remove(self, name: str) -> None:
        if not APP_NAME.fullmatch(name):
            raise ValueError("Invalid app name")
        self._change("Get-AppxPackage -Name $env:FB_NAME | Remove-AppxPackage", NAME=name)

    def winget_available(self) -> bool:
        return "Microsoft.DesktopAppInstaller" in self.apps()

    def winget_install(self, package: str) -> None:
        if not WINGET_ID.fullmatch(package):
            raise ValueError("Invalid package identifier")
        # The copy in Program Files, not the alias in the user profile that any program could replace.
        self._change("$folder = (Get-AppxPackage Microsoft.DesktopAppInstaller).InstallLocation; "
                     "& (Join-Path $folder 'winget.exe') install --id $env:FB_ID --exact --source winget --silent "
                     "--accept-package-agreements --accept-source-agreements --disable-interactivity; "
                     "exit $LASTEXITCODE", timeout=900, ID=package)

    def edge_installer(self, product: str) -> str:
        """Setup program of the installed Edge or WebView2, or an empty string."""
        folder, program = {"edge": ("Edge", "msedge.exe"), "webview": ("EdgeWebView", "msedgewebview2.exe")}[product]
        root = os.path.join(os.environ.get("ProgramFiles(x86)", ""), "Microsoft", folder, "Application")
        for setup in reversed(glob.glob(os.path.join(glob.escape(root), "*", "Installer", "setup.exe"))):
            if os.path.isfile(os.path.join(os.path.dirname(os.path.dirname(setup)), program)) \
                    or os.path.isfile(os.path.join(root, program)):
                return setup
        return ""

    def edge_uninstall(self, product: str) -> None:
        self._need_write()
        extra = ["--msedgewebview"] if product == "webview" else []
        try:
            run_tool([self.edge_installer(product), "--uninstall", *extra, "--system-level", "--force-uninstall",
                      "--verbose-logging"], timeout=180)
        except SystemCallFailed:
            pass  # Setup also returns a non-zero code on success. The step verifies the result.

    def lasso_path(self) -> str:
        """Active configuration file of Process Lasso, or an empty string."""
        for variable, tail in (("ProgramData", r"ProcessLasso\config\prolasso.ini"),
                               ("APPDATA", r"ProcessLasso\prolasso.ini"),
                               ("APPDATA", r"ProcessLasso\config\prolasso.ini")):
            path = os.path.join(os.environ.get(variable, ""), tail)
            if os.path.isfile(path):
                return path
        return ""

    def lasso_config(self) -> str:
        with open(self.lasso_path(), "rb") as handle:
            raw = handle.read()
        return raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig")

    def lasso_save(self, text: str) -> None:
        self._need_write()
        running = run_tool([system32("tasklist.exe"), "/fi", "imagename eq ProcessLasso.exe", "/fo", "csv", "/nh"])
        if "processlasso.exe" in running.lower():
            # The open window would write its own copy over this change.
            raise SystemCallFailed("Process Lasso is open. Exit it from its tray icon and try again.")
        path = self.lasso_path()
        with open(path + ".tmp", "wb") as handle:
            handle.write(b"\xff\xfe" + text.encode("utf-16-le"))
        os.replace(path + ".tmp", path)

    # -- network, Defender preferences, scheduled tasks ----------------------------

    def bindings(self) -> dict[str, dict[str, bool]]:
        """Network components as {adapter: {component: enabled}}."""
        rows = self._query("ConvertTo-Json -Compress @(Get-NetAdapterBinding | Select-Object Name, ComponentID, "
                           "@{n='On'; e={[bool]$_.Enabled}})")
        found: dict[str, dict[str, bool]] = {}
        for row in rows or []:
            found.setdefault(row["Name"], {})[row["ComponentID"]] = row["On"]
        return found

    def binding_set(self, adapter: str, component: str, enabled: bool) -> None:
        if not re.fullmatch(r"[a-z0-9_]+", component) or adapter not in self.bindings():
            raise ValueError("Unknown network component")
        self._change("Get-NetAdapterBinding -ComponentID $env:FB_PART | Where-Object Name -eq $env:FB_NIC | "
                     "Set-NetAdapterBinding -Enabled ($env:FB_ON -eq '1')",
                     PART=component, NIC=adapter, ON="1" if enabled else "0")

    def defender_get(self, name: str) -> int:
        rows = self._query("Get-MpPreference | Select-Object MAPSReporting, SubmitSamplesConsent, PUAProtection, "
                           "DisableRealtimeMonitoring | ConvertTo-Json -Compress")
        return int(rows[name])

    def defender_set(self, name: str, value: int) -> None:
        if name not in DEFENDER_SETTINGS:
            raise ValueError("Unknown Defender preference")
        self._change("$change = @{$env:FB_NAME = [int]$env:FB_VALUE}; Set-MpPreference @change",
                     NAME=name, VALUE=str(int(value)))

    def firewall(self) -> dict[str, bool]:
        """Firewall profiles as {name: enabled}."""
        rows = self._query("ConvertTo-Json -Compress @(Get-NetFirewallProfile | Select-Object Name, "
                           "@{n='On'; e={[string]$_.Enabled -eq 'True'}})")
        return {row["Name"]: row["On"] for row in rows or []}

    def firewall_set(self, profile: str, enabled: bool) -> None:
        if profile not in ("Domain", "Private", "Public"):
            raise ValueError("Unknown firewall profile")
        self._change("Set-NetFirewallProfile -Name $env:FB_NAME -Enabled $env:FB_ON",
                     NAME=profile, ON="True" if enabled else "False")

    def boot_nx(self) -> str:
        """Data Execution Prevention mode of the running boot entry. Needs administrator rights."""
        found = re.search(r"(?m)^nx\s+(\w+)", run_tool([system32("bcdedit.exe"), "/enum", "{current}"]))
        return found[1] if found else ""

    def boot_nx_set(self, mode: str) -> None:
        self._need_write()
        if mode not in ("OptIn", "OptOut", "AlwaysOn", "AlwaysOff", ""):
            raise ValueError("Unknown mode")
        change = ["/set", "{current}", "nx", mode] if mode else ["/deletevalue", "{current}", "nx"]
        run_tool([system32("bcdedit.exe"), *change])

    def tasks(self, folder: str) -> dict[str, bool]:
        """Scheduled tasks of one folder as {name: enabled}."""
        if not re.fullmatch(r"\\[A-Za-z \\]+\\", folder):
            raise ValueError("Invalid task folder")
        rows = self._query(f"ConvertTo-Json -Compress @(Get-ScheduledTask -TaskPath '{folder}' | Select-Object "
                           "TaskName, @{n='On'; e={[bool]$_.Settings.Enabled}})")
        return {row["TaskName"]: row["On"] for row in rows or []}

    def task_set(self, folder: str, name: str, enabled: bool) -> None:
        if name not in self.tasks(folder):
            raise ValueError("Unknown scheduled task")
        verb = "Enable" if enabled else "Disable"
        self._change(f"{verb}-ScheduledTask -TaskPath $env:FB_FOLDER -TaskName $env:FB_NAME | Out-Null",
                     FOLDER=folder, NAME=name)

    def restore_point(self) -> None:
        """Create a restore point. Windows keeps at most one per day, so a recent one also counts."""
        self._change("Checkpoint-Computer -Description 'FearlessBoost' -RestorePointType MODIFY_SETTINGS "
                     "-WarningAction SilentlyContinue; $last = Get-ComputerRestorePoint | Select-Object -Last 1; "
                     "if (-not $last -or $last.ConvertToDateTime($last.CreationTime) -lt (Get-Date).AddDays(-1)) "
                     "{ throw 'Windows did not create a restore point.' }", timeout=300)

    # -- session ------------------------------------------------------------------

    def is_admin(self) -> bool:
        try:
            return bool(ctypes.windll.shell32.IsUserAnAdmin())
        except (AttributeError, OSError):
            return False

    def user_sid(self) -> str:
        match = re.search(r"S-1-[\d-]+", run_tool([system32("whoami.exe"), "/user", "/fo", "csv", "/nh"]))
        return match[0] if match else ""
