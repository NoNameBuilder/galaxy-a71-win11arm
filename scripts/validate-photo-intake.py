#!/usr/bin/env python3
"""validate-photo-intake.py — PHOTO-INTAKE.md completeness check.

Usage: validate-photo-intake.py [PATH]
Default PATH: PHOTO-INTAKE.md in repo root = parent of this script's
directory (Path(__file__).resolve().parent.parent / "PHOTO-INTAKE.md").

Required fields (28): 26 derived from PHOTO-INTAKE.md's own labels
(§1 flash record, §2 screen transcription, §3 tick-one outcome class,
footer photo/transcribed lines, §5 stage-3 sub-branches) PLUS 2
outcome-critical fields with no label in the file, required anyway:
(c) `DXE Heap` line seen? and (e2) photo file ref (the Y/N half of (e)
is the file's "Photo taken whole top to bottom" label). Criticals
(a) Img flashed, (b) Exact last line + Any line with ASSERT, and
(d) `MemoryBaseAddress=` line already exist as file labels.

A field is filled iff its label is present and the captured value is
non-empty, contains no ____ blank and no unresolved yes/no choice, and
is not a placeholder token (see PLACEHOLDERS). ASSERT additionally
accepts a bare "none"; MemoryBaseAddress=/Exception-at accept a bare
"no". Outcome class is filled iff at least one §3 box is [x].

rc0 INTAKE-COMPLETE (all filled), rc1 INTAKE-INCOMPLETE (MISSING: list),
rc2 INTAKE-ERROR (missing/unreadable/oversize file or bad usage). No traceback.
"""
import re
import sys
from pathlib import Path
from stat import S_ISREG

# ponytail: resource caps bound read/regex work (real intake ~4KiB, longest
# template line 259 chars); raise if real intakes grow past these ceilings.
MAX_FILE_BYTES = 2 * 1024 * 1024
MAX_LINE_CHARS = 1024

PLACEHOLDERS = {"", "tbd", "todo", "t.b.d.", "—", "-", "____", "pending", "xxx"}

# (name, regex, mode) — mode: plain | pair | assert | noyes | ticked
FIELDS = [
    ("Date/time", r"Date/time:\s*([^\n]+)", "plain"),
    ("Img flashed (name)", r"Img flashed \(name \+ sha-prefix, ASSETS table\):\s*([^\n]+?)(?:\s*/\s*sha256 prefix:|\n|$)", "plain"),
    ("sha256 prefix", r"sha256 prefix:\s*([^\n]+)", "plain"),
    ("BOOT size from pit-parse", r"BOOT size from pit-parse:\s*([^\n(]+)", "plain"),
    ("heimdall rc", r"heimdall rc:\s*([^\n(]+)", "plain"),
    ("BOOT upload successful", r"`BOOT upload successful`:\s*([^\n)]+)", "plain"),
    ("img size ≤ BOOT size checked", r"img size ≤ BOOT size checked:\s*([^\n—]+)", "plain"),
    ("Exact first line", r"Exact first line:\s*([^\n]+)", "plain"),
    ("Exact last line", r"Exact last line:\s*([^\n]+)", "plain"),
    ("Any line with ASSERT", r"Any line with ASSERT:\s*([^\n]+)", "assert"),
    ("MemoryBaseAddress= line", r"`MemoryBaseAddress=` line:\s*([^\n]+)", "noyes"),
    ("Exception at line", r"`Exception at` line:\s*([^\n]+)", "noyes"),
    ("Screen blank or frozen", r"Screen blank or frozen:\s*([^\n—]+)", "plain"),
    ("blank lines before last line", r"blank lines before last line:\s*([^\n]+)", "plain"),
    ("Outcome class ticked (§3 A/B/C/D)", r"", "ticked"),
    ("Photo taken whole top to bottom", r"Photo taken whole top to bottom:\s*([^\n—]+)", "plain"),
    ("bottom line cut off", r"bottom line cut off:\s*([^\n]+)", "plain"),
    ("Transcribed all visible lines", r"Transcribed all visible lines:\s*([^\n]+)", "plain"),
    ("A2 pristine same-hang", r"A2 pristine same-hang:\s*([^\n—]+?) —.*?candidate ASSERT verbatim:\s*([^\n]+)", "pair"),
    ("A1a seclog pass", r"A1a seclog pass:\s*([^\n—]+?) —.*?present:\s*([^\n]+)", "pair"),
    ("A1b seclog same-hang", r"A1b seclog same-hang:\s*([^\n—]+?) —.*?verbatim \+ sec_log:\s*([^\n]+)", "pair"),
    ("B1 memmaprev pass", r"B1 memmaprev pass:\s*([^\n—]+?) —.*?present:\s*([^\n]+)", "pair"),
    ("B2 memmaprev same-hang", r"B2 memmaprev same-hang:\s*([^\n—]+?) —.*?candidate ASSERT verbatim:\s*([^\n]+)", "pair"),
    ("R08-split next-step record", r"R08-split next-step.*?record:\s*([^\n]+)", "plain"),
    ("R11-split next-step record", r"R11-split next-step.*?record:\s*([^\n]+)", "plain"),
    ("R09-split next-step record", r"R09-split next-step.*?record:\s*([^\n]+)", "plain"),
    ("DXE Heap line seen? [critical (c), no file label]", r"DXE Heap[^\n]*?:\s*([^\n]+)", "plain"),
    ("Photo file ref [critical (e), no file label]", r"(?i)photo file(?: ref)?[^\n]*?:\s*([^\n]+)", "plain"),
]

