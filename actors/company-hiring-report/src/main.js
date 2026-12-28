import { Actor, log } from 'apify';

import { parseInput, run } from './pipeline.js';

const EVENT = 'company-report';

await Actor.init();

let q;
try {
    q = parseInput(await Actor.getInput());
} catch (err) {
    await Actor.fail(`Invalid input: ${err.message}`);
}

const store = q.trackChanges ? await Actor.openKeyValueStore('company-hiring-report-snapshots') : null;
const { isPayPerEvent } = Actor.getChargingManager().getPricingInfo();

const summary = await run(q, {
    log,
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
if (summary.errors && summary.errors === summary.companies) await Actor.fail('Every lookup failed. Nothing was charged.');
await Actor.exit(`${summary.reports} reports, ${summary.notFound} not found, ${summary.unverified} unverified${summary.errors ? `, ${summary.errors} failed` : ''}${summary.stoppedByLimit ? '; stopped at your spending limit' : ''}`);
