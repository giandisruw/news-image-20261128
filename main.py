"""Entrypoint for make.fun news-image-20261128.

Ships the front page rendered beforehand by build_image.py: it checks
the bundled entry.png is a genuine PNG inside the 1 MiB limit and
copies it to the output directory as entry.png.

Standard library only. No network, no clock, no randomness, so two
runs write byte-identical output.
"""

import hashlib
import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
LIMIT = 1024 * 1024


def where_to_write():
    """Output directory: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    bundled = os.path.join(base, "entry.png")
    if not os.path.isfile(bundled):
        return fail("entry.png missing next to main.py")

    with open(bundled, "rb") as handle:
        head = handle.read(len(PNG_MAGIC))
    if head != PNG_MAGIC:
        return fail("entry.png is not a PNG file")

    out_dir = where_to_write()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(bundled, target)

    size = os.path.getsize(target)
    if size > LIMIT:
        return fail("entry.png is %d bytes, over the 1 MiB limit" % size)
    with open(target, "rb") as handle:
        digest = hashlib.sha256(handle.read()).hexdigest()
    print("wrote %s (%d bytes, sha256 %s)" % (target, size, digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
