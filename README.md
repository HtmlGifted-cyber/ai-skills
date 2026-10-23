# AI Skills

Reusable skills and instruction sets for AI assistants, maintained by Jeremy A. Henry ([@HtmlGifted-cyber](https://github.com/HtmlGifted-cyber)).

Each skill is written once in plain language (`universal/`) and packaged for the assistants that support skills or custom instructions.

| Folder | Assistant | How to use a skill |
|---|---|---|
| `universal/` | Any assistant | Paste the Markdown file into the assistant's custom instructions, system prompt or project knowledge. |
| `claude/` | Claude (Claude Code, Claude apps) | Copy the skill folder into `~/.claude/skills/` (Claude Code) or upload it as a skill in the Claude app. |
| `chatgpt/` | ChatGPT | Create a custom GPT or Project and paste the universal file into its instructions or knowledge. |
| `gemini/` | Gemini | Create a Gem and paste the universal file into its instructions. |
| `copilot/` | Microsoft Copilot / GitHub Copilot | Add the universal file as custom instructions (for GitHub Copilot: `.github/copilot-instructions.md`). |
| `kimi/` | Kimi | Paste the universal file at the start of a conversation or into a saved prompt. |
| `perplexity/` | Perplexity | Create a Space and paste the universal file into its instructions. |
| `alexa/` | Alexa | Alexa has no custom-instruction slot for these skills yet; this folder holds notes for future voice versions. |

## Skills

| Skill | What it does |
|---|---|
| [prompt-injection-protection](universal/prompt-injection-protection.md) | Spots instructions hidden in documents, web pages, emails and tool results, keeps the useful content and ignores the attempted takeover. |

## Notes

- Skills supplement an assistant's own rules; they never override them.
- Nothing here contains keys, passwords or private data. Please report anything that looks wrong through an issue.

License: MIT (see LICENSE).
