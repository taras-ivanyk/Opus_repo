import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import test from 'node:test';

import { functionOf, toolsIn, TOOLS } from '../src/analyze.js';
import { parseCompany, plain } from '../src/boards.js';
import { parseInput, run } from '../src/pipeline.js';

const NOW = Date.parse('2026-12-28T12:00:00Z');
const schema = (f) => JSON.parse(readFileSync(new URL(`../.actor/${f}`, import.meta.url)));
const gh = (id, title, content = '', date = '2026-12-20T00:00:00Z') => ({
    id, title, content, absolute_url: `https://x.test/${id}`, location: { name: 'NYC' }, first_published: date, company_name: 'Acme',
});
/** boards: { 'greenhouse/acme': [jobs] | statusCode } */
function api(boards) {
    return async (url) => {
        const u = new URL(url);
        const ats = Object.entries({ greenhouse: 'greenhouse', lever: 'lever', ashby: 'ashby', smartrecruiters: 'smartrecruiters' }).find(([, h]) => u.host.includes(h))[0];
        const slug = /(?:boards|postings|job-board|companies)\/([^/]+)/.exec(u.pathname)[1];
        const v = u.host.includes('.eu.') ? undefined : boards[`${ats}/${slug}`];
        if (typeof v === 'number') return new Response('x', { status: v });
        const r = (b, status = 200) => new Response(JSON.stringify(b), { status });
        if (ats === 'smartrecruiters') {
            const from = Number(u.searchParams.get('offset'));
            return r({ totalFound: v?.length ?? 0, content: (v ?? []).slice(from, from + 100) });
        }
        if (!v) return r({}, 404);
        return r(ats === 'lever' ? v : { jobs: v });
    };
}
async function go(input, boards, extra = {}) {
    const rows = [];
    const summary = await run(parseInput(input), {
        now: NOW, http: { fetchImpl: api(boards), baseDelayMs: 1 }, log: {},
        deliver: async (row, paid) => { rows.push({ ...row, paid }); return { accepted: 1, stop: false }; }, ...extra,
    });
    return { rows, summary };
}
const memory = () => { const m = new Map(); return { get: async (k) => m.get(k) ?? null, set: async (k, v) => { m.set(k, v); } }; };

test('understands names, websites and board links', () => {
    assert.deepEqual(parseCompany('https://www.acme.co.uk/about').domain, 'acme.co.uk');
    assert.deepEqual(parseCompany('careers.acme.com').slugs[0], 'acme');
    assert.deepEqual(parseCompany('Bosch Group GmbH').slugs, ['boschgroup', 'bosch-group']);
    for (const [url, ats, slug] of [
        ['https://job-boards.greenhouse.io/stripe/jobs/1', 'greenhouse', 'stripe'],
        ['https://boards.greenhouse.io/embed/job_board?for=figma', 'greenhouse', 'figma'],
        ['https://jobs.eu.lever.co/mistral', 'lever', 'mistral'], ['https://jobs.ashbyhq.com/Open%20AI/x', 'ashby', 'Open AI'],
        ['https://careers.smartrecruiters.com/BoschGroup', 'smartrecruiters', 'BoschGroup'],
    ]) assert.deepEqual([parseCompany(url).ats, parseCompany(url).slugs[0]], [ats, slug]);
});

test('job titles map to departments', () => {
    const cases = { 'Account Executive, AI Sales': 'sales', 'Senior Backend Engineer': 'engineering', 'Machine Learning Engineer': 'data_ai', 'Software Engineer Intern': 'internship',
        'Technical Recruiter': 'people', 'Senior Accountant': 'finance', 'Barista': 'other', 'Product Manager': 'product' };
    for (const [t, f] of Object.entries(cases)) assert.equal(functionOf(t), f, t);
});

test('tools: real mentions only, own product excluded', () => {
    const names = (text, own) => toolsIn([{ text, title: 't', url: 'u' }], own).map((t) => t.name).sort();
    assert.deepEqual(names('We use Python, Go and Postgres on AWS.'), ['AWS', 'Go', 'PostgreSQL', 'Python']);
    assert.deepEqual(names('Go above and beyond. React quickly. Spark joy. Every segment. JavaScript'), ['JavaScript']);
    assert.deepEqual(names('Figma and Jira', ['figma']), ['Jira']);
    assert.deepEqual(names('C++, C# and Node.js'), ['C#', 'C++', 'Node.js']);
    assert.match(toolsIn([{ text: 'must know Salesforce well', title: 't', url: 'u' }])[0].quote, /know Salesforce well/);
});

