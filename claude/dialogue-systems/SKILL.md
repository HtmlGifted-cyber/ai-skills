---
name: dialogue-systems
description: Structure branching dialogue and narrative graphs with state variables, condition checks, and localization keys, compatible with Ink, Yarn Spinner, or JSON dialogue pipelines. Use when the user is writing conversations with choices, needs flags or memory for a story, or wants dialogue ready for translation.
---

# Branching Dialogue and Narrative

Make conversations that branch correctly, remember choices, and can be translated without rewriting code.

## Steps
1. **Pick the format the project uses** (Ink, Yarn Spinner, or JSON). If none, ask or propose JSON with one node per entry. Do not mix formats in one project.
2. **List state variables first**: name, type, default, and which scene sets them. Example: `met_mayor` (bool, false, set by town_square).
3. **Write nodes**: one node per speaker turn or choice. Give each node a stable ID.
4. **Add conditions** on choices and lines, only with variables from step 2.
5. **Give every line a localization key** like `mayor.intro.01`. Keep the English text in the key's table, not in the code.
6. **Check the graph**: every node is reachable, every choice leads somewhere, no loop without an exit.
7. **Report**: the variable table, the node count, any unreachable nodes, and any keys missing text.

## Output template
```
Format: Ink | Yarn | JSON
State variables: name | type | default | set by
Node <id>: speaker, text key, choices [text key → next id, condition]
Reachability: all reached | unreached: <ids>
Missing text keys: ...
```

## Anti-patterns
- Hard-coded English strings in logic or code.
- Variable names that are not unique or not documented.
- Choices that depend on a variable nothing ever sets.
- Dialogue loops with no way out.
- Sharing one localization key between two different lines.
