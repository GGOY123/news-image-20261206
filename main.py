#!/usr/bin/env python3
"""Writes the Sunday 6 December 2026 front page to the grader output.

The repository ships the finished front page as entry.png (drawn by
build_image.py). This program validates that file against the
competition limits, then places an exact copy at the output path.
Copying bytes verbatim keeps repeated runs identical.
"""
import os
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
SIZE_LIMIT = 1_048_576


def resolve_output_directory() -> Path:
    """Return the directory the grader reads the entry image from."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def load_front_page(repo_root: Path) -> bytes:
    """Read entry.png and enforce the PNG and size requirements."""
    candidate = repo_root / "entry.png"
    if not candidate.is_file():
        raise FileNotFoundError(f"front page missing: {candidate}")
    payload = candidate.read_bytes()
    if payload[: len(PNG_SIGNATURE)] != PNG_SIGNATURE:
        raise ValueError("entry.png does not carry a PNG signature")
    if len(payload) > SIZE_LIMIT:
        raise ValueError(
            f"entry.png weighs {len(payload)} bytes, above the 1 MiB limit"
        )
    return payload


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    try:
        payload = load_front_page(repo_root)
    except (FileNotFoundError, ValueError) as problem:
        print(str(problem), file=sys.stderr)
        return 1
    target_dir = resolve_output_directory()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    target.write_bytes(payload)
    print(f"wrote {target} ({len(payload)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
