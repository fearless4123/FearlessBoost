"""Performance Lab: import PresentMon captures and compare two saved runs.

FearlessBoost does not capture frames itself yet, so every number here comes from a CSV
file that the user recorded with PresentMon or a compatible tool.
"""

from __future__ import annotations

import csv
import json
import math
from datetime import datetime
from pathlib import Path

from .core.audit import data_dir, write_json

# PresentMon 2.x, PresentMon 1.x
COLUMNS = ("FrameTime", "MsBetweenPresents", "msBetweenPresents")
MIN_FRAMES = 100


def read_capture(path: str) -> list[float]:
    """Frame times in milliseconds."""
    with open(path, newline="", encoding="utf-8-sig", errors="replace") as handle:
        rows = csv.DictReader(handle)
        column = next((c for c in COLUMNS if c in (rows.fieldnames or [])), None)
        if column is None:
            raise ValueError("No frame time column was found. Use a PresentMon CSV capture.")
        times = []
        for row in rows:
            try:
                value = float(row[column])
            except (TypeError, ValueError):
                continue
            if math.isfinite(value) and value > 0:
                times.append(value)
    if len(times) < MIN_FRAMES:
        raise ValueError("The capture is too short. At least 100 frames are needed.")
    return times


def metrics(times: list[float]) -> dict:
    """Average FPS is frames divided by time. 1% low is the average of the slowest 1% of frames."""
    slowest = sorted(times, reverse=True)[:max(1, len(times) // 100)]
    ordered = sorted(times)
    mean = sum(times) / len(times)
    return {
        "frames": len(times),
        "seconds": round(sum(times) / 1000, 1),
        "average_fps": round(1000 / mean, 1),
        "low_1_fps": round(1000 / (sum(slowest) / len(slowest)), 1),
        "frametime_ms": round(mean, 2),
        "frametime_p99_ms": round(ordered[min(len(ordered) - 1, math.ceil(len(ordered) * 0.99) - 1)], 2),
    }


class Runs:
    def __init__(self, folder: Path | None = None):
        self.file = (Path(folder) if folder else data_dir()) / "benchmarks.json"
        try:
            self.items = [r for r in json.loads(self.file.read_text(encoding="utf-8")) if "average_fps" in r]
        except (OSError, ValueError, TypeError):
            self.items = []

    def add(self, name: str, conditions: str, path: str) -> dict:
        run = {"name": name, "conditions": conditions, "method": "PresentMon CSV",
               "date": datetime.now().isoformat(timespec="minutes"), **metrics(read_capture(path))}
        self.items.append(run)
        write_json(self.file, self.items)
        return run


def compare(before: dict, after: dict) -> list[tuple[str, float, float, float]]:
    """(metric, before, after, percent change)."""
    return [(key, before[key], after[key], round(100 * (after[key] / before[key] - 1), 1))
            for key in ("average_fps", "low_1_fps", "frametime_ms", "frametime_p99_ms")]


def report(before: dict, after: dict) -> str:
    """Markdown report that keeps the test conditions next to the numbers."""
    names = {"average_fps": "Average FPS", "low_1_fps": "1% Low (FPS)",
             "frametime_ms": "Frametime (ms)", "frametime_p99_ms": "Frametime, 99th percentile (ms)"}
    lines = ["# FearlessBoost comparison", "", "| | Before | After | Change |", "|---|---:|---:|---:|"]
    lines += [f"| {names[k]} | {a} | {b} | {d:+}% |" for k, a, b, d in compare(before, after)]
    for title, run in (("Before", before), ("After", after)):
        lines += ["", f"**{title}:** {run['name']}, {run['date']}, {run['method']}, "
                      f"{run['frames']} frames in {run['seconds']} s. Conditions: {run['conditions'] or 'not recorded'}"]
    lines += ["", "Results vary by scene and system conditions. One run per side does not prove a cause."]
    return "\n".join(lines) + "\n"
