import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import test from 'node:test';

import { parseInput, parseUrl, run } from '../src/pipeline.js';

const page = (perf, extra = {}) => ({
    id: 'https://a.com/',
    loadingExperience: { metrics: { LARGEST_CONTENTFUL_PAINT_MS: { percentile: 2400 }, INTERACTION_TO_NEXT_PAINT: { percentile: 150 }, CUMULATIVE_LAYOUT_SHIFT_SCORE: { percentile: 5 } } },
    lighthouseResult: {
        finalDisplayedUrl: 'https://a.com/', categories: { performance: { score: perf }, seo: { score: 1 }, accessibility: { score: 0.9 }, 'best-practices': { score: null } },
        audits: {
            'largest-contentful-paint': { numericValue: 3100.4, title: 'LCP', score: 0.5 }, 'total-byte-weight': { numericValue: 2048000 },
            js: { title: 'Reduce unused JavaScript', score: 0, displayValue: 'Est savings of 310 KiB', details: { overallSavingsMs: 450 } },
            img: { title: 'Images', score: 0.5, metricSavings: { LCP: 900 } }, ok: { title: 'Fine', score: 1, metricSavings: { LCP: 99 } },
        },
    }, ...extra,
});
const err = (status, message, reason = 'x') => [status, { error: { code: status, message, details: [{ reason }] } }];
async function go(input, reply, extra = {}) {
    const rows = []; const calls = [];
    const summary = await run(parseInput(input), {
        http: { apiKey: 'SECRET', baseDelayMs: 1, fetchImpl: async (u, o) => { calls.push([u.href, o.headers]); const [s, b] = reply(u.searchParams.get('url'), calls.length); return new Response(JSON.stringify(b), { status: s }); } },
        deliver: async (row, paid) => { rows.push({ ...row, paid }); return { accepted: 1, stop: false }; }, ...extra,
    });
    return { rows, summary, calls };
}

test('addresses are cleaned, duplicates and bad ones handled', async () => {
    assert.equal(parseUrl('a.com/x#y'), 'https://a.com/x');
    for (const bad of ['ftp://a.com', 'localhost', 'https://u:p@a.com', 'not a url']) assert.equal(parseUrl(bad), null, bad);
    assert.deepEqual(parseInput({ urls: ['a.com', 'https://a.com/', ' '] }).urls, ['https://a.com/']);
    assert.throws(() => parseInput({ urls: [] }), /at least one/);
    const { rows, calls } = await go({ urls: ['localhost'] }, () => [200, page(1)]);
    assert.deepEqual([rows[0].status, rows[0].paid, calls.length], ['error', false, 0]);
});

test('a row has scores, real visitor data, sorted fixes and every declared field', async () => {
    const { rows: [r], calls } = await go({ urls: ['a.com'] }, () => [200, page(0.62)]);
    assert.deepEqual([r.performance, r.seo, r.bestPractices, r.labLcpMs, r.pageKb, r.passesCoreWebVitals, r.paid], [62, 100, null, 3100, 2000, true, true]);
    assert.deepEqual(r.realUsers, { scope: 'page', lcpMs: 2400, inpMs: 150, cls: 0.05 });
    assert.deepEqual(r.topFixes.map((f) => [f.title, f.savingMs]), [['Images', 900], ['Reduce unused JavaScript', 450]]);
    const fields = JSON.parse(readFileSync(new URL('../.actor/dataset_schema.json', import.meta.url))).fields.properties;
    assert.deepEqual(Object.keys(r).filter((k) => k !== 'paid').sort(), Object.keys(fields).sort());
    assert.ok(!calls[0][0].includes('SECRET'), 'the key is not in the URL');
});

test('site-wide data is labelled, and missing visitor data is unknown, not a fail', async () => {
    const slow = { metrics: { LARGEST_CONTENTFUL_PAINT_MS: { percentile: 4000 }, CUMULATIVE_LAYOUT_SHIFT_SCORE: { percentile: 0 } } };
    const a = await go({ urls: ['a.com'] }, () => [200, page(1, { loadingExperience: { ...slow, origin_fallback: true }, originLoadingExperience: slow })]);
    assert.deepEqual([a.rows[0].realUsers.scope, a.rows[0].passesCoreWebVitals], ['whole_site', false]);
    const b = await go({ urls: ['a.com'] }, () => [200, page(1, { loadingExperience: {} })]);
    assert.deepEqual([b.rows[0].realUsers, b.rows[0].passesCoreWebVitals], [null, null]);
});

test('broken pages are free; short throttling is retried', async () => {
    const { rows, summary } = await go({ urls: ['bad.com', 'a.com'] }, (u, n) => (u.includes('bad') ? err(400, 'FAILED_DOCUMENT_REQUEST') : n < 3 ? err(429, 'Quota per minute') : [200, page(0.5)]));
    assert.deepEqual([summary.audited, summary.failed, rows.find((r) => r.url.includes('bad')).paid], [1, 1, false]);
    const noScore = await go({ urls: ['a.com'] }, () => [200, page(null)]);
    assert.deepEqual([noScore.rows[0].status, noScore.rows[0].paid], ['error', false]);
});

test('a bad key or used-up quota stops the run instead of failing every page', async () => {
    const urls = Array.from({ length: 50 }, (_, i) => `s${i}.com`);
    const bad = await go({ urls }, () => err(400, 'API key not valid', 'API_KEY_INVALID'));
    assert.ok(bad.summary.keyProblem && bad.calls.length <= 8 && bad.rows.length === 0);
    assert.match((await go({ urls }, () => err(429, "Quota exceeded for 'Queries per day'"))).summary.keyProblem, /daily/);
});

test('second run shows changes; small wobble is not slower; unpaid audits are not remembered', async () => {
    const m = new Map(); const snapshots = { get: async (k) => m.get(k), set: async (k, v) => { m.set(k, v); } };
    const input = { urls: ['a.com'], trackChanges: true };
    await go(input, () => [200, page(0.8)], { snapshots });
    const refused = await go(input, () => [200, page(0.1)], { snapshots, deliver: async () => ({ accepted: 0, stop: true }) });
    assert.deepEqual([refused.summary.stoppedByLimit, refused.summary.audited], [true, 0]);
    let [r] = (await go(input, () => [200, page(0.75)], { snapshots })).rows;
    assert.deepEqual([r.previousPerformance, r.performanceChange, r.gotSlower], [80, -5, false]);
    [r] = (await go(input, () => [200, page(0.6)], { snapshots })).rows;
    assert.equal(r.gotSlower, true);
});
