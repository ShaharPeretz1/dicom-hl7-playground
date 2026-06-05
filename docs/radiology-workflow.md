# Radiology Data Flow — From "Doctor Orders a CT" to "Report Appears in the Chart"

This is the canonical sequence you should be able to walk through in an interview. Fill in the details in your own words during Sunday afternoon's session.

## The systems

| System | What it owns | Vendors |
|---|---|---|
| **EHR** (Electronic Health Record) | Patient chart, orders, results display | Epic, Cerner (Oracle Health), Meditech |
| **RIS** (Radiology Information System) | Radiology-specific scheduling, worklists, billing, reporting | Epic Radiant, Agfa, Sectra |
| **PACS** (Picture Archiving and Communication System) | Image storage, retrieval, viewing | Agfa Enterprise Imaging, GE Centricity, Sectra, Philips Vue |
| **Modality** | The scanner itself (CT, MRI, X-ray, US) | GE, Siemens, Philips, Canon |
| **Reading Station** | Where the radiologist views images and dictates | Often built into PACS |

## The sequence

```
   1. ORDER                                       2. SCHEDULE
   ┌────────┐  HL7 ORM^O01   ┌────────┐         ┌────────┐
   │  EHR   │ ─────────────▶ │  RIS   │ ──────▶ │ Sched  │
   │ (Epic) │                │        │         │ Slot   │
   └────────┘                └───┬────┘         └────────┘
                                 │
   3. MODALITY WORKLIST          │ DICOM C-FIND
   ┌────────────┐                ▼
   │  Modality  │ ◀───── pulls the order ─────  patient on scanner table
   │  (CT/MR)   │
   └─────┬──────┘
         │
         │ 4. SCAN — produces DICOM images
         │
         │ DICOM C-STORE
         ▼
   ┌──────────┐
   │   PACS   │ ◀── 5. RADIOLOGIST READS ──── ┌────────────┐
   │ (Storage)│      via reading station     │ Reader     │
   └──────────┘      (C-MOVE to pull study)  │ Workstation│
                                             └─────┬──────┘
                                                   │
   6. DICTATE REPORT                               │
                                                   ▼
                                             ┌────────────┐
   7. RESULT BACK TO EHR                     │  Report    │
   ┌────────┐  HL7 ORU^R01   ┌────────┐     │  finalized │
   │  EHR   │ ◀───────────── │  RIS   │ ◀── └────────────┘
   │ (Epic) │                │        │
   └────────┘                └────────┘
```

## Where DICOM is used (everything with pixels)

- **C-FIND** — modality queries RIS-style worklist for "what's on my schedule"
- **C-STORE** — scanner pushes finished images to PACS
- **C-MOVE** — reading station pulls study from PACS to display
- **C-ECHO** — heartbeat ("are you alive and talking DICOM?")

## Where HL7 is used (everything without pixels)

- **ORM** — order from EHR to RIS
- **ORU** — result from RIS back to EHR
- **ADT** — patient context (admissions, transfers) keeping every system in sync on who's where
- **DFT** — billing / financial transactions

## The seam between them

Modality Worklist is the bridge: the RIS exposes scheduled exams over **DICOM**, even though the order came in over **HL7**. That's where the two standards literally meet on the wire.

## Why this matters for an Implementation PM

When you're deploying Agfa Enterprise Imaging (or any PACS) at a hospital, you have to:
1. Stand up the **HL7 interfaces** to the hospital's EHR (ORM in, ORU out, ADT feed)
2. Configure the **DICOM AE titles, ports, and conformance** between every modality and the PACS
3. Validate the **Modality Worklist** flow (scanner can see today's schedule)
4. Run **C-STORE acceptance tests** from every modality vendor in the hospital
5. Coordinate with hospital IT on **VPN/firewall/segmentation**, hospital biomed on **modality access**, radiology dept on **reading workflow**, IT ops on **storage scaling**

That's the whole job. The standards are how the systems talk; the PM is who makes them talk *in this particular hospital*.

---

**Notes / open questions (fill in during Sunday session):**

- [ ] What's the difference between Modality Worklist and MPPS (Modality Performed Procedure Step)?
- [ ] How does prior-study retrieval work — what triggers it, what services are used?
- [ ] What's the role of FHIR `ImagingStudy` resource vs traditional HL7 v2?
- [ ] How is structured reporting (DICOM SR) different from a free-text radiology report?
