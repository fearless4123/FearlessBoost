"""Read-only inventory, live readings and process list, using documented Windows APIs.

A reading that Windows does not provide is returned as None. Nothing is estimated.
"""

from __future__ import annotations

import ctypes
import os
import shutil
import sys
from ctypes import wintypes
from dataclasses import dataclass

from .core.system import SystemCallFailed, run_tool, system32

DISPLAY_CLASS = r"SYSTEM\CurrentControlSet\Control\Class\{4d36e968-e325-11ce-bfc1-08002be10318}"


class _Memory(ctypes.Structure):
    _fields_ = [("length", wintypes.DWORD), ("load", wintypes.DWORD)] + [
        (name, ctypes.c_ulonglong)
        for name in ("total", "free", "page_total", "page_free", "virtual_total", "virtual_free", "extended")
    ]


class _ProcessEntry(ctypes.Structure):
    _fields_ = [("size", wintypes.DWORD), ("usage", wintypes.DWORD), ("pid", wintypes.DWORD),
                ("heap", ctypes.c_size_t), ("module", wintypes.DWORD), ("threads", wintypes.DWORD),
                ("parent", wintypes.DWORD), ("priority", wintypes.LONG), ("flags", wintypes.DWORD),
                ("name", wintypes.WCHAR * 260)]


class _Counters(ctypes.Structure):
    _fields_ = [("size", wintypes.DWORD), ("faults", wintypes.DWORD)] + [
        (name, ctypes.c_size_t)
        for name in ("peak", "working_set", "qpp", "qp", "qnpp", "qnp", "pagefile", "peak_pagefile")
    ]


@dataclass(frozen=True)
class Process:
    pid: int
    name: str
    path: str
    memory: int | None
    cpu_seconds: float | None


if sys.platform == "win32":
    _k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    _k32.OpenProcess.restype = wintypes.HANDLE
    _k32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    _k32.CloseHandle.argtypes = [wintypes.HANDLE]
    _k32.CreateToolhelp32Snapshot.restype = wintypes.HANDLE
    _k32.CreateToolhelp32Snapshot.argtypes = [wintypes.DWORD, wintypes.DWORD]
    _k32.Process32FirstW.argtypes = _k32.Process32NextW.argtypes = [
        wintypes.HANDLE, ctypes.POINTER(_ProcessEntry)]
    _k32.QueryFullProcessImageNameW.argtypes = [
        wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD)]
    _k32.K32GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.POINTER(_Counters), wintypes.DWORD]
    _k32.GetProcessTimes.argtypes = [wintypes.HANDLE] + [ctypes.POINTER(wintypes.FILETIME)] * 4


def _ticks(value: wintypes.FILETIME) -> int:
    return (value.dwHighDateTime << 32) | value.dwLowDateTime


class CpuLoad:
    """Load between two calls. The first call has nothing to compare with and returns None."""

    def __init__(self):
        self._last = None

    def read(self) -> float | None:
        idle, kernel, user = (wintypes.FILETIME() for _ in range(3))
        if not _k32.GetSystemTimes(ctypes.byref(idle), ctypes.byref(kernel), ctypes.byref(user)):
            return None
        now = (_ticks(idle), _ticks(kernel) + _ticks(user))
        last, self._last = self._last, now
        if last is None or now[1] <= last[1]:
            return None
        return max(0.0, min(100.0, 100.0 * (1 - (now[0] - last[0]) / (now[1] - last[1]))))


def memory() -> tuple[int, int]:
    """(used, total) physical memory in bytes."""
    status = _Memory(length=ctypes.sizeof(_Memory))
    _k32.GlobalMemoryStatusEx(ctypes.byref(status))
    return status.total - status.free, status.total


def gpu() -> dict | None:
    """Load and temperature from NVIDIA's own tool. Other vendors are not supported yet."""
    tool = system32("nvidia-smi.exe")
    if not os.path.isfile(tool):
        return None
    try:
        out = run_tool([tool, "--query-gpu=utilization.gpu,temperature.gpu",
                        "--format=csv,noheader,nounits"], timeout=5)
        load, temperature = (part.strip() for part in out.splitlines()[0].split(","))
        return {"load": float(load), "temperature": float(temperature)}
    except (SystemCallFailed, ValueError, IndexError):
        return None


def storage() -> tuple[int, int]:
    """(used, total) bytes of the Windows drive."""
    usage = shutil.disk_usage(os.environ.get("SystemDrive", "C:") + "\\")
    return usage.used, usage.total


