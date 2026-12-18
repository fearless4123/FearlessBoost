# FearlessBoost UI Redesign

## Direction

A premium Windows utility: restrained, precise, and easy to scan. The reference is a modern desktop control panel, not a neon gaming launcher.

## Visual system

- Graphite backgrounds, layered charcoal panels, cool-white text.
- One muted cyan accent for selected navigation and primary actions.
- Soft blue only for secondary data visualization.
- No glow effects, giant gradients, decorative hardware illustrations, or empty hero areas.
- Consistent 8/12/16/24 px spacing rhythm and 10–14 px corner radius.
- Segoe UI, tabular numerals for metrics, sentence-case labels.
- Use simple consistent line icons. Avoid emoji as navigation icons.

## Navigation

Overview · My PC · Optimize · Games · Tools · AI Assistant · History · Settings

Use a fixed left navigation rail. Keep page titles, descriptions, controls, and content aligned to one grid.

## Screen designs

The six individual screen concepts are the visual source of truth for the next implementation pass:

| Screen | Design |
|---|---|
| Overview | [Open design](../assets/ui-overview.svg) |
| Performance Lab | [Open design](../assets/ui-performance.svg) |
| Startup Manager | [Open design](../assets/ui-startup.svg) |
| Game Library | [Open design](../assets/ui-games.svg) |
| AI Assistant | [Open design](../assets/ui-assistant.svg) |
| Activity History | [Open design](../assets/ui-history.svg) |

These are static UI concepts, not screenshots of a running build. Values shown are placeholders and must never be presented as live readings.

## Component rules

- Metric cards: label, value, unit/status, optional short context.
- Tables: stable column widths, readable row height, clear empty state.
- Actions: one primary action per section; secondary actions remain visually quiet.
- Status: use text plus restrained color; never rely on color alone.
- Dialogs: explain the exact change, impact, risk, and recovery path.
- Charts: display units, time range, source, and missing-data state.
- AI: separate observed facts from hypotheses and recommendations.

## Copy

Use the concise premium wording in [UI_COPY.md](UI_COPY.md). Avoid filler, hype, repetitive subtitles, and exaggerated performance claims.

## Responsive behavior

- Desktop-first, minimum supported window size to be defined during implementation.
- At narrower widths, stack metric cards and tables without clipping text.
- Navigation may collapse to icons only when tooltips and accessible labels remain available.
- No horizontal overflow in standard window sizes.

## Implementation order

1. Rebuild the shared shell, typography, colors, and navigation.
2. Implement Overview and My PC using real telemetry.
3. Implement Tools and Games with existing supported operations.
4. Add Performance Lab only after reliable measurement capture is available.
5. Add Activity History and verified rollback support.
6. Add AI Assistant as recommendation-only until the local model and safety pipeline are validated.

## Status

This specification and its six SVG screen concepts are design deliverables. The Python application has not yet been rebuilt to match them. Existing functionality must be inventoried and preserved before UI integration. Public repository contains design documentation only; private source code and executables remain unpublished.
