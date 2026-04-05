# QA Rules & Checklist

This document defines the quality assurance rules applied to every contact record before it enters the database. These rules were developed after auditing 945 email-bearing records and discovering systematic contamination patterns from ZoomInfo enrichment.

---

## The Core Problem: AI-Assisted Research Introduces Silent Errors

When using AI tools + data enrichment APIs to build contact databases at scale, several failure modes emerge that are invisible until you specifically audit for them:

1. **Cross-company contamination** — ZoomInfo pulls in executives from a subsidiary's parent, sibling entity, or even a completely different company
2. **Stale titles** — Job titles that were accurate 12–18 months ago but the person has since moved
3. **Generic inbox storage** — Department or media inboxes stored as if they were personal work emails
4. **Domain mismatches** — Parent company email domains applied to subsidiary contacts
5. **Persona mismatch** — Board members (elected, non-staff) included when only staff contacts are wanted

**The fix is a systematic QA pass, not spot-checking.**

---

## QA Rule Set

### Rule 1: Email Domain Must Match Known Utility Domains

**Check:** Does the email domain belong to this utility company, its known parent, or an accepted subsidiary?

**Accept:**
- `@utility-name.com` — direct match
- `@parentcorp.com` — parent company email for a corporate executive (e.g., `@firstenergycorp.com` for an Ohio Edison contact)
- `@holdingco.com` — holding company email where the subsidiary uses parent infrastructure

**Reject / Flag:**
- Email domain belongs to a completely different, unrelated company
- Email domain belongs to a competitor

**Test Pattern:**
```python
email_domain = email.split("@")[1].lower()
utility_name_tokens = utility_name.lower().replace("-", " ").split()

# Flag if none of the utility name tokens appear in the email domain
# AND none of the known parent company tokens appear in the email domain
```

---

### Rule 2: No Generic Inboxes

**Check:** Is this a personal work email, or a shared department/role inbox?

**Reject these prefixes:**
```
news@, media@, pr@, communications@
info@, contact@, hello@
humanresources@, hr@, careers@, jobs@, recruiting@
customerservice@, cs@, billing@, support@, help@
webmaster@, admin@, office@, reception@, front@
general@, main@, queries@
```

**Action:** Blank the email field. Keep the contact — the name and title are still valuable.

**Why this matters:** An SDR sending an outbound email to `news@company.com` is emailing a shared media inbox. Best case: no reply. Worst case: flagged as spam by the company's email security.

---

### Rule 3: No Personal Email Domains

**Check:** Is the email from a personal provider?

**Reject these domains:**
```
@gmail.com, @yahoo.com, @hotmail.com, @outlook.com
@icloud.com, @me.com, @aol.com, @protonmail.com
```

**Action:** Blank the email field. Flag for follow-up research.

---

### Rule 4: Job Title Must Not Reference a Different Company

**Check:** Does the job title text include the name of a different company?

**Flag if title contains:**
- A competitor utility name ("Duke Energy", "Entergy", "Dominion")
- A different holding company name
- Any organization the utility is not part of

**Common failure mode:** ZoomInfo enrichment pulls a board member who also sits on another company's board, and includes that other company's context in the title.

**Action:** Investigate whether the person actually works at this utility. If the email is also from a different company, delete the entire record.

---

### Rule 5: Board Members ≠ Staff

**Check:** Is this person an elected board member or a paid staff member?

**Exclude titles like:**
- Director (Board of Directors)
- Trustee
- Board Chairman / Vice Chairman
- Board Secretary / Treasurer

**Keep titles like:**
- Director, [Department Name] — this is a staff title, not a board title
- VP, Director, Manager with a department name

**Why:** Board members are volunteers elected by co-op members. They are not decision-makers for software purchases. Outbound to board members may damage the relationship.

---

### Rule 6: Minimum 3 Contacts Per Utility

**Standard:**
- **Complete:** 3 or more named, verified contacts
- **Partial:** 1–2 contacts (acceptable for very small utilities)
- **Missing:** 0 contacts (not acceptable for any utility in scope)

**Persona diversity target:**
Ideally, the 3+ contacts should span at least 2 different functional areas:
- Example: CEO + VP IT + Director Customer Ops ✅
- Example: CEO + CEO (duplicate) + GM ❌

---

### Rule 7: Source Attribution Required

**Every record must have a source value in column H.**

Accepted source values:
```
ZoomInfo
Web Research
Press Release [date]
Regulatory Filing [filing body]
LinkedIn
Tennessee Magazine / [publication name]
NRECA Job Posting [date]
Annual Report [year]
Constructed [explain]
```

**Why:** Source attribution allows future QA to assess reliability, identify which records need re-verification first, and understand what research channels were used.

---

## QA Audit Script Output — What Good Looks Like

```
======================================================================
QA AUDIT REPORT
======================================================================
✅ No issues found.

COVERAGE REPORT
======================================================================
Segment        Utilities   Contacts   Complete        Partial    Missing
----------------------------------------------------------------------
Enterprise     32          199        32 (100%)       0          0
Mid Market     144         716        144 (100%)      0          0
Micro          942         163        32 (3%)         1          909

Total contacts: 1,078
```

---

## QA Audit Script Output — What an Issue Looks Like

```
======================================================================
QA AUDIT REPORT
======================================================================

🚩 Cross-Company Email Contamination (2 records)
--------------------------------------------------
  Row  247: [AES Corporation] Kodwo Ghartey-Tagoe
           Email: kodwo.tagoe@duke-energy.com
           Issue: Domain 'duke-energy.com' may belong to duke-energy

  Row  248: [AES Corporation] Alexander Glenn
           Email: alexander.glenn@duke-energy.com
           Issue: Domain 'duke-energy.com' may belong to duke-energy

📬 Generic Inbox (not personal email) (1 record)
--------------------------------------------------
  Row 1075: [Baldwin County El Member Corp] Mark Ingram
           Email: news@baldwinemc.com

Total flags: 3
```

---

## Pre-Release Checklist

Before declaring any segment "FINAL" and sharing with sales/marketing:

- [ ] Run `contact_builder.py audit --file [path]` and resolve all flags
- [ ] Run `contact_builder.py coverage --file [path] --source [source_path]` and verify 0 missing
- [ ] Spot-check 10 random records: Google the person's name + company to confirm current employment
- [ ] Verify 5 email addresses by checking the utility's website email format pattern
- [ ] Confirm no board member titles in the contact list
- [ ] Check summary tab contact count matches actual row count
- [ ] Ensure all cells have source attribution in column H
- [ ] Test Excel auto-filter on columns A and B

---

## Remediation Actions

| Issue Type | Action |
|---|---|
| Cross-company person (wrong company entirely) | **Delete the entire row** |
| Email belongs to a different company | **Blank the email; keep the row if person is correct** |
| Generic inbox email | **Blank the email** |
| Wrong email domain (typo/format error) | **Correct the domain** |
| Stale title (person has moved on) | **Delete or update title with source and date** |
| Board member included | **Delete the row** |
| Duplicate contact | **Delete the newer row; keep the one with more data** |
| Personal email domain | **Blank the email** |
