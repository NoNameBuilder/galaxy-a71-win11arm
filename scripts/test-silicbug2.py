#!/usr/bin/env python3
"""SILICBUG2 harness (stdlib only): validate exported silicbug1-d*.patch files
on fresh scratch copies of live Sec.c (CRLF preserved), no build/device/QEMU.

Per patch: header tokens, exact diff scope (hunks + removed/added verbatim),
fresh copy -> `patch -p1` via subprocess -> defect tokens present/absent,
brace balance + line count, source sha256 before/after unchanged (pin).
Also asserts NO d3/d4 patch was exported (STOP-SPEC-AMBIGUOUS defects).
Default run removes its own scratch under tmp/phase-silicbug2/.
--seed: flipped D2 patch copy (EFI_SUCCESS -> EFI_ERROR) under
tmp/phase-silicbug2/seed/ checked instead of D2 -> must FAIL rc1;
seed scratch left for lane external cleanup.
"""
import hashlib
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c")
REL = "Silicon/Silicium/SiliciumPkg/Sec/Sec.c"
PIN = "9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754"
PATCHES_DIR = ROOT / "patches"
AUDIT = ROOT / "SILICBUG2-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-silicbug2"

STATUS_DECL = "  EFI_STATUS".ljust(31) + "Status;"
PATCHES = {
    "d2": {
        "file": PATCHES_DIR / "silicbug1-d2-framebuffer-zero.patch",
        "hunks": ["@@ -23,14 +23,17 @@"],
        "removed": [
            "-  EFI_MEMORY_REGION_DESCRIPTOR FrameBufferRegion;",
            '-  LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion);',
            '-  LocateMemoryRegionByName ("Display_Reserved", &FrameBufferRegion);',
            "-  if (FrameBufferRegion.Address != 0 && FrameBufferRegion.Length != 0) {",
        ],
        "added": [
            "+  EFI_MEMORY_REGION_DESCRIPTOR FrameBufferRegion = {0};",
            "+" + STATUS_DECL,
            '+  Status = LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion);',
            "+  if (EFI_ERROR (Status)) {",
            '+    Status = LocateMemoryRegionByName ("Display_Reserved", &FrameBufferRegion);',
            "+  }",
            "+  if (EFI_SUCCESS (Status) && FrameBufferRegion.Address != 0 && FrameBufferRegion.Length != 0) {",
        ],
        "header": ["SILICIUMBUG1 D2", "NOT-APPLIED", "LOW latent",
                   "0x9C000000+0x01800000", "FD17 owns applying", PIN, str(SOURCE)],
        "present": [
            "FrameBufferRegion = {0};",
            STATUS_DECL.strip(),
            'Status = LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion);',
            "if (EFI_ERROR (Status)) {",
            'Status = LocateMemoryRegionByName ("Display_Reserved", &FrameBufferRegion);',
            "if (EFI_SUCCESS (Status) && FrameBufferRegion.Address != 0 && FrameBufferRegion.Length != 0) {",
        ],
        "absent": [
            "FrameBufferRegion;\r",
            '\n  LocateMemoryRegionByName ("Display Reserved"',
            '\n  LocateMemoryRegionByName ("Display_Reserved"',
            "if (FrameBufferRegion.Address != 0 && FrameBufferRegion.Length != 0) {",
        ],
        "braces": 15, "lines": 187,
    },
    "d5": {
        "file": PATCHES_DIR / "silicbug1-d5-sec-deadloop.patch",
        "hunks": ["@@ -103,6 +103,7 @@", "@@ -117,6 +118,7 @@",
                  "@@ -129,6 +131,7 @@", "@@ -145,6 +148,7 @@",
                  "@@ -152,6 +156,7 @@"],
        "removed": [],
        "added": ["+    CpuDeadLoop ();"] * 5,
        "header": ["SILICIUMBUG1 D5", "NOT-APPLIED", "LOW diagnosability",
                   "OUTCOME R11", "FD17 owns applying", PIN, str(SOURCE)],
        "present": [
            "CpuDeadLoop ();\r\n    return;",
            'DEBUG ((EFI_D_ERROR, "Failed to Decompress FV! Status = %r\\n", Status));\r\n    CpuDeadLoop ();',
            'DEBUG ((EFI_D_ERROR, "Failed to Load DXE Core! Status = %r\\n", Status));\r\n    CpuDeadLoop ();',
        ],
        "absent": [],
        "braces": 13, "lines": 189,
    },
}
AUDIT_TOKENS = [
    "SILICBUG2-D2D5", "D2 VALIDATED", "D3 STOP-SPEC-AMBIGUOUS",
    "D4 STOP-SPEC-AMBIGUOUS", "D5 VALIDATED", PIN, REL,
    "@@ -23,14 +23,17 @@", "@@ -103,6 +103,7 @@", "@@ -152,6 +156,7 @@",
    "silicbug1-d2-framebuffer-zero.patch", "silicbug1-d5-sec-deadloop.patch",
    "0x9C000000+0x01800000", "LOW latent", "LOW diagnosability",
    "NOT-APPLIED", "FD17 owns applying",
    "/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c",
    "/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c",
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
    if lines[start] != f"--- a/{REL}" or lines[start + 1] != f"+++ b/{REL}":
        fails.append(f"{tag}: file headers wrong: {lines[start]!r} / {lines[start+1]!r}")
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


def apply_and_check(tag, spec, patch_path, work_root):
    fails = []
    if not SOURCE.is_file():
        return [f"{tag}: source missing"]
    before = sha(SOURCE)
    print(f"{tag.upper()} SOURCE-SHA-BEFORE {before}")
    if before != PIN:
        fails.append(f"{tag}: source sha != pin: {before}")
    dest = work_root / REL
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    r = subprocess.run(["nice", "-n", "10", "patch", "-p1", "--batch",
                        "-i", str(patch_path)],
                       cwd=work_root, capture_output=True, text=True, timeout=20)
    for line in (r.stdout + r.stderr).splitlines():
        print(f"{tag.upper()} PATCH: {line}")
    if r.returncode != 0:
        fails.append(f"{tag}: patch rc={r.returncode}")
    else:
        text = dest.read_bytes().decode(errors="replace")
        for tok in spec["present"]:
            if tok not in text:
                fails.append(f"{tag}: patched token missing: {tok!r}")
        for tok in spec["absent"]:
            if tok in text:
                fails.append(f"{tag}: patched token still present: {tok!r}")
        if tag == "d5":
            n = text.count("CpuDeadLoop ();")
            if n != 5:
                fails.append(f"d5: CpuDeadLoop count {n} != 5")
            if text.count("CpuDeadLoop ();\r\n    return;") != 4:
                fails.append("d5: deadloop-before-return count != 4")
        if text.count("{") != text.count("}") or text.count("{") != spec["braces"]:
            fails.append(f"{tag}: brace balance open={text.count('{')} close={text.count('}')} != {spec['braces']}")
        if len(text.splitlines()) != spec["lines"]:
            fails.append(f"{tag}: line count {len(text.splitlines())} != {spec['lines']}")
    after = sha(SOURCE)
    print(f"{tag.upper()} SOURCE-SHA-AFTER {after}")
    if after != before:
        fails.append(f"{tag}: source sha changed by harness run")
    return fails


def check_audit(path):
    if not path.is_file():
        return [f"audit missing: {path}"]
    text = path.read_text(errors="replace")
    return [f"audit token missing: {t!r}" for t in AUDIT_TOKENS if t not in text]


def main(argv):
    seed = "--seed" in argv
    fails = check_audit(AUDIT)
    for tag in ("d3", "d4"):
        stray = sorted(PATCHES_DIR.glob(f"silicbug1-{tag}-*.patch"))
        if stray:
            fails.append(f"{tag}: unexpected exported patch (STOP defect): {stray}")
    paths = {tag: spec["file"] for tag, spec in PATCHES.items()}
    works = {}
    if seed:
        seed_dir = SCRATCH / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        flipped = seed_dir / "silicbug1-d2.seed.patch"
        raw = PATCHES["d2"]["file"].read_bytes().replace(
            b"EFI_SUCCESS (Status) && FrameBufferRegion",
            b"EFI_ERROR (Status) && FrameBufferRegion")
        assert raw != PATCHES["d2"]["file"].read_bytes(), "seed flip had no effect"
        flipped.write_bytes(raw)
        print(f"SEED mode: flipped D2 patch copy at {flipped} (must FAIL rc1)")
        paths["d2"] = flipped
        works = {"d2": SCRATCH / "seed-work-d2", "d5": SCRATCH / "seed-work-d5"}
    else:
        works = {"d2": SCRATCH / "work-d2", "d5": SCRATCH / "work-d5"}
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
    print("checks: pin+before/after sha x2 patches, exact hunk/removed/added scope, "
          "header tokens, present/absent tokens, braces/lines, audit tokens, no d3/d4 patch")
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
