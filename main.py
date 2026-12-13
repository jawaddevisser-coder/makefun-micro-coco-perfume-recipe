#!/usr/bin/env python3
"""Write one short DIY perfume recipe inspired by Coco Mademoiselle.

The blend is mixed dark-to-bright in a single spray bottle: base notes
first as the anchor, the floral heart with lychee as its juicy bridge,
and the citrus top last so its sparkle stays on top. Standard library
only; the output text is fixed so every run is byte-identical.
"""

import os
import stat
import sys

RECIPE = """Weekend Mademoiselle (30 ml spray)
An inspired-by blend, mixed dark-to-bright in one bottle.
Need: 30 ml spray bottle, pipette, 25 ml perfumer's alcohol (or 95% vodka), oils below.
1. Base: patchouli 4 drops, vetiver 2, vanilla 4, white musk 6. Swirl 10 sec - this dark anchor makes it last.
2. Heart: May rose 8, jasmine 8, lychee 6 - the juicy bridge from flowers to base. Swirl.
3. Top last: bergamot 12, sweet orange (Sicilian style) 10, so the citrus sparkle sits on top, not under the base.
4. Add the alcohol, cap, shake 30 sec. Rest 48 hours in the dark, shaking daily; wearable after night one.
Too sharp? +2 vanilla. Too soft? +3 bergamot. Patch-test first; keep away from flame.
"""


def candidate_dirs():
    """Yield output directories in priority order, without duplicates.

    The grader points MAKEFUN_OUTPUT_DIR at a writable folder while the
    entry itself may sit read-only; /output is the documented fallback,
    and the script's own folder is the last resort for local runs.
    """
    seen = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    script_dir = os.path.dirname(os.path.abspath(__file__))
    for path in (env_dir, "/output", script_dir):
        if path and path not in seen:
            seen.append(path)
            yield path


def write_recipe(directory):
    """Write entry.txt into one directory; return True on success.

    Only the file itself is created or replaced (mode 0644). The
    directory is never removed or re-permissioned, so a shared /output
    stays exactly as the harness left it. Re-running overwrites the
    same bytes, which keeps repeat grader runs identical.
    """
    target = os.path.join(directory, "entry.txt")
    data = RECIPE.encode("utf-8")
    fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        view = memoryview(data)
        while view:
            written = os.write(fd, view)
            view = view[written:]
    finally:
        os.close(fd)
    try:
        os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass
    return True


def main():
    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            if write_recipe(directory):
                return 0
        except OSError:
            continue
    return 1


if __name__ == "__main__":
    sys.exit(main())
