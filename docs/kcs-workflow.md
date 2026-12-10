# Working with the knowledge base (KCS practice)

Knowledge-Centered Support (KCS) means the knowledge base is updated **while** tickets are solved, not after. This is the short version used in this repository.

## The loop on every ticket

1. **Search** the knowledge base with the customer's words and the exact error message.
2. **Use** the article if it matches. Link it in the ticket so the reuse is counted.
3. **Fix** the article if it is almost right: wrong step, missing condition, outdated name. Fix it now; do not leave it for later.
4. **Flag** the article if you cannot fix it yourself (for example it needs a specialist to confirm). Say what is wrong.
5. **Create** a new article if none exists. A first version is enough, as long as it is correct for the case you solved.

## What makes a good article

- **The title is how the customer describes the problem**, not how the engineer names the cause.
- **The symptom contains the exact error text**, so search can find it.
- **One action per step**, with the expected result.
- **It says when to stop and escalate**, and what to attach.
- **No customer data.** No names, no real addresses, no passwords, no tokens.

## Status of an article

| Status | Meaning |
|---|---|
| Draft | Written from one case. Safe to use, but not yet confirmed by a second person. |
| Published | Confirmed and used successfully more than once. |
| Retired | No longer valid (product changed). Kept for history; do not use. |

## Review rule

Each article carries `last_reviewed`. An article not reviewed for 12 months is checked when it is next used. The lint script (`python scripts/lint_kb.py`) checks the structure; a person checks the content.
