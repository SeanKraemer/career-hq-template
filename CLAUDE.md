# career-hq — Job-Search Command Center

Private repo. Everything here serves one loop: **paste a job description → tailored one-page
resume + cover letter → you approve → tracked application with the exact artifacts preserved.**

> **Template note:** every `{{PLACEHOLDER}}` below is yours to fill. Work through the onboarding
> checklist at the bottom, then delete this note and the checklist.

## Who {{YOUR_NAME}} is (facts — never embellish)

- {{YOUR_NAME}} · {{EMAIL}} · {{PHONE}} · {{CITY, ST}}
- {{LINKEDIN_URL}} · {{GITHUB_URL}}
- **{{CURRENT_EMPLOYER}}** since {{START_DATE}}: {{TITLE_HISTORY — list each title with dates, most
  recent last, e.g. "Analyst (2021–2023) → Senior Analyst (2023–present)"}}. Current work:
  {{ONE_LINE_CURRENT_PROJECT}}.
- **{{SCHOOL}}**: {{DEGREES_WITH_DATES_AND_GPA — only facts you can back with a transcript}}.
- Target roles: **{{TARGET_ROLE_TITLES — e.g. "data scientist, ML engineer, software engineer"}}**.

## Targeting & values (apply to tailoring, tracker values-fit, company notes)

- Location: **{{LOCATION_CONSTRAINTS — e.g. "remote or <your city>" }}** preferred. Flag any role that
  would need relocation; confirm before pursuing it.
- **Hard NO — never apply:** {{HARD_NO_LIST — companies/industries you will not work for, e.g.
  specific companies, defense, gambling, tobacco; leave "none" if none}}.
- **Aim (top picks — best comp + values fit):** {{AIM_LIST}}.
- **Red-flag (apply & interview for practice/leverage, but you'd likely decline an offer):**
  {{RED_FLAG_LIST}}. Tailor + interview normally; note the caveat in `notes.md`.
- **Overarching goals:** {{GOALS — e.g. "maximize comp", "exit industry X", "mission-driven work",
  and how you trade them off}}.
- Full tiered list + rationale: `network/target-companies.csv` + `network/target-companies.md`.

## THE workflow — when a job description is pasted

1. `make new NAME=<company>-<role-slug>` (lowercase kebab-case, e.g. `acme-senior-data-engineer`).
   Paste the JD verbatim into `applications/<name>/jd.md` and fill its frontmatter; extract
   "keywords to mirror".
2. The folder received snapshot copies of `resume.tex`, `resume.cls`, and `cover-letter.tex`.
   Tailor them **in place**:
   - Reorder/reword bullets to mirror the JD's language; swap bullets and featured projects using
     `resume/experience-bank.md` (bullet IDs + tag index).
   - **NEVER fabricate** experience, skills, or numbers — every number must exist in the
     experience-bank **facts ledger** (hedges like "est." are part of the fact).
   - Resume stays **exactly one page**.
   - Cover letter: edit **only** inside the fences — each block opens `%% === TAILOR: <NAME> ... ===`
     and closes `%% === END TAILOR: <NAME> ===` (blocks: VARIABLES, HOOK, EVIDENCE).
3. `make app DIR=applications/<name>` — must compile clean and pass the 1-page check.
4. Fill `notes.md`: "Why I'm a fit" + "Gaps to address in interview". Show the brief and both PDFs.
5. **WAIT for explicit approval. Nothing is logged or committed before approval.**
6. After approval: add the `tracker.md` row (status `applied`, Applied date — `Source/Referral` comes
   from jd.md's `source:` frontmatter), commit the application folder + tracker update. Update
   `First reply`/`Status` as news arrives; on a terminal status (accepted/rejected/withdrawn/ghosted),
   move the row to the Closed table with the Closed date and a one-line outcome note.

## Build commands

- `make resume` / `make cover` — compile the masters (resume gets a 1-page check)
- `make new NAME=…` / `make app DIR=…` — per-application scaffold/compile
- Toolchain: **tectonic** + **poppler** (for `pdfinfo`, used by the 1-page check) via Homebrew
  (`brew install tectonic poppler` if missing). The first-ever tectonic compile downloads the TeX
  bundle — needs network, looks slow; that's normal.

## Conventions & gotchas

- `resume/resume.cls` is the single source of truth; copies in `cover-letter/` and application
  folders are point-in-time snapshots (`make cover` refreshes one, `make new` creates them).
- Per-application PDFs ARE committed (keep this repo private!): they are the exact artifacts sent,
  used for over-time metrics (time-to-first-reply, application counts).
- Never commit other people's PII (LinkedIn exports and derived outreach lists live in
  `network/_local/`, which is gitignored).
- Confirm with the user before anything outward-facing (sending, publishing, visibility changes).

## Map

| Path | What |
|---|---|
| `resume/` | Master one-page resume (tex/cls/pdf) + `experience-bank.md` (all bullet variants + facts ledger) |
| `cover-letter/` | Tailorable template with TAILOR fences |
| `applications/` | One folder per application (jd, tailored tex, PDFs, notes); `_template/` = skeletons |
| `interview-prep/` | Talking points, STAR stories, company research |
| `tracker.md` | Pipeline table |
| `network/` | LinkedIn-export → tiered outreach tooling (raw data stays local-only) |

## Onboarding checklist (delete this section when done)

- [ ] Make this repo **private** before adding anything real.
- [ ] `brew install tectonic poppler` (or your platform's equivalents; needs GNU make).
- [ ] Fill every `{{PLACEHOLDER}}` in this file with your facts. Delete the template note at the top.
- [ ] Fill the `PERSONALIZE` block in `resume/resume.tex`, then replace the skeleton
      Experience/Projects/Education/Skills content with your own. `make resume` until it's one page.
- [ ] Copy the same `PERSONALIZE` values into `cover-letter/cover-letter.tex`; `make cover`.
- [ ] Build `resume/experience-bank.md`: facts ledger first (every number you'll ever cite, with
      provenance), then bullet variants with tags, then your tag index.
- [ ] Fill in `network/target-companies.csv` + `.md` with your own tiers (see the rubric there).
- [ ] Optional: export your LinkedIn connections and run `network/analyze_connections.py`
      (read `network/README.md` first — the privacy model matters).
- [ ] Do a test run: paste a real JD, follow THE workflow end to end, sanity-check the PDFs.
