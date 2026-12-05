"""Planet Earth v2.0 Patch Notes v3 (Akun 1): one changelog line.

Entry (110 chars, 3 short sentences, staccato, punch last):
the moon rises early, wolves complain in the thousands, and the moon
itself files an appeal. Dry engineer voice, hyper-specific numbers,
no explanation after the punch. Gate: 1-180 chars. Stdlib only.

Revision: entry now goes through write_entry(), which validates the
line first (single line, gate length), writes the file, then reads it
back and compares bytes so a truncated write can never pass silently.
"""

import os

ENTRY = (
    "v2.0.5: the moon now rises 12 minutes early on Tuesdays. "
    "3,214 wolves filed complaints. The moon has appealed."
)
GATE_MIN, GATE_MAX = 1, 180


def write_entry(text, out_dir):
    if "\n" in text:
        raise ValueError("patch line must be one line")
    if not text.strip() or not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError("patch line fails the gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        raw = f.read()
    if raw != text.encode("utf-8"):
        raise ValueError("read-back mismatch")
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(ENTRY, out_dir)


if __name__ == "__main__":
    main()
