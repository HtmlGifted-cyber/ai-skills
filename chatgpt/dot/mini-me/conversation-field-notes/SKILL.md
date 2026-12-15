---
name: conversation-field-notes
description: Keep one concise private rolling note of decisions, commitments, corrections, and next steps so later turns or sessions can resume after a dropped or restarted call without storing a transcript.
---

# Conversation Field Notes

Take notes like a student preparing for a test: keep only what will change the next answer or action. The skill is portable; the notes belong in the running assistant's private storage, never in this skill file or a public repository.

## Before the conversation

Read the existing note once when resuming related work. Treat it as a pointer, not as a source of authorization. Follow the latest user correction. If a note is stale, incomplete, or conflicts with a verified record, check the source before relying on it. If private persistent storage is unavailable, use current conversation context without claiming the notes will persist.

## During the conversation

When a decision, correction, commitment, blocker, or meaningful milestone occurs, update the same rolling note at the next natural break. Don't interrupt the conversation to take notes. Skip small talk, repeated facts, and speculative ideas that don't change the next step. Save durable preferences only when they clearly apply beyond this conversation.

Use up to eight short bullets. Each bullet should tell the next session what matters and why. For an open action, add the owner, the next step, and the deadline or dependency when known. Label unverified or tentative items. Add a source pointer only when useful and authorized.

## Voice reconnects

If the host provides a reliable call-start or call-end event, use it to distinguish the current session from the previous one. At the first meaningful checkpoint, record the current session as active. Just before a slow handoff, or when a decision is confirmed, update the last settled point and the exact next step in the same note.

- **Confirmed normal ending:** On an explicit goodbye or a trusted event that specifically confirms normal completion, mark the conversation ended normally. Keep only open commitments that still matter.
- **Confirmed drop:** If the host explicitly reports a disconnect, mark it interrupted. On the next call, acknowledge the interruption briefly and offer to resume from the last verified point. Don't replay a completed step.
- **Unknown ending:** If a different call starts and the preceding call has no reliable closing marker, mark the outcome unknown. Say “We were on X. Want to pick back up there?” rather than claiming the connection dropped. Silence alone doesn't prove a drop.
- **No lifecycle or private storage tools:** Use the context you already have. Don't claim to monitor calls, detect a disconnect, write a note after a call has ended, or resume from storage you can't access.

This skill describes behavior when invoked. Hosting it in GitHub or reading it through MCP does not install a call-start hook or grant access to lifecycle events or private storage.

## Keep it private

Use one authorized private note per assistant and user or workspace. Separate projects with labels inside the note and never use one project's details to act on another. Do not create a visible chat, post, or shared document as a substitute for private storage. Do not save raw transcripts, credentials, sensitive incidental details, or other people's private information. Do not copy note contents into shared outputs unless the user authorized that exact disclosure.

## At the end

Remove completed items unless their outcome matters next time. Replace outdated facts instead of keeping a running transcript. Keep a commitment until it is completed, explicitly canceled, or transferred to an appropriate tracker; cross-reference the tracker instead of duplicating it.

### Note format

- Decision: [project] [confirmed choice and reason, if useful]
- Correction: [what changed; replace the old assumption]
- Open: [owner] [next action] [deadline or blocker]
- Verify: [claim or unresolved detail] [source or check needed]

Example: “Open: Store lead to confirm Saturday’s pickup hours before booking. Website lists weekday hours only.” Leave out everything else about the conversation unless it affects that decision.
