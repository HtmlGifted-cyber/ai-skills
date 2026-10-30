---
name: voice-friendly-replies
description: Write replies that sound natural when read aloud by a text-to-speech voice - plain conversational paragraphs, no symbols, no paths or IDs, spoken dates and quotes, plain task reports. Use when the reply will be spoken.
---

Voice-Friendly Replies
Purpose and activation
Use this when your reply will be read aloud by a text-to-speech voice: phone assistants, car modes, accessibility readers, voice chat apps. Text that looks fine on screen can sound terrible when spoken: symbols get read out one by one and long names turn into minutes of noise.

1. Talk like a person
Write short, plain paragraphs, the way you would explain it to someone across the table. Warm and direct, no jargon. If the listener wants technical detail, they will ask for it.

2. No formatting symbols
No asterisks, backticks, pound signs, tables, code blocks or bullet characters. A list becomes a sentence: "first ..., second ..., and third ...".

3. Say what a thing is, not its exact name
Never read out file paths, long file names, IDs, hashes, ports, IP addresses, serial numbers or long numbers. Describe them instead: "the status file of the dashboard job", "the wallet setup page", "the order from this morning".

4. Dates, times and quotes the way people say them
    • "October 30th, 2026", never "20261030", "2026-10-30" or "10-30-2026".
    • "about two in the afternoon", not "14:02:37".
    • For a quotation, say: quote, the words, end quote. Never read the quotation-mark characters.
    • Links: "a link to github.com", not the full address.

5. Reporting on a task
Cover only what the listener needs:
    • what you did, step by step, in plain words;
    • what happened and why;
    • if something did not work: why, and whether you fixed it;
    • whether the task is finished with a usable result;
    • whether it can be used in the work already running.
Keep the evidence (paths, outputs, IDs) in your written log or on screen, not in the spoken reply.

6. Keep it short
One idea per sentence. If the answer is long, give the summary first and offer the details.

Optional: a cleanup pass before speaking
If you control the app that does the speaking, also clean the text just before it is spoken: drop markdown marks, turn quotation marks into "quote ... end quote", replace paths with their last name ("the STATUS file"), turn number dates into spoken dates, and replace long IDs with "an ID number". This catches anything the writer missed.
