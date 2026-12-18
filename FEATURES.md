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

## New feature idea backlog

The following ideas are candidates for future evaluation. They are **not implemented features** and are not committed release promises. The five items in the priority queue are the current first candidates for development; all remaining ideas stay in the backlog.

### Priority queue

1. **Crash and Error Detective**
   - Read Windows event records and supported crash reports.
   - Group application crashes, unexpected shutdowns, and system errors into a readable timeline.
   - Explain likely causes using evidence and label uncertain conclusions.
   - Read-only analysis initially; no automatic repairs or system modifications.

2. **Disk Space Map**
   - Visualize folder and file sizes in an interactive map.
   - Help users inspect large folders and understand storage usage.
   - Show scan scope and permission requirements before scanning.
   - Read-only by default; never automatically delete, move, or modify files.

3. **Smart Application Uninstaller**
   - Inventory installed applications and invoke supported uninstall methods.
   - Identify possible leftover files and registry entries after normal uninstall.
   - Show exact locations and explain each proposed removal.
   - Never remove shared components, unknown entries, personal files, or protected Windows components automatically.
   - Require explicit approval for every removal.

4. **Game Save Manager**
   - Detect save locations for supported games where reliable identification is possible.
   - Create user-requested backups and verify backup contents.
   - Restore a selected backup only after showing the destination and warning about overwriting newer saves.
   - Never silently replace, delete, or upload save files.

5. **Game Settings Backup**
   - Back up supported game configuration files, including graphics and control settings.
   - Keep named snapshots with date and source location.
   - Compare snapshots and restore a selected version with explicit approval.
   - Do not alter game executables or anti-cheat-related files.

### Additional ideas

6. **Dependency Analyzer**
   - Inspect supported application requirements for runtimes and components such as .NET, Visual C++ Redistributables, and DirectX.
   - Identify likely missing or incompatible dependencies using verifiable evidence.
   - Link to official vendor sources; never download or install components silently.

7. **File Integrity Checker**
   - Calculate and compare file hashes for user-selected files or supported game installations.
   - Identify files that differ from a known trusted manifest when one is available.
   - Explain that a hash difference alone does not prove malware or corruption.
   - Read-only; never replace or repair files automatically.

8. **Software Inventory**
   - Create a report of installed applications, versions, publishers, and available installation metadata.
   - Highlight unknown or outdated entries without making automatic changes.
   - Allow export of a user-reviewed inventory.

9. **USB and Device History**
   - Show recognized device information and available Windows connection history.
   - Distinguish currently connected devices from historical records.
   - Avoid collecting or exposing unnecessary personal identifiers.
   - Never disable or uninstall devices automatically.

10. **System Restore Point Manager**
    - Display restore-point availability and relevant Windows protection status.
    - Where supported, let the user request creation of a restore point after explaining limitations.
    - Never imply that restore points guarantee recovery or replace file backups.

11. **Hardware Compatibility Center**
    - Compare detected hardware and supported specifications with published component requirements.
    - Explain compatibility limits and distinguish confirmed specifications from estimates.
    - Do not promise compatibility where vendor information is incomplete.

12. **Default Application Manager**
    - Show file types and the applications currently associated with them where Windows permits.
    - Guide users through supported Windows settings to change defaults.
    - Never hijack file associations or silently change defaults.

13. **Windows Update History Analyzer**
    - Review available update history and identify failed or repeatedly unsuccessful updates.
    - Explain error codes using trusted documentation where possible.
    - Do not uninstall, block, or force updates automatically.

14. **Context Menu Manager**
    - Inspect supported third-party entries in the Windows context menu.
    - Explain the publisher and associated application where known.
    - Any disable/restore action requires exact preview, backup where supported, and approval.
    - Protect Windows and security-related shell extensions.

15. **Scheduled Task Inspector**
    - List scheduled tasks with publisher, trigger, action, and available metadata.
    - Explain unfamiliar tasks without assuming they are malicious.
    - Never disable or delete tasks automatically; protect Windows maintenance and security tasks.

16. **Monitor Control Center**
    - Read supported monitor capabilities, resolution, refresh rate, HDR, and display connection details.
    - Offer only settings supported by the detected display and Windows APIs.
    - Preview display changes and provide a safe timeout/revert path where technically supported.
    - Never force unsupported refresh rates or resolutions.

17. **Application Network Activity**
    - Show per-application network usage and connection metadata where Windows provides it.
    - Clearly state collection limitations and distinguish local observations from threat conclusions.
    - Do not block connections or change firewall rules automatically.

18. **Battery Health Analysis**
    - For supported laptops, report design capacity, full-charge capacity, cycle count, and estimated wear where available.
    - Mark unavailable readings rather than inventing values.
    - Read-only; no charging firmware or power-policy changes.

19. **Advanced Windows Settings**
    - Provide a searchable view of selected Windows configuration options.
    - Explain purpose, current value, expected impact, and reversibility before any supported change.
    - Exclude undocumented tweaks and security-sensitive changes that cannot be safely validated.

20. **Privacy Center**
    - Review available camera, microphone, location, and application permission settings.
    - Show the relevant Windows control and guide users to supported settings.
    - Do not silently revoke permissions or interfere with security controls.

21. **System Change Timeline**
    - Present available records of software installations, removals, and supported configuration changes.
    - Distinguish events observed by FearlessBoost from events inferred from Windows logs.
    - Never claim complete monitoring of changes that occurred outside the app.

22. **Duplicate File Finder**
    - Identify likely duplicate files using size and cryptographic hashes within a user-selected scan scope.
    - Show every candidate and its location before any action.
    - Read-only by default; no automatic deletion and no scanning protected locations without permission.

23. **Game and Application Compatibility Checker**
    - Compare detected system specifications with published minimum and recommended requirements.
    - Explain missing, insufficient, or unknown requirements individually.
    - Avoid guaranteeing that a game will run smoothly based only on specifications.

## Shared safety requirements for every proposed module

- **ZERO HARM is non-negotiable:** protecting the user's computer takes priority over optimization or convenience.
- Prefer read-only inspection and reporting wherever possible.
- Never perform a meaningful system or file change without explicit user approval.
- Show exact targets, proposed changes, expected benefit, risks, and reversibility before approval.
- Back up prior state when supported and verify the backup before making a change.
- Provide rollback only when a reliable recovery path has been validated; never promise rollback where it cannot be guaranteed.
- If a target, impact, source, or recovery path is uncertain, do not perform the action.
- Never disable Windows security protections, delete personal data, execute arbitrary AI-generated commands, or alter BIOS/firmware/voltage settings.
- Record actions and report success, failure, skipped work, and verification limits honestly.

Ideas in this backlog must be reviewed against the security policy, technical feasibility, privacy impact, and testing requirements before implementation. A backlog entry is not evidence that the feature exists.
