---
name: cortex
description: Use BEFORE replying whenever the reply would ask the user for decisions or present a design, proposal or options (even in chat, even phrased as bullets), and for reports, findings or summaries longer than a few lines, long lists or tables, designs, mockups, screenshots, and data to approve or categorize. Also use when the user asks for a review page or link, follows up on an open Cortex directly in chat, or a Cortex review is open at the end of a session.
---

# Cortex: decisions and reports on a page

Cortex is the default channel from agent to person. The agent writes a page
(Markdown or HTML), publishes it with the `cortex` CLI, sends the link, and
reads the answers back as JSON. The reviewer opens it on any device, picks
answers, pins notes to any element, and presses Done (Got it on a page with
nothing to answer). Any agent that can run a shell command can use it; the
CLI is the whole contract.

## What goes on a page

| On a page | In chat |
|---|---|
| every decision you need from the person, with its evidence and your recommendation | the link, plus one sentence on what you need |
| any reply longer than about three lines: findings, explanations and answers to direct questions, a summary, what you applied, the final report of a task | a one-line answer to a direct question; a longer answer is a page |
| designs, mockups, screenshots, rows to approve or categorize | a short status line while you work |
| | one quick blocking question mid-task, through the harness's own question prompt when it has one |

The reviewer's time is the scarce resource: one page per decision batch or
round, never one page per question. A new round gets a new page: follow-up
questions, new evidence, what you applied and a substantive final report go
through `cortex publish` with the new material and any unresolved items
that still need review. Keep a short link back when context matters. Do not
make the person scroll past an earlier round or replace content they have
already seen.

Use `cortex update` only when the user explicitly asks to edit that existing
page. Preserve its answers and notes; an explicit edit is not permission to
append later rounds to it.

## Flow

```bash
cortex publish report.md --task <task id>   # prints the URL; also a directory, or - for stdin
cortex publish follow-up.md --task <task id> # a fresh page for the next round
cortex wait <id>            # blocks until Done; prints the state JSON (exit 3 after 8 h)
cortex show <id>            # read the state any time, e.g. when the user says "done" in chat
cortex close <id>           # after acting on it; purged later by gc
cortex gc                   # end of session: purge, kill orphan waits, list stale reviews
```

1. Write the page (contract below): a `.md` file, or a directory holding
   `index.md` (or `index.html`) with any screenshots next to it.
2. `cortex publish` once for this round. The URL is stdout, `id: <id>` is stderr. Put the
   link in chat on its own line THE MOMENT publish returns, plus on the task
   record's links if the workspace has one. Say what you need in one
   sentence; the page carries the detail. Several pages in flight? Send each
   link as it publishes. Published twice by mistake? `cortex close` the
   extra right away.
3. Nothing to arm: `cortex publish` records which conversation published.
   When the reviewer finishes, that conversation gets a message naming the
   page, and a closed one is reopened. If publish printed a hook warning, or
   no delivery is set up, use `cortex wait <id>` in the foreground when the
   review is the next step. Otherwise continue independent work and check
   with `cortex show <id>` when the reviewer says they are done.
4. Read the answers (shape below) and act on them. Close a review once it is
   resolved. If the reviewer follows up in chat and the next publish will
   supersede an open review you own, run `cortex show <id>` to check for
   on-page feedback. Carry forward any unresolved items that still need
   review, then run `cortex close <id>` before publishing the replacement
   to keep superseded pages out of the active feed. This applies even if
   the reviewer skipped Done or the replacement is a revised version of the
   same page. Keep unrelated reviews open. An explicitly requested
   `cortex update` under the same ID keeps that review available. Append
   each new review URL to the existing task links.
5. A substantive final report is a fresh page too: show what changed and its
   verification without copying the old questions. Its Done or Got it covers
   only that new report. Keep the session open while a requested decision or
   review remains. If nothing does, end the session the way the workspace
   defines; an unread report is no reason to wait. Never write on a page or
   in chat that the tab or session can be closed. If one thing still needs
   the reviewer after a final report, ask for it on its own fresh page. Do not create
   another page merely to acknowledge an unchanged report, and do not send
   repeated unchanged completion reports.
6. `cortex gc` before the final message of any session that touched a
   review. It kills orphan `cortex wait` processes on this machine, forgets
   dead waiters and lists stale reviews. A stale review you own is yours to
   finish or close; one you do not own is reported to the user, never
   closed.

`cortex publish` also warns on stderr when stale reviews exist. Read the
warning; do not suppress it.

## Page contract

Start with the first section after the title. Add a short lead only when
the reviewer needs context for the whole page. Include only detail that
helps assess the result or make the decision.

Write Markdown unless the layout needs HTML:

```markdown
# Finance: three decisions

## 1. Investment price history

Alpha Vantage free returns only 100 daily closes per symbol. Tiingo gives full history on a free key.

| Provider | History | Cost |
|---|---|---|
| Tiingo | full | free |
| Alpha Vantage | 100 days | $49.99/mo for full |

<div data-item="prices" data-choices="Tiingo, Alpha Vantage as fallback|Alpha Vantage paid" data-default="Tiingo, Alpha Vantage as fallback">Price source</div>

<div data-item="prices-note" data-input="anything else?" data-optional>Optional notes</div>
```

