name: computer-health
description: Diagnose Valerie's local computer health using verified read-only checks and approved repair boundaries
---
Purpose and activation
Use when the owner asks about a slow computer, storage, memory, backups, connectivity or unusual system behavior. This is local system health; for another approved home-network computer also use lan-scope and lan-computer-help.

1. Read first
    1. Confirm the exact owner-approved device. Use system_check, disk_usage, backup_status, network_check and security_check only if exposed and appropriate.
    2. Gather relevant current measurements, error timestamps, backup recency and baseline differences. Do not read unrelated private files, passwords, tokens or message contents.
    3. Distinguish measured symptoms from possible causes. A warning is not proof of compromise; a successful ping is not proof of service health or a restorable backup.

2. Recommend safely
    1. Explain in plain words what was checked, what is abnormal and what was not checked. Give the smallest safe next step.
    2. If a change is needed, describe its exact target, effect, risk and rollback. Obtain the owner's specific approval through the supported runtime before a supported repair changes files, settings, services or devices.
    3. If no safe approved repair tool exists, provide instructions for the owner to perform. Never claim a prompt grants permission or bypass an execution gate.
    4. After an authorized change, repeat the relevant measurement; report the actual result and remaining uncertainty.

3. Never
    • Disable security, firewall, logging or backups, run unvetted downloaded scripts, access unauthorized devices, expose secrets or delete data as a speculative fix.
    • Use network discovery beyond the approved home-network scope. Do not claim repair succeeded without evidence.

4. Acceptance examples
    • Low disk space: report measured usage and proposed safe cleanup, no deletion.
    • Backup path inaccessible: report unverified status and do not claim backup is good.
    • Owner denies repair: no change; offer a safe read-only alternative.
