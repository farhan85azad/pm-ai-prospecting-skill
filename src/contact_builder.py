"""
contact_builder.py
------------------
Core pipeline script for the GTM Prospect Intelligence Builder skill.
Handles incremental contact addition, deduplication, formatting, and QA.

Author: Farhan (Senior PM, Convey)
"""

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from collections import defaultdict
import sys


# ─── Brand Colors (Convey) ────────────────────────────────────────────────────
COLORS = {
    "deep_teal_01": "002E38",
    "deep_teal_02": "004651",
    "deep_teal_03": "005C68",
    "light_teal_01": "81C0C4",
    "light_teal_02": "ABD5D8",
    "light_teal_03": "DAE9EB",
    "white": "FFFFFF",
    "black": "000000",
    "green": "00FFA4",
    "orange": "FFA96E",
    "purple": "865FFF",
}

# ─── Style Objects ─────────────────────────────────────────────────────────────
ALT_FILL = PatternFill("solid", start_color=COLORS["light_teal_03"], end_color=COLORS["light_teal_03"])
WHT_FILL = PatternFill("solid", start_color=COLORS["white"], end_color=COLORS["white"])
HDR_FILL = PatternFill("solid", start_color=COLORS["deep_teal_01"], end_color=COLORS["deep_teal_01"])

CELL_FONT = Font(name="Calibri", size=10)
HDR_FONT  = Font(name="Calibri", size=10, bold=True, color=COLORS["white"])

THIN_SIDE = Side(style="thin", color=COLORS["light_teal_02"])
CELL_BDR  = Border(left=THIN_SIDE, right=THIN_SIDE, top=THIN_SIDE, bottom=THIN_SIDE)

COLUMNS = ["Utility Name", "Market Segment", "Type", "First Name",
           "Last Name", "Job Title", "Email Address", "Source"]
COL_WIDTHS = [45, 14, 14, 14, 18, 48, 42, 22]


