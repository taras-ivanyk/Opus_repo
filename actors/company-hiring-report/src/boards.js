// Public job-board APIs of four hiring systems. Each reader returns null when the board does not
// exist, or { company, boardUrl, total, jobs } with jobs in one shape.
import { getJson } from './http.js';

const ENTITIES = { lt: '<', gt: '>', quot: '"', amp: '&', nbsp: ' ', apos: "'", rsquo: '’', lsquo: '‘', ndash: '–', mdash: '—' };
const decode = (s) => s.replace(/&(#x?[0-9a-f]+|[a-z]+);/gi, (m, e) => {
    if (e[0] !== '#') return ENTITIES[e.toLowerCase()] ?? m;
    const code = /^#x/i.test(e) ? parseInt(e.slice(2), 16) : Number(e.slice(1));
    return code > 0 && code <= 0x10ffff ? String.fromCodePoint(code) : m;
});
/** Greenhouse escapes its HTML once more, so entities are decoded before and after removing tags. */
export const plain = (html) => decode(decode(String(html ?? '')).replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ').trim();

const iso = (v) => {
    const d = new Date(v ?? NaN);
    return Number.isNaN(d.getTime()) ? null : d.toISOString();
};
const enc = encodeURIComponent;
const SR_PAGE = 100;
const SR_MAX = 5000;

export const BOARDS = {
    greenhouse: {
        async read(slug, http) {
            const d = await getJson(`https://boards-api.greenhouse.io/v1/boards/${enc(slug)}/jobs?content=true`, http);
            if (!d?.jobs) return null;
            return {
                company: d.jobs[0]?.company_name ?? null, boardUrl: `https://job-boards.greenhouse.io/${slug}`, total: d.jobs.length,
                jobs: d.jobs.map((j) => ({
                    id: String(j.id), title: j.title, url: j.absolute_url, location: j.location?.name ?? null, publishedAt: iso(j.first_published),
                    remote: /remote/i.test(j.location?.name ?? ''), text: plain(j.content),
                })),
            };
        },
    },
    lever: {
        async read(slug, http) {
            for (const host of ['api.lever.co', 'api.eu.lever.co']) {
                const d = await getJson(`https://${host}/v0/postings/${enc(slug)}?mode=json`, http);
                if (!Array.isArray(d) || !d.length) continue;
                return {
                    company: null, boardUrl: `https://jobs.${host.includes('.eu.') ? 'eu.' : ''}lever.co/${slug}`, total: d.length,
                    jobs: d.map((j) => ({
                        id: String(j.id), title: j.text, url: j.hostedUrl, location: j.categories?.location ?? null, publishedAt: iso(j.createdAt),
                        remote: j.workplaceType === 'remote',
                        text: plain([j.descriptionPlain, ...(j.lists ?? []).map((l) => `${l.text} ${l.content}`), j.additionalPlain].filter(Boolean).join(' ')),
                    })),
                };
            }
            return null;
        },
    },
    ashby: {
        async read(slug, http) {
            const d = await getJson(`https://api.ashbyhq.com/posting-api/job-board/${enc(slug)}`, http);
            if (!d?.jobs) return null;
            const jobs = d.jobs.filter((j) => j.isListed !== false);
            return {
                company: null, boardUrl: `https://jobs.ashbyhq.com/${slug}`, total: jobs.length,
                jobs: jobs.map((j) => ({
                    id: String(j.id), title: j.title, url: j.jobUrl, location: j.location ?? null, publishedAt: iso(j.publishedAt),
                    remote: j.workplaceType ? j.workplaceType === 'Remote' : Boolean(j.isRemote), text: plain(j.descriptionPlain),
                })),
            };
        },
    },
    smartrecruiters: {
        // The list has no descriptions and one more request per job would be slow, so text is null here.
        async read(slug, http) {
            const jobs = new Map();
            let total = 0;
            for (let offset = 0; offset < SR_MAX; offset += SR_PAGE) {
                const d = await getJson(`https://api.smartrecruiters.com/v1/companies/${enc(slug)}/postings?limit=${SR_PAGE}&offset=${offset}`, http);
                if (!d?.content?.length) break;
                total = d.totalFound;
                for (const j of d.content) jobs.set(j.id, j);
                if (offset + SR_PAGE >= total) break;
            }
            // Unknown companies answer 200 with an empty list, the same as a company with no openings.
            if (!jobs.size) return null;
            const list = [...jobs.values()];
            return {
                company: list[0].company?.name ?? null, boardUrl: `https://jobs.smartrecruiters.com/${slug}`, total,
                jobs: list.map((j) => ({
                    id: String(j.id), title: j.name, url: `https://jobs.smartrecruiters.com/${j.company?.identifier ?? slug}/${j.id}`,
                    location: j.location?.fullLocation ?? j.location?.city ?? null, publishedAt: iso(j.releasedDate),
                    remote: Boolean(j.location?.remote), text: null,
                })),
            };
        },
    },
};

const URLS = [
    ['greenhouse', /(?:boards|job-boards)(?:\.eu)?\.greenhouse\.io\/(?:embed\/job_board\?(?:.*&)?for=)?([\w.-]+)/i],
    ['greenhouse', /boards-api\.greenhouse\.io\/v1\/boards\/([\w.-]+)/i],
    ['lever', /(?:jobs|api)\.(?:eu\.)?lever\.co\/(?:v0\/postings\/)?([\w.-]+)/i],
    ['ashby', /(?:jobs\.ashbyhq\.com|api\.ashbyhq\.com\/posting-api\/job-board)\/([^/?#]+)/i],
    ['smartrecruiters', /(?:jobs|careers)\.smartrecruiters\.com\/([\w.-]+)/i],
];

/** Turns "Acme Inc", "acme.io" or a job-board link into what to look up. */
export function parseCompany(raw) {
    const input = String(raw).trim();
    for (const [ats, re] of URLS) {
        const m = re.exec(input);
        if (m) return { input, kind: 'url', ats, slugs: [decodeURIComponent(m[1])], domain: null };
    }
    const host = input.toLowerCase().replace(/^https?:\/\//, '').replace(/^www\./, '').split(/[/?#]/)[0];
    if (/^[a-z0-9-]+(\.[a-z0-9-]+)+$/.test(host) && !/\s/.test(input)) {
        const parts = host.split('.');
        const suffix = /^(co|com|org|net|gov|ac)$/.test(parts.at(-2)) && parts.at(-1).length === 2 ? 2 : 1;
        const domain = parts.slice(-(suffix + 1)).join('.');
        const label = domain.split('.')[0];
        return { input, kind: 'domain', ats: null, slugs: [...new Set([label, label.replace(/-/g, ''), domain.replace(/\./g, '')])], domain };
    }
    const words = input.toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '').replace(/&/g, ' and ')
        .replace(/[^a-z0-9 -]/g, '').replace(/\b(inc|llc|ltd|corp|gmbh|plc)\b/g, ' ').split(/[\s]+/).filter(Boolean);
    return { input, kind: 'name', ats: null, slugs: [...new Set([words.join(''), words.join('-')])].filter(Boolean), domain: null };
}

/** Finds the company's board. With several matches (a leftover board after a migration) the largest wins. */
export async function findBoard(q, http) {
    const errors = [];
    for (const slug of q.slugs) {
        const found = (await Promise.all((q.ats ? [q.ats] : Object.keys(BOARDS)).map(async (ats) => {
            try {
                const b = await BOARDS[ats].read(slug, http);
                return b && (b.jobs.length || q.ats) ? { ats, slug, ...b } : null;
            } catch (err) {
                errors.push(err.message);
                return null;
            }
        }))).filter(Boolean).sort((a, b) => b.total - a.total);
        if (found.length) return { board: found[0], errors };
    }
    return { board: null, errors };
}
