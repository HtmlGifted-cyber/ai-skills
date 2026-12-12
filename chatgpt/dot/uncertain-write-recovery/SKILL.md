---
name: uncertain-write-recovery
description: Check whether an interrupted action took effect before risking a duplicate.
---

# Uncertain Write Recovery

Use when a change was submitted and the result is unclear, including partial batch responses. Skip read failures and drafts that were never submitted.

1. Pause retries and alternate routes. Identify the intended destination, exact change, submission window and any operation receipt already available. This workflow grants no access or retry permission.
2. Use authorized read-only history or operation status to match each item. Prefer a unique operation reference. A similar title, an empty search or a timeout alone proves nothing.
3. Separate confirmed effects, confirmed failures with no effect, pending items and unknowns. Count each request once. Leave successes alone. For pending work, report the next status check.
4. Stop on uncertainty and ask for the missing receipt or verification if needed. Only retry a confirmed no-effect item if the original scope permits another attempt and the service allows it. Preserve any required idempotency key and verify the result. Never replay the whole batch.

Fictional example — Creating three workshop reminders timed out. History confirms two creations and shows the third still processing. Report two created, one pending and zero resubmissions. Check the pending operation before considering further action.
