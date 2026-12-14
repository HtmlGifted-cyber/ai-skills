---
name: skill-menu
description: Show the current Dot skill menu when a user types ?skills or asks to browse and choose a skill in text chat.
---

# Dot Skill Menu

Use `?skills` on its own as a text-chat convention for opening the skill menu. This is an instruction for an assistant that already knows this convention, not a native ChatGPT command or an installation method. Leave a bare question mark and question marks in ordinary messages alone.

1. Read the current [Dot skill index](../README.md) from an authorized source. If it is unavailable, say so; don't present remembered entries as the current catalog.
2. Show the indexed skills with their names and short purposes. If there are many, group them by purpose or offer a filtered view. Accept a reply with the skill name or its number in the menu.
3. Open only the selected skill from the index. If the user only browsed or selected a skill, ask what they want to use it for. If their task is already clear, apply the skill to that task within existing permissions. Choosing a skill is not permission to take an external action.
4. If the menu convention isn't recognized, the fallback is plain text: “Show me the Dot AI Skills menu from the current index.”

Example: `?skills` → list the current choices → “Check Before Handoff” → open that skill and ask what to verify if no task was supplied.
