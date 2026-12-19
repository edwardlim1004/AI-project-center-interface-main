import test from 'node:test';import assert from 'node:assert/strict';import {parseCSV,analyze} from '../investment-ai/bnf/core.mjs';
const sample="date,open,close\n2026-01-01,100,100\n2026-01-02,100,100\n2026-01-03,100,50\n2026-01-04,55,60\n2026-01-05,63,63";
test('close signal fills next open and exit next open',()=>{const a=analyze(parseCSV(sample),{period:3});assert.equal(a.trades.length,1);assert.equal(a.trades[0].entry,55);assert.equal(a.trades[0].exit,63);assert.ok(Math.abs(a.metrics.mean-((63/55-1)*100-.2))<1e-9)});
test('unclosed position is not a completed trade',()=>{const a=analyze(parseCSV(sample.split('\n').slice(0,-1).join('\n')),{period:3});assert.equal(a.trades.length,0);assert.ok(a.openPosition)});
test('invalid dates and duplicate dates rejected',()=>{assert.throws(()=>parseCSV('date,open,close\n2026-02-30,1,1'));assert.throws(()=>parseCSV('date,open,close\n2026-01-01,1,1\n2026-01-01,1,1'))});
test('no lookahead in historical signals',()=>{const rows=parseCSV(sample);const a=analyze(rows,{period:3});const b=analyze(rows.slice(0,4),{period:3});assert.deepEqual(a.series.slice(0,4),b.series)});
