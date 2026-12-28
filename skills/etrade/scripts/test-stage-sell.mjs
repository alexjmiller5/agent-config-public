#!/usr/bin/env node
// Offline checks: argument parsing and the never-place rule. Run: node test-stage-sell.mjs
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { parse } from './stage-sell.mjs';

const base = ['--target', 'T'], lot = ['--lot', '10/31/2025=12.666'];
const o = parse([...base, ...lot, '--lot', '11/30/2025=8.479', '--limit', '215', '--term', '60']);
assert.equal(o.total, '21.145'); // plain float addition can drift
assert.equal(parse([...base, ...lot]).limit, undefined);
for (const bad of [
  lot, base,
  [...base, '--lot', '2025-10-31=1'], [...base, '--lot', '10/31/2025=0'], [...base, '--lot', '10/31/2025=1.2345'],
  [...base, ...lot, ...lot],
  [...base, ...lot, '--limit', '0', '--term', '60'], [...base, ...lot, '--limit', '215.001', '--term', '60'],
  [...base, ...lot, '--limit', '215'], [...base, ...lot, '--limit', '215', '--term', '90'],
  [...base, ...lot, '--term', '60'],
]) assert.throws(() => parse(bad), undefined, bad.join(' '));

// "Place Order" may only be waited for, never clicked.
const uses = readFileSync(new URL('./stage-sell.mjs', import.meta.url), 'utf8').split('\n').filter((l) => /Place Order/.test(l));
assert.equal(uses.length, 1);
assert.match(uses[0], /await until\(/);
assert.doesNotMatch(uses[0], /--click/);
console.log('ok');
