import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

from fearlessboost import cleanup, games, network, perflab, storage
from fearlessboost.core.system import WindowsSystem, WriteBlocked
from fearlessboost.settings import Settings

from .fake import FakeSystem


class FolderCase(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def file(self, name, size=10, age_hours=0.0):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"x" * size)
        if age_hours:
            stamp = time.time() - age_hours * 3600
            os.utime(path, (stamp, stamp))
        return path


class CleanupCase(FolderCase):
    later = 72 * 3600  # file creation time cannot be set, so move "now" instead

    def test_recent_files_are_kept(self):
        self.file("new.tmp")
        scan = cleanup.scan("user_temp", self.root)
        self.assertEqual(([], 1), (scan.files, scan.skipped))

    def test_counts_only_what_was_deleted(self):
        now = time.time() + self.later
        gone, kept = self.file("a.tmp", 100), self.file("sub/b.tmp", 50)
        scan = cleanup.scan("user_temp", self.root, now)
        self.assertEqual(150, scan.size)
        kept.unlink()
        result = cleanup.delete(scan, self.root, now)
        self.assertEqual((1, 100, 1), (result.deleted, result.freed, result.skipped))
        self.assertFalse(gone.exists())

    def test_file_changed_after_the_preview_is_kept(self):
        now = time.time() + self.later
        path = self.file("a.tmp")
        scan = cleanup.scan("user_temp", self.root, now)
        os.utime(path, (now, now))
        self.assertEqual(0, cleanup.delete(scan, self.root, now).deleted)
        self.assertTrue(path.exists())

    @unittest.skipUnless(sys.platform == "win32", "junctions are a Windows feature")
    def test_junctions_are_never_followed(self):
        now = time.time() + self.later
        precious = self.file("outside/save.dat")
        temp = self.root / "temp"
        (temp / "swap").mkdir(parents=True)
        (temp / "swap" / "save.dat").write_bytes(b"cache")
        scan = cleanup.scan("user_temp", temp, now)
        self.assertEqual(1, len(scan.files))
        # Replace the folder with a junction between the preview and the deletion.
        (temp / "swap" / "save.dat").unlink()
        (temp / "swap").rmdir()
        subprocess.run(["cmd", "/c", "mklink", "/J", str(temp / "swap"), str(precious.parent)],
                       check=True, capture_output=True)
        self.assertEqual(0, cleanup.delete(scan, temp, now).deleted)
        self.assertTrue(precious.exists())
        self.assertEqual([], cleanup.scan("user_temp", temp, now).files)

    def test_categories_never_include_personal_folders(self):
        for _, _, variable, sub, _ in cleanup.CATEGORIES.values():
            self.assertIn(variable, ("LOCALAPPDATA", "SystemRoot"))
            self.assertIn(sub, ("Temp", "CrashDumps", "D3DSCache"))


class GamesCase(FolderCase):
    def test_steam_libraries(self):
        second = self.root / "Second"
        self.file("Steam/steamapps/libraryfolders.vdf").write_text(
            '"libraryfolders" { "0" { "path" "%s" } }' % str(second).replace("\\", "\\\\"), encoding="utf-8")
        self.file("Second/steamapps/appmanifest_730.acf").write_text(
            '"AppState" { "appid" "730" "name" "Counter-Strike 2" "installdir" "CS2" }', encoding="utf-8")
        self.file("Second/steamapps/appmanifest_228980.acf").write_text(
            '"AppState" { "appid" "228980" "name" "Steamworks Common Redistributables" "installdir" "S" }',
            encoding="utf-8")
        system = FakeSystem()
        system.put("HKCU", r"Software\Valve\Steam", "SteamPath", "REG_SZ", str(self.root / "Steam"))
        found, = games.steam(system)
        self.assertEqual(("steam:730", "Counter-Strike 2", "steam://rungameid/730"),
                         (found.id, found.name, found.launch))
        inside = os.path.join(found.path, "game", "cs2.exe")
        self.assertEqual(found, games.running([found], [r"C:\x.exe", inside]))
        self.assertIsNone(games.running([found], [found.path + "-other\\a.exe"]))

    def test_epic_skips_addons_and_broken_files(self):
        base = r"Epic\EpicGamesLauncher\Data\Manifests"
        good = {"AppName": "Fortnite", "DisplayName": "Fortnite", "InstallLocation": "D:\\F", "MainGameAppName": "Fortnite"}
        for name, value in (("a", good), ("b", {**good, "AppName": "Addon"})):
            self.file(f"{base}\\{name}.item").write_text(json.dumps(value), encoding="utf-8")
        self.file(f"{base}\\c.item").write_text("{", encoding="utf-8")
        self.assertEqual(["epic:Fortnite"], [g.id for g in games.epic(self.root)])

    def test_riot(self):
        (self.root / "V").mkdir()
        self.file(r"Riot Games\Metadata\valorant.live\valorant.live.product_settings.yaml").write_text(
            f'product_install_full_path: "{(self.root / "V").as_posix()}"\nshortcut_name: "VALORANT.lnk"\n',
            encoding="utf-8")
        self.assertEqual(["VALORANT"], [g.name for g in games.riot(self.root)])

    def test_profiles_and_manual_games_are_saved(self):
        library = games.Library(self.root)
        game = library.add(str(self.file("Game/play.exe")))
        library.set_profile(game.id, ["windows.game_mode"])
        again = games.Library(self.root)
        self.assertEqual(([game], ["windows.game_mode"]), (again.manual, again.profiles[game.id]))
        with self.assertRaises(ValueError):
            library.add(str(self.file("notes.txt")))


