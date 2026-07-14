# Experience Bank

Every bullet variant available for tailoring. The master `resume.tex` holds the default one-page mix;
tailoring sessions swap bullets in/out from here per JD.

## Usage rules (non-negotiable)

1. **Never fabricate.** Every number in any bullet must appear in the Facts Ledger below with provenance.
2. **One page.** The tailored resume must compile to exactly one page (`make app` enforces this).
3. **Mirror the JD's language** when rewording (their terms for the same true thing), but the underlying
   claim never changes.
4. New facts get added to the ledger first, bullets second.

## Tag index — bullet tags → JD keywords they match

<!-- Define a short tag vocabulary for your own experience. Each bullet below carries tags;
     tailoring sessions match JD keywords → tags → bullets. Replace these example rows. -->

| Tag | JD keywords |
|---|---|
| `example-ml` | machine learning, model training, evaluation, ... |
| `example-pipelines` | ETL, data engineering, data pipelines, performance, ... |
| `example-stakeholder` | communication, presentations, cross-functional, ... |

## Facts Ledger — every citable number, with provenance

<!-- The anti-fabrication backbone. Every metric, dollar figure, percentage, or count that
     appears on any resume or cover letter must have a row here saying where it comes from
     and any hedge it must carry (e.g. "always write 'estimated'"). If a number isn't in
     this table, it doesn't go on an application. -->

| Fact | Value | Provenance / hedge required |
|---|---|---|
| | | |

---

<!-- Bullets are grouped by era (one section per role/title period). Each bullet gets:
       - a stable ID in CAPS (e.g. `### PIPELINE-REBUILD`) so tailoring sessions can reference it
       - `tags:` from the tag index
       - one or more numbered variants (v1 default, v2 short, v3 alternate framing, ...)
     Example skeleton: -->

## Era: Title, Team (Mon. 20XX – Present)

### BULLET-ID `tags: example-ml, example-pipelines`
- v1 (default): What you did, how, and the outcome — with any numbers backed by the facts ledger
- v2 (short): Compressed one-line variant for tight layouts

---

## Projects bank (swap into the Projects section per JD)

### PROJ-EXAMPLE `tags: example-ml`
- v1 (default): One-to-two-bullet description of the project and what's technically impressive
- Stack line: Language, Framework

---

## Skills-line variants

- Default (on master): the three `\skillline` rows in `resume.tex`
- Per-JD tilts: note here how to reorder/trim the skills lines for each family of roles you target
  (e.g. "data-engineering tilt: lead with Spark/SQL; trim the stats libraries")
