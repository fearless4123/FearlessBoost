# Feature Plan

This document separates the product vision from the current implementation. Unless explicitly marked otherwise, items below are **planned**, not guaranteed or released.

## FearlessBoost Lite

### Monitoring
- CPU, GPU, memory, and storage activity overview.
- Hardware and Windows system information.
- Clear indication when a metric is unavailable or estimated.

### Windows and gaming tools
- Startup application review and user-controlled enable/disable.
- Game Mode status and supported Windows gaming settings.
- Per-game profiles and user-selected preferences.
- Power plan visibility and carefully scoped controls.
- Process overview with protected-process safeguards.

### Cleanup
- Explicitly selected temporary/cache categories only.
- Preview candidate files and estimated size before deletion.
- Skip files that are recent, locked, inaccessible, or outside approved paths.
- Never target personal folders, browser passwords, cookies, sessions, or game saves.
- Report actual successfully removed bytes, not estimated folder-size differences.

## FearlessBoost AI Edition

Planned AI capabilities, subject to hardware, privacy, and licensing validation:
- Local AI-assisted system diagnosis.
- Personalized plans based on actual hardware and observed telemetry.
- CPU/GPU/RAM/storage bottleneck interpretation.
- Game-specific recommendations.
- Interpretation of application and system logs.
- Before/after result explanations.
- Custom scenarios built from reviewed, allowlisted actions only.

AI must never directly execute arbitrary commands. It may explain and prioritize reviewed actions, but the same safety engine and user-approval workflow applies to every action.

## Shared safety foundation

Both editions must share the same safety engine. AI features must not bypass allowlisted action definitions, validation, protected-resource checks, preview, explicit approval, backup, audit logging, or post-action verification.

## Not planned

- Silent system modification.
- Disabling security controls to gain benchmark scores.
- Automatic BIOS/firmware flashing.
- Deleting personal files to free space.
- Unverified registry packs or random internet tweaks.
- Guaranteed FPS or latency improvements.
- Mandatory cloud AI or paid per-request API dependency.

Feature status must be updated only after implementation and testing. A feature appearing here does not mean it is already available.
