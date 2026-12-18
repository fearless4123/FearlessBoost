# FearlessBoost Editions — Lite and AI Edition

FearlessBoost is planned in two editions. **Lite** provides the core PC monitoring and user-controlled Windows tools. **AI Edition** includes everything in Lite and adds local AI-assisted analysis and recommendations.

Both editions use the same safety engine. AI does not receive extra permission to change Windows, and core safety, transparency, approval, backup, and recovery behavior are not paywalled.

**Status:** product comparison and specifications. This is the intended product scope, not a statement that the features are already implemented or released.

## Edition comparison

| Capability | Lite | AI Edition |
|---|:---:|:---:|
| System dashboard and supported live readings | ✓ | ✓ |
| Hardware and Windows information | ✓ | ✓ |
| Game library and per-game profiles | ✓ | ✓ |
| Startup application review | ✓ | ✓ |
| Process and background-app review | ✓ | ✓ |
| Cleanup Studio with preview and result report | ✓ | ✓ |
| Storage Explorer | ✓ | ✓ |
| Network Check | ✓ | ✓ |
| Performance Lab and benchmark comparison | ✓ | ✓ |
| Activity History | ✓ | ✓ |
| Approval before meaningful system changes | ✓ | ✓ |
| Backup and rollback for supported settings | ✓ | ✓ |
| AI-assisted system diagnosis | — | ✓ |
| Evidence-based bottleneck explanations | — | ✓ |
| Game requirement comparison | — | ✓ |
| Sanitized log and error explanation | — | ✓ |
| Personalized recommendations from reviewed actions | — | ✓ |
| Local model selection and management | — | ✓ |
| AI explanation of benchmark differences | — | ✓ |

## Lite — Essential control

Lite is intended for users who want to understand their PC and manage supported settings without an AI model. It focuses on a reliable system overview, game profiles, startup and process review, cleanup previews, storage and network utilities, and performance measurement where capture is supported.

Lite should remain useful on its own. It does not require a cloud account or paid AI API. Hardware readings depend on supported sensors and drivers, and unavailable values must be labelled clearly.

### Planned Lite modules

- **Overview:** CPU, GPU, memory, storage, supported temperatures, and current session.
- **My PC:** hardware inventory, Windows version, and supported device details.
- **Optimize:** reviewed recommendations with current/proposed values, risk, and reversibility.
- **Games:** supported game discovery and per-game profiles.
- **Tools:** startup review, process inspection, cleanup, storage analysis, and network tests.
- **Performance Lab:** recorded benchmark sessions and comparisons when reliable capture is available.
- **History:** local record of approved actions, outcomes, and supported restore options.
- **Settings:** appearance, language, monitoring, permissions, and privacy preferences.

## AI Edition — Additional intelligence

AI Edition includes every Lite capability. Its additional value is helping users interpret the information already available to FearlessBoost. It is planned to explain possible CPU, GPU, memory, and storage bottlenecks; compare detected hardware with game requirements; interpret sanitized error logs; and explain measured differences between benchmark runs.

The product direction is local-first AI using compatible open-weight models where licensing, hardware requirements, performance, and privacy behavior can be validated. Model downloads will be optional and their size and resource requirements disclosed. If a computer cannot run a suitable model, the AI features should remain unavailable without affecting Lite.

### Planned AI capabilities

- Explain system health using hardware inventory and user-approved telemetry.
- Separate measured facts from possible causes and uncertain hypotheses.
- Compare a game's requirements with detected hardware.
- Explain sanitized Windows and application logs.
- Prepare personalized plans using only reviewed actions.
- Explain before/after benchmark results and possible confounding factors.
- Offer local model selection and management, subject to license and compatibility checks.

## Shared safety and privacy

| Protection | Lite | AI Edition |
|---|:---:|:---:|
| Explicit approval for system changes | ✓ | ✓ |
| Strict allowlist of supported actions | ✓ | ✓ |
| Preview of exact change and expected impact | ✓ | ✓ |
| Backup before supported changes | ✓ | ✓ |
| Verification and action history | ✓ | ✓ |
| Rollback where a reliable restore path exists | ✓ | ✓ |
| No arbitrary command execution | ✓ | ✓ |
| No silent security-feature changes | ✓ | ✓ |
| Local-first diagnostics and clear data controls | ✓ | ✓ |

AI is a recommender, not an executor. It cannot run arbitrary generated PowerShell, CMD, Python, or registry scripts; bypass the action allowlist; disable Windows security; or claim success without verification. AI suggestions are converted into structured requests for known actions and validated by the same deterministic safety engine used by Lite.

## Availability and implementation status

All items above are planned capabilities. They become available only after implementation, compatibility checks, safety testing, and release validation. The edition names describe product scope, not current feature availability.
