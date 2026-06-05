# Build Plan — What We Code Together

This file lists what we (Shahar + Claude) ship in this repo. Each item is small, concrete, and demonstrable.

Total target: ~200 lines of Python + 1 Jupyter notebook + 1 README diagram + 5-6 sample HL7 messages. Achievable across two coding sessions.

---

## Phase 1 — Skeleton (this session)

- [x] Repo structure (`docs/`, `notebooks/`, `src/`, `samples/`)
- [x] `README.md` — project overview + workflow diagram
- [x] `docs/LEARNING-PLAN.md` — self-study plan
- [x] `docs/BUILD-PLAN.md` — this file
- [x] `requirements.txt` — pinned deps
- [x] `.gitignore` — Python defaults + DICOM files (too big to commit)
- [x] Skeleton `notebooks/dicom_explorer.ipynb`
- [x] Skeleton `src/hl7_parser.py` with type hints + docstrings
- [x] Skeleton `src/dicom_sender.py` for C-STORE to Orthanc
- [x] Sample HL7 messages: ADT, ORM, ORU (in `samples/hl7/`)
- [x] Reference doc `docs/radiology-workflow.md`

## Phase 2 — DICOM exploration (after Shahar's Saturday study session)

Goal: a working notebook that proves Shahar has touched DICOM data.

- [ ] Load a single DICOM file with `pydicom`
- [ ] Print key metadata: Patient ID, Study Description, Series Description, Modality, Body Part Examined, SOP Instance UID, Study UID, Series UID
- [ ] Display the pixel data with `matplotlib`
- [ ] Walk through what each tag means (markdown cells in the notebook — Shahar writes these in his own words)
- [ ] Load a second DICOM file from a different modality, compare metadata side-by-side
- [ ] Diagram: visualize the Patient → Study → Series → Instance hierarchy across the loaded files

**Optional stretch:** spin up Orthanc, run `src/dicom_sender.py`, view the file in Orthanc's web UI, screenshot it for the README.

## Phase 3 — HL7 parsing (after Shahar's Sunday study session)

Goal: a parser that turns raw HL7 v2 messages into structured Python.

- [ ] Parse an ADT (admission) message — extract: patient name, MRN, admit date, location, attending
- [ ] Parse an ORM (radiology order) message — extract: patient, ordering provider, procedure code, urgency, scheduled time
- [ ] Parse an ORU (radiology result) message — extract: patient, observation results, report text, finalizing provider
- [ ] CLI entry point: `python hl7_parser.py samples/hl7/oru-example.hl7` prints structured output
- [ ] Tests for at least one message of each type

## Phase 4 — Workflow doc (Sunday afternoon)

Goal: Shahar writes the radiology workflow in his own words. Forces internalization.

- [ ] `docs/radiology-workflow.md` — the full sequence:
  1. Physician places order in EHR (Epic/Cerner)
  2. EHR sends HL7 ORM to RIS
  3. RIS schedules the patient and routes order
  4. Modality pulls order via DICOM Modality Worklist (C-FIND)
  5. Scanner produces DICOM images
  6. Modality sends images to PACS via C-STORE
  7. Radiologist opens study in reading station (PACS pulls via C-MOVE)
  8. Radiologist dictates report
  9. Report goes back to RIS as HL7 ORU
  10. RIS routes ORU to EHR → result appears in chart

## Phase 5 — Polish + publish

- [ ] README diagram cleanup
- [ ] Push to GitHub as `dicom-hl7-playground` (public)
- [ ] Add Source link to resume (Relevant Coursework line + optional project entry)
- [ ] Verify all skeleton TODOs are filled in

---

## Working agreement

- **Shahar does:** the reading, the watching, the writing of notes/explanations in his own words
- **Claude does:** scaffolding code, code reviews, debugging, sourcing sample data
- **Both do:** flesh out the notebooks/parsers together — pair-programming style
- **Pace:** one or two evenings of joint coding per phase, in between Shahar's self-study blocks
