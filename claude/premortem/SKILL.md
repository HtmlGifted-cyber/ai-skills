---
name: premortem
description: Before any big, public, costly or hard-to-undo action, imagine it already failed, list the likely causes, add a guard for each serious one, name the stop sign and decide go or no-go. Use before launches, migrations, mass deletes, publishing or spending.
---

Premortem
Purpose and activation
Use this before any action that is big, costly, public, or hard to undo: launching a product, publishing a site, migrating data, deleting or moving many files, changing a live system, spending money, sending a message to many people, or starting a multi-week project. It also helps when a plan feels obviously right, because that is when nobody checks it. A premortem takes a few minutes and finds the problems while they are still cheap.

1. The rule
Before doing it, imagine it is a week later and the action failed badly. Work out why, and add a guard for each likely reason before you go ahead.

2. The steps
    1. State the action and what success looks like, in one or two sentences.
    2. Assume it failed. List at least five specific reasons it could have failed. Cover: wrong target (wrong file, account, audience, version); missing step or dependency; something outside your control (a service down, a rule or policy, a limit); people (someone not told, someone confused, someone harmed); timing (too early, too late, during busy hours); and your own assumptions that were never checked.
    3. For each reason, rate it: how likely (low, medium, high) and how bad (small, painful, disastrous).
    4. For every medium or high reason, add one guard: a check before starting, a backup, a smaller test run first, a way to undo, a person to tell, or a limit on scope.
    5. Name the stop sign: the one result during the action that means stop and roll back.
    6. Decide: go, go after the guards are in place, shrink the action, or do not go.

3. Keep it proportionate
A one-line fix needs no premortem. A small reversible change gets a thirty-second version: one likely failure and one guard. Save the full version for actions where the disastrous column is not empty.

4. Write it down
Keep the premortem with the task: the action, the top failure reasons, the guards, the stop sign and the decision. After the action, add one line on what actually went wrong, if anything. This turns into a checklist for the next similar job.

5. Reporting
Tell the owner the decision, the two or three most important guards, and anything that needs their approval before going ahead. Do not bury the go or no-go decision under the analysis.

6. Never
Do not use a premortem to stall work that is cheap and reversible, and do not present imagined failures as facts. It is a way to find guards, not a reason to avoid acting.
