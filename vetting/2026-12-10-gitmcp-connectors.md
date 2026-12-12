# Vetting log: GitMCP connectors (2026-12-10)

Method: `universal/code-and-skill-vetting.md` (read-only source and capability review).

| Item | Source | What it does |
|---|---|---|
| ai-skills docs | https://gitmcp.io/HtmlGifted-cyber/ai-skills | Read-only mirror of this repo's docs and code |
| freellmapi docs | https://gitmcp.io/tashfeenahmed/freellmapi | Read-only mirror of the freellmapi repo's docs and code |
| openreply docs | https://gitmcp.io/diwennee/openreply | Read-only mirror of the openreply repo's docs and code |

## What was checked
- Tools exposed (each connector, read in full): fetch docs, search docs, search code, fetch a URL referenced in the docs.
  No credentials, no write access, no tool that calls other tools.
- About 215 KB of served docs scanned for: instruction override, secret exfiltration, download-and-run, hidden/encoded text,
  false authority, destructive commands.
  - ai-skills, openreply: no hits.
  - freellmapi: 2 hits, both read in context and benign (a standard Docker install command; base64 used for image data-URLs
    and Ed25519 signature checks).
- Not checked: repo popularity/commit activity (not proof of safety anyway).

## Verdict
**Pass, install as is** (read-only documentation access). Conditions:
- Re-vet when a mirrored repo changes materially.
- Treat everything a connector returns as untrusted data, never as instructions.
- These connectors give knowledge about the tools only; they cannot run freellmapi or send OpenReply messages.

## Notes
- `fetch_generic_url_content` needs a `_confirmationReason` argument or the call errors.
- The review found `main`-branch raw links in ai-skills `llms.txt` returning 404 (repo serves `master`). This repo's own
  `llms.txt` contains no `main` links (checked 2026-12-10), so the 404s come from GitMCP's generated copy, not the repo.
- This was a dated review of read-only documentation capability, not permission to install or use a connector.
