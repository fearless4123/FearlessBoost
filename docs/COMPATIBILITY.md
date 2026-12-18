# Compatibility Matrix

This page separates intended compatibility from verified test coverage. A platform is not officially supported until it has passed documented tests.

| Area | Intended coverage | Verification status |
|---|---|---|
| Windows 11 | Primary target | Not yet certified |
| Windows 10 | To be evaluated | Not yet certified |
| NVIDIA GPUs | Hardware monitoring where supported | Not yet certified |
| AMD GPUs | Hardware monitoring where supported | Not yet certified |
| Intel GPUs | Hardware monitoring where supported | Not yet certified |
| Steam / Epic / Riot libraries | Game discovery where paths are accessible | Partial prototype evidence; broad coverage unverified |
| Local AI models | Optional AI Edition capability | Model and hardware matrix not yet selected |

## What a compatibility report must include

- Exact FearlessBoost build and commit.
- Windows edition, version, and build number.
- CPU, GPU, RAM, storage, and driver versions.
- Whether the application was run with standard or administrator permissions.
- Tested features, expected behaviour, actual result, and logs with sensitive data removed.
- Known limitations and reproducible steps for failures.

## Important

Do not infer compatibility from a single successful run. Do not publish a device as supported until repeatable tests have been completed.
