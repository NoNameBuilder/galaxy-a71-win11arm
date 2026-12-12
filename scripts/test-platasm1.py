#!/usr/bin/env python3
"""PLATASM1 harness (stdlib only, read-only trees, nice -n 10, <=30s).

Live re-grep of PlatformAssemblyInitialize in scoped trees:
RennellPkg + SiliciumPkg (Sec/ is a subset of SiliciumPkg).
Asserts .S sha/size/lines + full 10 lines verbatim, definition site,
caller site (+-4 context, enclosing _ModuleEntryPoint), prototype site,
scope file/hit counts. --seed: scratch copy in tmp/phase-platasm1/,
PlatformAssemblyInitialize->PlatformAssemblyInitializ9 flip in the .S
copy, .S checks against seed copy must FAIL rc1. Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-platasm1"
TOKEN = "PlatformAssemblyInitialize"
RENNELL = Path("/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg")
SILICIUM = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg")
SEC = SILICIUM / "Sec"
S_FILE = RENNELL / "Library/PlatformSecLib/AArch64/PlatformHelper.S"
CALLER = SEC / "AArch64/ModuleEntryPoint.S"
HEADER = SILICIUM / "Include/Library/PlatformSecLib.h"
EXPECTED_SHA = "a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8"
S_LINES = [
    "//",
    "// Copyright (c) 2012-2013, ARM Limited. All rights reserved.",
    "// SPDX-License-Identifier: BSD-2-Clause-Patent",
    "//",
    "",
    "#include <AsmMacroLib.h>",
    "",
    "ASM_FUNC (PlatformAssemblyInitialize)",
    "  // Nothing to do Here.",
    "  ret",
]
CALLER_CTX = [  # lines 19..27 (+-4 around caller :23)
    "  // gSiliciumEntryArgHobGuid for UniXNURamDiskDxe.",
    "  mov   x19, x0",
    "",
    "  // Do Platform Specific Initialization",
    "  bl    ASM_PFX (PlatformAssemblyInitialize)",
    "",
    "  // Disable SPAN",
    "  EL1_OR_EL2 (x0)",
    "1:mrs   x0, sctlr_el1",
]
fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def lines_of(p):
    return Path(p).read_text(errors="ignore").splitlines()


def grep_scope(root):
    files, hits = [], []
    for p in sorted(Path(root).rglob("*")):
        if not p.is_file():
            continue
        files.append(p)
        try:
            lines = lines_of(p)
        except OSError:
            continue
        for i, l in enumerate(lines, 1):
            if TOKEN in l:
                hits.append((str(p), i, l.strip()))
    return files, hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for needed in (RENNELL, SILICIUM, SEC, S_FILE, CALLER, HEADER):
        if not needed.exists():
            print(f"BLOCKED  absent {needed}")
            return 2

    # Task 1: .S sha/size/lines + full verbatim (seed substitutes target copy)
    s_target = S_FILE
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        s_target = SCRATCH / "seed-PlatformHelper.S"
        s_target.write_text(
            S_FILE.read_text(errors="ignore").replace(
                "PlatformAssemblyInitialize", "PlatformAssemblyInitializ9"))
        print(f"SEED  scratch copy {s_target} PlatformAssemblyInitialize->PlatformAssemblyInitializ9")
    s_lines = lines_of(s_target)
    s_sha = sha(s_target)
    print(f"SFILE h0={sha(S_FILE)} size={S_FILE.stat().st_size} lines={len(lines_of(S_FILE))}")
    for i, l in enumerate(s_lines, 1):
        print(f"  S L{i}: {l!r}")
    check(".S sha256 MATCH a550e226...db8", s_sha == EXPECTED_SHA, s_sha)
    check(".S size==212 lines==10", (s_target.stat().st_size, len(s_lines)) == (212, 10),
          f"{s_target.stat().st_size}/{len(s_lines)}")
    check(".S full 10 lines verbatim", s_lines == S_LINES)
    check(".S sole label :8 ASM_FUNC (PlatformAssemblyInitialize)",
          len(s_lines) > 7 and s_lines[7] == "ASM_FUNC (PlatformAssemblyInitialize)",
          s_lines[7] if len(s_lines) > 7 else "<short>")
    check(".S token hits ==1 at :8",
          [(i + 1, l.strip()) for i, l in enumerate(s_lines) if TOKEN in l]
          == [(8, "ASM_FUNC (PlatformAssemblyInitialize)")],
          str([(i + 1, l) for i, l in enumerate(s_lines) if TOKEN in l]))

    # Task 2: scoped live re-grep (RennellPkg + SiliciumPkg; Sec subset)
    r_files, r_hits = grep_scope(RENNELL)
    s_files, s_hits = grep_scope(SILICIUM)
    sec_files, sec_hits = grep_scope(SEC)
    print(f"SCOPE RennellPkg files={len(r_files)} hits={len(r_hits)}")
    for h in r_hits:
        print(f"  HIT class=definition {h[0]}:{h[1]} {h[2]!r}")
    print(f"SCOPE SiliciumPkg files={len(s_files)} hits={len(s_hits)}")
    for h in s_hits:
        print(f"  HIT {h[0]}:{h[1]} {h[2]!r}")
    print(f"SCOPE Sec(subset of SiliciumPkg) files={len(sec_files)} hits={len(sec_hits)}")
    for h in sec_hits:
        print(f"  HIT {h[0]}:{h[1]} {h[2]!r}")
    check("scope file counts Rennell=7 SiliciumPkg=108 Sec=7",
          (len(r_files), len(s_files), len(sec_files)) == (7, 108, 7),
          f"{len(r_files)}/{len(s_files)}/{len(sec_files)}")
    defn = (str(S_FILE), 8, "ASM_FUNC (PlatformAssemblyInitialize)")
    comment = (str(CALLER), 17,
               "// callee-saved register; PlatformAssemblyInitialize and ArmEnableVFP may")
    caller_hit = (str(CALLER), 23, "bl    ASM_PFX (PlatformAssemblyInitialize)")
    check("RennellPkg hits == [(definition :8)]", r_hits == [defn], str(r_hits))
    check("Sec hits == [(comment :17),(caller bl :23)]",
          sec_hits == [comment, caller_hit], str(sec_hits))
    check("SiliciumPkg hits == 3 (comment/caller/prototype)",
          len(s_hits) == 3 and comment in s_hits and caller_hit in s_hits
          and (str(HEADER), 13, "PlatformAssemblyInitialize ();") in s_hits,
          str(s_hits))
    check("union scoped hits ==4 definition x1 caller x1 prototype x1 comment x1",
          len(r_hits) + len(s_hits) == 4, f"{len(r_hits)}+{len(s_hits)}")

    # Caller context: enclosing function + +-4 lines around :23
    c_lines = lines_of(CALLER)
    print(f"CALLER {CALLER} lines={len(c_lines)} sha256={sha(CALLER)}")
    for i in range(19, 28):
        print(f"  C L{i}: {c_lines[i-1]!r}")
    check("caller enclosing :15 ASM_FUNC (_ModuleEntryPoint)",
          len(c_lines) > 14 and c_lines[14] == "ASM_FUNC (_ModuleEntryPoint)",
          c_lines[14] if len(c_lines) > 14 else "<short>")
    check("caller +-4 context :19-:27 verbatim", c_lines[18:27] == CALLER_CTX,
          str(c_lines[18:27]))
    check("caller before SecEntry live (:23 bl < :63 ldr SecEntry < :70 blr)",
          len(c_lines) >= 70 and TOKEN in c_lines[22]
          and "SecEntry" in c_lines[62] and c_lines[69].strip() == "blr   x1",
          f"{c_lines[22].strip()!r} / {c_lines[62].strip()!r} / {c_lines[69].strip()!r}")

    # Task 3: prototype declaration site
    h_lines = lines_of(HEADER)
    print(f"HEADER {HEADER} lines={len(h_lines)} sha256={sha(HEADER)}")
    for i in range(9, 14):
        print(f"  H L{i}: {h_lines[i-1]!r}")
    check("prototype :13 PlatformAssemblyInitialize (); preceded VOID :12",
          len(h_lines) >= 13 and h_lines[11] == "VOID"
          and h_lines[12] == "PlatformAssemblyInitialize ();",
          f"{h_lines[11]!r}/{h_lines[12]!r}" if len(h_lines) >= 13 else "<short>")
    check("prototype hits in header ==1 at :13",
          [i + 1 for i, l in enumerate(h_lines) if TOKEN in l] == [13],
          str([i + 1 for i, l in enumerate(h_lines) if TOKEN in l]))

    # Read-first audit tokens (PLATSECS1 .S row/label, EL3TARGET1 caller quotes)
    platsecs = (ROOT / "PLATSECS1-AUDIT.md").read_text(errors="ignore")
    el3 = (ROOT / "EL3TARGET1-AUDIT.md").read_text(errors="ignore")
    check("PLATSECS1-AUDIT quotes .S sha + :8 label",
          "a550e226" in platsecs and "ASM_FUNC (PlatformAssemblyInitialize)" in platsecs)
    check("EL3TARGET1-AUDIT quotes live caller :23 + SecEntry order",
          "bl    ASM_PFX (PlatformAssemblyInitialize)" in el3 and "SecEntry" in el3)
    audit = ROOT / "PLATASM1-AUDIT.md"
    if audit.exists():
        a_txt = audit.read_text(errors="ignore")
        check("PLATASM1-AUDIT verdict token PLATASM-CALLERS-NAMED",
              "PLATASM-CALLERS-NAMED" in a_txt)
    else:
        check("PLATASM1-AUDIT verdict token PLATASM-CALLERS-NAMED", False, "audit absent")

    # Read-only stability
    check("hash stable in-run (.S live)", sha(S_FILE) == EXPECTED_SHA, sha(S_FILE))
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={len(fails)} seed={args.seed}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
