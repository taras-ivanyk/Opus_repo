## What does Company Hiring Report do?

Give it a list of companies and get **one row per company**: how many jobs are open, which departments are growing, which tools their job posts name, and what changed since your last run. It reads public job boards on **Greenhouse, Lever, Ashby and SmartRecruiters**.

Most job scrapers return thousands of job rows that you still have to count. This one returns the answer.

## Why use it?

- **Sales:** find companies that are growing the team you sell to, or that name your competitor's product in a job post.
- **Recruiting:** see which companies opened many roles this month.
- **Research:** follow a list of companies every week and see opened and closed jobs.

## What you get for each company

| Field | Meaning |
|---|---|
| `openJobs`, `postedLast7Days`, `postedLast30Days` | How much they hire, and how recently |
| `jobsByFunction`, `postedLast30DaysByFunction` | Sales, engineering, finance and other departments |
| `tools` | Tools named in job posts, how many posts name each one, and a quote with a link |
| `openedSinceLastRun`, `closedSinceLastRun` | Changes, when `trackChanges` is on |
| `match` | How sure we are that the board belongs to this company |

## Input example

```json
{
    "companies": ["stripe.com", "notion.so", "https://jobs.lever.co/palantir"],
    "trackChanges": true,
    "maxJobsListed": 5
}
```

Websites work better than names, because the Actor can then check that the job board mentions that website.

## Output example

```json
{
    "input": "example.com",
    "status": "found",
    "match": "confirmed",
    "ats": "greenhouse",
    "openJobs": 120,
    "postedLast30Days": 31,
    "jobsByFunction": { "sales": 40, "engineering": 35, "finance": 6 },
    "tools": [
        { "name": "Salesforce", "jobs": 12, "jobTitle": "Account Executive", "quote": "experience with Salesforce and Gong" }
    ],
    "openedSinceLastRun": 5,
    "closedSinceLastRun": 2
}
```

You can download the results as JSON, CSV or Excel.

## What is free

You pay only for a delivered report. Rows with the status `not_found` or `error`, companies removed by your tool filter, and `unverified` matches are free.

## Limits you should know

- **Not every company is covered.** Large employers often use Workday or their own careers site, which this Actor does not read. In our test of 55 well-known, mostly tech companies, 42 had open jobs on a supported system. Expect less for other industries.
- **Named does not mean used.** A job post can say "Salesforce or similar", or name a customer. Read the quote before you act on it.
- **SmartRecruiters** companies have no `tools`, because its job list does not include the job text.
- **Departments are judged from the English job title.** Many titles in other languages end up in `other`.
- **A match by company name can be a namesake.** Those rows say `"match": "name"`.
