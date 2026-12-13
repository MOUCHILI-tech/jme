#!/usr/bin/env python3
"""Restore and verify the text-packed offline evidence assets."""
import base64
import hashlib
from pathlib import Path, PurePosixPath
import subprocess
import tarfile

EXPECTED_TAR_SHA256 = "b714fa1db0d73a17cc84fa03b552b7f3eb25010e1b6e171a45c1ca87dd6c7b38"


def main():
    root = Path(__file__).resolve().parent
    parts = sorted(root.glob("offline_assets.tar.gz.base64.part*"))
    if not parts:
        raise SystemExit("offline archive parts are missing")
    encoded = "".join(part.read_text(encoding="ascii") for part in parts)
    payload = base64.b64decode("".join(encoded.split()), validate=True)
    actual = hashlib.sha256(payload).hexdigest()
    if actual != EXPECTED_TAR_SHA256:
        raise SystemExit(f"offline archive SHA-256 mismatch: {actual}")

    archive = root / "offline_assets.tar.gz"
    archive.write_bytes(payload)
    try:
        with tarfile.open(archive, "r:gz") as bundle:
            members = bundle.getmembers()
            for member in members:
                path = PurePosixPath(member.name)
                if path.is_absolute() or ".." in path.parts or not path.parts or path.parts[0] != "offline":
                    raise SystemExit(f"unsafe archive member: {member.name}")
                if member.issym() or member.islnk() or not (member.isfile() or member.isdir()):
                    raise SystemExit(f"unsupported archive member: {member.name}")
            bundle.extractall(root, members=members, filter="data")
    finally:
        archive.unlink(missing_ok=True)

    for directory in (root / "offline/dist", root / "offline/dist-team"):
        subprocess.run(["sha256sum", "-c", "SHA256SUMS"], cwd=directory, check=True)
    print("OFFLINE_RESTORE_PASS: archive SHA-256, dist checksums, and dist-team checksums verified")


if __name__ == "__main__":
    main()
