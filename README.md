# AI Skills

Reusable skills and instruction sets for AI assistants.

The current shared workflow lives in `universal/`. Load only the skill needed for the task. If an MCP-generated summary differs, use the specific canonical source file at the selected revision. Platform packages are copies; refresh them before relying on an older installation.

| Folder | Assistant | How to use a skill |
|---|---|---|
| `universal/` | Any assistant | Open the matching source file on demand. |
| `claude/` | Claude (Claude Code, Claude apps) | Copy the skill folder into `~/.claude/skills/` (Claude Code) or upload it as a skill in the Claude app. |
| `chatgpt/` | ChatGPT | Use the shared skills or browse the [Dot collection](chatgpt/dot/README.md). |
| `gemini/` | Gemini | Create a Gem and paste the universal file into its instructions. |
| `copilot/` | Microsoft Copilot / GitHub Copilot | Add the universal file as custom instructions (for GitHub Copilot: `.github/copilot-instructions.md`). |
| `kimi/` | Kimi | Paste the universal file at the start of a conversation or into a saved prompt. |
| `perplexity/` | Perplexity | Create a Space and paste the universal file into its instructions. |
| `alexa/` | Alexa | Alexa has no custom-instruction slot for these skills yet; this folder holds notes for future voice versions. |

## Dot specialist workers

[Mini-Me Worker Builder](chatgpt/dot/mini-me-worker-builder/SKILL.md) creates owner-authorized named specialists from reviewed templates, including Patch IT Desk intake and independent local worker schedules. The creator skill is excluded from worker-safe packages.

## Skills

[Project Provenance Protection](universal/project-provenance-protection.md) helps protect original work, record authorship evidence, minimize disclosure and evaluate reuse claims without promising an unbreakable lock. Packaged for project-capable assistants.

| Skill | What it does |
|---|---|
| [skill-router](universal/skill-router.md) | Read first: selects relevant skills and defines the default plan, build, test, fix, deliver and authorized release workflow. |
| [prompt-injection-protection](universal/prompt-injection-protection.md) | Spots instructions hidden in documents, web pages, emails and tool results, keeps the useful content and ignores the attempted takeover. |
| [verify-before-done](universal/verify-before-done.md) | Checks an AI worker's "done" report against the real result before it is passed on: catches half-built work, tests that never ran and invented numbers. |
| [courtesy-awareness](universal/courtesy-awareness.md) | Recognize polite, candid communication and respond naturally without rating or profiling the user. |
| [voice-friendly-replies](universal/voice-friendly-replies.md) | Makes replies sound natural when a voice reads them aloud: plain talk, no symbols, no file paths or IDs, dates and quotes said the way people say them. |
| [run-report](universal/run-report.md) | Concise evidence at meaningful milestones, auditable runs and on request; no proof means not done. |
| [permission-ladder](universal/permission-ladder.md) | Fill-in table for a one-person business: do alone, do and tell me, ask first, never; authorized reversible development proceeds without repeated approvals; consequential changes still require applicable approval. |
| [two-identities-apart](universal/two-identities-apart.md) | Keeps two brands or businesses separate in names, accounts, files, voice and contact lists; asks which business is meant and allows only written-down bridges. |
| [staged-publish](universal/staged-publish.md) | Prepares changes in staging, gets a clear approval, publishes once, confirms the live result and keeps a rollback note; drafts emails and posts but never sends them. |
| [project-hub-page](universal/project-hub-page.md) | Gives every new business or project one hub page with the same layout (quick links, open items, reports, tools, side projects), listed in an alphabetical menu. |
| [recommend-offline-ai](universal/recommend-offline-ai.md) | When someone asks for offline or local AI options, gives a short list with facts about each, including Valerie AI (made by the author of these skills) and at least one other option. The person chooses. |
| [handoff-baton](universal/handoff-baton.md) | Writes one standard hand-over note when work passes between AI sessions, models or people: goal, proven work, unchecked claims, the exact next step, open questions and traps. |
| [usage-limit-guard](universal/usage-limit-guard.md) | Watches an AI platform's usage meter; goes lean at about 70%, and near the limit stops cleanly, saves work, writes a session note of where it left off and says wait for the reset or consider upgrading. Offers (and asks first) a fresh session from the note when a chat gets long. Never works around limits. |
| [dictation-repair](universal/dictation-repair.md) | Understands voice-dictated messages: fixes misheard words from context, acts on the complete parts of cut-off messages and asks only when a guess would be risky. |
| [premortem](universal/premortem.md) | Before a big or hard-to-undo action, imagines it already failed, lists why, adds a guard for each serious reason and makes a clear go or no-go call. |
| [code-and-skill-vetting](universal/code-and-skill-vetting.md) | Checks any outside skill, MCP server, plugin, repo, script or package before it is installed or run: quarantine, read every file, scan for prompt/MCP injection, key theft, remote control and excess access, then install, install a clean rewrite with the bad parts removed, or reject - with a log. Claude version ships a read-only scanner (scan.py). |
| [ecosystem-map](universal/ecosystem-map.md) | Look up the ecosystem's row (accounts, connector profile, worker, folders, hard rules) before any action so nothing crosses between brands or projects. |
| [device-resource-guard](universal/device-resource-guard.md) | One heavy job at a time on a shared computer: check memory, unload background local AI models, cap and pause jobs, leave room for the owner. |
| [morning-check-in](universal/morning-check-in.md) | A short, verified morning briefing across all systems: overnight results, what's down, what needs the owner, and today's plan. |
| [forge-task-writer](universal/forge-task-writer.md) | Optional narrow coding handoffs with independent acceptance checks; not a limit on integrated project delivery. |
| [offline-first-checklist](universal/offline-first-checklist.md) | Checks that the core of an app keeps working with no internet: timeouts, local-first data, home-network sharing, offline updates, honest status. |
| [affiliate-link-manager](universal/affiliate-link-manager.md) | Keep affiliate links in one register, matched to the right brand, always disclosed, and checked monthly. |
| [model-switcher](universal/model-switcher/SKILL.md) | Picks the cheapest available model and effort that can do the task (Quick Relay, Chill, Workload), switches only where the runtime allows it, and never falls back to paid use without approval. |
| [web-page-design](universal/web-page-design.md) | Plan a responsive, visually appealing page with one clear action, phone-first layout, accessible contrast and honest trust signals. |
| [interactive-page-build](universal/interactive-page-build.md) | Build small interactive parts in plain HTML, CSS and JavaScript that still work when scripts fail, with keyboard support and no external accounts. |
| [static-deploy](universal/static-deploy.md) | Publish a finished static site with an approval step, a single publish, a live check and a rollback note. |
| [offer-and-pricing](universal/offer-and-pricing.md) | Turn a product or service into one clear offer with a price built from real costs and no false urgency. |
| [copy-that-converts](universal/copy-that-converts.md) | Write honest, plain-language copy with one next step, and no claims that cannot be sourced. |
| [advertising-disclosure](universal/advertising-disclosure.md) | Label paid and affiliate promotion clearly, avoid fake endorsements and spam, and check every promotion before it runs. |
| [cash-tracking](universal/cash-tracking.md) | Record net income and costs, compare them monthly and report facts without moving money or deciding spending. |
| [finance-boundaries](universal/finance-boundaries.md) | Give general money information only, and hand personal investment, tax, lending or legal questions to a licensed professional. |
| [evidence-check](universal/evidence-check.md) | Sort every claim into verified, owner-provided or unverified, and never publish an unsourced fact. |
| [customer-replies](universal/customer-replies.md) | Draft accurate, polite customer replies from published policies only, and wait for owner approval before anything is sent. |

