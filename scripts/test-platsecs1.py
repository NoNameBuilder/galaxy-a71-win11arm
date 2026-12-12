#!/usr/bin/env python3
"""PLATSECS1 harness (stdlib only, read-only trees, nice -n 10, <=30s).

Live re-read: PlatformSecLib/AArch64 .S census (path/size/lines/sha256),
first-30 lines verbatim, label grep ^ASM|^ENTRY|EXPORT (case-sensitive re
search per line), CI token counts cntfrq/timer/msr in .S files.
--seed: scratch copy in tmp/phase-platsecs1/, ASM_FUNC->XSM_FUNC flip,
must FAIL rc1. Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-platsecs1"
LIB = Path("/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib")
AARCH = LIB / "AArch64"
EXPECTED = {
    "AArch64/PlatformHelper.S": (212, 10, "a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8", [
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
    ]),
}
LABEL_RE = re.compile(r"^ASM|^ENTRY|EXPORT")  # method stated: case-sensitive re.search per line
TOKENS = ["cntfrq", "timer", "msr"]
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

def token_stats(lines):
    out = {}
    for t in TOKENS:
        hits = [(i + 1, l) for i, l in enumerate(lines) if t in l.lower()]
        out[t] = (len(hits), sum(l.lower().count(t) for _, l in hits), hits)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    if not AARCH.is_dir():
        print(f"BLOCKED  absent {AARCH}")
        return 2
    # Task 1: live .S census under AArch64/ (stdlib walk only)
    s_files = []
    all_files = []
    subdirs = []
    for root, dirs, files in os.walk(AARCH):
        dirs.sort()
        rel_root = os.path.relpath(root, AARCH)
        if rel_root != ".":
            subdirs.append(rel_root)
        for f in sorted(files):
            fp = Path(root) / f
            all_files.append(fp)
            if fp.suffix == ".S":
                s_files.append(fp)
    s_files.sort()
    h0 = {p: sha(p) for p in s_files}
    inv = {}
    for fp in s_files:
        rel = str(fp.relative_to(LIB))
        inv[rel] = (fp.stat().st_size, len(lines_of(fp)), sha(fp))
        print(f"INV  {fp} rel={rel} size={inv[rel][0]} lines={inv[rel][1]} sha256={inv[rel][2]}")
    expected_inv = {k: v[:3] for k, v in EXPECTED.items()}
    check(".S count ==1", len(s_files) == 1, str(len(s_files)))
    check(".S inventory == expected actuals (path/size/lines/sha)", inv == expected_inv, str(inv))
    check("AArch64 total files ==1 (only the .S)", len(all_files) == 1, str([str(p) for p in all_files]))
    check("AArch64 nested subdirs ==[]", subdirs == [], str(subdirs))

    # seed target: flip actual .S copy; live inventory above unaffected
    targets = {}  # rel -> (path, lines)
    for fp in s_files:
        rel = str(fp.relative_to(LIB))
        targets[rel] = (fp, lines_of(fp))
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed-PlatformHelper.S"
        src = s_files[0]
        seed.write_text(src.read_text(errors="ignore").replace("ASM_FUNC", "XSM_FUNC"))
        targets[str(src.relative_to(LIB))] = (seed, lines_of(seed))
        print(f"SEED  scratch copy {seed} ASM_FUNC->XSM_FUNC")

    # Tasks 2+3 per .S file (each if <=2)
    check(".S files <=2 for full read (each read)", len(s_files) <= 2, str(len(s_files)))
    for rel, (fp, lines) in sorted(targets.items()):
        exp = EXPECTED[rel]
        print(f"FILE  {rel} target={fp} lines={len(lines)}")
        print(f"FIRST30_COUNT {min(30, len(lines))}")
        for i, l in enumerate(lines[:30], 1):
            print(f"  L{i}: {l!r}")
        check(f"{rel} line count =={exp[1]}", len(lines) == exp[1], str(len(lines)))
        check(f"{rel} first30 verbatim == expected (all {exp[1]} lines, file <30)", lines[:30] == exp[3][:30])
        label_hits = [(i + 1, l) for i, l in enumerate(lines) if LABEL_RE.search(l)]
        print(f"LABEL grep ^ASM|^ENTRY|EXPORT hits={len(label_hits)} {label_hits}")
        check(f"{rel} label hits == [(8,'ASM_FUNC (PlatformAssemblyInitialize)')]",
              label_hits == [(8, "ASM_FUNC (PlatformAssemblyInitialize)")], str(label_hits))
        n_asm = sum(1 for l in lines if re.search(r"^ASM", l))
        n_entry = sum(1 for l in lines if re.search(r"^ENTRY", l))
        n_export = sum(1 for l in lines if "EXPORT" in l)
        print(f"LABEL_BREAKDOWN ^ASM={n_asm} ^ENTRY={n_entry} EXPORT={n_export}")
        check(f"{rel} label breakdown ^ASM=1 ^ENTRY=0 EXPORT=0", (n_asm, n_entry, n_export) == (1, 0, 0),
              f"{n_asm}/{n_entry}/{n_export}")
        stats = token_stats(lines)
        for t in TOKENS:
            nlines, nocc, hits = stats[t]
            print(f"TOKEN {t} CI lines={nlines} occ={nocc} hits={hits}")
            check(f"{rel} token {t} CI x0 (lines=0 occ=0)", (nlines, nocc) == (0, 0), f"{nlines}/{nocc}")

    h1 = {p: sha(p) for p in s_files}
    for p in s_files:
        print(f"HASH-AFTER  {p} {h1[p]}")
    check("hash stable in-run (read-only trees)", h0 == h1)
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={len(fails)} seed={args.seed}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
