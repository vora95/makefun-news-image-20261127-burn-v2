#!/usr/bin/env python3
"""Ship the pre-rendered entry.png to /output/entry.png.

The artwork is drawn once, locally, with headless Chromium from page.html
(render.mjs) and stored as entry.png. The grader never renders anything:
this script is a stdlib-only copier that refuses to ship a wrong artifact.

Every check below must pass before a single byte is copied:
  1. entry.png exists next to this script;
  2. its size matches the build-time size;
  3. its first 8 bytes are the PNG signature;
  4. its IHDR declares exactly 1024x1024 pixels;
  5. its SHA-256 matches the pinned build-time hash.

If any check fails the script exits 1 with the reason on stderr and
writes nothing, so a corrupted or swapped artifact can never be
submitted silently.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = "/output/entry.png"

# Pinned at build time; verified over two byte-identical Chromium renders.
EXPECTED_SHA256 = "13de9e277e0b1ac0060069cdee585f72e0b654d9f356f31f6c90647e09695a84"
EXPECTED_SIZE = 324515
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def fail(msg):
    print("ERROR: " + msg, file=sys.stderr)
    return 1


def verify_source():
    """Return None when entry.png is exactly the pinned artifact, else a reason."""
    if not os.path.isfile(SRC):
        return "missing artifact: %s" % SRC
    size = os.path.getsize(SRC)
    if size != EXPECTED_SIZE:
        return "size mismatch: %s is %d bytes, expected %d" % (SRC, size, EXPECTED_SIZE)
    with open(SRC, "rb") as f:
        head = f.read(33)
    if head[:8] != PNG_MAGIC:
        return "not a PNG: %s has bad magic bytes" % SRC
    if len(head) < 33 or head[12:16] != b"IHDR":
        return "not a PNG: %s has no IHDR chunk" % SRC
    width, height = struct.unpack(">II", head[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        return "dimensions mismatch: %s is %dx%d, expected %dx%d" % (
            SRC, width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
    got = sha256_of(SRC)
    if got != EXPECTED_SHA256:
        return "sha256 mismatch: got %s, expected %s" % (got, EXPECTED_SHA256)
    return None


def main():
    problem = verify_source()
    if problem is not None:
        return fail(problem)
    try:
        os.makedirs("/output", exist_ok=True)
        shutil.copyfile(SRC, OUT)
    except OSError as e:
        return fail("copy failed: %s" % e)
    if sha256_of(OUT) != EXPECTED_SHA256:
        return fail("output verification failed: /output/entry.png hash changed after copy")
    print("copied %s -> %s (%d bytes, 1024x1024, sha256 verified)"
          % (SRC, OUT, EXPECTED_SIZE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
