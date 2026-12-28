import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import test from 'node:test';

import { buildingKey } from '../src/address.js';
import { parseInput, run } from '../src/pipeline.js';
import { SOURCES, normalize } from '../src/sources.js';
import { TRADES, tradeFromNaics, tradeFromName } from '../src/trades.js';

const NOW = Date.parse('2026-12-28T12:00:00Z');
const json = (body, status = 200) => new Response(JSON.stringify(body), { status });

/** Fake Colorado API: the grouped query returns shared addresses, the other one pages through rows. */
function fakeCO(rows, shared = []) {
    return async (url) => {
        const p = new URL(url).searchParams;
        if (p.get('$group')) return json(shared);
        const from = Number(p.get('$offset'));
        return json(rows.slice(from, from + Number(p.get('$limit'))));
    };
}
const co = (i, extra = {}) => ({
    entityid: String(i), entityname: `Acme ${i} Roofing LLC`, entitytype: 'DLLC', entitystatus: 'Good Standing',
    entityformdate: '2026-12-20T00:00:00.000', principaladdress1: `${i} Elm St`, principalcity: 'Denver', principalzipcode: '80203', ...extra,
});
const collect = (out, limit = Infinity) => async (batch) => {
    const take = batch.slice(0, limit - out.length);
    out.push(...take);
    return { accepted: take.length, stop: out.length >= limit };
};
const http = (fetchImpl) => ({ fetchImpl, baseDelayMs: 1 });

test('building key ignores suite, punctuation and long street words', () => {
    for (const a of ['1500 N. Grant Street, Ste R', '1500 N GRANT ST', '1500 North Grant St #200']) assert.equal(buildingKey(a), '1500 N GRANT ST');
    assert.equal(buildingKey('447 BROADWAY 2ND FL. - #3000'), '447 BROADWAY');
    assert.equal(buildingKey('418 BROADWAY, STE N'), '418 BROADWAY');
    assert.equal(buildingKey(null), null);
});

test('trade detection', () => {
    const cases = {
        'First-Aid Plumbing LLC': 'construction', "GRAHAM'S LOGISTICS & TRUCKING LLC": 'trucking_logistics',
        'Hope Beyond Clutter Junk Removal & Cleanouts LLC': 'cleaning', '140 Clark St LLC': 'real_estate', 'Bright Tree Service LLC': 'landscaping',
        'CONTERIUM LLC': null, 'Capital Pizza Inc': 'food_service', '': null,
    };
    for (const [name, trade] of Object.entries(cases)) assert.equal(tradeFromName(name), trade, name);
    assert.equal(tradeFromNaics('561730'), 'landscaping');
    assert.equal(tradeFromNaics('561720'), 'cleaning');
    assert.equal(tradeFromNaics('111110'), 'other');
    assert.equal(tradeFromNaics(null), null);
});

test('input schema and code agree on trades and states', () => {
    const { properties: p } = JSON.parse(readFileSync(new URL('../.actor/input_schema.json', import.meta.url)));
    assert.deepEqual([...p.trades.items.enum].sort(), [...TRADES].sort());
    assert.deepEqual(p.states.items.enum, Object.keys(SOURCES));
    const q = parseInput({}, NOW);
    for (const [k, v] of Object.entries(p)) if ('default' in v && k !== 'formedWithinDays') assert.equal(q[k], v.default, k);
});

test('bad input is rejected with a clear message', () => {
    assert.throws(() => parseInput({ states: ['ZZ'] }), /Unsupported state "ZZ"/);
    assert.throws(() => parseInput({ trades: ['wizardry'] }), /Unknown trade/);
    assert.throws(() => parseInput({ maxLeads: 0 }), /maxLeads/);
    assert.equal(parseInput(null, NOW).states.length, 5);
});

