"""HL7 v2 message parser — turns pipe-delimited messages into structured Python.

Supports the message types most relevant to radiology workflow:
- ADT: patient admission / discharge / transfer
- ORM: orders (e.g. "schedule a chest CT for patient X")
- ORU: observation results (e.g. "here is the radiology report for study Y")

Run as CLI:
    python hl7_parser.py samples/hl7/oru-example.hl7

TODO during build phase 3:
- Implement parse_adt(), parse_orm(), parse_oru()
- Add tests in tests/test_hl7_parser.py
"""
from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional


@dataclass
class Patient:
    """Demographics pulled from PID segment."""
    mrn: str
    family_name: str
    given_name: str
    dob: Optional[str] = None
    sex: Optional[str] = None


@dataclass
class Order:
    """Radiology order pulled from ORC + OBR segments."""
    placer_order_number: str
    procedure_code: str
    procedure_name: str
    ordering_provider: Optional[str] = None
    scheduled_datetime: Optional[str] = None
    urgency: Optional[str] = None


@dataclass
class Observation:
    """A single OBX result line."""
    identifier: str
    value: str
    value_type: str
    units: Optional[str] = None


@dataclass
class ParsedMessage:
    """Top-level container — what we return from any parse_* function."""
    message_type: str  # e.g. "ADT^A01", "ORM^O01", "ORU^R01"
    sending_application: str
    sending_facility: str
    message_control_id: str
    patient: Optional[Patient] = None
    order: Optional[Order] = None
    observations: list[Observation] = field(default_factory=list)


# -----------------------------------------------------------------------------
# Phase 3 — implement below
# -----------------------------------------------------------------------------

def parse_message(raw: str) -> ParsedMessage:
    """Dispatch based on MSH-9 (message type)."""
    raise NotImplementedError("Implement in Phase 3 — use hl7apy or split-by-pipe")


def parse_adt(raw: str) -> ParsedMessage:
    """Parse an ADT (admission / discharge / transfer) message."""
    raise NotImplementedError("Phase 3 — extract MSH + PID + PV1")


def parse_orm(raw: str) -> ParsedMessage:
    """Parse an ORM (order) message."""
    raise NotImplementedError("Phase 3 — extract MSH + PID + ORC + OBR")


def parse_oru(raw: str) -> ParsedMessage:
    """Parse an ORU (result) message."""
    raise NotImplementedError("Phase 3 — extract MSH + PID + OBR + OBX (repeating)")


# -----------------------------------------------------------------------------
# CLI
# -----------------------------------------------------------------------------

def main() -> int:
    p = argparse.ArgumentParser(description="Parse an HL7 v2 message and print structured output.")
    p.add_argument("file", type=Path, help="path to .hl7 file")
    args = p.parse_args()

    raw = args.file.read_text()
    parsed = parse_message(raw)

    print(f"Message type:       {parsed.message_type}")
    print(f"Sending app:        {parsed.sending_application}")
    print(f"Sending facility:   {parsed.sending_facility}")
    print(f"Control ID:         {parsed.message_control_id}")

    if parsed.patient:
        print()
        print(f"Patient:            {parsed.patient.given_name} {parsed.patient.family_name}")
        print(f"  MRN:              {parsed.patient.mrn}")
        if parsed.patient.dob:
            print(f"  DOB:              {parsed.patient.dob}")

    if parsed.order:
        print()
        print(f"Order:              {parsed.order.procedure_name} ({parsed.order.procedure_code})")
        print(f"  Placer #:         {parsed.order.placer_order_number}")
        if parsed.order.scheduled_datetime:
            print(f"  Scheduled:        {parsed.order.scheduled_datetime}")

    if parsed.observations:
        print()
        print(f"Observations ({len(parsed.observations)}):")
        for obs in parsed.observations:
            print(f"  [{obs.identifier}] {obs.value}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
