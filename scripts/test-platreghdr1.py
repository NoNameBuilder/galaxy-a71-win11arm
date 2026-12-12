#!/usr/bin/env python3
"""PLATREGHDR1 harness (stdlib only, read-only, nice -n 10, <=30s).

Live re-read PlatformRegisters.h: full #define census (line/name/value),
APSS/WDT/GIC/QTIMER subset, prefix classes, non-define class counts.
--seed: scratch copy in tmp/phase-platreghdr1/, 0x10000->0x10001, must FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-platreghdr1"
HDR = Path("/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformRegisters.h")
EXPECTED_SHA = "fb69529388f7f12d405e708a993571d50a2ae28facfa153433bca7a15f162386"
EXPECTED_DEFS = [
    (2, "_PLATFORM_REGISTERS_H_", "", "#define _PLATFORM_REGISTERS_H_"),
    (7, "APSS_WDT_OFFSET", "0x10000", "#define APSS_WDT_OFFSET                  0x10000"),
    (12, "APSS_WDT_ENABLE_OFFSET", "0x8", "#define APSS_WDT_ENABLE_OFFSET           0x8"),
]
DEF_RE = re.compile(r"^\s*#define\s+(\S+)(?:\s+(.*\S))?\s*$")
TOKENS = ("APSS", "WDT", "GIC", "QTIMER")
fails = []

def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def parse_defs(lines):
    out = []
    for i, raw in enumerate(lines, 1):
        m = DEF_RE.match(raw)
        if m:
            out.append((i, m.group(1), (m.group(2) or "").strip(), raw))
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    if not HDR.exists():
        print(f"BLOCKED  absent {HDR}")
        return 2
    h0 = sha(HDR)
    print(f"HASH  PlatformRegisters.h {h0} {HDR}")
    target = HDR
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed-PlatformRegisters.h"
        seed.write_text(HDR.read_text(errors="ignore").replace("0x10000", "0x10001", 1))
        target = seed
        print(f"SEED  scratch copy {seed} 0x10000->0x10001")
    lines = target.read_text(errors="ignore").splitlines()
    print(f"HDR {target} lines={len(lines)}")
    for i, raw in enumerate(lines, 1):
        print(f"LINE {i}: {raw}")
    defs = parse_defs(lines)
    for (ln, name, val, raw) in defs:
        print(f"DEF {ln} {name} {val!r} {raw}")
    print(f"DEFCOUNT total={len(defs)} cap40={'OK' if len(defs)<=40 else 'OVER40'}")
    check("EOF lines ==14", len(lines) == 14, str(len(lines)))
    check("define count ==3 (<=40 cap, no truncation)", len(defs) == 3 and len(defs) <= 40, str(len(defs)))
    check("define table (line,name,value,verbatim) exact",
          defs == EXPECTED_DEFS, str([(d[0], d[1], d[2]) for d in defs]))
    # APSS-class subset: any token in name
    subset = [d for d in defs if any(t in d[1] for t in TOKENS)]
    for (ln, name, val, raw) in subset:
        print(f"APSSCLASS {ln} {name} {val}")
    check("APSS/WDT/GIC/QTIMER subset == APSS_WDT_OFFSET/APSS_WDT_ENABLE_OFFSET",
          [(d[0], d[1], d[2]) for d in subset] == [(7, "APSS_WDT_OFFSET", "0x10000"), (12, "APSS_WDT_ENABLE_OFFSET", "0x8")],
          str([(d[1], d[2]) for d in subset]))
    for t in TOKENS:
        c = sum(1 for d in defs if t in d[1])
        print(f"TOKEN {t} count={c}")
    check("token counts APSS=2 WDT=2 GIC=0 QTIMER=0",
          [sum(1 for d in defs if t in d[1]) for t in TOKENS] == [2, 2, 0, 0])
    # Prefix classes for all defines; other substantive register-base defines
    def prefix(name):
        parts = name.lstrip("_").split("_")
        return parts[0] if parts else ""
    prefixes = Counter(prefix(d[1]) for d in defs)
    print(f"PREFIXES {dict(sorted(prefixes.items()))}")
    check("prefix counts APSS=2 PLATFORM=1", dict(prefixes) == {"APSS": 2, "PLATFORM": 1}, str(dict(prefixes)))
    others = [d for d in defs if d[1] != "_PLATFORM_REGISTERS_H_" and not any(t in d[1] for t in TOKENS)]
    print(f"OTHER-SUBSTANTIVE defines={len(others)} {others}")
    check("other substantive (non-guard, non-APSS-class) defines ==0", len(others) == 0)
    # Non-define class counts
    nondef = [(i, r) for i, r in enumerate(lines, 1) if not DEF_RE.match(r)]
    guard = [x for x in nondef if x[1].strip().startswith(("#ifndef", "#ifdef", "#endif"))]
    comment = [x for x in nondef if x[1].strip().startswith("//") or x[1].strip().startswith("/*") or x[1].strip().startswith("*")]
    typedef = [x for x in nondef if "typedef" in x[1]]
    blank = [x for x in nondef if not x[1].strip()]
    other = [x for x in nondef if x not in guard and x not in comment and x not in typedef and x not in blank]
    print(f"NONDEFINE total={len(nondef)} guard={len(guard)} comment={len(comment)} typedef={len(typedef)} blank={len(blank)} other={len(other)}")
    print(f"GUARD {[x[0] for x in guard]} COMMENT {[x[0] for x in comment]} TYPEDEF {[x[0] for x in typedef]} BLANK {[x[0] for x in blank]} OTHER {[x[0] for x in other]}")
    check("non-define classes guard=2 comment=6 typedef=0 blank=3 other=0",
          (len(guard), len(comment), len(typedef), len(blank), len(other)) == (2, 6, 0, 3, 0),
          f"({len(guard)},{len(comment)},{len(typedef)},{len(blank)},{len(other)})")
    check("accounting defines3+guard2+comment6+typedef0+blank3+other0 == EOF14",
          len(defs) + len(nondef) == len(lines) and len(lines) == 14)
    check("live header sha256 recorded expected", h0 == EXPECTED_SHA, h0)
    h1 = sha(HDR)
    print(f"HASH-AFTER  PlatformRegisters.h {h1}")
    check("hash spot stable in-run (read-only)", h0 == h1)
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={len(fails)} seed={args.seed}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
