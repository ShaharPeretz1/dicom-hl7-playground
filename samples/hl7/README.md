# Sample HL7 v2 Messages

Synthetic messages for parser development. All patient data is fake.

## Files

| File | Type | What it represents |
|---|---|---|
| `adt-a01-admission.hl7` | ADT^A01 | Patient admission to inpatient ward |
| `orm-o01-rad-order.hl7` | ORM^O01 | Order: CT chest without contrast for admitted patient |
| `oru-r01-rad-result.hl7` | ORU^R01 | Radiology result: report + findings, signed by radiologist |

## How to read these by eye

Each line is a **segment**. The 3-letter prefix identifies the segment type:

- **MSH** = Message Header. MSH-9 (the 9th field) is the message type. MSH-10 is the control ID (must be unique per message).
- **EVN** = Event (which trigger event fired, e.g. A01 = admit a patient)
- **PID** = Patient Identification (demographics)
- **PV1** = Patient Visit (location, attending, encounter type)
- **ORC** = Common Order (order control info)
- **OBR** = Observation Request (the order itself — what was ordered)
- **OBX** = Observation (a result line — repeats once per result)

Fields are separated by `|`. Components within a field by `^`. Sub-components by `&`. Repetitions by `~`.

Example: `PID|1||MRN123456^^^HOSPITAL^MR||DOE^JANE^M||19850315|F`
- PID-1 = Set ID = 1
- PID-3 = Patient ID = `MRN123456^^^HOSPITAL^MR` (MRN of 123456, in the HOSPITAL assigning authority, type MR = Medical Record Number)
- PID-5 = Name = `DOE^JANE^M` (family=DOE, given=JANE, middle=M)
- PID-7 = DOB = `19850315`
- PID-8 = Sex = `F`

## Where the radiology flow shows up

1. **ORM^O01** — ordering provider (Dr. Smith) places a CT order in the EHR. EHR sends ORM to RIS. The OBR segment has the procedure code (71250 = CPT for CT chest without contrast).
2. The RIS schedules the patient, and the modality pulls the order via DICOM Modality Worklist (a C-FIND query). Note this step uses DICOM, not HL7 — that's the seam.
3. After the scan, the radiologist (Dr. Jones, by name in OBR field 32) dictates a report.
4. **ORU^R01** — RIS sends the report back to EHR. The OBX segments carry the report sections (FINDINGS, IMPRESSION, TECHNIQUE). The accession number `FN112233` ties this result back to the original order.
