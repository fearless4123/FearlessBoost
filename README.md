![FearlessBoost banner](assets/banner.svg)

# FearlessBoost

**Safety-first Windows PC optimization.**

FearlessBoost is a Windows optimization project built around one simple principle: users should understand and approve every meaningful change made to their PC.

> **Project status:** Early development / prototype-to-product planning. This repository documents the product vision, safety model, architecture, roadmap, and contribution process. Planned features are not claims of completed implementation.

## Project at a glance

**Visual direction:** restrained graphite surfaces, cool-white typography, and a single muted accent. See the [desktop UI redesign specification](docs/UI_REDESIGN.md).

The visuals below are placed directly in the page, with their explanations immediately underneath. They are product diagrams and concepts, **not screenshots of implemented features**.

## Product editions

![Comparison of the planned Lite and AI editions](assets/editions-overview.svg)

The Lite edition is planned for everyday monitoring and Windows tools. The AI Edition adds local AI-assisted diagnosis and recommendations. Both editions share the same safety engine.

## How optimization works

![Planned safety workflow from detection to verification](assets/optimization-flow.svg)

Every meaningful change should be inspected, explained, previewed, approved by the user, applied, and verified. Supported changes should also have a recovery path.

## Privacy and user control

![FearlessBoost user-control and privacy principles](assets/privacy-principles.svg)

Diagnostics should remain local by default. The app should not make hidden changes, collect undisclosed telemetry, or send private system information to an AI service without clear user choice.

## Product experience concepts

These are explanatory interface concepts, not captures from the running beta.

![Conceptual system monitoring overview](assets/system-overview-concept.svg)

**System Overview concept:** a single place to inspect hardware usage, temperatures when supported, and overall system status.

![Conceptual before and after measurement report](assets/measurement-report-concept.svg)

**Performance report concept:** compare measured results before and after a change, including test conditions and limitations. No guaranteed FPS gains.

## Desktop UI concept

The first desktop UI concept is now available. It shows six coordinated screens in one consistent design system. This is a visual specification for the next application rebuild, not a claim that these screens are already implemented.

![FearlessBoost desktop UI concept](assets/fearlessboost-ui-concept-01.svg)

See [UI Concept 01](docs/UI_CONCEPT_01.md) for screen descriptions and implementation notes.

## Planned application sections

| Section | What it will contain |
|---|---|
| **Overview** | Live hardware dashboard, system status, health indicators, alerts |
| **Games** | Game discovery, per-game profiles, launch and profile status |
| **Performance** | Performance Lab, benchmark history, FPS/frametime comparisons |
| **Tools** | Startup/process review, Cleanup Studio, Storage Explorer, Network Check |
| **AI Assistant** | Local-first diagnosis, game requirement comparison, log explanations |
| **History** | Approved changes, verification results, supported rollback |
| **Settings** | Appearance, language, permissions, monitoring and privacy controls |

These sections are planned product scope, not a claim that all screens or features are implemented. See [FEATURES.md](FEATURES.md) for details and [ROADMAP.md](ROADMAP.md) for the build sequence.

## Product editions

- **Lite:** system overview, game profiles, Windows tools, cleanup, storage and network utilities, and performance measurement.
- **AI Edition:** everything in Lite plus local AI-assisted diagnosis, game requirement analysis, log interpretation, and personalized recommendations.

AI does not get extra system permissions. Both editions use the same safety engine.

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

## Documentation

- [Desktop UI Redesign](docs/UI_REDESIGN.md)
- [UI Copy Guide](docs/UI_COPY.md)
- [Overview screen](assets/ui-overview.svg)
- [Performance Lab screen](assets/ui-performance.svg)
- [Startup Manager screen](assets/ui-startup.svg)
- [Game Library screen](assets/ui-games.svg)
- [AI Assistant screen](assets/ui-assistant.svg)
- [Activity History screen](assets/ui-history.svg)
- [Feature Plan](FEATURES.md)
- [Roadmap](ROADMAP.md)
- [Lite Edition](docs/LITE_EDITION.md)
- [AI Edition](docs/AI_EDITION.md)
- [Development Plan](docs/DEVELOPMENT_PLAN.md)
- [Security Policy](SECURITY.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Beta Status](docs/BETA_STATUS.md)
- [Testing Strategy](TESTING.md)
- [Contributing](CONTRIBUTING.md)

## Current limitations

This is an unfinished project. Not every item described here is implemented, tested, or available for public use. Compatibility and performance vary by PC. No software can promise zero risk or universal FPS gains.

## License

No open-source license has been selected yet. Until a license is added, all rights are reserved by the project owner; do not assume permission to reuse or redistribute this repository's contents.
