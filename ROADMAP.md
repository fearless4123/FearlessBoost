# Roadmap

The roadmap is safety-led. Dates and release numbers are not promised until scope and testing are stable. Checklist items describe planned work unless checked after implementation and verification.

## Phase 0 — Project foundation
- [x] Create public project repository.
- [x] Document product vision and safety principles.
- [x] Define Lite and AI edition boundaries.
- [x] Publish the initial visual identity and desktop UI direction.
- [ ] Establish issue templates and release process.
- [ ] Select and document the project license.

## Phase 1 — Prototype stabilization
- [ ] Inventory existing prototype features and dependencies.
- [ ] Separate monitoring from system-changing operations.
- [ ] Review every cleanup category and process-management action.
- [ ] Add consistent preview/approval dialogs.
- [ ] Add reliable audit history.
- [ ] Add backup and rollback for supported settings.
- [ ] Add clear failure and skipped-action reporting.

## Phase 2 — Core Lite experience
- [ ] Rebuild the application shell and navigation.
- [ ] Complete the System Overview dashboard and sensor fallbacks.
- [ ] Complete Game Center discovery and per-game profiles.
- [ ] Implement Windows startup and process review.
- [ ] Implement Cleanup Studio with preview and actual deletion accounting.
- [ ] Add Storage Explorer in read-only mode.
- [ ] Add Network Check with documented test conditions.
- [ ] Add configurable monitoring alerts.

## Phase 3 — Performance Lab and trust
- [ ] Implement repeatable benchmark sessions.
- [ ] Record FPS, 1% low, frametime, and test conditions where supported.
- [ ] Add before/after comparisons and exportable reports.
- [ ] Add action history, verification, and supported rollback.
- [ ] Add permission indicators, accessibility, and localization.
- [ ] Test on clean Windows installations and varied hardware.

## Phase 4 — Lite release readiness
- [ ] Validate supported Windows versions.
- [ ] Complete automated unit and integration tests.
- [ ] Run safety tests for every system-changing action.
- [ ] Publish installation and recovery instructions.
- [ ] Create a supported-hardware matrix.
- [ ] Publish a signed, reproducible release only after validation.

## Phase 5 — AI Edition research
- [ ] Evaluate local model options, licenses, and redistribution terms.
- [ ] Define minimum hardware, storage, RAM, and VRAM requirements.
- [ ] Measure local model impact on CPU, GPU, memory, and gaming.
- [ ] Build a recommendation-only AI interface.
- [ ] Add game requirement comparison and sanitized log explanation.
- [ ] Enforce the same reviewed action catalog and approval flow.
- [ ] Validate offline operation and privacy behavior.

## Phase 6 — Public beta and iteration
- [ ] Capture genuine screenshots from the running application.
- [ ] Run a structured beta and collect consent-based feedback.
- [ ] Resolve high-severity safety and reliability issues.
- [ ] Publish known limitations and release notes.
- [ ] Prioritize improvements using reproducible user reports.

## Release gates

No phase is complete until critical safety tests pass, failure behavior is documented, user approval is enforced, backup/rollback is verified where promised, and documentation matches the implementation.

See [FEATURES.md](FEATURES.md) for the planned product scope.
