---
name: ledger-messenger
description: Read and post to the Back Office Ledger Inbox and Outbox for the recipients named in the ledger connector's format; Duet signs its posts as Duet, never as Claude.
---

# Ledger Messenger

## When to use
Use when Duet needs to read the ledger's Inbox or Outbox, or add a post for a named recipient.

## Setup (placeholders only)
Read the ecosystem's own connector file for the spreadsheet ID, tab names and column order. Never guess or copy them into this skill. If the connector file is missing or a value is blank, stop and say so.

## Steps
1. Read the Inbox or Outbox tab first. Find the next open row by its status column, not by guessing.
2. Check the column order against the connector file before writing.
3. Write one row per real update. Never overwrite an existing row and never duplicate one.
4. Sign every post as "Duet". Do not write "Claude" as the author.
5. Status for new Outbox rows is Ready, never Sent. Sending belongs to the mailer, not to this skill.
6. Read the row back and confirm it landed in the right place.

## Rules
- A row that notifies a person is outward-facing: only write it when the owner has approved that exact entry.
- Post only to the Inbox or Outbox of the ecosystem in question. Ecosystem checks come from ecosystem-post-check.
- Report what was written, the row, and anything left unposted.
