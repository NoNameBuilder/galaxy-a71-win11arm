#!/usr/bin/env python3
"""PATCHSTACK1 harness (stdlib only): sequential apply-check of SILICIUMBUG1
D1-D5 on fresh scratch copies, no build/device/QEMU/network.

Named order asserted rc0: reserved2 -> D1 -> D2 -> D3 -> D4 -> D5
(`patch --batch --fuzz=0 -p1` via subprocess, offsets allowed).
Final per-patch token presence, brace balance, line counts, final
diff totals vs pristine, source+patch sha256 pins before/after.
--seed flips D4 QTIMER added length 0x00100000 -> 0x00110000 in a
patch copy under tmp/phase-patchstack1/seed/ -> FAIL rc1.
Default run removes its own scratch under tmp/phase-patchstack1/.
"""
import difflib
import hashlib
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SEC_REL = "Silicon/Silicium/SiliciumPkg/Sec/Sec.c"
MM_REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
MI_REL = "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c"
RELS = [SEC_REL, MM_REL, MI_REL]
SRC_PINS = {
    UEFI / SEC_REL: "9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754",
    UEFI / MM_REL: "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99",
    UEFI / MI_REL: "dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb",
}
PATCHES_DIR = ROOT / "patches"
PATCH_PINS = {
    "D1": ("sec-heap-lookup-fix.patch",
           "daa822eb96f2035963734a04c401fb6e7537928941bbb0278b25f6ac79a574df",
           [SEC_REL], ["@@ -55,19 +55,21 @@"]),
    "D2": ("silicbug1-d2-framebuffer-zero.patch",
           "bf5515f73a4c9b2e9d27ae4771ba370a3241f2cced340b3c8573052a5d639792",
           [SEC_REL], ["@@ -23,14 +23,17 @@"]),
    "D3": ("silicbug1-d3-dram-unique.patch",
           "8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f",
           [MM_REL], ["@@ -45,14 +45,14 @@", "@@ -66,7 +66,7 @@"]),
    "D4": ("silicbug1-d4-qtimer-skipdebug.patch",
           "1ee90d79a54f715a461bf2541083c572cfd75ab0c3ed50d23246e78d6a6d0828",
           [MI_REL, MM_REL], ["@@ -63,6 +63,9 @@", "@@ -101,7 +101,7 @@"]),
    "D5": ("silicbug1-d5-sec-deadloop.patch",
           "dc3bfb45656599deeda087529878609db252a92ed7baeca671770e0a7c24b055",
           [SEC_REL], ["@@ -103,6 +103,7 @@", "@@ -117,6 +118,7 @@",
                        "@@ -129,6 +131,7 @@", "@@ -145,6 +148,7 @@",
                        "@@ -152,6 +156,7 @@"]),
}
PRE_NAME = "a71pkg-memmap-reserved2.patch"
PRE_PIN = "9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67"
ORDER = ["D1", "D2", "D3", "D4", "D5"]
AUDIT = ROOT / "PATCHSTACK1-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-patchstack1"

EXPECTED_BRACES = {SEC_REL: (17, 17, 194), MM_REL: (84, 84, 149), MI_REL: (18, 18, 161)}
EXPECTED_DIFF = {SEC_REL: (7, 18, 8), MM_REL: (2, 29, 3), MI_REL: (1, 3, 0)}

AUDIT_TOKENS = [
    "PATCHSTACK-APPLIES-CLEAN (reserved2 -> D1 -> D2 -> D3 -> D4 -> D5)",
    "sec-heap-lookup-fix.patch", "silicbug1-d2-framebuffer-zero.patch",
    "silicbug1-d3-dram-unique.patch", "silicbug1-d4-qtimer-skipdebug.patch",
    "silicbug1-d5-sec-deadloop.patch", "a71pkg-memmap-reserved2.patch",
    "@@ -55,19 +55,21 @@", "@@ -23,14 +23,17 @@", "@@ -45,14 +45,14 @@",
    "@@ -101,7 +101,7 @@", "@@ -152,6 +156,7 @@", "10 hunks", "+50/-11",
    "memmap-heap2-fix.patch",
] + list(SRC_PINS.values()) + [v[1] for v in PATCH_PINS.values()] + [PRE_PIN]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_patch_scope(tag, patch_path, files, hunks):
    fails = []
    if not patch_path.is_file():
        return [f"{tag}: patch missing: {patch_path}"]
    lines = patch_path.read_bytes().decode(errors="replace").splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith("--- a/")), None)
    if start is None:
        return [f"{tag}: no --- a/ header"]
    want_pairs = []
    for rel in files:
        want_pairs += [f"--- a/{rel}", f"+++ b/{rel}"]
    got_pairs = [l for l in lines[start:] if l.startswith(("--- a/", "+++ b/"))]
    if got_pairs != want_pairs:
        fails.append(f"{tag}: file headers {got_pairs} != {want_pairs}")
    got_hunks = [l for l in lines if l.startswith("@@")]
    if got_hunks != hunks:
        fails.append(f"{tag}: hunks {got_hunks} != {hunks}")
    return fails


