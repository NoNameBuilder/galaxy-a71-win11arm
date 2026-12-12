#!/usr/bin/env python3
"""SILICBUG3 harness (stdlib only): validate exported silicbug1-d3/d4 patches
on fresh scratch copies of live sources, no build/device/QEMU/network.

Per patch: header tokens, exact diff scope (files/hunks/removed/added
verbatim), fresh copy -> `patch -p1` via subprocess (D3: pristine +
reserved2 first) -> defect tokens present/absent, descriptor-name
uniqueness (D3), brace balance, line counts, source sha256 pins with
before/after spot print. --seed flips D4 QTIMER length 0x00100000 ->
0x00110000 in a patch copy under tmp/phase-silicbug3/seed/ -> FAIL rc1.
Default run removes its own scratch under tmp/phase-silicbug3/.
"""
import collections
import hashlib
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
MM_REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
MI_REL = "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c"
MH_REL = "Silicon/Silicium/SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c"
MM_SRC, MI_SRC, MH_SRC = UEFI / MM_REL, UEFI / MI_REL, UEFI / MH_REL
PINS = {
    MM_SRC: "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99",
    MI_SRC: "dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb",
    MH_SRC: "ec9c5e0f7b9a23fabb8ad7316906742139e0c8f8e49fec74f91a7822b41d5c79",
}
PATCHES_DIR = ROOT / "patches"
RESERVED2 = PATCHES_DIR / "a71pkg-memmap-reserved2.patch"
AUDIT = ROOT / "SILICBUG3-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-silicbug3"

K = ', AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},'
QT_OLD = '-  {"QTIMER", 0x17C00000, 0x00110000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},'
QT_NEW = '+  {"QTIMER", 0x17C00000, 0x00100000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},'
DBG = (r'DEBUG ((EFI_D_ERROR, "\"%a\" (0x%llx) and \"%a\" (0x%llx) Overlap!\n", '
       r'CurrentRegion->Name, CurrentRegion->Address, NextRegion->Name, NextRegion->Address));')

PATCHES = {
    "d3": {
        "file": PATCHES_DIR / "silicbug1-d3-dram-unique.patch",
        "files": [MM_REL],
        "hunks": ["@@ -45,14 +45,14 @@", "@@ -66,7 +66,7 @@"],
        "removed": [
            '-  {"DRAM Above Kernel", 0xA4C00000, 0x0B500000' + K,
            '-  {"DRAM Above Kernel", 0xB0400000, 0x09C00000' + K,
            '-  {"DRAM Above Kernel", 0xC0000000, 0x02000000' + K,
            '-  {"DRAM Above Kernel", 0xE7800000, 0x08800000' + K,
            '-  {"DRAM Above Payload", 0x105900000, 0xF7200000' + K,
        ],
        "added": [
            '+  {"DRAM Above Kernel 2", 0xA4C00000, 0x0B500000' + K,
            '+  {"DRAM Above Kernel 3", 0xB0400000, 0x09C00000' + K,
            '+  {"DRAM Above Kernel 4", 0xC0000000, 0x02000000' + K,
            '+  {"DRAM Above Kernel 5", 0xE7800000, 0x08800000' + K,
            '+  {"DRAM Above Payload 2", 0x105900000, 0xF7200000' + K,
        ],
        "header": ["SILICIUMBUG1 D3", "NOT-APPLIED", "LOW latent",
                   "FD17 owns applying", PINS[MM_SRC], str(MM_SRC),
                   "after patches/a71pkg-memmap-reserved2.patch"],
        "sources": [(MM_REL, MM_SRC)],
        "lines": {MM_REL: 149},
    },
    "d4": {
        "file": PATCHES_DIR / "silicbug1-d4-qtimer-skipdebug.patch",
        "files": [MI_REL, MM_REL],
        "hunks": ["@@ -63,6 +63,9 @@", "@@ -101,7 +101,7 @@"],
        "removed": [QT_OLD],
        "added": [
            "+      if (EndAddress > NextRegion->Address) {",
            "+        " + DBG,
            "+      }",
            QT_NEW,
        ],
        "header": ["SILICIUMBUG1 D4", "NOT-APPLIED", "LOW",
                   "FD17 owns applying", PINS[MI_SRC], PINS[MM_SRC],
                   str(MI_SRC), str(MM_SRC)],
        "sources": [(MI_REL, MI_SRC), (MM_REL, MM_SRC)],
        "lines": {MI_REL: 161, MM_REL: 123},
    },
}
AUDIT_TOKENS = [
    "SILICBUG3-D3D4", "D3 VALIDATED", "D4 VALIDATED",
    PINS[MM_SRC], PINS[MI_SRC], PINS[MH_SRC],
    "@@ -45,14 +45,14 @@", "@@ -66,7 +66,7 @@",
    "@@ -63,6 +63,9 @@", "@@ -101,7 +101,7 @@",
    "silicbug1-d3-dram-unique.patch", "silicbug1-d4-qtimer-skipdebug.patch",
    "LOW latent", "NOT-APPLIED", "FD17 owns applying",
    str(MM_SRC), str(MI_SRC), str(MH_SRC.parent / "MemoryMapHelper.c"),
    '0x17C10000 - 0x17C00000', 'DRAM Above Kernel 2/3',
]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_patch(tag, spec, patch_path):
    fails = []
    if not patch_path.is_file():
        return [f"{tag}: patch missing: {patch_path}"]
    text = patch_path.read_bytes().decode(errors="replace")
    for tok in spec["header"]:
        if tok not in text:
            fails.append(f"{tag}: header token missing: {tok!r}")
    lines = text.splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith("--- a/")), None)
    if start is None:
        return fails + [f"{tag}: no --- a/ header"]
    want_pairs = []
    for rel in spec["files"]:
        want_pairs += [f"--- a/{rel}", f"+++ b/{rel}"]
    got_pairs = [l for l in lines[start:] if l.startswith(("--- a/", "+++ b/"))]
    if got_pairs != want_pairs:
        fails.append(f"{tag}: file headers {got_pairs} != {want_pairs}")
    hunks = [l for l in lines if l.startswith("@@")]
    if hunks != spec["hunks"]:
        fails.append(f"{tag}: diff scope hunks {hunks} != {spec['hunks']}")
    removed = [l for l in lines[start:] if l.startswith("-") and not l.startswith("---")]
    added = [l for l in lines[start:] if l.startswith("+") and not l.startswith("+++")]
    if removed != spec["removed"]:
        fails.append(f"{tag}: removed mismatch {removed}")
    if added != spec["added"]:
        fails.append(f"{tag}: added mismatch {added}")
    return fails


