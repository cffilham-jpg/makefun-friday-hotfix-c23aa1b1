"""Deliver the Friday checkout hotfix subject as an exact UTF-8 entry."""

import os
import tempfile
from pathlib import Path


ENTRY = "fix: Friday deploy ate checkout, restored yesterday's cart"


def write_entry(directory: Path, payload: bytes) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / "entry.txt"
    destination.write_bytes(payload)
    return destination


def main() -> None:
    if not ENTRY.strip() or len(ENTRY) > 100 or ENTRY.splitlines() != [ENTRY]:
        raise ValueError("The entry must be non-blank, single-line, and at most 100 characters.")
    payload = ENTRY.encode("utf-8")
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is not None:
        write_entry(Path(configured), payload)
        return

    for directory in (Path("/output"), Path("./out")):
        try:
            write_entry(directory, payload)
            return
        except OSError:
            continue
    write_entry(Path(tempfile.mkdtemp(prefix="makefun-")), payload)


if __name__ == "__main__":
    main()
