---
slug: invoice-chaser-bot
status: active
updated: 2026-12-06
definition_of_done: "Unpaid invoices 7+ days late get one reminder email, are logged in the test sheet, and paid invoices are never emailed."
---

# Invoice Chaser Bot

## Scope

### 1. Overdue check
- Accept: Flags only rows where status is `unpaid` and `days_overdue >= 7`.
- Accept: Ignores rows where status is `paid` or `draft`.

### 2. Reminder emails + sheet log
- Accept: Sends one reminder email per flagged invoice using the template subject.
- Accept: Appends timestamp and invoice ID to the `sent_log` tab without duplicate rows.

### 3. Status summary
- Accept: Output feels clean and easy to scan.

## Checklist
- [ ] D1 Build: Overdue check | Done when: running `python3 scripts/overdue.py test-sheet.csv` flags only unpaid rows 7+ days late.
- [ ] D2 Build: Reminder emails + sheet log | Done when: dry-run generates one email per flagged row and logs one entry per invoice ID.
- [ ] D3 Build: Status summary | Done when: CLI prints a summary count of flagged and skipped invoices.

## Out of scope
- Stripe payment links
- SMS reminders

## Parked
- Weekly digest email
