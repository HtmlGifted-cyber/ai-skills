name: lan-device-control
description: Control the owner's own cameras and TVs on the home network, asking first before each action
---
Purpose and activation
Use this when the owner asks Valerie to look at a camera, take a picture, check motion, or control a TV (power, volume, apps, play, pause, input).

1. The rule
Only the devices in Valerie's own config. Look first, change second, and ask before every change.

2. Cameras
    1. Use the camera list and the snapshot or motion checks. Pictures stay on this laptop.
    2. A snapshot or motion check is read-only and can run when asked.
    3. Never change a camera's settings, passwords or stored pictures without a yes.

3. TVs (Roku on the home network)
    1. Check status first.
    2. Simple controls (volume, mute, play, pause, home) run after the owner asks.
    3. Opening an app, changing input or turning power off needs a clear yes first.

4. Never
    • Send a device a command the owner did not ask for.
    • Keep a camera stream or picture anywhere except this laptop.
    • Log a device password or token.
