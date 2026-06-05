# DICOM/HL7 Playground

Hands-on playground for medical imaging (DICOM) and clinical messaging (HL7 v2) — the data formats and workflows that move imaging studies, orders, and results across hospital systems (modality → PACS → RIS → EHR).

Built as self-directed prep for healthcare IT / imaging / clinical-AI implementation roles.

## What's here

- **`notebooks/dicom_explorer.ipynb`** — load a DICOM file with `pydicom`, inspect headers, render pixel data
- **`src/hl7_parser.py`** — parse HL7 v2 messages (ADT, ORM, ORU) into structured Python objects
- **`src/dicom_sender.py`** — send a DICOM file to a local PACS via C-STORE (Orthanc in Docker)
- **`docs/radiology-workflow.md`** — reference doc on the radiology data flow (EHR ↔ RIS ↔ PACS ↔ Modality)
- **`docs/LEARNING-PLAN.md`** — the 2-day self-study plan (reading, videos, hands-on)
- **`docs/BUILD-PLAN.md`** — what we build in this repo together

## The radiology data flow in one diagram

```
   ┌───────┐    HL7 ORM     ┌──────┐   Modality Worklist (DICOM C-FIND)  ┌──────────┐
   │  EHR  │ ─────────────▶ │ RIS  │ ──────────────────────────────────▶ │ Modality │
   │ (Epic)│                │      │                                     │ (CT/MR)  │
   └───┬───┘                └──┬───┘                                     └────┬─────┘
       │                       │                                              │
       │ HL7 ORU (result)      │                                  DICOM C-STORE (image)
       │                       ▼                                              ▼
       │                  ┌────────┐                                     ┌────────┐
       └◀─────────────────│Reading │◀────────────  view ──────────────── │  PACS  │
          (report back)   │ Station│                                     │        │
                          └────────┘                                     └────────┘
```

The data formats: **DICOM** for everything that has pixels. **HL7 v2** (or FHIR) for everything that doesn't.

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
jupyter lab  # open notebooks/dicom_explorer.ipynb
```

Run an Orthanc PACS locally:

```bash
docker run -p 8042:8042 -p 4242:4242 jodogne/orthanc
# Web UI: http://localhost:8042 (orthanc / orthanc)
# DICOM port: 4242
```

## Why this project exists

Most PM applicants for healthcare IT roles write "familiar with DICOM/HL7" without ever having opened a DICOM file. This repo is the difference between *familiar* and *worked with it*.
