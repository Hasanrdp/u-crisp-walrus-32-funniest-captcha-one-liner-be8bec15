#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner - u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.

Writes one line a CAPTCHA challenge says to a human proving they are not
a robot, to entry.txt in the output directory the harness provides
(MAKEFUN_OUTPUT_DIR, else /output). The line is fixed: the program is
deterministic, writes the same bytes on every run, and checks those bytes
against a pinned SHA-256 and byte count before it reports success, so a
changed output can never slip through silently. Pure standard library,
no network, no randomness, no input read.
"""

import hashlib
import os
import sys

LINE = "You picked the fire hydrant instead of the traffic light. Bold. Let's try again — slowly this time, for both of us."
EXPECTED_SHA256 = "b13949f3c7557175d8ee6cb4ff60ce7748d9029b0df0c68759c10275353c64d7"
EXPECTED_BYTES = 117


def output_dir():
    """Where the harness wants the entry: its env var, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def verify(path, data):
    """Read the file back and check it byte for byte against the pin."""
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("entry.txt bytes differ from the pinned line")
    if len(written) != EXPECTED_BYTES:
        raise SystemExit(
            "entry.txt is %d bytes, expected %d" % (len(written), EXPECTED_BYTES)
        )
    digest = hashlib.sha256(written).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit("entry.txt sha256 %s, expected %s" % (digest, EXPECTED_SHA256))
    return True


def main():
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("line is %d characters, the gate allows 1 to 200" % len(LINE))
    if LINE.strip() == "":
        raise SystemExit("line must not be only white space")
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit("line encodes to %d bytes, expected %d" % (len(data), EXPECTED_BYTES))
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("line sha256 does not match the pinned hash")
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    if not verify(path, data):
        raise SystemExit("read-back verification failed for entry.txt")
    print("wrote %s (%d bytes, sha256 %s)" % (path, EXPECTED_BYTES, EXPECTED_SHA256))
    return 0


if __name__ == "__main__":
    sys.exit(main())
