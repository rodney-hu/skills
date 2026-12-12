# Example (fictional)

```markdown
---
project: "Invoice Chaser Bot"
slug: "invoice-chaser-bot"
first_user: "Sam, a solo designer who chases late invoices by hand"
one_line: "A bot that sends polite overdue-invoice reminders for solo designers"
status: "Not Started"
deliverable: "Working automation in the owner's workflow tool, plus a 1-page setup guide"
definition_of_done: "The bot sends a correct reminder for a test invoice 7 days overdue and logs it in the sheet"
owner: "Sam"
tags: [automation, internal]
hypothesis: "If we build an auto-reminder for solo designers, they will get paid faster without writing awkward emails"
success_metric: "Average days-to-paid on 10 invoices drops below 14"
repo: "none"
updated: "2026-12-06"
---

# Invoice Chaser Bot

## Brief

### Why
Solo designers wait 30+ days to get paid because chasing feels awkward. A bot removes the awkward part. Reusable: the same flow works for every client.

### Scope (MVP, max 3)
1. **Overdue check**: reads the invoice sheet daily and finds invoices 7, 14, and 21 days late
   - Accept: flags a test invoice dated 7 days ago and skips a paid one
2. **Reminder email**: sends the right template for each stage
   - Accept: the 7-day email names the client, amount, and pay link
   - Accept: no email goes to a paid invoice
3. **Log**: writes the send date back to the sheet
   - Accept: the sheet row shows the stage and date after a send

### Parked
- SMS reminders: email first; add if open rates are low
- Late fees: needs the owner's policy decision

### Out of scope
- Accounting sync, multi-currency

### Constraints
- Solo build, 2 weekends, must use the existing sheet

### Risks (max 3)
- Emails land in spam: send from the owner's own address

### Human checkpoints
- Owner approves the 3 email templates before the first live send

## Checklist

- [ ] B1 Brain: Collect the invoice sheet and 3 past chase emails | Ready
  - Done when: both are linked in Research
- [ ] P1 Blueprint: Owner approves the 3 templates | Blocked: owner review
  - Done when: approval is recorded in Decisions
- [ ] D1 Build: Overdue check runs on the test sheet | Ready
  - Builds: 1
  - Done when: it flags exactly the 7-day test row
- [ ] D2 Build: Reminder and log steps work end to end | Ready
  - Builds: 2, 3
  - Done when: a test send arrives and the sheet row updates
- [ ] D3 Build: Ship to live sheet with setup guide | Ready
  - Builds: 1, 2, 3
  - Done when: definition_of_done is true

## Decisions

- 2026-12-06: Email only for v1. Why: fastest to test the hypothesis.

## Research

- Market check: skipped (internal tool)
```