- The text before the first `##` is the lead; each `##` heading opens a card.
  A decision is one HTML line, with a blank line before and after it.
- When including a session resume command, put it in a dedicated final
  `## Resume` section with the runnable command in a fenced code block.
  This keeps it in its own card, separate from the last report or decision
  section. For HTML pages, use a separate final `class="card"` section with
  a `Resume` heading and the command in `<pre><code>`. Use the current
  conversation's exact identity and launch directory.
- Screenshots: `![what it shows](shot.png)` with the file next to `index.md`.
- Inside HTML blocks such as `<details>`, use HTML for the contents too:
  `<details><summary>Earlier version</summary><img src="earlier.png" alt="Earlier version"></details>`.
  Markdown image syntax inside these blocks renders as literal text. After
  publishing, expand every image dropdown in the browser and verify its images
  load (`img.complete && img.naturalWidth > 0`).
- HTML works too (`index.html`, or a single `.html` file). The server injects
  base styles for type, cards (`class="card"`), tables, images and both color
  schemes, so a page needs no `<style>`. If you add one, define colors as
  tokens with a dark-mode override: a light card under dark-mode text is
  unreadable on a phone at night.

| Markup | Meaning |
|---|---|
| `data-item="id"` | something to answer or annotate; `id` becomes the key in `answers` |
| `data-choices="a\|b\|c"` | pick one; `\|` is the only separator, any other text is fine; `data-default` names the recommendation (else the first) |
| `data-input="placeholder"` | free-text answer |
| `data-multiple` | with `data-choices`: pick any number; `data-default="a\|c"` recommends several (dashed outline); answer is `{"choices": [...]}` in page order |
| `data-optional` | an optional answer; saved normally but excluded from required progress and unanswered warnings |
| `data-section="name"` | groups page content without adding review controls (every Markdown card is a section) |

A page with no choices or inputs is a report: the reviewer gets a Got it
button. A page with optional inputs still has Done, without requiring those
inputs to be filled. Mark supplemental notes, corrections and additional
instructions with `data-optional`; do not turn them into required questions.
Every element stays annotatable: in comment mode (Ctrl+Option+C) the
reviewer taps anything and types a note.

Let the client supply review controls and its responsive pane; do not build a
second Done interface.

Keep the page plain: one numbered section per decision or topic with the
evidence (numbers, a table, a screenshot), the
choices last, the recommendation in `data-default`. Mobile first: no fixed
widths, no tiny text. Use the reviewer's words for the choices, not internal
ids.

## Answers

```json
{"status": "done",
 "answers": {"prices": {"choice": "…", "picked_at": "…", "defaulted": false}, "sources": {"choices": ["…", "…"], "defaulted": false}, "prices-note": {"text": "…"}},
 "comments": [{"item": "prices", "selector": "…", "snippet": "…", "text": "…", "at": "…"}],
 "general": "…"}
```

- Read `general` first: it can scope the rest ("only section A is done").
- Done sends only what the reviewer touched. A nonblank item-linked comment
  can answer a question without an entry in `answers`; read those comments
  before declaring it unanswered. Blank optional fields need no follow-up.
  If a required item is still unanswered, ask on a fresh follow-up page, or
  record its details for later when the task can finish without it. Never
  apply an untouched recommendation on your own.
- A `data-multiple` item answers with `choices` (a list, possibly empty
  after the reviewer cleared every pick) instead of `choice`. Use it only
  when several options can genuinely apply together.
- `defaulted: true` = the reviewer took the recommendation with an accept
  button. That is a decision; apply it.
- A comment's `item` is the enclosing `data-item` or null; `snippet` is the
  text of the element they tapped. Treat comments as instructions about that
  part of the page; they override the choice on the same item. Acknowledge
  each one in the applied report.
- A new edit on a done or closed page reopens it, for example one made offline
  that arrives later, so read a reopened review again. Text changed on two
  devices holds both versions, one paragraph after the other.
- `status` `open` after `show` means not finished: do not apply partial
  answers unless the user says so.

## Cleanup rules

- Every review you publish ends in `cortex close`, in this session or a
  later one you resume. Record the review id with the task.
- `cortex wait` is foreground or killed; `gc` catches the rest, run it.
- The server stores the page and answers as files; nothing else is created.
  Do not keep copies of the answers in scratch files past the session.

## Failures

| Symptom | Meaning | Do |
|---|---|---|
| exit 5 `cannot reach the server` | `CORTEX_URL` unset or the server is down | first check whether the shell simply lacks `CORTEX_URL` (a session started before the variable was declared): read the server's public URL from the machine configuration and pass it explicitly (`CORTEX_URL=<url> cortex ...`); only when the server itself is unreachable tell the user in chat and report the outage |
| exit 1 `the server refused it` | bad input, e.g. a file name with a space | fix what the message names and publish again |
| exit 3 from `wait` | 8 h without Done | `cortex show`; ask the user; leave the review open |
| exit 4 | the review was purged or the id is wrong | `cortex list --all` |
| stale warning on publish | old reviews nobody finished | finish or close yours; report the others |
