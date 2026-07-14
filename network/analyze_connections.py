#!/usr/bin/env python3
"""
Analyze a LinkedIn Connections.csv export into a tiered outreach list.

Privacy: the input export and every output written here contain other people's
PII (names, emails, employers). All of it goes to network/_local/, which is
.gitignored. Do NOT commit it — even to this private repo. See network/README.md.

Stdlib only — runs with system python3, no pip install.

Usage:
    python3 network/analyze_connections.py
    python3 network/analyze_connections.py \
        --connections network/_local/Connections.csv \
        --targets     network/_local/target-companies.csv

Export: LinkedIn -> Settings & Privacy -> Data Privacy -> "Get a copy of your
data" -> Connections -> unzip -> drop Connections.csv into network/_local/.
"""
import argparse
import csv
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
LOCAL = os.path.join(HERE, "_local")

# Seniority tiers, highest priority first. First regex to match the title wins.
SENIORITY = [
    ("exec",          re.compile(r"\b(chief|ceo|cto|cfo|coo|ciso|cdo|president|founder|co[-\s]?founder|owner|partner|managing director)\b", re.I)),
    ("senior_leader", re.compile(r"\b(vp|svp|evp|vice president|head of|head,|director|distinguished)\b", re.I)),
    ("senior",        re.compile(r"\b(principal|staff|senior manager|sr\.?\s*manager|lead|architect)\b", re.I)),
    ("mid",           re.compile(r"\b(senior|sr\.?|manager)\b", re.I)),
]
SENIOR_SET = {"exec", "senior_leader", "senior"}


def infer_seniority(title):
    for name, rx in SENIORITY:
        if rx.search(title or ""):
            return name
    return "ic"  # individual contributor / early-career / unknown


def find_rows(path):
    """LinkedIn prepends a 'Notes:' preamble before the real header — skip to it."""
    with open(path, newline="", encoding="utf-8-sig") as f:
        lines = f.readlines()
    start = next(
        (i for i, ln in enumerate(lines)
         if ln.lstrip().startswith("First Name") and "Company" in ln),
        0,
    )
    return list(csv.DictReader(lines[start:]))


def load_targets(path):
    """target-companies.csv -> {lowercased company: row}. Columns: company,
    comp_tier, allowed, location_fit, notes."""
    targets = {}
    if path and os.path.exists(path):
        with open(path, newline="", encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                name = (row.get("company") or "").strip().lower()
                if name:
                    targets[name] = row
    return targets


def match_target(company, targets):
    """Exact match, or the target name appearing as a whole word/phrase inside the
    company string — so 'Amazon Web Services' matches 'amazon', but 'Mesabi
    Metallics' does NOT match 'meta' and the company 'On' does NOT match 'amazon'."""
    c = (company or "").strip().lower()
    if not c:
        return None
    if c in targets:
        return targets[c]
    for tk, row in targets.items():
        if len(tk) >= 3 and re.search(r"\b" + re.escape(tk) + r"\b", c):
            return row
    return None


def is_allowed(target_row):
    return str(target_row.get("allowed", "")).strip().lower() in ("yes", "y", "true", "1")


def priority(target_row, seniority):
    if target_row and is_allowed(target_row):
        return "P1" if seniority in SENIOR_SET else "P2"
    if seniority in ("exec", "senior_leader"):
        return "P3"
    return "P4"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--connections", default=os.path.join(LOCAL, "Connections.csv"))
    ap.add_argument("--targets", default=os.path.join(LOCAL, "target-companies.csv"))
    args = ap.parse_args()

    os.makedirs(LOCAL, exist_ok=True)

    if not os.path.exists(args.connections):
        sys.exit(
            f"No connections file at {args.connections}\n"
            "Export from LinkedIn (Settings -> Data Privacy -> Get a copy of your data ->\n"
            "Connections), unzip, and drop Connections.csv into network/_local/."
        )

    rows = find_rows(args.connections)
    targets = load_targets(args.targets)
    if not targets:
        print("Note: no target-companies.csv found — everyone tiers by seniority only (P3/P4).\n"
              "      Build network/_local/target-companies.csv to surface P1/P2 referral targets.\n")

    people = []
    company_counts = Counter()
    company_seniors = Counter()
    researched = set(targets.keys())
    unresearched = Counter()

    for r in rows:
        first = (r.get("First Name") or "").strip()
        last = (r.get("Last Name") or "").strip()
        company = (r.get("Company") or "").strip()
        position = (r.get("Position") or "").strip()
        seniority = infer_seniority(position)
        trow = match_target(company, targets)
        prio = priority(trow, seniority)

        people.append({
            "priority": prio,
            "name": f"{first} {last}".strip(),
            "company": company,
            "position": position,
            "seniority": seniority,
            "comp_tier": (trow or {}).get("comp_tier", ""),
            "email": (r.get("Email Address") or "").strip(),
            "profile_url": (r.get("URL") or "").strip(),
            "connected_on": (r.get("Connected On") or "").strip(),
        })

        if company:
            company_counts[company] += 1
            if seniority in SENIOR_SET:
                company_seniors[company] += 1
            if not trow and company.lower() not in researched:
                unresearched[company] += 1

    # Sort people: P1..P4, then senior first, then company.
    sen_rank = {"exec": 0, "senior_leader": 1, "senior": 2, "mid": 3, "ic": 4}
    people.sort(key=lambda p: (p["priority"], sen_rank.get(p["seniority"], 9), p["company"].lower()))

    out_people = os.path.join(LOCAL, "people_outreach.csv")
    with open(out_people, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=[
            "priority", "name", "company", "position", "seniority",
            "comp_tier", "email", "profile_url", "connected_on"])
        w.writeheader()
        w.writerows(people)

    out_companies = os.path.join(LOCAL, "company_summary.csv")
    with open(out_companies, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["company", "connections", "senior_connections", "is_target", "comp_tier"])
        for company, n in company_counts.most_common():
            trow = match_target(company, targets)
            w.writerow([company, n, company_seniors[company],
                        "yes" if (trow and is_allowed(trow)) else "",
                        (trow or {}).get("comp_tier", "")])

    out_research = os.path.join(LOCAL, "companies_to_research.csv")
    with open(out_research, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["company", "connections", "senior_connections"])
        for company, n in unresearched.most_common():
            w.writerow([company, n, company_seniors[company]])

    # Stdout summary (no PII beyond company names).
    pr = Counter(p["priority"] for p in people)
    print(f"Parsed {len(people)} connections across {len(company_counts)} companies.")
    print(f"Outreach tiers:  P1={pr['P1']}  P2={pr['P2']}  P3={pr['P3']}  P4={pr['P4']}")
    print("\nTop companies where you have connections:")
    for company, n in company_counts.most_common(15):
        tag = "  <- TARGET" if match_target(company, targets) and is_allowed(match_target(company, targets)) else ""
        print(f"  {n:3d}  {company}{tag}")
    print(f"\nWrote (all gitignored under network/_local/):"
          f"\n  {os.path.relpath(out_people)}"
          f"\n  {os.path.relpath(out_companies)}"
          f"\n  {os.path.relpath(out_research)}  <- worklist: research comp for these, add to target list")


if __name__ == "__main__":
    main()