test('Oregon rows of one business become one lead', () => {
    const base = { registry_number: '9', business_name: 'X LLC', entity_type: 'DOMESTIC LIMITED LIABILITY COMPANY', registry_date: '2026-12-22T15:45:42.000' };
    const lead = normalize('OR', [
        { ...base, associated_name_type: 'MAILING ADDRESS', address: 'PO BOX 1', city: 'SALEM' },
        { ...base, associated_name_type: 'PRINCIPAL PLACE OF BUSINESS', address: '1 A ST', city: 'BEND' },
        { ...base, associated_name_type: 'REGISTERED AGENT', first_name: 'ANN', last_name: 'LEE' },
    ]);
    assert.equal(lead.city, 'BEND');
    assert.equal(lead.addressType, 'principal');
    assert.equal(lead.registeredAgent, 'ANN LEE');
    assert.equal(lead.formedAt, '2026-12-22');
});

test('pages through results, stops at maxLeads, and skips mass-registration buildings', async () => {
    const rows = Array.from({ length: 2300 }, (_, i) => co(i + 1, i % 2 ? { principaladdress1: '1500 N Grant St Ste R' } : {}));
    const f = http(fakeCO(rows, [{ a: '1500 N GRANT ST', c: '6' }, { a: '1500 N GRANT ST STE R', c: '5' }]));
    let out = [];
    const all = await run(parseInput({ states: ['CO'], maxLeads: 5000 }, NOW), { push: collect(out), now: NOW, http: f });
    assert.equal(all.scanned, 2300);
    assert.equal(out.length, 1150);
    out = [];
    await run(parseInput({ states: ['CO'], maxLeads: 7 }, NOW), { push: collect(out), now: NOW, http: f });
    assert.equal(out.length, 7);
});

test('a lead the user did not pay for is not marked as seen', async () => {
    const f = http(fakeCO(Array.from({ length: 50 }, (_, i) => co(i + 1))));
    const q = parseInput({ states: ['CO'], onlyNew: true }, NOW);
    const seen = new Map();
    const first = []; const second = []; const third = [];
    const s = await run(q, { push: collect(first, 20), seen, now: NOW, http: f });
    assert.equal(s.stoppedByLimit, true);
    assert.equal(seen.size, 20);
    await run(q, { push: collect(second), seen, now: NOW, http: f });
    assert.equal(second.length, 30);
    await run(q, { push: collect(third), seen, now: NOW, http: f });
    assert.equal(third.length, 0);
    assert.equal(new Set([...first, ...second].map((l) => l.entityId)).size, 50);
});

test('one broken state does not lose the others; throttling is retried', async () => {
    let throttled = 0;
    const good = fakeCO([co(1)]);
    const f = async (url) => {
        if (url.host === 'data.ny.gov') return json({ message: 'no such column' }, 400);
        if (!throttled++) return json({}, 429);
        return good(url);
    };
    const out = [];
    const s = await run(parseInput({ states: ['NY', 'CO'] }, NOW), { push: collect(out), now: NOW, http: http(f), log: {} });
    assert.equal(out.length, 1);
    assert.match(s.failedStates.NY, /HTTP 400/);
    assert.equal(s.failedStates.CO, undefined);
});

test('low-confidence guesses need an explicit opt-in, official codes do not', async () => {
    const f = http(fakeCO([co(1, { entityname: 'Blue Consulting LLC' })]));
    for (const [flag, n] of [[false, 0], [true, 1]]) {
        const out = [];
        await run(parseInput({ states: ['CO'], trades: ['consulting'], includeLowConfidenceTrades: flag }, NOW), { push: collect(out), now: NOW, http: f });
        assert.equal(out.length, n);
    }
});

test('dataset schema lists exactly the fields a lead has', async () => {
    const { fields } = JSON.parse(readFileSync(new URL('../.actor/dataset_schema.json', import.meta.url)));
    const out = [];
    await run(parseInput({ states: ['CO'] }, NOW), { push: collect(out), now: NOW, http: http(fakeCO([co(1)])) });
    assert.deepEqual(Object.keys(out[0]).sort(), Object.keys(fields.properties).sort());
});
