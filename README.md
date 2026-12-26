![FearlessBoost banner](assets/banner.svg)

# FearlessBoost

**Windows performance. Clear control.**

A desktop control center for understanding your hardware, reviewing Windows changes, organizing game profiles, and measuring performance with clear evidence. FearlessBoost is designed to make PC maintenance understandable: every important setting has a reason, every change is reviewed, and every result is reported honestly.

<sub>EARLY DEVELOPMENT · UI CONCEPTS · NOT A RELEASED BUILD</sub>

---

## Overview

The Overview screen brings the essential state of the computer into one place. It is designed to show processor and graphics load, memory usage, storage capacity, supported temperature readings, and the current gaming session without turning the dashboard into a wall of numbers. Each metric should include its unit and a clear label, while unavailable sensors should be identified instead of replaced with estimates. The aim is to let users understand the current state of their PC at a glance and decide whether anything needs attention.

<p align="center"><img src="assets/ui-overview.svg" alt="FearlessBoost Overview screen concept" width="100%"></p>

## Performance Lab

Performance Lab is for measurement and comparison—not one-click promises. Users will be able to save benchmark runs and compare average FPS, 1% low, and frametime when a supported capture method is available. Each run should retain relevant conditions such as game, resolution, graphics preset, capture method, and date, so users can judge whether two results are genuinely comparable. Reports should distinguish measured values from estimates and explain when a result is inconclusive. FearlessBoost will not claim that a setting improved performance unless the recorded measurements support that conclusion.

<p align="center"><img src="assets/ui-performance.svg" alt="FearlessBoost Performance Lab screen concept" width="100%"></p>

## Startup Manager

Startup Manager gives users a readable view of applications configured to launch with Windows. Each entry is intended to show the application name, publisher where known, and current startup state. Users can inspect an entry before changing it, understand what the change affects, and confirm the action explicitly. The app should never disable unknown or protected Windows components automatically. Completed, skipped, and failed changes will be recorded so users can see what happened and review it later.

<p align="center"><img src="assets/ui-startup.svg" alt="FearlessBoost Startup Manager screen concept" width="100%"></p>

## Game Library

Game Library brings supported installed games and their FearlessBoost profiles together. The library is intended to discover supported Steam, Epic Games, and Riot installations, while still allowing manual additions when automatic detection is unavailable. Each game can show its installation status and whether a profile is configured. Before a profile is applied, users should be able to inspect the exact settings it proposes to change, why those settings are relevant, and whether they can be restored. Game files, saves, launchers, anti-cheat components, and unrelated background apps are not to be modified or closed silently.

<p align="center"><img src="assets/ui-games.svg" alt="FearlessBoost Game Library screen concept" width="100%"></p>

## AI Assistant

AI Assistant is planned as a system-aware guide rather than a generic chatbot. It should explain hardware readings, help interpret sanitized error logs, compare a game's requirements with detected hardware, and identify possible causes of performance problems using available evidence. Recommendations should clearly separate observed facts from hypotheses and explain uncertainty where the data is incomplete. The assistant is advisory: it cannot run arbitrary scripts, bypass the approved action catalog, or apply a system change on its own. Where practical, the AI edition will use compatible local models so that core assistance does not depend on paid per-request cloud APIs.

<p align="center"><img src="assets/ui-assistant.svg" alt="FearlessBoost AI Assistant screen concept" width="100%"></p>

## Activity History

Activity History provides a clear record of system changes initiated through FearlessBoost. Each entry is intended to include the action, time, approval state, result, and relevant details such as the previous and new setting. Successful, skipped, failed, and reverted actions should be easy to distinguish. When a supported setting has a verified recovery path, the user can inspect the restore option. History is also a trust feature: it should make it possible to understand exactly what FearlessBoost changed, rather than leaving the user guessing.

<p align="center"><img src="assets/ui-history.svg" alt="FearlessBoost Activity History screen concept" width="100%"></p>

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

The following 23 modules are proposed for FearlessBoost. The first five are the current development priorities; the remaining eighteen are candidates for later evaluation. Every concept follows the same visual language and the non-negotiable ZERO HARM rule. These are design proposals, not implemented or tested features. Values shown in mockups are illustrative placeholders, not live readings or product promises.

