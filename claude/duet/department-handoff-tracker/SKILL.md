---
name: department-handoff-tracker
description: Keep the Department Handoffs tab current and flag what is stuck, late or unowned.
---

# Department Handoff Tracker

## When to use
Use at each check-in, or when the owner asks what is stuck.

## Steps
1. Read the Department Handoffs tab. Note the column order from the connector file first.
2. For each row check: owner, status, date handed off, date due, and the next step.
3. Flag a row that is past due, has no owner, or has had no update for longer than its usual cycle.
4. Update only the status and note fields that you can prove from a source. Leave other fields alone.
5. Add a new row only for a real handoff the owner has confirmed.

## Output
- Updated count: rows changed, rows added
- Stuck: each row with its owner, days stuck and the next step
- Unowned: rows with no owner

## Rules
- Write only to the Department Handoffs tab. Never edit other tabs.
- Do not change an owner's name without the owner's confirmation.
