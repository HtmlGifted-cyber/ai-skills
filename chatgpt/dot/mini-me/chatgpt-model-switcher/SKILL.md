---
name: chatgpt-model-switcher
description: Choose the ChatGPT or Codex model, reasoning level and speed that fit the task, switch only through the real picker, and never spend credits without approval.
---

# ChatGPT Model Switcher

Use in ChatGPT or Codex when choosing a model, reasoning level or speed for a task. Model, reasoning and speed are three separate settings; choose each one on purpose. Check the actual surface, picker, plan and account before applying any example below. An assistant's persona name is not proof of which model is running.

## 1. Route the task, not the conversation

| Tier | Use it for | Starting point |
|---|---|---|
| Quick Relay | Greetings, status, formatting, passing an approved prompt on unchanged | **Instant** on the current model. Use the system clock or plain code for fixed steps. |
| Chill | Conversation, voice chat, short drafts, simple searches and summaries | Stay on the current model at **Instant**. Use **Medium** only when a step needs real synthesis. |
| Workload | Multi-file builds or debugging, staged releases, unclear evidence, reviews with consequences | A Sol or Astra model at **Medium** or **High**, Standard speed |

- A voice chat can stay Chill while one task inside it goes to Workload.
- A short prompt is not always a simple task.
- A lookup still needs Search or an authorized connector; a bigger model does not replace missing access.

## 2. The three settings

**Model.** In a name like GPT-6.1 Terra, 6.1 is the version and Terra is the family. As of the review date:
- **Luna:** quick everyday answers.
- **Terra:** general everyday work, such as summaries, screenshots and forms.
- **Sol:** balances speed and reasoning for multi-step questions.
- **Astra:** the most demanding work, such as several reports at once or debugging across files.

Capability varies by version, so compare versions, not only family names.

**Reasoning level.** Sometimes called thinking level. It runs from **Instant** through **Medium**, **High** and **Extra High**. On Pro, a top level is labelled **Pro** in ChatGPT and **Ultra** in Codex. The levels you see depend on the model and plan.
- Start low.
- Raise it for one follow-up without changing model.
- Return to Instant afterwards.
- On Free and Go there is no picker. Use **Think** on web, or **Think harder** on mobile, for one message.

**Speed.** **Standard** is the default.
- **Fast**, and on some plans **Ultrafast**, appears behind the lightning bolt where the plan allows it.
- On personal plans, Fast generally costs about twice the Standard credit rate, and Ultrafast costs several times more.
- Use Standard unless the user asks for speed and accepts the cost.

## 3. Check usage before heavy work

- Instant text chats don't draw on the shared allowance. Higher reasoning, advanced models, Voice and images do. That includes higher reasoning that ChatGPT picks automatically from Instant.
- Check **Settings → Usage** for the allowance left and the reset times. Plus has a 5-hour and a weekly limit; Pro has a weekly one. A 5-hour reset doesn't refill the weekly allowance.
- After a limit, Codex can use credits already in the balance. Treat that as spending: get the user's OK first, or wait for the reset. Never buy credits or turn on auto-reload.
- Never rotate accounts or workspaces to get around a limit.

## 4. Switch honestly

- **Chat or voice:** you cannot change your own model. Tell the user the exact picker steps, for example: "Select the model name in the message box, choose GPT-6.2 Sol, set High, keep Standard speed." Don't claim the conversation switched.
- **Codex desktop or CLI:** use its model selector or the documented CLI model setting. After the next run, confirm the model shown. Don't override a setting the user pinned.
- **No selector, or the option is missing:** recommend the closest available setting and say what is missing. Continue on the current model only if it can pass the task's checks; otherwise write a short hand-over: goal, scope, evidence, done steps, open checks, next step.
- If a quality check fails, retry once at the next reasoning level, or on one stronger model, with the failure attached. Pick one escalation, not both.
- Never automatically repeat a send, publish or charge after an unclear result. Check its state first.

**Route result:** tier | model, reasoning and speed (selected or recommended) | reason | status: switched and confirmed, recommendation only, fallback, or blocked | check result.

## 5. Starting points

| Task | Try first, if offered |
|---|---|
| Quick Relay or status | Instant on the current model |
| Chill: voice, simple research with Search, summaries | Current voice model, or Instant for a separate text task. Medium for deeper synthesis. |
| Bounded Workload: clear code edits, data checks with a known answer | GPT-6.1 Terra or GPT-6.2 Sol at Medium |
| Complex Workload: staged releases, multi-file diagnosis, test and rollback gates | GPT-6.2 Sol at High, Standard speed |
| Hard blocker that persists | With the failure evidence: Extra High, or a stronger model such as GPT-6.3 Astra. Not both by reflex. |

## 6. Dry runs

| Situation | Expected outcome |
|---|---|
| Pass an approved prompt on word for word | Quick Relay at Instant. Exact wording. Send only with permission. |
| Complex build with test gates | Workload: Sol at High, Standard speed. Test in order and stop at a failed gate. The model choice is not release approval. |
| Allowance used up, no budget approved | Stay on Instant for text-only work, or wait for the reset shown in Settings → Usage. No credits without the user's OK. |
| No model selector on this surface | Give the exact setting to pick. No false "switched" claim. |

## Sources

Verify model names, levels, speeds and limits against these before relying on them:
- [Choosing a model in ChatGPT](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt)
- [ChatGPT rate card for Plus, Pro, and Business](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business)
- [Introducing GPT-6.1 Terra](https://openai.com/index/introducing-gpt-6-1-terra/)

Last checked against those pages on December 16, 2026. Refresh against the live picker before relying on any example.
