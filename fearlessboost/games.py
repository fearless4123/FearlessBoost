"""Game Library: read-only discovery of Steam, Epic Games and Riot installs, plus profiles."""

from __future__ import annotations

import json
import os
import re
from dataclasses import asdict, dataclass
from pathlib import Path

from .core.audit import data_dir, write_json

# Steam lists its shared runtimes as installed apps.
NOT_GAMES = re.compile(r"redistributable|steamworks|proton|steam linux runtime|steamvr", re.IGNORECASE)


@dataclass(frozen=True)
class Game:
    id: str
    name: str
    platform: str
    path: str
    launch: str = ""


def vdf_value(text: str, key: str) -> list[str]:
    """Values of a key in Valve's text format."""
    found = re.findall(rf'"{re.escape(key)}"\s+"((?:[^"\\]|\\.)*)"', text)
    return [value.replace("\\\\", "\\") for value in found]


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def steam(system) -> list[Game]:
    found = system.reg_get("HKCU", r"Software\Valve\Steam", "SteamPath")
    if not found:
        return []
    home = Path(str(found[1]))
    libraries = {str(home).lower().replace("/", "\\"): home}
    for path in vdf_value(_read(home / "steamapps" / "libraryfolders.vdf"), "path"):
        libraries.setdefault(path.lower(), Path(path))
    games = []
    for library in libraries.values():
        for manifest in (library / "steamapps").glob("appmanifest_*.acf"):
            text = _read(manifest)
            app, name, folder = (vdf_value(text, k)[:1] for k in ("appid", "name", "installdir"))
            if app and name and folder and app[0].isdigit() and not NOT_GAMES.search(name[0]):
                games.append(Game(f"steam:{app[0]}", name[0], "Steam",
                                  str(library / "steamapps" / "common" / folder[0]),
                                  f"steam://rungameid/{app[0]}"))
    return games


def epic(program_data: Path) -> list[Game]:
    games = []
    for manifest in (program_data / r"Epic\EpicGamesLauncher\Data\Manifests").glob("*.item"):
        try:
            data = json.loads(_read(manifest))
            app, name, path = data["AppName"], data["DisplayName"], data["InstallLocation"]
        except (ValueError, KeyError, TypeError):
            continue
        # Add-ons have a different main game name than their own.
        if data.get("MainGameAppName", app) in (app, ""):
            launch = f"com.epicgames.launcher://apps/{app}?action=launch&silent=true"
            games.append(Game(f"epic:{app}", name, "Epic Games", path,
                              launch if re.fullmatch(r"[\w-]+", app) else ""))
    return games


def riot(program_data: Path) -> list[Game]:
    games = []
    for settings in (program_data / r"Riot Games\Metadata").glob("*/*.product_settings.yaml"):
        text = _read(settings)
        path = re.search(r'^product_install_full_path:\s*"?([^"\r\n]+)"?', text, re.MULTILINE)
        name = re.search(r'^\s*shortcut_name:\s*"?([^"\r\n]+?)(?:\.lnk)?"?\s*$', text, re.MULTILINE)
        if path and os.path.isdir(path[1]):
            product = settings.parent.name
            games.append(Game(f"riot:{product}", name[1] if name else product, "Riot Games", path[1]))
    return games


class Library:
    """Discovered games, games added by hand and per-game profiles."""

    def __init__(self, folder: Path | None = None):
        self.file = (Path(folder) if folder else data_dir()) / "games.json"
        try:
            data = json.loads(self.file.read_text(encoding="utf-8"))
            self.manual = [Game(**game) for game in data["manual"]]
            self.profiles = {str(k): [str(a) for a in v] for k, v in data["profiles"].items()}
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            self.manual, self.profiles = [], {}

    def scan(self, system) -> list[Game]:
        program_data = Path(os.environ.get("ProgramData", r"C:\ProgramData"))
        found = steam(system) + epic(program_data) + riot(program_data) + self.manual
        return sorted({game.id: game for game in found}.values(), key=lambda game: game.name.lower())

    def add(self, executable: str) -> Game:
        path = Path(executable)
        if path.suffix.lower() != ".exe" or not path.is_file():
            raise ValueError("Choose an .exe file.")
        game = Game(f"manual:{str(path).lower()}", path.stem, "Added manually", str(path.parent), str(path))
        self.manual = [g for g in self.manual if g.id != game.id] + [game]
        self.save()
        return game

    def set_profile(self, game_id: str, action_ids: list[str]) -> None:
        if action_ids:
            self.profiles[game_id] = list(action_ids)
        else:
            self.profiles.pop(game_id, None)
        self.save()

    def save(self) -> None:
        write_json(self.file, {"manual": [asdict(g) for g in self.manual], "profiles": self.profiles})


def running(games: list[Game], process_paths: list[str]) -> Game | None:
    """The first game that has a running program inside its install folder."""
    for game in games:
        prefix = os.path.normcase(os.path.normpath(game.path)) + os.sep
        if any(os.path.normcase(path).startswith(prefix) for path in process_paths):
            return game
    return None
