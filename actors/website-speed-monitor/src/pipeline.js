import { createHash } from 'node:crypto';

import { audit, KeyError, toRow } from './psi.js';

export function parseUrl(raw) {
    const s = String(raw ?? '').trim();
    let u;
    try { u = new URL(/^[a-z][a-z\d+.-]*:\/\//i.test(s) ? s : `https://${s}`); } catch { return null; }
    if (!/^https?:$/.test(u.protocol) || !u.hostname.includes('.') || u.username) return null;
    u.hash = '';
    return u.href;
}

export function parseInput(input) {
    const i = input ?? {};
    const urls = [];
    const invalid = [];
    for (const raw of Array.isArray(i.urls) ? i.urls : []) {
        if (!String(raw ?? '').trim()) continue;
        const u = parseUrl(raw);
        if (!u) invalid.push(String(raw));
        else if (!urls.includes(u)) urls.push(u);
    }
    if (!urls.length && !invalid.length) throw new Error('Add at least one page address.');
    const device = i.device ?? 'mobile';
    if (!['mobile', 'desktop', 'both'].includes(device)) throw new Error('device must be mobile, desktop or both.');
    return { urls, invalid, devices: device === 'both' ? ['mobile', 'desktop'] : [device], trackChanges: i.trackChanges === true };
}

const EMPTY = {
    url: null, device: null, status: null, finalUrl: null, performance: null, accessibility: null, bestPractices: null, seo: null,
    passesCoreWebVitals: null, realUsers: null, labLcpMs: null, labCls: null, labTbtMs: null, serverResponseMs: null, pageKb: null, topFixes: [],
    previousRunAt: null, previousPerformance: null, performanceChange: null, gotSlower: null, checkedAt: null, message: null,
};
/** Lighthouse scores move by a few points between identical runs, so smaller drops are not called slower. */
export const REAL_DROP = 10;
const keyOf = (url, device) => `page-${createHash('sha256').update(`${device} ${url}`).digest('hex').slice(0, 32)}`;

/** deliver(row, paid) returns { accepted, stop }. */
export async function run(q, { deliver, snapshots, http, log = {}, now = () => new Date().toISOString(), concurrency = 8 }) {
    const summary = { pages: 0, audited: 0, failed: 0, passed: 0, notPassed: 0, gotSlower: 0, stoppedByLimit: false, keyProblem: null };
    for (const url of q.invalid) {
        summary.pages++; summary.failed++;
        await deliver({ ...EMPTY, url, status: 'error', checkedAt: now(), message: 'This is not a public web address.' }, false);
    }
    const queue = q.urls.flatMap((url) => q.devices.map((device) => ({ url, device })));
    const worker = async () => {
        while (queue.length && !summary.stoppedByLimit && !summary.keyProblem) {
            const { url, device } = queue.shift();
            const base = { ...EMPTY, url, device };
            let row;
            try {
                row = { ...base, status: 'ok', ...toRow(await audit(url, device, http)), checkedAt: now() };
            } catch (err) {
                if (err instanceof KeyError) { summary.keyProblem ??= err.message; return; }
                summary.pages++; summary.failed++;
                log.warning?.(`${url} (${device}): ${err.message}`);
                await deliver({ ...base, status: 'error', checkedAt: now(), message: err.message }, false);
                continue;
            }
            const key = keyOf(url, device);
            const old = await snapshots?.get(key);
            if (old) {
                const d = row.performance - old.performance;
                Object.assign(row, { previousRunAt: old.at, previousPerformance: old.performance, performanceChange: d, gotSlower: d <= -REAL_DROP });
            }
            if (summary.stoppedByLimit) return;
            const { accepted, stop } = await deliver(row, true);
            if (accepted) {
                summary.pages++; summary.audited++;
                if (row.passesCoreWebVitals === true) summary.passed++;
                if (row.passesCoreWebVitals === false) summary.notPassed++;
                if (row.gotSlower) summary.gotSlower++;
                await snapshots?.set(key, { at: row.checkedAt, performance: row.performance });
            }
            if (stop) summary.stoppedByLimit = true;
        }
    };
    await Promise.all(Array.from({ length: concurrency }, worker));
    return summary;
}
