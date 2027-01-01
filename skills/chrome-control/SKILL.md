---
name: chrome-control
description: Invoke FIRST for blocked web access (Reddit, Instagram, Wirecutter/NYT, HTTP 403, bot checks, login/paywall stubs) and ANY browser task - Chrome, pages, tabs, localhost, HTML, JS, clicks/forms, E2E tests, network, cookies, console, screenshots. Must load before any mcp__claude-in-chrome__* call; api-recon uses it for browser capture.
---

# Chrome Control

## When normal web access is blocked

If web search/open, fetch, curl, or another page reader returns a bot block,
HTTP 403, login/paywall stub, or empty JavaScript shell, open the exact URL
in the configured agent Chrome and read the rendered page before declaring
the source inaccessible or asking the user to paste it. For sites known to
block ordinary readers, such as Reddit, Instagram, and Wirecutter/NYT, go
directly to agent Chrome for page content; search tools can still find links.

Use the user's existing signed-in session and subscription access, with your
own session group and explicit target as described below. The persistent
browser can load content that anonymous fetches cannot. Verify the requested
article or post actually loaded; a challenge page is not source content.
If Chrome itself still needs login, MFA, a subscription, or a CAPTCHA,
follow the password-manager and human-handoff guidance below. Browser access
does not guarantee that every page will be available.

## The browser runs on the agent-Chrome host, not on this machine

