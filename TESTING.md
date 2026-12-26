# Testing Strategy

Testing must prioritize preventing harmful system changes over maximizing benchmark scores.

## Unit tests
- Allowlist and parameter validation.
- Protected process and path checks.
- Cleanup age and path filters.
- Byte accounting for successfully deleted files.
- Backup/restore serialization.
- Audit log integrity and error handling.

## Integration tests
- Windows system information collection.
- Hardware telemetry availability and fallback behavior.
- Startup entry discovery without unintended modification.
- Game profile read/write behavior.
- Power plan inspection and supported setting changes.
- Cleanup with locked, recent, inaccessible, and nested files.

## Safety tests
- Personal folders are never cleanup targets.
- Symlinks/reparse points are not followed.
- Critical processes cannot be terminated through normal UI actions.
- Real-time protection, the firewall, Windows Update, User Account Control and Tamper Protection cannot be disabled by any action.
- Other protections can be lowered only by a single action with its own consent, never as part of a set.
- AI-generated arbitrary commands are rejected.
- No system-changing action runs without explicit approval.
- Failed operations are reported accurately.
- Rollback restores recorded prior values where supported.

## Manual test matrix

Test supported Windows builds, NVIDIA/AMD/Intel graphics where available, missing telemetry tools, standard and administrator contexts, low-memory systems, and systems with common game launchers installed and absent.

## Performance measurement

Any performance claim should record exact hardware and driver versions, Windows and game versions, graphics settings, test scene and duration, repeated runs and variability, background workload, and power state. Do not claim causal FPS improvement from a single uncontrolled measurement.

## Release criteria

- No known critical safety defect.
- Safety tests pass on supported configurations.
- User-facing descriptions match actual behavior.
- Installer and uninstaller behavior are tested.
- Release artifact integrity is verifiable.
- Known limitations are documented.
