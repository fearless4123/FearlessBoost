"""Open every screen of the real app on the CI machine and save screenshots."""

import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from fearlessboost.ui.app import NAV, App

if os.environ.get("GITHUB_ACTIONS") != "true":
    sys.exit("Screenshots are taken on the CI machine only.")

CAPTURE = """
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
$area = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
$image = New-Object System.Drawing.Bitmap $area.Width, $area.Height
$canvas = [System.Drawing.Graphics]::FromImage($image)
$canvas.CopyFromScreen(0, 0, 0, 0, $image.Size)
$image.Save($env:SHOT)
"""


def main() -> int:
    target = Path(sys.argv[1])
    target.mkdir(parents=True, exist_ok=True)
    errors = []
    app = App(folder=Path(tempfile.mkdtemp()))
    app.report_callback_exception = lambda *problem: errors.append(problem)
    app.error = lambda error: errors.append(error)
    app.geometry(f"{app.winfo_screenwidth()}x{app.winfo_screenheight() - 82}+0+0")

    def wait(seconds):
        end = time.time() + seconds
        while time.time() < end:
            app.update()
            time.sleep(0.02)

    def shot(name):
        wait(3)
        app.lift()
        app.update()
        subprocess.run(["powershell", "-NoProfile", "-Command", CAPTURE], check=True,
                       env={**os.environ, "SHOT": str(target / f"{name}.png")})

    for language in ("en", "tr"):
        app.settings.set("language", language)
        app.build()
        for name, _ in NAV:
            app.show(name)
            shot(f"{language}-{name.lower().replace(' ', '-')}")
            if name in ("Tools", "Optimize"):
                for index in range(1, app.page.book.index("end")):
                    app.page.book.select(index)
                    shot(f"{language}-{name.lower()}-{index}")
        for name, actions in (("review", app.engine.catalog.tier("recommended")),
                              ("consent", [app.engine.catalog.get("risky.smartscreen_off")])):
            app.review(actions)
            wait(5)
            shot(f"{language}-{name}")
            for child in app.winfo_children():
                if child.winfo_class() == "Toplevel":
                    child.destroy()
    for error in errors:
        print("ERROR", error)
    app.destroy()
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
