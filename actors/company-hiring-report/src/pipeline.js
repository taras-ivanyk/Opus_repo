import { report, TOOLS } from './analyze.js';
import { findBoard, parseCompany } from './boards.js';

const list = (v) => (Array.isArray(v) ? v : []).map((x) => String(x).trim()).filter(Boolean);

export function parseInput(raw) {
    const input = raw ?? {};
    const companies = [...new Set(list(input.companies))];
    if (!companies.length) throw new Error('Add at least one company name, website or job-board link to "companies".');
    if (companies.length > 5000) throw new Error('"companies" can hold at most 5000 entries.');
    const byName = new Map(TOOLS.map((t) => [t.toLowerCase(), t]));
    const mustMention = list(input.mustMention).map((t) => {
        const tool = byName.get(t.toLowerCase());
        if (!tool) throw new Error(`Unknown tool "${t}" in "mustMention". Supported: ${TOOLS.join(', ')}.`);
        return tool;
    });
    const maxJobsListed = input.maxJobsListed ?? 10;
    if (!Number.isInteger(maxJobsListed) || maxJobsListed < 0 || maxJobsListed > 100) throw new Error('"maxJobsListed" must be a whole number from 0 to 100.');
    return { companies, mustMention, maxJobsListed, trackChanges: input.trackChanges ?? false };
}

const empty = (input, status, message) => ({ input, status, message, match: null, company: null, ats: null, boardUrl: null, openJobs: null });

/**
 * deliver(row, paid) returns { accepted, stop }. Only confirmed, exact and name matches are paid:
 * "not found", "error", "filtered out" and "unverified" rows are free.
 */
export async function run(q, { deliver, snapshots, now = Date.now(), http = {}, concurrency = 4, log = console }) {
    const summary = { companies: q.companies.length, reports: 0, unverified: 0, notFound: 0, errors: 0, filteredOut: 0, stoppedByLimit: false };
    const queue = [...q.companies];
    const done = new Set();
    const one = async (raw) => {
        const c = parseCompany(raw);
        const { board, errors } = await findBoard(c, http);
        if (!board) {
            // A failed lookup is not proof that the company has no board.
            const status = errors.length ? 'error' : 'not_found';
            summary[errors.length ? 'errors' : 'notFound']++;
            await deliver(empty(raw, status, errors.length ? `Lookup failed: ${errors[0]}` : 'No open jobs found on Greenhouse, Lever, Ashby or SmartRecruiters.'), false);
            return;
        }
        const id = `${board.ats}-${board.slug.toLowerCase().replace(/[^a-z0-9-]/g, '_')}`;
        if (done.has(id)) return; // "Stripe" and "stripe.com" in one list are one report.
        done.add(id);
        const previous = snapshots ? await snapshots.get(id) : null;
        const row = report(c, board, { now, previous, maxJobsListed: q.maxJobsListed });
        if (q.mustMention.length && !row.tools?.some((t) => q.mustMention.includes(t.name))) { summary.filteredOut++; return; }
        if (row.match === 'unverified') row.message = `This board matches the name but never mentions ${c.domain}. Check it before use. Not charged.`;
        const paid = row.match !== 'unverified';
        const { accepted, stop } = await deliver(row, paid);
        if (stop) summary.stoppedByLimit = true;
        if (!accepted) return;
        summary[paid ? 'reports' : 'unverified']++;
        if (snapshots) await snapshots.set(id, { at: new Date(now).toISOString(), jobs: Object.fromEntries(board.jobs.map((j) => [j.id, j.title])) });
    };
    await Promise.all(Array.from({ length: concurrency }, async () => {
        while (queue.length && !summary.stoppedByLimit) {
            const raw = queue.shift();
            try {
                await one(raw);
            } catch (err) {
                summary.errors++;
                log.warning?.(`${raw}: ${err.message}`);
                await deliver(empty(raw, 'error', err.message), false);
            }
        }
    }));
    return summary;
}
