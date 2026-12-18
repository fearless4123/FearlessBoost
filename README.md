![FearlessBoost banner](assets/banner.svg)

# FearlessBoost

**Windows performance. Clear control.**

A desktop control center for understanding your hardware, reviewing Windows changes, organizing game profiles, and measuring performance with clear evidence. FearlessBoost is designed to make PC maintenance understandable: every important setting has a reason, every change is reviewed, and every result is reported honestly.

<sub>EARLY DEVELOPMENT · UI CONCEPTS · NOT A RELEASED BUILD</sub>

---

## Overview

The Overview screen brings the essential state of the computer into one place. It is designed to show processor and graphics load, memory usage, storage capacity, supported temperature readings, and the current gaming session without turning the dashboard into a wall of numbers. Each metric should include its unit and a clear label, while unavailable sensors should be identified instead of replaced with estimates. The aim is to let users understand the current state of their PC at a glance and decide whether anything needs attention.

![FearlessBoost Overview screen concept](assets/ui-overview.svg)

## Performance Lab

Performance Lab is for measurement and comparison—not one-click promises. Users will be able to save benchmark runs and compare average FPS, 1% low, and frametime when a supported capture method is available. Each run should retain relevant conditions such as game, resolution, graphics preset, capture method, and date, so users can judge whether two results are genuinely comparable. Reports should distinguish measured values from estimates and explain when a result is inconclusive. FearlessBoost will not claim that a setting improved performance unless the recorded measurements support that conclusion.

![FearlessBoost Performance Lab screen concept](assets/ui-performance.svg)

## Startup Manager

Startup Manager gives users a readable view of applications configured to launch with Windows. Each entry is intended to show the application name, publisher where known, and current startup state. Users can inspect an entry before changing it, understand what the change affects, and confirm the action explicitly. The app should never disable unknown or protected Windows components automatically. Completed, skipped, and failed changes will be recorded so users can see what happened and review it later.

![FearlessBoost Startup Manager screen concept](assets/ui-startup.svg)

## Game Library

Game Library brings supported installed games and their FearlessBoost profiles together. The library is intended to discover supported Steam, Epic Games, and Riot installations, while still allowing manual additions when automatic detection is unavailable. Each game can show its installation status and whether a profile is configured. Before a profile is applied, users should be able to inspect the exact settings it proposes to change, why those settings are relevant, and whether they can be restored. Game files, saves, launchers, anti-cheat components, and unrelated background apps are not to be modified or closed silently.

![FearlessBoost Game Library screen concept](assets/ui-games.svg)

## AI Assistant

AI Assistant is planned as a system-aware guide rather than a generic chatbot. It should explain hardware readings, help interpret sanitized error logs, compare a game's requirements with detected hardware, and identify possible causes of performance problems using available evidence. Recommendations should clearly separate observed facts from hypotheses and explain uncertainty where the data is incomplete. The assistant is advisory: it cannot run arbitrary scripts, bypass the approved action catalog, or apply a system change on its own. Where practical, the AI edition will use compatible local models so that core assistance does not depend on paid per-request cloud APIs.

![FearlessBoost AI Assistant screen concept](assets/ui-assistant.svg)

## Activity History

Activity History provides a clear record of system changes initiated through FearlessBoost. Each entry is intended to include the action, time, approval state, result, and relevant details such as the previous and new setting. Successful, skipped, failed, and reverted actions should be easy to distinguish. When a supported setting has a verified recovery path, the user can inspect the restore option. History is also a trust feature: it should make it possible to understand exactly what FearlessBoost changed, rather than leaving the user guessing.

![FearlessBoost Activity History screen concept](assets/ui-history.svg)

## More tools

### Cleanup Studio

Cleanup Studio is designed to help users review safe, supported cleanup categories without risking personal data. Before anything is removed, the screen should list the selected categories, explain what they contain, show the relevant locations, and provide an estimate of reclaimable space. Users decide what to include and confirm the cleanup. Afterward, FearlessBoost should report the amount actually removed, skipped or locked items, and any errors. Personal documents, downloads, credentials, browser sessions, cookies, and game saves are excluded from automatic cleanup.

### Storage Explorer

Storage Explorer helps users understand where disk capacity is being used. It should present folder and category sizes in a clear visual breakdown, allow users to inspect large items, and make the scan scope visible before scanning. The initial experience is read-only: identifying a large file must not silently delete, move, or alter it. Sensitive locations should be excluded by default or require explicit permission.

### Network Check

Network Check provides a repeatable view of basic connection quality. Where supported, it will measure latency, jitter, and packet loss while showing the test destination and duration. Saved results can help users compare their connection at different times, but the interface must explain that a local test cannot guarantee the ping or stability of a particular game server. The tool will not silently change DNS, network adapters, router settings, or other connection configuration.

### System Monitor

System Monitor is intended for users who want a closer look at resource use over time. It can track supported CPU, GPU, memory, storage, and temperature readings with a configurable refresh interval. Users should be able to set thresholds for relevant alerts, pause monitoring, or disable background collection entirely. Monitoring must remain lightweight and clearly indicate when a sensor is unavailable or its last reading is out of date.

### Settings

Settings gives users control over how FearlessBoost behaves. Planned options include appearance, language, notification preferences, telemetry refresh rate, monitoring behavior, privacy controls, and diagnostic-data handling. Permission requirements should be visible, and administrator access should only be requested when a specific supported action needs it. Preferences should not be changed unexpectedly during updates.

---

## One consistent design system

FearlessBoost uses a restrained desktop visual language: graphite surfaces, cool-white typography, muted cyan accents, consistent spacing, and clear information hierarchy. Navigation, cards, tables, dialogs, and status labels should behave consistently across every screen. The interface avoids neon effects, oversized gradients, decorative filler, and long marketing-style text. Explanations appear where they help a user make a decision; routine labels stay short.

[UI design rules](docs/UI_REDESIGN.md) · [Interface wording guide](docs/UI_COPY.md)

## Safety by design

FearlessBoost is built around user control. A meaningful system change should begin with inspection, not execution. The app explains why an action is being suggested, shows the current and proposed values, describes potential impact and reversibility, and asks for explicit approval. Where supported, it backs up the previous state before applying the change. It then verifies the outcome and records the result. If a setting cannot be changed safely or cannot be verified, the app should say so and leave it untouched.

FearlessBoost will not silently disable security features, remove personal files, run arbitrary AI-generated commands, or force BIOS, firmware, voltage, or overclocking changes.

## Editions

FearlessBoost is planned in two editions: Lite for essential monitoring and user-controlled Windows tools, and AI Edition for additional local AI-assisted analysis. Both editions share the same safety engine, approval flow, and privacy principles. The comparison and full scope are documented in [Lite Edition](docs/LITE_EDITION.md) and [AI Edition](docs/AI_EDITION.md).

## Future feature concepts

Explore the [23 proposed FearlessBoost modules](docs/FEATURE_IDEAS.md), each with a matching interface concept, detailed explanation, user value, and ZERO HARM requirements. These are design proposals, not implemented features.

## Project status

The images on this page are **design concepts**, not screenshots of a running application. They define the intended layout and visual language for the next private desktop-app rebuild. The feature descriptions explain planned behavior; they do not claim that every feature is already implemented or tested. Source code and executable builds are not published in this repository.

- [Feature scope](FEATURES.md)
- [Development roadmap](ROADMAP.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Security policy](SECURITY.md)
- [Testing strategy](TESTING.md)