When `$CHROME_CONTROL_HOST` is set (your machine config exports it), EVERY
browser task drives that host's shared agent Chrome - [Tier 4](references/remote-host.md): a
headed Chrome on its own data dir, fixed remote-debugging port, kept alive
as a login item, holding every login ever done in it. The Chrome on the
machine you are running on is off limits: driving it slows the user's own
laptop down. The ONE exception is a task literally about a tab the user
has open in front of them ("pull the HTML of this tab", "what does my
current tab say") - then Tier 1/2, locally, and nothing more.

```bash
H="$CHROME_CONTROL_HOST"; P="${CHROME_CONTROL_PORT:-9222}"
ssh -N -L 9223:127.0.0.1:$P "$H" &                 # once per session; 9223 locally so this machine's own Chrome (9222) is untouched
curl -s 127.0.0.1:9223/json/version | head -2      # alive?
S=~/.claude/skills/chrome-control/scripts
node $S/cdp-group.mjs "claude: <task>" https://example.com --port 9223         # your tabs (next section)
node $S/cdp-eval.mjs 9223 'document.title' --target <targetId>                  # = chrome-cli source/execute
node $S/cdp-eval.mjs 9223 --shot /path.png --target <targetId>                  # = screenshot
curl -s 127.0.0.1:9223/json/list | jq -r '.[]|select(.type=="page")|.id+" "+.url'   # = list tabs
```

When `$CHROME_CONTROL_HOST` is the literal `local`, the agent Chrome is on
this machine at `127.0.0.1:${CHROME_CONTROL_PORT:-9222}`: skip the ssh
forward, pass that port to every script, and expect no Allow sheet (that
Chrome runs on its own data dir). Everything else in Tier 4 applies
unchanged: own window and tab group per session, cleanup, no driving of any
other Chrome.

```bash
P="${CHROME_CONTROL_PORT:-9222}"
curl -s 127.0.0.1:$P/json/version | head -2
node $S/cdp-group.mjs "claude: <task>" https://example.com --port $P
```

If the configured host cannot be resolved or the SSH tunnel fails, diagnose
connectivity before declaring the host unavailable:

```bash
H="$CHROME_CONTROL_HOST"
tailscale status --json
ssh -G "$H" | rg '^hostname '
tailscale ping --c 1 --timeout 5s <resolved-hostname>
```

If the local Tailscale client is stopped or logged out, reconnect its existing
enrollment through its native UI or CLI, confirm `BackendState` is `Running`,
and retry the SSH tunnel once. Do not mint or reuse auth keys, change ACLs,
install or reconfigure Tailscale, or mutate the remote host from this skill.
If re-enrollment or other human authentication is required, stop and follow
the machine's documented recovery procedure. Do not fall back to the
laptop's local Chrome while the configured host is still unreachable.

There is no `chrome-cli` on the host - `cdp-eval.mjs --port` covers
source/execute/shot/trusted-click, `/json/list` covers tab listing. A dev
server on THIS machine is reachable from the host through a reverse
forward in the same ssh (`-R 5173:127.0.0.1:5173`, then open
`http://127.0.0.1:5173` there). A job that must outlive this session, or
the user stepping away, runs its driver on the host (Tier 4 rules). Human
steps (logins, CAPTCHAs) happen over Screen Sharing on the host, and stick.

The agent Chrome is shared, so its restart is the owner's call. Never restart it
while `lsof -iTCP:9222 -sTCP:ESTABLISHED` shows connections. If
`curl -m 20 127.0.0.1:9222/json/version` hangs, only a restart helps. Load large
test databases into a throwaway headless Chrome with its own port and profile,
after checking free disk space and swap.

## Every session gets its own window + tab group (MANDATORY)

Every tab you open lives in a window created for this session, inside a
tab group named after the session. Popups, OAuth redirects and
`target=_blank` pages spawned from those tabs land in the same window and
group (Chrome keeps a tab's children with it), so the user sees one
labelled cluster per agent session and never finds strays mixed into their
own windows. `scripts/cdp-group.mjs` does all of it:

```bash
G=~/.claude/skills/chrome-control/scripts/cdp-group.mjs   # add --port 9223 on the agent host; without it: local real profile (Tier 2)
node $G "claude: <task>" https://a.com https://b.com   # first call creates window + group, later calls add tabs to it
# -> window=<id> group=<id> tabs=<id,...> targets=<targetId,...>   tabs = Chrome/chrome-cli tab ids, targets = CDP ids, same order
node $G "claude: <task>"                                # no urls: sweep strays in the session window into the group
node $G "claude: <task>" --close                        # end of task: deletes the group, then closes its window and tabs
```

The name is `claude: <short task>`, the same string on every call. One
window per session is the rule; parallel drivers that genuinely need a
window each (several Maps windows at once) use one name per driver - that
is the only reason to have more than one.

**Group cleanup is part of finishing the task.** Keep every group name you
create and run `--close` for each before your final response, including when
a browser attempt fails or is abandoned. Steps are under "Remove your groups and close what you open" below.

How it works: CDP has no tab-group API, so the script opens a hidden
target on an installed extension's origin and calls `chrome.tabs` /
`chrome.tabGroups` from there. The profile needs an extension holding the
`tabGroups` permission - Claude in Chrome (the default `--ext`) does. A
dedicated agent profile gets it through Chrome policy (`ExtensionSettings`
in a root-owned plist under `/Library/Managed Preferences` on macOS, which
is Mandatory; the same key in the user's defaults domain is only
Recommended and ignored). Signing into the extension is a one-time human
step in that browser's window. Without `--port` the call goes through
the real profile (Tier 2, one auto-approved Allow sheet, ~2 s); with
`--port` it is prompt-free.

## Local tiers (the exception above, and the mechanics Tier 4 reuses)

Cheapest first; climb only when the tier you're on genuinely can't answer.
Tier 1 needs no setup and no clicks; Tier 2 costs an auto-approved sheet;
Tier 3 costs the logged-in session.

| Need | Tier |
|---|---|
| HTML of the user's open tab, tab list, run some JS there | **1 - `chrome-cli`** |
| Network traffic, response bodies, console, cookies of the user's session | **2 - CDP on the real profile** |
| Unattended/scripted browsing with no agent host configured | **3 - throwaway profile** |
| Everything else - the default whenever `$CHROME_CONTROL_HOST` is set (`local` = this machine, no forward) | **4 - the agent-Chrome host** |

## The claude-in-chrome MCP is a LAST RESORT

The `mcp__claude-in-chrome__*` extension tools drive the LOCAL Chrome, one
slow round-trip per action, with JS in an isolated world ([gotcha 0(c)](references/gotchas.md)).
With an agent host configured they are not an option at all: screenshots
are `cdp-eval.mjs --shot`, coordinate clicks are `cdp-eval.mjs --click`.
Only in the local exception may they fill a gap a shell tier can't (native
mouse clicks on a canvas), and any tab they open is closed by you, not the
user - see "Close what you open".

---

## Reference files

- [references/local-tiers.md](references/local-tiers.md) - read for the
  local exception or when no agent host is set: Tier 1 `chrome-cli`, Tier 2
  real-profile CDP setup and the auto-approved Allow sheet, Tier 3
  throwaway profiles.
- [references/remote-host.md](references/remote-host.md) - read when
  setting up or troubleshooting the agent-Chrome host, or moving a driver
  onto it so it survives the user leaving (launchd, secrets over stdin,
  Screen Sharing handoff).
- [references/gotchas.md](references/gotchas.md) - read when a CDP or
  `chrome-cli` call fails oddly: execute quirks, Chrome 136+ port rule,
  404 discovery, evicted bodies, leaked browsers, killed renderers.

---

## CDP scripts (agent host with `--port`, or the local real profile)


### Trusted input + capture - `scripts/cdp-act.mjs`

The actor. Same one-click approval, but drives the page with **trusted**
input (`Input.dispatchMouseEvent` / `dispatchKeyEvent`), which is the only
way to click things that ignore synthetic events (Google Maps list links,
icon pickers). One-shot mode reads a single JSON array of steps on stdin;
`--follow` reads one step object per line.

```bash
# one-shot (add --port 9223 on the agent host: no Allow sheet there)
node ~/.claude/skills/chrome-control/scripts/cdp-act.mjs --url <tab-substr> < steps.json
# persistent: ONE Allow click, then append steps to the file as you go
node ~/.claude/skills/chrome-control/scripts/cdp-act.mjs --url <substr> --follow steps.ndjson &
echo '{"click":"document.querySelector(\"h1\")"}' >> steps.ndjson
```

Steps: `{"eval":"<expr>"}` `{"click":"<expr returning Element>"}`
`{"type":"text"}` (insertText) `{"typeFrom":["cmd","arg"]}` (insertText of
that command's stdout, never printed) `{"keys":"text"}` (per-character key events)
`{"key":"Enter|Escape|Tab"}` `{"sleep":ms}` `{"shot":"/path.png"}`
`{"capture":"<url substr>"}` (prints matching request/response bodies)
`{"quit":true}`. Output is NDJSON on stdout.

**Click the settled element.** Both actors scroll the clickable element
into view, wait for its rectangle to stop moving, and hit-test its center
before sending input. A layout can move after scrollIntoView; an old
coordinate can activate a neighboring control. Select the clickable
ancestor when a label has pointer-events disabled. Obscured targets fail
without sending a click. Check with `node scripts/test-click-target.mjs`.
If loading inserts rows above the target and pushes it outside the
viewport, the helper scrolls it into view again within the bounded wait.

### One-shot eval / trusted click / screenshot - `scripts/cdp-eval.mjs`

For scripts that make many small calls (a Tier 3/4 driver): one process
per call, exits immediately (~70 ms).

```bash
node cdp-eval.mjs <port> '<expr>' [--url <substr>]            # prints the value
node cdp-eval.mjs <port> --click '<expr returning Element>'   # trusted click at its centre (brings page to front first)
node cdp-eval.mjs <port> --shot /path.png                     # Page.captureScreenshot
node cdp-eval.mjs <port> - --target <id> < expression.js       # JS via stdin
```

Gotchas learned the hard way: a `setTimeout` safety timer must be
`.unref()`ed or every call idles until it fires; `--click` takes an
EXPRESSION - wrap statement blocks in `(function(){ …; return el })()`;
a `hidden` page (`document.visibilityState`) drops all input, so keep the
remote display awake and launch Chrome with backgrounding disabled
(`--disable-backgrounding-occluded-windows --disable-renderer-backgrounding
--disable-features=CalculateNativeWinOcclusion`).

**Explicit targets are strict.** `--target` fails if that page no longer
exists; it never falls back to a different page. Callers must check the
exit status and stop on bridge failures. A missing target otherwise lets
parallel drivers navigate or click each other's windows. Check with
`node scripts/test-cdp-target.mjs`.

Use stdin for expressions containing sensitive values or large payloads,
so they do not appear in process arguments. The bridge drains stdout before
exiting; an immediate process.exit can truncate a large result at a pipe
buffer boundary. Live smoke check:
`node scripts/test-cdp-output.mjs <port> <targetId>`.

### Capturing traffic - `scripts/cdp-sniff.mjs`

The passive sniffer. Attaches to open tabs and streams XHR/fetch as NDJSON
while the user browses by hand. Zero dependencies (Node 22+ global `WebSocket`).

```bash
node ~/.claude/skills/chrome-control/scripts/cdp-sniff.mjs \
  --secs 120 > capture.ndjson

# options
--url <substr>   only watch tabs whose URL contains this
--port N         a dedicated-profile Chrome (the agent host over its forward) instead of the real one
--secs N         capture window (default 300)
--all            include non-XHR (images, scripts, documents)
--raw            do NOT redact credentials (default is redacted)
```

Each NDJSON line: `ts, type, method, url, status, mimeType, requestHeaders,
requestBody, responseHeaders, responseBody`.

**Credentials are redacted by default** - any header whose name matches
`auth|cookie|token|session|api-key|secret|password|csrf|bearer` is replaced
with `<redacted:Nb>`. Only pass `--raw` when the user explicitly needs the live
token, and never write a `--raw` capture anywhere but the scratchpad.

Reading a capture:

```bash
jq -r '.url' capture.ndjson | sort -u                    # what endpoints exist
jq 'select(.mimeType|test("json"))' capture.ndjson       # the API calls
jq -r 'select(.url|test("api")) | .responseBody' capture.ndjson | jq .
```

---

## Screenshots

On the agent host: `cdp-eval.mjs <port> --shot /path.png --target <id>`
(`Page.captureScreenshot`), no prompts. With no host configured, a URL that
needs no login (a localhost dev server, a public page) renders straight to
a PNG with headless Chrome - a short-lived process, not the user's browser:

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless --screenshot=/path/out.png --window-size=1400,1000 \
  --hide-scrollbars --virtual-time-budget=6000 --disable-extensions \
  --user-data-dir="$(mktemp -d)" http://localhost:5173/
```

The PNG is written even when the process then fails to exit, and the
launcher can exit before its child has written it (observed Chrome 154) -
background it, wait for a complete file rather than for the process, then
`pkill -f` the temp profile path (write the pattern without leading dashes;
`pkill -f --user-data-dir=...` parses as an option). The viewport is shorter
than `--window-size` (about 40 px on Chrome 154) and the uncovered strip
repeats the top of the page, so for an exact output size render a taller
window and crop. `--virtual-time-budget` gives client-side JS (charts, fetches)
time to settle before capture. A page behind a login on the local real
profile is `cdp-act.mjs`'s `{"shot":...}` step (Tier 2).

## When reality contradicts this skill, FIX THIS SKILL

Everything here is empirical and drifts as Chrome ships. A command not
behaving as documented is expected maintenance, not a dead end - but before
editing: **reproduce it twice** (a down site, a network blip, or an unclicked
Allow is not a skill bug), **name the actual cause** rather than the symptom,
and verify the fix. Then edit surgically: correct the specific claim, record
the Chrome / tool version you observed it on, add to [references/gotchas.md](references/gotchas.md) only if it will
bite again, and state **current behaviour only** - no changelogs, no dated
notes. Tell the user what changed, in chat. Same bar applies to `api-recon`.

## Remove your groups and close what you open (MANDATORY)

Every group, tab and window you create is yours to clean up. Before ending
the task (and before answering any "done" message), remove the session's
groups completely, including their saved entries, and close everything you
opened. This also applies to failed or abandoned browser work.

- Each session group: `cdp-group.mjs "<name>" --close` (use the same `--port`
  and `--ext` as creation). It ungroups the group's tabs first, deleting the
  saved group, then closes the session window, including stray tabs.
  **Closing the window alone leaves a saved group behind in Chrome 152.**
  Collapsing, hiding or unpinning a group does not remove it either.
  Check the command's exit status; a cleanup error is unfinished work.
  If ungrouping succeeds but window closure fails, close the tracked window
  by its id; a retry can no longer find it by group name.
  `closed=false` only means no open group matched, not that a saved entry
  was deleted. If the window was already closed and its saved group remains,
  use Chrome's saved-groups menu to **Delete group** for that exact session:
  the ⋮ app menu > Tab groups > `<name> group - Closed` > Delete group, then
  the "Delete Tab Group?" dialog's **Delete Group** button. On a headless host
  mac-control's System Events tier presses these by AX name from a window of
  your own; re-list the menu to confirm. Never bulk-delete other sessions' groups by prefix or apparent age.
- `chrome-cli open` prints `Id: <tab>` / `Window id: <win>` - keep them and
  run `chrome-cli close -t <id>` (or `close -w <win>` for an `open -n` window)
  when finished with it. A tab you navigated but did not create stays open.
- MCP `tabs_create_mcp` → `tabs_close_mcp` on that same tab id.
- Tier 3 throwaway Chromes → kill the process ([gotcha 5](references/gotchas.md)), which takes its
  windows with it. The agent host's Chrome is never killed - it is shared.
- CDP scripts (`cdp-act.mjs` / `cdp-sniff.mjs`) → `{"quit":true}` / let the
  capture window end, then close any tab you opened for them.

Track names and ids as you go; do not rely on a tab listing at the end to
guess which were yours. In scripted drivers, put cleanup in `finally` or an
exit trap. Verify your session windows and groups are gone; absence from
`/json/list` alone does not prove a saved group was deleted. Live regression
check: `node scripts/test-cdp-group.mjs <port>`.

Leaving a group or tab open is only acceptable when the user explicitly
asked to keep it, and then identify what remains in chat.

## Human handoff

A login wall is a reason to try the supported sign-in flow, not an automatic
handoff. For an authorized account task, load the password-manager skill and
resolve the saved account and sign-in method first. Use the existing session,
saved-credential/autofill flow, or password-manager-supported login. For
"Sign in with Google/Apple", click the provider button, select the account
matching the saved login, and complete ordinary returning-user OAuth screens.
An already authenticated provider session may sign the user in without a
password. Verify that the requested account page actually loads afterward.

One matching saved account resolves the choice. If several accounts genuinely
match, ask which to use; never guess from the browser's signed-in accounts.
Keep secret values out of tool output, files, process arguments and chat.
Type a password or one-time code with `cdp-act.mjs`'s `typeFrom` step: give it
the password manager's read command and the value goes from that command to
the focused field without passing through you. After it, do not `eval` the
field's value or `capture` the sign-in request: both print the secret.
Check with `node scripts/test-cdp-typefrom.mjs <port>`.

Ask the user only when a concrete step needs them: inaccessible credentials,
provider reauthentication the supported tools cannot complete, MFA approval,
a passkey requiring their presence, a CAPTCHA, or new/broader permissions.
Do not bypass security challenges or grant unrelated account permissions.
State the exact blocking step and what was already attempted; a generic
"please log in" before trying the saved sign-in method is unfinished work.
