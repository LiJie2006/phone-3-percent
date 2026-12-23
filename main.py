"""Entry for the make.fun bounty "Your Phone at 3%: A One-Line Comedy Contest".

A phone on its last percent of battery gets one sentence to say
goodbye. Running this module prints that sentence; when the
MAKEFUN_OUTPUT_DIR environment variable points somewhere, the same
sentence is also saved there as entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "At 3%, I'm not dying — I'm entering power-saving mode with "
    "main-character energy and one last dramatic blink."
)


def save_entry(output_dir: str) -> Path:
    """Write ENTRY (plus a trailing newline) into output_dir/entry.txt."""
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


def main() -> None:
    # The blink comes first: stdout always gets the line, file or not.
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        save_entry(output_dir)


if __name__ == "__main__":
    main()