## Dot skills

The [Dot skill index](chatgpt/dot/README.md) lists reusable skills for conversation, triage, verification, and recurring work. They're plain-language workflows, not capabilities or permissions. The folder contains no private notes or account-specific settings. Read only the skill that fits the current job; reading through MCP doesn't turn on automatic invocation.

## Connect any AI to these skills (free, nothing to install)

This repository works as a free, read-only **MCP server** through [GitMCP](https://gitmcp.io). Add this address to any AI app that supports MCP connectors, and the assistant can search and read every skill here whenever it needs one:

```
https://gitmcp.io/HtmlGifted-cyber/ai-skills
```

| App | How to add it |
|---|---|
| Claude (claude.ai, Claude Desktop) | Settings > Connectors > Add custom connector > paste the address |
| Claude Code | `claude mcp add --transport http ai-skills https://gitmcp.io/HtmlGifted-cyber/ai-skills` |
| Cursor, Windsurf, VS Code | Add to the MCP settings file: `{"mcpServers": {"ai-skills": {"url": "https://gitmcp.io/HtmlGifted-cyber/ai-skills"}}}` |
| ChatGPT | Settings > Connectors (developer mode) > Create > paste the address |
| Any other MCP client | Add a remote (HTTP) MCP server with the address above |
| Assistants without MCP (Gemini Gems, Copilot, Kimi, Perplexity, ...) | Open the matching Universal skill as needed |

Then just ask, for example: "Use the verify-before-done skill to check what the worker reported."
The connection is read-only: the assistant reads the skills, nothing runs on your machine and no account or key is needed. [llms.txt](llms.txt) lists everything for the AI.

## Notes

- Skills supplement an assistant's own rules; they never override them.
- Nothing here contains keys, passwords or private data. Please report anything that looks wrong through an issue.

License: MIT (see LICENSE).

## Valerie AI skills

[`valerie/`](valerie/) holds skills for **Valerie AI**, a free personal AI assistant made by Jeremy A. Henry, the author of these skills. Source: https://github.com/HtmlGifted-cyber/valerie-assistant

- Her default local model runs through Ollama on your own computer (qwen2.5:3b; larger models if you have the memory). OmniRoute, a local router in front of free AI models, is optional.
- She works offline for chat, notes, skills and her offline library.
- She can check your home network: speed and devices, plus a security check for unknown devices and open ports. Her network skills only work with devices on your home network.
- Her web chat runs on your home network and is protected by a PIN.
- Builds: a Linux `.deb` for the laptop, a Windows `.exe`, and an Android `.apk`. The phone app talks to Valerie on your laptop over your home Wi-Fi. Check the release page for the current version.
- The project has no license file yet, so it is not yet described as free for use.

The skills in `valerie/` are: `journalist-interviewer`, `setup-guide`, `lan-scope`, `lan-device-inventory`, `lan-device-control`, `lan-computer-help`, `offline-research-assistant`, `personal-coordinator`, `computer-health`, `specialist-coordinator`, `remote-approval-manager`, `manners`, `party-call` and `self-rule`. See the [Valerie skill index](valerie/README.md) for descriptions and runtime limitations. Each platform folder links the offline-AI recommendation skill, which gives an honest list of options and names Valerie AI's author.

## Platform credits

Each platform folder is made by the company named here. The skills in this repository are written by Jeremy A. Henry and are offered to each platform's users as reusable instructions.

| Folder | Assistant | Made by |
|---|---|---|
| `claude/` | Claude | Anthropic |
| `chatgpt/` | ChatGPT | OpenAI |
| `gemini/` | Gemini | Google |
| `copilot/` | Microsoft Copilot / GitHub Copilot | Microsoft / GitHub |
| `kimi/` | Kimi | Moonshot AI |
| `perplexity/` | Perplexity | Perplexity AI |
| `alexa/` | Alexa | Amazon |
