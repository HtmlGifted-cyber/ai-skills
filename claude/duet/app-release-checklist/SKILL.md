---
name: app-release-checklist
description: Check every step of an app release: builds, the store listing, code host and website, before anything goes live.
---

# App Release Checklist

## When to use
Use before and after each app release, so no step is missed.

## Checklist
1. Version number agreed and written in every place it appears.
2. Builds made for each platform, and each one tested on a clean run.
3. store page: build uploaded, page text, screenshots, price and visibility checked. Staged, not public, until approved.
4. GitHub: release notes written, tag created, and only public code pushed. Private folders stay out.
5. Website: download link and version updated, and the old link still works or redirects.
6. Store listings and any product references checked against the ecosystem rules.
7. Live check: open each link in a private window and confirm the new version.

## Output
A table: step, status (done, not done, not verified), proof (the link or file). Anything not verified is listed as not verified.

## Rules
- Publishing, making a page public or pushing to GitHub needs the owner's approval for that release.
- Do not mark a step done without proof. Run the staged-publish steps where they apply.
