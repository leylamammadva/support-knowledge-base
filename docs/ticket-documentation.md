# Ticket documentation: good and poor examples

Tickets are the history that reports, audits and the next analyst depend on. Write them so that someone who has never seen the case can understand it in one minute.

## Rules

- Write what **you observed**, what **you did** and what **happened**, in order.
- Use exact messages, IDs, and times with a time zone.
- Record categories and product areas carefully; reports are built from them.
- Never put passwords, tokens or personal data in a ticket.
- Update the ticket as you work, not at the end of the shift.

## Example 1: investigation note

**Poor**

> Checked user, was a permission issue. Fixed.

**Good**

> Customer: Farid A. cannot see workspace "Acme Litigation 2026" (worked last week).
> Checked: workspace is Active; account is active, last login 2026-11-30. User is in group "Review Team B" only. That group has no access entry for this workspace (query attached).
> Cause: the group was never added to the workspace.
> Action: asked the customer admin to add the group or add the user to a group with access. Did not change access ourselves.
> Next: customer will confirm after the change; follow-up 2026-12-02 10:00 if no reply.
> KB: KB-007 used; no change needed.

## Example 2: customer reply

**Poor**

> Please check your permissions and try again.

**Good**

> Hi Farid, thank you for the details. Your account is working correctly, but your group has not been given access to this workspace. Your administrator can fix it in two minutes by adding you to a group that has access. Once that is done, refresh your workspace list and it should appear. Let me know if it does not, and I will look again straight away.

## Example 3: closing note

**Poor**

> Resolved.

**Good**

> Resolved: customer admin added Review Team B to the workspace; user confirmed access on 2026-12-02 11:05. Root cause: missing group access entry. No product defect. Linked KB-007.

## Before closing, check

- [ ] The customer confirmed the fix, or I stated the date the ticket closes without a reply.
- [ ] Category and product area are correct.
- [ ] Time is recorded.
- [ ] The root cause is in the ticket in one sentence.
- [ ] The knowledge base is used, fixed or created.
