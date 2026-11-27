#!/usr/bin/env python3
"""Sum up 26 November's world news in one image.

Entry for the make.fun bounty "Sum up 26 November's world news in one
image" (news-image-20261126).

The program is deliberately tiny and deterministic: it copies the bundled
image.png (a 512x1024 JPEG) to /output/entry.png. It uses only the
Python standard library and never touches the network, so running it
twice always writes exactly the same bytes.

Before copying, it checks the bundled file really is a JPEG or a PNG by
looking at its first bytes. After copying, it reads the copy back and
compares it with the source byte for byte, failing loudly if they
differ.
"""

import hashlib
import os
import sys

# Files, all relative to this script so the program works from any
# working directory.
HERE = os.path.dirname(os.path.abspath(__file__))
BUNDLED_IMAGE = os.path.join(HERE, "image.png")
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")

# Magic bytes: JPEG files start with FF D8 FF, PNG files with the
# eight-byte PNG signature.
JPEG_MAGIC = b"\xff\xd8\xff"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def read_bundled_image():
    """Read the bundled image and confirm it is a JPEG or a PNG."""
    try:
        with open(BUNDLED_IMAGE, "rb") as handle:
            data = handle.read()
    except OSError as exc:
        fail(f"cannot read bundled image {BUNDLED_IMAGE}: {exc}")
    if not (data.startswith(JPEG_MAGIC) or data.startswith(PNG_MAGIC)):
        fail("bundled image is neither a JPEG nor a PNG")
    return data


def write_output(data):
    """Write the image to /output/entry.png, creating /output first."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    try:
        with open(OUTPUT_PATH, "wb") as handle:
            handle.write(data)
    except OSError as exc:
        fail(f"cannot write {OUTPUT_PATH}: {exc}")


def verify_copy(expected):
    """Read the copy back and make sure it matches the source bytes."""
    try:
        with open(OUTPUT_PATH, "rb") as handle:
            actual = handle.read()
    except OSError as exc:
        fail(f"cannot read back {OUTPUT_PATH}: {exc}")
    if actual != expected:
        fail("copy does not match the bundled image")
    return actual


def main():
    data = read_bundled_image()
    kind = "JPEG" if data.startswith(JPEG_MAGIC) else "PNG"
    write_output(data)
    copied = verify_copy(data)
    digest = hashlib.sha256(copied).hexdigest()
    print(f"wrote {OUTPUT_PATH} ({kind}, {len(copied)} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
