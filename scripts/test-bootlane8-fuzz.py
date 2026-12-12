#!/usr/bin/env python3
"""BOOTLANE8-FUZZ harness (stdlib only, permanent boot lane): seeded mutation
fuzz over FD17-state copies, round-8 successor to scripts/test-bootlane8.py.

Replays FD17 canonical steps 1-15 (fuzz=0, method from test-bootlane5.py /
test-bootlane6.py / test-bootlane8.py) on scratch copies under
tmp/phase-bootlane8-fuzz/ only, verifies FD17-state pins, reproduces the
round-5/6 baseline verdicts verbatim on unmutated copies (r12rev rc0 89->76,
r14false rc0 FALSE line at copy line63, el3disable rc0 cntfrq_el0 x0), then
runs a deterministic random.Random(20261212) mutator: 36 seeded cases
(12 per target file) over whitespace jitter, single-line deletions /
duplications, token swaps (e.g. 0x9A917000<->0x9A900000) and truncations of
scratch FD17-state MemoryMapLib.c / a71.dsc / PlatformHelper.S copies. Each
case applies its relevant proved patch (patch -p1 --fuzz=0, subprocess
timeout 2s/case). Invariants: rc in {0,1} only, no timeout/hang, no
traceback (patch rc is the signal), and on rc0 post-copy markers sane
(MM descriptor count <=128 and heap line present x1; DSC FALSE assignment
<=1; HELPER cntfrq_el0 <=2, 19200000 <=1, label <=1). Line-targeted
mutations avoid marker-structural lines (MM heap/open/close, HELPER label)
so those invariants stay meaningful; truncations may hit anything and
then simply fail the patch rc1. --seed injects one expectation-flip
(r12rev baseline expected post count 76->77) and must FAIL rc1. Scratch
removed in finally and verified absent; reference trees/patches read-only.
No builds/device/flash/QEMU/network/git ops.
"""
import hashlib
import pathlib
import random
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-bootlane8-fuzz"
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
RNG_SEED = 20261212
PRISTINE_DSC = (5712, "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53")
PRISTINE_HELPER = (212, "a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8")
PRISTINE_MM = (9123, "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99")
FD17_MM = (13521, "9854437d23ee07c35adeb43a134c3b96fffaca91c0fb83aee9903cc1e2a45d3b")
FD17_DSC = (5415, "40e25882b5ebcda449aea22fa0c7eefcb7c89ad168b368f3c383e40256528d0d")
FD17_HELPER = (701, "2caf2056c6df35389b9c36490ed05b64c61224cae23d37e63d5ce0aec4dbb441")
FD17_FILES = [(REL_MM, FD17_MM), (REL_DSC, FD17_DSC), (REL_HELPER, FD17_HELPER)]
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
# per-target fuzz config: swap pairs (only pairs present in FD17 text used),
# truncation keep-line choices, marker-structural lines excluded from
# line-targeted (ws/del/dup) mutation
TARGETS = [
    ("r12rev", R12REV, REL_MM,
     [("0x9A917000", "0x9A900000"), ("0x012E9000", "0x012E8000"), ("WRITE_BACK_XN", "WRITE_BACK_XM")],
     lambda n: [12, 35, n - 1]),
    ("r14false", R14PATCH, REL_DSC,
     [("PcdImageLargeAddressLoad", "PcdImageLargeAddressLoaX"), ("0xA1000000", "0xA1010000"),
      ("MU-SISTER-AUDIT.md", "MU-SISTER-AUDIT.mdX")],
     lambda n: [12, 55, n - 1]),
    ("el3disable", EL3DIS, REL_HELPER,
     [("cntfrq_el0", "cntfrq_el9"), ("19200000", "19200001"),
      ("PlatformAssemblyInitialize", "PlatformAssemblyInitializX"), ("cnthctl_el2", "cnthctl_el9")],
     lambda n: [5, 16, n - 1]),
]
KINDS = ["ws-jitter", "delete-line", "duplicate-line", "token-swap", "truncate",
         "ws-jitter", "delete-line", "duplicate-line", "token-swap", "truncate",
         "ws-jitter", "token-swap"]


