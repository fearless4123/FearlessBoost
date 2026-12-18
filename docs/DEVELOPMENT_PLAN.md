# Development Plan — From Prototype to Product

This plan explains how the project is intended to move from the current prototype to a dependable Windows application.

## Stage A — Audit what already exists

The prototype has been described as a Python/CustomTkinter desktop app using psutil and Windows integrations. Existing UI areas include Panel, Oyunlar, Performans, and Araçlar.

Audit tasks:
- Map each button to the exact function it calls.
- Classify every operation as read-only or system-changing.
- Inspect subprocess, PowerShell, registry, process, and file operations.
- Identify hard-coded paths and assumptions.
- Check exception handling and logging.
- Identify operations lacking confirmation, backup, verification, or rollback.
- Document actual behavior separately from planned behavior.

No public source release until this audit is complete.

## Stage B — Establish a safe core

Create independent modules for inventory (read-only system discovery), telemetry (CPU/memory/GPU/disk sampling), games (launcher discovery and profiles), actions (reviewed action definitions and executors), safety (validation and approval), recovery (backups and rollback), audit (local history and verification), UI, and tests.

The interface must not invoke privileged operations directly.

## Stage C — Make every action explainable

Every proposed action needs a stable ID and version, target and parameters, current and proposed values, expected benefit and risk, required permission, backup and rollback behavior, and verification method. Show this before asking for approval.

## Stage D — Stabilize Lite

Prioritize reliable dashboard readings, read-only game discovery, safe game profiles, startup and process review, conservative cleanup, preview/approval/audit/rollback, installer and update integrity, and compatibility/regression testing.

## Stage E — Add measurement

Build repeatable tests for game launch/loading times, frame rate and frame-time distributions, CPU/GPU/RAM utilization, and thermal/power conditions. Keep settings, scenes, drivers and background workloads consistent. Report uncertainty and avoid promising universal gains.

## Stage F — Research AI Edition

Start only after Lite's safety engine is stable. Add local model selection, resource checks, diagnostics interpretation, and recommendation generation without giving the model execution privileges.

A feature is not complete merely because its button works. It must be documented, tested for failure cases, checked for unintended side effects, and verified on supported Windows configurations.
