const sleep = (ms) => new Promise((r) => { setTimeout(r, ms); });

/** GET one page from a Socrata (SODA) dataset with retries on throttling, server and network errors. */
export async function soda({ host, dataset }, params, { fetchImpl = fetch, retries = 4, baseDelayMs = 1000 } = {}) {
    const url = new URL(`https://${host}/resource/${dataset}.json`);
    for (const [k, v] of Object.entries(params)) url.searchParams.set(`$${k}`, String(v));
    let lastError;
    for (let attempt = 0; attempt <= retries; attempt++) {
        if (attempt) await sleep(baseDelayMs * 2 ** (attempt - 1));
        let res;
        try {
            res = await fetchImpl(url, { signal: AbortSignal.timeout(60_000), headers: { accept: 'application/json' } });
            if (res.ok) {
                const body = await res.json();
                if (!Array.isArray(body)) throw new Error('unexpected response shape');
                return body;
            }
        } catch (err) {
            lastError = new Error(`${host}: ${err.message}`);
            continue;
        }
        const text = (await res.text()).slice(0, 200);
        lastError = new Error(`${host}: HTTP ${res.status} ${text}`);
        // A 4xx other than throttling means the query or schema is wrong; retrying will not help.
        if (res.status !== 429 && res.status !== 408 && res.status < 500) break;
    }
    throw lastError;
}
