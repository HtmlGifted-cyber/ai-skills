---
name: verify-before-done
description: Check an AI worker's, agent's or script's "done" report against the real result (files, tests, screen, source) before repeating it; catches half-built and invented work. Use whenever a delegated task reports completion.
---

Verify Before Done
Purpose and activation
Use this whenever an AI worker, agent, script or teammate reports that a task is finished, and before you pass that report on to anyone. Cheap and free models are useful workers, but they sometimes report work they did not do, or did only part of. A report is a claim, not a result.

1. The rule
Never repeat "done" until you have checked the result yourself, in the place where the result should exist. Check the thing, not the report about the thing.

2. Common false-done patterns
    • The report describes changes, but the file it names was never changed.
    • A test is described as passing, but running it fails or the test does not exist.
    • Only the easy half was built: the data layer exists, but nothing on screen uses it, or a helper exists that nothing calls.
    • Numbers, counts, quotes or features were invented to fill a gap ("8 scripts", "50% savings") and do not match the source.
    • The worker wrote a script that would do the job and called the job done without running it.
    • Output was saved in a folder that is not kept (ignored by version control, a temporary folder), so the result vanished.

3. How to check, by kind of task
    • Code change: look at the actual difference in the files. Search for the new function or setting by name. Run the tests yourself and read the real output.
    • Feature with a screen: open it or take a screenshot and look for the new control. Then use it once.
    • Content or marketing copy: compare every number and claim with the source it came from. If a claim has no source, remove it.
    • Files moved or created: list the folder and confirm sizes and dates.
    • Settings changed in a service: read the setting back from the service, then test one real request.
    • Anything sent, published or deleted: confirm on the receiving side, and confirm a backup or undo path exists before the action.

4. Split work so it can be checked
Give each worker one small task with one clear deliverable and the exact file or place it belongs in. Small tasks are faster to verify and harder to fake. A gate that only checks "tests pass" will let half-built work through; add a check that the user-facing part exists.

Apply these checks to internal work steps and delegated tasks. For an approved integrated project, continue through the checks without turning them into separate owner handoffs; build the full scope, test the integrated result, fix failures, and retest. Involve the owner only for necessary approval, manual intervention, an essential decision, or the final walkthrough. Do not skip checks or required features to claim completion.

5. Record what you found
Keep a simple log per claim: who claimed it, what they claimed, the proof they gave, and whether your check confirmed it (true or false). Over time this shows which workers and models can be trusted with which jobs.

6. Reporting back
Say plainly what was verified and how. If a claim was false, say so, then either fix it, re-run it as a smaller task, or report it as not done. Never soften a failed check into "mostly done".
