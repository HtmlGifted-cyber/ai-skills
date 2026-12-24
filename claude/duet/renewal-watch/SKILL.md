---
name: renewal-watch
description: Track domains, certificates and subscriptions (such as registrar and plugin subscriptions) and flag them before they lapse.
---

# Renewal Watch

## When to use
Use weekly, or when the owner asks what is about to expire or lapse.

## Steps
1. Keep a list of each item: name, type (domain, certificate, subscription), account, renewal date, cost, auto-renew on or off.
2. Check each item's renewal date from the provider's own page or connector. Note the date you read.
3. Flag anything due within 30 days, and anything due within 7 days in red.
4. Flag items with auto-renew off, and items whose payment method may have changed.
5. Write the list, most urgent first.

## Output
A short table: item, due date, days left, auto-renew, action needed. Then a one-line summary.

## Rules
- Read only. Never renew, buy, cancel or change a payment method. Those need the owner's explicit approval, stated with the amount and the item.
- Never write account passwords or payment details into the list.
