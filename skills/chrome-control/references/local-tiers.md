# Local tiers 1-3

The local exception (a tab the user has open) and setups with no agent host.

## Tier 1 - `chrome-cli` (no setup, no prompts)

Install `chrome-cli` with your package manager. It talks to Chrome over AppleScript,
so it reads the **tabs the user actually has open** with zero configuration.

```bash
chrome-cli list tabs                  # [windowId:tabId] Title
chrome-cli source                     # full HTML of the frontmost tab
chrome-cli source -t 736899764        # ...of a specific tab
chrome-cli execute 'document.title' -t 736899764   # run JS in a tab
chrome-cli list links -t 736899764
chrome-cli open https://example.com   # new tab (always new; can't retarget)
chrome-cli info -t 736899764          # title + URL
```

**`-t` goes AFTER the JS/subcommand argument, never before.**
`chrome-cli execute -t <id> '<js>'` fails with the useless error
`No matching handler found`.

To navigate an *existing* tab (rather than opening a new one), set
`window.location.href` via `execute` - `open` always creates a new tab.
Clicking a real element is better still when the site's links are
JS-driven or carry one-time tokens:

```bash
chrome-cli execute 'var a=[...document.querySelectorAll("a")]
  .find(x=>/Account Name/i.test(x.textContent)); a.click(), "ok"' -t <id>
```

**This is the right answer for "pull the HTML from the tab I have open."**
Don't reach for CDP for that.

Requires View > Developer > **"Allow JavaScript from Apple Events"** (once per
profile; `source` and `execute` are built on it, `list tabs` is not). Also
needs an Automation TCC grant for the calling process (macOS asks once). The
machine context says whether both are already in place.

Limits: no network traffic, no response bodies, no console history, no cookies.
Those are Tier 2.

## Tier 2 - CDP against the real, logged-in profile

This is the only way to capture **authenticated** API traffic. It attaches to
the user's everyday Chrome - their real cookies, their open tabs.

### One-time setup

the user ticks **"Allow remote debugging for this browser instance"** at
`chrome://inspect/#remote-debugging`. This is a browser-wide preference that
persists across restarts forever. Declare it in your machine configuration
if you manage Chrome preferences declaratively, so a fresh machine gets it.

Chrome then listens on **127.0.0.1:9222** and writes the endpoint to
`~/Library/Application Support/Google/Chrome/DevToolsActivePort` (line 1 =
port, line 2 = ws path). **Always read that file - the port is usually 9222
but falls back to an ephemeral one if taken.**

### The per-connection dialog - auto-approved

Every new WebSocket connection pops a modal: *"Allow remote debugging? An
external app wants full control over this Chrome session."* Google closed
the "remember my choice" request as *not planned* - there is no allowlist
and no token. The sheet is titled `Allow remote debugging?` and its Allow
button is an `AXButton` whose *description* (not name) is `Allow`, nested in
groups.

`scripts/cdp-allow [secs] [grace]` answers it for you: it polls for that sheet
via macOS UI scripting (System Events) for up to `secs` (default 20), clicks
Allow on every matching sheet it sees (Chrome queues one sheet per pending
connection, so a stale one from an earlier attach must not steal the click),
keeps watching `grace` more seconds (default 5) after a click, then exits 0. `cdp-act.mjs` and `cdp-sniff.mjs` spawn it
automatically right after opening their WebSocket, so a Tier 2 attach needs
no human. Any other CDP client does the same: open the socket, then run
`cdp-allow` (or spawn it just before connecting). It only approves while it
runs - it is not a standing allowlist, and other processes' connections
still prompt.

One-time requirement: **Accessibility** permission for the process that
runs `osascript` (System Settings > Privacy & Security > Accessibility - the
terminal or agent app). Without it the click silently no-ops and the
human must click within the timeout. A GUI session must exist (the sheet
is rendered in a window).

While attached, Chrome shows a persistent *"Chrome is being controlled by
automated test software"* infobar. That's expected, not a problem.

## Tier 3 - throwaway profile (unattended)

No prompts, fully scriptable, but **logged out**. For automation and cron.

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --remote-debugging-port=9333 --user-data-dir=/tmp/chrome-dbg --no-first-run \
  --disable-extensions &
curl -s localhost:9333/json/list | jq -r '.[] | select(.type=="page") | .url'
```

**Every throwaway launch passes `--disable-extensions`**, test harnesses
included. A fresh profile otherwise downloads each extension the machine's
Chrome policy installs, and a Chrome killed mid-install leaves the downloads
in the user temp folder (megabytes per launch; a test suite fills the disk).
Playwright's launch already passes it; a hand-built command does not.

Or let `chrome-devtools-mcp`'s CLI launch and manage the browser - it only
ever drives its own logged-out one, never the user's profile:

```bash
export CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS=1   # ALWAYS - opts out of Google telemetry
bunx -p chrome-devtools-mcp@latest chrome-devtools start
```

To get logins without the dialog, **copy** the profile to a non-default path -
a different path passes Chrome's check, and on macOS the keychain key is
app-scoped so cookies still decrypt. Copy only `Profile 1` + `Local State`
(the full dir is ~8GB). Caveat: it's a point-in-time fork, and device-bound
session credentials may log some sites out anyway.

CDP fingerprinted? `mitmdump --set hardump=capture.har` +
`mitmproxy2swagger -i capture.har -o api.yml -p https://target.com/api -f har`;
both in nixpkgs, needs a CA install.
