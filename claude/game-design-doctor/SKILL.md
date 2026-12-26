---
name: game-design-doctor
description: Audit an existing game design document, code prototype, or playtest notes to find structural loop flaws, dead ends, and dominant strategies, then rank fixes by player impact against implementation effort. Use when the user asks for a design review, says the game "feels broken" or "always has the same winning move", or asks what to fix first.
---

# Design Doctor

Diagnose before prescribing. Find the problem, show the evidence, then rank the fixes.

## Steps
1. **Gather the evidence**: the GDD, the code, the playtest notes. List what you read. If something is missing, say so; do not invent it.
2. **Map the core loop** as the game actually works (from code or notes), not as the GDD says it should.
3. **Check for four problems**:
   - **Structural loop flaw**: a step that cannot be reached, or a loop that ends with nothing to do.
   - **Dead end**: a state where the player is stuck with no legal way forward.
   - **Dominant strategy**: one choice that wins nearly every time, so other choices are never picked.
   - **Missing feedback**: the player cannot tell why they won or lost.
4. **For each problem**: cite the evidence (file and line, or the playtest note), the player impact (High, Medium, Low), and the effort (S, M, L).
5. **Rank the fixes** by impact divided by effort. Put the top 3 first.

## Output template
```
Evidence read: <files, notes>
Core loop (as built): 1. ... 2. ... 3. ...
Problems:
  - <type>: <what> — evidence <file/note> — impact H/M/L — effort S/M/L
Ranked fixes:
  1. <fix> (impact H, effort S) — addresses <problem>
  2. ...
Not checked: <what was missing>
```

## Anti-patterns
- Reviewing the GDD only and ignoring what the code does.
- Calling something a "dominant strategy" with no evidence of how often it wins.
- Listing twenty small issues with no ranking.
- Recommending a rewrite when a rule change would do.
- Stating a problem as fact when a playtest would settle it; mark it "to test".
