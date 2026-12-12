---
project: "Invoice Chaser Bot"
slug: "invoice-chaser-bot"
first_user: "Sam, a solo designer who chases late invoices by hand"
one_line: "A bot that sends polite overdue-invoice reminders for solo designers"
status: "Not Started"
deliverable: "Working script and a 1-page setup guide in the repo"
definition_of_done: "Unpaid invoices 7+ days late get one reminder email, are logged in the test sheet, and paid invoices are never emailed."
owner: "Sam"
tags: [automation, internal]
hypothesis: "If we build an auto-reminder for solo designers, they will get paid faster without writing awkward emails"
success_metric: "Average days-to-paid on 10 invoices drops below 14"
repo: "acme/invoice-bot"
updated: "2026-12-06"
---

# Invoice Chaser Bot

## Brief

### Why
Solo designers wait 30+ days to get paid because chasing feels awkward.

### Scope (MVP, max 3)
1. **Overdue check**: finds invoices 7 or more days late
   - Accept: Flags only rows where status is `unpaid` and `days_overdue >= 7`.
   - Accept: Ignores rows where status is `paid` or `draft`.
2. **Reminder emails + sheet log**: sends the reminder and records it
   - Accept: Sends one reminder email per flagged invoice using the template subject.
   - Accept: Appends timestamp and invoice ID to the `sent_log` tab without duplicate rows.
3. **Status summary**: prints a run summary
   - Accept: Output feels clean and easy to scan.

### Parked
- Weekly digest email: needs a second template

### Out of scope
- Stripe payment links
- SMS reminders

### Constraints
- Solo build, must use the existing sheet

### Risks (max 3)
- Emails land in spam: send from the owner's own address

### Human checkpoints
- Owner approves the email template before the first live send

## Checklist

- [ ] D1 Build: Overdue check | Ready
  - Builds: 1
  - Done when: running `python3 scripts/overdue.py test-sheet.csv` flags only unpaid rows 7+ days late.
- [ ] D2 Build: Reminder emails + sheet log | Ready
  - Builds: 2
  - Done when: dry-run generates one email per flagged row and logs one entry per invoice ID.
- [ ] D3 Build: Status summary | Ready
  - Builds: 3
  - Done when: CLI prints a summary count of flagged and skipped invoices.

## Decisions

- 2026-12-06: Email only for v1. Why: fastest way to test the hypothesis.

## Research

- Market check: skipped (internal tool)
