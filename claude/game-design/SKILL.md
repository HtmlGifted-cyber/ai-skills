---
name: game-design
description: Evaluate a game mechanic or design decision through a 5-part player-experience filter (Clarity, Motivation, Response, Satisfaction, Fit). Use when the user asks whether a mechanic works, wants a design critique, asks "should this mechanic exist", or compares two design options.
---

# Game Design: 5-Part Player Filter

Use this to judge a mechanic from the player's side before arguing about numbers or code.

## Steps
1. **State the mechanic in one sentence**: what the player does, what they get back.
2. **Scope it**: which game, which mode/level, which player (new or veteran). Refuse to judge outside the stated scope; ask instead of guessing.
3. **Run the five checks** (score each Pass / Weak / Fail with one line of reasoning):
   - **Clarity**: Can a new player tell what to do and why within ~10 seconds of seeing it?
   - **Motivation**: Does the player want the outcome (goal, reward, mastery), not just tolerate it?
   - **Response**: Does the game react visibly and fairly to the player's action, immediately?
   - **Satisfaction**: Does success feel earned and does failure feel fair and recoverable?
   - **Fit**: Does it match the game's core loop, tone and the other mechanics?
4. **Source every claim.** Tie each verdict to something observed: a playtest note, a play session, a measured number, a cited game-design principle. Mark anything that is only an opinion as "opinion".
5. **Give a verdict**: Keep / Change / Cut, plus the single change with the biggest effect.

## Output template
```
Mechanic: <one sentence>
Scope: <game, level, player type>
Clarity: Pass|Weak|Fail — <reason, source>
Motivation: ...
Response: ...
Satisfaction: ...
Fit: ...
Verdict: Keep | Change | Cut
Top change: <one change>
Open questions: <what needs a playtest to settle>
```

## Anti-patterns
- Judging a mechanic in the abstract, without a scope.
- Calling something "fun" or "not fun" with no observed reason.
- Scoring all five as Pass to avoid a hard call.
- Recommending several changes at once; the output must name one top change.
- Quoting design "rules" without a source.
