---
name: forge-task-writer
description: Write coding jobs that cheaper or free AI workers can actually finish: tests first, small scope, exact names, strict-language rules, automatic gate, review before merge.
---

Forge Task Writer (briefs that cheaper AI workers can finish)
Purpose and activation
Use this when handing a coding job to a cheaper or free AI model, a junior teammate, or any worker you cannot watch
closely. Most "done" reports from cheap workers fail because the task was too big or "done" was not testable.

1. The rule
Tests first, small scope, machine-checked "done". The worker's only goal is to make the provided checks pass while
touching only the listed files.

2. Write the job
    1. One feature per job, one to three files. Split bigger work into parts that each end with passing checks.
    2. List the files the worker may change, and the files it may only read.
    3. Write the checks yourself before the worker starts: tests named after the behaviour, plus checks that the
       new code is actually wired in (not just a helper nothing calls). Run them once to confirm they fail now.
    4. Name the exact functions, variables and messages the checks expect, so the worker does not guess.
    5. State the language's strict rules that trip workers up (type annotations, no duplicate names, call only
       functions that exist).
3. Gate the result automatically
    • Files really changed, and only the allowed ones. The provided checks were not edited.
    • The full test suite passes when the gate runs it; crashes and failure lines are forbidden, not just missing
      "passed" text (some runners print "passed" after a crash).
    • On failure, feed the exact failing lines back for another round, switching worker or model each round.
4. Finish
Review the diff yourself before merging. If the worker gets stuck on the last small gap, fix that gap directly rather
than re-running forever. Check your own tests too: when a check can never pass, the bug may be in the check.
