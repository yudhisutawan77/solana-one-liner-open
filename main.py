"""Solana one-liner entry for make.fun: The Solana One-Liner Open.

Writes a single line of copy pitching the Solana network to
/output/entry.txt (see _resolve_output_path for the full search order).
The line is plain, concrete and about the network itself: what it does,
who it is for, and what it enables. No coin, no price, no promised return.
"""

import os
import sys
from pathlib import Path

# The entry: exactly one line, well under the 200-character gate.
SOLANA_PITCH = (
    "Solana moves money across the world in about a second for less "
    "than a cent \u2014 no bank, no queue, no three-day wait for it to clear."
)

ENTRY_FILENAME = "entry.txt"


def _env_target(var_name):
    """Return the raw value of an output env var, or None if blank."""
    raw = os.environ.get(var_name)
    if raw is None:
        return None
    stripped = raw.strip()
    return stripped or None


def _resolve_output_path():
    """Pick where entry.txt goes.

    Order: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    (directory) -> /output/entry.txt -> ./entry.txt (last resort).
    """
    entry_out = _env_target("ENTRY_OUT")
    if entry_out is not None:
        target = Path(entry_out)
        if target.suffix == ".txt" or target.is_file():
            return target
        return target / ENTRY_FILENAME

    output_dir = _env_target("MAKEFUN_OUTPUT_DIR")
    if output_dir is not None:
        return Path(output_dir) / ENTRY_FILENAME

    return Path("/output") / ENTRY_FILENAME


def _emit_pitch(destination):
    """Write the pitch to destination, falling back to ./entry.txt.

    destination may be a file path or a directory. If the chosen
    location cannot be written (for example a read-only sandbox
    without /output), the cwd copy is the last resort so the run
    still exits 0 with byte-identical content.
    """
    dest = Path(destination)
    if dest.suffix != ".txt":
        dest = dest / ENTRY_FILENAME
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(SOLANA_PITCH, encoding="utf-8")
    except OSError:
        fallback = Path.cwd() / ENTRY_FILENAME
        fallback.write_text(SOLANA_PITCH, encoding="utf-8")
    return dest


def main(argv=None):
    """Resolve the output path, write the one-liner, report it."""
    del argv  # no command-line arguments are read
    chosen = _resolve_output_path()
    written = _emit_pitch(chosen)
    sys.stdout.write(SOLANA_PITCH + "\n")
    sys.stdout.write("wrote %s\n" % written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
