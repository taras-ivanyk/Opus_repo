const sleep = (ms) => new Promise((r) => { setTimeout(r, ms); });

/** GET JSON. Returns null for 404 (no such board); retries throttling, server and network errors. */
export async function getJson(url, { fetchImpl = fetch, retries = 3, baseDelayMs = 1000 } = {}) {
    let lastError;
    for (let attempt = 0; attempt <= retries; attempt++) {
        if (attempt) await sleep(baseDelayMs * 2 ** (attempt - 1));
        let res;
        try {
            res = await fetchImpl(new URL(url), { signal: AbortSignal.timeout(60_000), headers: { accept: 'application/json' } });
            if (res.ok) return await res.json();
        } catch (err) {
            lastError = new Error(`${new URL(url).host}: ${err.message}`);
            continue;
        }
        await res.body?.cancel();
        if (res.status === 404) return null;
        lastError = new Error(`${new URL(url).host}: HTTP ${res.status}`);
        if (res.status !== 429 && res.status !== 408 && res.status < 500) break;
    }
    throw lastError;
}
