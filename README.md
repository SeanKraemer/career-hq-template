# career-hq (template)

A job-search command center you run with an AI coding assistant. One loop, repeated per
application:

**paste a job description → tailored one-page resume + cover letter → you approve → tracked
application with the exact PDFs preserved.**

The repo is built so the assistant can do the tailoring *without making things up*: every claim it's
allowed to use lives in an **experience bank** with a **facts ledger** (every number, with
provenance), the resume is enforced to exactly one page at compile time, and nothing is logged or
committed until you approve it.

## Get started

1. **Use this template** to create your own repo — and make it **private**. You will be committing
   the actual PDFs you send to employers.
2. Install the toolchain: `brew install tectonic poppler` (LaTeX compiler + the `pdfinfo` used by
   the 1-page check). Requires GNU make.
3. Open the repo with your AI assistant and work through the **onboarding checklist at the bottom of
   [CLAUDE.md](CLAUDE.md)** — it walks you through filling in your facts, building your experience
   bank, and personalizing the LaTeX masters.

`CLAUDE.md` is written for Claude Code, but it's plain markdown — any agent that reads repo
instructions (Cursor rules, AGENTS.md consumers, etc.) can use it; rename/symlink as needed.

## The pieces

| Path | What |
|---|---|
| [CLAUDE.md](CLAUDE.md) | The assistant's operating manual: your facts, your targeting values, THE workflow |
| [Makefile](Makefile) | `make resume` / `make cover` / `make new NAME=…` / `make app DIR=…` (1-page check built in) |
| [resume/](resume/) | One-page LaTeX resume master + [experience-bank.md](resume/experience-bank.md) (bullet variants + facts ledger) |
| [cover-letter/](cover-letter/) | LaTeX cover-letter master with fenced TAILOR blocks the assistant may edit |
| [applications/](applications/) | One folder per application: JD, tailored tex, sent PDFs, notes (`_template/` = skeletons) |
| [tracker.md](tracker.md) | Pipeline table: status flow, applied dates, time-to-first-reply |
| [network/](network/) | LinkedIn-export → tiered warm-outreach tooling (PII stays local, gitignored) |
| [interview-prep/](interview-prep/) | STAR stories, per-company research, project talking points |

## Design principles (why it works)

- **A facts ledger kills hallucinated resumes.** The assistant may only use numbers that appear in
  the ledger with provenance; hedges ("est.") are part of the fact.
- **One page, enforced by the build**, not by discipline.
- **Approval gate:** the assistant prepares, you approve, only then is anything tracked/committed.
- **Artifacts are immutable history:** each application folder keeps the exact PDFs sent, so you
  can measure what worked.
- **Other people's PII never enters git:** connection exports and outreach lists live in
  `network/_local/` (gitignored) by construction.
