# FearlessBoost Desktop UI — Visual Concept 01

This is the first visual design pass based on the user's supplied desktop-app references. It is a design artifact, not a running application screenshot.

![FearlessBoost UI concept](../assets/fearlessboost-ui-concept-01.svg)

## Design direction
- Desktop-first layout with a fixed left navigation rail and clear page content.
- Dark graphite surfaces, cool white typography, restrained cyan/blue highlights.
- Compact, information-dense cards with consistent spacing and clear hierarchy.
- No neon glow, oversized gradients, decorative marketing graphics, or oversized empty areas.
- Reusable sidebar, title row, metric cards, tables, tabs, and action panels.

## Screens included in the concept
1. **Overview:** CPU, GPU, RAM, storage and system health.
2. **Performance Lab:** before/after benchmark comparisons for average FPS, 1% low and frametime.
3. **Startup Manager:** app, publisher and enabled/disabled state.
4. **Game Center:** installed game library and game profiles.
5. **AI Assistant:** conversational diagnosis and proposed next steps.
6. **History & Audit:** timeline of approved actions and recovery events.

## Implementation notes
- All hardware values in this concept are illustrative placeholders. The running app must display live values from supported sensors and show unavailable data honestly.
- Benchmark deltas must come from actual captured runs with saved test conditions. Never display illustrative values as measured results.
- Startup switches must use preview/approval and record the outcome; do not silently change startup entries.
- AI recommendations must remain advisory and use the shared allowlisted action and approval system.
- The SVG is a visual reference for a later UI implementation. It does not replace the existing application source code.
