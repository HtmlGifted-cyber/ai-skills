---
name: search-coverage
description: Check for missing pages, filters and inaccessible sources before claiming all or none.
---

# Search Coverage

Use when a conclusion depends on a complete search, count or absence. Skip requests for a sample or one known record.

1. Define the requested set, sources, date boundaries, time zone and inclusion rules. Ask only if ambiguity materially changes the answer. Stay within authorized scope.
2. Inspect default filters, archive visibility, result caps and continuation tokens. Follow authorized pages to exhaustion. Track unique records by stable reference across overlapping pages. Keep ambiguous matches separate.
3. Compare with any reliable total for the same scope. Check whether results shifted during paging. Stop on a repeated cursor, inaccessible source, changing set or unexplained discrepancy. Complete independent sources where possible.
4. Report the verified count, coverage and missing portion. Give a lower bound only for confirmed distinct matches. Say “none” only for an exhausted, reliable scope. Ask for the narrowest missing input if a complete answer still matters.

Fictional example — Count all open repair tickets across two queues. The first returns 20 then 6 with one repeat and no further page. The second is inaccessible. Report at least 25 distinct open tickets, with the second queue unchecked. Do not give 25 as the combined total.
