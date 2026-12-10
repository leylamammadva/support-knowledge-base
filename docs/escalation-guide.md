# Escalation and swarming guide

Escalate **with the work done**, not instead of it. A good escalation lets the next person start at step N+1, not step 1.

## The order

1. **Solve it yourself** if a knowledge-base article or documented procedure covers it.
2. **Swarm** when it is outside the known pattern: ask a teammate or specialist in the team channel for a short joint look. Many problems end here.
3. **Escalate to a specialist** for the product area when swarming did not solve it.
4. **Escalate to engineering / database / infrastructure teams** when the cause is in the product or the hosting and a specialist confirms it.

Escalate faster, without waiting for the steps above, when there is **data loss, a security concern, or many customers affected**.

## What every escalation contains

| Item | Why |
|---|---|
| **One-line summary** | The reader decides in five seconds whether it is theirs. |
| **Customer impact** | Who cannot do what, and by when it matters (a hearing date, a deadline). |
| **Exact error message** | Not a paraphrase. |
| **Timeline with time zones** | When it started, what changed, when it was last working. |
| **Scope** | One user, one workspace, one site, everyone? |
| **What was checked and the result** | So nobody repeats it. Include the commands or queries used. |
| **What was ruled out** | And how you know. |
| **Attachments** | Logs, screenshots, HAR files, with sensitive data removed. |
| **What you need** | A fix, a confirmation, a workaround, or a decision. |
| **What the customer was told** | So the next person does not contradict it. |

## Example

> **Summary:** Imaging job shows Completed, 40 of 200 documents have no image; all 40 are .dwg.
> **Impact:** Review team of 12 starts Monday; cannot review the drawings.
> **Timeline:** Job ran 2026-11-20 09:12-09:40 UTC; first reported 2026-11-21.
> **Scope:** One workspace; other workspaces image normally.
> **Checked:** Document count by file type: every .dwg not imaged, all other types imaged (query attached). Job log has no errors.
> **Ruled out:** Permissions and storage (other types imaged in the same job).
> **Need:** Confirm whether the profile used supports CAD, and the supported route if not.
> **Customer told:** We are confirming the supported route; next update by 15:00 tomorrow.

## Hand-over between shifts

When a ticket must move to another shift or region, write the hand-over so the next person can act without asking: current state, next step, what the customer expects and by when, and anything promised. Do not leave the customer waiting for the shift change.
