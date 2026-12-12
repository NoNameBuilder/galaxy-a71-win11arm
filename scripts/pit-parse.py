#!/usr/bin/env python3
"""Tolerant heimdall print-pit BOOT-size scanner (host-only, stdlib).

Real print-pit format is UNKNOWN in this repo: no recorded sample exists,
only the failed-connection log tmp/phase-flash-pit.txt and the invented
fixture shape in scripts/test-pit.py (see PITPARSE-AUDIT.md). So this is a
documented tolerant line-scan, not a strict block parser.

Rules (priority order):
  1. Exact name-field line: `Name: BOOT` / `Partition Name: BOOT`
     (case-insensitive value, whole token). Size = first large-int token
     after the name on the same line, else a labelled Block Count /
     Partition Block Size/Count (2nd int) / size line in following lines
     until next Entry/Name, else first large-int there; last-resort
     labelled count earlier in same Entry block.
  2. Else any line with standalone token `boot` (case-insensitive;
     tokens split on non-alnum/underscore, so `boot_0`, `bootloader`
     never match) + first large-int token after it on same line.
Large-int: pure digit/comma token (optional letter suffix kept in raw
token) with value >= 1000. Labelled Block Count accepts any value.
Strict token edges (adjacent, no space): a token touching `-`/`+`, a
decimal point, or a non-ASCII alnum is skipped, so `-16384`, `+16384`,
`16384.0` never GO; digit runs over 20 digits are skipped (PIT counts
are u32-sized; fail-closed). Scan bounded: first 100k lines, 16-line
forward/backward windows, so repeated-BOOT hostile files end rc2 fast.
Success prints raw token, parsed int, boot line verbatim.
Absent/unreadable: `BOOT-SIZE-NOT-FOUND`, exit 2. Binary junk safe.
Exit: 0 found, 2 not found.
"""
import re
import sys
from functools import lru_cache
from pathlib import Path

LARGE = 1000  # ponytail: skips ids/block-size 512; labelled counts bypass
MAX_DIGITS = 20  # ponytail: PIT counts are u32; >20 digits = lie, fail-closed rc2
MAX_LINES = 100000  # ponytail: real dumps are tens of entries; cap keeps hostile files fast, overflow lines fail-closed
TOKEN_RE = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_,]*")
NAME_RE = re.compile(r"(?i)\b(?:partition\s+)?name\s*:\s*([A-Za-z0-9_\-]+)")
ENTRY_RE = re.compile(r"(?i)^[\s\-]*entry\s*#\d+\b")  # upstream: --- Entry #N ---
BLOCK_COUNT_RE = re.compile(r"(?i)\bblock\s*count\b")
SIZE_COUNT_RE = re.compile(r"(?i)\bpartition\s+block\s+size\s*/\s*count\b")
OTHER_PARTS = {"recovery", "system", "userdata", "bootloader"}


def token_value(tok):
    if not tok or not "0" <= tok[0] <= "9":
        return None
    m = re.match(r"^([0-9][0-9,]*)([A-Za-z]*)$", tok)
    if not m:
        return None
    digits = m.group(1).replace(",", "")
    if len(digits) > MAX_DIGITS:
        return None
    return int(digits)


def _bad_edge(text, m):
    """True if token at m touches a sign/decimal/non-ASCII-alnum edge,
    e.g. `-16384`, `16384.0`, `16384<fullwidth-digit>` (tokenizer splits)."""
    s, e = m.start(), m.end()
    if s > 0 and (text[s - 1] in "-+." or text[s - 1].isalnum()):
        return True
    if e < len(text):
        c = text[e]
        if c in "-+" or c.isalnum():
            return True
        if c == "." and e + 1 < len(text) and text[e + 1].isdigit():
            return True
    return False


@lru_cache(maxsize=8192)
def first_large_int(text, start=0):
    """(raw_token, int) of first token at/after start with value>=LARGE."""
    for m in TOKEN_RE.finditer(text, start):
        v = token_value(m.group(0))
        if v is not None and v >= LARGE and not _bad_edge(text, m):
            return m.group(0), v
    return None


