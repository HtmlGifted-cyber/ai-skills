---
name: game-balance-lab
description: Turn a subjective gameplay complaint ("progression feels slow", "combat is too easy", "this upgrade is useless") into a measurable problem, a parameter table, a curve, and an isolated A/B playtest plan. Use when the user reports a balance problem, asks for tuning numbers, or wants to test a balance change.
---

# Game Balance Lab

Turn a feeling into a number, a change, and a test.

## Steps
1. **Write the complaint exactly as said**, then restate it as a measurable claim. Example: "progression feels slow" becomes "time from level 1 to level 5 is 40 minutes; target is 20".
2. **Find the parameters** that drive the claim (costs, damage, rates, reward amounts). List them with current value, unit and where they live in the code or data.
3. **Model the curve**: a simple formula or table (level vs. time, damage vs. enemy HP). Show 3 to 5 rows, not a full spreadsheet.
4. **Propose one change at a time**: one parameter, one new value, with the expected effect on the measurable claim.
5. **Plan an isolated A/B test**: same players or same scripted runs, one variable changed, a fixed number of runs (state the number), and the metric to read. Say what result would mean "keep" and what would mean "revert".
6. **Report**: current numbers, proposed change, test plan, and what is still unknown.

## Output template
```
Complaint: "..."
Measurable claim: <metric> is <now>; target <target>
Parameters: name | current | unit | location
Curve: <3-5 rows>
Change (one): <param> from <a> to <b>
A/B plan: variable, runs (n), metric, keep-if, revert-if
Unknowns: ...
```

## Anti-patterns
- Changing several parameters at once and calling it tuning.
- A test with no stated sample size or no control group.
- Tuning to one person's play style without saying so.
- Presenting a guessed number as measured.
- Fixing the symptom (a value) when the cause is a rule (who gets rewards, when).
