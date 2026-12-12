---
name: forge-task-writer
description: Define narrow delegated coding jobs with acceptance checks; not the default for integrated project delivery.
---

# Forge Task Writer (briefs that cheaper AI workers can finish)

Purpose and activation
Use this optional workflow only for a narrow delegated coding job where a bounded interface and independent machine checks are helpful. It is not the default lifecycle for an assistant owning an end-to-end build. For that, follow the project delivery workflow in skill-router.md and deliver an integrated, usable result.

1. The rule
For narrow handoffs, define behavior and acceptance checks first, then implement and verify the actual working feature. Passing checks is necessary but not sufficient; do not optimize for tests alone.

2. Write the job
    1. Give the worker a coherent deliverable. A one-to-three-file scope is a guideline for narrow handoffs, not a project-wide limit. Include all files needed for a working integration. Do not require human approval between ordinary authorized subtasks.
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
    • On failure, fix the identified problem directly or give the worker the exact evidence. Switch worker or model only if it helps; do not repeat the same failing route.
4. Finish
Review the diff yourself before merging. If the worker gets stuck on the last small gap, fix that gap directly rather
than re-running forever. Check your own tests too: when a check can never pass, the bug may be in the check.
