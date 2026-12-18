![FearlessBoost banner](assets/banner.svg)

# FearlessBoost

**Safety-first Windows PC optimization.**

FearlessBoost is a Windows optimization project built around one simple principle: users should understand and approve every meaningful change made to their PC.

> **Project status:** Early development / planning. This repository documents the product vision, safety model, architecture direction, roadmap, and contribution process. Planned features are not claims of completed implementation.

## Why FearlessBoost?

Many PC optimizers promise speed but provide limited visibility into what they change. FearlessBoost aims to make optimization understandable, measurable, and reversible wherever technically possible.

### Core principles

- **Transparency:** explain each proposed change, expected benefit, and risk.
- **Consent:** never silently apply meaningful changes.
- **Safety first:** use a reviewed allowlist; uncertain actions are not applied.
- **Reversibility:** back up previous settings and support rollback where possible.
- **Verification:** check whether an action succeeded and measure outcomes where practical.
- **Honest performance claims:** no guaranteed FPS gains or fabricated benchmarks.
- **Privacy:** local-first diagnostics; no hidden telemetry.

## Product editions

| Capability | FearlessBoost Lite | FearlessBoost AI |
|---|---|---|
| System monitoring | Planned core feature | Included |
| Safe cleanup and startup management | Planned core feature | Included |
| Game profiles and Windows optimization controls | Planned core feature | Included |
| Preview, approval, history and rollback | Core safety layer | Same safety layer |
| AI-assisted system diagnosis | — | Planned |
| Personalized optimization plans | — | Planned |
| Bottleneck and game-specific analysis | — | Planned |
| AI log/error interpretation | — | Planned |

The AI edition is intended to use local models where feasible. Model compatibility, resource use, licensing, and download size must be evaluated before distribution. No paid API or mandatory cloud AI is part of the current product direction.

## Safety workflow

1. Detect relevant system information.
2. Generate a recommendation from reviewed rules.
3. Validate the action against a strict safety policy.
4. Show the exact proposed change, benefit, and risk.
5. Ask the user for explicit approval.
6. Back up the prior state when supported.
7. Apply only the approved allowlisted action.
8. Verify the result and record an audit entry.
9. Offer rollback when a reliable restore path exists.

**If an action is uncertain, unsupported, or cannot be safely reversed, FearlessBoost should skip it.**

## Planned safeguards

- Never delete personal documents, downloads, game saves, credentials, or user data.
- Never disable antivirus, firewall, Windows Update, or essential Windows services.
- No arbitrary AI-generated shell commands or scripts.
- No automatic BIOS, firmware, or driver flashing.
- No unreviewed registry tweaks or forced overclocking.
- Protect critical Windows processes and user-selected applications.
- Skip locked, inaccessible, or unfamiliar files during cleanup.

## Technology direction

The current prototype direction is a native Windows desktop application using Python, CustomTkinter, and system-monitoring libraries such as psutil. Hardware-specific telemetry may use vendor-supported tools when available. Architecture and implementation may change as the project matures.

## Documentation

- [Features](FEATURES.md)
- [Roadmap](ROADMAP.md)
- [Security model](SECURITY.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Testing strategy](TESTING.md)
- [Contributing](CONTRIBUTING.md)

## Current limitations

This is an unfinished project. Not every item in the feature list is implemented, tested, or available for public use. Compatibility and performance vary by PC configuration. A restore point or backup is not a guarantee that every system change can be reversed.

## Contributions and feedback

Bug reports, safety concerns, feature proposals, and documentation improvements are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md) first.

## License

No open-source license has been selected yet. Until a license is added, all rights are reserved by the project owner; do not assume permission to reuse or redistribute this repository's contents.
