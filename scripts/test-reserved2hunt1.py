#!/usr/bin/env python3
"""RESERVED2HUNT1 harness (stdlib only, <=45s): census `reserved2` per scope,
D3 preimage vs pristine MemoryMapLib.c, scratch apply-check
reserved2 -> D3 (`patch --batch --fuzz=0 -p1`, D3-alone rc1 expected).
--seed flips D3 added `"DRAM Above Kernel 2"` -> `"DRAM Above Kernel 9"`
in a patch copy under tmp/phase-reserved2hunt1/seed/ -> FAIL rc1.
Default run removes its own scratch. No build/device/QEMU/network.
"""
import hashlib
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MM_REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-reserved2hunt1"
AUDIT = ROOT / "RESERVED2HUNT1-AUDIT.md"

RES2 = ROOT / "patches/a71pkg-memmap-reserved2.patch"
RES2_SHA = "9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67"
RES1 = ROOT / "patches/a71pkg-memmap-reserved.patch"
RES1_SHA = "8c76122e3894f82930642e41c1e4389038ede05fef61deac47ef8c1381308dfd"
D3 = ROOT / "patches/silicbug1-d3-dram-unique.patch"
D3_SHA = "8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f"
PRISTINE = UEFI / MM_REL
PRISTINE_SHA = "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99"
FDSCRIPT = ROOT / "scripts/fd-build-windows11.sh"

