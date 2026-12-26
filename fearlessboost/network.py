"""Network Check: latency, jitter and packet loss to one visible destination."""

from __future__ import annotations

import ctypes
import socket
import statistics
import struct
import time
from ctypes import wintypes
from dataclasses import dataclass

DEFAULT_TARGET = "1.1.1.1"


@dataclass(frozen=True)
class NetworkResult:
    target: str
    sent: int
    received: int
    average: float | None
    lowest: float | None
    highest: float | None
    jitter: float | None

    @property
    def loss(self) -> float:
        return 100.0 * (self.sent - self.received) / self.sent if self.sent else 0.0


def summarize(target: str, replies: list[float | None]) -> NetworkResult:
    """Jitter is the average difference between consecutive replies."""
    good = [r for r in replies if r is not None]
    steps = [abs(b - a) for a, b in zip(good, good[1:])]
    return NetworkResult(
        target, len(replies), len(good),
        statistics.fmean(good) if good else None,
        min(good, default=None), max(good, default=None),
        statistics.fmean(steps) if steps else None,
    )


def check(target: str, count: int = 20, interval: float = 0.25, cancelled=lambda: False) -> NetworkResult:
    """Send ICMP echo requests through the Windows IP Helper API. Windows reports whole ms."""
    address = struct.unpack("<I", socket.inet_aton(socket.gethostbyname(target)))[0]
    api = ctypes.WinDLL("iphlpapi")
    api.IcmpCreateFile.restype = wintypes.HANDLE
    api.IcmpCloseHandle.argtypes = [wintypes.HANDLE]
    api.IcmpSendEcho.argtypes = [wintypes.HANDLE, wintypes.DWORD, ctypes.c_void_p, wintypes.WORD,
                                 ctypes.c_void_p, ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD]
    handle = api.IcmpCreateFile()
    replies: list[float | None] = []
    try:
        payload = b"FearlessBoost network check....."
        reply = ctypes.create_string_buffer(256)
        for index in range(count):
            if cancelled():
                break
            if index:
                time.sleep(interval)
            answers = api.IcmpSendEcho(handle, address, payload, len(payload), None, reply, 256, 1000)
            # ICMP_ECHO_REPLY starts with address, status and round-trip time.
            _, status, elapsed = struct.unpack_from("<III", reply.raw)
            replies.append(float(elapsed) if answers and status == 0 else None)
    finally:
        api.IcmpCloseHandle(handle)
    return summarize(target, replies)
