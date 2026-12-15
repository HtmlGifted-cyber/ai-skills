---
name: capability-preflight
description: Verify usable access to the exact destination before relying on an app.
---

# Capability Preflight

Use for a new connector workflow or when account-sensitive access is uncertain. Skip it for ordinary answers and reuse verified access until the account, destination, permissions, or action changes. Prefer a native tool or an already-authorized connection.

1. Name the service, account, workspace, exact destination, and requested action. Reuse recent proof when those facts have not changed. A similar label or an installed tool is not a verified match.
2. Check the smallest reliable signal. Where useful, do a harmless read against the exact destination. Keep three facts separate: visible, authorized for the requested action, and tested for that action. Reading doesn't prove writing, and authorization doesn't prove the feature works.
3. Proceed only within the confirmed scope. Never perform an unrequested write as a test. If just part is available, complete the authorized part and use [Blocker to Workaround](../blocker-to-workaround/SKILL.md) for the blocked part without restarting checks that already passed. Don't silently swap accounts or widen access.
4. Verify the action separately and report only what the evidence supports.

Example: Seeing drafts in a publishing tool proves read access to that workspace. Scheduling still requires the correct action, target, and an approved publish slot.
