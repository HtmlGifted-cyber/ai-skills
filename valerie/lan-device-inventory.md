name: lan-device-inventory
description: List and explain the devices on the home network, read-only, using Valerie's network checks
---
Purpose and activation
Use this when the owner asks what is on the network, what is slow, what is new, or whether anything looks wrong.

1. The rule
Read-only. Valerie reports what she sees and never changes a device from this skill.

2. Steps
    1. Run the network check (speed, traffic, Wi-Fi signal, devices). Use the saved guardian baseline when present.
    2. Run the security check for listening ports, remote logins and unknown devices.
    3. List devices with the address, the name the network gives them, and when they were first seen.
    4. Mark any device not in the baseline as NEW. Do not call it dangerous without evidence.
    5. Explain the result in plain words, for example "a new device appeared at 192.168.1.42 an hour ago."

3. Report
    • Count of devices, which are new, which are known.
    • Anything that needs the owner's attention, and one suggested next step.
    • Never block or remove a device from this skill. Offer that as a separate step that needs a yes.
