---
name: web-designer
description: Design or redesign a website, web app, or admin dashboard with responsive layouts, clear visual hierarchy, useful interactions, and a browser-verified result.
---

# Web Designer

Use when the request is about how a site looks, reads, or behaves for the people using it. Don't load for backend-only repairs. For an existing site, preserve the live data, routes, permissions, integrations, and release process unless the user explicitly changes them.

## Translate the description into a design brief

Treat web design as the combined work of visual design, information structure, interaction, and usability testing. Before building, write a short working brief: **who uses it → what they open it to do → what belongs first → how we know it works**. Use the user's words as constraints, not as CSS instructions.

- **Interpret adjectives as observable decisions.** “Visually appealing” means a deliberate hierarchy, coherent type and spacing, and one main action that looks primary. “Interactive” means a real task path, such as filter a queue, open a job, see feedback after an action, and return to the same place. Animation is optional; working controls aren't.
- **Resolve ambiguity once.** Reuse existing brand choices, representative content, and known preferences. If two plausible interpretations would substantially change the workflow or affect accounts, data, or billing, ask one focused question before building. Otherwise pick the stronger direction, note the assumption briefly, and move.
- **Map the flow before polishing.** Sketch screen order, grouping, navigation, and the most important state change. Include empty, loading, error, and success states where relevant. For an authorized build, use the sketch to guide implementation, not as a substitute for delivering it. Check scope, assumptions, accessibility, and behavior on the same pass instead of making the user request each separately.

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

Use representative empty, normal, and crowded states. For an accessibility target of WCAG 2.2 AA, check at least 4.5:1 contrast for normal text, 3:1 for large text, logical focus order, and visible focus that isn't covered by sticky UI. Check that status isn't conveyed by color alone. Verify reflow at 320 CSS pixels where applicable and use comfortable touch targets. These checks are not a claim of full compliance. Verify at a phone and desktop width; check for overflow, unclear tap targets, poor reading order, and truncated numbers. Walk one complete interaction, such as total → filtered list → details → back, and check keyboard access. Test with fictional data where needed; don't make a real payment or change live customer records as a visual test. Report separately what was built, what you saw in a browser, and what remains unverified.

**Example:** An owner asked for a more interactive operations home. Start with linked counts and a short queue; move job notes and controls into individual details. Keep the archived list separate from active totals. A record that is merely visually hidden from a card is not access control.

## Sources behind this workflow

- [U.S. Bureau of Labor Statistics: Web Developers and Digital Designers](https://www.bls.gov/ooh/computer-and-information-technology/web-developers.htm) for the role: interpreting needs, designing layout and navigation, and testing usability across devices.
- [Design Council: Framework for Innovation](https://www.designcouncil.org.uk/resources/framework-for-innovation/) for discovery, a focused brief, development, and testing before delivery.
- [W3C: WCAG 2.2](https://www.w3.org/TR/WCAG22/) for accessibility criteria. Use the actual criteria for a formal audit rather than relying on this short checklist.
