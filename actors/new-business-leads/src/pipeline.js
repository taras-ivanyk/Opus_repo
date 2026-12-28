import { buildingKey } from './address.js';
import { SOURCES, normalize } from './sources.js';
import { soda } from './socrata.js';
import { HIGH_CONFIDENCE, TRADES, tradeFromNaics, tradeFromName } from './trades.js';

const PAGE = 1000;
const DAY = 86_400_000;
const iso = (d) => new Date(d).toISOString().slice(0, 10);
const list = (v) => (Array.isArray(v) ? v : []).map((x) => String(x).trim()).filter(Boolean);

export function parseInput(raw = {}, now = Date.now()) {
    const input = raw ?? {};
    const states = list(input.states).map((s) => s.toUpperCase());
    const badState = states.find((s) => !SOURCES[s]);
    if (badState) throw new Error(`Unsupported state "${badState}". Supported: ${Object.keys(SOURCES).join(', ')}.`);
    const trades = list(input.trades);
    const badTrade = trades.find((t) => !TRADES.includes(t));
    if (badTrade) throw new Error(`Unknown trade "${badTrade}". Supported: ${TRADES.join(', ')}.`);
    const int = (name, def, min, max) => {
        const v = input[name] ?? def;
        if (!Number.isInteger(v) || v < min || v > max) throw new Error(`"${name}" must be a whole number from ${min} to ${max}.`);
        return v;
    };
    const formedWithinDays = int('formedWithinDays', 30, 1, 365);
    return {
        states: states.length ? [...new Set(states)] : Object.keys(SOURCES),
        trades,
        includeLowConfidenceTrades: input.includeLowConfidenceTrades ?? false,
        entityTypes: list(input.entityTypes),
        nameKeywords: list(input.nameKeywords).map((k) => k.toLowerCase()),
        cities: list(input.cities).map((c) => c.toLowerCase()),
        zipPrefixes: list(input.zipPrefixes),
        excludeSharedAddresses: input.excludeSharedAddresses ?? true,
        sharedAddressThreshold: int('sharedAddressThreshold', 10, 2, 1000),
        requireEmail: input.requireEmail ?? false,
        onlyNew: input.onlyNew ?? false,
        maxLeads: int('maxLeads', 100, 1, 100_000),
        since: iso(now - formedWithinDays * DAY),
        // States accept filings with a future effective date; those businesses do not exist yet.
        until: iso(now + DAY),
    };
}

/** Buildings many new companies registered at: agent services, virtual offices, mail drops. */
export async function sharedBuildings(state, now, opts) {
    const s = SOURCES[state];
    const where = [`${s.date} >= '${iso(now - 60 * DAY)}'`, s.where, s.sharedWhere].filter(Boolean).join(' AND ');
    const rows = await soda(s, {
        select: `upper(${s.street}) as a, count(*) as c`, where, group: 'a', having: 'c >= 2', order: 'c DESC', limit: 10_000,
    }, opts);
    const counts = new Map();
    for (const { a, c } of rows) {
        const key = buildingKey(a);
        if (key) counts.set(key, (counts.get(key) ?? 0) + Number(c));
    }
    return counts;
}

/** Yields normalized entities, newest first. Rows of one entity are adjacent because of the sort order. */
export async function* entities(state, { since, until }, opts) {
    const s = SOURCES[state];
    const where = `${s.date} >= '${since}' AND ${s.date} < '${until}' AND ${s.where}`;
    let group = [];
    for (let offset = 0; ; offset += PAGE) {
        const page = await soda(s, { where, order: `${s.date} DESC, ${s.id}, :id`, limit: PAGE, offset }, opts);
        for (const row of page) {
            if (!row[s.id]) continue;
            if (group.length && group[0][s.id] !== row[s.id]) {
                yield normalize(state, group);
                group = [];
            }
            group.push(row);
        }
        if (page.length < PAGE) break;
    }
    if (group.length) yield normalize(state, group);
}

export function enrich(lead, shared) {
    const fromNaics = tradeFromNaics(lead.naics);
    const trade = fromNaics ?? tradeFromName(lead.name);
    const key = buildingKey(lead.street);
    return {
        ...lead,
        trade,
        tradeSource: trade ? (fromNaics ? 'naics' : 'name') : null,
        tradeConfidence: trade ? (fromNaics ? 'official' : (HIGH_CONFIDENCE.has(trade) ? 'high' : 'low')) : null,
        newCompaniesAtAddress: key ? Math.max(1, shared.get(key) ?? 1) : null,
    };
}

export function matches(lead, q) {
    if (!lead.name) return false;
    if (q.trades.length && !q.trades.includes(lead.trade)) return false;
    if (q.trades.length && !q.includeLowConfidenceTrades && lead.tradeConfidence === 'low') return false;
    if (q.entityTypes.length && !q.entityTypes.includes(lead.entityType)) return false;
    if (q.nameKeywords.length && !q.nameKeywords.some((k) => lead.name.toLowerCase().includes(k))) return false;
    if (q.cities.length && !q.cities.includes((lead.city ?? '').toLowerCase())) return false;
    if (q.zipPrefixes.length && !q.zipPrefixes.some((z) => (lead.zip ?? '').startsWith(z))) return false;
    if (q.requireEmail && !lead.email) return false;
    if (q.excludeSharedAddresses && (lead.newCompaniesAtAddress ?? 0) >= q.sharedAddressThreshold) return false;
    return true;
}

/**
 * Runs the whole query. `push(batch)` returns { accepted, stop }: how many leads were really
 * delivered and whether the user's spending limit was reached.
 */
export async function run(q, { push, onDelivered, seen = new Map(), now = Date.now(), log = console, http = {} }) {
    const summary = { delivered: 0, scanned: 0, skippedSeen: 0, perState: {}, failedStates: {}, stoppedByLimit: false };
    let statesLeft = q.states.length;
    for (const state of q.states) {
        if (summary.stoppedByLimit) break;
        // Share the remaining budget so that the first state cannot use all of it.
        const quota = Math.ceil((q.maxLeads - summary.delivered) / statesLeft--);
        let delivered = 0;
        let batch = [];
        const flush = async () => {
            if (!batch.length) return;
            const { accepted, stop } = await push(batch);
            for (const l of batch.slice(0, accepted)) seen.set(`${state}:${l.entityId}`, l.formedAt);
            await onDelivered?.();
            delivered += accepted;
            summary.delivered += accepted;
            if (stop) summary.stoppedByLimit = true;
            batch = [];
        };
        try {
            if (quota > 0) {
                const shared = await sharedBuildings(state, now, http);
                for await (const entity of entities(state, q, http)) {
                    summary.scanned++;
                    const lead = enrich(entity, shared);
                    if (!matches(lead, q)) continue;
                    if (q.onlyNew && seen.has(`${state}:${lead.entityId}`)) { summary.skippedSeen++; continue; }
                    batch.push(lead);
                    if (delivered + batch.length >= quota) break;
                    if (batch.length >= 100) await flush();
                    if (summary.stoppedByLimit) break;
                }
                await flush();
            }
        } catch (err) {
            // Leads already matched are still good; deliver them, then report the state as failed.
            await flush();
            summary.failedStates[state] = err.message;
            log.warning?.(`${state} failed: ${err.message}`);
        }
        summary.perState[state] = delivered;
    }
    return summary;
}
