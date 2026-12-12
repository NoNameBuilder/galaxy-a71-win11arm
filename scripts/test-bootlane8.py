#!/usr/bin/env python3
"""BOOTLANE8 harness (stdlib only): FD17-state suspect-revert compatibility matrix.

Replays FD17 canonical steps 1-15 (fuzz=0, method from scripts/test-bootlane5.py
and scripts/test-bootlane6.py) on scratch copies under tmp/phase-bootlane8/ only,
checks the replayed FD17-state copies (MemoryMapLib.c, a71.dsc, PlatformHelper.S)
against the BOOTLANE5/6 tokens, then applies all 8 subsets of
{r12rev, r14false, el3disable} in fixed order r12->r14->el3 on fresh FD17-state
copy sets (patch -p1 fuzz=0), records rc per patch and markers per file, and
runs double-apply negatives (each patch re-applied to its own post-apply copy;
the second attempt adds --force because bare --batch auto-reverses a
previously-applied patch rc0 back to FD17-state, observed in lane 8).
No audit file is read. No combined-image/boot claim. Scratch removed in finally
and verified absent. Reference trees and patches read-only.
--seed flips one line in each revert patch (scratch copies only); the seeded
matrix applies must FAIL, so the seed run exits rc1.
Marker methods: MM entry count = lines between gMemoryDescriptor[] = { and ^};
whose stripped form starts with {" (BOOTLANE5/6 method); heap-line sha256 is
over the raw line including its trailing newline; DSC assignment count = lines
exactly equal to the FALSE line; HELPER label count = substring count of
ASM_FUNC (PlatformAssemblyInitialize).
"""
import hashlib
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-bootlane8"
HAKIOS = pathlib.Path("/home/signalss/a71/hakios-devices/a71/uefi")
UEFI = pathlib.Path("/home/signalss/a71/uefi")
REL_MM = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
REL_DSC = "Platforms/Samsung/a71Pkg/a71.dsc"
REL_HELPER = "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"
HAKIOS_MM = HAKIOS / REL_MM
R12REV = ROOT / "patches/a71pkg-memmap-r12rev.patch"
R14PATCH = ROOT / "patches/a71pkg-r14-false.patch"
EL3DIS = ROOT / "patches/el3-cnt-disable.patch"
FALSE_LINE = "  gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad|FALSE"
LABEL = "ASM_FUNC (PlatformAssemblyInitialize)"
# pristine pins (BOOTLANE5/6)
PRISTINE_DSC = (5712, "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53")
PRISTINE_HELPER = (212, "a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8")
PRISTINE_MM = (9123, "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99")
# FD17-state pins (canonical replay steps 1-15; MM = BOOTLANE5, DSC/HELPER = BOOTLANE6)
FD17_MM = (13521, "9854437d23ee07c35adeb43a134c3b96fffaca91c0fb83aee9903cc1e2a45d3b")
FD17_DSC = (5415, "40e25882b5ebcda449aea22fa0c7eefcb7c89ad168b368f3c383e40256528d0d")
FD17_HELPER = (701, "2caf2056c6df35389b9c36490ed05b64c61224cae23d37e63d5ce0aec4dbb441")
# revert patches in fixed apply order: (tag, path, target rel, size B token)
REVERTS = [
    ("r12rev", R12REV, REL_MM, 2354),
    ("r14false", R14PATCH, REL_DSC, 328),
    ("el3disable", EL3DIS, REL_HELPER, 339),
]
SEED_FLIPS = [
    (b'-  {"DRAM Above Kernel", 0xA2B00000', b'-  {"DRAM Above Kernel", 0xA2B00001'),
    (b"# DDR Memory", b"# DDR MemoriX"),
    (b"-  mrs   x0, cntfrq_el0", b"-  mrs   x0, cntfrq_el9"),
]
PATCH_PINS = {
    "windows-acpi": ("a71pkg-windows-acpi.patch", "ce60346abdc8709cf97e85901acb4e33d088b0cea3d5a58f5da63100e79949e2", 3205),
    "mu-sister-sync": ("a71pkg-mu-sister-sync.patch", "c128c0c7cbf8b3bc166d27769d16072257f52c65d46c95a944e718b1e4719088", 2070),
    "fv-trim-fix": ("a71pkg-fv-trim-fix.patch", "700a42e7a4687d3f9927d5ab56055f4055562c46ea5a437799514a67e2466655", 1879),
    "moorea-fixed-acpi": ("a71pkg-moorea-fixed-acpi.patch", "25ba56211301223f7bff7a4057539c6db62152d6660b9925c2ca9505678432b9", 377),
    "memmap-msa": ("a71pkg-memmap-msa.patch", "2e08f24a0113d4b3f183e98ace2e413960dcd1137bde4e82b3f0432e1e9016ef", 1523),
    "memmap-fwregions": ("a71pkg-memmap-fwregions.patch", "f288505573cb79b05a948d78c46617f43ca21d975e408e97eff9a006e35bb16a", 2363),
    "memmap-reserved": ("a71pkg-memmap-reserved.patch", "8c76122e3894f82930642e41c1e4389038ede05fef61deac47ef8c1381308dfd", 1715),
    "memmap-reserved2": ("a71pkg-memmap-reserved2.patch", "9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67", 3579),
    "gic-timer-fix": ("a71pkg-gic-timer-fix.patch", "e5638f51de18beb7ea3bb36db429c92a1910018b75d7126ef3013b710ffbcf63", 846),
    "memmap-modem": ("a71pkg-memmap-modem.patch", "b4226ed27318134ddcd1d597660526bcf5c6d68efb505b1baa902c1b44f34fcd", 1108),
    "memmap-heap-fix": ("memmap-heap-fix.patch", "aefa63a1627be680f698fa01b7ec878b886b55d5fa3b4535e153b56a7d187975", 1282),
    "memmap-heap2-fix": ("memmap-heap2-fix.patch", "490c5228162deac24f9289ba11ea617d21ef2dba57f5c84418aa42480510777f", 1445),
    "el3-cnt-enable": ("el3-cnt-enable.patch", "408a7a2bb00c932bbe7d78d9b2b6eb863d6317cd1fe1836122dea804e07200a2", 809),
    "xhci-input": ("a71pkg-xhci-input.patch", "4e8377851fad15b5beb689997bf2507141dfff8de13bbcf2a4513b91bb1acbdb", 5581),
    "dwc3-host": ("a71pkg-dwc3-host.patch", "aeda9ee006456ee875fbc4f9579525a5384d14af2b78c119def3bb8514dfb6fb", 4448),
}
CANONICAL = list(PATCH_PINS)
CANON_RCS = [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0]
SOURCE_PINS = {
    REL_DSC: PRISTINE_DSC,
    "Platforms/Samsung/a71Pkg/a71.fdf": (4596, "1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f"),
    "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf": None,
    "Platforms/Samsung/a71Pkg/Include/DXE.inc": (5078, "80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3"),
    "Platforms/Samsung/a71Pkg/Include/APRIORI.inc": (4526, "44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a"),
    REL_MM: PRISTINE_MM,
    REL_HELPER: PRISTINE_HELPER,
    "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc": (20259, "8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132"),
}
FD17_FILES = [(REL_MM, FD17_MM), (REL_DSC, FD17_DSC), (REL_HELPER, FD17_HELPER)]
SUBSETS = ["000", "100", "010", "001", "110", "101", "011", "111"]  # bits: r12rev,r14false,el3disable