# label-presence anchors for the outcome-critical coverage report
CRITICAL = [
    ("(a) image flashed", r"Img flashed"),
    ("(b) exact screen/assert text", r"Exact last line:|Any line with ASSERT:"),
    ("(c) DXE Heap line seen?", r"DXE Heap[^\n]*?:"),
    ("(d) MemoryBaseAddress= line", r"`MemoryBaseAddress=` line:"),
    ("(e) photo taken Y/N + file ref", r"Photo taken whole top to bottom:"),
]


def is_filled(value):
    v = (value or "").strip().strip("`").strip()
    if not v or "____" in v or re.search(r"_{3,}", v):
        return False
    if re.search(r"\byes/no\b", v, re.I):
        return False
    toks = [t.strip("`,;:.()") for t in v.lower().split()]
    toks = [t for t in toks if t]
    if toks and all(t in PLACEHOLDERS for t in toks):
        return False
    return v.lower() not in PLACEHOLDERS


def field_filled(text, pat, mode):
    if mode == "ticked":
        return bool(re.search(r"^- \[[xX]\]", text, re.M))
    m = re.search(pat, text)
    if not m:
        return False
    if mode == "plain":
        return is_filled(m.group(1))
    if mode == "pair":
        return is_filled(m.group(1)) and is_filled(m.group(2))
    if mode == "assert":
        raw = m.group(1).strip()
        if raw == "none":
            return True
        if "verbatim:" in raw:
            return is_filled(raw.split("verbatim:", 1)[1])
        return is_filled(raw)
    if mode == "noyes":
        raw = m.group(1).strip()
        if re.fullmatch(r"no", raw, re.I):
            return True
        if "verbatim:" in raw:
            return is_filled(raw.split("verbatim:", 1)[1])
        return False
    return False


def main(argv):
    try:
        sys.stdout.reconfigure(errors="backslashreplace")
    except Exception:
        pass
    if len(argv) > 2:
        print("INTAKE-ERROR: usage: validate-photo-intake.py [PATH]")
        return 2
    if len(argv) == 2:
        path = Path(argv[1])
    else:
        path = Path(__file__).resolve().parent.parent / "PHOTO-INTAKE.md"
    try:
        st = path.stat()
    except FileNotFoundError:
        print(f"INTAKE-ERROR: file not found: {path}")
        return 2
    except OSError as exc:
        print(f"INTAKE-ERROR: cannot read {path}: {exc.strerror if hasattr(exc,'strerror') and exc.strerror else exc}")
        return 2
    if not S_ISREG(st.st_mode):
        print(f"INTAKE-ERROR: not a regular file: {path}")
        return 2
    if st.st_size > MAX_FILE_BYTES:
        print(f"INTAKE-ERROR: file too large: {path} ({st.st_size} bytes > {MAX_FILE_BYTES})")
        return 2
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"INTAKE-ERROR: file not found: {path}")
        return 2
    except (OSError, UnicodeDecodeError) as exc:
        print(f"INTAKE-ERROR: cannot read {path}: {exc.strerror if hasattr(exc,'strerror') and exc.strerror else exc}")
        return 2
    longest = max((len(line) for line in text.split("\n")), default=0)
    if longest > MAX_LINE_CHARS:
        print(f"INTAKE-ERROR: line too long: {path} ({longest} chars > {MAX_LINE_CHARS})")
        return 2

    missing = [name for name, pat, mode in FIELDS if not field_filled(text, pat, mode)]
    cov = "; ".join(f"{name}={'label-present' if re.search(p, text) else 'label-absent'}"
                    for name, p in CRITICAL)
    if missing:
        print("INTAKE-INCOMPLETE")
        for name in missing:
            print(f"MISSING: {name}")
        print(f"COVERAGE: {cov}")
        return 1
    print("INTAKE-COMPLETE")
    print(f"COVERAGE: {cov}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
