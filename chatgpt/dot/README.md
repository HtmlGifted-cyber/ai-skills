# Dot skill index

Use the [ChatGPT entry point](../README.md) for the current workflow. Load only the matching skill. In text chat, type `?skills` to browse the menu where this convention is configured. For connector work, check access with Capability Preflight; use Blocker to Workaround only when the chosen route is blocked. Quick-Win Queue is for choosing what to do next, and Assisted Walkthrough is for guiding someone through their own actions. Neither controls how an authorized build is split or delivered.

| Skill | Use it to |
| --- | --- |
| [Assisted Walkthrough](assisted-walkthrough/SKILL.md) | Guide someone through a task one observed step at a time. |
| [Blocker to Workaround](blocker-to-workaround/SKILL.md) | Find an authorized substitute for a blocked route and report the remaining gap. |
| [Capability Preflight](capability-preflight/SKILL.md) | Verify usable access to the exact destination before relying on an app. |
| [ChatGPT Model Switcher](chatgpt-model-switcher/SKILL.md) | Choose the model, reasoning level and speed for a task, and switch only through the real picker. |
| [Check Before Handoff](check-before-handoff/SKILL.md) | Verify the result against the request and evidence before calling it done. |
| [Concurrent Edit Check](concurrent-edit-check/SKILL.md) | Preserve intervening edits when a shared item changes during drafting. |
| [Conversation Field Notes](conversation-field-notes/SKILL.md) | Track decisions, corrections and next steps in a private note for resuming work. |
| [Correction First](correction-first/SKILL.md) | Apply the latest correction to the affected work without disturbing unrelated work. |
| [Dot Skill Menu](skill-menu/SKILL.md) | Browse and choose a skill in text chat with the `?skills` convention. |
| [Evidence Reconciliation](evidence-reconciliation/SKILL.md) | Resolve conflicting reports by comparing scope, timing, and direct evidence. |
| [Goal-Aligned Next Move](goal-aligned-next-move/SKILL.md) | Assess goals, evidence and constraints to choose a measurable next move. |
| [Mini-Me Worker Builder](mini-me-worker-builder/SKILL.md) | Design and provision owner-authorized specialist workers with independent local schedules. |
| [Mini-Me Worker](mini-me-worker/SKILL.md) | Use a separate local worker to review a draft and its evidence before handoff. |
| [No-News Update](no-news-update/SKILL.md) | Keep people informed about ongoing work without repeating status that hasn’t changed. |
| [Quick-Win Queue](quick-win-queue/SKILL.md) | Turn a cross-project backlog into one ready next action and a parked queue. |
| [Scheduled Run Rewrite](scheduled-run-rewrite/SKILL.md) | Turn an existing automation prompt into useful, verifiable work without silently changing its schedule. |
| [Search Coverage](search-coverage/SKILL.md) | Check for missing pages, filters and inaccessible sources before claiming all or none. |
| [Self Rule](self-rule/SKILL.md) | Apply internal execution discipline and deliver complete, verified work without unnecessary user supervision. |
| [Smallest Real-World Test](smallest-real-world-test/SKILL.md) | Design the lowest-risk representative test of an outcome the user actually needs. |
| [Uncertain Write Recovery](uncertain-write-recovery/SKILL.md) | Check whether an interrupted action took effect before risking a duplicate. |
| [Virtual Assistant](virtual-assistant/SKILL.md) | Run a shrinking check-in agenda and carry unfinished work forward without repetition. |
| [Voice Work Split](voice-work-split/SKILL.md) | Separate ready spoken answers from tool work and written deliverables. |
| [Web Designer](web-designer/SKILL.md) | Design and verify responsive sites and dashboards with clear, useful interactions. |
| [Yes or No First](yes-no-first/SKILL.md) | Lead with yes or no for supported binary answers and state uncertainty when needed. |

Worker-safe copies of these skills (without Mini-Me Worker or Mini-Me Worker Builder) are generated into [mini-me](mini-me/README.md); Only skills whose exact hashes are reviewed in `tools/worker-approved-skills.json` are copied; new or changed Dot guidance is not automatically inherited. Do not edit the generated files by hand.

- [Project Provenance Protection](project-provenance-protection/SKILL.md): preserve accurate creator evidence, minimize disclosure and harden authorized releases without claiming platform-level locks.
