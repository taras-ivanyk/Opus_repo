// Order matters: the first matching function wins.
const FUNCTIONS = [
    ['internship', /\b(intern|internship|working student|apprentice)\b/i],
    ['sales', /\b(sales|account (?:executive|manager|director)|business development|partnerships?|[bs]dr|solutions? (?:engineer|architect|consultant)|gtm|go[- ]to[- ]market|revenue)\b/i],
    ['customer_success', /\b(customer (?:success|support|experience|service)|support (?:engineer|specialist|agent)|technical support|implementation|onboarding)\b/i],
    ['security', /\b(security|infosec|threat|penetration)\b/i],
    ['data_ai', /\b(data|machine learning|ml|ai|analytics|research (?:engineer|scientist)|scientist)\b/i],
    ['engineering', /\b(engineer|engineering|developer|sre|devops|architect|software|frontend|backend|full[- ]?stack|qa|firmware)\b/i],
    ['design', /\b(design|designer|ux|ui)\b/i],
    ['product', /\b(product (?:manager|management|owner|lead|operations)|head of product|product)\b/i],
    ['marketing', /\b(marketing|content|brand|seo|communications|growth|events?|pr|social media|copywriter)\b/i],
    ['people', /\b(recruit\w*|talent|people|human resources|hr|hrbp|compensation)\b/i],
    ['finance', /\b(financ\w+|account(?:ant|ing)|tax|treasury|payroll|controller|fp&a|audit\w*)\b/i],
    ['legal', /\b(legal|counsel|attorney|compliance|privacy|policy|risk)\b/i],
    ['operations', /\b(operations|supply chain|logistics|warehouse|procurement|facilities|office|program manager|project manager|assistant|manufacturing|production)\b/i],
];
export const functionOf = (title) => FUNCTIONS.find(([, re]) => re.test(title ?? ''))?.[0] ?? 'other';

// Plain names match as whole words with exact letter case. Names that are also common words
// carry their own pattern that needs a second clue, because a wrong tool is worse than a missed one.
const PLAIN = [
    'Salesforce', 'HubSpot', 'Marketo', 'Zendesk', 'Intercom', 'Freshdesk', 'Outreach.io', 'Salesloft', 'Gong', 'Apollo.io', 'ZoomInfo', 'Clay.com', 'Gainsight', 'Pardot', 'Klaviyo', 'Braze', 'Iterable',
    'NetSuite', 'Workday', 'QuickBooks', 'Xero', 'Coupa', 'Anaplan', 'BlackLine', 'Rippling', 'BambooHR',
    'Snowflake', 'Databricks', 'BigQuery', 'Redshift', 'Airflow', 'Fivetran', 'Airbyte', 'Looker', 'Tableau', 'Power BI', 'Kafka', 'ClickHouse', 'Hadoop', 'Mixpanel', 'Amplitude',
    'AWS', 'Azure', 'GCP', 'Kubernetes', 'Terraform', 'Docker', 'Ansible', 'Jenkins', 'GitHub Actions', 'GitLab', 'ArgoCD', 'CircleCI', 'Cloudflare', 'Vercel',
    'Datadog', 'Grafana', 'Prometheus', 'Splunk', 'New Relic', 'PagerDuty', 'CrowdStrike', 'Okta', 'Wiz', 'SailPoint',
    'MySQL', 'MongoDB', 'Redis', 'DynamoDB', 'Cassandra', 'CockroachDB', 'GraphQL',
    'Python', 'TypeScript', 'JavaScript', 'Kotlin', 'Scala', 'Java', 'PHP', 'C++', 'C#', '.NET', 'Node.js', 'React Native', 'Next.js', 'Vue.js', 'Angular', 'Django', 'Ruby on Rails',
    'PyTorch', 'TensorFlow', 'LangChain', 'OpenAI', 'Jira', 'Confluence', 'Asana', 'Airtable', 'Figma', 'ServiceNow', 'SharePoint', 'Zapier', 'Shopify', 'Magento', 'Twilio', 'Stripe',
];
const SPECIAL = [
    ['PostgreSQL', /\bPostgres(?:QL)?\b/i], ['Elasticsearch', /\bElastic ?search\b/i], ['dbt', /\bdbt\b/], ['SAP', /\bSAP(?: |\/)(?:S\/4|ERP|HANA|FICO|Ariba|SuccessFactors|BW|Concur|MM|SD)|\b(?:experience (?:with|in)|using|in) SAP\b/],
    ['React', /\bReact(?:\.?js)?\b(?! Native| to\b| quickly)/], ['Oracle', /\bOracle (?:Cloud|ERP|Fusion|Database|DB|EBS|Financials|NetSuite)\b/],
    ['Spark', /\b(?:Apache Spark|PySpark|Spark(?:\/| SQL| Streaming))|\bSpark(?=,)/], ['Segment', /\bSegment\.(?:io|com)\b|\bTwilio Segment\b/],
    ['Rust', /\bRust\b(?! Belt)/], ['Go', /\bGolang\b|\bGo(?=[,/)] ?(?:\w+[,/) ])*(?:Rust|Python|Java|C\+\+|Ruby|TypeScript|Kotlin))|\b(?:Rust|Python|Java|C\+\+|Ruby|TypeScript|Kotlin)[,/] ?(?:or |and )?Go\b(?!-| to)/],
];
const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const TOOL_RES = [...PLAIN.map((n) => [n, new RegExp(`(?<![\\w.])${esc(n)}(?![\\w+#])`)]), ...SPECIAL];
export const TOOLS = TOOL_RES.map(([n]) => n);

