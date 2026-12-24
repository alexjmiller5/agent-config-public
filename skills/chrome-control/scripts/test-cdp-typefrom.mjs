// Smoke check: node test-cdp-typefrom.mjs <port>
// test-requires: browser
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
const port = process.argv[2];
assert.ok(port, 'Provide the port of a running test browser');
const act = new URL('./cdp-act.mjs', import.meta.url).pathname;
const marker = 'typefrom-' + Date.now();
const page = `data:text/html,<title>${marker}</title><input id=f type=password autofocus>`;
const tab = await (await fetch(`http://127.0.0.1:${port}/json/new?${encodeURIComponent(page)}`, { method: 'PUT' })).json();
const run = (steps) => spawnSync(process.execPath, [act, '--url', marker, '--port', port], { input: JSON.stringify(steps), encoding: 'utf8' });
try {
  const value = 'not-a-real-secret-42';
  const r = run([{ eval: 'document.getElementById("f").focus()' }, { typeFrom: ['printf', '%s\n', value] },
    { eval: `document.getElementById("f").value === ${JSON.stringify(value)}` }]);
  assert.match(r.stdout, /"typedFrom":"printf"/, r.stdout + r.stderr);
  assert.match(r.stdout, /"step":2,"eval":true/, 'The field holds the command output without its newline');
  assert.ok(!r.stdout.includes(value) && !r.stderr.includes(value), 'The typed text stays out of the output');
  const failed = run([{ typeFrom: ['false'] }]);
  assert.match(failed.stdout, /"fatal"/, 'A failing command stops the run');
  const empty = run([{ typeFrom: ['true'] }]);
  assert.match(empty.stdout, /printed nothing/, 'An empty result is an error, not an empty field');
} finally { await fetch(`http://127.0.0.1:${port}/json/close/${tab.id}`); }
console.log('typeFrom types command output without printing it');
