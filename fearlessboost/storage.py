"""Storage Explorer: read-only size overview of a folder the user picked."""

from __future__ import annotations

import heapq
import os
import stat
from dataclasses import dataclass, field

from .cleanup import is_link


@dataclass
class StorageReport:
    root: str
    folders: list[tuple[str, int]] = field(default_factory=list)
    largest: list[tuple[str, int]] = field(default_factory=list)
    unreadable: int = 0


def explore(root: str, limit: int = 20, cancelled=lambda: False) -> StorageReport:
    """Total each direct subfolder and collect the largest files. Links are not followed."""
    report = StorageReport(root)
    totals: dict[str, int] = {}
    heap: list[tuple[int, str]] = []
    pending = [(root, "")]
    while pending and not cancelled():
        folder, group = pending.pop()
        try:
            entries = list(os.scandir(folder))
        except OSError:
            report.unreadable += 1
            continue
        for entry in entries:
            try:
                info = os.lstat(entry.path)
            except OSError:
                report.unreadable += 1
                continue
            if is_link(info):
                continue
            if stat.S_ISDIR(info.st_mode):
                name = group or entry.name
                totals.setdefault(name, 0)
                pending.append((entry.path, name))
            else:
                key = group or "."
                totals[key] = totals.get(key, 0) + info.st_size
                (heapq.heappush if len(heap) < limit else heapq.heappushpop)(heap, (info.st_size, entry.path))
    report.folders = sorted(totals.items(), key=lambda row: -row[1])[:limit]
    report.largest = [(path, size) for size, path in sorted(heap, reverse=True)]
    return report
