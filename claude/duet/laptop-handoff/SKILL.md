---
name: laptop-handoff
description: Send a task to a Claude Code session on another computer in one standard format, then report back what that session actually did.
---

# Other-Computer Handoff

## When to use
Use when work should run on another computer's Claude Code and the result must come back to Duet.

## The message (send exactly these fields)
- Goal: the outcome, in one or two sentences.
- Folder: the project folder on that computer, as an absolute path.
- Scope: files and actions allowed, and anything not to touch.
- Done when: a check that proves completion (a test, a file, a live address).
- Report back: what changed, the proof, and open questions.
- Secrets: never include passwords, tokens, PINs or account numbers. Point to where they are kept instead.

## Steps
1. Write the message in the format above. Keep it short enough to read aloud.
2. Send it using the transport the owner has connected. If no transport is connected, stop and say so.
3. When the other computer reports back, check its "done" claim against the proof before passing it on. A worker's "done" is not proof.
4. Pass on a short report: done and proven, claimed but unchecked, and the next step.

## Rules
- Do not approve permission prompts or confirmations on that computer for the owner.
- A task that changes public content, money or accounts needs the owner's approval first.