> **ZERO HARM is non-negotiable.** Protecting the user's computer and personal data takes priority over performance, convenience, or feature completeness. Prefer read-only inspection. Any supported change must show its exact target, purpose, impact, risk, and recovery path, then require explicit user approval. If safety or reversibility cannot be established, FearlessBoost must not perform the action.

---

## Priority development queue

## 01. Crash & Error Detective — Priority

<p align="center"><img src="assets/feature-crash-error-detective.svg" alt="Crash & Error Detective interface concept" width="100%"></p>

Collects Windows event records and supported crash reports into a readable timeline. It groups application failures, unexpected shutdowns, and system errors, then links each finding to its supporting evidence. Confirmed facts are separated from likely causes. The first version is read-only and does not attempt automatic repairs or change drivers or Windows settings.

**User value:** Helps users understand recurring instability before attempting a repair.

## 02. Disk Space Map — Priority

<p align="center"><img src="assets/feature-disk-space-map.svg" alt="Disk Space Map interface concept" width="100%"></p>

Visualizes used space by drive, folder, and file category. Users can drill into large folders, sort the biggest items, and inspect the scan scope. The first version is read-only: it never deletes, moves, or edits files. Sensitive locations are excluded by default and require permission before scanning.

**User value:** Makes hidden storage consumption understandable without risking user data.

## 03. Smart Application Uninstaller — Priority

<p align="center"><img src="assets/feature-smart-app-uninstaller.svg" alt="Smart Application Uninstaller interface concept" width="100%"></p>

Inventories installed software and uses each program’s supported uninstall method. Afterward, it can identify possible leftover files or registry entries and show their exact locations and reasons for review. Shared runtimes, unknown entries, personal files, and protected Windows components are never removed automatically; each additional cleanup step requires approval.

**User value:** Helps remove unwanted software while making leftover cleanup deliberate.

## 04. Game Save Manager — Priority

<p align="center"><img src="assets/feature-game-save-manager.svg" alt="Game Save Manager interface concept" width="100%"></p>

Detects known save locations only when the game and path can be identified reliably. Users can create named backups and verify their contents. Restore shows the exact destination and warns if newer progress may be overwritten. Saves remain local unless the user explicitly chooses otherwise; there is no silent replacement, deletion, or upload.

**User value:** Protects game progress against accidental loss and reinstall mistakes.

## 05. Game Settings Backup — Priority

<p align="center"><img src="assets/feature-game-settings-backup.svg" alt="Game Settings Backup interface concept" width="100%"></p>

Backs up supported game configuration files such as graphics and control preferences. Users can create named snapshots, compare versions, and inspect changed files. Restoring requires a preview of every target and explicit approval. Executables, anti-cheat components, and unknown files are excluded.

**User value:** Lets players experiment while keeping a safe route back to known settings.

---

## Additional ideas for evaluation

## 06. Dependency Analyzer

<p align="center"><img src="assets/feature-dependency-analyzer.svg" alt="Dependency Analyzer interface concept" width="100%"></p>

Checks supported application requirements for .NET, Visual C++ Redistributables, DirectX, and other documented components. It reports missing, outdated, or uncertain dependencies, explains why they may be needed, and links to official vendor sources. It never silently downloads or installs runtimes.

**User value:** Makes common launch and compatibility problems easier to diagnose.

## 07. File Integrity Checker

<p align="center"><img src="assets/feature-file-integrity-checker.svg" alt="File Integrity Checker interface concept" width="100%"></p>

Calculates cryptographic hashes for user-selected files or supported game installations and compares them with a trusted manifest when available. Results distinguish matching, different, and unverifiable files. A hash mismatch alone is not proof of malware or corruption. The module is read-only and never replaces or repairs files.

**User value:** Provides a transparent way to verify selected files against a known reference.

## 08. Software Inventory

<p align="center"><img src="assets/feature-software-inventory.svg" alt="Software Inventory interface concept" width="100%"></p>

Creates a searchable inventory of installed applications, including available version, publisher, install date, and installation metadata. Users can export a report for troubleshooting or reinstall planning. Unknown publishers and incomplete metadata are labelled neutrally. The inventory does not uninstall, update, or change applications.

**User value:** Gives users a clear record of what is installed on their computer.