def run_patch(work, patch_path, tag):
    r = subprocess.run(["nice", "-n", "10", "patch", "--batch", "--fuzz=0",
                        "-p1", "-i", str(patch_path)],
                       cwd=str(work), capture_output=True, text=True, timeout=20)
    out = r.stdout + r.stderr
    cls = "REJECT" if r.returncode else ("OFFSET" if "offset" in out else "clean")
    print(f"{tag} PATCH {patch_path.name} rc={r.returncode} {cls}")
    for line in out.splitlines():
        print(f"  | {line}")
    return r.returncode


def check_tokens(texts):
    fails = []
    sec, mm, mi = texts[SEC_REL], texts[MM_REL], texts[MI_REL]
    for tok in ["UefiMemoryRegion = {0}",
                'Status = LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);',
                "if (EFI_ERROR (Status) || UefiMemoryBase == 0 || UefiMemorySize == 0)"]:
        if tok not in sec:
            fails.append(f"D1 token missing: {tok!r}")
    if "if (UefiMemoryBase == 0 && UefiMemorySize == 0)" in sec:
        fails.append("D1 old && guard still present")
    for tok in ["FrameBufferRegion = {0}",
                'Status = LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion);',
                "if (EFI_SUCCESS (Status) && FrameBufferRegion.Address != 0 && FrameBufferRegion.Length != 0)"]:
        if tok not in sec:
            fails.append(f"D2 token missing: {tok!r}")
    for name, addr in [("DRAM Above Kernel 2", "0xA4C00000"),
                       ("DRAM Above Kernel 3", "0xB0400000"),
                       ("DRAM Above Kernel 4", "0xC0000000"),
                       ("DRAM Above Kernel 5", "0xE7800000"),
                       ("DRAM Above Payload 2", "0x105900000")]:
        if mm.count(f'"{name}", {addr},') != 1:
            fails.append(f"D3 token count wrong: {name}@{addr}")
    for bare, addr in [("DRAM Above Kernel", "0xA2B00000"),
                       ("DRAM Above Payload", "0xF4000000")]:
        if mm.count(f'"{bare}", {addr},') != 1:
            fails.append(f"D3 segment-1 bare name missing at {addr}")
        if mm.count(f'"{bare}",') != 1:
            fails.append(f"D3 bare name count != 1: {bare}")
    if '{"QTIMER", 0x17C00000, 0x00100000,' not in mm:
        fails.append("D4 QTIMER shrunk line missing")
    if '{"QTIMER", 0x17C00000, 0x00110000,' in mm:
        fails.append("D4 QTIMER old length still present")
    if mi.count("Overlap!") != 2:
        fails.append(f"D4 Overlap! DEBUG count {mi.count('Overlap!')} != 2")
    if "      if (EndAddress > NextRegion->Address) {\n        DEBUG" not in mi:
        fails.append("D4 skip-branch DEBUG block missing")
    if sec.count("CpuDeadLoop ();") != 5:
        fails.append(f"D5 CpuDeadLoop count {sec.count('CpuDeadLoop ();')} != 5")
    return fails


