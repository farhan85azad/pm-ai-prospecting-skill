# SKILL: GTM Prospect Intelligence Builder

## Skill Identity
**Name:** `data-mining-utility`
**Version:** 2.0
**Author:** Farhan (Senior PM, Convey)
**Domain:** B2B SaaS · Utility Sector · Go-to-Market Intelligence

---

## Trigger Phrases

This skill activates on any of the following:

- `"data mine [utility/company]"`
- `"find contacts at [utility]"`
- `"build contact list for [utilities]"`
- `"mine contacts"`
- `"outbound list for [company]"`
- `"find leadership at [utility]"`
- `"get emails for [utility]"`
- `"research contacts for [company]"`
- `"build a prospect list"`
- `"find decision makers at [utility]"`
- Any request to find, research, or build a contact database for utility companies

---

## Skill Objective

Build a production-grade, segmented, QA-verified contact database for utility company prospects. Each utility should have a minimum of **3 named decision-makers** with verified titles and, where available, verified personal work email addresses.

---

## Source Priority Hierarchy

Always use the highest-reliability source available. Work down the hierarchy:

```
TIER 1 — Highest Reliability
├── Regulatory filings (FERC, state PUC dockets — CEO names in sworn affidavits)
├── ZoomInfo MCP (use for Enterprise + large Mid Market)
└── Official utility websites (leadership/staff pages)

TIER 2 — High Reliability
├── Press releases from the utility's own newsroom
├── Cooperative newsletter PDFs (Tennessee Magazine, Carolina Country, etc.)
├── State electric cooperative association annual meeting records
└── NRECA careers.electric.coop job postings (name the hiring contact)

TIER 3 — Good Reliability
├── Local newspaper coverage (photo captions name utility staff)
├── LinkedIn public profiles (title + company verification without paid access)
└── RocketReach / Datanyze public snippets (titles, not emails)

TIER 4 — Use with caution
├── ZoomInfo public search result snippets (no login required)
└── Third-party aggregators (verify independently)
```

---

## Research Workflow

### Step 1: Segment Classification
Classify each utility by meter count:
- **Enterprise:** > 500,000 meters
- **Mid Market:** 50,000 – 500,000 meters
- **Micro:** < 50,000 meters

### Step 2: Determine Utility Type
- **IOU (Investor-Owned Utility):** Publicly traded, use ZoomInfo CompanyID for precision
- **Municipal:** City government entity, often under city website — search `site:cityname.gov electric`
- **Cooperative:** Member-owned, often has `.coop` domain, check NRECA directory

### Step 3: Target Personas (in priority order)
1. CEO / President / General Manager
2. VP / Director, Information Technology / CIO
3. VP / Director, Customer Operations / Customer Experience
4. VP / Director, Marketing / Communications
5. VP, Engineering & Operations
6. CFO / VP Finance
7. VP, Human Resources (useful for mid-size coops)

### Step 4: Research Execution

**For IOUs (large utilities):**
```
1. ZoomInfo MCP: search_contacts(companyId=X, managementLevel="C Level Exec,VP Level Exec,Director")
2. ZoomInfo MCP: enrich_contacts(personIds=[...]) for email + title validation
3. Cross-check utility's investor relations page for C-suite names
```

**For Cooperatives:**
```
1. Check utility website /about/leadership or /about/staff
2. Search "[utility name] general manager" on web
3. Check state co-op association annual meeting minutes
4. Search "[utility name] annual report" for named executives
5. Check Tennessee Magazine / Carolina Country / similar co-op newsletters
6. LinkedIn: search company name, filter by management level
```

**For Municipal Utilities:**
```
1. Check city website for utilities department
2. Search "[city name] electric director" or "utility director"
3. Check city council meeting minutes (often name utility staff)
4. Search local newspaper for utility executive quotes
```

### Step 5: Email Validation Rules

**Accept as personal work email:**
- `firstname.lastname@utility.com`
- `flastname@utility.com`
- `firstnamel@utility.com`
- `f.lastname@utility.com`

**Reject / blank these (generic inboxes):**
- `info@`, `contact@`, `news@`, `media@`
- `humanresources@`, `hr@`, `careers@`
- `customerservice@`, `billing@`
- Any `@gmail.com`, `@yahoo.com`, `@hotmail.com`

