---
name: interactive-virtual-environment-design
description: Design, build, test, and safely integrate explorable virtual rooms, immersive interfaces, spatial dashboards, interactive objects, avatars, navigation, and persistent world state in new or existing applications.
---

# Interactive Virtual Environment Design

Use for a virtual office, studio, campus, lab, gallery, game-like workspace, or other interactive spatial interface. The goal is a usable place, not a flat dashboard decorated with perspective or a collection of unconnected controls. Work with the existing application's contracts and authorized scope.

## 1. Understand the experience first

- Identify the user's purpose, ordinary tasks, existing navigation, device constraints, intended visual reference, and what actually needs to happen when an object is interacted with. Establish a short acceptance walkthrough before implementation.
- Distinguish a visual room, an explorable world, and an operational workspace. Select a suitable rendering technique (accessible DOM/SVG, isometric or perspective canvas, WebGL, or existing engine), not complexity for its own sake. Reuse the available renderer or engine if it fits.
- Create a coherent spatial plan: entrance, destinations, doors or traversal paths, furnishings, focal points, and discoverable interactive objects. Avoid large purposeless empty areas and clutter, and use lighting, depth, scale, and a visual hierarchy that makes rooms recognizable.
- Build meaningful interaction with clear feedback: move or navigate, approach/select an object, inspect or act, enter/exit a room, dismiss a panel, and return to the prior view. A decorative 3D object or a clickable card alone is not proof of an interactive world.

## 2. Preserve existing working systems

Before modifying an existing project:

1. Locate the current source, actual deployed version or local entry point, existing tests, and any project-specific instructions. Read the source; do not reconstruct it from screenshots or assumptions. Record a version or hash and create a recoverable baseline or isolated branch.
2. Map the current presentation layer, navigation, state, services, events, data models, authentication, authorization, persistence, and API or local-process interfaces. Identify the exact component being changed and the ones that must remain intact.
3. Run baseline checks through the user's existing entry point. Record pre-existing failures separately. Inspect dependencies before introducing any new ones, and keep the implementation consistent with the existing stack.
4. Change the smallest coherent set of presentation modules; preserve external interfaces, action signatures, identifiers, permissions, storage schemas, integration settings and unrelated behavior. Add an adapter only when needed, with explicit input/output mapping and contract tests. Do not rewrite, delete, disable or reconfigure working integrations just to make a preview fit.

A separately exported visual redesign is not a replacement for the original application. When merging another developer's work, compare both versions against their common baseline. Preserve the working design and its tested interactions; resolve conflicts intentionally instead of overwriting one tree. Keep laptop/server-only capabilities in the authorized environment. Never embed credentials, personal records, or production data in a delivery or simulated environment.

## 3. Implement in-world interactions

- Define a stable room/zone identifier, coordinates or navigation target, furniture/object identities, actor identity, and supported actions. Separate rendering state from domain and connection state. Preserve the existing data model rather than inventing a competing source of truth.
- Give movement useful constraints: navigable paths, collision or placement boundaries where appropriate, visible exits/landmarks, explicit room transitions, and a predictable camera. Support mouse, keyboard and touch with accessible alternatives; do not trap keyboard focus, hide important controls, or require a particular input device.
- Treat avatars as actors with actual permitted actions. Expose selection, presence, moving to a location, or an interaction panel only when backed by an existing or explicitly implemented action. Show pending, success, failure and unavailable states honestly; do not invent an AI response, worker action, message, or completed operation.
- Map workstations (desk, terminal, phone, noticeboard or similar) to meaningful tools. Keep related information near the interaction, using compact overlays, drawers or panels rather than covering the entire environment with a long dashboard. Provide a visible way to close panels and return to exploration.
- Keep the world inside the containing application when requested. Preserve its existing sidebar/header and routing. Fit the available viewport, avoid accidental outer-page scrolling and horizontal overflow, make the scene resize correctly, and permit intentional, contained scrolling in panels where needed for accessibility. Ensure mobile tap targets and touch controls are usable.
- Persist appropriate visual state, such as current room, camera or selected object, separately from authoritative business records. Restore it after navigating to another application section and returning. Avoid storing secrets or personal data in browser state, and respect user/account boundaries. Handle missing or stale identifiers gracefully.

## 4. Use previews honestly

Use fictional, isolated fixture data when real backend connectivity or records are not authorized or available. Place a simulated adapter behind the same interface where practical and label visible simulated states. A mock action must not be represented as real. Do not alter the production connection or grant extra permissions merely to make a preview appear functional.

When real integration is in scope, verify identity and available permission, preserve the original endpoint/hook/service contracts, and exercise representative read and approved write behavior in a verified sandbox. Do not silently expose a local service, reuse real credentials, contact people, spend money, or publish private content without authorization.

## 5. Test before handoff

Use an actual runnable build, not only a screenshot, concept sketch or test of helper functions.

- Baseline and regression: original routes and workflows still work; unrelated modules, configuration, records, and access boundaries remain unchanged. Compare the final diff to the authorized scope.
- Space and navigation: enter each intended room, traverse a path, activate a door, approach/select an object or avatar, close its panel and return. Check missing objects, invalid destinations and failure states.
- Actions and state: exercise every new control through the real user-facing entry point; verify its resulting state, not just that it was clickable. Test leave/return and reload where required. Verify real integration separately from fixture behavior.
- Layout: test desktop and a narrow mobile viewport, resizing, keyboard and touch equivalents, focus/visibility, and scroll boundaries. No hidden primary action, inaccessible panel, overlapping control, or unwanted page scrolling.
- Reliability: run existing tests and focused new regression/contract tests, inspect errors, and verify the exact candidate build. If a browser, backend, device, or account cannot be tested, state the limitation; do not claim it passed.
- Preserve enough state and source history for recovery. If an integration step breaks a tested visual interaction, fix the mismatch or revert the integration step without discarding the working interface.

## 6. Return a mergeable handoff

Provide the source change (or a narrow patch against the recorded baseline), build/run steps, changed-file list, new or unchanged interface contracts, tests, and exact limitations. Keep simulation-only files, private environment settings, dependencies and generated output clearly separated. Include an installable package or source archive only when requested; verify archive integrity and exclude secrets, unrelated user records, caches and build tools not needed for delivery. Do not substitute the preview's fictional adapter for a working local integration. Preserve the prior working release until the owner authorizes promotion.

A completed interactive world is one where the owner can perform the agreed walkthrough, the existing application still works, and verified results support each completion claim.
