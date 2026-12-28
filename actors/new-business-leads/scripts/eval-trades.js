// Measures name-based trade detection against the NAICS codes Connecticut publishes.
// Usage: node scripts/eval-trades.js [from] [to]
import { soda } from '../src/socrata.js';
import { SOURCES } from '../src/sources.js';
import { TRADES, tradeFromNaics, tradeFromName } from '../src/trades.js';

const [from = '2026-03-01', to = '2026-06-01'] = process.argv.slice(2);
const rows = await soda(SOURCES.CT, {
    select: 'name,naics_code', limit: 50_000,
    where: `date_registration >= '${from}' AND date_registration < '${to}' AND naics_code IS NOT NULL`,
});
const stat = Object.fromEntries(TRADES.map((t) => [t, { truth: 0, guessed: 0, hit: 0 }]));
let n = 0; let labelled = 0; let hits = 0;
for (const r of rows) {
    const truth = tradeFromNaics(/\((\d{6})\)/.exec(r.naics_code)?.[1]);
    if (!truth) continue;
    n++;
    const guess = tradeFromName(r.name);
    if (stat[truth]) stat[truth].truth++;
    if (guess) { labelled++; stat[guess].guessed++; if (guess === truth) { hits++; stat[guess].hit++; } }
}
const pct = (a, b) => (b ? `${Math.round((100 * a) / b)}%` : '-');
console.table(Object.fromEntries(Object.entries(stat).map(([t, s]) => [t, { ...s, precision: pct(s.hit, s.guessed), recall: pct(s.hit, s.truth) }])));
console.log(`companies ${n}; labelled ${pct(labelled, n)}; correct among labelled ${pct(hits, labelled)}`);
