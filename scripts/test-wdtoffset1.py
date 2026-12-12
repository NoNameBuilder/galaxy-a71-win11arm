#!/usr/bin/env python3
"""WDTOFFSET1 harness (stdlib only, read-only trees, nice -n 10, <=30s).

Live re-grep: APSS_WDT_OFFSET / APSS_WDT_ENABLE_OFFSET scoped to
RennellPkg+SiliciumPkg+hakios; PlatformSec.c:11 quoted include ->
PlatformRegisters.h defines :7 (0x10000) / :12 (0x8); bare 0x17c10008
sites; mpss.c token count. Hash spot before/after in-run.
--seed: scratch copy of PlatformRegisters.h in tmp/phase-wdtoffset1/,
0x10000->0x10001 flip, must FAIL rc1. Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-wdtoffset1"
SEC = Path("/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformSec.c")
MPSS = Path("/home/signalss/a71/hakios/drivers/board/mpss.c")
SCOPES = {
    "RennellPkg": Path("/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg"),
    "SiliciumPkg": Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg"),
    "hakios": Path("/home/signalss/a71/hakios"),
}
TOKENS = ("APSS_WDT_OFFSET", "APSS_WDT_ENABLE_OFFSET")
fails = []

def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok

def lines_of(p):
    return Path(p).read_text(errors="ignore").splitlines()

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def scan_scope(root):
    """Walk text files (skip NUL-in-first-4096 binary); sorted deterministic."""
    files = lines = 0
    hits = {t: [] for t in TOKENS}          # (path, lineno, stripped)
    bare08, bare00, plus8 = [], [], []
    for dirpath, dirs, filenames in os_walk(root):
        for fn in sorted(filenames):
            p = Path(dirpath) / fn
            try:
                data = p.read_bytes()
            except OSError:
                continue
            if b"\x00" in data[:4096]:
                continue
            files += 1
            text = data.decode("utf-8", errors="ignore")
            for i, line in enumerate(text.splitlines(), 1):
                lines += 1
                for t in TOKENS:
                    if t in line:
                        hits[t].append((str(p), i, line.strip()))
                low = line.lower()
                if "17c10008" in low:
                    bare08.append((str(p), i, line.strip()))
                if "0x17c10000" in low:
                    bare00.append((str(p), i, line.strip()))
                if re.search(r"17c10000\s*\+\s*0x0*8\b", line, re.I):
                    plus8.append((str(p), i, line.strip()))
    return {"files": files, "lines": lines, "hits": hits,
            "bare08": bare08, "bare00": bare00, "plus8": plus8}

def os_walk(root):
    import os
    for dirpath, dirs, filenames in os.walk(root):
        dirs.sort()
        yield dirpath, dirs, filenames

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    if not SEC.exists():
        print(f"BLOCKED  absent {SEC}")
        return 2
    sl = lines_of(SEC)
    check("SEC EOF ==40 lines", len(sl) == 40, str(len(sl)))
    check("SEC :6 <Library/IoLib.h>", sl[5].strip() == "#include <Library/IoLib.h>", sl[5].strip())
    check("SEC :7 <Library/PlatformSecLib.h>", sl[6].strip() == "#include <Library/PlatformSecLib.h>", sl[6].strip())
    check("SEC :8 <Library/MemoryMapHelperLib.h>", sl[7].strip() == "#include <Library/MemoryMapHelperLib.h>", sl[7].strip())
    check("SEC :11 quoted PlatformRegisters.h", sl[10].strip() == '#include "PlatformRegisters.h"', sl[10].strip())
    check("SEC :26 MmioWrite32 QTimerRegion.Address+APSS_WDT_OFFSET+APSS_WDT_ENABLE_OFFSET",
          sl[25].strip() == "MmioWrite32 (QTimerRegion.Address + APSS_WDT_OFFSET + APSS_WDT_ENABLE_OFFSET, 0x0);", sl[25].strip())
    # Resolve quoted include from same directory as PlatformSec.c
    m = re.search(r'#include\s+"([^"]+)"', sl[10])
    inc_name = m.group(1) if m else ""
    hdr = SEC.parent / inc_name if inc_name else Path("")
    print(f"INCLUDE-RESOLVE  SEC:{SEC} :11 -> {inc_name!r} -> {hdr}")
    check("include resolves to PlatformRegisters.h beside SEC",
          inc_name == "PlatformRegisters.h" and hdr.exists()
          and hdr == SEC.parent / "PlatformRegisters.h", str(hdr))
    if not hdr.exists() or not MPSS.exists():
        print(f"BLOCKED  absent hdr/mp {hdr} {MPSS}")
        return 2
    h0 = {p: sha(p) for p in (SEC, hdr, MPSS)}
    for p in (SEC, hdr, MPSS):
        print(f"HASH  {p.name} {h0[p]} {p}")
    target_hdr = hdr
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed-PlatformRegisters.h"
        seed.write_text(hdr.read_text(errors="ignore").replace("0x10000", "0x10001", 1))
        target_hdr = seed
        print(f"SEED  scratch copy {seed} 0x10000->0x10001")
    rl = lines_of(target_hdr)
    check("HDR :7 APSS_WDT_OFFSET 0x10000 (MATCH)",
          rl[6].strip() == "#define APSS_WDT_OFFSET                  0x10000", rl[6].strip())
    check("HDR :12 APSS_WDT_ENABLE_OFFSET 0x8 (MATCH)",
          rl[11].strip() == "#define APSS_WDT_ENABLE_OFFSET           0x8", rl[11].strip())
    check("HDR :5/:10 watchdog comments",
          "WatchDog Timer Offset" in rl[4] and "WatchDog Timer Registers" in rl[9],
          rl[4].strip() + " | " + rl[9].strip())
    check("arith 0x17c00000+0x10000+0x8 == 0x17c10008",
          0x17C00000 + 0x10000 + 0x8 == 0x17C10008)
    # Scoped live grep (actual roots)
    exp_counts = {"RennellPkg": (2, 2), "SiliciumPkg": (0, 0), "hakios": (0, 0)}
    exp_bare00 = {"RennellPkg": 0, "SiliciumPkg": 0, "hakios": 3}
    scopes = {}
    for name, root in SCOPES.items():
        if not root.exists():
            print(f"BLOCKED  absent scope {name} {root}")
            return 2
        r = scan_scope(root)
        scopes[name] = r
        c0, c1 = len(r["hits"][TOKENS[0]]), len(r["hits"][TOKENS[1]])
        print(f"SCOPE {name} root={root} files_text={r['files']} lines={r['lines']} "
              f"APSS_WDT_OFFSET={c0} APSS_WDT_ENABLE_OFFSET={c1} "
              f"bare17c10008={len(r['bare08'])} bare0x17c10000={len(r['bare00'])} plus8={len(r['plus8'])}")
        for t in TOKENS:
            for (p, ln, txt) in r["hits"][t]:
                print(f"HIT {t} {p}:{ln} {txt}")
        for (p, ln, txt) in r["bare00"]:
            print(f"BARE00 {p}:{ln} {txt}")
        check(f"{name} token counts APSS_WDT_OFFSET/APSS_WDT_ENABLE_OFFSET == {exp_counts[name]}",
              (c0, c1) == exp_counts[name], f"actual=({c0},{c1})")
        check(f"{name} bare 17c10008 ==0 and plus8 expr ==0",
              len(r["bare08"]) == 0 and len(r["plus8"]) == 0,
              f"bare08={len(r['bare08'])} plus8={len(r['plus8'])}")
        check(f"{name} 0x17c10000 lines == {exp_bare00[name]}",
              len(r["bare00"]) == exp_bare00[name], f"actual={len(r['bare00'])}")
    # Definition sites: exactly one #define per token, live in Rennell header
    all_hits = [(t, h) for name in SCOPES for t in TOKENS for h in scopes[name]["hits"][t]]
    defs = [(t, h) for (t, h) in all_hits if h[2].startswith("#define")]
    uses = [(t, h) for (t, h) in all_hits if not h[2].startswith("#define")]
    print(f"DEFS total={len(defs)} USES total={len(uses)}")
    for (t, (p, ln, txt)) in defs:
        print(f"DEF {t} {p}:{ln} {txt}")
    for (t, (p, ln, txt)) in uses:
        print(f"USE {t} {p}:{ln} {txt}")
    exp_def = {TOKENS[0]: (str(hdr), 7), TOKENS[1]: (str(hdr), 12)}
    check("exactly 1 define per token, at resolved header :7/:12",
          len(defs) == 2 and all(exp_def[t] == (h[0], h[1]) for (t, h) in defs),
          str([(t, h[0], h[1]) for (t, h) in defs]))
    check("non-define uses ==2 token hits on 1 line (PlatformSec.c:26)",
          len(uses) == 2 and all(h[0] == str(SEC) and h[1] == 26 for (t, h) in uses),
          str([(t, h[0], h[1]) for (t, h) in uses]))
    # mpss.c re-verify token count only (QTIMERSEC1 class)
    mtext = MPSS.read_text(errors="ignore")
    check("MPSS APSS_WDT_* token count ==0 and 17c10008 ==0 (token count only)",
          mtext.count("APSS_WDT_OFFSET") == 0 and mtext.count("APSS_WDT_ENABLE_OFFSET") == 0
          and "17c10008" not in mtext.lower(),
          f"counts=({mtext.count('APSS_WDT_OFFSET')},{mtext.count('APSS_WDT_ENABLE_OFFSET')})")
    h1 = {p: sha(p) for p in (SEC, hdr, MPSS)}
    for p in (SEC, hdr, MPSS):
        print(f"HASH-AFTER  {p.name} {h1[p]}")
    check("hash spot stable in-run (read-only trees)", h0 == h1)
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={len(fails)} seed={args.seed}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