## 09. USB & Device History

<p align="center"><img src="assets/feature-usb-device-history.svg" alt="USB & Device History interface concept" width="100%"></p>

Shows currently connected devices separately from available Windows device history. Where exposed, details include device class, manufacturer, model, connection state, and relevant events. It minimizes unnecessary personal identifiers and never disables devices, uninstalls hardware, or changes drivers.

**User value:** Helps users understand connected hardware and investigate unfamiliar device events.

## 10. System Restore Point Manager

<p align="center"><img src="assets/feature-restore-point-manager.svg" alt="System Restore Point Manager interface concept" width="100%"></p>

Displays Windows System Protection status and available restore points. On supported systems, users can request a new restore point after seeing permissions and limitations. Restore points are not a substitute for personal-file backups and cannot guarantee recovery. The app reports when protection is unavailable or creation fails.

**User value:** Makes Windows recovery options easier to inspect before supported changes.

## 11. Hardware Compatibility Center

<p align="center"><img src="assets/feature-hardware-compatibility.svg" alt="Hardware Compatibility Center interface concept" width="100%"></p>

Compares detected system information with published component requirements to assess interface, form-factor, power, memory, and platform considerations where reliable specifications exist. Confirmed facts are separated from assumptions; missing motherboard or PSU data is never guessed. Advisory only: no firmware, voltage, or hardware settings are changed.

**User value:** Reduces guesswork when planning compatible PC upgrades.

## 12. Default Application Manager

<p align="center"><img src="assets/feature-default-app-manager.svg" alt="Default Application Manager interface concept" width="100%"></p>

Shows file types and their current associated applications where Windows exposes the information. To change an association, it guides users through supported Windows settings rather than bypassing OS protections. The current and intended applications are shown clearly; no association is hijacked or silently changed.

**User value:** Makes file-opening behavior easier to understand and manage.

## 13. Windows Update History Analyzer

<p align="center"><img src="assets/feature-update-history-analyzer.svg" alt="Windows Update History Analyzer interface concept" width="100%"></p>

Reviews available Windows update history and highlights failed, repeated, or pending updates with visible error codes and dates. It explains codes using trusted Microsoft documentation where possible and distinguishes recorded failure from confirmed root cause. It never uninstalls, blocks, or forces updates.

**User value:** Turns confusing update history into a clearer troubleshooting report.

## 14. Context Menu Manager

<p align="center"><img src="assets/feature-context-menu-manager.svg" alt="Context Menu Manager interface concept" width="100%"></p>

Inspects supported third-party context-menu entries and shows associated application, publisher, and available metadata. Any disable or restore action must show the exact target, create a backup where supported, and require approval. Windows, accessibility, and security-related shell extensions are protected.

**User value:** Helps reduce third-party context-menu clutter without blanket registry tweaks.

## 15. Scheduled Task Inspector

<p align="center"><img src="assets/feature-scheduled-task-inspector.svg" alt="Scheduled Task Inspector interface concept" width="100%"></p>

Lists scheduled tasks with publisher, trigger, action, and execution details where available. Unknown tasks are not automatically labelled malicious. Windows maintenance and security tasks are protected. It starts as an inspection tool; any future disable action requires safety review, exact preview, backup where possible, and approval.

**User value:** Improves visibility into background automation without blindly disabling tasks.

## 16. Monitor Control Center

<p align="center"><img src="assets/feature-monitor-control-center.svg" alt="Monitor Control Center interface concept" width="100%"></p>

Displays monitor model, active resolution, refresh rate, HDR capability, connection details, and other features exposed by Windows. Only supported settings are offered. Any display-mode change needs a preview and a technically supported timeout/revert path. Unsupported refresh rates and resolutions are never forced.

**User value:** Brings essential display information and safe supported controls together.

## 17. Application Network Activity

<p align="center"><img src="assets/feature-application-network-activity.svg" alt="Application Network Activity interface concept" width="100%"></p>

Shows per-application network usage and available connection metadata where Windows provides it. Users can inspect communicating processes, observed traffic, and collection limits. A connection is not automatically evidence of malware. The module does not block traffic, create firewall rules, change DNS, or reconfigure adapters.

**User value:** Helps users understand which applications use the network and when.

## 18. Battery Health Analysis