# Scanner: text files only (<3MB, no NUL in first 4096B), symlink files skipped,
# .git/ and Build/ (generated) dirs skipped. Counts pinned to this scanner.
SCOPES = [
    ("patches", ROOT / "patches", 66, 4, 2),
    ("hakios-devices", pathlib.Path("/home/signalss/a71/hakios-devices"), 1676, 12, 0),
    ("hakios", pathlib.Path("/home/signalss/a71/hakios"), 1687, 12, 0),
    ("uefi-original", UEFI, 18123, 11, 0),
    ("feed-mu_basecore", pathlib.Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c"), 10495, 34, 0),
]

MISSING15 = [
    '  // +0x6000000+0x2000000+0x25800000+0x8800000.',
    '  {"DRAM Above Kernel", 0xA2B00000, 0x01500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
    '  {"CDSP SEC", 0xA4000000, 0x00C00000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},',
    '  {"DRAM Above Kernel", 0xA4C00000, 0x0B500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
    '  {"TIMA Region", 0xB0100000, 0x00100000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},',
    '  {"RKP Region", 0xB0200000, 0x00200000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},',
    '  {"DRAM Above Kernel", 0xB0400000, 0x09C00000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
    '  {"Modem Shared", 0xBA000000, 0x06000000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},',
    '  {"DRAM Above Kernel", 0xC0000000, 0x02000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
    '  {"Camera Mem", 0xC2000000, 0x25800000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},',
    '  {"DRAM Above Kernel", 0xE7800000, 0x08800000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
    '  // 0xC000000+0x5900000+0xF7200000.',
    '  {"DRAM Above Payload", 0xF4000000, 0x0C000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
    '  {"SEC DEBUG RDX", 0x100000000, 0x05900000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},',
    '  {"DRAM Above Payload", 0x105900000, 0xF7200000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
]

AUDIT_TOKENS = [
    "RESERVED2-LOCATED",
    "/home/signalss/galaxy-a71-win11arm/patches/a71pkg-memmap-reserved2.patch",
    RES2_SHA, D3_SHA, PRISTINE_SHA, RES1_SHA,
    "@@ -33,14 +33,40 @@", "@@ -45,14 +45,14 @@", "@@ -66,7 +66,7 @@",
    "files=66 raw=4", "files=1676 raw=12", "files=18123 raw=11", "files=10495 raw=34",
    "preimage=21 present=6 missing=15",
    "Hunk #1 FAILED at 45.", "test-reserved2hunt1.py",
]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def census(base):
    files = raw = rel = 0
    hits = []
    if not base.exists():
        return files, raw, rel, hits
    for p in base.rglob("*"):
        if not p.is_file() or p.is_symlink() or ".git" in p.parts or "Build" in p.parts:
            continue
        try:
            if p.stat().st_size > 3_000_000:
                continue
            data = p.read_bytes()
        except OSError:
            continue
        if b"\x00" in data[:4096]:
            continue
        files += 1
        for i, l in enumerate(data.decode(errors="replace").splitlines(), 1):
            if "reserved2" in l:
                raw += 1
                if "memmap-reserved2" in l or "post-reserved2" in l:
                    rel += 1
                hits.append((str(p), i, l.strip()))
    return files, raw, rel, hits


def run_patch(work, patch_path, tag):
    r = subprocess.run(["nice", "-n", "10", "patch", "--batch", "--fuzz=0",
                        "-p1", "-i", str(patch_path)],
                       cwd=str(work), capture_output=True, text=True, timeout=20)
    print(f"{tag} PATCH {patch_path.name} rc={r.returncode}")
    for line in (r.stdout + r.stderr).splitlines():
        print(f"  | {line}")
    return r.returncode, r.stdout + r.stderr


def main(argv):
    seed = "--seed" in argv
    fails = []

    if not AUDIT.is_file():
        fails.append(f"audit missing: {AUDIT}")
    else:
        atext = AUDIT.read_text(errors="replace")
        fails += [f"audit token missing: {t!r}" for t in AUDIT_TOKENS if t not in atext]

    pins = {RES2: RES2_SHA, RES1: RES1_SHA, D3: D3_SHA, PRISTINE: PRISTINE_SHA}
    before = {}
    for p, pin in pins.items():
        if not p.is_file():
            fails.append(f"missing: {p}")
            continue
        before[p] = sha(p)
        print(f"PIN-BEFORE {p} {before[p]}")
        if before[p] != pin:
            fails.append(f"sha != pin for {p}: {before[p]}")

    # patches/ reserved* listing + fd script tokens
    res_names = sorted(p.name for p in (ROOT / "patches").glob("*reserved*"))
    print(f"PATCHES reserved* listing: {res_names}")
    if res_names != ["a71pkg-memmap-reserved.patch", "a71pkg-memmap-reserved2.patch"]:
        fails.append(f"reserved* listing unexpected: {res_names}")
    if FDSCRIPT.is_file():
        stext = FDSCRIPT.read_text(errors="replace")
        n = stext.count("reserved2")
        print(f"FDSCRIPT reserved2 substring count={n}")
        if n != 5 or 'PATCH_RES2="$ROOT/patches/a71pkg-memmap-reserved2.patch"' not in stext \
                or 'apply_patch memmap-reserved2 "$PATCH_RES2"' not in stext:
            fails.append("fd-build script reserved2 tokens wrong")
    else:
        fails.append("fd-build script missing")

    # Task 1: census per scope (pinned actuals under scanner above)
    for name, base, efiles, eraw, erel in SCOPES:
        f, raw, rel, hits = census(base)
        print(f"CENSUS {name} path={base} files={f} raw={raw} rel_memmap_post={rel}")
        for hp, ln, lt in hits[:20]:
            print(f"  HIT {hp}:{ln}: {lt[:180]}")
        if len(hits) > 20:
            print(f"  HIT ... +{len(hits) - 20} more (all struct-field reserved2, see audit)")
        if (f, raw, rel) != (efiles, eraw, erel):
            fails.append(f"census {name}: {(f, raw, rel)} != pin {(efiles, eraw, erel)}")

    # Task 2: D3 preimage vs pristine
    pristine_lines = PRISTINE.read_text(errors="replace").splitlines() if PRISTINE.is_file() else []
    pset = set(pristine_lines)
    pre = []
    for l in D3.read_text(errors="replace").splitlines():
        if l.startswith(("@@", "---", "+++", "#")):
            continue
        if l.startswith((" ", "-")):
            pre.append(l[1:])
    missing = [l for l in pre if l not in pset]
    present = [l for l in pre if l in pset]
    print(f"D3CONTEXT preimage={len(pre)} present={len(present)} missing={len(missing)}")
    for l in present:
        print(f"  PRESENT {l!r}")
    for l in missing:
        print(f"  MISSING {l!r}")
    if missing != MISSING15:
        fails.append(f"D3 missing lines != pinned 15")

    # Task 3: scratch apply-check (D3 alone rc1; reserved2 rc0; D3 rc0)
    d3patch = D3
    if seed:
        sdir = SCRATCH / "seed"
        sdir.mkdir(parents=True, exist_ok=True)
        flipped = sdir / "silicbug1-d3.seed.patch"
        rawb = D3.read_bytes().replace(b'{"DRAM Above Kernel 2", 0xA4C00000',
                                        b'{"DRAM Above Kernel 9", 0xA4C00000')
        assert rawb != D3.read_bytes(), "seed flip had no effect"
        flipped.write_bytes(rawb)
        print(f"SEED mode: flipped D3 patch copy at {flipped} (must FAIL rc1)")
        d3patch = flipped
        work = SCRATCH / "seed-work"
    else:
        work = SCRATCH / "work"
    try:
        dest = work / MM_REL
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(PRISTINE, dest)
        rc, out = run_patch(work, D3, "D3-alone")
        if not seed:
            if rc != 1 or "Hunk #1 FAILED at 45." not in out or "Hunk #2 FAILED at 66." not in out:
                fails.append(f"D3-alone expected rc1 both hunks FAILED, got rc={rc}")
            for p in work.rglob("*.rej"):
                p.unlink()
            shutil.copyfile(PRISTINE, dest)
        rc_pre, _ = run_patch(work, RES2, "RESERVED2")
        if rc_pre != 0:
            fails.append("reserved2 rc!=0")
        rc_d3, _ = run_patch(work, d3patch, "D3-after-reserved2")
        if rc_d3 != 0:
            fails.append("D3 after reserved2 rc!=0")
        rej = sorted(str(p.relative_to(work)) for p in work.rglob("*.rej"))
        if rej:
            fails.append(f"reject files left: {rej}")
        text = dest.read_text(errors="replace")
        for name, addr in [("DRAM Above Kernel 2", "0xA4C00000"),
                           ("DRAM Above Kernel 3", "0xB0400000"),
                           ("DRAM Above Kernel 4", "0xC0000000"),
                           ("DRAM Above Kernel 5", "0xE7800000"),
                           ("DRAM Above Payload 2", "0x105900000")]:
            c = text.count(f'"{name}", {addr},')
            print(f"FINALTOKEN {name}@{addr} count={c}")
            if c != 1:
                fails.append(f"final token count {name}@{addr} = {c} != 1")
        for bare, addr in [("DRAM Above Kernel", "0xA2B00000"),
                           ("DRAM Above Payload", "0xF4000000")]:
            if text.count(f'"{bare}", {addr},') != 1:
                fails.append(f"bare segment-1 {bare}@{addr} != 1")
        nlines = len(text.splitlines())
        print(f"FINAL {MM_REL} lines={nlines} braces={text.count(chr(123))}/{text.count(chr(125))}")
        if (nlines, text.count("{"), text.count("}")) != (149, 84, 84):
            fails.append("final lines/braces != 149 84/84")
    finally:
        shutil.rmtree(work, ignore_errors=True)
        if not seed:
            shutil.rmtree(SCRATCH, ignore_errors=True)

    for p in pins:
        if p.is_file() and sha(p) != before.get(p):
            fails.append(f"sha changed by harness run: {p}")

    for f in fails:
        print(f"FAIL: {f}")
    print("checks: pins before/after, reserved* listing, fd-script tokens, census per scope "
          "(files/raw/rel pinned), D3 preimage 21=present6+missing15 vs pristine, "
          "scratch D3-alone rc1 -> reserved2 rc0 -> D3 rc0, final tokens/lines149/braces84, audit tokens")
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
