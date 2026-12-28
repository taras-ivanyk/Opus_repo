## What does New US Business Leads by Trade do?

Get companies that registered in the last days in **Colorado, Connecticut, New York, Oregon and Texas**, straight from the states' official open data. Pick the trades you sell to, and skip the shell companies that registered at a mail drop.

## Why use it

- **Filter by trade.** Construction, cleaning, landscaping, trucking, restaurants, beauty and more. Every lead says how the trade was found and how far to trust it.
- **Skip mass-registration addresses.** In one recent month 7% to 22% of new companies, depending on the state, registered at a building shared with ten or more other new companies. They are left out by default, and you can turn that off.
- **Pay once per company.** Turn on `onlyNew` in a scheduled run and you only get, and pay for, leads that were not delivered before.
- **Check any row.** `sourceUrl` opens the official record.

## Input example

```json
{
    "states": ["CO", "CT"],
    "trades": ["construction", "cleaning"],
    "formedWithinDays": 7,
    "onlyNew": true,
    "maxLeads": 200
}
```

## Output example

```json
{
    "state": "CT",
    "entityId": "3572146",
    "name": "Example Electric LLC",
    "trade": "construction",
    "tradeSource": "naics",
    "tradeConfidence": "official",
    "naics": "238210",
    "entityType": "llc",
    "formedAt": "2026-12-27",
    "street": "1 Example Rd",
    "city": "Stafford Springs",
    "zip": "06076",
    "addressType": "principal",
    "email": "owner@example.com",
    "newCompaniesAtAddress": 1,
    "sourceUrl": "https://data.ct.gov/resource/n7gp-d28j.json?accountnumber=3572146"
}
```

## What each state publishes

| State | Address | Email | Trade | Freshness (checked 28 Dec 2026) |
|---|---|---|---|---|
| Colorado | principal | no | from the name | same day |
| Connecticut | principal | almost always | official NAICS code | 1 day |
| New York | where legal papers are served, often not the shop itself | no | from the name | 1 day |
| Oregon | principal | no | from the name | about 6 days |
| Texas | taxpayer mailing address | no | from the name | most filings appear after about 11 days |

No state publishes phone numbers here. For Oregon and Texas use a window of 30 days, and `onlyNew` to avoid repeats.

## How reliable is the trade?

A name such as "Blue Ridge LLC" says nothing about the trade, so outside Connecticut about two thirds of companies have no trade and are left out when you filter by trade.

We compared name guesses with official codes for 17,100 Connecticut companies registered in March to May 2026. A guess was right for:

| Trade | Right | Trade | Right |
|---|---|---|---|
| Construction | 91% | Beauty | 79% |
| Legal and accounting | 88% | Real estate | 76% |
| Landscaping | 84% | Trucking and logistics | 75% |
| Retail | 83% | Finance and insurance | 75% |
| Food service | 82% | Auto services | 74% |
| Cleaning | 80% | All others | 14% to 67% |

The last group is marked `low` confidence and left out of trade filters unless you turn on `includeLowConfidenceTrades`.

## Using the data responsibly

These are public records, but some contain names, home addresses and emails of small business owners. Follow the laws that apply to your outreach, such as CAN-SPAM, and honor opt-out requests. This Actor is not affiliated with any state government.
