"""User preferences, stored next to the history in the user's own profile."""

from __future__ import annotations

import json
import locale
from pathlib import Path

from .core.audit import data_dir, write_json
from .network import DEFAULT_TARGET

DEFAULTS = {"language": "", "monitoring": True, "refresh_seconds": 2, "network_target": DEFAULT_TARGET}


class Settings:
    def __init__(self, folder: Path | None = None):
        self.file = (Path(folder) if folder else data_dir()) / "settings.json"
        self.values = dict(DEFAULTS)
        try:
            saved = json.loads(self.file.read_text(encoding="utf-8"))
            for key, default in DEFAULTS.items():
                if isinstance(saved.get(key), type(default)):
                    self.values[key] = saved[key]
        except (OSError, ValueError, AttributeError):
            pass
        self.values["refresh_seconds"] = max(1, min(60, self.values["refresh_seconds"]))

    def __getitem__(self, key: str):
        return self.values[key]

    def set(self, key: str, value) -> None:
        self.values[key] = value
        write_json(self.file, self.values)

    @property
    def language(self) -> str:
        if self.values["language"] in ("en", "tr"):
            return self.values["language"]
        name = locale.getlocale()[0] or ""
        return "tr" if name.lower().startswith(("tr", "turk", "türk")) else "en"
