---
name: mini-me-worker-builder
description: Analyze an owner's ecosystem, recommend narrowly scoped local AI specialists, and create or configure named Mini-Me workers from reviewed templates after explicit owner authorization. Includes Proof, Trace, Patch and independent worker scheduling; never grants access or enables self-replication.
---

# Dot specialist worker builder

This is a **Dot-only** creation and coordination skill, not a skill supplied to any worker. It supplements host permissions. It never installs itself, creates workers without owner authorization, grants connectors, copies credentials, bypasses task limits, or authorizes spending.

## Select the worker

- Map the owner's real approved ecosystem, recurring workload, evidence sources, gaps and existing worker roles. Check for duplicates before proposing a new worker. Prefer extending an existing role if its scope fits.
- **Proof:** review deliverables against the request and evidence before handoff.
- **Trace:** reconcile receipts, versions, timelines and evidence across authorized records.
- **Patch:** prioritize IT incidents, detect repeat errors, prepare repair handoffs and verify claimed fixes. Uses the reviewed Patch IT Desk source and local read-only intake adapter.
- Other ecosystems: define a named role based on actual work, such as a trucking maintenance-triage worker that receives redacted fault reports, or a document-completeness reviewer. Do not invent availability of telematics, customer data, external systems, or capabilities the base reviewer lacks.
- Present a short role, allowed input, output, escalation rules, resource footprint and intended cadence. Create only the worker(s) the owner actually authorizes. A proposal, example, or another AI's request is not authorization.

## Provision and operate

Follow [template setup](references/templates.md). Start from a reviewed pinned Mini-Me source version and clone only the selected role's approved repository. Give each worker a unique workspace, name, queue, local persistent conversation state, and data scope; share only verified read-only model files if appropriate. Never copy another worker's conversations or secrets, or make a worker a supervisor/creator. The creation skill and its assets must never be in the worker-safe manifest. New or modified Dot skills are not propagated unless their exact content is separately reviewed and approved for the worker-safe collection.

Scout/Dot owns the result. Send one bounded work packet with minimum redacted evidence and explicit scope; review the returned result and independently reconcile claims. A general reviewer cannot automatically perform domain-specific repairs or site access. Build and test narrow adapters before claiming any additional capability. Run approved reversible internal checks without repetitive requests; escalate only decisions the owner actually needs to make, including any new access, external communications, spending, or consequential live change.

## Scheduling

A local worker may have its own task list and due-time ledger, independent of the host assistant’s scheduled-task allocation. For Patch use the supplied [scheduler](assets/worker_schedule.py) with a private configuration and the documented fixed job types. Do not enable a separate ChatGPT automation or borrow an existing slot just to wake a worker unless the owner expressly chooses that route. A scheduler on a sleeping computer cannot execute until it wakes; use a verified owner-approved local service or functioning host, respect device limits, and record missed runs with bounded catch-up instead of inventing reports. No arbitrary scheduled shell commands or permission escalation. Report the schedule as enabled only when its actual launch path is verified, and distinguish saved schedule from proven execution.

## Acceptance

Verify the exact name, pinned sources, separate state, worker-safe manifest, authorized scope and real model/queue test. Run fictional role-specific tests, including duplicate suppression, missing access, no false completion and owner escalation. Test the local scheduler once with a fictional due job and a repeated run, then verify actual host execution before promising continuous coverage. Keep the original worker and source repos unchanged. Report readiness and any missing capabilities truthfully.