def run_patch(work_root, patch_path, tag):
    r = subprocess.run(["nice", "-n", "10", "patch", "-p1", "--batch",
                        "-i", str(patch_path)],
                       cwd=work_root, capture_output=True, text=True, timeout=20)
    for line in (r.stdout + r.stderr).splitlines():
        print(f"{tag.upper()} PATCH: {line}")
    return r.returncode


def check_d3(text, tag):
    fails = []
    for name, addr in [("DRAM Above Kernel 2", "0xA4C00000"),
                       ("DRAM Above Kernel 3", "0xB0400000"),
                       ("DRAM Above Kernel 4", "0xC0000000"),
                       ("DRAM Above Kernel 5", "0xE7800000"),
                       ("DRAM Above Payload 2", "0x105900000")]:
        tok = f'"{name}", {addr},'
        if text.count(tok) != 1:
            fails.append(f"{tag}: token count {tok!r} = {text.count(tok)} != 1")
    for bare, addr in [("DRAM Above Kernel", "0xA2B00000"),
                       ("DRAM Above Payload", "0xF4000000")]:
        if text.count(f'"{bare}", {addr},') != 1:
            fails.append(f"{tag}: segment-1 bare name missing at {addr}")
    for bare, addr in [("DRAM Above Kernel", "0xA4C00000"),
                       ("DRAM Above Kernel", "0xB0400000"),
                       ("DRAM Above Kernel", "0xC0000000"),
                       ("DRAM Above Kernel", "0xE7800000"),
                       ("DRAM Above Payload", "0x105900000")]:
        if f'"{bare}", {addr},' in text:
            fails.append(f"{tag}: bare duplicate still present at {addr}")
    names = re.findall(r'\{\s*"([^"]+)",', text)
    dups = [n for n, c in collections.Counter(names).items() if c > 1]
    if dups:
        fails.append(f"{tag}: duplicate descriptor names remain: {dups}")
    return fails


