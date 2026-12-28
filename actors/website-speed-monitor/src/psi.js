const API = 'https://pagespeedonline.googleapis.com/pagespeedonline/v5/runPagespeed';
const sleep = (ms) => new Promise((r) => { setTimeout(r, ms); });

/** The key or quota is the problem, not the page, so trying more pages is pointless. */
export class KeyError extends Error {}

export async function audit(url, device, { apiKey, fetchImpl = fetch, retries = 2, baseDelayMs = 3000 } = {}) {
    const u = new URL(API);
    u.searchParams.set('url', url);
    u.searchParams.set('strategy', device);
    for (const c of ['performance', 'accessibility', 'best-practices', 'seo']) u.searchParams.append('category', c);
    let lastError;
    for (let attempt = 0; attempt <= retries; attempt++) {
        if (attempt) await sleep(baseDelayMs * 2 ** (attempt - 1));
        let res;
        let body;
        try {
            // The key goes in a header, so it never appears in a URL or an error message.
            res = await fetchImpl(u, { signal: AbortSignal.timeout(120_000), headers: { 'x-goog-api-key': apiKey } });
            body = await res.json();
        } catch (err) {
            lastError = new Error(`Google PageSpeed did not answer: ${err.message}`);
            continue;
        }
        if (res.ok) return body;
        const message = String(body?.error?.message ?? `HTTP ${res.status}`).slice(0, 300);
        const reasons = JSON.stringify(body?.error ?? {});
        if (/API_KEY_INVALID|SERVICE_DISABLED|API_KEY_SERVICE_BLOCKED/.test(reasons) || res.status === 401 || res.status === 403) throw new KeyError(message);
        if (res.status === 429 && /per day/i.test(message)) throw new KeyError('The daily Google PageSpeed quota is used up. Try again tomorrow or use your own API key.');
        lastError = new Error(message);
        if (res.status !== 429 && res.status < 500) break;
    }
    throw lastError;
}

const round = (n, d = 0) => (Number.isFinite(n) ? Number(n.toFixed(d)) : null);

/** Google's published "good" limits, at the 75th percentile of real visits. */
export const GOOD = { lcpMs: 2500, inpMs: 200, cls: 0.1 };

function realUsers(exp, scope) {
    const m = exp?.metrics;
    if (!m) return null;
    const cls = m.CUMULATIVE_LAYOUT_SHIFT_SCORE?.percentile;
    const r = {
        scope,
        lcpMs: m.LARGEST_CONTENTFUL_PAINT_MS?.percentile ?? null,
        inpMs: m.INTERACTION_TO_NEXT_PAINT?.percentile ?? null,
        cls: cls === undefined ? null : cls / 100,
    };
    return r.lcpMs === null && r.inpMs === null && r.cls === null ? null : r;
}

export function toRow(body) {
    const lh = body.lighthouseResult;
    const score = (k) => round(lh?.categories?.[k]?.score === null ? NaN : lh?.categories?.[k]?.score * 100);
    if (lh?.runtimeError?.code && lh.runtimeError.code !== 'NO_ERROR') throw new Error(lh.runtimeError.message ?? lh.runtimeError.code);
    if (score('performance') === null) throw new Error('Google returned no performance score for this page');
    const a = lh.audits ?? {};
    const page = body.loadingExperience?.origin_fallback ? null : realUsers(body.loadingExperience, 'page');
    const users = page ?? realUsers(body.originLoadingExperience ?? body.loadingExperience, 'whole_site');
    const known = users && users.lcpMs !== null && users.cls !== null;
    const topFixes = Object.values(a)
        .map((x) => {
            const s = x.metricSavings ?? {};
            return { title: x.title, savingMs: round(Math.max(x.details?.overallSavingsMs ?? 0, s.LCP ?? 0, s.FCP ?? 0, s.INP ?? 0, s.TBT ?? 0)), detail: x.displayValue ?? null, score: x.score };
        })
        .filter((x) => x.savingMs > 0 && x.score !== 1)
        .sort((x, y) => y.savingMs - x.savingMs).slice(0, 5)
        .map(({ score: _, ...x }) => x);
    return {
        finalUrl: lh.finalDisplayedUrl ?? lh.finalUrl ?? body.id ?? null,
        performance: score('performance'), accessibility: score('accessibility'), bestPractices: score('best-practices'), seo: score('seo'),
        passesCoreWebVitals: known ? users.lcpMs <= GOOD.lcpMs && users.cls <= GOOD.cls && (users.inpMs === null || users.inpMs <= GOOD.inpMs) : null,
        realUsers: users,
        labLcpMs: round(a['largest-contentful-paint']?.numericValue), labCls: round(a['cumulative-layout-shift']?.numericValue, 3),
        labTbtMs: round(a['total-blocking-time']?.numericValue), serverResponseMs: round(a['server-response-time']?.numericValue ?? a['document-latency-insight']?.details?.debugData?.serverResponseTime),
        pageKb: round((a['total-byte-weight']?.numericValue ?? NaN) / 1024),
        topFixes,
    };
}
