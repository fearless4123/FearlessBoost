"""Local, append-only-by-convention record of approved changes.

One JSON file per approved plan. The file is written before the first change, so an
interrupted run still shows what was in progress and what the previous values were.
"""

from __future__ import annotations

import json
import os
import re
import secrets
from datetime import datetime
from pathlib import Path

SESSION_ID = re.compile(r"\d{8}-\d{6}-[0-9a-f]{6}")


def data_dir() -> Path:
    base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
    return Path(base) / "FearlessBoost"


def write_json(path: Path, value: object) -> None:
    """Replace a JSON file atomically: a crash leaves the old or the new file, never half."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    with open(temporary, "w", encoding="utf-8") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=1)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temporary, path)


class History:
    def __init__(self, folder: Path | None = None):
        self.folder = Path(folder) if folder else data_dir() / "history"

    def create(self, kind: str, entries: list[dict]) -> dict:
        now = datetime.now().astimezone()
        session = {
            "id": f"{now:%Y%m%d-%H%M%S}-{secrets.token_hex(3)}",
            "time": now.isoformat(timespec="seconds"),
            "kind": kind,
            "entries": entries,
        }
        self.save(session)
        return session

    def save(self, session: dict) -> None:
        write_json(self._path(session["id"]), session)

    def _path(self, session_id: str) -> Path:
        if not SESSION_ID.fullmatch(session_id):
            raise ValueError("Invalid history identifier")
        return self.folder / f"{session_id}.json"

    def load(self, session_id: str) -> dict:
        return json.loads(self._path(session_id).read_text(encoding="utf-8"))

    def all(self) -> list[dict]:
        """Newest first. Unreadable files are skipped, never repaired or deleted."""
        sessions = []
        for path in sorted(self.folder.glob("*.json"), reverse=True):
            try:
                session = json.loads(path.read_text(encoding="utf-8"))
                if session["id"] == path.stem and isinstance(session["entries"], list):
                    sessions.append(session)
            except (OSError, ValueError, KeyError, TypeError):
                continue
        return sessions
