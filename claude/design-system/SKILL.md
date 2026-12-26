---
name: design-system
description: Write or update Game Design Document (GDD) modules section by section (core loop, progression, economy, combat, UI) and keep them consistent with each other. Use when the user asks to write, extend or update a GDD section, or to check that two design specs do not contradict each other.
---

# GDD System Author

Write one module at a time, and check every module against the others before saving it.

## Steps
1. **Find the existing GDD** (folder or file the user names). List the modules that exist and their dependencies (who reads whose numbers).
2. **Pick one module to write** (core loop, progression, economy, combat, UI). Write only that one.
3. **Use the section template** (below). Every number needs a unit and a source: a decision the user made, a playtest, or "TBD".
4. **Cross-reference**: for every value this module uses from another module (a cost, a rate, a unlock level), name the module and section. If the other module disagrees, stop and list the conflict. Do not silently overwrite.
5. **Update the dependency table** at the top of the GDD.
6. **Save and report**: the module changed, its new dependencies, and any open conflicts.

## Section template
```
## <Module>: <Section name>
Purpose: <one sentence>
Rules: <numbered rules, no prose>
Values: <name, value, unit, source or TBD>
Depends on: <module.section list>
Used by: <module.section list>
Open questions: <list>
```

## Anti-patterns
- Writing two modules in one pass, then discovering they conflict.
- Duplicating a number in two places instead of referencing it once.
- Vague rules ("feels good", "moderate"). Use numbers or mark TBD.
- Changing another module's value to make yours fit without flagging it.
- Writing design rules that depend on code that does not exist yet, without marking them as assumptions.
