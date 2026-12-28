import { createHash } from 'node:crypto';

import { Actor, log } from 'apify';

import { parseInput, run } from './pipeline.js';

const STORE = 'new-business-leads-seen';
const EVENT = 'lead';

await Actor.init();

let q;
try {
    q = parseInput(await Actor.getInput());
} catch (err) {
    await Actor.fail(`Invalid input: ${err.message}`);
}

// Each distinct filter set keeps its own memory, so two schedules do not hide leads from each other.
const { since, until, maxLeads, states, ...filters } = q;
const key = `seen-${createHash('sha256').update(JSON.stringify(filters)).digest('hex').slice(0, 24)}`;
const store = q.onlyNew ? await Actor.openKeyValueStore(STORE) : null;
const saved = (await store?.getValue(key)) ?? {};
const seen = new Map(Object.entries(saved));
const oldest = new Date(Date.now() - 400 * 86_400_000).toISOString().slice(0, 10);
for (const [id, formedAt] of seen) if (formedAt < oldest) seen.delete(id);
const persist = async () => {
    if (store) await store.setValue(key, Object.fromEntries(seen));
};

const { isPayPerEvent } = Actor.getChargingManager().getPricingInfo();
const push = async (batch) => {
    const res = await Actor.pushData(batch, EVENT);
    const accepted = isPayPerEvent ? res.chargedCount : batch.length;
    return { accepted, stop: isPayPerEvent && (res.eventChargeLimitReached || accepted < batch.length) };
};

const summary = await run(q, {
    seen,
    log,
    push: async (batch) => {
        await Actor.setStatusMessage(`Delivering ${batch[0].state} leads`);
        return push(batch);
    },
    // Saved after every batch: an aborted run must not make the user pay for the same lead twice.
    onDelivered: persist,
});

await Actor.setValue('SUMMARY', summary);
log.info('Finished', summary);

const failed = Object.keys(summary.failedStates);
if (failed.length === q.states.length) {
    await Actor.fail(`Every selected state source failed: ${failed.join(', ')}. Nothing was charged for them.`);
}
await Actor.exit([
    `${summary.delivered} leads`,
    failed.length ? `failed sources: ${failed.join(', ')}` : '',
    summary.stoppedByLimit ? 'stopped at your spending limit' : '',
].filter(Boolean).join('; '));
