---
name: procedural-gen
description: Design deterministic seeded random systems, room and dungeon layouts, Wave Function Collapse constraints, noise-based terrain rules, and weighted loot or encounter tables. Use when the user wants generated levels, random maps, procedural loot, or repeatable random outcomes from a seed.
---

# Procedural World and Level Design

Generated content must be repeatable from a seed, and its randomness must be controlled.

## Steps
1. **Define the output**: what is generated (rooms, terrain, loot, encounters), its size, and what a valid result looks like.
2. **Seed everything**: one seed per run, stored with the save. Use a single seeded generator for all generation. Never use the global random source for level content.
3. **Pick the method** and say why:
   - Rooms and dungeons: place rooms, then connect them, then check reachability.
   - Wave Function Collapse: list tiles, adjacency rules, and tile weights.
   - Terrain: noise with fixed octaves and thresholds, written down.
   - Loot and encounters: a weighted table that sums to a stated total.
4. **Add constraints** that stop bad output: a start and exit must be reachable, no loot spawns inside walls, no more than N enemies in one room.
5. **Test with fixed seeds**: generate 5 to 10 seeds, check each one, and confirm the same seed gives the same result twice.
6. **Report**: the seed test results, the constraint list, and the table weights.

## Output template
```
Output: <what> at <size>
Seed: stored with save; generator: <name>
Method: <rooms | WFC | noise | weighted table> — why
Constraints: 1. ... 2. ...
Weights: item | weight | share
Seed tests: <seeds> — pass/fail, same-seed repeat: yes/no
```

## Anti-patterns
- Using the global random source, so the same seed gives different levels.
- Generating a level and checking it only once, by eye.
- Weighted tables whose weights do not add up to the stated total.
- Constraints added after the fact to hide bad output, without fixing the generator.
- Noise settings with no written values, so nobody can reproduce a map.
