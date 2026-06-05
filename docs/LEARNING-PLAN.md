# Learning Plan — DICOM + HL7 in a Weekend

The goal: in 2 days, get fluent enough to answer interview questions in 30 seconds each and have a real artifact (this repo) to point to.

**Total time:** ~12 hours over Saturday + Sunday.

---

## Saturday — DICOM (~6 hours)

### Morning (3h) — Concepts

| Time | What | Where |
|---|---|---|
| 60 min | "DICOM is Easy" blog — chapters 1-5 | https://dicomiseasy.blogspot.com |
| 30 min | YouTube: "DICOM Tutorial PACSDoc" series (intro + DIMSE services) | search YouTube |
| 30 min | Skim DICOM standard intro: Part 1 (overview), Part 3 (info objects), Part 4 (service classes) | https://www.dicomstandard.org/current |
| 60 min | Notes — write down in your own words: <br>• Patient → Study → Series → Instance hierarchy<br>• What C-STORE, C-FIND, C-MOVE, C-ECHO do<br>• What a SOP Instance UID is<br>• What Modality Worklist (MWL) is and why it matters | this repo (`docs/dicom-notes.md`) |

### Afternoon (3h) — Hands-on

| Time | What |
|---|---|
| 30 min | Set up: `pip install -r requirements.txt`, get Jupyter running |
| 30 min | Download sample DICOM files: pydicom test set, or [Cancer Imaging Archive](https://www.cancerimagingarchive.net/) — drop them in `samples/dicom/` |
| 90 min | Work through `notebooks/dicom_explorer.ipynb`: load file, print metadata, show the image, compare two files |
| 30 min | **Bonus:** run Orthanc in Docker, use `src/dicom_sender.py` to C-STORE a file to it, view it in the web UI |

### Interview-ready checklist by end of Saturday

- [ ] You can explain what DICOM is in one sentence
- [ ] You can draw the Patient → Study → Series → Instance hierarchy
- [ ] You can name 3 DIMSE services and what each does
- [ ] You can describe Modality Worklist and why it exists
- [ ] You've opened a DICOM file in Python and printed the headers

---

## Sunday — HL7 + Workflow (~6 hours)

### Morning (3h) — HL7 v2

| Time | What | Where |
|---|---|---|
| 45 min | Caristix HL7 v2 cheat sheet | https://hl7-definition.caristix.com |
| 30 min | Look at example messages: 1 ADT (admission), 1 ORM (radiology order), 1 ORU (radiology result) — they're in `samples/hl7/` |
| 30 min | Read about MSH (header), PID (patient), OBR (order), OBX (observation) segments |
| 75 min | Work through `src/hl7_parser.py`: parse an ORU message, extract patient + order + result info |

### Afternoon (2h) — Workflow

| Time | What |
|---|---|
| 30 min | YouTube: search "RIS PACS EHR integration workflow" — pick one 15-min video |
| 30 min | Read a real PACS conformance statement (any vendor — Agfa, GE, Siemens publish theirs publicly). See what DICOM services they support. |
| 60 min | Update `docs/radiology-workflow.md` with what you learned — the order of operations from "doctor orders a CT" to "report appears in the chart" |

### Last hour — FHIR (just enough)

- Know it exists. REST-based, JSON. Modern successor to HL7 v2.
- Imaging-relevant resources: `ImagingStudy`, `DiagnosticReport`, `ServiceRequest`
- Skim: https://www.hl7.org/fhir/imagingstudy.html

### Interview-ready checklist by end of Sunday

- [ ] You can explain HL7 v2 vs FHIR in one sentence
- [ ] You can describe what ADT, ORM, and ORU messages carry
- [ ] You can walk through the full radiology data flow end-to-end
- [ ] You've parsed an HL7 message in Python
- [ ] You've read at least one real PACS conformance statement

---

## What to add to your resume after the weekend

**Relevant Coursework line:**
> *"DICOM (self-directed, 2026); HL7 v2 message formats"*

**New project under "AI Production Projects" (or its own section):**
> *"DICOM/HL7 Playground (Source): Python notebooks parsing DICOM headers and visualizing pixel data via pydicom; HL7 v2 parser for ADT/ORM/ORU messages; local PACS workflow with Orthanc — self-directed prep for hospital workflow integration."*

**Cover letter line for healthcare IT PM roles:**
> *"Actively building DICOM and HL7 fluency through self-directed projects, including a local PACS workflow using Orthanc — to bridge from device-side imaging PM into hospital workflow integration."*

---

## Resources at a glance

**DICOM:**
- Blog: https://dicomiseasy.blogspot.com
- Standard: https://www.dicomstandard.org/current
- Python: https://pydicom.github.io/pydicom/
- PACS server (Docker): https://hub.docker.com/r/jodogne/orthanc
- Sample data: https://www.cancerimagingarchive.net/

**HL7:**
- Cheat sheet: https://hl7-definition.caristix.com
- Python: https://github.com/crs4/hl7apy
- Standard: https://www.hl7.org/implement/standards/

**Workflow:**
- Agfa Enterprise Imaging conformance: search "Agfa Enterprise Imaging DICOM conformance statement"
- GE PACS workflow primer: search "GE PACS workflow"

**FHIR (skim only):**
- https://www.hl7.org/fhir/
- ImagingStudy resource: https://www.hl7.org/fhir/imagingstudy.html
