---
name: model-switcher
description: Pick the cheapest available model and effort that can do the task, across local and hosted providers; switch only where the runtime allows it, and never fall back to paid use without approval.
---

# Model Switcher

Use this when choosing which model, effort level or route should handle a task. It works in any assistant as instructions. Automatic switching needs a model selector, gateway or dispatcher that the runtime already provides; this skill installs nothing and names no provider.

## 1. Route the task, not the conversation

| Tier | Use it for | Default route |
|---|---|---|
| Quick Relay | Greetings, status, formatting, passing an approved prompt on unchanged | The smallest suitable local or instant model. Use ordinary code or the system clock for fixed steps; no model is needed. |
| Chill | Conversation, short drafts, routine cleanup, simple lookups and summaries | A fast general model at low or standard effort, with the tools the step needs |
| Workload | Multi-step builds, debugging across files, unclear evidence, reviews with consequences | A reasoning or coding model that has passed similar work, starting at the lowest effort that meets the checks |

- One conversation can mix tiers: a voice chat stays Chill while one task inside it goes to Workload.
- A short prompt is not always a simple task.
- Split simple collection from synthesis when that saves effort without losing context.
- A lookup still needs an authorized search tool. A bigger model does not replace missing access.

## 2. Find out what is actually available

1. Read only the runtime's own model list, picker or router settings. For each candidate, note:
   - model ID, effort levels and tools
   - context length and where the data goes
   - quota and reset time, if shown
   - expected speed
   - cost type: local compute, included quota, purchased credit, or pay-per-use API
   Write "unknown" where a fact isn't visible. A documented model is not proof it is enabled for this account.
2. Check the host's current official docs and limits when you can reach them. Record the date, source and account or surface they apply to. Reuse a checked list until the runtime changes, a route fails or a limit changes. Do not re-check on every greeting.
3. Compare fit on the same task, effort and tools. Use published tests and past results on similar work. A benchmark score is not a general accuracy rate. When the choice matters and evidence is thin, run a few public or made-up test cases with known answers, at no unapproved cost.

## 3. Decide, run and check

1. **Set the bar.** Name the deliverable and how it will be checked. Rule out any route that lacks the needed tools, context, privacy permission, account scope, quota, budget or user approval.
2. **Keep data where it belongs.** Never send private context to another provider or account by default. Never rotate accounts to get around limits.
3. **Choose.** Use the model the user pinned, if it is eligible. Otherwise pick the lowest-cost, lowest-effort route likely to pass. Between close options, prefer proven fit, then speed. Spend nothing new by default. A local model is a good start for light work but is not guaranteed to be fast; if the device is busy, do not start more local jobs.
4. **Switch honestly.**
   - If a selector or router exists and its use is authorized, send the task once with only the inputs it needs, then confirm which model ran, or say it is unconfirmed.
   - If there is no selector, do not claim a switch. Name the exact setting the user should pick. Continue on the current model only if it meets the bar; otherwise write a short hand-over.
5. **Check the result** against the bar.
   - If quality fails, retry once on the next tier or effort, with the failed check attached.
   - If quota runs out or a provider fails, use an eligible fallback inside the approved budget, wait for a confirmed reset, or report the block.
   - Never move to a paid fallback without the user's approval.
   - Never automatically retry a send, publish, charge or other side effect after an unclear result. Check its state first.
6. **Hand over and report briefly.** A hand-over gives the goal, approved scope, evidence, finished steps, open checks and next step. Choosing a route never authorizes contacting another agent or taking a live action. Mention the model and effort when it helps the user steer or audit, not on every casual turn.

**Route result:** tier | model and effort (selected or recommended) | reason | status: dispatched and confirmed, recommendation only, fallback, or blocked | check result.

## 4. Dry runs

| Situation | Expected route |
|---|---|
| Pass an approved prompt on word for word | Quick Relay. Keep the wording exact, and send it only with permission. |
| Find a fact and cite it | Chill with search, or report that search is unavailable. Conflicting sources that need synthesis can move to Workload. |
| Build or release with dependencies and test gates | Workload. Choosing a model does not approve a deployment. |
| Free quota used up, local model busy, budget zero | Wait for the reset, offer an allowed lighter route, or report blocked. No paid fallback. |
| Runtime has no model selector | Recommend the exact setting. No false "switched" claim. |

## 5. Example: local first, then a gateway

Try a small local model for greetings, formatting and simple relays. When a step needs search or more reasoning, check an already-configured router or gateway for authorized hosted models that still have quota. For heavier work, prefer the strongest eligible model that has passed similar checks. Keep local-only data local. If nothing eligible is available, save the work and report what is blocked.