def check_d4(mi_text, mm_text, tag):
    fails = []
    if mi_text.count(DBG) != 2:
        fails.append(f"{tag}: VERBATIM DEBUG count {mi_text.count(DBG)} != 2")
    block = ("      if (EndAddress > NextRegion->Address) {\n"
             "        " + DBG + "\n      }\n      continue;")
    if block not in mi_text:
        fails.append(f"{tag}: skip-branch DEBUG block missing")
    if '{"QTIMER", 0x17C00000, 0x00100000,' not in mm_text:
        fails.append(f"{tag}: QTIMER shrunk line missing")
    if '{"QTIMER", 0x17C00000, 0x00110000,' in mm_text:
        fails.append(f"{tag}: QTIMER old length still present")
    return fails


def apply_and_check(tag, spec, patch_path, work_root):
    fails = []
    for rel, src in spec["sources"]:
        if not src.is_file():
            return [f"{tag}: source missing {src}"]
    before = {p: sha(p) for p in PINS}
    for p, pin in PINS.items():
        print(f"{tag.upper()} SOURCE-SHA-BEFORE {p} {before[p]}")
        if before[p] != pin:
            fails.append(f"{tag}: source sha != pin for {p}: {before[p]}")
    for rel, src in spec["sources"]:
        dest = work_root / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
    if tag == "d3":
        if run_patch(work_root, RESERVED2, tag + "-prereq-reserved2") != 0:
            fails.append(f"{tag}: reserved2 prerequisite patch failed")
    if run_patch(work_root, patch_path, tag) != 0:
        fails.append(f"{tag}: patch rc!=0")
    else:
        texts = {rel: (work_root / rel).read_bytes().decode(errors="replace")
                 for rel, _ in spec["sources"]}
        if tag == "d3":
            fails += check_d3(texts[MM_REL], tag)
        else:
            fails += check_d4(texts[MI_REL], texts[MM_REL], tag)
        for rel, text in texts.items():
            if text.count("{") != text.count("}"):
                fails.append(f"{tag}: brace imbalance in {rel}: "
                             f"{text.count('{')}/{text.count('}')}")
            n = len(text.splitlines())
            if n != spec["lines"][rel]:
                fails.append(f"{tag}: line count {rel} {n} != {spec['lines'][rel]}")
    for p, pin in PINS.items():
        after = sha(p)
        print(f"{tag.upper()} SOURCE-SHA-AFTER {p} {after}")
        if after != before[p]:
            fails.append(f"{tag}: source sha changed by harness run: {p}")
    return fails


def check_audit(path):
    if not path.is_file():
        return [f"audit missing: {path}"]
    text = path.read_text(errors="replace")
    return [f"audit token missing: {t!r}" for t in AUDIT_TOKENS if t not in text]


def main(argv):
    seed = "--seed" in argv
    fails = check_audit(AUDIT)
    paths = {tag: spec["file"] for tag, spec in PATCHES.items()}
    if seed:
        seed_dir = SCRATCH / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        flipped = seed_dir / "silicbug1-d4.seed.patch"
        raw = PATCHES["d4"]["file"].read_bytes().replace(
            b'{"QTIMER", 0x17C00000, 0x00100000,',
            b'{"QTIMER", 0x17C00000, 0x00110000,')
        assert raw != PATCHES["d4"]["file"].read_bytes(), "seed flip had no effect"
        flipped.write_bytes(raw)
        print(f"SEED mode: flipped D4 QTIMER patch copy at {flipped} (must FAIL rc1)")
        paths["d4"] = flipped
        works = {"d3": SCRATCH / "seed-work-d3", "d4": SCRATCH / "seed-work-d4"}
    else:
        works = {"d3": SCRATCH / "work-d3", "d4": SCRATCH / "work-d4"}
    for tag, spec in PATCHES.items():
        fails += check_patch(tag, spec, paths[tag])
    try:
        for tag, spec in PATCHES.items():
            fails += apply_and_check(tag, spec, paths[tag], works[tag])
    finally:
        for w in works.values():
            shutil.rmtree(w, ignore_errors=True)
        if not seed:
            shutil.rmtree(SCRATCH, ignore_errors=True)
    for f in fails:
        print(f"FAIL: {f}")
    print("checks: pin+before/after sha x2 patches, exact file/hunk/removed/added scope, "
          "header tokens, present/absent tokens, name uniqueness (d3), "
          "verbatim DEBUG x2 + QTIMER (d4), braces/lines, audit tokens")
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
