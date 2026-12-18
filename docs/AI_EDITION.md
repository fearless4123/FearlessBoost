# FearlessBoost AI Edition — Product Specification

The AI Edition builds on Lite. It is not a general chatbot and it does not get additional permission to modify Windows. Its role is to interpret PC-specific information and explain reviewed recommendations.

**Status:** planned research and development. Not currently represented as a released feature.

## Intended capabilities

- Explain system health using hardware inventory and user-approved telemetry.
- Interpret CPU, GPU, RAM and storage bottlenecks using evidence and uncertainty.
- Compare a game's requirements with the user's detected hardware.
- Explain sanitized Windows/application logs and error messages.
- Generate personalized optimization plans from a reviewed action catalog.
- Explain before/after measurements and whether an optimization appears useful.
- Build custom scenarios by selecting from safe, reviewed actions.

## Local-first AI

The product direction is to support local open-weight models where practical, avoiding paid per-request API costs and mandatory cloud AI.

Before offering a model, verify its license and redistribution permissions, provenance and integrity, disk/download size, minimum RAM/VRAM/CPU requirements, inference speed and resource use, and offline/data behavior.

Model downloads must be optional, clearly sized, and user-approved. If a PC is unsuitable, AI features should remain unavailable without affecting Lite.

## Safety boundary

AI is a recommender, not an executor. It cannot run arbitrary generated PowerShell, CMD, Python, or registry scripts; bypass the action allowlist or approval; disable Windows security; make unreviewed changes; or claim success without verification.

AI suggestions are converted into structured requests for known actions. The deterministic safety engine validates every parameter and presents the exact change for user approval.

## Development sequence

1. Build a read-only diagnostics schema.
2. Add local model compatibility checks.
3. Evaluate model options, licenses, and performance.
4. Implement retrieval over trusted product documentation and action descriptions.
5. Constrain AI output to a typed recommendation schema.
6. Validate recommendations through the Lite safety engine.
7. Add explainability, uncertainty, and evidence references.
8. Test offline mode, prompt-injection resistance, and resource usage.
9. Release only after privacy and safety review.

AI Edition includes Lite. Both editions use the same action catalog, safety engine, approval dialogs, backups, verification, and rollback behavior.
