---
name: feel-pass
description: Audit and fix game controls that feel clunky or unresponsive, by checking input buffering, coyote time, state machines, animation cancel and blend windows, hitstop, and camera and audio feedback. Use when the user says controls feel laggy, sticky, unresponsive, mushy, or "clunky", or asks for a game-feel or juice pass.
---

# Game Feel and Responsiveness Pass

Clunky controls are almost always a timing problem, not a content problem. Find the timing first.

## Steps
1. **Reproduce and describe the feel** in the player's words, then in numbers: "fire takes 0.4 s to show a shot" is a number; "feels slow" is not.
2. **Measure the input-to-response chain** (frame counts at the game's fixed rate):
   - Input read: when is the key or stick read?
   - Input buffer: is an early press remembered (e.g. 0.1 to 0.15 s)?
   - Coyote time: can the player still act just after leaving a ledge or edge?
   - State machine: which states block input, and for how long?
   - Animation cancel and blend: can the player leave an animation early?
3. **Check feedback**: hitstop on hits, camera shake size, sound on the same frame as the action, and visual response within 1 to 2 frames.
4. **Fix in order of impact**: input lag first, then blocked states, then feedback. Change one thing, then re-check the number from step 2.
5. **Report**: each number before and after, and what the player should now notice.

## Output template
```
Feel complaint: "..."
Measured chain (frames): input X → buffer Y → state Z → visible W
Fix 1 (biggest): <what> — before <n> frames, after <m> frames
Fix 2: ...
Feedback: hitstop / shake / audio sync — <values>
Still feels off because: <unknown, needs playtest>
```

## Anti-patterns
- Adding camera shake or particles to hide input lag.
- Changing animation speed to fix a state-machine block.
- Adding buffer or coyote time everywhere; each one needs a reason and a limit.
- Reporting "it feels better" with no before and after numbers.
- Changing gameplay balance inside a feel pass.
