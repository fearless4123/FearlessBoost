![FearlessBoost banner](assets/banner.svg)

# FearlessBoost

**Safety-first Windows PC optimization.**

FearlessBoost is a Windows optimization project built around one simple principle: users should understand and approve every meaningful change made to their PC.

> **Project status:** Early development / prototype-to-product planning. This repository documents the product vision, safety model, architecture, roadmap, and contribution process. Planned features are not claims of completed implementation.

<p align="center"><img src="assets/logo.svg" alt="FearlessBoost emblem" width="112"></p>

## Project at a glance

**Visual direction:** restrained graphite surfaces, cool-white typography, and a single cyan accent. See the [desktop UI redesign specification](docs/UI_REDESIGN.md) for the planned application-wide refresh.

FearlessBoost is planned as a transparent PC performance workspace. The diagrams below explain the product direction; they are **illustrations, not screenshots of implemented features**.

<p align="center">
  <img src="assets/editions-overview.svg" alt="Comparison of the planned Lite and AI editions" width="100%">
</p>

<p align="center">
  <img src="assets/optimization-flow.svg" alt="Planned safety workflow from detection to verification" width="100%">
</p>

<p align="center">
  <img src="assets/privacy-principles.svg" alt="FearlessBoost user-control and privacy principles" width="100%">
</p>

### Product experience concepts

These are explanatory illustrations, not captures from the running beta.

<p align="center"><img src="assets/system-overview-concept.svg" alt="Conceptual system monitoring overview" width="100%"></p>
<p align="center"><img src="assets/measurement-report-concept.svg" alt="Conceptual before and after measurement report" width="100%"></p>

## The idea

FearlessBoost aims to make PC optimization understandable, measurable, and reversible wherever technically possible. It is designed around two editions:

- **Lite:** practical Windows and gaming tools, system monitoring, safe cleanup, game profiles, and transparent user-controlled settings.
- **AI Edition:** everything in Lite plus local AI-assisted diagnosis, personalized recommendations, bottleneck interpretation, and log analysis.

AI does not get extra system permissions. Both editions use the same safety engine.

## Product editions

| Capability | Lite | AI Edition |
|---|---|---|
| System dashboard and hardware inventory | Planned | Included |
| Game discovery and per-game profiles | Planned | Included |
| Windows/Game Mode and power settings | Planned | Included |
| Startup and process review | Planned | Included |
| Safe cleanup preview and reporting | Planned | Included |
| Action preview, approval, history, rollback | Shared safety foundation | Same foundation |
| AI-assisted diagnostics and bottleneck analysis | — | Planned |
| Personalized optimization plans | — | Planned |
| Game requirement and hardware analysis | — | Planned |
| AI log/error interpretation | — | Planned |
| Local model support | — | Planned, subject to compatibility and licensing |

## What Lite is intended to do

1. **Dashboard:** CPU, RAM, GPU, storage, temperatures when supported, active game, and Windows status.
2. **Game library:** detect supported Steam, Epic, and Riot installations; allow manual path correction; maintain per-game profiles.
3. **Performance Center:** show hardware, BIOS/driver information, power plan, CPU/GPU data, and explain supported settings before changes.
4. **Tools:** review background processes, startup apps, and safe cleanup categories.
5. **Cleanup:** preview selected temporary/cache files, skip recent or locked files, protect personal data, and report actual deleted bytes.
6. **History and recovery:** record approved changes, verify results, and roll back supported settings.
7. **Privacy:** keep diagnostics local by default; no hidden telemetry or mandatory cloud AI.

See the full [Lite Edition specification](docs/LITE_EDITION.md).

## How changes will work

Every meaningful system change should follow this lifecycle:

1. Detect and explain the current state.
2. Recommend a reviewed action.
3. Validate target and parameters against a strict allowlist.
4. Show exact current and proposed values, benefit, risk, and reversibility.
5. Ask for explicit approval.
6. Back up the previous state where supported.
7. Apply only the approved action.
8. Verify the outcome and write an audit entry.
9. Offer rollback where a reliable restore path exists.

If an action is uncertain, unsupported, or cannot be safely reversed, FearlessBoost should skip it.

## What will never be automatic

- Disabling antivirus, firewall, Windows Update, or essential Windows services.
- Deleting personal documents, downloads, credentials, browser sessions, or game saves.
- Executing arbitrary AI-generated scripts or commands.
- BIOS/firmware flashing, forced overclocking, or voltage changes.
- Unreviewed registry packs or unknown system tweaks.
- Killing protected Windows processes or user apps without explicit confirmation.

## AI Edition

The AI Edition is planned as a local-first PC specialist, not a generic chatbot. It should interpret hardware and approved telemetry, explain bottlenecks, compare game requirements, interpret sanitized logs, and assemble plans from reviewed actions. Model compatibility, license, resource usage, and offline operation must be tested before distribution.

Read the [AI Edition specification](docs/AI_EDITION.md).

## How we plan to build it

- Audit the existing prototype and map every UI control to its actual operation.
- Separate read-only monitoring from system-changing code.
- Build the reviewed action catalog and safety validator.
- Add preview, consent, backup, audit, verification, and rollback.
- Stabilize Lite and test on supported Windows/hardware combinations.
- Add repeatable before/after measurement.
- Research local AI only after the Lite safety foundation is reliable.

See the [development plan](docs/DEVELOPMENT_PLAN.md) and [roadmap](ROADMAP.md).

## Beta screenshots

The repository currently includes project branding, but **verified original screenshots from the beta application have not yet been added**. We will publish genuine screenshots captured from the running build, with private information removed. Concept images will always be labeled as concepts, never presented as real beta screens. See [beta status and screenshot checklist](docs/BETA_STATUS.md).

## Documentation

- [Desktop UI Redesign](docs/UI_REDESIGN.md)
- [Lite Edition](docs/LITE_EDITION.md)
- [AI Edition](docs/AI_EDITION.md)
- [Development Plan](docs/DEVELOPMENT_PLAN.md)
- [Features](FEATURES.md)
- [Roadmap](ROADMAP.md)
- [Security Policy](SECURITY.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Beta Status](docs/BETA_STATUS.md)
- [Testing Strategy](TESTING.md)
- [Contributing](CONTRIBUTING.md)

## Current limitations

This is an unfinished project. Not every item described here is implemented, tested, or available for public use. Compatibility and performance vary by PC. No software can promise zero risk or universal FPS gains.

## License

No open-source license has been selected yet. Until a license is added, all rights are reserved by the project owner; do not assume permission to reuse or redistribute this repository's contents.
