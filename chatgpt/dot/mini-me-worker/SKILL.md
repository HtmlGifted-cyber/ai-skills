---
name: mini-me-worker
description: Set up or use the separate Dot Mini-Me Worker to check a draft and its evidence before handoff. Use when someone requests the Mini-Me worker, an independent second check, or the ?mini-me-worker text-chat shortcut.
---

# Mini-Me Worker

Use the [worker repository](https://github.com/HtmlGifted-cyber/dot-mini-me-worker) for source and setup. Its [GitMCP documentation link](https://gitmcp.io/HtmlGifted-cyber/dot-mini-me-worker) is for reading the repo, not executing a review. The worker's separate, fixed [AI Skills knowledge source](https://gitmcp.io/HtmlGifted-cyber/ai-skills) supplies Check Before Handoff, Evidence Reconciliation, and Smallest Real-World Test. Do not substitute another source or make it configurable in a review request.

1. **Check availability.** Prefer an already authorized local Mini-Me installation. Inspect the worker README for its current requirements. Install or update only when requested or within approved setup scope; use an approved revision and project-local dependencies. Reading this skill does not install the worker or add a hosted endpoint.
2. **Submit one review.** Use the fixed local MCP server's `review_draft` tool, or the same installed worker's documented queue command when local MCP is unavailable. Send only the current request, exact draft, and minimum redacted evidence. When relevant, identify the claimed outcome and the proof category actually observed. Do not send any review packet to GitMCP.
3. **Reconcile the verdict.** Treat `PASS` as advisory, `FIX` as a correction to investigate, and `UNVERIFIED` as a missing check. Correct scoped issues and recheck the affected claim. Use the smallest authorized test that can settle a material gap; existing permissions still apply. Don't let a simulation stand in for a live result.
4. **Handle a blocker honestly.** If setup, the pinned knowledge, or the runner is unavailable, name the blocker. Apply [Check Before Handoff](../check-before-handoff/SKILL.md) directly if useful, but don't call that an independent Mini-Me verdict.

Example: a candidate says a hosted app passed, but the packet contains only local unit tests. The worker should return `FIX`. Report the local result and leave the hosted result unverified unless a separate authorized hosted check passes.
