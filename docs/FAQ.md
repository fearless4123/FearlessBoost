# Frequently Asked Questions

## Is FearlessBoost ready for public use?
No. The project is in early development. The repository describes the prototype, product direction, safety requirements, and planned work. Features must not be assumed complete unless explicitly marked as implemented and tested.

## Does it guarantee more FPS?
No. Performance depends on hardware, drivers, game updates, background workload, and settings. Any performance claim must be supported by repeatable measurements on a named test system.

## Will it change Windows settings automatically?
The product goal is explicit user approval for meaningful changes. The safety design requires an explanation, a preview, and a supported recovery path before applying changes.

## Does the AI Edition require a paid API?
The current direction is local-first AI to avoid per-request API charges. Model licensing, hardware requirements, download size, and offline behaviour must be verified before any model is selected or bundled.

## Does FearlessBoost collect personal data?
The intended default is local processing and data minimization. The actual data flows must be audited and documented before a public release. Do not upload logs or screenshots containing personal information.

## Which Windows versions and GPUs are supported?
Compatibility is not yet certified. See [Compatibility](COMPATIBILITY.md) for the current validation status.

## Where can I report a bug or request a feature?
Use the repository's GitHub Issues. Remove passwords, tokens, serial numbers, IP addresses, personal paths, and other sensitive information from attachments and logs.
