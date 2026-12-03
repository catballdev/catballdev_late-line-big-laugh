"""Entry generator for the make.fun "Late Line, Big Laugh" competition.

Reads the competition line from ``line.txt`` alongside this script and writes
its exact bytes deterministically to ``entry.txt`` in the configured output
directory (world-readable with mode 0644).
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    # Fall back to /output both when unset and when set to an empty string.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt to $MAKEFUN_OUTPUT_DIR/entry.txt with world-readable mode."""
    # Resolve relative to this script so execution from any working directory works.
    source_path = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = source_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    output_path.write_bytes(entry_bytes)
    # Ensure the grader and any unprivileged reader can read the generated file.
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
