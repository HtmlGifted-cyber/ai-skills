---
name: run-report
description: Report concise evidence at meaningful milestones or where a formal audit trail is needed.
---

# Run Report

Purpose and activation
Use this at meaningful project milestones, completed delegated or scheduled runs that need an audit trail, consequential changes, and when the user requests a report. For routine questions, small edits and intermediate work, deliver the result directly with only relevant proof or blockers. The report has one fixed shape, so a human can read it in a minute and know what happened. Pair it with verify-before-done: the worker writes the report, and the supervisor checks it.

1. The rule
No proof, no done. A task counts as done only when the report points to evidence someone can look at: a file location, a changed setting, a test output, a message reference, a screenshot. If there is no proof, the status is "not done", however good the work feels.

2. The five parts
For a formal run report, use these five labels in order. Keep each part short; do not interrupt building to generate interim reports unless requested or necessary for a decision.
    • Asked: the task, in one or two sentences, close to the wording of the request.
    • Changed: every file, setting, record or item touched, with its exact location. Write "none" if nothing changed.
    • Proof: each check that was run, the action taken, and what it showed. Quote the real result. Do not reduce it to a claim such as "it works".
    • Failed: every step that did not work, with the error or reason. Write "none" only if you actually checked.
    • Needs a human: decisions, approvals, missing access or missing information. Write "none" if there are none.

3. The status line
End with one status word, chosen by these rules:
    • done: all five parts are filled in, and every claimed change has proof.
    • partly done: some work is finished. The report says exactly which part is not.
    • not done: there is no proof, or a required step failed.
Do not use vague words such as "mostly done", "should be fine" or "probably".

4. Rules for the writer
    • Report what happened, not what was planned. Code that was written but never run is "written, not run".
    • Use real numbers from the run. Never round, estimate, or fill a gap with a made-up count.
    • If a check could not be done, say so and say why.
    • Leave out opinions unless they were asked for.
    • Keep formal reports with the project artifacts when practical; avoid creating duplicate trackers or reports.

5. How a supervisor reads it
    • Read the status line first, then Proof, then Needs a human.
    • Check at least one proof item yourself: open the file, run the command, look at the record.
    • If something listed under Changed cannot be found, the status is "not done".
    • If Failed says "none" but Proof is thin, ask for more evidence before accepting the report.
    • Note whether each claim was confirmed, so you learn which workers and routines can be trusted with which jobs.

6. Template (plain text)
Asked: ...
Changed: ...
Proof: ...
Failed: ...
Needs a human: ...
Status: done / partly done / not done

A short, true report beats a long one that hides a failure. If a run stopped early, say where and why.

This skill supplements the assistant's own rules and never overrides them.
