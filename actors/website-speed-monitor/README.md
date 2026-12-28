## What does Website Speed Monitor do?

Give it a list of pages and get **one row per page**: Google PageSpeed scores, Core Web Vitals from real visitors, the biggest fixes, and **what got slower since your last run**. It uses Google's official PageSpeed Insights API.

## Who is it for?

- **Agencies:** check every client site each week and see which one got slower.
- **Site owners:** find slow pages and what to fix first.
- **Freelancers:** find businesses whose sites fail Core Web Vitals and offer to help.

## Input example

```json
{
    "urls": ["https://example.com", "https://example.com/pricing"],
    "device": "mobile",
    "trackChanges": true
}
```

To watch your sites, turn on `trackChanges` and create an Apify schedule.

## Output example

```json
{
    "url": "https://example.com/",
    "device": "mobile",
    "performance": 62,
    "passesCoreWebVitals": false,
    "realUsers": { "scope": "page", "lcpMs": 3100, "inpMs": 180, "cls": 0.04 },
    "topFixes": [{ "title": "Reduce unused JavaScript", "savingMs": 900, "detail": "Est savings of 310 KiB" }],
    "previousPerformance": 78,
    "performanceChange": -16,
    "gotSlower": true
}
```

You can download the results as JSON, CSV or Excel.

## What is free

You pay only for a finished audit. Pages that cannot be audited are free. The option `both` means two audits per page.

## Limits you should know

- **Scores move.** The same page can score a few points differently a minute later, so `gotSlower` needs a drop of 10 points or more.
- **Small sites often have no visitor data.** Then `passesCoreWebVitals` is empty. When Google has data only for the whole site, `scope` says `whole_site`.
- **Savings are Google's estimates**, not promises.
- **Public pages only.** Pages behind a login cannot be checked.
- **Shared daily quota.** For very large lists, add your own free Google API key.
