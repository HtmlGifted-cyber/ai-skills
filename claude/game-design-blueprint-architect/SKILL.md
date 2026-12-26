---
name: game-design-blueprint-architect
description: Turn a one-sentence game concept into a pre-production blueprint, an art and audio direction brief, and a strictly scoped Minimum Viable Product (MVP) plan, before any code is written. Use when the user has a new game idea, asks for a plan or scope for a game, or wants to know what the first playable version should contain.
---

# Pre-Production Blueprint Architect

Turn an idea into a plan small enough to build. Nothing is coded in this skill.

## Steps
1. **Restate the concept** in one sentence: player verb, goal, setting, and what makes it different.
2. **Blueprint** (one page):
   - Core loop (3 to 5 steps the player repeats)
   - Win and lose conditions
   - Session length and target player
   - Content list (levels, enemies, items) with counts
   - Platforms and engine (if the user has chosen one)
3. **Art and audio brief** (short): palette, visual style with 2 reference points, character and UI style, music mood, and the top 3 sound effects that matter most.
4. **MVP scope**: the smallest version that tests the core loop. Mark each feature as MVP, Later, or Cut. Keep the MVP to one level or one mode.
5. **Risks**: the 3 biggest unknowns, and the cheapest test for each.
6. **Next step**: the first build task, sized to a few days of work.

## Output template
```
Concept: <one sentence>
Core loop: 1. ... 2. ... 3. ...
Win / lose: ...
Session / player: ...
Art brief: palette, style, references
Audio brief: music mood, top 3 sounds
MVP (in): ...
Later (out of MVP): ...
Cut: ...
Risks and cheapest test: ...
First build task: ...
```

## Anti-patterns
- Writing code or a project structure before the MVP is agreed.
- An MVP with more than one mode or more than about 3 hours of content.
- Listing features with no link to the core loop.
- Art references that cannot be looked at or described.
- Inventing a target audience the user did not describe.
