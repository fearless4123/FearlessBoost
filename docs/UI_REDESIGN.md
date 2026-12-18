# FearlessBoost UI Redesign

## Design direction

**Goal:** Replace the current prototype's visual language with a calm, premium, restrained desktop experience. The interface should feel like a polished Windows utility, not a gaming RGB dashboard.

### Visual principles
- Graphite / charcoal surfaces with a soft cool-white text hierarchy.
- One restrained cyan accent for primary actions and selected navigation.
- No neon glow, oversized gradients, decorative hardware imagery, or excessive borders.
- Consistent spacing, alignment, corner radius, and typography.
- Clear information hierarchy; important values first, technical detail second.
- Native-feeling controls with visible focus, hover, disabled, and loading states.
- Compact but breathable layouts; no unnecessary empty panels or clutter.

### Brand tokens

| Token | Value | Use |
|---|---|---|
| App background | `#10161C` | Main window |
| Sidebar | `#121B22` | Navigation |
| Surface | `#19232B` | Cards and panels |
| Elevated surface | `#202D36` | Hover and nested panels |
| Primary text | `#EDF3F6` | Headings and key values |
| Secondary text | `#A4B3BC` | Descriptions |
| Muted text | `#71838E` | Metadata |
| Accent | `#68C6E3` | Primary action and selection |
| Success | `#55B894` | Confirmed healthy state |
| Warning | `#D8A85B` | Caution |
| Danger | `#D47777` | Destructive / failure state |

### Typography
- Use Segoe UI on Windows, with a clean sans-serif fallback.
- Page title: 25–28 px, semibold.
- Section title: 15–17 px, semibold.
- Body: 13–14 px.
- Metadata: 11–12 px.
- Large metrics: 28–34 px, semibold; use tabular numerals.

## Application structure

### Global shell
- Left navigation rail, approximately 220 px wide.
- Small monogram and wordmark at the top.
- Four primary sections: Overview, Games, Performance, Tools.
- Bottom area for app version and permission state.
- Main content uses a consistent page header and content grid.
- Persistent bottom status line for current app state and background activity.

### Overview
- Header: “Overview” with a short system-status sentence.
- Three compact metric cards: CPU, Memory, GPU.
- One wider “System health” panel for temperatures and storage where available.
- One “Gaming status” panel for detected active game and profile state.
- No fake benchmark scores or decorative charts without real telemetry.

### Games
- Left column: detected game library with search and scan controls.
- Right panel: selected game's path, detection source, and supported profile options.
- Empty state explains how to scan or add a folder.
- Clearly distinguish detected data from settings that can actually be applied.

### Performance
- Hardware summary cards and Windows power/game mode status.
- Recommendations grouped by safe, review-needed, and unavailable.
- Every change opens a preview with current value, proposed value, expected benefit, risk, and rollback support.
- Never use a single “boost everything” button for unreviewed changes.

### Tools
- Separate process review, startup review, and cleanup.
- Process actions require explicit selection and confirmation.
- Cleanup begins with a preview of exact categories and file counts/bytes.
- Protect personal files, sessions, credentials, and recent files.

## Interaction rules
- Primary action: filled cyan button; secondary action: neutral outlined/tonal button.
- Destructive actions: neutral until final confirmation; use danger styling only at confirmation.
- Use short labels and plain language.
- Show loading and error states instead of silently failing.
- Keep keyboard navigation and readable contrast.
- Avoid emojis as the main navigation icon set; use a consistent simple line icon family.

## Implementation status
This is the approved visual direction for the redesign. It is a design specification, not evidence that the current desktop prototype has already been rebuilt. The source code and executable remain unpublished while the UI is being revised and tested.
