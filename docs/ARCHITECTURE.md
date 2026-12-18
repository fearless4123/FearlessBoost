# Architecture Direction

This document describes the intended architecture. It is a design direction, not a claim that every component is already implemented.

## High-level layers

1. **Presentation** — dashboard, monitoring views, game profiles, action previews, history, and settings.
2. **System inventory** — read-only collection of OS, hardware, process, and supported telemetry information.
3. **Recommendation** — deterministic rules in Lite; optional local AI interpretation in AI Edition.
4. **Safety policy engine** — allowlist, parameter validation, protected resources, risk classification, and approval enforcement.
5. **Action executor** — narrowly scoped Windows operations with least privilege.
6. **Backup and rollback** — capture previous state and restore supported changes.
7. **Verification and audit** — verify outcomes and record success, failure, or skipped actions.

## Critical trust boundary

The recommendation layer must not call privileged system APIs directly. All changes must pass through the safety policy engine and action executor. AI is an untrusted recommender, never an authority.

## Suggested action contract

Each action definition should include a stable identifier and version, human-readable explanation, exact target and validated parameters, expected benefit and risk, required permission level, backup strategy, rollback strategy or explicit non-reversible status, verification procedure, and audit metadata.

## Data and privacy

- Prefer local processing.
- Do not collect or transmit telemetry by default.
- Redact personal information from diagnostic logs.
- Keep settings and history in user-scoped storage with appropriate permissions.
- Make future network or model-download behavior explicit and opt-in.

## Current prototype direction

The existing prototype has been described as a Python desktop app using CustomTkinter and psutil, with Windows-specific integrations. The implementation should be audited against this architecture before any public source release.
