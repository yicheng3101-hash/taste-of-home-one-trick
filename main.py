"""Write the one-line entry to the grader's output directory.

The output path honours $MAKEFUN_OUTPUT_DIR (falling back to /output),
and entry.txt is chmodded 0o644 so the grader can read it regardless of
the umask / tempfile defaults of the process that created it.
"""

import os
from pathlib import Path

LINE = (
    "Ondeh-ondeh: roll warm pandan balls in salted grated coconut, "
    "eat whole — molten gula melaka bursts; two bites redecorates your shirt."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
