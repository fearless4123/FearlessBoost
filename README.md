![FearlessBoost banner](assets/banner.svg)

# FearlessBoost

**Windows performance. Clear control.**

A desktop control center for understanding your PC, reviewing system changes, and measuring results.

<sub>EARLY DEVELOPMENT · UI CONCEPTS · NOT A RELEASED BUILD</sub>

---

## Overview

A focused summary of processor, graphics, memory, storage, temperatures, and current system activity. Only supported live readings will appear; unavailable sensor data will be identified rather than guessed.

![FearlessBoost Overview screen concept](assets/ui-overview.svg)

## Performance Lab

Compare benchmark runs using average FPS, 1% low, and frametime. Each result keeps its test conditions so comparisons remain meaningful. No promised or fabricated performance gains.

![FearlessBoost Performance Lab screen concept](assets/ui-performance.svg)

## Startup Manager

Review applications that launch with Windows, including publisher and current state. Changes require a clear preview and approval, and the result is recorded in History.

![FearlessBoost Startup Manager screen concept](assets/ui-startup.svg)

## Game Library

Keep installed games and their profiles in one place. Find games, review profile availability, and see exactly which settings a selected profile proposes to change.

![FearlessBoost Game Library screen concept](assets/ui-games.svg)

## AI Assistant

Get plain-language explanations of system readings, possible causes, and suggested checks. The assistant is advisory: it does not run arbitrary commands or apply changes without approval.

![FearlessBoost AI Assistant screen concept](assets/ui-assistant.svg)

## Activity History

See what was approved, what completed, what failed, and what was skipped. Supported settings can offer a verified restore option.

![FearlessBoost Activity History screen concept](assets/ui-history.svg)

## More tools

### Cleanup Studio
Preview supported temporary-file and cache categories before cleanup. Review file counts and estimated space, then see the actual result. Personal files, credentials, browser sessions, and game saves stay protected.

### Storage Explorer
Understand disk usage by folder and category. Find large files without silently deleting or moving anything.

### Network Check
Review connection latency, jitter, and packet loss with the test destination and duration shown. A local test is not a promise of in-game ping.

### System Monitor
Track supported CPU, GPU, memory, and temperature readings. Configure alerts and pause background monitoring at any time.

### Settings
Control appearance, language, permissions, notifications, monitoring, and privacy preferences.

---

## One consistent design system

Graphite surfaces, cool-white typography, restrained cyan accents, readable spacing, and concise labels. The goal is a premium Windows utility—not a neon gaming dashboard.

[UI design rules](docs/UI_REDESIGN.md) · [Interface wording guide](docs/UI_COPY.md)

## Safety by design

Every meaningful system change follows the same sequence:

1. Inspect the current state.
2. Explain the proposed change and its impact.
3. Show the current and proposed values.
4. Ask for approval.
5. Back up the previous state where supported.
6. Apply only the approved action.
7. Verify the result and record it.
8. Offer rollback where a reliable restore path exists.

FearlessBoost will not silently disable security features, remove personal files, run arbitrary AI-generated commands, or force BIOS, firmware, voltage, or overclocking changes.

## Editions

**Lite** — system overview, game profiles, Windows tools, cleanup, storage, network checks, and performance measurement.

**AI Edition** — Lite features plus local AI-assisted diagnosis, game requirement checks, and log explanations. AI uses the same safety rules and does not receive extra system permissions.

## Project status

The images on this page are **design concepts**, not screenshots of a running application. The screen layouts and copy are being prepared for integration into the private desktop application. Features remain planned until implemented and tested.

- [Feature scope](FEATURES.md)
- [Development roadmap](ROADMAP.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Security policy](SECURITY.md)
- [Testing strategy](TESTING.md)
