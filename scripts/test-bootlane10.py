#!/usr/bin/env python3
"""BOOTLANE10 harness (stdlib + system patch/diff, permanent boot lane):
quantify the remaining FD17-state -> FD2-state delta AFTER all three proved
suspect reverts (r12rev+r14false+el3disable, BOOTLANE8 matrix 8/8 rc0).

Builds three scratch copy sets under tmp/phase-bootlane10/ only:
(A) FD17-state by canonical replay steps 1-15 (fuzz=0, method from
scripts/test-bootlane5.py / test-bootlane6.py / test-bootlane8.py, shas vs
BOOTLANE5/6 tokens); (B) A + r12rev,r14false,el3disable in order
r12->r14->el3 (patch -p1 --fuzz=0 via nice -n 10); (C) FD2-state per file:
MM = pristine hakios MemoryMapLib.c, DSC = uefi a71.dsc (FD2-era), HELPER =
pristine uefi PlatformHelper.S. Then per-file B-vs-C distance: MM tuple
(name,base,size) multiset diff with method stated inline (names only in
B/C, changed-range names); DSC/HELPER via system diff -u (+/- counts, first
diff lines quoted). Remaining-delta attribution is evidence-only against
the R-row basis table in MEMMAP1-AUDIT.md:76-83 (quoted file:line at
runtime; counts basis :98-99 and net check :105): every B-only tuple must
match exactly one basis row by name+range, R12 rows must have zero B-only
matches and the 13 EXPECTED_R12 lines (BOOTLANE5) must be absent in B.
Fuzz section (basis scripts/test-bootlane8-fuzz.py): Random(0xB10), 15
cases on mutated B copies (8 token swaps, one in each B-only MM entry;
7 DSC line edits), relevant revert re-applied patch -p1 fuzz0 timeout 2s,
rc in {0,1}, no timeout/traceback, rc0 markers sane; baseline = the
task-1/2 counts computed above. --seed flips one expectation (B MM entries
76->75) and must FAIL rc1. Scratch removed in finally, verified absent.
Reference trees/patches read-only. No builds/device/flash/QEMU/network/git.
"""
import collections
import hashlib
import pathlib
import random
import re
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-bootlane10"
HAKIOS = pathlib.Path("/home/signalss/a71/hakios-devices/a71/uefi")
UEFI = pathlib.Path("/home/signalss/a71/uefi")
REL_MM = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
REL_DSC = "Platforms/Samsung/a71Pkg/a71.dsc"
REL_HELPER = "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"
HAKIOS_MM = HAKIOS / REL_MM
UEFI_DSC = UEFI / REL_DSC
UEFI_HELPER = UEFI / REL_HELPER
R12REV = ROOT / "patches/a71pkg-memmap-r12rev.patch"
R14PATCH = ROOT / "patches/a71pkg-r14-false.patch"
EL3DIS = ROOT / "patches/el3-cnt-disable.patch"
MEMMAP1 = ROOT / "MEMMAP1-AUDIT.md"
FALSE_LINE = "  gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad|FALSE"
LABEL = "ASM_FUNC (PlatformAssemblyInitialize)"
HEAP_SHA = "90d863c8fc8a00cff33d26968de4b927aa66a90c82b22118b57a08ed65f4e30e"
REVERTS = [("r12rev", R12REV, REL_MM), ("r14false", R14PATCH, REL_DSC), ("el3disable", EL3DIS, REL_HELPER)]
PRISTINE_DSC = (5712, "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53")
PRISTINE_HELPER = (212, "a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8")
PRISTINE_MM = (9123, "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99")
FD17_MM = (13521, "9854437d23ee07c35adeb43a134c3b96fffaca91c0fb83aee9903cc1e2a45d3b")
FD17_DSC = (5415, "40e25882b5ebcda449aea22fa0c7eefcb7c89ad168b368f3c383e40256528d0d")
FD17_HELPER = (701, "2caf2056c6df35389b9c36490ed05b64c61224cae23d37e63d5ce0aec4dbb441")
B_DSC_SHA = "b8d5a4db7344fbd7d02de9f30e3dece915d7c13ad994c8acae3d4219f76a3ed3"   # BOOTLANE6 R14-POST
B_HELPER_SHA = "c7038c8ba6e693383c8e7a45411a898d7bfd55b69ebfcef8cf354e752cd18709"  # BOOTLANE6 EL3-POST
EXPECTED_R12 = [  # BOOTLANE5: the 13 lines r12rev deletes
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
    '  {"DRAM Above Payload", 0xF4000000, 0x0C000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
    '  {"SEC DEBUG RDX", 0x100000000, 0x05900000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},',
    '  {"DRAM Above Payload", 0x105900000, 0xF7200000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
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
DESC_RE = re.compile(r'\{"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),')


def sha_path(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def run_patch(tree, patch_path, tag, timeout=10):
    cmd = ["nice", "-n", "10", "patch", "--batch", "--fuzz=0", "-p1",
           "-d", str(tree), "-i", str(pathlib.Path(patch_path).resolve())]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout,
                           stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired as e:
        print(f"APPLY {tag} TIMEOUT timeout={timeout}s fuzz=0")
        return None, e.stdout if isinstance(e.stdout, str) else ""
    out = r.stdout + r.stderr
    print(f"APPLY {tag} rc={r.returncode} fuzz=0")
    for line in out.splitlines():
        print(f"  | {line}")
    return r.returncode, out


def sys_diff(bpath, cpath, label_b, label_c, tag, quote_n):
    cmd = ["nice", "-n", "10", "diff", "-u", f"--label={label_b}", f"--label={label_c}",
           str(bpath), str(cpath)]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=10,
                       stdin=subprocess.DEVNULL)
    lines = (r.stdout + r.stderr).splitlines()
    adds = sum(1 for l in lines if l.startswith("+") and not l.startswith("+++"))
    dels = sum(1 for l in lines if l.startswith("-") and not l.startswith("---"))
    print(f"{tag}-DIFF rc={r.returncode} adds={adds} dels={dels} diff_lines={len(lines)}")
    for i, l in enumerate(lines[:quote_n], 1):
        print(f"{tag}-DIFF-LINE {i}: {l!r}")
    return r.returncode, adds, dels, lines


def count_desc(text):
    s = text.index("gMemoryDescriptor[] = {")
    e = text.index("\n};", s)
    return sum(1 for l in text[s:e].splitlines() if l.strip().startswith('{"'))


def parse_entries(text):
    out = []
    for i, l in enumerate(text.splitlines()):
        if l.strip().startswith('{"'):
            m = DESC_RE.search(l)
            out.append((m.group(1), int(m.group(2), 16), int(m.group(3), 16), i) if m else (None, None, None, i))
    return out


def heap_raw(text):
    return [l for l in text.splitlines(True) if l.strip().startswith('{"DXE Heap",')]


def sane_and_summary(tag, text):
    if tag == "r12rev":
        try:
            entries = count_desc(text)
        except Exception:
            return False, "entries=unparsable"
        heap = len(heap_raw(text))
        return (entries <= 128 and heap == 1), f"entries={entries} heap_lines={heap}"
    assign = text.splitlines().count(FALSE_LINE)
    return (assign <= 1 and text.count("PcdImageLargeAddressLoad|FALSE") <= 1), \
        f"dsc_assign={assign} dsc_false={text.count('PcdImageLargeAddressLoad|FALSE')}"


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    src_before = {}
    print(f"SCRATCH {SCRATCH}")
    print(f"SEED {seed}")
    expect_b_entries = 75 if seed else 76  # one expectation-flip under --seed
    if seed:
        print("SEED expectation-flip: B MM entries expected 76->75 (must FAIL rc1)")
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
    for _tag, p, _rel in REVERTS:
        src_before[str(p)] = sha_path(p) if p.is_file() else None
        if not p.is_file():
            fails.append(f"revert patch missing {p}")
    for p in (HAKIOS_MM, UEFI_DSC, UEFI_HELPER, MEMMAP1):
        src_before.setdefault(str(p), sha_path(p) if p.is_file() else None)
    basis_lines = MEMMAP1.read_text(errors="replace").splitlines() if MEMMAP1.is_file() else []
    if len(basis_lines) < 105:
        fails.append(f"basis {MEMMAP1} too short/absent ({len(basis_lines)} lines)")
    try:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        # ---- (A) FD17-state replay ----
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
        a_paths = {}
        for rel, pin in ((REL_MM, FD17_MM), (REL_DSC, FD17_DSC), (REL_HELPER, FD17_HELPER)):
            pth = tm / rel
            got = (pth.stat().st_size, sha_path(pth)) if pth.is_file() else (-1, "ABSENT")
            a_paths[rel] = pth
            print(f"SET A {rel} size={got[0]} sha={got[1]} pin={pin} drift={'MATCH' if got == pin else 'DRIFT'} copy={pth}")
            if got != pin:
                fails.append(f"A FD17-state drift {rel} {got} != {pin}")
        # ---- (B) FD17 + r12rev -> r14false -> el3disable ----
        tb = SCRATCH / "bset"
        for rel in (REL_MM, REL_DSC, REL_HELPER):
            dst = tb / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(tm / rel, dst)
        brcs = []
        for tag, ppath, _rel in REVERTS:
            rc, out = run_patch(tb, ppath, f"b/{tag}", timeout=10)
            brcs.append(rc)
            print(f"B-RC {tag} rc={rc}")
            if rc != 0:
                fails.append(f"B {tag} rc {rc} != 0")
            for bad in ("FAILED", "offset", "fuzz"):
                if bad in out:
                    fails.append(f"B {tag} output contains {bad!r}")
        b_text = {rel: (tb / rel).read_text(errors="replace") for rel in (REL_MM, REL_DSC, REL_HELPER)}
        b_paths = {rel: tb / rel for rel in (REL_MM, REL_DSC, REL_HELPER)}
        b_entries = count_desc(b_text[REL_MM])
        b_heap = heap_raw(b_text[REL_MM])
        b_heap_sha = hashlib.sha256(b_heap[0].encode()).hexdigest() if len(b_heap) == 1 else "NONE"
        print(f"B-MARKERS entries={b_entries} (expected->{expect_b_entries}) heap_lines={len(b_heap)} heap_sha={b_heap_sha} "
              f"dsc_assign={b_text[REL_DSC].splitlines().count(FALSE_LINE)} dsc_token={b_text[REL_DSC].count('PcdImageLargeAddressLoad')} "
              f"cntfrq={b_text[REL_HELPER].count('cntfrq_el0')} c192={b_text[REL_HELPER].count('19200000')} label={b_text[REL_HELPER].count(LABEL)}")
        if b_entries != expect_b_entries:
            fails.append(f"B entries {b_entries} != expected {expect_b_entries}")
        if b_heap_sha != HEAP_SHA:
            fails.append(f"B heap sha {b_heap_sha} != BOOTLANE8 {HEAP_SHA}")
        if b_text[REL_DSC].splitlines().count(FALSE_LINE) != 1:
            fails.append("B DSC FALSE assign != 1")
        if b_text[REL_HELPER].count("cntfrq_el0") != 0 or b_text[REL_HELPER].count("19200000") != 0:
            fails.append("B HELPER cntfrq/19200000 != 0")
        for rel, want_sha in ((REL_DSC, B_DSC_SHA), (REL_HELPER, B_HELPER_SHA)):
            got = sha_path(b_paths[rel])
            print(f"B-SHA-CHECK {rel} sha={got} token_ok={got == want_sha}")
            if got != want_sha:
                fails.append(f"B sha drift {rel} {got} != BOOTLANE6 {want_sha}")
        for rel in (REL_MM, REL_DSC, REL_HELPER):
            print(f"SET B {rel} size={b_paths[rel].stat().st_size} sha={sha_path(b_paths[rel])} copy={b_paths[rel]}")
        # ---- (C) FD2-state per file ----
        tc = SCRATCH / "cset"
        c_src = {REL_MM: HAKIOS_MM, REL_DSC: UEFI_DSC, REL_HELPER: UEFI_HELPER}
        c_paths, c_text = {}, {}
        for rel in (REL_MM, REL_DSC, REL_HELPER):
            dst = tc / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(c_src[rel], dst)
            c_paths[rel], c_text[rel] = dst, dst.read_text(errors="replace")
            print(f"SET C {rel} size={dst.stat().st_size} sha={sha_path(dst)} src={c_src[rel]} copy={dst}")
        c_entries = count_desc(c_text[REL_MM])
        print(f"C-MARKERS MM entries={c_entries} (hakios pristine) DSC FALSE line63={c_text[REL_DSC].splitlines()[62]!r} "
              f"assign={c_text[REL_DSC].splitlines().count(FALSE_LINE)} HELPER cntfrq={c_text[REL_HELPER].count('cntfrq_el0')} "
              f"c192={c_text[REL_HELPER].count('19200000')} label={c_text[REL_HELPER].count(LABEL)}")
        if (c_paths[REL_MM].stat().st_size, sha_path(c_paths[REL_MM])) != PRISTINE_MM:
            fails.append("C MM != pristine hakios pin")
        if c_entries != 71:
            fails.append(f"C MM entries {c_entries} != 71")
        if c_text[REL_DSC].splitlines()[62] != FALSE_LINE or c_text[REL_DSC].splitlines().count(FALSE_LINE) != 1:
            fails.append("C DSC FALSE at :63 x1 check failed")
        if (c_paths[REL_DSC].stat().st_size, sha_path(c_paths[REL_DSC])) != PRISTINE_DSC:
            fails.append("C DSC != FD2-era uefi pin")
        if c_text[REL_HELPER].count("cntfrq_el0") != 0:
            fails.append("C HELPER cntfrq != 0")
        if (c_paths[REL_HELPER].stat().st_size, sha_path(c_paths[REL_HELPER])) != PRISTINE_HELPER:
            fails.append("C HELPER != pristine uefi pin")
        # ---- task2: MM B-vs-C tuple distance ----
        print("MM-METHOD tuples=(name,base,size) parsed from stripped-{\" lines (BOOTLANE4 method); "
              "multiset Counter diff; identical=sum((B&C).values); changed-range names=set(B-only names)&set(C-only names)")
        b_ent = parse_entries(b_text[REL_MM])
        c_ent = parse_entries(c_text[REL_MM])
        if len(b_ent) != b_entries or len(c_ent) != c_entries:
            fails.append(f"parse_entries counts {len(b_ent)}/{len(c_ent)} != count_desc {b_entries}/{c_entries}")
        if any(t[0] is None for t in b_ent + c_ent):
            fails.append("unparsable descriptor line in B/C")
        b_tuples = [(n, a, s) for n, a, s, _i in b_ent]
        c_tuples = [(n, a, s) for n, a, s, _i in c_ent]
        b_counter, c_counter = collections.Counter(b_tuples), collections.Counter(c_tuples)
        identical = sum((b_counter & c_counter).values())

        def only_in(src, other_counter):
            left = collections.Counter(other_counter)
            out = []
            for t in src:
                if left[t] > 0:
                    left[t] -= 1
                else:
                    out.append(t)
            return out

        b_only = only_in(b_tuples, c_counter)
        c_only = only_in(c_tuples, b_counter)
        names_b_only = sorted({t[0] for t in b_only})
        names_c_only = sorted({t[0] for t in c_only})
        changed_range = sorted(set(names_b_only) & set(names_c_only))
        print(f"MM-DIST B_entries={b_entries} C_entries={c_entries} identical_tuples={identical} "
              f"B_only_tuples={len(b_only)} C_only_tuples={len(c_only)} changed_range_names={changed_range}")
        print(f"MM-NAMES only_in_B={names_b_only} only_in_C={names_c_only}")
        pure_b = sorted({t[0] for t in b_tuples} - {t[0] for t in c_tuples})
        pure_c = sorted({t[0] for t in c_tuples} - {t[0] for t in b_tuples})
        print(f"MM-NAMES-PURE only_names_in_B={pure_b} only_names_in_C={pure_c}")
        if pure_b != ['PIL ADSP', 'PIL CDSP Heap Tail', 'PIL GPU', 'PIL IPA FW', 'PIL IPA GSI', 'PIL NPU', 'WLAN MSA'] or pure_c != ['DRAM Above Kernel', 'DRAM Above Payload']:
            fails.append(f"pure name sets B={pure_b} C={pure_c}")
        for n, a, s in b_only:
            print(f"MM-BONLY name={n!r} base=0x{a:08X} size=0x{s:08X}")
        for n, a, s in c_only:
            print(f"MM-CONLY name={n!r} base=0x{a:08X} size=0x{s:08X}")
        if len(b_ent) != b_entries or b_only and identical + len(b_only) != b_entries:
            fails.append("MM tuple arithmetic inconsistent")
        # ---- task2: patch provenance over ALL patches/*.patch (scope quoted) ----
        patch_files = sorted((ROOT / "patches").glob("*.patch"))
        patch_texts = {p.name: p.read_text(errors="replace").splitlines() for p in patch_files}
        print(f"PROVENANCE-SCOPE files={len(patch_files)} glob=patches/*.patch dir={ROOT / 'patches'}")
        # DXE Heap changed-range tuples verbatim (both sides, full descriptor line)
        for side, txt, ents in (("B", b_text[REL_MM], b_ent), ("C", c_text[REL_MM], c_ent)):
            for n, a, s, li in ents:
                if n == "DXE Heap":
                    print(f"HEAP-TUPLE {side} name='DXE Heap' base=0x{a:08X} size=0x{s:08X} line{li + 1}={txt.splitlines()[li]!r}")
        heap_patches = sorted({fn for fn, ls in patch_texts.items() if any("DXE Heap" in l for l in ls)})
        print(f"HEAP-PATCHES search='DXE Heap' patches={heap_patches} count={len(heap_patches)}")

        def provenance(names, side):
            for nm in names:
                hits = [(fn, i + 1, l) for fn, ls in sorted(patch_texts.items())
                        for i, l in enumerate(ls) if nm in l]
                cls = "provenanced-by-patchname" if hits else "unprovenanced-x0"
                basenames = sorted({h[0] for h in hits})
                print(f"PROVENANCE {side} name={nm!r} class={cls} hits={len(hits)} patches={basenames}")
                for fn, ln, l in hits[:2]:
                    print(f"PROVENANCE-HIT {side} {nm!r} {fn}:{ln}: {l!r}")
                if side == "B-only" and not hits:
                    fails.append(f"B-only unprovenanced {nm}")
                if side == "C-only" and not hits:
                    fails.append(f"C-only unprovenanced {nm}")

        provenance([t[0] for t in b_only], "B-only")
        print(f"C-ONLY-PRISTINE-PRESENCE names_in_C={[t[0] for t in c_only]} (C = pristine hakios copy, presence by construction; patch hits above)")
        provenance([t[0] for t in c_only], "C-only")
        # ---- task2: DSC / HELPER system diffs ----
        drc, d_add, d_del, _dl = sys_diff(b_paths[REL_DSC], c_paths[REL_DSC], "B/a71.dsc", "C/a71.dsc", "DSC", 10)
        if drc not in (0, 1):
            fails.append(f"DSC diff rc {drc} not in {{0,1}}")
        # ---- task3: DSC B->C diff categorization ----
        def false_locs(txt):
            return [i + 1 for i, l in enumerate(txt.splitlines()) if l == FALSE_LINE]

        b_false, c_false = false_locs(b_text[REL_DSC]), false_locs(c_text[REL_DSC])
        b_tok_lines = [i + 1 for i, l in enumerate(b_text[REL_DSC].splitlines()) if "PcdImageLargeAddressLoad" in l]
        c_tok_lines = [i + 1 for i, l in enumerate(c_text[REL_DSC].splitlines()) if "PcdImageLargeAddressLoad" in l]
        print(f"DSC-CATS FALSE_line B={b_false} C={c_false} PcdImageLargeAddressLoad_lines B={b_tok_lines} C={c_tok_lines}")
        if b_false != [63] or c_false != [63]:
            fails.append(f"DSC FALSE line locs B={b_false} C={c_false} != [63]/[63]")
        minus = [l for l in _dl if l.startswith("-") and not l.startswith("---")]
        plus = [l for l in _dl if l.startswith("+") and not l.startswith("+++")]
        for i, l in enumerate(minus[:10], 1):
            print(f"DSC-DIFF-MINUS {i}: {l!r}")
        for i, l in enumerate(plus[:10], 1):
            print(f"DSC-DIFF-PLUS {i}: {l!r}")
        print(f"DSC-CATS other-tokens-see-DSC-DIFF-MINUS/PLUS-first10-each adds={d_add} dels={d_del}")
        h_b_sha, h_c_sha = sha_path(b_paths[REL_HELPER]), sha_path(c_paths[REL_HELPER])
        print(f"HELPER-SHA B={h_b_sha} C={h_c_sha} identical={h_b_sha == h_c_sha}")
        hrc, h_add, h_del, _hl = sys_diff(b_paths[REL_HELPER], c_paths[REL_HELPER],
                                          "B/PlatformHelper.S", "C/PlatformHelper.S", "HELPER", 5)
        if hrc not in (0, 1) or (h_b_sha == h_c_sha) != (hrc == 0):
            fails.append(f"HELPER diff rc {hrc} inconsistent with sha identical={h_b_sha == h_c_sha}")
        # ---- task4: HELPER B->C adds/dels verbatim all, classified ----
        h_minus = [l for l in _hl if l.startswith("-") and not l.startswith("---")]
        h_plus = [l for l in _hl if l.startswith("+") and not l.startswith("+++")]

        def hclass(l):
            tags = []
            if "cntfrq_el0" in l:
                tags.append("cntfrq")
            if "19200000" in l:
                tags.append("19200000")
            if "PlatformAssemblyInitialize" in l:
                tags.append("label")
            if l.strip().endswith(("ret",)) or "ret" == l.strip():
                tags.append("ret")
            return "+".join(tags) if tags else "other"

        for i, l in enumerate(h_minus, 1):
            print(f"HELPER-DEL {i} class={hclass(l)}: {l!r}")
        for i, l in enumerate(h_plus, 1):
            print(f"HELPER-ADD {i} class={hclass(l)}: {l!r}")
        b_cnt = b_text[REL_HELPER].count("cntfrq_el0")
        print(f"HELPER-DETAIL B_cntfrq_el0={b_cnt} dels={len(h_minus)} adds={len(h_plus)}")
        if b_cnt != 0:
            fails.append(f"B HELPER cntfrq {b_cnt} != 0")
        if (len(h_minus), len(h_plus)) != (12, 1):
            fails.append(f"HELPER dels/adds {len(h_minus)}/{len(h_plus)} != 12/1")
        # ---- task3: attribution vs MEMMAP1 basis rows (evidence only) ----
        for ln_no in (98, 99, 105):
            print(f"BASIS MEMMAP1-AUDIT.md:{ln_no}: {basis_lines[ln_no - 1]!r}")
        print("ATTRIBUTION-METHOD each B-only tuple matched by name+range `0xBASE+0xSIZE` to exactly one "
              "MEMMAP1-AUDIT.md basis row (**Rxx** token on that line); no other mapping assumed")
        step_counts = collections.Counter()
        groups = collections.Counter()
        for n, a, s in b_only:
            range_str = f"`0x{a:08X}+0x{s:08X}`"
            matches = [(i + 1, l) for i, l in enumerate(basis_lines) if range_str in l and f"`{n}`" in l]
            step = "UNKNOWN"
            if len(matches) == 1:
                for cand in ("R08", "R09", "R11", "R12", "R18"):
                    if f"**{cand}**" in matches[0][1]:
                        step = cand
                        break
            step_counts[step] += 1
            prefix = "DRAM Above*" if n.startswith("DRAM Above") else (n.split()[0] + (" *" if " " in n else "*"))
            groups[prefix] += 1
            basis_ref = f"MEMMAP1-AUDIT.md:{matches[0][0]}" if len(matches) == 1 else f"matches={len(matches)}"
            print(f"ATTRIBUTION name={n!r} range={range_str} step={step} basis={basis_ref} "
                  f"line={matches[0][1]!r}" if len(matches) == 1 else
                  f"ATTRIBUTION name={n!r} range={range_str} step={step} basis={basis_ref}")
            if step == "UNKNOWN":
                fails.append(f"B-only tuple unattributed {n} {range_str} matches={len(matches)}")
        r12_present = [l for l in EXPECTED_R12 if l in b_text[REL_MM].splitlines()]
        print(f"ATTRIBUTION-GROUPS prefix={dict(sorted(groups.items()))} DRAM_Above_count={groups.get('DRAM Above*', 0)} "
              f"step_counts={dict(sorted(step_counts.items()))} R12_EXPECTED_lines_present_in_B={len(r12_present)}")
        print(f"REMAINING-IN-B steps={sorted(k for k in step_counts if k != 'UNKNOWN')} "
              f"basis=MEMMAP1-AUDIT.md:98-99 counts R08=1/R09=3/R11=3/R12=13/R18=1 with R12 matching 0 B-only tuples above; "
              f"no speculation beyond basis rows")
        if dict(step_counts) != {"R08": 1, "R09": 3, "R11": 3, "R18": 1}:
            fails.append(f"attribution step_counts {dict(step_counts)} != R08=1,R09=3,R11=3,R18=1")
        if r12_present:
            fails.append(f"R12 lines still present in B: {r12_present}")
        # ---- task4: fuzz on mutated B copies, Random(0xB10), <=15 cases ----
        print(f"FUZZ-BASELINE verbatim B_entries={b_entries} C_entries={c_entries} identical_tuples={identical} "
              f"B_only={len(b_only)} C_only={len(c_only)} changed_range={changed_range} DSC_diff_rc={drc} adds={d_add} dels={d_del} "
              f"HELPER_identical={h_b_sha == h_c_sha} HELPER_diff_rc={hrc} adds={h_add} dels={h_del}")
        rng = random.Random(0xB10)
        cases = []
        b_lines = b_text[REL_MM].splitlines()
        for idx, (n, a, s) in enumerate(b_only):
            line_idx = next(i for i, l in enumerate(b_lines) if DESC_RE.search(l) and
                            (DESC_RE.search(l).group(1), int(DESC_RE.search(l).group(2), 16),
                             int(DESC_RE.search(l).group(3), 16)) == (n, a, s))
            field = rng.choice(["base", "size"])
            old = f"0x{a:08X}" if field == "base" else f"0x{s:08X}"
            new = old[:-1] + ("1" if old[-1] != "1" else "2")
            mut = list(b_lines)
            mut[line_idx] = mut[line_idx].replace(old, new, 1)
            cases.append((f"mm-swap-{idx + 1:02d}", "r12rev", REL_MM, mut,
                          f"B-only {n!r} line{line_idx + 1} {field} {old}->{new}"))
        dsc_lines = b_text[REL_DSC].splitlines()
        dsc_kinds = ["ws-jitter", "delete-line", "duplicate-line", "edit-token",
                     "ws-jitter", "delete-line", "duplicate-line"]
        for j, kind in enumerate(dsc_kinds, 1):
            mut = list(dsc_lines)
            # first two DSC cases hit r14 hunk-context lines (60-66 copy lines)
            li = rng.choice([59, 60, 61, 63, 64, 65]) if j <= 2 else rng.randrange(len(mut))
            if kind == "ws-jitter":
                mut[li] = rng.choice([" ", "\t"]) + mut[li]
                detail = f"line{li + 1}:ws-jitter"
            elif kind == "delete-line":
                detail = f"line{li + 1}:-{mut[li].strip()[:50]!r}"
                del mut[li]
            elif kind == "duplicate-line":
                detail = f"line{li + 1}:dup:{mut[li].strip()[:50]!r}"
                mut.insert(li + 1, mut[li])
            else:
                toks = [t for t in ("PcdImageLargeAddressLoad", "0xA1000000", "MU-SISTER-AUDIT.md", "DDR Memory")
                        if t in mut[li]]
                if toks:
                    old_t = rng.choice(toks)
                    mut[li] = mut[li].replace(old_t, old_t + "X", 1)
                    detail = f"line{li + 1}:edit {old_t}->X"
                else:
                    mut[li] = mut[li] + " #fz"
                    detail = f"line{li + 1}:edit-append"
            cases.append((f"dsc-{kind}-{j:02d}", "r14false", REL_DSC, mut, detail))
        print(f"FUZZ-CASES total={len(cases)} rng=Random(0xB10)={0xB10}")
        patch_by_tag = {t: p for t, p, _r in REVERTS}
        rc_counts = {0: 0, 1: 0}
        n_timeout = n_other = 0
        violations = []
        fuzz_t0 = time.time()
        for case_id, tag, rel, mut, detail in cases:
            tree = SCRATCH / f"fuzz-{case_id}"
            dst = tree / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text("\n".join(mut) + "\n", errors="replace")
            try:
                rc, out = run_patch(tree, patch_by_tag[tag], f"fuzz/{case_id}", timeout=2)
            except Exception as exc:  # patch rc is the signal; never traceback
                print(f"FUZZ-CASE {case_id} patch={tag} detail={detail} rc=HARNESS-ERROR {exc!r}")
                violations.append(f"{case_id} harness-error {exc!r}")
                n_other += 1
                continue
            post_text = dst.read_text(errors="replace") if dst.is_file() else ""
            sane, summary = sane_and_summary(tag, post_text)
            print(f"FUZZ-CASE {case_id} patch={tag} detail={detail} rc={rc} markers[{summary}] sane_on_rc0={sane}")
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
                violations.append(f"{case_id} rc0 unsane markers[{summary}]")
        fuzz_wall = time.time() - fuzz_t0
        print(f"FUZZ-SUMMARY cases={len(cases)} rc0={rc_counts[0]} rc1={rc_counts[1]} timeout={n_timeout} "
              f"other_rc={n_other} violations={len(violations)} wall_s={fuzz_wall:.2f}")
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
    print("checks: A replay+pins, B rc table+markers+BOOTLANE6 shas, C FD2 pins+markers, "
          "MM B-vs-C tuple distance+name sets, DSC/HELPER system diff counts+quoted lines, "
          "attribution vs MEMMAP1 basis rows, 15-case Random(0xB10) fuzz on B copies, "
          "sources+patches+basis re-hash, scratch absent")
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