def sha_path(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def run_patch(tree, patch_path, tag, extra=()):
    cmd = ["nice", "-n", "10", "patch", "--batch", "--fuzz=0", "-p1",
           "-d", str(tree), "-i", str(pathlib.Path(patch_path).resolve()), *extra]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=10,
                       stdin=subprocess.DEVNULL)
    out = r.stdout + r.stderr
    print(f"APPLY {tag} rc={r.returncode} fuzz=0" + (f" extra={' '.join(extra)}" if extra else ""))
    for line in out.splitlines():
        print(f"  | {line}")
    return r.returncode, out


def count_desc(text):
    s = text.index("gMemoryDescriptor[] = {")
    e = text.index("\n};", s)
    return sum(1 for l in text[s:e].splitlines() if l.strip().startswith('{"'))


def markers(tree):
    mm = (tree / REL_MM).read_text(errors="replace")
    dsc = (tree / REL_DSC).read_text(errors="replace")
    helper = (tree / REL_HELPER).read_text(errors="replace")
    heap_raw = [l for l in mm.splitlines(True) if l.strip().startswith('{"DXE Heap",')]
    heap_sha = hashlib.sha256(heap_raw[0].encode()).hexdigest() if len(heap_raw) == 1 else "NONE"
    return {
        "entries": count_desc(mm),
        "heap_lines": len(heap_raw),
        "heap_sha": heap_sha,
        "dsc_false": dsc.count("PcdImageLargeAddressLoad|FALSE"),
        "dsc_assign": dsc.splitlines().count(FALSE_LINE),
        "dsc_token": dsc.count("PcdImageLargeAddressLoad"),
        "cntfrq": helper.count("cntfrq_el0"),
        "c192": helper.count("19200000"),
        "label": helper.count(LABEL),
    }