def inventory(system) -> dict[str, str]:
    """Hardware and Windows details. Serial numbers and user names are left out on purpose."""

    def value(path, name, default=""):
        found = system.reg_get("HKLM", path, name)
        return str(found[1]).strip() if found else default

    version = r"SOFTWARE\Microsoft\Windows NT\CurrentVersion"
    build = value(version, "CurrentBuildNumber", "0")
    name = value(version, "ProductName")
    if build.isdigit() and int(build) >= 22000:
        name = name.replace("Windows 10", "Windows 11")  # Windows 11 still reports the old name
    adapters = []
    for sub in system.reg_subkeys("HKLM", DISPLAY_CLASS):
        if sub.isdigit():
            label = value(f"{DISPLAY_CLASS}\\{sub}", "DriverDesc")
            driver = value(f"{DISPLAY_CLASS}\\{sub}", "DriverVersion")
            if label:
                adapters.append(f"{label} (driver {driver})" if driver else label)
    bios = r"HARDWARE\DESCRIPTION\System\BIOS"
    board = f"{value(bios, 'BaseBoardManufacturer')} {value(bios, 'BaseBoardProduct')}".strip()
    return {
        "Processor": value(r"HARDWARE\DESCRIPTION\System\CentralProcessor\0", "ProcessorNameString"),
        "Logical processors": str(os.cpu_count() or ""),
        "Graphics": "\n".join(dict.fromkeys(adapters)),
        "Memory": f"{memory()[1] / 2**30:.1f} GB",
        "Mainboard": board,
        "Firmware": f"{value(bios, 'BIOSVersion')} ({value(bios, 'BIOSReleaseDate')})",
        "Windows": f"{name} {value(version, 'DisplayVersion')}".strip(),
        "Windows build": f"{build}.{value(version, 'UBR')}",
    }


def processes() -> list[Process]:
    """Running processes. Protected ones stay listed, with unreadable details left empty."""
    snapshot = _k32.CreateToolhelp32Snapshot(2, 0)
    entry = _ProcessEntry(size=ctypes.sizeof(_ProcessEntry))
    found = []
    more = _k32.Process32FirstW(snapshot, ctypes.byref(entry))
    while more:
        found.append(_details(entry.pid, entry.name))
        more = _k32.Process32NextW(snapshot, ctypes.byref(entry))
    _k32.CloseHandle(snapshot)
    return found


def _details(pid: int, name: str) -> Process:
    handle = _k32.OpenProcess(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
    if not handle:
        return Process(pid, name, "", None, None)
    try:
        size = wintypes.DWORD(32768)
        buffer = ctypes.create_unicode_buffer(size.value)
        named = _k32.QueryFullProcessImageNameW(handle, 0, buffer, ctypes.byref(size))
        path = buffer.value if named else ""
        counters = _Counters(size=ctypes.sizeof(_Counters))
        ok = _k32.K32GetProcessMemoryInfo(handle, ctypes.byref(counters), counters.size)
        times = [wintypes.FILETIME() for _ in range(4)]
        timed = _k32.GetProcessTimes(handle, *(ctypes.byref(t) for t in times))
        return Process(pid, name, path, counters.working_set if ok else None,
                       (_ticks(times[2]) + _ticks(times[3])) / 1e7 if timed else None)
    finally:
        _k32.CloseHandle(handle)


def publisher(path: str) -> str:
    """Company name from a program's version information, or an empty string."""
    try:
        api = ctypes.WinDLL("version")
        size = api.GetFileVersionInfoSizeW(path, None)
        if not size:
            return ""
        data = ctypes.create_string_buffer(size)
        if not api.GetFileVersionInfoW(path, 0, size, data):
            return ""
        pointer, length = ctypes.c_void_p(), wintypes.UINT()
        query = api.VerQueryValueW
        query.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR, ctypes.POINTER(ctypes.c_void_p),
                          ctypes.POINTER(wintypes.UINT)]
        if not query(data, r"\VarFileInfo\Translation", ctypes.byref(pointer), ctypes.byref(length)) \
                or length.value < 4:
            return ""
        language, codepage = (ctypes.c_ushort * 2).from_address(pointer.value)
        block = rf"\StringFileInfo\{language:04x}{codepage:04x}\CompanyName"
        if not query(data, block, ctypes.byref(pointer), ctypes.byref(length)) or not length.value:
            return ""
        return ctypes.wstring_at(pointer.value).strip()
    except (OSError, AttributeError):
        return ""
