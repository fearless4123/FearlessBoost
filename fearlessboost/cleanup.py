"""Cleanup Studio: fixed categories, preview first, exact accounting of what was deleted.

Only files are removed, and only below the folders listed in ``CATEGORIES``. Links and
junctions are never followed, and anything changed in the last two days is left alone.
"""

from __future__ import annotations

import os
import stat
import time
from dataclasses import dataclass, field
from pathlib import Path

MIN_AGE_SECONDS = 48 * 3600

# id -> (title, explanation, environment variable, sub-path, needs administrator)
CATEGORIES = {
    "user_temp": ("Your temporary files", "Files apps left in your temporary folder.",
                  "LOCALAPPDATA", "Temp", False),
    "crash_dumps": ("App crash dumps", "Memory dumps written when an app crashed. Keep them if you are "
                    "investigating a crash.", "LOCALAPPDATA", "CrashDumps", False),
    "shader_cache": ("DirectX shader cache", "Rebuilt automatically. Games may stutter briefly the next "
                     "time they start.", "LOCALAPPDATA", "D3DSCache", False),
    "windows_temp": ("Windows temporary files", "Files in the shared Windows temporary folder.",
                     "SystemRoot", "Temp", True),
}


@dataclass
class Scan:
    category: str
    files: list[tuple[str, int]] = field(default_factory=list)
    skipped: int = 0

    @property
    def size(self) -> int:
        return sum(size for _, size in self.files)


@dataclass
class Result:
    category: str
    deleted: int = 0
    freed: int = 0
    skipped: int = 0


def is_link(info: os.stat_result) -> bool:
    return stat.S_ISLNK(info.st_mode) or bool(
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT)


def root_of(category: str) -> Path | None:
    _, _, variable, sub, _ = CATEGORIES[category]
    base = os.environ.get(variable)
    if not base:
        return None
    root = Path(base) / sub
    try:
        if is_link(os.lstat(root)):
            return None
    except OSError:
        return None
    return root


def scan(category: str, root: Path | None = None, now: float | None = None) -> Scan:
    result = Scan(category)
    root = root or root_of(category)
    if root is None:
        return result
    limit = (now or time.time()) - MIN_AGE_SECONDS
    pending = [str(root)]
    while pending:
        try:
            entries = list(os.scandir(pending.pop()))
        except OSError:
            result.skipped += 1
            continue
        for entry in entries:
            try:
                info = os.lstat(entry.path)
            except OSError:
                result.skipped += 1
                continue
            if is_link(info):
                result.skipped += 1
            elif stat.S_ISDIR(info.st_mode):
                pending.append(entry.path)
            elif max(info.st_mtime, info.st_ctime) > limit:
                result.skipped += 1
            else:
                result.files.append((entry.path, info.st_size))
    return result


def delete(found: Scan, root: Path | None = None, now: float | None = None) -> Result:
    """Delete the previewed files. Every file is checked again right before removal."""
    result = Result(found.category, skipped=found.skipped)
    root = root or root_of(found.category)
    if root is None:
        result.skipped += len(found.files)
        return result
    real_root = os.path.realpath(root)
    limit = (now or time.time()) - MIN_AGE_SECONDS
    for path, _ in found.files:
        try:
            info = os.lstat(path)
            parent = os.path.realpath(os.path.dirname(path))
            inside = os.path.commonpath([real_root, parent]) == real_root
            if not inside or is_link(info) or not stat.S_ISREG(info.st_mode) \
                    or max(info.st_mtime, info.st_ctime) > limit:
                result.skipped += 1
                continue
            os.unlink(path)
        except (OSError, ValueError):
            result.skipped += 1
            continue
        result.deleted += 1
        result.freed += info.st_size
    return result