const key = (s) => String(s ?? '').toLowerCase().replace(/\.(?:io|com|js)$/, '').replace(/[^a-z0-9]/g, '');

/** Tools named in job descriptions, with one quote each. The company's own product is left out. */
export function toolsIn(jobs, ownNames = []) {
    const own = new Set(ownNames.map(key).filter(Boolean));
    const out = [];
    for (const [name, re] of TOOL_RES) {
        if (own.has(key(name))) continue;
        let count = 0; let first = null;
        for (const j of jobs) {
            const m = j.text ? re.exec(j.text) : null;
            if (!m) continue;
            count++;
            first ??= { jobTitle: j.title, jobUrl: j.url, quote: j.text.slice(Math.max(0, m.index - 60), m.index + m[0].length + 60).trim() };
        }
        if (count) out.push({ name, jobs: count, ...first });
    }
    return out.sort((a, b) => b.jobs - a.jobs || a.name.localeCompare(b.name));
}

const tally = (values) => {
    const m = {};
    for (const v of values) if (v) m[v] = (m[v] ?? 0) + 1;
    return Object.entries(m).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
};
const brief = (j) => ({ title: j.title, location: j.location, url: j.url, publishedAt: j.publishedAt });

/** How sure we are that the board belongs to the requested company. */
export function matchQuality(q, board) {
    if (q.kind === 'url') return 'exact';
    if (q.kind === 'name') return 'name';
    const re = new RegExp(`(?<![\\w-])${esc(q.domain)}(?![\\w-]|\\.\\w)`, 'i');
    return board.jobs.some((j) => re.test(j.url ?? '') || re.test(j.text ?? '')) ? 'confirmed' : 'unverified';
}

export function report(q, board, { now = Date.now(), previous = null, maxJobsListed = 10 } = {}) {
    const { jobs } = board;
    const within = (days) => jobs.filter((j) => j.publishedAt && now - Date.parse(j.publishedAt) <= days * 86_400_000);
    const newest = [...jobs].sort((a, b) => String(b.publishedAt ?? '').localeCompare(String(a.publishedAt ?? '')));
    const recent = within(30);
    const hasText = jobs.some((j) => j.text);
    const ids = new Set(jobs.map((j) => j.id));
    // A board that was only read in part cannot tell a closed job from an unread one.
    const complete = jobs.length >= board.total;
    const opened = previous ? jobs.filter((j) => !(j.id in previous.jobs)) : null;
    const closed = previous && complete ? Object.entries(previous.jobs).filter(([id]) => !ids.has(id)).map(([, title]) => title) : null;
    return {
        input: q.input, status: 'found', match: matchQuality(q, board), company: board.company ?? null, ats: board.ats, boardUrl: board.boardUrl,
        openJobs: board.total, postedLast7Days: within(7).length, postedLast30Days: recent.length, remoteJobs: jobs.filter((j) => j.remote).length,
        jobsByFunction: Object.fromEntries(tally(jobs.map((j) => functionOf(j.title)))),
        postedLast30DaysByFunction: Object.fromEntries(tally(recent.map((j) => functionOf(j.title)))),
        topLocations: tally(jobs.map((j) => j.location)).slice(0, 5).map(([location, count]) => ({ location, jobs: count })),
        tools: hasText ? toolsIn(jobs, [q.domain?.split('.')[0], q.kind === 'name' ? q.input : null, board.slug, board.company]) : null,
        newestJobs: newest.slice(0, maxJobsListed).map(brief),
        previousRunAt: previous?.at ?? null, openedSinceLastRun: opened?.length ?? null, closedSinceLastRun: closed?.length ?? null,
        openedJobs: opened?.slice(0, maxJobsListed).map(brief) ?? null, closedJobTitles: closed?.slice(0, maxJobsListed) ?? null,
        checkedAt: new Date(now).toISOString(), message: null,
    };
}
