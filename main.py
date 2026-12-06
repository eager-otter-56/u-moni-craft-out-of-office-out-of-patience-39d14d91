import os
import stat

ENTRY = "Thank you for your message. I am out of office indefinitely. Your message has been read, understood, and thrown in the same bin as the last 10,000."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

# Gate: 1-160 chars, single line, non-whitespace.
assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} out of gate"
assert "\n" not in ENTRY, "entry must be a single line"
assert ENTRY.strip(), "entry must not be only whitespace"

path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)

# Read-back: the file on disk must be exactly the verified entry.
with open(path, "r", encoding="utf-8") as f:
    written = f.read()
assert written == ENTRY, "round-trip mismatch"
assert len(written) == 147, f"expected 147 chars, got {len(written)}"
mode = stat.S_IMODE(os.stat(path).st_mode)
assert mode == 0o644, f"expected mode 0644, got {oct(mode)}"
