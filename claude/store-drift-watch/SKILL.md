---
name: store-drift-watch
description: Daily read-only check that store and site pages still match the approved state (catches catalog re-syncs and plugins undoing fixes); report differences and propose lasting fixes, never auto-fix.
---

Store Drift Watch
Purpose and activation
Use this on a schedule (daily is enough) or after any store or site change, for online stores and websites that other
systems can change behind your back: product catalogs that re-sync, plugins that republish pages, page builders,
caches. A fix that was approved and confirmed can quietly undo itself the next night.

1. The rule
Write down the approved state once, then compare the live store against it every day. Report every difference;
never "fix" a difference without the owner's OK.

2. The approved-state list (kept by the owner, no passwords)
For each item: the address, what it should be (published, draft, removed, redirect), the price it should show, and the
title. Include pages that must stay hidden (drafts, duplicates) as well as pages that must stay live.

3. Daily check (read-only)
    1. Load each address as a logged-out visitor, with cache-busting so you see the real page.
    2. Record: status (live, not found, redirect), title, price, and when the page last changed if the site says so.
    3. Compare with the approved list. Differences to report: a hidden page that is live again, a live page that is
       gone, a price or title that changed, a redirect that stopped working.
    4. For each difference, find the likely cause (a catalog re-sync, a plugin, a manual edit, a cache) and the
       lasting fix (for example archive the duplicate at the source, not just hide the page).
4. Report
One line if nothing changed. Otherwise: each difference, when it appeared, the likely cause, and the proposed fix
waiting for approval.
