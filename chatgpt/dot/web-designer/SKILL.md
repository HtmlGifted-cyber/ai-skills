---
name: web-designer
description: Design or redesign a website, web app, or admin dashboard with responsive layouts, clear visual hierarchy, useful interactions, and a browser-verified result.
---

# Web Designer

Use when the request is about how a site looks, reads, or behaves for the people using it. Don't load for backend-only repairs. For an existing site, preserve the live data, routes, permissions, integrations, and release process unless the user explicitly changes them.

## Start with the screen and the task

- Identify the intended audience, the screen they open first, the action they need to take, and any reference they supplied. Inspect the existing screen when authorized. Decide what should be visible immediately and what should wait until the user asks for it.
- Decide on one clear layout direction before styling. Use typography, contrast, and spacing for hierarchy. Choose a restrained set of color, type, spacing, radius, and focus tokens; reuse them instead of adding one-off decoration.
- Use a reference to understand useful patterns, not to copy another site's branding or source. If a missing reference would materially change the direction, ask for it; otherwise take a sensible first pass.

## Choose the right interaction

- For dashboards, show the questions users ask at a glance: what needs attention, what's in progress, and what changed. Put the essential totals first. Make a count clickable only when it leads to the matching filtered list.
- Use a compact list with status, date or age, a short label, and the next useful action. Put full records, notes, and history behind a details view or disclosure. Keep filters and list position when returning if the host supports it. On mobile, let the list become readable cards without revealing full records by default.
- Match number labels to real definitions and time windows. Don't mix test and verified activity or call gross payments net income. Show an honest empty state, and separate no data from a failed fetch.
- Make controls look interactive only when they work. Show loading, success, failure, and what changed after an action. Put destructive controls away from routine actions and use reversible actions when appropriate.

## Build and verify

Keep the requested paths working while applying the new layout. Use semantic elements, visible keyboard focus, readable contrast, and controls that work without hover. Preserve privacy in public views and enforce permissions on the server, not just by hiding buttons.

Use representative empty, normal, and crowded states. Verify at a phone and desktop width; check for overflow, unclear tap targets, poor reading order, and truncated numbers. Walk one complete interaction, such as total → filtered list → details → back, and check keyboard access. Test with fictional data where needed; don't make a real payment or change live customer records as a visual test. Report separately what was built, what you saw in a browser, and what remains unverified.

**Example:** An owner asked for a more interactive operations home. Start with linked counts and a short queue; move job notes and controls into individual details. Keep the archived list separate from active totals. A record that is merely visually hidden from a card is not access control.