**Flag for domain validation:**
- Email domain must match the utility's known domain(s)
- Parent company domains are acceptable for corporate execs (e.g., `@firstenergycorp.com` for Ohio Edison contacts)
- Flag if email domain belongs to a completely different company

---

## QA Rules

### Cross-Company Contamination Check
For every record, verify:
1. Does the email domain belong to this utility (or its known parent)?
2. Does the job title mention a competitor or unrelated company name?
3. Is this person's LinkedIn current employer this utility?

```python
# Contamination detection pattern
suspicious = any(
    competitor in email_domain or competitor in title_lower
    for competitor in ["duke-energy", "entergy", "dominion", "pge", "firstenergy"]
)
if suspicious and competitor_name not in utility_name:
    FLAG_FOR_DELETION
```

### Deduplication Key
```python
dedup_key = f"{utility_name.strip()}|{first_name.strip()}|{last_name.strip()}"
```
Never add a record if the dedup key already exists in the file.

### Minimum Coverage Standard
Each utility must have **≥ 3 contacts** to be marked "Complete."
- 0 contacts = Missing ❌
- 1–2 contacts = Partial 🟡
- 3+ contacts = Complete ✅

---

## Output Format

### Excel Schema (8 columns)
```
A: Utility Name      (match exactly to source prospect list name)
B: Market Segment    (Enterprise / Mid Market / Micro)
C: Type              (IOU / Municipal / Cooperative)
D: First Name
E: Last Name
F: Job Title         (current, verified)
G: Email Address     (personal work email only; blank if unknown or generic)
H: Source            (ZoomInfo / Web Research / Press Release / Regulatory Filing / LinkedIn)
```

### Formatting (Convey Brand)
```python
# Alternating row fills
alt_fill = PatternFill("solid", start_color="DAE9EB", end_color="DAE9EB")  # Light Teal 03
wht_fill = PatternFill("solid", start_color="FFFFFF", end_color="FFFFFF")

# Header
header_fill = PatternFill("solid", start_color="002E38", end_color="002E38")  # Deep Teal 01
header_font = Font(name="Calibri", size=10, bold=True, color="FFFFFF")

# Body
cell_font = Font(name="Calibri", size=10)
thin_border = Side(style="thin", color="ABD5D8")  # Light Teal 01
```

### File Naming
```
Convey_Marketing_Contacts_[Segment]_v[N]_FINAL.xlsx
```

---

## Batch Sizing Guidance

| Segment | Recommended Batch Size | Notes |
|---|---|---|
| Enterprise (IOU) | 3–5 utilities | Deep research, many contacts per utility |
| Mid Market (Coop/Muni) | 8–10 utilities | Mix of ZoomInfo + web research |
| Micro | 10–15 utilities | Mostly web research; ZoomInfo rarely indexes |

---

## Session Resumption Protocol

When resuming a multi-session build:
1. Load the current working file
2. Run the coverage audit to identify missing/partial utilities
3. Sort missing utilities by meter count (largest first)
4. Identify the batch to resume from
5. Report: "Resuming from batch N: [list of next utilities]"

---

## Known Challenges by Utility Type

### Small Rural Cooperatives (< 30,000 meters)
- ZoomInfo rarely indexes these
- Best sources: state co-op association directory, cooperative's own website, local newspaper
- Often only 1–2 staff emails publicly available
- General Manager is almost always named on website

### Municipal Utilities (city-owned)
- Staff may be under city government, not standalone utility department
- Look for: "Director of Electric Utilities" or "Public Utilities Director"
- City council agendas often name utility staff when presenting budget items
- City website org chart is the best source

### Large IOUs with Many Subsidiaries
- Use ZoomInfo companyId for the subsidiary, not the parent holding company
- Shared corporate services (HR, IT, Legal) may have parent company emails — that's acceptable
- Watch for ZoomInfo pulling in executives from sibling subsidiaries into the wrong entity

---

## Version History

| Version | Date | Change |
|---|---|---|
| 1.0 | 2025-Q3 | Initial skill — Enterprise segment only |
| 1.5 | 2025-Q4 | Added Mid Market; ZoomInfo MCP integration |
| 2.0 | 2026-Q1 | Added Micro segment; QA audit layer; public-source-only mode; source attribution column |