test('double-escaped HTML becomes text and broken entities do not crash', () => {
    assert.equal(plain('&lt;p&gt;R&amp;amp;D &lt;b&gt;team&lt;/b&gt;&lt;/p&gt; &#99999999;'), 'R&D team &#99999999;');
});

test('report counts, picks the larger board, and marks a confirmed website', async () => {
    const { rows, summary } = await go({ companies: ['acme.com', 'Acme', 'nobody.com'] }, {
        'greenhouse/acme': [gh(1, 'Account Executive', 'Join acme.com, use Salesforce', '2026-12-25T00:00:00Z'), gh(2, 'Engineer', '', '2026-12-05T00:00:00Z'), gh(3, 'Designer', '', '2026-01-01T00:00:00Z')],
        'ashby/acme': [{ id: 'old', title: 'Leftover', publishedAt: '2024-01-01' }],
    });
    const r = rows.find((x) => x.status === 'found');
    assert.deepEqual([r.ats, r.openJobs, r.postedLast7Days, r.postedLast30Days, r.match, r.paid], ['greenhouse', 3, 1, 2, 'confirmed', true]);
    assert.equal(summary.reports, 1, 'the same company given twice is reported once');
    assert.deepEqual([rows.find((x) => x.input === 'nobody.com').status, rows.find((x) => x.input === 'nobody.com').paid], ['not_found', false]);
    assert.deepEqual(Object.keys(r).filter((k) => k !== 'paid').sort(), Object.keys(schema('dataset_schema.json').fields.properties).sort());
});

test('a namesake board is flagged and free; an outage is an error, not "not found"', async () => {
    const { rows } = await go({ companies: ['acme.io', 'down.com'] }, { 'greenhouse/acme': [gh(1, 'Engineer', 'see acme.com and acme.io.example.net')], 'greenhouse/down': 503 });
    const by = Object.fromEntries(rows.map((r) => [r.input, r]));
    assert.deepEqual([by['acme.io'].match, by['acme.io'].paid], ['unverified', false]);
    assert.deepEqual([by['down.com'].status, by['down.com'].paid], ['error', false]);
});

test('second run shows opened and closed jobs; an undelivered report is not remembered', async () => {
    const snapshots = memory();
    const input = { companies: ['Acme'], trackChanges: true };
    const day1 = { 'greenhouse/acme': [gh(1, 'A'), gh(2, 'B')] };
    const day2 = { 'greenhouse/acme': [gh(2, 'B'), gh(3, 'C')] };
    assert.equal((await go(input, day1, { snapshots })).rows[0].openedSinceLastRun, null);
    const refused = await go(input, day2, { snapshots, deliver: async () => ({ accepted: 0, stop: true }) });
    assert.equal(refused.summary.stoppedByLimit, true);
    const [r] = (await go(input, day2, { snapshots })).rows;
    assert.deepEqual([r.openedSinceLastRun, r.closedSinceLastRun, r.openedJobs[0].title, r.closedJobTitles], [1, 1, 'C', ['A']]);
});

test('SmartRecruiters pages through everything and has no tools', async () => {
    const jobs = Array.from({ length: 250 }, (_, i) => ({ id: `${i}`, name: 'Engineer', company: { identifier: 'Big', name: 'Big Co' }, releasedDate: '2026-12-27T00:00:00Z' }));
    const { rows: [r] } = await go({ companies: ['https://jobs.smartrecruiters.com/Big'] }, { 'smartrecruiters/Big': jobs });
    assert.deepEqual([r.openJobs, r.jobsByFunction.engineering, r.tools, r.match], [250, 250, null, 'exact']);
});

test('mustMention filters without charging; bad input is explained', async () => {
    const { rows, summary } = await go({ companies: ['Acme'], mustMention: ['snowflake'] }, { 'greenhouse/acme': [gh(1, 'A', 'We love Excel')] });
    assert.deepEqual([rows.length, summary.filteredOut], [0, 1]);
    assert.throws(() => parseInput({}), /Add at least one company/);
    assert.throws(() => parseInput({ companies: ['a'], mustMention: ['Abacus'] }), /Unknown tool "Abacus"/);
    assert.deepEqual([...schema('input_schema.json').properties.mustMention.items.enum].sort(), [...TOOLS].sort());
});