def sha_path(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def run_patch(tree, patch_path, tag, timeout=2):
    cmd = ["nice", "-n", "10", "patch", "--batch", "--fuzz=0", "-p1",
           "-d", str(tree), "-i", str(pathlib.Path(patch_path).resolve())]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout,
                           stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired as e:
        out = e.stdout if isinstance(e.stdout, str) else ""
        print(f"APPLY {tag} TIMEOUT timeout={timeout}s fuzz=0")
        return None, out
    out = r.stdout + r.stderr
    print(f"APPLY {tag} rc={r.returncode} fuzz=0")
    for line in out.splitlines():
        print(f"  | {line}")
    return r.returncode, out


def count_desc(text):
    s = text.index("gMemoryDescriptor[] = {")
    e = text.index("\n};", s)
    return sum(1 for l in text[s:e].splitlines() if l.strip().startswith('{"'))


def heap_raw(text):
    return [l for l in text.splitlines(True) if l.strip().startswith('{"DXE Heap",')]


def sane_and_summary(tag, text):
    """(sane_on_rc0, summary) for a post-patch copy text; tag picks the file."""
    if tag == "r12rev":
        try:
            entries = count_desc(text)
        except Exception:
            return False, "entries=unparsable"
        heap = len(heap_raw(text))
        return (entries <= 128 and heap == 1), f"entries={entries} heap_lines={heap}"
    if tag == "r14false":
        assign = text.splitlines().count(FALSE_LINE)
        false_sub = text.count("PcdImageLargeAddressLoad|FALSE")
        token = text.count("PcdImageLargeAddressLoad")
        return (assign <= 1 and false_sub <= 1), f"dsc_assign={assign} dsc_false={false_sub} dsc_token={token}"
    cnt, c192, label = text.count("cntfrq_el0"), text.count("19200000"), text.count(LABEL)
    return (cnt <= 2 and c192 <= 1 and label <= 1), f"cntfrq={cnt} c192={c192} label={label}"


def build_case(rng, tag, rel, swaps, trunc_choices, lines, case_no):
    """One mutated copy (list of lines) + detail string. Deterministic in rng."""
    kind = KINDS[case_no - 1]
    exclude = set()
    if rel == REL_MM:
        exclude.add(next(i for i, l in enumerate(lines) if l.strip().startswith('{"DXE Heap",')))
        open_idx = next(i for i, l in enumerate(lines) if "gMemoryDescriptor[] = {" in l)
        exclude.add(open_idx)
        exclude.add(next(i for i, l in enumerate(lines) if i > open_idx and l.strip() == "};"))
    elif rel == REL_HELPER:
        exclude.add(next(i for i, l in enumerate(lines) if l == LABEL))
    cand = [i for i in range(len(lines)) if i not in exclude]
    out = list(lines)
    if kind == "ws-jitter":
        idx = rng.choice(cand)
        jitter = rng.choice(["prepend-space", "append-tab", "indent-double"])
        if jitter == "prepend-space":
            out[idx] = " " + out[idx]
        elif jitter == "append-tab":
            out[idx] = out[idx] + "\t"
        else:
            out[idx] = "  " + out[idx]
        detail = f"line{idx + 1}:{jitter}"
    elif kind == "delete-line":
        idx = rng.choice(cand)
        detail = f"line{idx + 1}:-{out[idx].strip()[:60]!r}"
        del out[idx]
    elif kind == "duplicate-line":
        idx = rng.choice(cand)
        detail = f"line{idx + 1}:dup:{out[idx].strip()[:60]!r}"
        out.insert(idx + 1, out[idx])
    elif kind == "token-swap":
        present = [(old, new) for old, new in swaps if old in "\n".join(lines)]
        old, new = rng.choice(present)
        idx = next(i for i, l in enumerate(lines) if old in l)
        out[idx] = out[idx].replace(old, new, 1)
        detail = f"line{idx + 1}:{old}->{new}"
    else:  # truncate
        keep = rng.choice(trunc_choices(len(lines)))
        out = out[:keep]
        detail = f"keep{keep}/{len(lines)}lines"
    assert out != lines, f"mutation had no effect: {tag} case{case_no} {kind}"
    return kind, out, detail


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    src_before = {}
    print(f"SCRATCH {SCRATCH}")
    print(f"SEED {seed}")
    print(f"RNG random.Random({RNG_SEED}) cases_per_target={len(KINDS)} total={len(KINDS) * len(TARGETS)}")
    # one expectation-flip under --seed: r12rev baseline post-entry expectation
    expect_r12_post = 77 if seed else 76
    if seed:
        print(f"SEED expectation-flip: r12rev baseline expected post entries 76->77 (must FAIL rc1)")
    patch_paths = {}
    for tag, (fname, pin, size) in PATCH_PINS.items():
        p = ROOT / "patches" / fname
        patch_paths[tag] = p
        ok = p.is_file() and sha_path(p) == pin and p.stat().st_size == size
        print(f"PATCH-SHA {tag} {fname} size={p.stat().st_size if p.is_file() else -1} pin_ok={ok}")
        src_before[str(p)] = sha_path(p) if p.is_file() else None
        if not ok:
            fails.append(f"patch pin mismatch {tag}")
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
    for _tag, p, _rel, _sw, _tr in TARGETS:
        src_before[str(p)] = sha_path(p) if p.is_file() else None
        if not p.is_file():
            fails.append(f"revert patch missing {p}")
    try:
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
            rc, out = run_patch(tm, patch_paths[tag], f"main/{tag}", timeout=10)
            rcs.append(rc)
            outs[tag] = out
        print(f"CANONICAL-RCS {rcs}")
        if rcs != CANON_RCS:
            fails.append(f"canonical rcs {rcs} != {CANON_RCS}")
        for rel, pin in FD17_FILES:
            pth = tm / rel
            got = (pth.stat().st_size, sha_path(pth)) if pth.is_file() else (-1, "ABSENT")
            drift = "MATCH" if got == pin else "DRIFT"
            print(f"FD17-DRIFT {rel} size={got[0]} sha={got[1]} drift={drift} copy={pth}")
            if drift != "MATCH":
                fails.append(f"FD17-state drift {rel} {got} != {pin}")
        fd17_lines = {rel: (tm / rel).read_text(errors="replace").splitlines() for rel, _p in FD17_FILES}
        fd17_text = {rel: (tm / rel).read_text(errors="replace") for rel, _p in FD17_FILES}
        # ---- baseline: unmutated FD17 copies reproduce round-5/6 verdicts ----
        def fresh_one(name, rel):
            tree = SCRATCH / name
            dst = tree / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(tm / rel, dst)
            return tree, dst

        tb, db = fresh_one("baseline-r12rev", REL_MM)
        pre_e = count_desc(db.read_text(errors="replace"))
        pre_heap = heap_raw(db.read_text(errors="replace"))
        rc_b, _o = run_patch(tb, R12REV, "baseline/r12rev")
        post_t = db.read_text(errors="replace") if db.is_file() else ""
        post_e = count_desc(post_t) if post_t else -1
        post_heap = heap_raw(post_t)
        heap_eq = (pre_heap == post_heap and len(pre_heap) == 1)
        print(f"BASELINE r12rev rc={rc_b} entries {pre_e}->{post_e} (expected->{expect_r12_post}) heap_lines={len(post_heap)} heap_byte_identical={heap_eq} heap_sha_with_newline={hashlib.sha256(post_heap[0].encode()).hexdigest() if len(post_heap) == 1 else 'NONE'}")
        if rc_b != 0 or pre_e != 89 or post_e != expect_r12_post or not heap_eq:
            fails.append(f"baseline r12rev rc={rc_b} entries {pre_e}->{post_e} expected->76 heap_eq={heap_eq}")
        tb, db = fresh_one("baseline-r14false", REL_DSC)
        rc_b, _o = run_patch(tb, R14PATCH, "baseline/r14false")
        post_t = db.read_text(errors="replace") if db.is_file() else ""
        hits = [i + 1 for i, l in enumerate(post_t.splitlines()) if l == FALSE_LINE]
        print(f"BASELINE r14false rc={rc_b} FALSE_line hits={hits} line63={post_t.splitlines()[62]!r}" if len(post_t.splitlines()) > 62 else f"BASELINE r14false rc={rc_b} hits={hits}")
        if rc_b != 0 or hits != [63]:
            fails.append(f"baseline r14false rc={rc_b} hits={hits} != [63]")
        tb, db = fresh_one("baseline-el3disable", REL_HELPER)
        rc_b, _o = run_patch(tb, EL3DIS, "baseline/el3disable")
        post_t = db.read_text(errors="replace") if db.is_file() else ""
        print(f"BASELINE el3disable rc={rc_b} cntfrq_el0={post_t.count('cntfrq_el0')} 19200000={post_t.count('19200000')} label={post_t.count(LABEL)}")
        if rc_b != 0 or post_t.count("cntfrq_el0") != 0 or post_t.count("19200000") != 0 or post_t.count(LABEL) != 1:
            fails.append(f"baseline el3disable rc={rc_b} cntfrq={post_t.count('cntfrq_el0')}")
        # ---- seeded fuzz cases ----
        rng = random.Random(RNG_SEED)
        cases = []
        for tag, ppath, rel, swaps, trunc_choices in TARGETS:
            for n in range(1, len(KINDS) + 1):
                kind, mut_lines, detail = build_case(rng, tag, rel, swaps, trunc_choices, fd17_lines[rel], n)
                cases.append((f"{tag}-{kind}-{n:02d}", tag, ppath, rel, kind, mut_lines, detail))
        print(f"FUZZ-CASES total={len(cases)} rng_seed={RNG_SEED}")
        rc_counts = {0: 0, 1: 0}
        n_timeout = 0
        n_other = 0
        violations = []
        fuzz_t0 = time.time()
        for case_id, tag, ppath, rel, kind, mut_lines, detail in cases:
            tree = SCRATCH / f"fuzz-{case_id}"
            dst = tree / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text("\n".join(mut_lines) + "\n", errors="replace")
            try:
                rc, out = run_patch(tree, ppath, f"fuzz/{case_id}", timeout=2)
            except Exception as exc:  # patch rc is the signal; never traceback
                print(f"FUZZ-CASE {case_id} patch={tag} kind={kind} detail={detail} rc=HARNESS-ERROR {exc!r}")
                violations.append(f"{case_id} harness-error {exc!r}")
                n_other += 1
                continue
            post_text = dst.read_text(errors="replace") if dst.is_file() else ""
            sane, summary = sane_and_summary(tag, post_text)
            print(f"FUZZ-CASE {case_id} patch={tag} kind={kind} detail={detail} rc={rc} markers[{summary}] sane_on_rc0={sane}")
            if rc is None:
                violations.append(f"{case_id} timeout>2s")
                n_timeout += 1
                continue
            if rc not in (0, 1):
                violations.append(f"{case_id} rc={rc} not in {{0,1}}")
                n_other += 1
                continue
            rc_counts[rc] += 1
            if "Traceback" in out:
                violations.append(f"{case_id} traceback in patch output")
            if rc == 0 and (not sane or "FAILED" in out):
                violations.append(f"{case_id} rc0 unsane markers[{summary}] failed_in_out={'FAILED' in out}")
        fuzz_wall = time.time() - fuzz_t0
        print(f"FUZZ-SUMMARY cases={len(cases)} rc0={rc_counts[0]} rc1={rc_counts[1]} timeout={n_timeout} other_rc={n_other} violations={len(violations)} wall_s={fuzz_wall:.2f}")
        for v in violations:
            print(f"VIOLATION {v}")
            fails.append(f"fuzz invariant: {v}")
        print(f"FUZZ-WALL-S {fuzz_wall:.1f} (cap 45s)")
        if fuzz_wall > 45:
            fails.append(f"fuzz wall {fuzz_wall:.1f} > 45s")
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
    print("checks: canonical 1-15 replay, FD17 pins, baseline round-5/6 verdicts verbatim, "
          "36 seeded mutation cases rc in {0,1} timeout<=2s no traceback, rc0 markers sane, "
          "fuzz wall <=45s, sources+patches re-hash, scratch absent")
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
