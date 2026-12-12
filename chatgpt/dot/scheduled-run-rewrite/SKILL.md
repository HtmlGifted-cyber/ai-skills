---
name: scheduled-run-rewrite
description: Turn an existing automation prompt into useful, verifiable work without silently changing its schedule.
---

# Scheduled Run Rewrite

Use when a recurring assistant job repeats checks, has stale routing, or needs a better output.

1. Read the actual saved prompt and identify account, task, cadence, notification destination, and current write permissions. Keep prompt logic, task run time, and any separate publish time distinct. Preserve the cadence unless the user asks to change it.
2. Give the revised run one specific outcome, inputs it can verify, bounds on side effects, and a definition of done. Say what it should do if no work is eligible, access is unavailable, or a notification would be redundant. Remove outdated recipients and conflicting instructions only where the user authorizes the change.
3. Rehearse on paper: normal run, blocked run, no-change run. Check for duplicate work, unattended sends or writes, and unverifiable completion claims. Require read-back for any authorized change.
4. Show the new prompt and distinguish “drafted,” “saved,” and “ran successfully.” Don't edit other tasks or trigger a run unless asked.

Example: Replace three daily status sweeps with a morning decision, a midday deliverable, and an evening closeout, each retaining its existing start time.
