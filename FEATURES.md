# Feature Plan

This document defines the planned product scope. Unless a feature is explicitly marked implemented and tested, it is a **planned capability**, not a released feature.

## FearlessBoost Lite

### 1. System Overview
- Live CPU, GPU, RAM, storage, and supported temperature readings.
- Hardware inventory with model, utilization, clock, and memory details where available.
- System health indicators with a clear explanation of each score component.
- Sensor availability and stale-data indicators; never fabricate missing readings.
- Compact and expanded dashboard layouts.

### 2. Game Center
- Discover supported Steam, Epic, and Riot game installations.
- Add games manually when automatic discovery is unavailable.
- Per-game profiles with a clear list of settings that profile changes.
- Launch a game from its profile and show its active status.
- Save separate profiles without silently changing game files.

### 3. Performance Lab
- Before/after benchmark sessions with recorded test conditions.
- FPS, average FPS, 1% low, frametime, and frame-pacing graphs when a supported capture method is available.
- Compare two runs and highlight configuration differences.
- CPU/GPU/RAM bottleneck indicators based on measured evidence, not guesses.
- Exportable performance reports.
- No guaranteed FPS claims; results must show measurement method and limitations.

### 4. Windows Control
- Review startup applications, publisher, impact, and current state.
- Review background processes with CPU, RAM, and disk usage.
- Explain unfamiliar processes without automatically terminating them.
- Inspect Windows Game Mode and supported power settings.
- Show Windows update and driver status without silently installing updates.
- Protect system-critical and security-related processes.

### 5. Cleanup Studio
- Separate temporary files, application caches, and supported cleanup categories.
- Preview exact selected categories and estimated space before cleanup.
- Show file count, estimated size, skipped items, and actual deleted bytes.
- Skip recent, locked, inaccessible, or unapproved paths.
- Never clean personal documents, downloads, credentials, browser sessions, or game saves.

### 6. Network Check
- Run connection, latency, jitter, and packet-loss checks where supported.
- Show the test destination and duration.
- Keep historical results for comparison.
- Explain that a local test cannot guarantee in-game ping or server quality.
- No hidden DNS, adapter, or router changes.

### 7. Storage Explorer
- Visualize disk usage by folder/category with user-selected scan scope.
- Identify large files without deleting or moving them.
- Show drive capacity, free space, and supported health indicators.
- Exclude sensitive locations by default and request permission before scanning them.

### 8. Alerts and Monitoring
- User-configurable CPU/GPU temperature and resource-use alerts.
- Notify when a selected threshold remains exceeded for a defined period.
- Optional lightweight background monitoring with visible controls.
- Pause, resume, and fully disable monitoring from the app.

## FearlessBoost AI Edition

Planned local-first AI capabilities, subject to hardware, privacy, and licensing validation:
- Explain system telemetry and likely bottlenecks in plain language.
- Build a diagnosis from user-approved hardware and log data.
- Compare game requirements with detected hardware.
- Summarize sanitized crash logs and common error causes.
- Prepare a recommended action plan with benefit, risk, and reversibility.
- Explain benchmark differences and identify likely confounding factors.
- Run with compatible local models where practical; disclose model download size and resource usage.

AI is recommendation-only. It must never execute arbitrary commands, generate unreviewed system scripts, or bypass the shared safety engine.

## Shared safety and trust features

- Exact change preview: current value, proposed value, reason, expected effect, risk, and reversibility.
- Explicit approval for every meaningful system change.
- Action history with timestamps, outcomes, and failure details.
- Backup and rollback for supported settings.
- Post-action verification and honest reporting when verification is unavailable.
- Permission and administrator-state indicators.
- Local-first diagnostics, no hidden telemetry, and clear data-retention controls.
- Accessibility, keyboard navigation, readable contrast, and Turkish/English localization.

## Product experience

- Premium graphite interface with restrained accent color and consistent spacing.
- Sidebar navigation: Overview, Games, Performance, Tools, AI Assistant, History, Settings.
- Compact mode for users who want a smaller monitoring window.
- Clear empty, loading, error, unavailable, and permission-required states.
- Consistent notifications and confirmation dialogs.

## Not planned

- Silent system modification.
- Disabling antivirus, firewall, Windows Update, or essential services to chase benchmark scores.
- Automatic BIOS/firmware flashing, forced overclocking, or voltage changes.
- Deleting personal files to free space.
- Unverified registry packs or random internet tweaks.
- Guaranteed FPS, ping, or latency improvements.
- Mandatory cloud AI or paid per-request API dependency.

Feature status must be updated only after implementation and testing. A feature appearing here does not mean it is already available.