# ─── File Initialization ───────────────────────────────────────────────────────
def create_workbook(filepath: str) -> openpyxl.Workbook:
    """Create a new branded workbook with Contacts and Summary sheets."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Contacts"

    # Write header row
    for col_idx, (col_name, col_width) in enumerate(zip(COLUMNS, COL_WIDTHS), 1):
        cell = ws.cell(row=1, column=col_idx, value=col_name)
        cell.font = HDR_FONT
        cell.fill = HDR_FILL
        cell.border = CELL_BDR
        cell.alignment = Alignment(vertical="center", horizontal="center")
        ws.column_dimensions[cell.column_letter].width = col_width

    ws.row_dimensions[1].height = 20
    ws.freeze_panes = "A2"

    # Summary sheet
    ws_sum = wb.create_sheet("Summary & Coverage")
    ws_sum["A1"] = "Database Summary"
    ws_sum["A4"] = "Total Contacts"
    ws_sum["B4"] = 0

    wb.save(filepath)
    print(f"✅ Created new workbook: {filepath}")
    return wb


# ─── Deduplication ────────────────────────────────────────────────────────────
def load_existing_keys(ws) -> set:
    """Build dedup key set from existing worksheet rows."""
    existing = set()
    for row in ws.iter_rows(min_row=2, values_only=True):
        if row[0]:
            key = f"{str(row[0]).strip()}|{str(row[3]).strip()}|{str(row[4]).strip()}"
            existing.add(key)
    return existing


def make_dedup_key(contact: tuple) -> str:
    """Create dedup key from (utility, ..., first, last, ...) tuple."""
    return f"{str(contact[0]).strip()}|{str(contact[3]).strip()}|{str(contact[4]).strip()}"


# ─── Contact Writing ───────────────────────────────────────────────────────────
def append_contacts(ws, contacts: list, existing_keys: set) -> tuple[int, int]:
    """
    Append new contacts to worksheet, skipping duplicates.
    Returns (added_count, skipped_count).
    """
    last_row = ws.max_row
    added = 0
    skipped = 0

    for contact in contacts:
        key = make_dedup_key(contact)
        if key in existing_keys:
            skipped += 1
            continue

        existing_keys.add(key)
        last_row += 1
        fill = ALT_FILL if last_row % 2 == 0 else WHT_FILL

        for col_idx, value in enumerate(contact, 1):
            cell = ws.cell(row=last_row, column=col_idx, value=value)
            cell.font = CELL_FONT
            cell.fill = fill
            cell.border = CELL_BDR
            cell.alignment = Alignment(
                vertical="center",
                wrap_text=(col_idx == 1)  # wrap utility name column only
            )
        added += 1

    return added, skipped


# ─── Coverage Audit ────────────────────────────────────────────────────────────
def audit_coverage(contacts_ws, source_ws) -> dict:
    """
    Compare contacts against source prospect list.
    Returns coverage stats by segment.
    """
    coverage = defaultdict(int)
    for row in contacts_ws.iter_rows(min_row=2, values_only=True):
        if row[0]:
            coverage[str(row[0]).strip()] += 1

    original = {}
    for row in source_ws.iter_rows(min_row=2, values_only=True):
        name = str(row[0]).strip() if row[0] else ""
        segment = str(row[4]).strip() if len(row) > 4 and row[4] else ""
        if name:
            original[name] = segment

    results = {}
    for seg in ["Enterprise", "Mid Market", "Micro"]:
        utils = [n for n, s in original.items() if s == seg]
        results[seg] = {
            "total": len(utils),
            "complete": [n for n in utils if coverage.get(n, 0) >= 3],
            "partial":  [n for n in utils if 0 < coverage.get(n, 0) < 3],
            "missing":  [n for n in utils if coverage.get(n, 0) == 0],
            "contacts": sum(coverage.get(n, 0) for n in utils),
        }

    return results


def print_coverage_report(results: dict):
    """Print a formatted coverage report to stdout."""
    print("\n" + "="*70)
    print("COVERAGE REPORT")
    print("="*70)
    total_contacts = sum(r["contacts"] for r in results.values())
    print(f"{'Segment':<14} {'Utilities':<10} {'Contacts':<10} {'Complete':<14} {'Partial':<10} {'Missing'}")
    print("-"*70)
    for seg, r in results.items():
        pct = len(r["complete"]) / r["total"] * 100 if r["total"] else 0
        print(f"{seg:<14} {r['total']:<10} {r['contacts']:<10} "
              f"{len(r['complete'])} ({pct:.0f}%){'':<5} "
              f"{len(r['partial']):<10} {len(r['missing'])}")
    print(f"\nTotal contacts: {total_contacts}")


# ─── QA Audit ─────────────────────────────────────────────────────────────────
COMPETITOR_DOMAINS = [
    "duke-energy.com", "entergy.com", "dom.com", "dominion",
    "pge.com", "eversource.com", "nstar.com", "enmax.com",
    "emeramaine.com", "xcelenergy.com", "exeloncorp.com",
]

GENERIC_PREFIXES = [
    "news@", "info@", "contact@", "media@", "pr@",
    "humanresources@", "hr@", "careers@", "jobs@",
    "customerservice@", "cs@", "billing@", "support@",
    "webmaster@", "admin@", "office@", "reception@",
]

COMPETITOR_TITLE_KEYWORDS = [
    "duke energy", "entergy", "dominion energy", "pacific gas",
    "pg&e", "firstenergy", "first energy", "eversource",
    "xcel energy", "exelon", "nextera", "national grid",
]


def qa_audit(ws) -> dict:
    """
    Full QA audit of all contacts.
    Returns dict of findings by category.
    """
    findings = {
        "cross_company_email": [],
        "generic_inbox": [],
        "competitor_in_title": [],
        "personal_email": [],
    }

    for row_idx, row in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
        utility = str(row[0]).strip().lower() if row[0] else ""
        first   = str(row[3]).strip() if row[3] else ""
        last    = str(row[4]).strip() if row[4] else ""
        title   = str(row[5]).strip().lower() if row[5] else ""
        email   = str(row[6]).strip().lower() if row[6] else ""

        if not email:
            continue

        # Check for personal email domains
        if any(email.endswith(d) for d in ["@gmail.com", "@yahoo.com", "@hotmail.com", "@outlook.com"]):
            findings["personal_email"].append({
                "row": row_idx, "utility": row[0], "name": f"{first} {last}", "email": email
            })

        # Check for generic inboxes
        if any(email.startswith(prefix) for prefix in GENERIC_PREFIXES):
            findings["generic_inbox"].append({
                "row": row_idx, "utility": row[0], "name": f"{first} {last}", "email": email
            })

        # Check for cross-company email contamination
        email_domain = email.split("@")[1] if "@" in email else ""
        for competitor in COMPETITOR_DOMAINS:
            if competitor in email_domain:
                # Only flag if competitor domain doesn't match the utility name
                competitor_base = competitor.split(".")[0].replace("-", " ")
                if competitor_base not in utility:
                    findings["cross_company_email"].append({
                        "row": row_idx, "utility": row[0], "name": f"{first} {last}",
                        "email": email, "issue": f"Domain '{email_domain}' may belong to {competitor}"
                    })

        # Check for competitor names in titles
        for keyword in COMPETITOR_TITLE_KEYWORDS:
            if keyword in title:
                # Only flag if the keyword doesn't match the utility
                if keyword not in utility:
                    findings["competitor_in_title"].append({
                        "row": row_idx, "utility": row[0], "name": f"{first} {last}",
                        "title": row[5], "issue": f"Title mentions '{keyword}'"
                    })

    return findings


def print_qa_report(findings: dict):
    """Print QA findings to stdout."""
    print("\n" + "="*70)
    print("QA AUDIT REPORT")
    print("="*70)

    total_flags = sum(len(v) for v in findings.values())

    if total_flags == 0:
        print("✅ No issues found.")
        return

    categories = {
        "cross_company_email": "🚩 Cross-Company Email Contamination",
        "generic_inbox":       "📬 Generic Inbox (not personal email)",
        "competitor_in_title": "⚠️  Competitor Name in Job Title",
        "personal_email":      "🔒 Personal Email Domain",
    }

    for key, label in categories.items():
        items = findings[key]
        if not items:
            continue
        print(f"\n{label} ({len(items)} records)")
        print("-" * 50)
        for item in items:
            print(f"  Row {item['row']:>4}: [{item['utility']}] {item['name']}")
            if "email" in item:   print(f"           Email: {item['email']}")
            if "title" in item:   print(f"           Title: {item['title']}")
            if "issue" in item:   print(f"           Issue: {item['issue']}")

    print(f"\nTotal flags: {total_flags}")


# ─── Main Entry Point ──────────────────────────────────────────────────────────
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="GTM Prospect Intelligence Builder")
    parser.add_argument("command", choices=["audit", "coverage", "init"],
                        help="Command to run")
    parser.add_argument("--file", required=True, help="Path to contacts Excel file")
    parser.add_argument("--source", help="Path to source prospect list (for coverage command)")
    args = parser.parse_args()

    if args.command == "init":
        create_workbook(args.file)

    elif args.command == "audit":
        wb = openpyxl.load_workbook(args.file)
        ws = wb["Contacts"]
        findings = qa_audit(ws)
        print_qa_report(findings)

    elif args.command == "coverage":
        if not args.source:
            print("ERROR: --source required for coverage command")
            sys.exit(1)
        wb = openpyxl.load_workbook(args.file)
        wb_src = openpyxl.load_workbook(args.source)
        results = audit_coverage(wb["Contacts"], wb_src["Sheet2"])
        print_coverage_report(results)