def main(argv):
    seed = "--seed" in argv
    fails = []

    if not AUDIT.is_file():
        fails.append(f"audit missing: {AUDIT}")
    else:
        atext = AUDIT.read_text(errors="replace")
        fails += [f"audit token missing: {t!r}" for t in AUDIT_TOKENS if t not in atext]

    paths = {tag: PATCHES_DIR / spec[0] for tag, spec in PATCH_PINS.items()}
    for tag, spec in PATCH_PINS.items():
        p = PATCHES_DIR / spec[0]
        if p.is_file() and sha(p) != spec[1]:
            fails.append(f"{tag}: patch sha != pin: {sha(p)}")
        fails += check_patch_scope(tag, p, spec[2], spec[3])
    pre = PATCHES_DIR / PRE_NAME
    if not pre.is_file() or sha(pre) != PRE_PIN:
        fails.append("reserved2: missing or sha != pin")
    else:
        fails += check_patch_scope("PRE", pre, [MM_REL], ["@@ -33,14 +33,40 @@"])

    before = {}
    for p, pin in SRC_PINS.items():
        if not p.is_file():
            fails.append(f"source missing {p}")
            continue
        before[p] = sha(p)
        print(f"SOURCE-SHA-BEFORE {p} {before[p]}")
        if before[p] != pin:
            fails.append(f"source sha != pin for {p}: {before[p]}")

    if seed:
        seed_dir = SCRATCH / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        flipped = seed_dir / "silicbug1-d4.seed.patch"
        raw = paths["D4"].read_bytes().replace(
            b'{"QTIMER", 0x17C00000, 0x00100000,',
            b'{"QTIMER", 0x17C00000, 0x00110000,')
        assert raw != paths["D4"].read_bytes(), "seed flip had no effect"
        flipped.write_bytes(raw)
        print(f"SEED mode: flipped D4 QTIMER patch copy at {flipped} (must FAIL rc1)")
        paths["D4"] = flipped
        work = SCRATCH / "seed-work"
    else:
        work = SCRATCH / "work"

    try:
        pristine = {}
        for rel in RELS:
            src = UEFI / rel
            if not src.is_file():
                continue
            pristine[rel] = src.read_text(errors="replace")
            dest = work / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dest)
        if run_patch(work, pre, "PRE") != 0:
            fails.append("PRE reserved2 rc!=0")
        for tag in ORDER:
            if run_patch(work, paths[tag], tag) != 0:
                fails.append(f"{tag} rc!=0")
        rej = sorted(str(p.relative_to(work)) for p in work.rglob("*.rej"))
        if rej:
            fails.append(f"reject files left: {rej}")
        texts = {rel: (work / rel).read_text(errors="replace")
                 for rel in RELS if (work / rel).is_file()}
        fails += check_tokens(texts)
        for rel, text in texts.items():
            o, c, n = text.count("{"), text.count("}"), len(text.splitlines())
            print(f"FINAL {rel} braces {o}/{c} lines {n}")
            if (o, c, n) != EXPECTED_BRACES[rel]:
                fails.append(f"braces/lines {rel}: {o}/{c}/{n} != {EXPECTED_BRACES[rel]}")
            if rel in pristine:
                d = list(difflib.unified_diff(pristine[rel].splitlines(keepends=True),
                                               text.splitlines(keepends=True),
                                               fromfile=f"a/{rel}", tofile=f"b/{rel}", n=3))
                h = sum(1 for l in d if l.startswith("@@"))
                plus = sum(1 for l in d if l.startswith("+") and not l.startswith("+++"))
                minus = sum(1 for l in d if l.startswith("-") and not l.startswith("---"))
                print(f"DIFF {rel} hunks={h} +{plus} -{minus}")
                if (h, plus, minus) != EXPECTED_DIFF[rel]:
                    fails.append(f"diff {rel}: hunks/plus/minus {(h, plus, minus)} != {EXPECTED_DIFF[rel]}")
    finally:
        shutil.rmtree(work, ignore_errors=True)
        if not seed:
            shutil.rmtree(SCRATCH, ignore_errors=True)

    for p in SRC_PINS:
        if p.is_file():
            after = sha(p)
            print(f"SOURCE-SHA-AFTER {p} {after}")
            if p in before and after != before[p]:
                fails.append(f"source sha changed by harness run: {p}")
    for tag, spec in PATCH_PINS.items():
        p = PATCHES_DIR / spec[0]
        if p.is_file() and sha(p) != spec[1]:
            fails.append(f"{tag}: patch sha changed by harness run")

    for f in fails:
        print(f"FAIL: {f}")
    print("checks: source+patch sha pins before/after, per-patch file/hunk scope, "
          "named-order stack reserved2->D1->D5 all rc0 no .rej, per-patch final tokens, "
          "braces/lines 17/17/194 84/84/149 18/18/161, diff vs pristine 10 hunks +50/-11, audit tokens")
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
