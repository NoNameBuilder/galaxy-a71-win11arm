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

A field is filled iff its label is present at its template position
(line-start, or the template's mid-line separator for second slots)
and the captured value is on the same line, non-empty, contains no
____ blank and no unresolved yes/no choice, and is not a placeholder
token (see PLACEHOLDERS). ASSERT additionally accepts a bare "none";
MemoryBaseAddress=/Exception-at accept a bare "no". Outcome class is
filled iff exactly one §3 A/B/C/D box is [x] (tick one, §3 heading).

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

PLACEHOLDERS = {"", "tbd", "todo", "t.b.d.", "t.b.d", "—", "-", "--", "–",
                "____", "pending", "xxx", "xx", "xxxx", "x", "n/a", "na",
                "n.a.", "n.a", "unknown", "not-checked", "unchecked", "y/n"}

# ponytail: labels anchored at template positions (line-start, or the
# template separator for second slots on a shared line); values same-line
# ([ \t]* not \s*) so an EOL blank cannot capture the next line.
_LS = r"^[ \t\ufeff]*-?[ \t]*"
_MID_SLASH = r"(?:^[ \t\ufeff]*-?[ \t]*|/[ \t]+)"
_MID_SEMI = r"(?:^[ \t\ufeff]*-?[ \t]*|;[ \t]*)"
_MID_DASH = r"(?:^[ \t\ufeff]*-?[ \t]*|—[ \t]+)"

# (name, regex, mode) — mode: plain | pair | assert | noyes | ticked
FIELDS = [
    ("Date/time", _LS + r"Date/time:[ \t]*([^\n]+)", "plain"),
    ("Img flashed (name)", _LS + r"Img flashed \(name \+ sha-prefix, ASSETS table\):[ \t]*([^\n]+?)(?:[ \t]*/[ \t]*sha256 prefix:)", "plain"),
    ("sha256 prefix", _MID_SLASH + r"sha256 prefix:[ \t]*([^\n]+)", "plain"),
    ("BOOT size from pit-parse", _LS + r"BOOT size from pit-parse:[ \t]*([^\n(]+)", "plain"),
    ("heimdall rc", _LS + r"heimdall rc:[ \t]*([^\n(]+)", "plain"),
    ("BOOT upload successful", _MID_SEMI + r"`BOOT upload successful`:[ \t]*([^\n)]+)", "plain"),
    ("img size ≤ BOOT size checked", _LS + r"img size ≤ BOOT size checked:[ \t]*([^\n—]+)", "plain"),
    ("Exact first line", _LS + r"Exact first line:[ \t]*([^\n]+)", "plain"),
    ("Exact last line", _LS + r"Exact last line:[ \t]*([^\n]+)", "plain"),
    ("Any line with ASSERT", _LS + r"Any line with ASSERT:[ \t]*([^\n]+)", "assert"),
    ("MemoryBaseAddress= line", _LS + r"`MemoryBaseAddress=` line:[ \t]*([^\n]+)", "noyes"),
    ("Exception at line", _LS + r"`Exception at` line:[ \t]*([^\n]+)", "noyes"),
    ("Screen blank or frozen", _LS + r"Screen blank or frozen:[ \t]*([^\n—]+)", "plain"),
    ("blank lines before last line", _MID_DASH + r"blank lines before last line:[ \t]*([^\n]+)", "plain"),
    ("Outcome class ticked (§3 A/B/C/D)", r"", "ticked"),
    ("Photo taken whole top to bottom", _LS + r"Photo taken whole top to bottom:[ \t]*([^\n—]+)", "plain"),
    ("bottom line cut off", _MID_DASH + r"bottom line cut off:[ \t]*([^\n]+)", "plain"),
    ("Transcribed all visible lines", _LS + r"Transcribed all visible lines:[ \t]*([^\n]+)", "plain"),
    ("A2 pristine same-hang", _LS + r"A2 pristine same-hang:[ \t]*([^\n—]+?) —.*?candidate ASSERT verbatim:[ \t]*([^\n]+)", "pair"),
    ("A1a seclog pass", _LS + r"A1a seclog pass:[ \t]*([^\n—]+?) —.*?present:[ \t]*([^\n]+)", "pair"),
    ("A1b seclog same-hang", _LS + r"A1b seclog same-hang:[ \t]*([^\n—]+?) —.*?verbatim \+ sec_log:[ \t]*([^\n]+)", "pair"),
    ("B1 memmaprev pass", _LS + r"B1 memmaprev pass:[ \t]*([^\n—]+?) —.*?present:[ \t]*([^\n]+)", "pair"),
    ("B2 memmaprev same-hang", _LS + r"B2 memmaprev same-hang:[ \t]*([^\n—]+?) —.*?candidate ASSERT verbatim:[ \t]*([^\n]+)", "pair"),
    ("R08-split next-step record", _LS + r"R08-split next-step.*?record:[ \t]*([^\n]+)", "plain"),
    ("R11-split next-step record", _LS + r"R11-split next-step.*?record:[ \t]*([^\n]+)", "plain"),
    ("R09-split next-step record", _LS + r"R09-split next-step.*?record:[ \t]*([^\n]+)", "plain"),
    ("DXE Heap line seen? [critical (c), no file label]", r"DXE Heap[^\n]*?:[ \t]*([^\n]+)", "plain"),
    ("Photo file ref [critical (e), no file label]", r"(?i)photo file(?: ref)?[^\n]*?:[ \t]*([^\n]+)", "plain"),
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
    if not re.search(r"[0-9A-Za-z]", v):
        return False
    if re.search(r"\byes(?:\s*/\s*|\s+or\s+)no\b", v, re.I):
        return False
    toks = [t.strip("`,;:.()") for t in v.lower().split()]
    toks = [t for t in toks if t]
    if toks and all(t in PLACEHOLDERS for t in toks):
        return False
    return v.lower() not in PLACEHOLDERS


def ticked_ok(text):
    starts = [m.start() for m in re.finditer(
        r"^(?:#{1,6}\s*\*{0,2}\s*3[.)]|\*\*§\s*3\*\*|§\s*3[.)])", text, re.M)]
    if not starts:
        return False
    s = starts[0]
    m4 = re.search(r"^(?:#{1,6}\s*\*{0,2}\s*4[.)]|\*\*§\s*4\*\*|§\s*4[.)])",
                   text[s:], re.M)
    section = text[s:s + m4.start()] if m4 else text[s:]
    return len(re.findall(r"^- \[[xX]\]\s*\([A-D]\)", section, re.M)) == 1


def field_filled(text, pat, mode):
    if mode == "ticked":
        return ticked_ok(text)
    m = re.search(pat, text, re.M)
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

    # ponytail: first form block wins; a second ## 1 heading starts a
    # duplicate copy — ignore everything from there on.
    starts1 = [m.start() for m in re.finditer(
        r"^(?:#{1,6}\s*\*{0,2}\s*1[.)]|\*\*§\s*1\*\*)", text, re.M)]
    if len(starts1) > 1:
        text = text[:starts1[1]]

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
