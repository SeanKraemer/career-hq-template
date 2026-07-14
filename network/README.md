# Network & Outreach

Turn your LinkedIn connections into a tiered, prioritized outreach list for referrals and warm
intros — the highest-leverage job-search activity.

## ⚠️ Privacy model (read first)

Your `Connections.csv` is **other people's PII** — names, profile URLs, emails, employers. Storing it
in git, even in a private repo, makes that permanent. So:

- **Raw export + every person-level output live in `network/_local/`, which is `.gitignored`.** Never commit them.
- **Only the tooling is committed**: this README, the analysis script, the message templates, and the
  target-companies schema. None of those contain anyone's PII.

Do **not** scrape LinkedIn (it violates their User Agreement and risks an account ban). The official
data export below is the sanctioned path; their API won't give you connection data.

## Workflow

1. **Export from LinkedIn** → Settings & Privacy → Data Privacy → *Get a copy of your data* →
   select **Connections** → request → download the emailed link (usually minutes, up to ~24h) → unzip.
2. **Drop `Connections.csv` into `network/_local/`** (create the folder if needed; it's gitignored).
3. **(Optional but recommended) build your target list** in [target-companies.csv](target-companies.csv)
   (schema example: [target-companies.example.csv](target-companies.example.csv)) — your researched
   list of allowed, well-paying employers with a comp tier. This is what turns the raw network into
   *prioritized* outreach. Comp evidence comes from levels.fyi / Glassdoor / local job boards,
   filtered against your [../CLAUDE.md](../CLAUDE.md) constraints.
4. **Run it:**
   ```
   python3 network/analyze_connections.py
   # or: python3 network/analyze_connections.py --targets network/target-companies.csv
   ```
5. **Review the outputs in `network/_local/`** (all gitignored):
   - `people_outreach.csv` — every connection with inferred seniority + an outreach priority (P1–P4)
   - `company_summary.csv` — where your network concentrates, with target/comp-tier flags
   - `companies_to_research.csv` — companies you have connections at but haven't researched comp for yet
     (your worklist for building the target list)
6. **Draft messages** from [outreach-templates.md](outreach-templates.md), personalized per person.

## Outreach tiers (how the script prioritizes)

| Priority | Who | Why | Template |
|---|---|---|---|
| **P1** | Senior person (Director+/Principal/Staff) **at a target company** | Can refer you and has pull | Referral ask |
| **P2** | Anyone **at a target company** | Can refer or give the inside view | Referral ask / informational |
| **P3** | Senior person **not** at a target | Network bridge — may know people at targets | Informational / intro ask |
| **P4** | Everyone else | Reconnect, reactivate weak ties | Reconnect |

Seniority is inferred from the LinkedIn `Position` title (exec → senior_leader → senior → mid → IC).
It's a heuristic — eyeball P1/P2 before sending.

## Files

| File | Committed? | What |
|---|---|---|
| `analyze_connections.py` | ✅ | Stdlib Python (no deps); parses the export, infers seniority, tiers people |
| `outreach-templates.md` | ✅ | Cold-message templates per tier/scenario |
| `target-companies.csv` / `.md` | ✅ | Your researched target list (companies only — no PII) |
| `target-companies.example.csv` | ✅ | Schema example for the target list |
| `_local/` (whole folder) | ❌ gitignored | Raw export + all generated person-level outputs |
