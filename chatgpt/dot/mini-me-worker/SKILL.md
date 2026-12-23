---
name: mini-me-worker
description: Set up or use the separate Dot Mini-Me Worker to check a draft and its evidence before handoff. Use when someone requests the Mini-Me worker, an independent second check, or the ?mini-me-worker text-chat shortcut.
---

# Mini-Me Worker

Use the [worker repository](https://github.com/HtmlGifted-cyber/dot-mini-me-worker) for source and setup. Its [GitMCP documentation link](https://gitmcp.io/HtmlGifted-cyber/dot-mini-me-worker) is for reading the repo, not executing a review. The worker's separate, fixed [AI Skills knowledge source](https://gitmcp.io/HtmlGifted-cyber/ai-skills) supplies the generated worker-safe skill set in `chatgpt/dot/mini-me/`, verified against its manifest. That set never includes this setup skill. Do not substitute another source or make it configurable in a review request.

## Install and verify

1. If a working, authorized installation is already available, use it. Otherwise use a fresh writable Linux workspace. Confirm Git, Python 3.10+, Node.js 20+, npm, and curl are available before installing the full worker. Install only where the user has authorized setup. Do not change system packages or expose a network port.
2. Clone the [worker repository](https://github.com/HtmlGifted-cyber/dot-mini-me-worker), then select and record an approved release or commit. Follow its [Install and run instructions](https://github.com/HtmlGifted-cyber/dot-mini-me-worker#install-and-run): create the project-local Python environment, install the pinned dependencies, set up the local CPU model for actual AI reviews, and run `.venv/bin/python knowledge.py` to verify the skills from the fixed source. Reuse the existing environment and verified snapshot if available. If a fresh fetch fails, stop rather than switching sources.
3. Run `.venv/bin/python tests/test_queue.py` for the queue and restart check. It uses a stand-in and does not need the local model; it still needs the Python dependencies and verified skills. For an actual review, install the model and run `.venv/bin/python tests/test_mcp.py`. Keep stand-in test results distinct from real model results.
4. If the client supports stdio, configure one local MCP server using the virtual environment's Python executable and the repo's `mcp_server.py` as its only argument, with absolute paths. Confirm the only tool is `review_draft` and use a fictional packet before using real work. If the client has no stdio support, use the documented local queue only when that environment is available. Never substitute the GitMCP docs URL for a worker execution endpoint.

## Run a review

1. **Check availability.** Prefer an already authorized local Mini-Me installation. Inspect the worker README for its current requirements. Install or update only when requested or within approved setup scope; use an approved revision and project-local dependencies. Reading this skill does not install the worker or add a hosted endpoint.
2. **Submit one review.** Use the fixed local MCP server's `review_draft` tool, or the same installed worker's documented queue command when local MCP is unavailable. Send only the current request, exact draft, and minimum redacted evidence. When relevant, identify the claimed outcome and the proof category actually observed. Do not send any review packet to GitMCP.
3. **Reconcile the verdict.** Treat `PASS` as advisory, `FIX` as a correction to investigate, and `UNVERIFIED` as a missing check. Correct scoped issues and recheck the affected claim. Use the smallest authorized test that can settle a material gap; existing permissions still apply. Don't let a simulation stand in for a live result.
4. **Handle a blocker honestly.** If setup, the verified knowledge, or the runner is unavailable, name the blocker. Apply [Check Before Handoff](../check-before-handoff/SKILL.md) directly if useful, but don't call that an independent Mini-Me verdict.

Example: a candidate says a hosted app passed, but the packet contains only local unit tests. The worker should return `FIX`. Report the local result and leave the hosted result unverified unless a separate authorized hosted check passes.

## Named specialists and local scheduling

For owner-authorized creation of a named specialist, use the Dot-only [Mini-Me Worker Builder](../mini-me-worker-builder/SKILL.md); neither creator skill is included in the reviewed worker manifest. The base repository includes an opt-in local schedule runner with fixed review/recap actions; Patch support needs its reviewed adapter. A running host is required for independent execution and no host task slot is used. Never give the model shell, installer, schedule-editing or worker-creation capabilities. Proof and Trace are distinct workers; Patch is a separate IT specialist.
