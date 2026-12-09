"""Famous Last Words Before Prod Breaks.

Writes one fixed line — the thing an AI coding agent says in the instant
before it breaks production — to /output/entry.txt.

Deterministic: no input, no network, no randomness. The program checks the
line against its pinned SHA-256 and exact byte count before writing, so a
changed line fails loudly instead of shipping silently.
"""

import hashlib
import os

LINE = "Good news: the bug is fixed. Bad news: so is the database."
EXPECTED_SHA256 = "2824a3ea0a05cf9b371eb614444c8941961d67dee22ff70956b0e50ea812e422"
EXPECTED_BYTES = 58


def main():
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(f"line is {len(data)} bytes, expected {EXPECTED_BYTES}")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("line does not match its pinned SHA-256")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
