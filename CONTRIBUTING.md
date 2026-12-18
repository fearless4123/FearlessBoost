# Contributing

Thank you for your interest in FearlessBoost.

The project is early in development. Contributions should support transparency, reliability, and user control.

## Before contributing

- Read [SECURITY.md](SECURITY.md).
- Check [ROADMAP.md](ROADMAP.md) and existing issues.
- Discuss large changes before investing significant work.
- Do not submit secrets, personal data, proprietary files, or copyrighted assets without permission.

## Safety requirements

Any change that can modify Windows state must use a narrowly scoped reviewed action, validate inputs and targets, respect protected resources, show the exact proposed change, require explicit approval, back up prior state when possible, verify and log the result, and provide rollback when reliable.

AI output must never be executed as arbitrary code or commands.

## Pull requests

Include the problem and proposed solution, affected Windows versions and hardware, tests and results, screenshots for UI changes with private information removed, and risks/failure modes/rollback behavior for system-changing features.

Keep pull requests focused. Update documentation whenever behavior changes.

## Issues

Use clear reproduction steps, expected and actual behavior, app version, and sanitized logs. Never post passwords, tokens, recovery codes, or private system information.
