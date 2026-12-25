#!/usr/bin/env python3
"""Broken New Year resolution entry for make.fun (stdlib only)."""
import os
import pathlib

TEXT = "My resolution was 'no phone in bed.' I broke it at 12:07 AM on Jan 1 — in bed, Googling 'how to keep New Year resolutions.'"
LIMIT = 160


def main() -> None:
    assert len(TEXT) <= LIMIT, f"{len(TEXT)} chars exceeds limit {LIMIT}"
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
