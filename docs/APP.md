# FearlessBoost Lite prototype

This page describes the code in `fearlessboost/`: what works, what does not, and how it follows the design documents. It is a prototype, not a released build. It is a new implementation written from the public documentation; the private prototype was not available and its code is not included.

## Run it

Requirements: Windows 10 or 11 and Python 3.10 or newer from python.org or the Microsoft Store. There are no third-party packages.

- Double-click `FearlessBoost.pyw`, or run `python -m fearlessboost`.
- `python -m fearlessboost plan` prints the current and proposed values. It is read-only.
- `python -m fearlessboost apply windows.game_mode` shows the plan, asks for `yes`, then applies it.
- `python -m fearlessboost history` lists recorded changes and `undo <session> <number>` restores one.

The app starts without administrator rights. Actions that need them say so, and the app can restart itself through the normal Windows prompt. If Windows elevates to a different account the app refuses to start, because it would change that account's settings instead.

## What works

| Area | Status |
|---|---|
| Overview | Processor load, memory, Windows drive, running game. Graphics load and temperature on NVIDIA only |
| My PC | Processor, graphics and driver, memory, mainboard, firmware, Windows build. No serial numbers |
| Optimize | Game Mode, High performance power plan. The list is meant to grow through review |
| Games | Steam, Epic Games and Riot discovery, manual games, launch, per-game profiles of reviewed settings |
| Startup Manager | Lists registry and Startup folder entries; enables or disables them like Task Manager does |
| Processes | Read-only list with publisher, memory and processor time |
| Cleanup Studio | Four fixed folders, preview, 48-hour age limit, exact deleted bytes |
| Storage Explorer | Read-only folder totals and largest files |
| Network Check | Latency, jitter and packet loss to a visible destination |
| Performance Lab | Imports PresentMon CSV files, compares two runs, exports a report with the test conditions |
| Activity History | Previous and new values, result, restore where supported |
| Settings | Turkish and English, monitoring interval, privacy information |

Not available yet, and labelled that way in the app: processor temperature (needs a kernel driver), AMD and Intel graphics load, frame capture, alerts, restore points, the AI Assistant, an installer and a signed build.

## How it follows the architecture

| Layer in [ARCHITECTURE.md](ARCHITECTURE.md) | Code |
|---|---|
| Presentation | `ui/` |
| System inventory | `monitor.py`, `games.py`, `startup.py`, `storage.py`, `network.py` |
| Recommendation, action definitions | `catalog.py` |
| Safety policy engine, executor, verification, rollback | `core/engine.py`, `core/model.py` |
| Audit | `core/audit.py` |
| Windows access | `core/system.py`, the only module that writes settings |

An action goes through the lifecycle in [SECURITY.md](../SECURITY.md):

1. The interface passes action identifiers. Definitions come from the catalogue, which contains no command lines.
2. The engine reads the current values and builds a plan. Preview uses an object that cannot write.
3. The user approves. The approval is tied to a fingerprint of exactly what was shown.
4. The history file, including previous values, is saved before the first write.
5. Each value is read again. If it changed since the preview, it is not overwritten.
6. Each write is verified by reading it back. If a step fails, the earlier steps of that action are restored.
7. Undo only writes to targets the catalogue still lists for that action, and leaves values alone that something else changed later.

Cleanup has its own path because deleted files cannot be restored: fixed folders, no links or junctions, and every file is checked again right before it is deleted.

## Decisions to review

- **Tkinter instead of CustomTkinter and psutil.** The documents mention both for the private prototype. This version uses only the Python standard library, so there is nothing to install or to keep patched.
- **Performance Lab imports captures.** The documents ask for this screen only once capture is reliable. Until then the app does not measure frames itself and says so.
- **1% low** is the average of the slowest 1% of frames, converted to FPS.

## Known limitation

When the app runs as administrator, it runs from the folder it was downloaded to. Keep it in a folder that only you can write to. An installer that places it in `Program Files` should come before any public release.

## Tests

`python -m unittest` uses an in-memory Windows and does not change the computer. The GitHub workflow also applies and undoes every catalogue action on a disposable machine, and opens every screen and stores screenshots. Those two scripts refuse to run anywhere else.

These tests do not replace the manual matrix in [TESTING.md](../TESTING.md) or the entries in [COMPATIBILITY.md](COMPATIBILITY.md).
