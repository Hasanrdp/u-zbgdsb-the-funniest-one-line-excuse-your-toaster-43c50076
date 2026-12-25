"""One-line excuse from a toaster with a long memory and one grudge."""

import hashlib
import os

EXPECTED_BYTES = 144
EXPECTED_SHA256 = "0fa7e3663f2db74c08ce121bbd96f1db1095fb527d0ae01466da34193c0a6b01"

LINE = (
    "Last Tuesday you stabbed a stuck bagel out of me with a metal fork "
    "while I was plugged in; today's charcoal sourdough was my one "
    "allowed scream."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    encoded = LINE.encode("utf-8")
    assert len(encoded) == EXPECTED_BYTES
    assert hashlib.sha256(encoded).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
