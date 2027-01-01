# Gotchas

0. **`chrome-cli execute` quirks** (chrome-cli 1.9): (a) a non-string result crashes it
   (`NSInvalidArgumentException`) - end every script with a string
   expression; (b) scripts beyond ~1000 chars silently no-op (empty output,
   nothing runs) - keep each call short or inject a `<script>` element;
   (c) its JS has an **isolated ES module map**: `import()` there returns
   fresh module instances, never the page's live ones. To reach the app's
   real modules (Vite dev included), append an **inline**
   `<script type="module">` (textContent, not src - a src-based module
   pointing at a Vite-served file did not execute) and pass results back
   through a DOM attribute like `document.body.dataset.x`.
1. **Chrome 136+ ignores `--remote-debugging-port` on the default profile.**
   Passing the default path explicitly doesn't help - Chrome compares resolved
   paths. Symptom: Chrome starts fine, nothing listens on the port. The
   `chrome://inspect` approval flow (Tier 2) is the *only* way onto the real
   profile, and it deliberately bypasses this check.
2. **`/json/list` and `/json/version` return 404 in approval mode.** Anything
   that probes HTTP discovery first will fail confusingly. Read
   `DevToolsActivePort` and go straight to the WebSocket.
3. **Response bodies are evicted on navigation.** Call
   `Network.getResponseBody` on `loadingFinished`, not later.
4. **`Network.enable` on the browser session captures nothing.** You must
   `Target.attachToTarget {flatten:true}` per page and enable on *that*
   session. The new session's id arrives in `params.sessionId` of
   `Target.attachedToTarget`, not at the message's top level.
5. **Kill leaked browsers.** The CLI daemon and headless one-shots leak Chrome
   processes. `pgrep -fl "remote-debugging-port|chrome-devtools-mcp"` and clean
   up when done. `--headless --dump-dom` likewise prints the DOM and may
   never exit (Chrome 154): read stdout up to `</html>`, then kill it.
6. **Killed renderers hang CDP and can take the borrowed extension down**
   (Chrome 154). A crashed tab ("Can't open this page", error code 15) still
   lists in `/json/list` but every `Runtime`/`Page` call on it times out:
   close it and open a fresh tab. If `cdp-group.mjs` then exits 3 with
   `Cannot read properties of undefined (reading 'query')`, the extension is
   `TERMINATED` (`chrome://extensions-internals`, `registry_status`); from a
   `chrome://extensions/` tab of your own, evaluate
   `chrome.developerPrivate.reload("<ext id>", {failQuietly: true}, cb)`.

## Testing an unpacked extension

Branded Chrome ignores `--load-extension`. Start a separate Chrome with
`--headless=new --user-data-dir=<scratch> --remote-debugging-pipe --remote-debugging-port=<free> --enable-unsafe-extension-debugging`
and pipes on fds 3 and 4. Write
`{"id":1,"method":"Extensions.loadUnpacked","params":{"path":"<dir>"}}` plus a NUL
byte to fd 3 and read the extension ID from fd 4. Then open
`chrome-extension://<id>/<page>.html` with `PUT /json/new?<url>` and drive
`chrome.*` from that page; `cdp-eval.mjs` does not reach the service worker.
Optional host permissions need a real click, so test a copy whose manifest
grants them.
