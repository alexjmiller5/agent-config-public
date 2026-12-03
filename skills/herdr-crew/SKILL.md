---
name: herdr-crew
description: Use when one agent should coordinate other coding agents in Herdr tabs - dispatching a batch of tasks to parallel agents the user can watch, monitoring them, relaying their questions and the user's answers, or picking a crew back up after a break or a context reset.
---

# Herdr crew: one coordinator, agents in tabs

Each crew agent works in its own Herdr tab, where the user can watch and type.
Use `herdr-core` and its installed help or schema for native desktop spaces.
Use `herdr --skill` for an explicitly selected TUI server. Use returned
addresses and conversation identities in the corresponding runtime. Moving,
renaming or closing your conversation still requires its own verified identity.

## Dispatch

1. **Batch** the work into independent groups: one per repo or area, sized
   for one agent, no two agents editing the same files.
2. **Write one prompt file per batch** in your scratch directory: who
   dispatched it and why, the items (ids, links, one-line titles), the rules
   the user set for this run (for example "propose first, then wait"), how
   to report (ends every turn with status and what it needs), and batch
   notes.
3. **Select the destination, then launch each agent** using the matching
   runtime below. Record the batch, machine, destination, returned address,
   and exact native conversation identity when it registers.

## Native desktop

On the chosen Core host, list the native app spaces and select the intended ID.
Use that host's home for the worker's launch directory.

```bash
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"doc.get","params":{"name":"herdr-app"}}' |
  herdr-core connect | jq '.result.value.spaces[] | {id,name}'
```

Start the authorized agent with its normal native launcher. Use a unique
name and batch label so you can recover the exact terminal if creation is
acknowledged late. For example, to start a bare native Codex worker:

```bash
record=$(herdr-core run --json --bg --no-parent --no-notify \
  --name "$NAME" --cwd "$HOME" --label "herdr.space=$SPACE" \
  --label "crew.batch=$BATCH" -- codex --no-daemon)
address=$(printf '%s\n' "$record" | jq -er '.address')
herdr-core wait "$address" --timeout 60 --json
herdr-core get "$address" --json
```

Confirm the exact address, space and batch labels, live state, and registered
`session.agent` and `session.id` before sending the brief. If the creation
response is lost, use `herdr-core ls --label "crew.batch=$BATCH" --json`
to find the batch and verify the expected name and space. If
ownership or launch is uncertain, leave the existing terminal for inspection.

Send only after the wait reports `reason: "status"` and `status: "idle"`
and a fresh get confirms the same owner. Inspect the send response for
`started: true`:

```bash
herdr-core send "$address" "$(cat "$PROMPT_FILE")" --if idle --json
```

An explicit `blocked` or `status_mismatch` refusal allows another attempt
after readiness and ownership checks. For a timeout or missing acknowledgement,
read the terminal and preserve it without sending the brief again.

Use `herdr-core ls --label "crew.batch=$BATCH" --json` for the batch board.
For a working agent use `herdr-core wait "$address" --json`. For an owned
agent that needs inspection, use `herdr-core read "$address" --lines 150`.
Relay approvals to the user. Send any authorized follow-up only to the
same verified conversation, using the idle guard for new prompts.

## TUI dispatch

Use the requested server session, or `default`. Run
`herdr --session <server> workspace list` and select the intended workspace.
Use that explicit server for every command below and when monitoring.

```bash
T=$(herdr --session <server> tab create --workspace <workspace-id> --cwd "$HOME" --label "Short Label" --no-focus)
P=$(echo "$T" | jq -r .result.root_pane.pane_id)
herdr --session <server> agent start <name> --kind claude --pane "$P" --timeout 60000   # bare: no prompt argument
herdr --session <server> agent wait <name> --until idle --timeout 60000                 # startup can report blocked first
herdr --session <server> agent prompt <name> "$(cat "$PROMPT_FILE")" --wait --until working --timeout 30000
```

- `<name>` follows `[a-z][a-z0-9_-]{0,31}`, describes the batch, and is
  unique per machine.
- New sessions start in the destination user's home folder by default. Use
  another root only when the user requests it; never inherit the coordinator's
  cwd. Put the owning repo path in the prompt so project commands run there.
- After a partial startup or timeout, inspect the returned pane and agent
  before retrying. Reuse that destination; do not create a duplicate worker.
- Another machine: replace `herdr --session <server>` with
  `herdr --machine <label>` for every command; the saved machine profile selects
  its server session. These selectors cannot be combined. Use that machine's
  home for `--cwd`, not the coordinator's `$HOME`.

Record the returned tab and pane IDs, machine, server, cwd and items. Get the
session ID with `herdr agent get <name>` at `.result.agent.agent_session.value`.

## Monitor the TUI

- **Board:** `herdr agent list` (status per named agent).
- **Wait without polling:** run `herdr agent wait <name> --until blocked
  --until done --until idle --timeout <ms>` per agent in the background,
  and handle each as it returns.
- **Read:**
  - A working agent: `herdr agent read <name> --source visible` (a
    multi-line read fails while it works).
  - An idle or done agent: `--source recent-unwrapped --lines 150`.
- **`blocked`** = an approval or question on its screen. Read it and
  relay it to the user verbatim with your recommendation. Never answer
  approvals yourself.
- **Relay** the user's answers with `herdr agent prompt <name> "<answer>"`.
- **Report** to the user as one short table (agent | status | needs from
  you), not per-agent essays.

## Continue later in the TUI

Herdr is the ledger: no state file.

- After a break or context reset, run `herdr agent list`, then read each
  agent.
- If a tab died, resume its session in a new tab with `herdr agent start
  <name> --kind <kind> --pane <new pane> -- --resume <session id>` (Codex:
  `-- resume <id>`). The id is in your crew table or wherever the task
  recorded it.
- An agent stopped on a usage limit: switch it to another agent with a
  session-switching skill if you have one, otherwise report it.

## Finish

- Have each worker preserve its result and follow its own verified completion
  procedure before closing its own tab. A worker awaiting user input or review
  stays open. Creating its tab does not authorize closing its conversation.
- Never close another session by focus, guess, or a stale creation receipt.

## Gotchas

| Symptom | Cause / fix |
|---|---|
| `invalid_agent_argument` on start | Long or multi-line prompt as a start argument; start bare, then `agent prompt` |
| `agent_not_ready` / `blocked` right after start | Startup screen; `agent read --source visible`, wait for idle, then prompt |
| `agent_not_idle` on read | Use `--source visible` while it works |
| `agent_blocked` on prompt | It waits at a dialog; relay it, do not type over it |
| `agent_prompt_stalled` | The text sits unsent in the agent's input box (a fresh agent can drop the Enter); `agent read --source visible`, then `herdr agent send-keys <name> enter` - never resend the text |
| Prompt sent, nothing happens | `--wait --until working` confirms the turn started; on a timeout, read before resending |
| Text in an idle agent's input box | Often the harness's greyed prompt suggestion, not something the user typed; a plain-text read cannot tell them apart. Never submit it; ask the user |
| jq errors on `agent read` | `agent read` prints plain text, not JSON; every other command returns JSON |
