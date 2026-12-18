# Roadmap

The roadmap is safety-led. Dates and release numbers are not promised until scope and testing are stable.

## Phase 0 — Project foundation
- [x] Create public project repository.
- [x] Document product vision and safety principles.
- [x] Define Lite and AI edition boundaries.
- [ ] Confirm product name, visual identity, and license.
- [ ] Establish issue templates and release process.

## Phase 1 — Prototype stabilization
- [ ] Inventory existing prototype features and dependencies.
- [ ] Separate monitoring from system-changing operations.
- [ ] Review every cleanup category and process-management action.
- [ ] Add consistent preview/approval dialogs.
- [ ] Add reliable audit history.
- [ ] Add backup and rollback for supported settings.
- [ ] Add clear failure and skipped-action reporting.

## Phase 2 — Lite safety release
- [ ] Validate supported Windows versions.
- [ ] Complete hardware monitoring fallbacks.
- [ ] Implement safe startup and game profile management.
- [ ] Implement conservative cleanup with actual deletion accounting.
- [ ] Add automated unit and integration tests.
- [ ] Test on clean Windows installations and varied hardware.
- [ ] Publish a signed, reproducible release only after validation.

## Phase 3 — Measurement and quality
- [ ] Establish repeatable before/after measurement methodology.
- [ ] Record configuration and test conditions.
- [ ] Detect failed or ineffective optimizations.
- [ ] Improve accessibility, localization, and error reporting.
- [ ] Add update integrity and release verification.

## Phase 4 — AI Edition research
- [ ] Evaluate local model options, licenses, and redistribution terms.
- [ ] Define minimum hardware and storage requirements.
- [ ] Test memory, CPU, GPU, and VRAM impact.
- [ ] Build a recommendation-only AI interface.
- [ ] Enforce the same reviewed action catalog and approval flow.
- [ ] Validate offline operation and privacy behavior.

## Phase 5 — Public beta
- [ ] Publish installation and recovery instructions.
- [ ] Create a supported-hardware matrix.
- [ ] Run a structured beta and collect consent-based feedback.
- [ ] Resolve high-severity safety and reliability issues.
- [ ] Publish known limitations and release notes.

## Release gates

No phase is complete until critical safety tests pass, failure behavior is documented, user approval is enforced, backup/rollback is verified where promised, and documentation matches the implementation.

See [FEATURES.md](FEATURES.md) for planned product scope.