class PerformanceCase(FolderCase):
    def capture(self, column, times):
        path = self.root / f"{column}.csv"
        path.write_text(f"Application,{column}\n" + "".join(f"g.exe,{x}\n" for x in times), encoding="utf-8")
        return str(path)

    def test_metrics(self):
        times = perflab.read_capture(self.capture("FrameTime", [5.0] * 198 + [20.0, 20.0]))
        result = perflab.metrics(times)
        self.assertEqual((194.2, 50.0), (result["average_fps"], result["low_1_fps"]))

    def test_older_column_name_and_bad_rows(self):
        self.assertEqual(150, len(perflab.read_capture(self.capture("msBetweenPresents", [8] * 150 + ["NA", 0, "nan"]))))

    def test_unusable_files_are_refused(self):
        for path in (self.capture("FrameTime", [5] * 10), self.capture("Other", [5] * 200)):
            with self.assertRaises(ValueError):
                perflab.read_capture(path)

    def test_report_keeps_conditions(self):
        runs = perflab.Runs(self.root)
        first = runs.add("A", "1080p low", self.capture("FrameTime", [10] * 200))
        second = runs.add("B", "", self.capture("MsBetweenPresents", [5] * 200))
        report = perflab.report(first, second)
        self.assertIn("1080p low", report)
        self.assertIn("| Average FPS | 100.0 | 200.0 | +100.0% |", report)
        self.assertEqual(2, len(perflab.Runs(self.root).items))


class OtherCase(FolderCase):
    def test_network_summary(self):
        result = network.summarize("x", [10.0, 14.0, None, 12.0])
        self.assertEqual((25.0, 12.0, 14.0, 3.0), (result.loss, result.average, result.highest, result.jitter))
        self.assertIsNone(network.summarize("x", [None]).average)

    def test_storage_totals(self):
        self.file("a/1.bin", 100)
        self.file("a/b/2.bin", 300)
        self.file("3.bin", 50)
        report = storage.explore(str(self.root))
        self.assertEqual([("a", 400), (".", 50)], report.folders)
        self.assertEqual(300, report.largest[0][1])

    def test_settings_ignore_damaged_values(self):
        (self.root / "settings.json").write_text('{"refresh_seconds": 0, "language": 5, "x": 1}', encoding="utf-8")
        settings = Settings(self.root)
        self.assertEqual((1, "", True), (settings["refresh_seconds"], settings["language"], settings["monitoring"]))

    def test_real_system_object_is_read_only_by_default(self):
        system = WindowsSystem()
        for call in (lambda: system.reg_set("HKCU", "Software\\X", "a", "REG_DWORD", 1),
                     lambda: system.reg_delete_value("HKCU", "Software\\X", "a"),
                     lambda: system.reg_delete_empty_key("HKCU", "Software\\X"),
                     lambda: system.power_activate("8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c")):
            with self.assertRaises(WriteBlocked):
                call()


if __name__ == "__main__":
    unittest.main()