<p align="center"><img src="assets/feature-battery-health-analysis.svg" alt="Battery Health Analysis interface concept" width="100%"></p>

For supported laptops, reports design capacity, full-charge capacity, cycle count, and estimated wear when reliable readings are available. Missing values remain unavailable rather than fabricated. It is read-only and does not change charging firmware, battery limits, or power policies. Desktop PCs show that battery reporting is not applicable.

**User value:** Helps laptop owners understand battery condition using available measurements.

## 19. Advanced Windows Settings

<p align="center"><img src="assets/feature-advanced-windows-settings.svg" alt="Advanced Windows Settings interface concept" width="100%"></p>

A searchable catalogue of selected Windows options, showing purpose, current value, and supported management route. Any change must explain impact, risk, and reversibility before approval. Undocumented tweaks, security-sensitive changes, and settings without a verified recovery path are excluded.

**User value:** Makes advanced configuration understandable without random system tweaks.

## 20. Privacy Center

<p align="center"><img src="assets/feature-privacy-center.svg" alt="Privacy Center interface concept" width="100%"></p>

Reviews available Windows privacy controls for camera, microphone, location, and application permissions. It explains what FearlessBoost can inspect and links to the appropriate Windows control. It does not imply complete real-time access monitoring on every Windows version. Permissions are never silently granted or revoked.

**User value:** Makes privacy permissions easier to inspect while leaving control with the user.

## 21. System Change Timeline

<p align="center"><img src="assets/feature-system-change-timeline.svg" alt="System Change Timeline interface concept" width="100%"></p>

Combines FearlessBoost action history with selected Windows records of software installs, removals, and supported configuration events. Each entry identifies whether it was recorded by FearlessBoost or inferred from an OS log. The timeline is transparent about gaps and never promises complete visibility into external changes.

**User value:** Helps users understand when a system issue or configuration change began.

## 22. Duplicate File Finder

<p align="center"><img src="assets/feature-duplicate-file-finder.svg" alt="Duplicate File Finder interface concept" width="100%"></p>

Finds likely duplicates within a user-selected scope, using size as a preliminary filter and cryptographic hashes for content comparison. Results show every matching path and comparison status. Protected locations are excluded by default. The initial module is read-only and never automatically deletes files or assumes same-name files are identical.

**User value:** Identifies redundant storage use while keeping deletion decisions with the user.

## 23. Game & Application Compatibility Checker

<p align="center"><img src="assets/feature-game-app-compatibility.svg" alt="Game & Application Compatibility Checker interface concept" width="100%"></p>

Compares detected CPU, GPU, memory, OS, and storage with published minimum and recommended requirements. Each item is marked met, below requirement, or unknown, with its source where available. Passing requirements does not guarantee a particular FPS or perfectly smooth experience. The check never installs software or changes system settings.

**User value:** Gives users a practical compatibility estimate before installing or buying software.

---

## Shared ZERO HARM requirements

- Prefer read-only inspection and reporting wherever possible.
- Never make a meaningful system or file change without explicit user approval.
- Show exact targets, proposed changes, expected benefit, risk, and reversibility before approval.
- Back up prior state where supported and verify the backup before making a change.
- Offer rollback only when a reliable recovery path has been validated.
- If the target, impact, source, or recovery path is uncertain, do not perform the action.
- Never disable Windows security protections, delete personal data, execute arbitrary AI-generated commands, or alter BIOS, firmware, voltage, or overclocking settings.
- Record actions and report success, failure, skipped work, and verification limits honestly.

## Product status

This catalogue is a planning and design document. It does not mean any of these 23 modules currently exists in the private application. Each idea must be checked against the existing application, technical feasibility, privacy impact, and the security policy before implementation.

## Project status

The images on this page are **design concepts**, not screenshots of a running application. They define the intended layout and visual language. The feature descriptions explain planned behavior; they do not claim that every feature is already implemented or tested.

A first working prototype of the Lite edition is in `fearlessboost/`. [Prototype guide](docs/APP.md) explains how to run it and lists what works and what does not. There is no released or signed build.

- [Feature scope](FEATURES.md)
- [Development roadmap](ROADMAP.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Security policy](SECURITY.md)
- [Testing strategy](TESTING.md)
