# FearlessBoost Lite — Product Specification

FearlessBoost Lite is the free, practical Windows optimization edition. Its purpose is to give users a clear view of their PC and a safe way to manage a limited set of supported Windows and gaming settings.

**Status:** product specification. This document describes the intended edition; not every capability is currently implemented or ready for release.

## 1. First launch and system profile

On first launch, Lite should identify Windows version/build, CPU, RAM, storage and graphics adapter; check which telemetry sources are available; show whether it has standard or administrator permissions; explain why elevated permission may be needed; and create a local profile without uploading system information. No optimization should run during first launch.

## 2. Dashboard

Planned cards:
- CPU usage and temperature when a trustworthy sensor is available.
- RAM usage and available memory.
- GPU usage, temperature, clock and VRAM when supported.
- Disk activity and free storage.
- Active game and current profile.
- Windows power plan and Game Mode status.

Unavailable values must say **Not available**, not display fabricated readings. Sampling should be configurable and resource-conscious.

## 3. Game library and profiles

The game library should detect supported games from known Steam, Epic Games and Riot installation locations, allow users to manually add or correct a path, avoid scanning unrelated personal folders, and show each game's executable and profile status.

A profile may contain supported settings such as user-selected process priority with conservative defaults, Windows graphics preference for a selected executable where supported, Game Mode status, selected power-plan preference, and optional background-app reminders.

The app must not kill Discord, Spotify, launchers, anti-cheat, voice chat, accessibility software, or other apps automatically. Any process-management feature must show the exact process, explain the impact, and require confirmation. Protected processes must never be offered as targets.

## 4. Performance Center

This is a diagnostic and settings page, not a magic "boost everything" button.

Planned sections:
- Hardware and Windows summary.
- Power plan inspection.
- CPU power settings with clear explanation.
- GPU telemetry and supported graphics preference.
- BIOS and driver information as read-only information.
- Recommendations with reason, risk, and reversibility.

No automatic BIOS/firmware update, driver installation, voltage change, overclock, or undocumented registry pack.

For each setting change, show current value, proposed value, why it may help, possible downside, reversibility, and required permission.

## 5. Tools and cleanup center

### Background applications
Show running processes with readable names and publishers where available. Distinguish user apps from Windows/system processes. Explain that closing an app may interrupt downloads, calls, sync, or unsaved work. Never terminate protected or critical processes. Ask for confirmation before ending a process.

### Safe cleanup
Initial allowed categories may include the current user's temporary directory, Windows temporary directory only when permissions and safety checks pass, selected browser cache directories (never cookies, passwords, sessions, or browsing history), and crash dump files only after explicit selection and explanation.

Before cleanup, list categories and paths, show estimated reclaimable space and age/safety filters, and require explicit selection and confirmation. After cleanup, report bytes actually deleted, skipped/locked files and errors. Never claim estimated space as actual reclaimed space.

## 6. Settings, history, and recovery

Planned settings include launch behavior, theme, telemetry refresh interval, notifications, game profile defaults, backup/history location, and export of a sanitized diagnostic report.

Every system-changing action should create a local audit entry with timestamp, action, prior value, new value, approval, result, and rollback availability. Sensitive data should not be logged.

## 7. How Lite will be built

1. Inventory current prototype code and dependencies.
2. Separate read-only monitoring from write-capable operations.
3. Create a typed catalog of supported actions.
4. Build the safety validator and protected-resource rules.
5. Build preview and approval dialogs.
6. Implement backups and rollback for supported settings.
7. Add post-action verification and audit history.
8. Test cleanup and process management in disposable Windows test environments.
9. Package and sign only after repeatable tests pass.

## 8. Lite exclusions

Lite will not include local AI model management, AI log interpretation, AI-generated custom optimization plans, or cloud AI services. Core safety, transparency, and rollback must never be paywalled.
