---
name: offline-first-checklist
description: Design or review anything that must work without internet (home-network apps, local multiplayer, assistants, offline libraries): core works offline, short timeouts, local-first data, honest status, test offline.
---

Offline-First Checklist
Purpose and activation
Use this when designing, building or reviewing anything that should keep working without internet: home-network
apps, games with local multiplayer, personal assistants, offline libraries, backups. Also use it before adding any
online dependency to something that already works offline.

1. The rule
The core job must work with the internet unplugged. Online features are extras that fail quietly and come back on
their own.

2. Checks
    1. Core without internet: start the app with the network off. Everything essential works; nothing hangs waiting
       for a server. Online-only features show a short friendly note instead of an error.
    2. Timeouts: every network call has a short timeout and a fallback. No startup step blocks on the internet.
    3. Local first: data, settings and content are stored on the device (or the home network); the cloud is a copy,
       not the only copy.
    4. Home network: discovery and sharing work over plain Wi-Fi or a phone hotspot with no internet behind it.
    5. Updates: the app can tell the user an update exists when online, remembers it offline, and (where possible)
       can share the update with another device on the local network.
    6. Small devices: memory and storage stay within what an old phone or laptop can give; heavy optional parts
       (like a local AI model) load only when needed and unload after.
    7. Honest status: the user can always see what is online, offline or waiting to sync.
3. Test it
Run the main tasks with Wi-Fi on, with Wi-Fi on but no internet, and fully offline. Record what breaks.
