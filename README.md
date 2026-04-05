# 🎯 AI-Powered Prospect Intelligence: A Product Manager's GTM Skill

> **Building a production-grade B2B contact database using Claude AI, ZoomInfo, public records, and multi-source data pipelines — from zero to 1,078 verified contacts across 1,118 utility companies.**

[![Skill Type](https://img.shields.io/badge/Skill-GTM%20Intelligence-005C68?style=flat-square)](.)
[![Contacts Built](https://img.shields.io/badge/Contacts%20Built-1%2C078-00FFA4?style=flat-square)](.)
[![Utilities Covered](https://img.shields.io/badge/Utilities%20Covered-1%2C118-004651?style=flat-square)](.)
[![Segments](https://img.shields.io/badge/Segments-Enterprise%20%7C%20Mid%20Market%20%7C%20Micro-81C0C4?style=flat-square)](.)
[![QA Pass](https://img.shields.io/badge/QA-Verified%20%26%20Cleaned-00FFA4?style=flat-square)](.)

---

## What This Is

This repository documents a **Claude AI skill** I built and used as a Senior Product Manager to construct a comprehensive go-to-market (GTM) prospect intelligence database for the U.S. utility sector — entirely from scratch.

The skill demonstrates how a PM can combine AI reasoning, multi-source data pipelines, systematic QA, and structured output formatting to replace what would traditionally require a full revenue operations team or a $50K+ data vendor contract.

**The result:** A clean, segmented, QA-verified Excel contact database covering **1,118 utility companies** across Enterprise, Mid Market, and Micro segments — with named decision-makers, verified email addresses, job titles, and source attribution for every record.

---

## The Problem It Solves

| Without This Skill | With This Skill |
|---|---|
| Buying a static list from a data broker | Live-researched, source-attributed contacts |
| No segment logic | Tiered by meter count: Enterprise / Mid Market / Micro |
| Generic titles | Role-specific targeting: CEO, VP IT, Director Customer Ops |
| No QA | Cross-company contamination detected & removed |
| Weeks of manual research | Systematic AI-driven pipeline with batch processing |
| $20K–$50K vendor cost | Built with existing tools + AI |

---

## Skill Architecture

```
┌─────────────────────────────────────────────────────────┐
│               PM-AI PROSPECTING SKILL                   │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  INPUT                                                  │
│  ├── Marketing_Customer_list.xlsx (1,118 utilities)     │
│  ├── Segment definitions (meter count thresholds)       │
│  └── Target persona criteria (C-suite, VP, Director)    │
│                                                         │
│  RESEARCH PIPELINE                                      │
│  ├── ZoomInfo MCP (Enterprise + Mid Market)             │
│  ├── Utility websites (leadership/staff pages)          │
│  ├── Press releases & news (role confirmations)         │
│  ├── Regulatory filings (LPSC, FERC public dockets)     │
│  ├── LinkedIn public profiles                           │
│  ├── NRECA job postings (staff contacts)                │
│  └── State association annual meeting records           │
│                                                         │
│  PROCESSING                                             │
│  ├── openpyxl-based Excel builder (Python)              │
│  ├── Deduplication (name-based key matching)            │
│  ├── Alternating row formatting (Convey brand colors)   │
│  └── Auto-filter + summary tab maintenance              │
│                                                         │
│  QA LAYER                                               │
│  ├── Cross-company contamination detection              │
│  ├── Email domain validation                            │
│  ├── Generic inbox identification & removal             │
│  └── Title keyword flagging (competitor mentions)       │
│                                                         │
│  OUTPUT                                                 │
│  └── Convey_Marketing_Contacts_Micro_v12_FINAL.xlsx     │
│      1,078 contacts | 8 columns | branded formatting    │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## Database Schema

| Column | Field | Description |
|--------|-------|-------------|
| A | Utility Name | Matched exactly to source prospect list |
| B | Market Segment | Enterprise / Mid Market / Micro |
| C | Type | IOU / Municipal / Cooperative |
| D | First Name | Contact first name |
| E | Last Name | Contact last name |
| F | Job Title | Verified current title |
| G | Email Address | Personal work email (blanked if generic inbox) |
| H | Source | ZoomInfo / Web Research / Press Release / Regulatory Filing |

---

## Coverage Results

```
Segment       Utilities   Contacts   Complete (3+)   Partial   Missing
──────────────────────────────────────────────────────────────────────
Enterprise       32          199       32 (100%)        0         0
Mid Market      144          716      144 (100%)        0         0
Micro           942          163       32 (  3%)        1       909
──────────────────────────────────────────────────────────────────────
TOTAL          1,118        1,078     208 (19%)         1       909
```

> **Enterprise and Mid Market are fully complete.** Micro is the active work-in-progress — the top 942 small utilities sorted by meter count, being researched batch by batch.

---

## QA Findings — What I Caught

Running a full email and title audit surfaced **9 deleted records** with cross-company contamination where ZoomInfo had incorrectly attributed executives from entirely different companies:

| Issue | Records Affected | Action |
|---|---|---|
| AES Corporation rows containing Entergy, Duke Energy, and Dominion executives | 7 rows | Deleted |
| BHE PacifiCorp row containing a PG&E executive | 1 row | Deleted |
| Green Mountain Power row containing an Eversource/NSTAR executive | 1 row | Deleted |
| Generic department inboxes (media@, humanresources@) stored as personal emails | 4 rows | Email blanked |
| NorthWestern Energy emails using `@northwestern.com` (wrong) vs `@northwesternenergy.com` | 4 rows | Domain corrected |
| Versant Power emails using parent company domains (ENMAX, Emera Maine) | 2 rows | Email blanked |

**This is the kind of QA that normally gets missed** when contacts are used directly out of ZoomInfo without a human review step.

---

## Research Sources Used

### Tier 1 — Structured Data
- **ZoomInfo MCP** — C-suite, VP, Director level contacts for Enterprise and larger Mid Market
- **FERC / State PUC public filings** — CEO names from sworn regulatory affidavits (highest reliability)

### Tier 2 — Official Web Sources
- **Utility websites** — Leadership/staff pages, press releases, annual reports
- **Tennessee Magazine PDFs** — Monthly cooperative newsletters with full staff mastheads
- **NRECA careers.electric.coop** — Job postings that name the HR/IT contact by name

### Tier 3 — News & Public Records
- **Local newspaper coverage** — Named executives in community news (photo captions are gold)
- **State cooperative association annual meeting records** — Board election results naming new officers
- **LinkedIn public profiles** — Title and company verification without paid access
- **Wiregrass Tech press release photo captions** — Named utility staff at community events (Jan 2025)

---

## PM Skills Demonstrated

This project showcases a set of skills that are increasingly expected of modern product managers operating at the intersection of AI, data, and go-to-market strategy:

### 🧠 Analytical Thinking
- Designed a three-tier segmentation model (Enterprise / Mid Market / Micro) based on meter count thresholds
- Created a coverage tracking system with complete / partial / missing status per utility
- Identified data quality patterns across 945 records and defined systematic remediation rules

### 🔧 Technical Execution
- Built an openpyxl-based Python pipeline to incrementally write, deduplicate, and format records
- Designed a deduplication key (`utility|first_name|last_name`) to prevent duplicates across sessions
- Maintained a living version-controlled Excel file across 12+ build iterations

### 🔍 Research Strategy
- Developed a source prioritization hierarchy (regulatory filings > official websites > news > LinkedIn)
- Found non-obvious research channels: photo captions in local press releases, cooperative newsletter PDFs, NRECA job postings
- Applied public-source-only research methodology when ZoomInfo access was restricted

### ✅ Quality Assurance
- Wrote a systematic QA audit script scanning all 945 email rows and all job titles for contamination signals
- Defined and enforced a rule set: no generic inboxes, no cross-company domains, no competitor-name titles
- Documented every QA finding with row number, utility, person, issue type, and remediation taken

### 📊 Stakeholder Communication
- Maintained a progress visualization (stacked bar chart) showing segment completion in real time
- Produced a structured breakdown report for each session resumption
- Framed all outputs for a sales/marketing consumer, not a technical one

---

## How to Replicate This Skill

### Prerequisites
```
Python 3.10+
openpyxl
Claude claude.ai (with file tools and computer use)
ZoomInfo access (for Tier 1 enrichment)
Source prospect list in Excel format
```

### Core Script Pattern
```python
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

# Load working file
wb = openpyxl.load_workbook("contacts.xlsx")
ws = wb["Contacts"]

# Build deduplication key set
existing = set()
for row in ws.iter_rows(min_row=2, values_only=True):
    if row[0]:
        existing.add(f"{row[0].strip()}|{row[3].strip()}|{row[4].strip()}")

# Append new contacts (skipping dupes)
new_contacts = [
    ("Utility Name", "Segment", "Type", "First", "Last", "Title", "email@utility.com", "Source"),
]

last_row = ws.max_row
for contact in new_contacts:
    key = f"{contact[0].strip()}|{contact[3].strip()}|{contact[4].strip()}"
    if key not in existing:
        existing.add(key)
        last_row += 1
        for col_idx, value in enumerate(contact, 1):
            cell = ws.cell(row=last_row, column=col_idx, value=value)
            # Apply formatting here

wb.save("contacts.xlsx")
```

### QA Audit Pattern
```python
# Flag cross-company email contamination
suspicious_domains = ["duke-energy.com", "entergy.com", "dom.com", "pge.com"]
for row in ws.iter_rows(min_row=2, values_only=True):
    email = str(row[6]).lower() if row[6] else ""
    utility = str(row[0]).lower() if row[0] else ""
    if any(domain in email for domain in suspicious_domains):
        if not any(domain.split(".")[0] in utility for domain in suspicious_domains):
            print(f"🚩 MISMATCH: {row[0]} | {row[3]} {row[4]} | {row[6]}")

# Flag generic inboxes
generic_prefixes = ["news@", "info@", "humanresources@", "hr@", "media@", "contact@"]
for row in ws.iter_rows(min_row=2, values_only=True):
    email = str(row[6]).lower() if row[6] else ""
    if any(email.startswith(prefix) for prefix in generic_prefixes):
        print(f"🚩 GENERIC INBOX: {row[0]} | {row[3]} {row[4]} | {row[6]}")
```

---

## File Naming Convention

```
Convey_Marketing_Contacts_[Segment]_v[N]_[STATUS].xlsx

Examples:
  Convey_Marketing_Contacts_Enterprise_v1_FINAL.xlsx
  Convey_Marketing_Contacts_Micro_v12_FINAL.xlsx
```

Versions increment on each significant batch addition. `FINAL` denotes the QA-reviewed working file.

---

## Lessons Learned

1. **ZoomInfo is a starting point, not a source of truth.** Cross-company contamination is a real problem at scale — always audit email domains against the utility name.

2. **Local press release photo captions are underrated.** A community news article will name the CEO and their Director of Customer Services by full name in a photo caption. This is often more current than any database.

3. **Regulatory filings are the highest-reliability source.** A CEO's name on a sworn affidavit to the Louisiana Public Service Commission is 100% verified.

4. **Cooperative newsletters (Tennessee Magazine, Carolina Country) publish staff mastheads monthly.** Full management team names in a single PDF, updated regularly.

5. **Generic inboxes are a silent killer for outbound campaigns.** `news@company.com` going into your CRM as a personal email means your SDR's email bounces or goes to a shared inbox. Always validate.

6. **Batch size matters for AI-assisted research.** 8–10 utilities per session keeps context clean and results accurate. Larger batches introduce cross-contamination risk in the AI's working memory.

---

## Author

**Farhan** — Senior Product Manager, [Convey](https://goconvey.com)

Focused on utility customer engagement software across omnichannel outreach (REACH), TCPA compliance (ENFORCE), AI chatbots (Conversations), RCS/RBM, and digital wallet experiences.

This project was built to support Convey's go-to-market motion in the utility sector — giving our sales and marketing teams a clean, segmented, research-backed prospect database instead of a raw list with no context.

---

## License

This repository documents a methodology and skill. The underlying contact data is proprietary and not included. The code patterns and research frameworks are shared freely for the PM and GTM community.

---

*Built with Claude AI · Python · openpyxl · ZoomInfo MCP · Public Records Research*
