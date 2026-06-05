"""Send a DICOM file to a local PACS via C-STORE.

Default target: Orthanc running in Docker locally
    docker run -p 8042:8042 -p 4242:4242 jodogne/orthanc

Run:
    python dicom_sender.py samples/dicom/example.dcm
    python dicom_sender.py samples/dicom/example.dcm --host localhost --port 4242

TODO during build phase 2:
- Implement send_dicom() using pynetdicom
- Add C-ECHO verification before C-STORE
- Print verbose log so it's clear what services were exchanged
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path


def send_dicom(file_path: Path, host: str = "localhost", port: int = 4242,
               called_aet: str = "ORTHANC", calling_aet: str = "PLAYGROUND") -> bool:
    """Send a DICOM file via C-STORE. Returns True on success.

    Sequence:
      1. C-ECHO to verify the remote PACS is reachable and speaks DICOM
      2. C-STORE the file
      3. Print status codes from each step

    Args:
        file_path: path to the .dcm file
        host: PACS hostname (default: localhost for Orthanc Docker)
        port: PACS DICOM port (default: 4242 for Orthanc)
        called_aet: PACS Application Entity Title
        calling_aet: this client's AET
    """
    raise NotImplementedError("Phase 2 — implement using pynetdicom.AE()")


def main() -> int:
    p = argparse.ArgumentParser(description="Send a DICOM file to a PACS via C-STORE.")
    p.add_argument("file", type=Path, help="path to .dcm file")
    p.add_argument("--host", default="localhost")
    p.add_argument("--port", type=int, default=4242)
    p.add_argument("--called-aet", default="ORTHANC")
    p.add_argument("--calling-aet", default="PLAYGROUND")
    args = p.parse_args()

    ok = send_dicom(args.file, args.host, args.port, args.called_aet, args.calling_aet)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