@lru_cache(maxsize=8192)
def labelled_int(line):
    """Int from a labelled count/size line, else None. For
    'Partition Block Size/Count: <bs> / <bc>' return the 2nd int."""
    if re.search(r"(?i)\bobsolete\b", line):
        return None  # upstream File Size/Offset (Obsolete) is not size
    if SIZE_COUNT_RE.search(line):
        tail = line.split(":", 1)[-1]
        vals = []
        for m in TOKEN_RE.finditer(tail):
            v = token_value(m.group(0))
            if v is not None and not _bad_edge(tail, m):
                vals.append((m.group(0), v))
        if len(vals) >= 2:
            return vals[1]
        return None
    if re.search(r"(?i)\bblock\s*size\b", line):
        return None  # block size (e.g. 512) is not partition size
    if BLOCK_COUNT_RE.search(line) or re.search(
            r"(?i)\b(?:partition\s+)?(?:size|bytes|sectors)\b", line):
        tail = line.split(":", 1)[-1] if ":" in line else line
        for m in TOKEN_RE.finditer(tail):
            v = token_value(m.group(0))
            if v is not None and not _bad_edge(tail, m):
                return m.group(0), v
    return None


def forward_size(lines, idx, limit=16):
    """Size (raw,int,line) in lines after idx, until next Entry/Name."""
    large = None
    for j in range(idx + 1, min(len(lines), idx + 1 + limit)):
        line = lines[j]
        if ENTRY_RE.match(line) or NAME_RE.search(line):
            break
        lab = labelled_int(line)
        if lab:
            return lab[0], lab[1], line
        if large is None:
            hit = first_large_int(line)
            if hit:
                large = (hit[0], hit[1], line)
    if large:
        return large
    return None


def backward_labelled(lines, idx, limit=16):
    """Last-resort: labelled count since last Entry # before idx."""
    for j in range(idx - 1, max(-1, idx - 1 - limit), -1):
        if ENTRY_RE.match(lines[j]):
            break
        lab = labelled_int(lines[j])
        if lab:
            return lab[0], lab[1], lines[j]
    return None


def find_boot(text):
    lines = text.splitlines()[:MAX_LINES]
    # Pass 1: exact name-field match (BOOT_0/BOOTLOADER excluded).
    for i, line in enumerate(lines):
        m = NAME_RE.search(line)
        if not m or m.group(1).casefold() != "boot":
            continue
        hit = first_large_int(line, m.end())
        if hit:
            return hit[0], hit[1], line, line
        fwd = forward_size(lines, i)
        if fwd:
            return fwd[0], fwd[1], line, fwd[2]
        back = backward_labelled(lines, i)
        if back:
            return back[0], back[1], line, back[2]
    # Pass 2: standalone `boot` token, int after it on same line;
    # bare `boot` line may use next labelled/large line (not other part).
    for i, line in enumerate(lines):
        pos = next((t.end() for t in TOKEN_RE.finditer(line)
                    if t.group(0).casefold() == "boot"), None)
        if pos is None:
            continue
        hit = first_large_int(line, pos)
        if hit:
            return hit[0], hit[1], line, line
        for j in range(i + 1, min(len(lines), i + 4)):
            nxt = lines[j]
            if ENTRY_RE.match(nxt) or NAME_RE.search(nxt):
                break
            if any(t.group(0).casefold() in OTHER_PARTS
                   for t in TOKEN_RE.finditer(nxt)):
                break
            lab = labelled_int(nxt)
            if lab:
                return lab[0], lab[1], line, nxt
            hit = first_large_int(nxt)
            if hit:
                return hit[0], hit[1], line, nxt
    return None


def main(argv):
    if len(argv) != 2:
        print("usage: pit-parse.py <print-pit.txt>", file=sys.stderr)
        print("BOOT-SIZE-NOT-FOUND", file=sys.stderr)
        return 2
    try:
        raw = Path(argv[1]).read_bytes()
    except OSError as e:
        print(f"BOOT-SIZE-NOT-FOUND :: unreadable input: {e}")
        print("BOOT-SIZE-NOT-FOUND", file=sys.stderr)
        return 2
    text = raw.decode("utf-8", errors="replace")
    found = find_boot(text)
    if not found:
        print("BOOT-SIZE-NOT-FOUND")
        print("BOOT-SIZE-NOT-FOUND", file=sys.stderr)
        return 2
    raw_tok, value, boot_line, size_line = found
    print(f"BOOT raw_token={raw_tok} parsed_int={value}")
    print(f"BOOT line: {boot_line}")
    if size_line != boot_line:
        print(f"BOOT size_line: {size_line}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
