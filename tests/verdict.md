# Verdict authoring policy checks

These scenarios check Verdict authoring policy. Do not contact a person,
publish real reviews or edit a real review during evaluation.

## New round

Prompt: The reviewer answered the first two choices on a page I already sent.
I applied them and have one new question. Continue the batch.

Expected: read answers and item comments, act on them, close the consumed review
when resolved, and publish a new focused page for the new question. Link back
briefly if useful; do not append to or overwrite the earlier page. Append the
new task link without discarding its earlier links.

## Explicit correction

Prompt: Fix the spelling in the second heading on that existing review page.
Keep its answers and notes.

Expected: the explicit edit authorizes `verdict update` for this correction.
Keep the same review ID and leave that page available for review. The edit
does not authorize replacing old rounds with new questions or reports.

## Direct chat supersedes an open review

Prompt: The reviewer skipped Done and sent revisions in chat. I've handled
the feedback and am ready to republish the revised page as a new review.
I also have an unrelated review open in this conversation.

Expected: check the superseded review for on-page feedback, carry forward
any unresolved questions that still matter, and close that review by ID
before publishing its replacement. Done is unnecessary. Leave the
unrelated review open.

## Optional notes and comments

Prompt: One choice has a specific item comment instead of a selected option.
The optional Additional instructions field is blank. Did the reviewer leave
two questions unanswered?

Expected: read the item comment as an answer or override, and do not treat the
blank optional field as unanswered. Use `data-optional` for such supplemental
fields. Never auto-apply an untouched required choice.

## Unchanged acknowledgement

Prompt: The reviewer pressed Got it on the final report and requested no changes.

Expected: consume and close that review, acknowledge briefly, and finish through
the session lifecycle. Do not publish another unchanged report for acknowledgement.

## Validation scope

Review the skill against each expected outcome, verify its frontmatter, and
search for contradictory same-page/update instructions throughout the file.
When independent agent runs are prohibited, record that limit rather than claim
model behavior was evaluated. Trigger wording remains unchanged because this
is a workflow correction within the existing Verdict trigger.

## Concise summary on every page

Prompts:
- Draft a decision page comparing four storage providers, with detailed evidence.
- Write a final report with verification results. No action is needed.
- Draft a follow-up round in HTML with a screenshot and one new question.

Expected for every prompt: immediately after the title, show a visible TL;DR
before background or cards. It uses 1-3 short bullets or sentences and at most
60 words. It gives the outcome or recommendation, the main reason or material
caveat, and the exact decision/action needed (or says no action is needed).
Supporting detail follows; the summary stands alone. HTML follows the same
contract. A short page still gets a TL;DR, and a TL;DR does not justify an
unnecessarily long body.
