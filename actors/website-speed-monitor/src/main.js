import { Actor, log } from 'apify';

import { parseInput, run } from './pipeline.js';

const EVENT = 'page-audit';

await Actor.init();

const input = await Actor.getInput();
let q;
try {
    q = parseInput(input);
} catch (err) {
    await Actor.fail(`Invalid input: ${err.message}`);
}
const apiKey = String(input?.googleApiKey ?? '').trim() || process.env.PAGESPEED_API_KEY;
if (!apiKey) await Actor.fail('No Google PageSpeed API key is available. Add your own free key in the input.');

const store = q.trackChanges ? await Actor.openKeyValueStore('website-speed-monitor-snapshots') : null;
const { isPayPerEvent } = Actor.getChargingManager().getPricingInfo();

const summary = await run(q, {
    log,
    http: { apiKey },
    snapshots: store && { get: (k) => store.getValue(k), set: (k, v) => store.setValue(k, v) },
    deliver: async (row, paid) => {
        if (!paid || !isPayPerEvent) {
            await Actor.pushData(row);
            return { accepted: 1, stop: false };
        }
        const res = await Actor.pushData(row, EVENT);
        return { accepted: res.chargedCount, stop: res.eventChargeLimitReached || !res.chargedCount };
    },
});

await Actor.setValue('SUMMARY', summary);
log.info('Finished', summary);
if (summary.keyProblem) await Actor.fail(`Stopped after ${summary.audited} audits. Google refused the request: ${summary.keyProblem}`);
if (!summary.audited && summary.failed) await Actor.fail('No page could be audited. Nothing was charged.');
await Actor.exit(`${summary.audited} audits, ${summary.failed} failed${q.trackChanges ? `, ${summary.gotSlower} got slower` : ''}${summary.stoppedByLimit ? '; stopped at your spending limit' : ''}`);
