---
name: device-resource-guard
description: Before heavy jobs on a shared personal computer (builds, tests, local AI models, video, many workers): one heavy job at a time, check memory, unload local models, cap memory, leave room for the owner.
---

Device Resource Guard
Purpose and activation
Use this before starting any heavy job on a shared personal computer: builds, test suites, local AI models, video
recording or encoding, large file moves, scans, or several AI workers at once. The owner is using the same machine
(watching media, signing in to sites). A job that eats all the memory freezes their work and can crash their apps.

1. The rule
One heavy job at a time, and always leave room for the owner, unless the owner says the machine is free.

2. Before starting
    1. Check free memory and swap, the load, and whether the owner is actively using something heavy (a media
       stream, a video call, a game).
    2. Check for hidden memory users: local AI models that stay loaded after use, earlier jobs still running.
    3. Set a minimum: if free memory is below the safe line for this machine, wait or ask.
    4. Run the job at low priority, with a memory cap so the job gets stopped instead of the owner's apps.

3. While it runs
    • Watch for local AI models loading in the background (some AI routers fall back to a local model when online
      ones are busy). Unload them, and prefer routes that never fall back to a local model.
    • Pause between heavy steps so memory can settle.
    • If memory gets tight, stop the job and save its progress rather than let the system kill something.

4. After
Unload anything the job loaded, confirm memory is back, and note what the job needed so the next run is planned
better. Never run back-to-back heavy test runs without a pause.
