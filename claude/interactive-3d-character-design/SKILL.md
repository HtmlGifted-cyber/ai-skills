---
name: interactive-3d-character-design
description: Design and integrate believable, interactive 3D characters and avatars for virtual environments, games, spatial workspaces, and AI persona interfaces, including modeling, rigging, animation, performance, accessibility, and existing-code integration.
---

# Interactive 3D Character Design

Use when creating or improving a character or avatar that must look believable in a virtual world and respond meaningfully to navigation, selection, conversation or permitted actions. A static portrait, decorative mesh or floating label is not by itself an interactive character.

## 1. Establish the character and environment

- Identify the character's role, personality, visual style, scale, age range if relevant, clothing, silhouette, expression, camera distance and purpose. Start with the target environment and intended interactions.
- Prefer believable anatomy, natural proportions, recognizable facial features, a consistent art direction, and restrained expression over unnecessary photorealism. Distinguish stylized realism from a realistic human likeness; choose the degree of detail appropriate to the rendering budget and available tools.
- Respect the owner-approved reference, privacy and asset rights. Do not invent a real person's likeness, biometric profile or private attributes. Use authorized images or fictional characters; identify source and license of imported models, textures, animations and other assets.
- Inspect the existing engine, avatar representation, coordinate conventions, lighting, camera, scene graph, asset pipeline and performance budget before selecting a technique. Reuse the project's working character and renderer interfaces when possible.

## 2. Build the visual character

- Establish a coherent body silhouette and natural head, neck, torso, limb and hand proportions. Add enough geometry or approved image-texture detail to remain recognizable at the expected viewing distance. Avoid distorted joints, disconnected appendages, clipping clothing or accessories that obscure important features.
- Design the face with readable, consistent eyes, eyebrows, nose, mouth and expression. Match the visual quality of the environment with coherent materials, colors, shadows and scale. Preserve intentionally stylized or accessibility-driven requirements.
- When an actual model is needed, use the supported mesh/rig pipeline (for example a compatible glTF/GLB asset when appropriate); write procedural or engine-native geometry only when it meets the visual requirements. Do not call a flat sprite a fully rigged 3D model or promise advanced modeling tools that are unavailable.
- If rigged, organize deforming joints and skin weights, sensible pivot/origin, neutral pose, ground contact and compatible coordinate axes. Test deformations in representative poses. Keep reusable skeleton/material conventions consistent across characters.
- For close-up interaction use appropriately detailed assets, readable faces and controlled lighting; for distant characters use reduced detail or impostors if helpful. Prefer bounded texture sizes, efficient meshes and animations, batching/instancing where feasible, and graceful fallback on low-powered hardware.

## 3. Make characters responsive, not merely animated

- Map character identity to a stable authorized application record, not to its display name alone. Separate appearance and animation state from authoritative persona/account state.
- Provide a small, explicit interaction state model, such as idle, walking, waiting, selected, listening, speaking, unavailable and transitioning. Animate natural idle shifts, head/eye orientation, walking or turning, and appropriate gestures only when meaningful. Use transitions between states rather than abrupt resets.
- Use consistent movement speed, scale, orientation, ground contact, path boundaries and collision where appropriate. Avoid sliding feet, teleportation without explanation, jitter, camera clipping and animations that continue while a character is inactive.
- Give selection and action affordances through hit targets, readable labels or focus outlines that work in the actual viewport. A user should be able to approach or select a character, recognize who it is, open the authorized interaction, and close it without losing world state. Provide mouse, keyboard and touch equivalents; don't require precise aiming or animation to convey essential state.
- Bind animations and character actions to actual events or clearly labeled simulation fixtures. For conversational avatars, distinguish listening, thinking, speaking and connection/error states; optional lip or gesture timing must follow the real authorized signal or be explicitly demonstrative. Never invent a completed conversation, message, agent action or connection.

## 4. Integrate safely into existing code

1. Record a versioned baseline; locate actual character, room, navigation, event, messaging, auth, and data interfaces. Run representative existing checks first.
2. Preserve stable IDs, public actions, data and storage contracts, roles/permissions, existing settings and connections. Add or replace a narrowly scoped presentation asset/component or adapter instead of rewriting the working runtime. Preserve the old version and isolate optional new dependencies.
3. If handed another developer's design, compare its source and contract with the current application. Adopt the tested visual work without overwriting functioning integrations. Merge in small reversible steps; use fixture adapters only in isolated previews, never substitute them for a real local or server connection.
4. Keep credentials, real histories, private likeness data and personal information outside shared model files or image metadata. Request authorization before changing public visibility, accessing new data, sending messages or connecting services.

## 5. Verify and hand back

- Visual: inspect actual rendered characters at the intended camera distances and lighting, including front/side/rear views where meaningful. Check scale, silhouette, joint motion, face readability, floor contact, clothing clipping, and performance on the target devices.
- Interaction: exercise the actual scene, movement, selection, conversation panel and approved actions. Confirm the correct character is selected and any resulting location/state is correct. Test error and unavailable states, keyboard/touch alternatives, and returning to the same room.
- Animation: verify idle-to-walk, turn, interaction, and return-to-idle transitions. Respect reduced-motion preferences; use a simpler accessible fallback where needed. Never count animation as proof that a backend action succeeded.
- Regression: run the original project tests and new model/interaction contract tests; verify non-character routes, existing integrations and account boundaries remain unchanged. Test through a real user-facing entry point instead of only inspecting asset files. Clearly state untested devices, engines or integrations.
- Deliver the model/assets, source and changed files, setup/build instructions, dependencies and licenses, test evidence and merge notes. Package only the approved material; exclude unrelated data and secrets. State which actions were simulated and which were verified in an authorized environment.

Use the companion [Interactive Virtual Environment Design](../interactive-virtual-environment-design/SKILL.md) skill for the surrounding world, navigation, persistent state and existing-application workflow.
