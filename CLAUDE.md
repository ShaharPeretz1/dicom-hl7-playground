# Claude Project Instructions — DICOM/HL7 Playground

## Start here — product context lives in `specs/`

At the start of every session, read these in order, then confirm your understanding in
3-4 lines before writing code:

1. [`specs/product.md`](specs/product.md) — what we're building and why
2. [`specs/architecture.md`](specs/architecture.md) — the system map (~90s skim)
3. [`specs/repo-map.md`](specs/repo-map.md) — where things live
4. [`specs/roadmap.md`](specs/roadmap.md) — what's "now"
5. [`specs/decisions.md`](specs/decisions.md) — **what we already rejected, and why — do not re-suggest these**
6. The relevant [`specs/features/<name>.md`](specs/features/) for the task at hand

Rules: treat `specs/decisions.md` as binding (to revisit a rejected approach, say so and
cite the decision — don't silently re-propose it). When a chunk of work is done, run the
close-out in [`RITUALS.md`](RITUALS.md): draft the doc updates and hand them to me to edit.

The project-specific instructions below still apply and take precedence where they overlap.

---

## Project purpose
Self-directed prep for healthcare IT / imaging PM and clinical-AI implementation roles. Specifically targets the PACS/DICOM/HL7 knowledge gap for roles like:
- Agfa HealthCare Healthcare IT/Imaging PM
- Viz.ai Implementation PM
- Aidoc Forward Deployed Engineer
- Rad AI implementation roles

## Working model

**Shahar's role:**
- Read the materials in `docs/LEARNING-PLAN.md`
- Watch the videos linked there
- Fill in notes in his own words in markdown cells, README sections, and `docs/radiology-workflow.md`
- Write the explanatory paragraphs (these prove he internalized the material, not just executed the code)

**Claude's role:**
- Scaffold code
- Code-review what gets written
- Debug environment issues (Docker, Orthanc, pydicom version mismatches)
- Source sample data and explain non-obvious DICOM/HL7 conventions
- Help with the README workflow diagram and resume copy at the end

## Current state

See `docs/BUILD-PLAN.md` for the phase checklist. As of session start:
- Phase 1 (skeleton) — DONE
- Phase 2 (DICOM exploration) — pending Saturday study session
- Phase 3 (HL7 parsing) — pending Sunday study session
- Phase 4 (workflow doc) — pending Sunday afternoon
- Phase 5 (polish + publish to GitHub) — final step

## Style rules

- Plain Python 3.11+, type hints, dataclasses where they help
- No frameworks beyond what's in `requirements.txt`
- Sample HL7 files are synthetic — never put real PHI in this repo
- DICOM files do NOT get committed (gitignored — too large; users download per LEARNING-PLAN)
- Markdown cells in notebooks > code comments for explanations Shahar wants to internalize

## Resume integration (final step)

When the repo is done, update the Viz.ai and Agfa resumes:
- Add "DICOM (self-directed, 2026); HL7 v2 message formats" to the Relevant Coursework line
- Optionally add a new project entry: "DICOM/HL7 Playground" with Source link
- Update cover letters to name DICOM and HL7 explicitly (ATS catches them)

The job-search-assistant project at `/Users/shaharberger/job-search-assistant/` is where the resume build scripts live.