def expected_markers(bits, heap_sha):
    r12, r14, el3 = bits[0] == "1", bits[1] == "1", bits[2] == "1"
    return {
        "entries": 76 if r12 else 89,
        "heap_lines": 1,
        "heap_sha": heap_sha,
        "dsc_false": 1 if r14 else 0,
        "dsc_assign": 1 if r14 else 0,
        "dsc_token": 2 if r14 else 1,
        "cntfrq": 0 if el3 else 2,
        "c192": 0 if el3 else 1,
        "label": 1,
    }


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    src_before = {}
    print(f"SCRATCH {SCRATCH}")
    print(f"SEED {seed}")
    # canonical patch pins
    patch_paths = {}
    for tag, (fname, pin, size) in PATCH_PINS.items():
        p = ROOT / "patches" / fname
        patch_paths[tag] = p
        ok = p.is_file() and sha_path(p) == pin and p.stat().st_size == size
        print(f"PATCH-SHA {tag} {fname} size={p.stat().st_size if p.is_file() else -1} pin_ok={ok}")
        src_before[str(p)] = sha_path(p) if p.is_file() else None
        if not ok:
            fails.append(f"patch pin mismatch {tag}")
    # pristine source pins (read-only reference trees)
    for rel, pin in SOURCE_PINS.items():
        sp = HAKIOS_MM if rel == REL_MM else UEFI / rel
        if pin is None:
            print(f"SOURCE-SHA {rel} ABSENT pristine src={sp}")
            if sp.is_file():
                fails.append(f"source {rel} unexpectedly present pristine")
            src_before[str(sp)] = None
        else:
            ok = sp.is_file() and (sp.stat().st_size, sha_path(sp)) == pin
            print(f"SOURCE-SHA {rel} size={sp.stat().st_size if sp.is_file() else -1} sha={sha_path(sp) if sp.is_file() else 'ABSENT'} pin_ok={ok} src={sp}")
            src_before[str(sp)] = sha_path(sp) if sp.is_file() else None
            if not ok:
                fails.append(f"source pin mismatch {rel}")
    # revert patches: size tokens + distinct target files from headers
    targets = {}
    for tag, p, rel, size in REVERTS:
        ok = p.is_file() and p.stat().st_size == size
        heads = [l for l in p.read_text(errors="replace").splitlines() if l.startswith(("--- ", "+++ "))] if p.is_file() else []
        print(f"REVERT {tag} size={p.stat().st_size if p.is_file() else -1} sha={sha_path(p) if p.is_file() else 'ABSENT'} pin_ok={ok} heads={heads}")
        src_before[str(p)] = sha_path(p) if p.is_file() else None
        if not ok:
            fails.append(f"revert patch size mismatch {tag}")
        want = [f"--- a/{rel}", f"+++ b/{rel}"]
        if heads != want:
            fails.append(f"revert {tag} headers {heads} != {want}")
        targets[tag] = rel
    if len(set(targets.values())) != 3:
        fails.append(f"revert targets not distinct: {targets}")
    print(f"HEADS-TARGETS r12rev={targets.get('r12rev')} r14false={targets.get('r14false')} el3disable={targets.get('el3disable')}")
    # seed copies (scratch only); matrix positives use seeded patches when --seed
    pos_patches = {tag: p for tag, p, _r, _s in REVERTS}
    if seed:
        sd = SCRATCH / "seedpatch"
        sd.mkdir(parents=True, exist_ok=True)
        for (tag, p, rel, _s), (old, new) in zip(REVERTS, SEED_FLIPS):
            sp = sd / (p.name.replace(".patch", ".seed.patch"))
            raw = p.read_bytes().replace(old, new, 1)
            assert raw != p.read_bytes(), f"{tag} seed flip had no effect"
            sp.write_bytes(raw)
            pos_patches[tag] = sp
            print(f"SEED {tag}={sp} (positive applies must FAIL rc1)")

    def fresh_set(name, tm):
        tree = SCRATCH / name
        for rel, _pin in FD17_FILES:
            dst = tree / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(tm / rel, dst)
        return tree

    try:
        if not seed:
            shutil.rmtree(SCRATCH, ignore_errors=True)
        tm = SCRATCH / "main"
        for rel in SOURCE_PINS:
            dst = tm / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            sp = HAKIOS_MM if rel == REL_MM else UEFI / rel
            if sp.is_file():
                shutil.copyfile(sp, dst)
            else:
                print(f"COPY ABSENT-NEW {rel}")
        rcs, outs = [], {}
        for tag in CANONICAL:
            rc, out = run_patch(tm, patch_paths[tag], f"main/{tag}")
            rcs.append(rc)
            outs[tag] = out
        print(f"CANONICAL-RCS {rcs}")
        if rcs != CANON_RCS:
            fails.append(f"canonical rcs {rcs} != {CANON_RCS}")
        for tag, tok in [("memmap-reserved", "succeeded at 57 (offset -6 lines)"),
                         ("memmap-modem", "succeeded at 70 (offset 26 lines)"),
                         ("memmap-heap-fix", "succeeded at 100 (offset 6 lines)"),
                         ("gic-timer-fix", "Hunk #1 FAILED at 63."),
                         ("memmap-heap2-fix", "Hunk #1 FAILED at 106.")]:
            if tok not in outs.get(tag, ""):
                fails.append(f"main {tag}: expected {tok!r}")
        # FD17-state replay copies vs BOOTLANE5/6 tokens (headline per file)
        for rel, pin in FD17_FILES:
            pth = tm / rel
            got = (pth.stat().st_size, sha_path(pth)) if pth.is_file() else (-1, "ABSENT")
            drift = "MATCH" if got == pin else "DRIFT"
            print(f"FD17-DRIFT {rel} size={got[0]} sha={got[1]} pin_size={pin[0]} pin_sha={pin[1]} drift={drift} copy={pth}")
            if drift != "MATCH":
                fails.append(f"FD17-state drift {rel} {got} != {pin}")
        base = markers(tm)
        heap_sha = base["heap_sha"]
        print(f"ZERO-MARKERS entries={base['entries']} heap_lines={base['heap_lines']} heap_sha_with_newline={heap_sha} "
              f"dsc_false={base['dsc_false']} dsc_assign={base['dsc_assign']} dsc_token={base['dsc_token']} "
              f"cntfrq={base['cntfrq']} c192={base['c192']} label={base['label']}")
        if base != expected_markers("000", heap_sha) or heap_sha == "NONE":
            fails.append(f"zero-state markers {base}")
        # ---- 8-subset matrix on fresh FD17-state copy sets, order r12->r14->el3 ----
        rows = {}
        for bits in SUBSETS:
            tree = fresh_set(f"m{bits}", tm)
            applied = []
            row_rcs = {}
            for i, (tag, _p, _rel, _s) in enumerate(REVERTS):
                if bits[i] != "1":
                    continue
                applied.append(tag)
                rc, out = run_patch(tree, pos_patches[tag], f"m{bits}/{tag}")
                row_rcs[tag] = rc
                if rc != 0:
                    fails.append(f"matrix {bits} {tag} rc {rc} != 0")
                for bad in ("FAILED", "offset", "fuzz"):
                    if bad in out:
                        fails.append(f"matrix {bits} {tag} output contains {bad!r}")
            try:
                mk = markers(tree)
            except Exception as exc:  # keep row evidence even on broken copy
                print(f"MATRIX-ROW {bits} MARKER-ERROR {exc!r}")
                fails.append(f"matrix {bits} marker error {exc!r}")
                continue
            rows[bits] = (row_rcs, mk)
            exp = expected_markers(bits, heap_sha)
            for k, want in exp.items():
                if mk[k] != want:
                    fails.append(f"matrix {bits} marker {k}={mk[k]} != expected {want}")
            print(f"MATRIX-ROW bits={bits} applied={','.join(applied) or 'none'} "
                  f"rcs={','.join(f'{t}:{row_rcs[t]}' for t in applied) or 'none'} "
                  f"entries={mk['entries']} heap_lines={mk['heap_lines']} heap_sha={mk['heap_sha']} "
                  f"dsc_false={mk['dsc_false']} dsc_assign={mk['dsc_assign']} dsc_token={mk['dsc_token']} "
                  f"cntfrq={mk['cntfrq']} c192={mk['c192']} label={mk['label']}")
        heap_set = sorted({mk["heap_sha"] for _rcs, mk in rows.values()})
        print(f"HEAP-SHA-SET rows={len(rows)} distinct={len(heap_set)} values={heap_set}")
        if len(heap_set) != 1 or heap_set != [heap_sha]:
            fails.append(f"heap sha not constant across matrix: {heap_set}")
        # independence from evidence only: each marker group depends only on its own bit
        cross = []
        groups = [(0, ("entries",)), (1, ("dsc_false", "dsc_assign", "dsc_token")),
                  (2, ("cntfrq", "c192", "label"))]
        for bit_idx, keys in groups:
            for k in keys:
                seen = {}
                for bits, (_rcs, mk) in rows.items():
                    seen.setdefault(bits[bit_idx], set()).add(mk[k])
                if any(len(v) > 1 for v in seen.values()):
                    cross.append(f"{k} varies within bit{bit_idx}: {seen}")
        print(f"INDEPENDENCE distinct_targets={sorted(set(targets.values()))} cross_violations={cross or 'none'} "
              f"basis=patch headers + 8-row markers (entries<-r12rev only, DSC<-r14false only, HELPER<-el3disable only, heap constant); NO combined-image/boot claim")
        for c in cross:
            fails.append(f"cross-file surprise: {c}")
        # ---- double-apply negatives (original patches, own post-apply copy) ----
        for tag, p, rel, _s in REVERTS:
            tree = SCRATCH / f"neg2-{tag}"
            dst = tree / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(tm / rel, dst)
            rc1st, _o1 = run_patch(tree, p, f"neg2/{tag}/first")
            sha_after_1st = sha_path(dst) if dst.is_file() else "ABSENT"
            # bare --batch auto-reverses a previously-applied patch (rc0, file
            # reverts to FD17-state); --force attempts the forward hunks so the
            # double-apply is a real negative (rc1, Hunk FAILED, file unchanged)
            rc2nd, out2 = run_patch(tree, p, f"neg2/{tag}/second", extra=("--force",))
            sha_after_2nd = sha_path(dst) if dst.is_file() else "ABSENT"
            first_failed = next((l for l in out2.splitlines() if "FAILED" in l or "offset" in l), "NONE")
            first_special = next((l for l in out2.splitlines()
                                  if "Reversed" in l or "previously applied" in l or "Skipping" in l), "NONE")
            print(f"NEG2 {tag} first_rc={rc1st} second_rc={rc2nd} first_FAILED_offset={first_failed!r} "
                  f"first_prev_applied={first_special!r} sha_after_first={sha_after_1st} sha_after_second={sha_after_2nd}")
            if rc1st != 0:
                fails.append(f"neg2 {tag} first apply rc {rc1st} != 0")
            if rc2nd == 0:
                fails.append(f"neg2 {tag} double-apply rc == 0 (expected !=0)")
            if sha_after_2nd != sha_after_1st:
                fails.append(f"neg2 {tag} copy changed on double-apply")
            if first_failed == "NONE":
                fails.append(f"neg2 {tag} no FAILED/offset line recorded (prev_applied={first_special!r})")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH-CLEANED present={SCRATCH.exists()} path={SCRATCH}")
    if SCRATCH.exists():
        fails.append("scratch still present after cleanup")
    for path_s, before in src_before.items():
        if before is None:
            continue
        p = pathlib.Path(path_s)
        now = sha_path(p) if p.is_file() else None
        if now != before:
            fails.append(f"source changed by harness: {p}")
    print("checks: canonical 1-15 replay fuzz0 rcs, FD17-state drift headlines (MM/DSC/HELPER), "
          "zero-state markers, 8-subset matrix rc+markers (entries 89/76, heap sha constant, "
          "DSC FALSE 0/1 + assignment, HELPER cntfrq 2/0 + 19200000 + label), distinct-target "
          "independence from headers+rows, double-apply negatives (--force second attempt) rc1 FAILED unchanged, sources+patches re-hash, scratch absent")
    elapsed = time.time() - t0
    print(f"ELAPSED-S {elapsed:.1f}")
    if elapsed > 90:
        fails.append(f"elapsed {elapsed:.1f} > 90s")
    if fails:
        for f in fails:
            print(f"FAIL: {f}")
        print(f"RESULT FAIL ({len(fails)} failures)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
