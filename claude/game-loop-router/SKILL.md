---
name: game-loop-router
description: Translate finalized game design specs into an engine-ready architecture for Godot, Unity, Unreal, Phaser, or Three.js, with performance guardrails (object pooling, fixed-timestep physics) and a structured playtest iteration loop. Use when the user is moving from design to code, asks how to structure a game loop or scene, or asks how to keep performance under control.
---

# Engine-Ready Game Loop

Turn a finished design into code structure. Match the engine the project already uses.

## Steps
1. **Confirm the engine** from the project files. If the user has not named one, ask. Do not switch engines.
2. **Map each design system to a node or script**: one owner per rule. Example in Godot: `Tank` owns movement, `HUD` owns display, `Economy` owns coins.
3. **Set the loop**:
   - Fixed-timestep physics and game logic (for example 60 ticks per second).
   - Rendering and input per frame.
   - Note which systems read input and which apply it.
4. **Add performance guardrails**:
   - Pool anything spawned often (bullets, particles, pickups). Set the pool size.
   - Cap the number of active physics bodies and enemies, and say what happens at the cap.
   - Avoid allocating in the per-frame update.
5. **Plan the playtest loop**: build, run a fixed scripted session, record one metric, change one thing, repeat. Write the loop down as steps the user can run.
6. **Report**: the system-to-script map, the loop settings, the pool sizes, and the playtest steps.

## Output template
```
Engine: <name, version from project>
System map: design system → script/node → owner of which rules
Loop: physics <rate> Hz fixed; logic/input/render per frame
Pools: <object> size <n>
Caps: <what> max <n>, at cap: <behavior>
Playtest loop: 1. build 2. scripted run 3. record <metric> 4. change one thing 5. repeat
```

## Anti-patterns
- Changing engines or frameworks without asking.
- Putting game rules in the rendering or UI code, so they cannot be tested.
- Using variable-rate physics for gameplay that needs to be repeatable.
- Creating and destroying objects every frame with no pool.
- Iterating with several changes per playtest, so the result cannot be attributed.
