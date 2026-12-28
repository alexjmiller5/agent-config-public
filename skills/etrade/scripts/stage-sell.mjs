#!/usr/bin/env node
// Fill E*TRADE's stock plan sell form and stop on its Preview step. Never places an order.
//   node stage-sell.mjs --target <CDP id> --lot 10/31/2025=12.666 [--lot ...] [--limit 215 --term 60|day] [--port 9222] [--shot /path.png]
// No --limit means a market order. Lots are the Date Acquired values on the page.
import { execFileSync } from 'node:child_process';
import { existsSync } from 'node:fs';
import { homedir } from 'node:os';
import { parseArgs } from 'node:util';
import { pathToFileURL } from 'node:url';

export function parse(argv) {
  const { values: v } = parseArgs({ args: argv, options: {
    target: { type: 'string' }, port: { type: 'string', default: '9222' }, lot: { type: 'string', multiple: true },
    limit: { type: 'string' }, term: { type: 'string' }, shot: { type: 'string' } } });
  if (!v.target) throw new Error('--target is required');
  if (!v.lot?.length) throw new Error('--lot MM/DD/YYYY=QTY is required');
  const lots = v.lot.map((s) => {
    const m = /^(\d{2}\/\d{2}\/\d{4})=(\d+(?:\.\d{1,3})?)$/.exec(s);
    if (!m || !(Number(m[2]) > 0)) throw new Error(`bad lot: ${s}`);
    return { date: m[1], qty: m[2] };
  });
  if (new Set(lots.map((l) => l.date)).size !== lots.length) throw new Error('the same lot is listed twice');
  if (v.limit !== undefined && !(/^\d+(\.\d{1,2})?$/.test(v.limit) && Number(v.limit) > 0)) throw new Error(`bad limit: ${v.limit}`);
  if (v.limit !== undefined && !['60', 'day'].includes(v.term)) throw new Error('a limit order needs --term 60 or --term day');
  if (v.limit === undefined && v.term !== undefined) throw new Error('--term needs --limit');
  return { ...v, lots, total: (lots.reduce((n, l) => n + Math.round(Number(l.qty) * 1000), 0) / 1000).toString() };
}

async function main() {
  const o = parse(process.argv.slice(2));
  const cdp = `${homedir()}/.claude/skills/chrome-control/scripts/cdp-eval.mjs`;
  if (!existsSync(cdp)) throw new Error('chrome-control skill not found');
  const run = (...a) => execFileSync('node', [cdp, o.port, ...a, '--target', o.target], { encoding: 'utf8' }).trim();
  const js = (e) => run(e);
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const until = async (e, what, ms = 20000) => {
    for (const end = Date.now() + ms; Date.now() < end; await sleep(500)) { try { if (js(`!!(${e})`) === 'true') return; } catch {} }
    throw new Error(`timed out: ${what}`);
  };
  const button = (re) => `[...document.querySelectorAll("button")].find(b=>b.offsetParent&&${re}.test(b.innerText.trim()))`;
  const option = (name) => `[...document.querySelectorAll("[role=option]")].find(b=>b.offsetParent&&b.innerText.trim().split("\\n")[0]===${JSON.stringify(name)})`;
  const pick = async (current, name) => {
    run('--click', button(current)); await until(option(name), `${name} option`);
    run('--click', option(name)); await until(button(`/^${name}\\s*expand_more$/`), `${name} selected`);
  };

  if (!js('location.href').startsWith('https://us.etrade.com/')) throw new Error('target is not a signed-in E*TRADE tab');
  // A reload clears an old preview; on another page a plain navigation already loads fresh.
  js('(()=>{if(location.pathname==="/etx/sp/stockplan"){location.hash="#/sell";setTimeout(()=>location.reload(),300)}else location.href="https://us.etrade.com/etx/sp/stockplan?accountIndex=0#/sell"})()');
  await sleep(4000);
  await until('document.querySelector("tr input[type=text]")', 'sell form', 30000);
  // The employer notice appears once per session, a moment after the form; Preview refuses until it is dismissed.
  const notice = `/Message From Your Company/.test(document.body.innerText)&&${button('/^Continue$/')}`;
  let message = null;
  try {
    await until(notice, 'notice', 6000);
    message = js('(document.body.innerText.match(/Message From Your Company\\s+([\\s\\S]*?)\\s+Continue/)||[])[1]||""');
    // An acknowledgement (checkbox) is the owner's statement, not ours.
    if (js('!![...document.querySelectorAll("[role=dialog] input[type=checkbox],.modal input[type=checkbox]")].find(e=>e.offsetParent)') === 'true') throw new Error('the employer notice needs the owner to accept it');
    run('--click', button('/^Continue$/')); await until(`!(${notice})`, 'notice dismissed');
  } catch (e) { if (!/timed out: notice$/.test(e.message)) throw e; }

  if (o.limit !== undefined) {
    await pick('/^Market\\s*expand_more$/', 'Limit');
    if (o.term === '60') await pick('/^Good for Day\\s*expand_more$/', 'Good for 60 Days');
  }
  const filled = js(`(()=>{const set=(el,v)=>{el.focus();Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(el,v);
    for(const t of ['input','change'])el.dispatchEvent(new Event(t,{bubbles:true}));el.blur()};
    const lots=${JSON.stringify(o.lots)},limit=${JSON.stringify(o.limit ?? null)};
    const rows=lots.map(l=>[...document.querySelectorAll('tr')].filter(r=>r.querySelector('input[type=text]')&&r.innerText.includes(l.date)));
    const bad=lots.find((l,i)=>rows[i].length!==1);if(bad)return 'no single lot dated '+bad.date;
    if(limit!==null)set(document.querySelector('#limitPrice'),limit);
    lots.forEach((l,i)=>set(rows[i][0].querySelector('input[type=text]'),l.qty));return 'ok'})()`);
  if (filled !== 'ok') throw new Error(filled);
  await until(`(document.body.innerText.match(/Total Shares to Sell\\s*:\\s*([\\d.,]+)/)||[])[1]===${JSON.stringify(o.total)}`, `share total ${o.total}`);
  run('--click', button('/^Preview Order$/'));
  await until(button('/^Place Order$/i'), 'preview page').catch((e) => {
    throw new Error(`${e.message}: ${js('(document.querySelector(".universal-message-error")||{}).innerText||"no error shown"')}`);
  });
  const text = js(`(document.querySelector("main")||document.body).innerText.replace(/\\n\\s*\\n+/g,"\\n").split("We'll send your confirmation")[0].slice(0,3000)`);  // the next line is the owner's email
  if (o.shot) run('--shot', o.shot);
  console.log(JSON.stringify({ status: 'at preview, not placed', lots: o.lots, total: o.total, limit: o.limit ?? 'market', term: o.term ?? null, message, preview: text }, null, 1));
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) main().catch((e) => { console.error(`not staged: ${e.message}`); process.exit(1); });
