# Research Sources Reference Guide

A curated reference of public data sources used to build verified utility executive contact databases — organized by utility type, reliability tier, and access method.

---

## By Utility Type

### Electric Cooperatives

| Source | What You Find | Access |
|--------|--------------|--------|
| Utility website `/about/leadership` | GM, VP names, sometimes emails | Free, direct |
| Tennessee Magazine PDFs | Full staff mastheads monthly | `cemc.org/wp-content/uploads/` style paths |
| Carolina Country | NC cooperative staff news | carolinacountry.com |
| NRECA careers.electric.coop | HR/IT contacts named in job postings | Free, public |
| State co-op association annual meeting minutes | Board election results, new officers | Free, public |
| Local newspaper photo captions | Named staff at community events | Free, news search |
| NRECA Power Moves newsletter | Executive moves, new hires | nreca.coop |
| Electric Co-op Today | Industry news with named executives | Free |

### Investor-Owned Utilities (IOUs)

| Source | What You Find | Access |
|--------|--------------|--------|
| Investor Relations pages | CEO, CFO, EVP names + bios | Free, direct |
| SEC 10-K / DEF 14A proxy filings | Full named executive officer list | EDGAR, free |
| State PUC / PSC regulatory filings | CEO on sworn affidavits | State websites, free |
| FERC eLibrary | CEO/GM names in rate filings | ferc.gov, free |
| Earnings call transcripts | Named executives speaking | Seeking Alpha, free |
| Company press releases | New hires, promotions, appointments | PRNewswire, BusinessWire |

### Municipal Utilities

| Source | What You Find | Access |
|--------|--------------|--------|
| City website utilities department | Director name | Free, direct |
| City council meeting minutes | Named staff presenting to council | Free, municipal websites |
| City budget documents | Named department heads | Free |
| Public records requests (FOIA) | Staff directories | Free, but slow |
| Local newspaper utility coverage | Director quotes | Free, news search |
| American Public Power Association | Executive directory | appa.org, some free |

---

## By Research Goal

### Finding a CEO / General Manager
1. Utility website About/Leadership page
2. Google: `"[utility name]" "general manager" OR "CEO" site:[state].gov OR site:.coop`
3. LinkedIn: search company name, filter C-level
4. Press release: `"[utility name]" "announces" "general manager" OR "CEO"`
5. Local newspaper: named in articles about rate changes, storms, economic development

### Finding IT / Technology Leadership
1. LinkedIn: search company, filter "Information Technology" department
2. NRECA job postings: IT manager named as the contact
3. ZoomInfo: search_contacts with department="Information Technology"
4. Conference speaker lists: DistribuTECH, CS Week, NRECA TechAdvantage

### Finding Customer Operations / Marketing
1. LinkedIn: filter by "Marketing" or "Customer Service" department
2. State co-op association award recipients (named with title + utility)
3. Cooperative newsletters: often profile customer service managers
4. CS Week speaker lists (customer service conference for utilities)

### Verifying a Title Is Current
1. LinkedIn: check "current employer" field
2. Utility website: confirm name appears on current staff page
3. Date-check: find a press release or news article from 2024–2026 naming them
4. State association directory: updated annually

---

## Specialty Sources

### Regulatory Filings (Highest Reliability)
When a CEO's name appears on a sworn affidavit in a rate case filing, that is 100% verified.

**Louisiana PSC:** `lpscpubvalence.lpsc.louisiana.gov`
**Texas PUC:** `interchange.puc.texas.gov`
**FERC eLibrary:** `elibrary.ferc.gov`
**State PUC search:** Google `"[state] public service commission" docket search`

### Cooperative Newsletters
Monthly magazines published by state electric cooperative associations contain staff mastheads with GM name, division managers, and board names.

| State | Publication | URL Pattern |
|-------|------------|-------------|
| Tennessee | Tennessee Magazine | `cemc.org/wp-content/uploads/[year]/[month]/` |
| North Carolina | Carolina Country | `carolinacountry.com` |
| Georgia | Georgia Magazine | State co-op association website |
| Alabama | Alabama Living | Alabama Rural Electric Association |
| Mississippi | Mississippi Living | Mississippi Association of Cooperatives |

### NRECA Job Postings
`careers.electric.coop` — Every job posting names the person to contact for applications. This is a reliable way to find HR Managers, IT Managers, and other mid-level staff.

Search pattern: `site:careers.electric.coop "[utility name]"`

### Conference Speaker Lists
Utility executives frequently speak at industry conferences. Speaker bios include full name, title, and utility.

| Conference | Focus | URL |
|-----------|-------|-----|
| DistribuTECH | Grid technology, IT/OT | distributech.com |
| CS Week | Customer service, billing | csweek.com |
| NRECA TechAdvantage | Cooperative technology | electric.coop |
| UtiliCon | Utility operations | utiliconexpo.com |
| SEEA Annual | Southeastern energy efficiency | seealliance.org |

### Local Press Release Photo Captions
**This is the most underrated source.** When a utility donates to a local school, attends an economic development event, or presents a check to a nonprofit, local newspapers publish photos with full captions naming every person pictured — including their title.

Search: `"[utility name]" "[city name]" [current year] [person name]`

Example hit that found Jim Tucker (Director, Customer Services, Satilla REMC):
> *"Back Row l-r: Elizabeth Vickers, Wiregrass Executive Director; **Jim Tucker, Satilla REMC Director of Customer Services and Power Supply**; Thomas Wesley, VP Academic Affairs..."*
> — Wiregrass Tech press release, January 2025

---

## Email Format Patterns by Utility Type

### Common Email Formats
Test these patterns against a known contact to identify the utility's format:

```
firstname.lastname@utility.com       ← Most common for IOUs
flastname@utility.com                ← Common for cooperatives
firstnamel@utility.com               ← Common for municipals
f.lastname@utility.com
firstname@utility.com
lastname@utility.com                 ← Rare, usually small utilities
firstnamelastname@utility.com
```

### Domain Lookup
- ZoomInfo company profile often shows the domain
- LinkedIn company page shows website URL
- The utility's website domain is the email domain (usually)
- Cooperatives often have `.coop` domains (but `.com` is also common)
- Municipals often have `.gov` or `city[name].state.us` patterns

---

## What Not to Trust

| Source | Issue |
|--------|-------|
| Datanyze / RocketReach titles | Often stale (6–18 months old) |
| ZoomInfo at face value for small coops | Often not indexed or misattributed |
| LinkedIn "500+ connections" profiles | May have outdated employer |
| Board of Directors pages | Board members ≠ staff — don't add to outbound list |
| Annual Report executive team | May lag by 12 months |
| Wikipedia | Almost always outdated for executive names |

---

## Research Time Estimates

| Utility Type | Size | Estimated Time per Utility |
|---|---|---|
| IOU (Enterprise) | >500K meters | 15–20 min via ZoomInfo |
| Large Coop (Mid Market) | 50K–500K | 10–15 min via website + ZoomInfo |
| Small Coop (Micro) | <50K | 5–10 min via website only |
| Municipal | Any | 10–20 min (city website navigation) |

At 10 minutes average, 1,118 utilities = ~186 hours of research.
With AI-assisted batching (10 utilities/session, 5 min/utility), this compresses significantly.
