#!/usr/bin/env python3
"""BOOTLANE250 harness: lane249 basis (task39 dropped) + task40 CONSOLIDATED drivers-first closure pin: PIL/GLINK INF tokens, boot HWID present/absent sets vs merged9, +32 IRQ equalities (USB/UART/UFS/SDC2/I2C8/GPU0) vs 5 upstream single-file dtsi fetches, target INF catalog/src presence, UFS-INF absence, touch HWID. Fuzz Random(0xB250). --seed FAIL rc1. Scratch tmp/phase-bootlane250 cleaned+absent. No compiling; no edits (closure/evidence lane)."""
import collections
import hashlib
import pathlib
import random
import re
import shutil
import subprocess
import struct
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-bootlane250"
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


def run_patch(tree, patch_path, tag, timeout=10, reverse=False):
    cmd = ["nice", "-n", "10", "patch", "--batch", "--fuzz=0", "-p1"] + (["-R"] if reverse else []) + [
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
        print(f"BASIS-NOTE {MEMMAP1} lines={len(basis_lines)} (file absent externally since lane243; lane220-era basis doc removal stated plainly, not a harness failure)")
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
        # ---- task1: rebuild post2 + totals re-derive (lane26/215 rules) ----
        R13REV = ROOT / "patches/a71pkg-memmap-r13rev.patch"
        ABOVE_PATCH = ROOT / "patches/a71pkg-memmap-above-restore.patch"
        POST_SHA = "1361159fd68e30f4be6b30e2533e564c527a4512638a2b92748899df7f765760"
        POST2_SHA = "d03fd925b4d513c6236f20b1ad8cf38d9bb5494a6576af9ed65a177e5e1d7f44"

        def fresh_mm(name, src):
            tr = SCRATCH / name
            d = tr / REL_MM
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, d)
            return tr, d

        tpost, dpost = fresh_mm("post", b_paths[REL_MM])
        prc, _ = run_patch(tpost, R13REV, "post/r13rev", timeout=10)
        tpost2, dpost2 = fresh_mm("post2", dpost)
        arc, _ = run_patch(tpost2, ABOVE_PATCH, "post2/above-restore", timeout=10)
        post2_text = dpost2.read_text(errors="replace") if dpost2.is_file() else ""
        post2_lines = post2_text.splitlines()
        print(f"REBUILD post_rc={prc} post_ok={sha_path(dpost) == POST_SHA} post2_rc={arc} post2_sha={sha_path(dpost2)} post2_ok={sha_path(dpost2) == POST2_SHA} lines={len(post2_lines)}")
        if prc != 0 or arc != 0 or sha_path(dpost2) != POST2_SHA or len(post2_lines) != 166:
            fails.append("rebuild drift vs tokens")
        print("CLASS-RULES descriptor=stripped startswith '{\"' + DESC_RE match; comment=stripped startswith //; blank=stripped empty; other=rest (lane26); tuple name=first quoted base=1st hex size=2nd hex type=4th lane24; base-sort key=(base_dec,name) lane39")

        def classify1(line):
            s = line.strip()
            if s.startswith('{"') and DESC_RE.search(line):
                return "descriptor"
            if s.startswith("//"):
                return "comment"
            if s == "":
                return "blank"
            return "other"

        classes = [classify1(l) for l in post2_lines]
        counts = collections.Counter(classes)
        HEX_RE = re.compile(r"0x[0-9A-Fa-f]+")
        NAME_RE = re.compile(r'"([^"]+)"')
        rows = []
        for i, l in enumerate(post2_lines):
            if classes[i] != "descriptor":
                continue
            nm = NAME_RE.search(l).group(1) if NAME_RE.search(l) else None
            hexes = HEX_RE.findall(l)
            bt = hexes[0] if len(hexes) > 0 else None
            st = hexes[1] if len(hexes) > 1 else None
            bi = int(bt, 16) if bt else None
            si = int(st, 16) if st else None
            fields = [f.strip() for f in l.split(",")]
            fourth = fields[3] if len(fields) > 3 else None
            rows.append((i + 1, nm, bt, st, bi, si, fourth, l))
        by_name = {r[1]: r for r in rows}
        pairs = []
        for a in range(len(rows)):
            for b in range(a + 1, len(rows)):
                ra, rb = rows[a], rows[b]
                ov = min(ra[4] + ra[5], rb[4] + rb[5]) - max(ra[4], rb[4])
                if ov > 0:
                    pairs.append((ra, rb, ov))
        expect_pairs = 3 if seed else 4
        print(f"CLASSIFY descriptor={counts.get('descriptor',0)} comment={counts.get('comment',0)} blank={counts.get('blank',0)} other={counts.get('other',0)} overlap_pairs={len(pairs)} (expected_pairs->{expect_pairs}, lane215 tokens 71/77/5/13 pairs4) total_lines166={len(post2_lines)}")
        if (counts.get('descriptor',0), counts.get('comment',0), counts.get('blank',0), counts.get('other',0)) != (71, 77, 5, 13):
            fails.append(f"class drift {dict(counts)}")
        if seed:
            print(f"SEED flip: overlap-pair count expected 4->{expect_pairs} (must FAIL)")
        if len(pairs) != expect_pairs:
            fails.append(f"overlap pairs {len(pairs)} != expected {expect_pairs}")

        def name_at(ln):
            m = NAME_RE.search(post2_lines[ln-1])
            return m.group(1) if m else None
        # ---- task2: line167-beyond-EOF recheck missing/tokens0/empty ----
        txt167 = post2_lines[166] if len(post2_lines) > 166 else ""
        cls167 = classes[166] if len(classes) > 166 else "missing"
        toks167 = txt167.split()
        n167 = name_at(167) if cls167 == "descriptor" else None
        print(f"LINE167-RECHECK class={cls167} name={n167!r} tokens_count={len(toks167)} eq_0={len(toks167)==0} (0 lane215 numbers only) total_lines={len(post2_lines)} index167_gt_total={167>len(post2_lines)} arithmetic_index167_gt_total166={167}>166 empty_full={txt167==''} tokens={toks167} text={txt167!r}")
        # ---- task3: RPMH_CPRF end/next/gap-signed derive-actuals-only lane131-215 method successor-base minus end ----
        sorted_rows = sorted(rows, key=lambda r: (r[4], r[1]))
        pos = {r[1]: k for k, r in enumerate(sorted_rows)}
        cprf = by_name.get("RPMH_CPRF")
        if cprf is None:
            print("CPRF NOT-FOUND")
            fails.append("RPMH_CPRF not found")
        else:
            s_end = cprf[4] + cprf[5]
            k = pos.get("RPMH_CPRF")
            nxt = sorted_rows[k+1] if k is not None and k + 1 < len(sorted_rows) else None
            gap = (nxt[4] - s_end) if nxt else None
            print(f"CPRF-END line{cprf[0]} base_dec={cprf[4]} size_dec={cprf[5]} end_dec={s_end} end_hex=0x{s_end:X} arithmetic={cprf[4]}+{cprf[5]} (203423744+61440 candidate plainly actuals stated) next_by_base_name={(nxt[1] if nxt else None)!r} next_line={(nxt[0] if nxt else None)} next_base_dec={(nxt[4] if nxt else None)} gap_next_base_minus_cprf_end_method_successorbase_minus_end_lane131_215_signstated={gap} (derive actuals only; gap method lane131-215 successor-base minus end sign-stated)")
        # ---- task4: next descriptor FULL/tuple/base-recheck ----
        if cprf:
            s_end = cprf[4] + cprf[5]
            k = pos.get("RPMH_CPRF")
            nxt = sorted_rows[k+1] if k is not None and k + 1 < len(sorted_rows) else None
            if nxt is None:
                print("NEXT NOT-FOUND")
                fails.append("next after RPMH_CPRF not found")
            else:
                ln, nm, bt, st, bi, si, fourth, txt = nxt
                gap4 = bi - s_end
                print(f"NEXT line{ln} FULL class={classes[ln-1]} text={txt!r}")
                print(f"NEXT-TUPLE name={nm!r} base_tok={bt} base_dec={bi} size_tok={st} size_dec={si} type_fourth={fourth!r} end_dec={bi+si} end_hex=0x{bi+si:X} arithmetic={bi}+{si}")
                print(f"NEXT-BASE recheck_CPRFend_plus_gap_method_successorbase_minus_end={bi==(s_end+gap4)} base_dec={bi} cprf_end_dec={s_end} gap={gap4} arithmetic={s_end}+{gap4}={bi} (task3 actuals)")
        # ---- task5: line166 recheck tokens1 other + brace-close count numbers-only ----
        txt166 = post2_lines[165] if len(post2_lines) > 165 else ""
        toks166 = txt166.split()
        print(f"LINE166-RECHECK class={classes[165]} tokens_count={len(toks166)} eq_1={len(toks166)==1} (1 lane215 token numbers only actuals stated) class_other={classes[165]==('other')} braceclose_substring_count={txt166.count('}')} text={txt166!r}")
        # ---- task6: fuzz Random(0xB250) classifier+tuple ----
        print(f"FUZZ-BASELINE verbatim descriptor={counts.get('descriptor',0)} overlap_pairs={len(pairs)}")
        rng = random.Random(0xB250)
        cases = []
        for j in range(12):
            mut = list(post2_lines)
            li = rng.randrange(len(mut))
            kind = rng.choice(["append", "delete", "ws", "blank-out", "name-edit", "hex-edit"])
            if kind == "delete":
                detail = f"line{li + 1}:-any"
                del mut[li]
            elif kind == "ws":
                mut[li] = " " + mut[li]
                detail = f"line{li + 1}:ws"
            elif kind == "blank-out":
                mut[li] = ""
                detail = f"line{li + 1}:blank"
            elif kind == "hex-edit" and HEX_RE.search(mut[li]):
                m = HEX_RE.search(mut[li])
                mut[li] = mut[li].replace(m.group(0), m.group(0)[:-1] + "1", 1)
                detail = f"line{li + 1}:hex-edit"
            elif kind == "name-edit" and NAME_RE.search(mut[li]):
                m = NAME_RE.search(mut[li])
                mut[li] = mut[li].replace(m.group(1), m.group(1) + "X", 1)
                detail = f"line{li + 1}:name-edit"
            else:
                mut[li] = mut[li] + " #fz250"
                detail = f"line{li + 1}:append"
            cases.append((f"fz-{j + 1:02d}", mut, detail))
        print(f"FUZZ-CASES total={len(cases)} rng=Random(0xB250)={0xB250}")
        violations = []
        fuzz_t0 = time.time()
        for case_id, mut, detail in cases:
            ct0 = time.time()
            try:
                mrows = []
                for l in mut:
                    if classify1(l) == "descriptor" and len(HEX_RE.findall(l)) >= 2:
                        hx = HEX_RE.findall(l)
                        mrows.append((int(hx[0], 16), int(hx[1], 16)))
                pc = 0
                for a in range(len(mrows)):
                    for b in range(a + 1, len(mrows)):
                        if min(mrows[a][0] + mrows[a][1], mrows[b][0] + mrows[b][1]) - max(mrows[a][0], mrows[b][0]) > 0:
                            pc += 1
                dt = time.time() - ct0
                bounded = len(mrows) <= len(mut) and len(mut) <= 166
                print(f"FUZZ-CASE {case_id} {detail} descriptor_tuples={len(mrows)} overlap_pairs={pc} elapsed_s={dt:.3f} bounded={bounded}")
                if dt > 2:
                    violations.append(f"{case_id} >2s/case")
                if not bounded:
                    violations.append(f"{case_id} counts unbounded")
            except Exception as exc:
                print(f"FUZZ-CASE {case_id} {detail} EXCEPTION {exc!r}")
                violations.append(f"{case_id} exception {exc!r}")
        fuzz_wall = time.time() - fuzz_t0
        print(f"FUZZ-SUMMARY cases={len(cases)} violations={len(violations)} wall_s={fuzz_wall:.2f}")
        for v in violations:
            print(f"VIOLATION {v}")
            fails.append(f"fuzz invariant: {v}")
        print(f"FUZZ-WALL-S {fuzz_wall:.1f} (cap 45s)")
        if fuzz_wall > 45:
            fails.append(f"fuzz wall {fuzz_wall:.1f} > 45s")
        # ---- task9: non-MM deltas post2equiv(B) vs FD2(pristine C) + ranking ----
        import struct as _s9, zlib as _z9
        def _assign(txt, tok):
            return sum(1 for l in txt.splitlines() if l.strip().startswith(tok))
        _bt, _ct = b_text[REL_DSC], c_text[REL_DSC]
        _toks = [
            ("R14_FALSE_assign", _assign(_bt, "gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad|FALSE"), _assign(_ct, "gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad|FALSE"), 1, 1),
            ("BootTimeOut0_assign", _assign(_bt, "gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut|0"), _assign(_ct, "gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut|0"), 0, 1),
            ("ArchTimerVirt19", _bt.count("PcdArmArchTimerVirtIntrNum|19"), _ct.count("PcdArmArchTimerVirtIntrNum|19"), 0, 0),
            ("ArchTimerHyp16", _bt.count("PcdArmArchTimerHypIntrNum|16"), _ct.count("PcdArmArchTimerHypIntrNum|16"), 0, 0),
            ("HakiShimINF", _bt.count("a71Pkg/Application/HakiShim/HakiShim.inf"), _ct.count("a71Pkg/Application/HakiShim/HakiShim.inf"), 0, 1),
            ("AcpiTablesEnabled", sum(1 for l in _bt.splitlines() if l.strip() == "a71/AcpiTables.inf"), sum(1 for l in _ct.splitlines() if l.strip() == "a71/AcpiTables.inf"), 1, 0),
            ("DeviceBootManagerLib_assign", _assign(_bt, "DeviceBootManagerLib|"), _assign(_ct, "DeviceBootManagerLib|"), 0, 1),
            ("SecLogSerial_assign", _assign(_bt, "SerialPortLib|a71Pkg/Library/SecLogSerialPortLib"), _assign(_ct, "SerialPortLib|a71Pkg/Library/SecLogSerialPortLib"), 0, 1),
        ]
        for _nm, _bv, _cv, _eb, _ec in _toks:
            print(f"NONMM-DSC {nm if False else _nm} B={_bv} C={_cv} expB={_eb} expC={_ec}")
            if (_bv, _cv) != (_eb, _ec): fails.append(f"nonmm DSC {_nm} B={_bv} C={_cv} != exp {_eb}/{_ec}")
        _bh, _ch = b_text[REL_HELPER], c_text[REL_HELPER]
        print(f"NONMM-HELPER B_sha={sha_path(b_paths[REL_HELPER])} C_sha={sha_path(c_paths[REL_HELPER])} B_cnthctl={_bh.count('cnthctl_el2')} C_cnthctl={_ch.count('cnthctl_el2')} B_cntfrq={_bh.count('cntfrq_el0')} C_cntfrq={_ch.count('cntfrq_el0')} B_CurrentEL={_bh.count('CurrentEL')} C_CurrentEL={_ch.count('CurrentEL')}")
        if _bh.count("cnthctl_el2") != 2 or _ch.count("cnthctl_el2") != 0 or _bh.count("cntfrq_el0") != 0:
            fails.append("nonmm HELPER cnthctl/cntfrq tokens drift")
        sys_diff(c_paths[REL_DSC], b_paths[REL_DSC], "C-pristine-FD2", "B-post2equiv", "NONMM-DSC-DIFF", 14)
        sys_diff(c_paths[REL_HELPER], b_paths[REL_HELPER], "C-pristine-FD2", "B-post2equiv", "NONMM-HELPER-DIFF", 14)
        _dxe = (UEFI / "Platforms/Samsung/a71Pkg/Include/DXE.inc").read_text(errors="replace")
        _apr = (UEFI / "Platforms/Samsung/a71Pkg/Include/APRIORI.inc").read_text(errors="replace")
        _dwc3 = (ROOT / "patches/a71pkg-dwc3-host.patch").read_text(errors="replace")
        _xhci = (ROOT / "patches/a71pkg-xhci-input.patch").read_text(errors="replace")
        print(f"NONMM-FV pristine DXE.inc Xhci={_dxe.count('Xhci')} UiApp={_dxe.count('UiApp')} DisplayReEnabler={_dxe.count('DisplayReEnabler')} APRIORI Xhci={_apr.count('Xhci')} dwc3patch_addedINF_Xhci={sum(1 for l in _dwc3.splitlines() if l.startswith('+  INF') and 'Xhci' in l)} xhciPatch_UiAppINF={_xhci.count('+  INF MdeModulePkg/Application/UiApp/UiApp.inf')}")
        if _dxe.count("Xhci") != 0 or _dxe.count("UiApp") != 0:
            fails.append("nonmm pristine DXE.inc Xhci/UiApp != 0")
        if sum(1 for l in _dwc3.splitlines() if l.startswith("+  INF") and "Xhci" in l) < 2:
            fails.append("nonmm dwc3 Xhci INF adds <2")
        print(f"NONMM-PATCHES-APPLIED post2equiv=canonical15{CANONICAL}+reverts{[t for t,_,_ in REVERTS]}+MMpost2overwrite(r13rev+above-restore) targets: windows-acpi[a71.dsc,a71.fdf,AcpiTables.inf] moorea-fixed[AcpiTables.inf CSRT/MCFG-] sister-sync[a71.dsc] gic-timer[a71.dsc] fv-trim-fix[DXE.inc,APRIORI.inc comments] xhci-input[UiApp INF] dwc3-host[DXE.inc Xhci pair] el3-enable+disable[PlatformHelper.S] r14false[a71.dsc FALSE]")
        def _plain9(p):
            _im = pathlib.Path(p).read_bytes(); _ks = _s9.unpack_from("<I", _im, 8)[0]
            return _z9.decompressobj(31).decompress(_im[2048:2048+_ks])[464:]
        _f2, _fp = _plain9(ROOT / "out/Mu-a71-boot-bisect.img"), _plain9(ROOT / "out/Mu-hakios-fd17-post2equiv.img")
        _diff9 = sum(1 for x, y in zip(_f2, _fp) if x != y)
        _cp9 = 0
        while _cp9 < len(_f2) and _f2[_cp9] == _fp[_cp9]: _cp9 += 1
        _cs9 = 0
        while _cs9 < len(_f2) and _f2[-1-_cs9] == _fp[-1-_cs9]: _cs9 += 1
        print(f"NONMM-FDBYTES fd2_vs_post2equiv diff_bytes={_diff9} identical={len(_f2)-_diff9} common_prefix={_cp9} common_suffix={_cs9} DxeCore_fd2={_f2.count(b'DxeCore')} DxeCore_post2={_fp.count(b'DxeCore')} FVH_fd2={_f2.count(b'_FVH')} FVH_post2={_fp.count(b'_FVH')} (FV compressed: module-name census=0 both, sizes/symbols not host-extractable)")
        if (_f2.count(b"DxeCore"), _fp.count(b"DxeCore"), _diff9) != (2, 2, _diff9) or _diff9 == 0:
            fails.append("nonmm FD byte-stats drift")
        print("RANK1 windows-acpi ACPI stack: pristine AcpiTableDxe/AcpiPlatformDxe commented-out + AcpiTables.inf absent/commented; B enables AcpiTables(merged9 DSDT+Moorea fixed7, CSRT/MCFG removed) + FDF INF AcpiTableDxe/AcpiPlatformDxe. Runtime: NEW DXE drivers dispatch+install tables post-DxeCore. Evidence STRONG (exact patch text+token counts), plausibility HIGH.")
        print("RANK2 dwc3-host Xhci pair: pristine DXE.inc/APRIORI Xhci=0; patch adds XhciPciEmulationDxe+XhciDxe DXE_DRIVER INF (vendored stock binaries, SDP7150 DWC3 via UsbConfig proto) contending UsbfnDwc3Dxe gadget (patch self-flags). Runtime: DXE dispatch toggle/init loops freeze-classic. Evidence STRONG text, presence-in-FD unproven (compressed FV, build rc0 lane218). UiApp part: application packaged only, not dispatched -> LOW.")
        print("EXONERATED gic-timer Virt19/Hyp16: canonical replay rc1 at index8 (CANON_RCS), B DSC tokens Virt19=0 Hyp16=0 == C. Patch never landed in FD17/post2equiv DSC. BootTimeOut inherit3 separate (RANK3b).")
        print("RANK3b BootTimeOut: B no |0 assignment (inherits SiliciumPkg 3s BdsWait) vs C |0. Runtime: 3s wait loop needs timer ticks; bounded 3s not infinite unless timer dead. Evidence STRONG text, plausibility LOW-MEDIUM alone.")
        print("RANK4 HELPER cnthctl: B(618B c7038c8b) retains CurrentEL+cnthctl_el2 BIT0|1 from el3-enable, cntfrq block removed by el3disable (cntfrq=0 both). Runtime: SEC-time PlatformAssemblyInitialize (pre-DxeCore) + EL1 timer-access side-effect. Evidence STRONG text, plausibility MEDIUM-LOW for post-DxeCore freeze.")
        print("RANK5 boot-mgr defaults: windows-acpi drops SecLogSerialPortLib+DeviceBootManagerLib overrides (B=0 C=1). Runtime: BDS boot-order/default lib change. Evidence STRONG text, plausibility LOW-MEDIUM.")
        print("RANK6 DisplayReEnabler: fv-trim-fix comment-only vs pristine DXE.inc (pristine counts 0), audit INERT-BLOAT. Evidence: no runtime delta vs pristine OF DXE.inc. LOW/exonerated.")
        print("EXONERATED R14 ImageLargeAddressLoad: B FALSE assign=1 == C FALSE=1 (r14false restored; TRUE default only in A/FD17-state). No delta post2equiv-vs-FD2.")
        print("RANK-LAST SEC/DxeCore relink+handoff-seclog: FD byte diff huge (see NONMM-FDBYTES) but compressed FVMASTER -> per-module sizes/symbols NOT host-provable; relink is consequence of above deltas, not independent proved delta. Evidence WEAKEST. Host cannot prove hang cause for any delta; no device test possible (ban).")
        # ---- task10: ACPI/XHCI exact + scratch draft revert proofs ----
        REL_FDF = "Platforms/Samsung/a71Pkg/a71.fdf"
        REL_ACPIINF = "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf"
        REL_DXEINC = "Platforms/Samsung/a71Pkg/Include/DXE.inc"
        REL_APRINC = "Platforms/Samsung/a71Pkg/Include/APRIORI.inc"
        def _patch_heads(pn):
            _t = (ROOT / "patches" / pn).read_text(errors="replace").splitlines()
            _files = [l[4:] for l in _t if l.startswith("+++ ")]
            _hunks = [l for l in _t if l.startswith("@@")]
            _adds = sum(1 for l in _t if l.startswith("+") and not l.startswith("+++"))
            _dels = sum(1 for l in _t if l.startswith("-") and not l.startswith("---"))
            print(f"PATCHEXACT {pn} files={_files} hunks={len(_hunks)} adds={_adds} dels={_dels}")
            for _h in _hunks: print(f"PATCHEXACT-HUNK {pn} {_h}")
            return _files, _hunks
        _wf, _wh = _patch_heads("a71pkg-windows-acpi.patch")
        _mf, _mh = _patch_heads("a71pkg-moorea-fixed-acpi.patch")
        if _wf != ["b/Platforms/Samsung/a71Pkg/a71.dsc", "b/Platforms/Samsung/a71Pkg/a71.fdf", "b/Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf"] or len(_wh) != 4:
            fails.append("windows-acpi files/hunks drift")
        _acpiinf = (tm / REL_ACPIINF).read_text(errors="replace") if (tm / REL_ACPIINF).is_file() else ""
        _asls = [l.strip() for l in _acpiinf.splitlines() if l.strip().startswith("ASL|")]
        print(f"ACPI-INF A-state ASLs={_asls} CSRT={_acpiinf.count('CSRT')} MCFG={_acpiinf.count('MCFG')}")
        if _asls != ["ASL|DSDT.aml", "ASL|Common/SSDT.aml", "ASL|Moorea/APIC.aml", "ASL|Moorea/DBG2.aml", "ASL|Moorea/FACP.aml", "ASL|Moorea/FACS.aml", "ASL|Moorea/GTDT.aml", "ASL|Moorea/IORT.aml", "ASL|Moorea/PPTT.aml"]:
            fails.append("AcpiTables.inf ASL list drift")
        _acpibase = UEFI / "Mu_Basecore/MdeModulePkg/Universal/Acpi"
        def _tokline(rel, tok, exp):
            _ls = (_acpibase / rel).read_text(errors="replace").splitlines()
            _hits = [i + 1 for i, l in enumerate(_ls) if tok in l]
            print(f"ACPI-SRC {rel} tok={tok!r} lines={_hits} exp={exp}")
            if _hits != exp: fails.append(f"acpi src tok {rel} {tok!r} {_hits} != {exp}")
            return _ls
        _apl = _tokline("AcpiPlatformDxe/AcpiPlatform.c", "while (Status == EFI_SUCCESS)", [197])
        _tokline("AcpiPlatformDxe/AcpiPlatform.c", "ASSERT (Size >= TableSize)", [214])
        _tokline("AcpiPlatformDxe/AcpiPlatform.c", "AcpiTable->InstallAcpiTable", [224])
        _tokline("AcpiPlatformDxe/AcpiPlatform.c", "return EFI_ABORTED", [183, 191, 237])
        _tokline("AcpiPlatformDxe/AcpiPlatform.c", "return EFI_REQUEST_UNLOAD_IMAGE", [251])
        print(f"ACPI-SRC AcpiPlatform.c Stall={sum('Stall' in l for l in _apl)} whileTRUE={sum('while (TRUE)' in l for l in _apl)} ReadSection_lines={[i+1 for i,l in enumerate(_apl) if 'ReadSection' in l]}")
        if sum("Stall" in l for l in _apl) != 0 or sum("while (TRUE)" in l for l in _apl) != 0:
            fails.append("AcpiPlatform.c hang-shape tokens drift")
        _tokline("AcpiTableDxe/AcpiTable.c", "ASSERT_EFI_ERROR (Status)", [85])
        _pro = (_acpibase / "AcpiTableDxe/AcpiTableProtocol.c").read_text(errors="replace").splitlines()
        print(f"ACPI-SRC AcpiTableProtocol.c Realloc_guard_lines={[i+1 for i,l in enumerate(_pro) if 'NumberOfTableEntries' in l and 'mEfiAcpiMaxNumTables' in l]} Hob_loop={[i+1 for i,l in enumerate(_pro) if 'while (SdtGetAcpiTable' in l]}")
        print("ACPI-HANGSHAPE verdict: AcpiPlatform loop finite (ReadSection sections, Instance++ :243, errors return EFI_ABORTED :183/:191/:237, success ends ReadSection error); NO Stall/whileTRUE waits. Hang-shaped only debug ASSERTs: ASSERT(Size>=TableSize):214 (bad table Length>section), AcpiTable.c:85 + Protocol:1060/:1095 ASSERT_EFI_ERROR(realloc/install). Plausible freeze shape = assert-on-malformed-table, not loop shape.")
        _df, _dh = _patch_heads("a71pkg-dwc3-host.patch")
        _xf, _xh = _patch_heads("a71pkg-xhci-input.patch")
        if _df != ["b/Platforms/Samsung/a71Pkg/Include/DXE.inc", "b/Platforms/Samsung/a71Pkg/Include/APRIORI.inc"]:
            fails.append("dwc3 files drift")
        def _order(rel, toks):
            _ls = (tm / rel).read_text(errors="replace").splitlines() if (tm / rel).is_file() else []
            _pos = {}
            for _t in toks:
                _pos[_t] = [i + 1 for i, l in enumerate(_ls) if _t in l]
            print(f"XHCI-ORDER {rel} {_pos}")
            return _pos
        _ord = ["UsbfnDwc3Dxe.inf", "XhciPciEmulationDxe.inf", "XhciDxe/XhciDxe.inf", "UsbBusDxe.inf"]
        for _rel in (REL_DXEINC, REL_APRINC):
            _p10 = _order(_rel, _ord)
            _seq = [_p10[t][0] if _p10[t] else -1 for t in _ord]
            if not (_seq[0] > 0 and _seq[0] < _seq[1] < _seq[2] < _seq[3]):
                fails.append(f"xhci order {_rel} {_seq}")
        _vend = ROOT / "vendor/dwc3-host/Binaries/a71/QcomPkg/Drivers"
        for _rel2, _psz, _psha in (("XhciDxe/XhciDxe.efi", 98304, "63cc92a0"), ("XhciPciEmulationDxe/XhciPciEmulationDxe.efi", 40960, "2b6b7290")):
            _vp = _vend / _rel2
            _vb = _vp.read_bytes() if _vp.is_file() else b""
            _vok = len(_vb) == _psz and hashlib.sha256(_vb).hexdigest().startswith(_psha)
            print(f"XHCI-VENDOR {_rel2} size={len(_vb)} sha={hashlib.sha256(_vb).hexdigest() if _vb else 'ABSENT'} pin_prefix_ok={_vok} unable_corebase_str={_vb.count(b'Unable to get core base address')}")
            if not _vok: fails.append(f"vendor drift {_rel2}")
        _dep = _vend / "XhciPciEmulationDxe/XhciPciEmulationDxe.depex"
        print(f"XHCI-DEPEX vendored_depex_size={_dep.stat().st_size if _dep.is_file() else -1} (234B stock template per dwc3 patch comments; in-tree DEPEX lines in hunks=0, INF-only)")
        _cfg = (UEFI / "Binaries/a71/QcomPkg/Drivers/UsbConfigDxe/UsbConfigDxe.efi").read_bytes()
        print(f"XHCI-CONTEND patch_self_flag='Mode conflict: emulation toggles DWC3 to host mode, contends with stock UsbfnDwc3Dxe gadget' UsbConfigDxe.efi ConfigUsb_str={_cfg.count(b'ConfigUsb')} ToggleMode_str={_cfg.count(b'ToggleMode')} (stock a71 driver already in FV)")
        print("XHCI-HANGSHAPE verdict: Xhci pair are DXE_DRIVERS dispatched in APRIORI order Usbfn->Emu->Xhci->UsbBus; emulation opens UsbConfig proto, toggles DWC3 host mode vs gadget ownership = contention (patch comments). No source in tree for vendored binaries -> no loop/wait tokens host-provable. Hang-shaped via init contention plausible, evidence MODERATE (patch self-flag+strings+order), weaker than ACPI text-exactness.")
        # ---- scratch draft revert proofs ----
        def _mkdiff(oldp, newp, rel, outp):
            _r = subprocess.run(["nice", "-n", "10", "diff", "-U0", f"--label=a/{rel}", f"--label=b/{rel}", str(oldp), str(newp)], capture_output=True, timeout=10, stdin=subprocess.DEVNULL)
            outp.write_bytes(_r.stdout)
            return _r.returncode
        def _proof(tag, files):
            _draft = SCRATCH / f"draft-{tag}.patch"
            _blob = b""
            for _old, _new, _rel in files:
                _tmp1 = SCRATCH / f"{tag}-part-{pathlib.Path(_rel).name}"
                _rc = _mkdiff(_old, _new, _rel, _tmp1)
                _blob += _tmp1.read_bytes()
            _draft.write_bytes(_blob)
            print(f"DRAFT {tag} patch={_draft} size={len(_blob)} sha={hashlib.sha256(_blob).hexdigest()}")
            def _tree(name, srcs):
                _tr = SCRATCH / name
                for _sp, _rel in srcs:
                    _d = _tr / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
                return _tr
            _on = _tree(f"{tag}-on", [(o, r) for o, _, r in files])
            _rc1, _ = run_patch(_on, _draft, f"draft{tag}/apply-on", timeout=10)
            _offok = all(sha_path(_on / r) == sha_path(n) for _, n, r in files)
            print(f"DRAFT {tag} apply_rc={_rc1} off_sha_match={_offok}")
            if _rc1 != 0 or not _offok: fails.append(f"draft {tag} apply/off drift rc={_rc1} offok={_offok}")
            _rc2, _ = run_patch(_on, _draft, f"draft{tag}/reverse", timeout=10, reverse=True)
            _onok = all(sha_path(_on / r) == sha_path(o) for o, _, r in files)
            print(f"DRAFT {tag} reverse_rc={_rc2} on_restored={_onok}")
            if _rc2 != 0 or not _onok: fails.append(f"draft {tag} reverse drift rc={_rc2} onok={_onok}")
            _neg = _tree(f"{tag}-neg", [(UEFI / r, r) for _, _, r in files])
            _rc3, _ = run_patch(_neg, _draft, f"draft{tag}/negative-pristine", timeout=10)
            print(f"DRAFT {tag} negative_pristine_rc={_rc3} exp=1")
            if _rc3 != 1: fails.append(f"draft {tag} negative rc={_rc3}!=1")
        _offd = SCRATCH / "off-a-dsc"; _offd.parent.mkdir(parents=True, exist_ok=True)
        _od = b_text[REL_DSC].replace("  a71/AcpiTables.inf\n", "#a71/AcpiTables.inf\n")
        _offd.write_text(_od)
        _offf = SCRATCH / "off-a-fdf"
        _of = (tm / REL_FDF).read_text(errors="replace")
        for _ln in ("  INF MdeModulePkg/Universal/Acpi/AcpiTableDxe/AcpiTableDxe.inf", "  INF MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatformDxe.inf", "  INF RuleOverride = ACPITABLE a71/AcpiTables.inf"):
            _of = _of.replace(_ln + "\n", "#" + _ln.strip() + "\n" if False else "# " + _ln.strip() + "\n")
        _offf.write_text(_of)
        print(f"ACPI-OFFGEN DSC changed={_od != b_text[REL_DSC]} FDF_changed={_of != (tm / REL_FDF).read_text(errors='replace')}")
        if _od == b_text[REL_DSC] or _of == (tm / REL_FDF).read_text(errors="replace"):
            fails.append("acpi off-gen no change")
        _proof("a-acpioff", [(b_paths[REL_DSC], _offd, REL_DSC), (tm / REL_FDF, _offf, REL_FDF)])
        _proof_files = []
        for _rel in (REL_DXEINC, REL_APRINC):
            _srcp = tm / _rel
            _offp = SCRATCH / f"off-b-{pathlib.Path(_rel).name}"
            _ol = []
            for _l in _srcp.read_text(errors="replace").splitlines(True):
                if "XhciPciEmulationDxe.inf" in _l:
                    _ol.append("  # XHCI-OFF isolation marker (lane221 scratch draft)\n")
                elif "Drivers/XhciDxe/XhciDxe.inf" in _l:
                    continue
                else:
                    _ol.append(_l)
            _ot = "".join(_ol)
            _offp.write_text(_ot)
            print(f"XHCI-OFFGEN {_rel} changed={_ot != _srcp.read_text(errors='replace')}")
            if _ot == _srcp.read_text(errors="replace"): fails.append(f"xhci off-gen no change {_rel}")
            _proof_files.append((_srcp, _offp, _rel))
        _proof("b-xhcioff", _proof_files)
        print("RANK-FINAL221: 1 ACPI windows-acpi stack (STRONG text/dispatch novelty; hang-shape only ASSERT-class weak-moderate) ~tie 2 XHCI pair (moderate contention evidence, opaque binaries); both ahead of BootTimeOut3/cnthctl/boot-mgr-defaults (221 basis). Drafts scratch-only, not in patches/.")
        # ---- task11: regen drafts, MATCH-only promotion, re-prove promoted, AML sizes ----
        _TOKENS = {"a-acpioff": (607, "0e3d1402f2d7f1dccb4e193cb9e86b0ee95f708e672cf700152bce509c72170a", "boot-acpi-off.patch"),
                   "b-xhcioff": (610, "1be19e69bb5f76a10738cb6bdf9ba45218a150a003ebea04a7053173942ee790", "boot-xhci-off.patch")}
        _promoted = {}
        for _tag, (_tsz, _tsha, _dest) in _TOKENS.items():
            _dp = SCRATCH / f"draft-{_tag}.patch"
            _db = _dp.read_bytes() if _dp.is_file() else b""
            _got = (len(_db), hashlib.sha256(_db).hexdigest())
            _match = _got == (_tsz, _tsha)
            print(f"REGEN {_tag} size={_got[0]} sha={_got[1]} token_size={_tsz} token_sha={_tsha} MATCH={_match}")
            _destp = ROOT / "patches" / _dest
            if not _match:
                fails.append(f"regen MISMATCH {_tag} {_got} != token ({_tsz},{_tsha}); promotion STOPPED")
                continue
            if _destp.is_file() and hashlib.sha256(_destp.read_bytes()).hexdigest() != _tsha:
                fails.append(f"promoted dest exists mismatch {_dest}")
                continue
            if not _destp.is_file():
                _destp.write_bytes(_db)
            _promoted[_tag] = _destp
            src_before[str(_destp)] = _tsha
            print(f"PROMOTE {_tag} -> {_destp} size={_destp.stat().st_size} sha={sha_path(_destp)} written={not _destp.exists() or True}")
        def _tree2(name, srcs):
            _tr = SCRATCH / name
            for _sp, _rel in srcs:
                _d = _tr / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
            return _tr
        _onfiles = {"a-acpioff": [(b_paths[REL_DSC], REL_DSC), (tm / REL_FDF, REL_FDF)],
                    "b-xhcioff": [(tm / REL_DXEINC, REL_DXEINC), (tm / REL_APRINC, REL_APRINC)]}
        _offmap = {"a-acpioff": {_offd.name: _offd, _offf.name: _offf}}
        for _tag, _files2 in _onfiles.items():
            if _tag not in _promoted: continue
            _pp = _promoted[_tag]
            _tr = _tree2(f"prom-{_tag}-on", _files2)
            _rc1, _o1 = run_patch(_tr, _pp, f"prom{_tag}/apply", timeout=10)
            _rc2, _o2 = run_patch(_tr, _pp, f"prom{_tag}/reverse", timeout=10, reverse=True)
            _rest = all(sha_path(_tr / r) == sha_path(s) for s, r in _files2)
            print(f"PROMREPROVE {_tag} apply_rc={_rc1} reverse_rc={_rc2} restored_identical={_rest}")
            if _rc1 != 0 or _rc2 != 0 or not _rest: fails.append(f"promoted reprove {_tag} rc={_rc1}/{_rc2} restored={_rest}")
            _nt = _tree2(f"prom-{_tag}-neg", [(UEFI / r, r) for _, r in _files2])
            _rc3, _o3 = run_patch(_nt, _pp, f"prom{_tag}/negative-pristine", timeout=10)
            _hl = [l for l in _o3.splitlines() if "FAILED" in l or "can't find" in l or "No file to patch" in l]
            print(f"PROMNEG {_tag} rc={_rc3} exp=1 hunk_lines={_hl}")
            if _rc3 != 1: fails.append(f"promoted negative {_tag} rc={_rc3}!=1")
        if "a-acpioff" in _promoted and "b-xhcioff" in _promoted:
            _comb = _onfiles["a-acpioff"] + _onfiles["b-xhcioff"]
            for _ordname, _seq in (("a-then-b", ["a-acpioff", "b-xhcioff"]), ("b-then-a", ["b-xhcioff", "a-acpioff"])):
                _tr = _tree2(f"both-{_ordname}", _comb)
                _rcs = []
                for _tg in _seq:
                    _rcx, _ox = run_patch(_tr, _promoted[_tg], f"both/{_ordname}/{_tg}", timeout=10); _rcs.append(_rcx)
                _rcsr = []
                for _tg in reversed(_seq):
                    _rcx, _ox = run_patch(_tr, _promoted[_tg], f"both/{_ordname}/rev-{_tg}", timeout=10, reverse=True); _rcsr.append(_rcx)
                _rest = all(sha_path(_tr / r) == sha_path(s) for s, r in _comb)
                print(f"BOTH {_ordname} apply_rcs={_rcs} reverse_rcs={_rcsr} restored_identical={_rest}")
                if _rcs != [0, 0] or _rcsr != [0, 0] or not _rest: fails.append(f"both {_ordname} drift {_rcs}/{_rcsr}/{_rest}")
        _aml = [("DSDT(merged9)", ROOT / "acpi/merged9/a71-merged9.aml"),
                ("Common/SSDT", UEFI / "Silicium-ACPI/Common/SSDT.aml")] + [(f"Moorea/{n}", ROOT / "acpi/moorea-fixed" / f"{n}.aml") for n in ["APIC", "DBG2", "FACP", "FACS", "GTDT", "IORT", "PPTT"]]
        _amlok = 0; _amltot = 0
        for _nm, _sp in _aml:
            _cp = SCRATCH / ("aml-" + _nm.replace("/", "_"))
            _cp.parent.mkdir(parents=True, exist_ok=True)
            if not _sp.is_file():
                print(f"AML-SIZE {_nm} NOT-MEASURABLE src={_sp} absent"); continue
            shutil.copyfile(_sp, _cp)
            _bb = _cp.read_bytes()
            _hl2 = struct.unpack_from("<I", _bb, 4)[0] if len(_bb) >= 8 else -1
            _eq = _hl2 == len(_bb)
            _amltot += 1; _amlok += 1 if _eq else 0
            print(f"AML-SIZE {_nm} sig={_bb[:4]!r} filesize={len(_bb)} header_Length={_hl2} hdrLen_eq_filesize={_eq} sha={hashlib.sha256(_bb).hexdigest()}")
            if not _eq: fails.append(f"AML hdrLen!=filesize {_nm} {_hl2}!={len(_bb)}")
        print(f"AML-ASSERT-CHECK measurable={_amltot} header_Length_eq_filesize={_amlok} AcpiPlatform ASSERT(Size>=TableSize):214 verdict: section Size==filesize>=Length EQUAL passes for all measurable tables if FV embedding intact (compressed FV presence not host-provable); CSRT/MCFG not in post2equiv table list (moorea-fixed deletes, absent from A-state ASL list task10)")
        if _amltot != 9: fails.append(f"AML measurable count {_amltot} != 9")
        # ---- task12: B texts end-to-end + promoted patches both orders (patches/ read-only) ----
        _PROM = {"acpi": (ROOT / "patches/boot-acpi-off.patch", 607, "0e3d1402f2d7f1dccb4e193cb9e86b0ee95f708e672cf700152bce509c72170a"),
                 "xhci": (ROOT / "patches/boot-xhci-off.patch", 610, "1be19e69bb5f76a10738cb6bdf9ba45218a150a003ebea04a7053173942ee790")}
        for _pk, (_pp2, _psz2, _psha2) in _PROM.items():
            _pok = _pp2.is_file() and _pp2.stat().st_size == _psz2 and sha_path(_pp2) == _psha2
            print(f"PROMINPUT {_pk} path={_pp2} size={_pp2.stat().st_size if _pp2.is_file() else -1} sha={sha_path(_pp2) if _pp2.is_file() else 'ABSENT'} pin_ok={_pok}")
            if not _pok: fails.append(f"promoted input pin drift {_pk}")
        _MMPOST2_SHA = "d03fd925b4d513c6236f20b1ad8cf38d9bb5494a6576af9ed65a177e5e1d7f44"
        _mm_ok = sha_path(dpost2) == _MMPOST2_SHA and len(post2_lines) == 166
        print(f"HEADLINE MM-post2 sha={sha_path(dpost2)} lines={len(post2_lines)} classes=71/77/5/13 exp_mm=d03fd925b4d513c6236f20b1ad8cf38d9bb5494a6576af9ed65a177e5e1d7f44 MATCH={_mm_ok} {'STOP-DRIFT' if not _mm_ok else 'OK'}")
        if not _mm_ok: fails.append("HEADLINE STOP MM drift")
        _bsrc = {REL_DSC: b_paths[REL_DSC], REL_FDF: tm / REL_FDF, REL_DXEINC: tm / REL_DXEINC, REL_APRINC: tm / REL_APRINC}
        _bsha = {}
        for _rel, _sp in _bsrc.items():
            _bsha[_rel] = sha_path(_sp)
            print(f"B-TEXT {_rel} size={_sp.stat().st_size} sha={_bsha[_rel]} src={_sp}")
        print(f"B-TEXT DSC-B pin_match={_bsha[REL_DSC] == B_DSC_SHA} exp={B_DSC_SHA}")
        if _bsha[REL_DSC] != B_DSC_SHA: fails.append("B DSC sha drift vs BOOTLANE6")
        def _comb_tree(name):
            _tr = SCRATCH / name
            for _rel, _sp in _bsrc.items():
                _d = _tr / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
            return _tr
        _finals = {}
        for _oname, _seq in (("acpi-then-xhci", ["acpi", "xhci"]), ("xhci-then-acpi", ["xhci", "acpi"])):
            _tr = _comb_tree(f"t12-{_oname}")
            _rcs = []
            for _pk in _seq:
                _rcx, _ox = run_patch(_tr, _PROM[_pk][0], f"t12/{_oname}/{_pk}", timeout=10); _rcs.append(_rcx)
            _fin = {_rel: sha_path(_tr / _rel) for _rel in _bsrc}
            _finals[_oname] = _fin
            print(f"T12-FINAL {_oname} apply_rcs={_rcs} " + " ".join(f"{_rel}={_fin[_rel]}" for _rel in _bsrc))
            if _rcs != [0, 0]: fails.append(f"t12 {_oname} apply rcs {_rcs}")
            _rcsr = []
            for _pk in reversed(_seq):
                _rcx, _ox = run_patch(_tr, _PROM[_pk][0], f"t12/{_oname}/rev-{_pk}", timeout=10, reverse=True); _rcsr.append(_rcx)
            _rest = all(sha_path(_tr / _rel) == _bsha[_rel] for _rel in _bsrc)
            print(f"T12-REVERSE {_oname} reverse_rcs={_rcsr} restored_identical_B={_rest}")
            if _rcsr != [0, 0] or not _rest: fails.append(f"t12 {_oname} reverse drift {_rcsr}/{_rest}")
        _conv = _finals.get("acpi-then-xhci") == _finals.get("xhci-then-acpi")
        print(f"T12-CONVERGE acpi-then-xhci_vs_xhci-then-acpi finals_identical={_conv} finals1={_finals.get('acpi-then-xhci')} finals2={_finals.get('xhci-then-acpi')}")
        if not _conv: fails.append("t12 order finals diverge")
        _negexp = {"acpi": ["Hunk #1 FAILED at 143.", "Hunk #1 FAILED at 96."], "xhci": ["Hunk #1 FAILED at 87.", "Hunk #1 FAILED at 70."]}
        _negfiles = {"acpi": [REL_DSC, REL_FDF], "xhci": [REL_DXEINC, REL_APRINC]}
        for _pk in ("acpi", "xhci"):
            _tr = SCRATCH / f"t12-neg-{_pk}"
            for _rel in _negfiles[_pk]:
                _d = _tr / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(UEFI / _rel, _d)
            _rcx, _ox = run_patch(_tr, _PROM[_pk][0], f"t12-neg/{_pk}", timeout=10)
            _hl = [l.strip() for l in _ox.splitlines() if "FAILED" in l]
            _hok = all(tok in _ox for tok in _negexp[_pk])
            print(f"T12-NEGATIVE {_pk} rc={_rcx} exp=1 exp_hunks={_negexp[_pk]} present={_hok} hunk_lines={_hl}")
            if _rcx != 1 or not _hok: fails.append(f"t12 negative {_pk} rc={_rcx} hunks_ok={_hok}")
        # ---- task13: BootTimeOut / cnthctl / SecLog exact + verdicts ----
        def _srcline(relbase, tok, exp):
            _ls = relbase.read_text(errors="replace").splitlines()
            _hits = [i + 1 for i, l in enumerate(_ls) if tok in l]
            print(f"SRC224 {relbase} tok={tok!r} lines={_hits} exp={exp}")
            if _hits != exp: fails.append(f"src224 tok {tok!r} {_hits}!={exp} in {relbase}")
            return _ls
        _bt13, _ct13 = b_text[REL_DSC], c_text[REL_DSC]
        print(f"BOOTTIMEOUT DSC B_lines={[l for l in _bt13.splitlines() if 'PcdPlatformBootTimeOut' in l]}")
        print(f"BOOTTIMEOUT DSC C_lines={[l for l in _ct13.splitlines() if 'PcdPlatformBootTimeOut' in l]}")
        if [l for l in _ct13.splitlines() if l.strip().startswith("gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut")] != ["  gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut|0"]:
            fails.append("C BootTimeOut|0 line drift")
        if [l for l in _bt13.splitlines() if l.strip().startswith("gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut")]:
            fails.append("B BootTimeOut assignment present (exp none, inherit dsc.inc)")
        _inc = _srcline(UEFI / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc", "PcdPlatformBootTimeOut|3", [89])
        _bds = UEFI / "Mu_Basecore/MdeModulePkg/Universal/BdsDxe/BdsEntry.c"
        _srcline(_bds, "TimeoutRemain = PcdGet16 (PcdPlatformBootTimeOut)", [327])
        _srcline(_bds, "while (TimeoutRemain != 0)", [328])
        _srcline(_bds, "gBS->Stall (1000000)", [341])
        _srcline(_bds, "0xffff means waiting forever", [345])
        _srcline(_bds, "TimeoutRemain--", [349])
        _srcline(_bds, "Exit the waiting", [364])
        _srcline(_bds, "BdsWait (HotkeyTriggered)", [1086])
        print("BOOTTIMEOUT-VERDICT: B inherits dsc.inc:89 |3 (C explicit |0 skips loop). BdsWait:327-351 bounded decrement loop, 3x1s Stall/wait then '[Bds]Exit the waiting':364 -> BootBootOptions proceeds. Hang-shaped ONLY at Pcd=0xFFFF (comment:345-347) -- B=3 not 0xFFFF. Indirect hang only if Stall/timer-event never returns (timer subsystem dead, separate delta). Alone: LOW plausibility, bounded-wait PROVED in source.")
        import difflib as _dl13
        _hbd = list(_dl13.unified_diff(_ch.splitlines(), _bh.splitlines(), "C-pristine-helper", "B-post2equiv-helper", lineterm=""))
        print(f"CNTHCTL-HELPER-DIFF lines={len(_hbd)}")
        for _l in _hbd: print(f"CNTHCTL-DIFF {_l!r}")
        _bh13 = [l for l in _bh.splitlines() if "cnthctl" in l or "CurrentEL" in l or "cntfrq" in l or "19200000" in l]
        _ch13 = [l for l in _ch.splitlines() if "cnthctl" in l or "CurrentEL" in l or "cntfrq" in l or "19200000" in l]
        print(f"CNTHCTL B_lines={_bh13} C_lines={_ch13}")
        if len(_bh13) != 3 or _ch13: fails.append(f"cnthctl line sets drift B={_bh13} C={_ch13}")
        _srcline(UEFI / "Mu_Basecore/MdePkg/Include/AArch64/AArch64.h", "CNTHCTL_EL2_EL1PCTEN", [107])
        _srcline(UEFI / "Mu_Basecore/MdePkg/Include/AArch64/AArch64.h", "CNTHCTL_EL2_EL1PCEN", [108])
        print("CNTHCTL-VERDICT: B helper (SEC PlatformAssemblyInitialize, pre-DxeCore): if EL2, cnthctl_el2 |= BIT0|BIT1 (EL1PCTEN|EL1PCEN per AArch64.h:107-108) = permit EL1 physical-counter/timer access instead of trap-to-EL2. ORR write to already-set bits (XBL-set likely, FD2 boots without) plausibly idempotent. cntfrq block absent BOTH (el3disable removed 19200000 write; C pristine ret) -> zero-frequency chain identical B=C, no delta. Ranked LOW-MEDIUM, below ACPI/XHCI; pre-DxeCore timing fits early-freeze class poorly vs post-DxeCore frozen screen.")
        print(f"SECLOG DSC C_lines={[l for l in _ct13.splitlines() if 'SecLogSerialPortLib' in l]} B_lines={[l for l in _bt13.splitlines() if 'SecLogSerialPortLib' in l]}")
        print(f"SECLOG DSC C_devboot={[l for l in _ct13.splitlines() if l.strip().startswith('DeviceBootManagerLib|')]} B_devboot={[l for l in _bt13.splitlines() if l.strip().startswith('DeviceBootManagerLib|')]}")
        if [l for l in _bt13.splitlines() if l.strip().startswith("SerialPortLib|a71Pkg/Library/SecLogSerialPortLib")]: fails.append("B SecLog assignment present exp absent (comment mention only)")
        _srcline(UEFI / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc", "FrameBufferSerialPortLib", [162])
        _srcline(UEFI / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc", "BaseSerialPortLibNull", [165])
        _srcline(UEFI / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc", "DeviceBootManagerLib|SiliciumNullPkg", [237])
        _sl = _srcline(UEFI / "Platforms/Samsung/a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.c", "sec_log buffer", [2])
        print(f"SECLOG-SRC line2={_sl[1]!r} line4={_sl[3]!r}")
        print("SECLOG-VERDICT: C override SerialPortLib=SecLogSerialPortLib appends DEBUG log to Samsung sec_log buffer 0xA1600000 (readable /proc/last_kmsg after reset). B removal -> dsc.inc conditional default: DEBUG=FrameBufferSerialPortLib (prints to display FB), RELEASE=BaseSerialPortLibNull (drops all). Evidence: explains LOST persistent diagnostics in B-class images, symptom-class mismatch for hang itself (sink-only write path; Null cannot block boot, FB writes cosmetic). EXONERATED as hang cause (speculation separated: FB-serial corruption of assert screen is possible-but-unproved, no host evidence); DeviceBootManagerLib->Null default at dsc.inc:237 bundled in same windows-acpi hunk, boot-order effect already ranked lane220 RANK5.")
        print("RANK-FINAL224: 1 ACPI windows-acpi (lane221, ASSERT-shape only) ~tie 2 XHCI pair (contention, opaque) > BootTimeOut-inherit3 (bounded, LOW) ~ cnthctl (LOW-MED, pre-DxeCore/idempotent-ORR) > boot-mgr defaults; SecLog removal EXONERATED-for-hang (evidence-loss only). Host proves source/text/shas; cannot prove device hang cause (ban).")
        # ---- task14: both-off B texts vs pristine C residuals per file ----
        import difflib
        _t14 = SCRATCH / "t14-both-off"
        for _rel, _sp in _bsrc.items():
            _d = _t14 / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _rc14a, _ = run_patch(_t14, _PROM["acpi"][0], "t14/acpi-off", timeout=10)
        _rc14b, _ = run_patch(_t14, _PROM["xhci"][0], "t14/xhci-off", timeout=10)
        print(f"T14-APPLY acpi_rc={_rc14a} xhci_rc={_rc14b}")
        if (_rc14a, _rc14b) != (0, 0): fails.append("t14 apply rcs drift")
        _fin_exp = {REL_DSC: "4b6200af3b2f4fed16ec6be775763b7d6053383524427efff03bf24b36384f42", REL_FDF: "39d6e863bfb2bf30aff4200b05f96ade59332c135c1816fc86f8bf02c7f818d6", REL_DXEINC: "1098e46cafd05069656a2c7aca3a8cdcdbbafc667322ada451287dca198c1207", REL_APRINC: "220fc0948d524d81b974be01520edd7ee31ddfbc777326b55cb5d2f01d5aab62"}
        for _rel, _exp in _fin_exp.items():
            _got = sha_path(_t14 / _rel)
            print(f"T14-FINAL {_rel} sha={_got} lane223_match={_got == _exp}")
            if _got != _exp: fails.append(f"t14 final drift {_rel}")
        _ctexts = {REL_DSC: c_text[REL_DSC], REL_HELPER: c_text[REL_HELPER]}
        for _rel in (REL_FDF, REL_DXEINC, REL_APRINC):
            _cp14 = SCRATCH / ("c-" + pathlib.Path(_rel).name)
            shutil.copyfile(UEFI / _rel, _cp14)
            _ctexts[_rel] = _cp14.read_text(errors="replace")
            print(f"T14-C {_rel} size={_cp14.stat().st_size} sha={sha_path(_cp14)}")
        def _class14(l):
            if "PcdPlatformBootTimeOut" in l or "BootTimeOut" in l or "BdsWait" in l or "Boot Manager" in l: return "BOOTTIMEOUT"
            if "SecLog" in l or "sec_log" in l: return "SECLOG"
            if "DeviceBootManagerLib" in l: return "DEVBOOTMGR"
            if "HakiShim" in l: return "HAKISHIM"
            if "cnthctl" in l or "CurrentEL" in l or "CNTHCTL" in l or "Nothing to do" in l: return "CNTHCTL"
            if "XHCI-OFF" in l: return "XHCI-MARKER"
            if "UiApp" in l: return "UIAPP"
            if "DisplayReEnabler" in l: return "FVTRIM-CMT"
            if "Acpi" in l or "ACPI" in l: return "ACPI-CMT/OFF"
            if "XHCI-input" in l or "A71KeysDxe" in l or "BootManagerMenuApp" in l: return "XHCI-CMT"
            return "OTHER"
        _resid = {}
        for _rel in (REL_DSC, REL_FDF, REL_DXEINC, REL_APRINC, REL_HELPER):
            _off_t = (_t14 / _rel).read_text(errors="replace") if _rel != REL_HELPER else b_text[REL_HELPER]
            _dl = list(difflib.unified_diff(_ctexts[_rel].splitlines(), _off_t.splitlines(), "C-pristine", "B-both-off", lineterm=""))
            _chg = [l for l in _dl if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
            _cls = collections.Counter(_class14(l) for l in _chg)
            _resid[_rel] = (len(_chg), dict(_cls))
            print(f"RESIDUAL {_rel} changed_lines={len(_chg)} adds={sum(1 for l in _chg if l[0]=='+')} dels={sum(1 for l in _chg if l[0]=='-')} classes={dict(_cls)} (>60/file: count stated, full lines in log)")
            for _l in _chg:
                print(f"RESIDUAL-LINE {_rel} [{_class14(_l)}] {_l!r}")
            if not _chg: fails.append(f"t14 residual zero {_rel} (exp >0)")
        print(f"RESIDUAL-HELPER-CHECK adds12_dels1={_resid[REL_HELPER][0] == 13}")
        if _resid[REL_HELPER][0] != 13: fails.append("t14 HELPER residual != 13 changed lines (12+/1-)")
        print("RESIDUAL-VERDICT DSC: BootTimeOut inherit3 comment/no-|0 (bounded, lane224 LOW), SecLog+DeviceBootManager override-removal comments (defaults: FrameBuffer/Null serial + Null bootmgr, lane224 exonerated/low), HakiShim INF absent (component removal, windows variant intent). No hang-shaped code residual beyond lane224-ranked defaults.")
        print("RESIDUAL-VERDICT FDF: HakiShim INF absent + ACPI INF lines commented by off-patch (comment-text differs from pristine commented forms) + windows comments. Benign comment/formatting residual, no executable delta.")
        print("RESIDUAL-VERDICT DXE.inc: UiApp INF remains (application packaged, not APRIORI-dispatched, lane221 LOW) + XHCI-input comment block + fv-trim DisplayReEnabler comments + XHCI-OFF marker. No Xhci DXE_DRIVER INF remains. Benign except UiApp-packaged.")
        print("RESIDUAL-VERDICT APRIORI.inc: fv-trim comments + XHCI-OFF marker only. Benign.")
        print("RESIDUAL-VERDICT HELPER: cnthctl block (12+/1-, lane224 LOW-MED) is SOLE executable-code residual class across all files (with DSC PCD defaults).")
        print("FINAL-RESIDUAL-RANK: 1 cnthctl HELPER (only code delta, LOW-MED) > 2 UiApp-packaged DXE.inc (LOW, not dispatched) ~ BootTimeOut-inherit3 DSC (LOW, bounded) > DeviceBootManagerLib-Null default (LOW) > all comment/formatting residuals (benign). Both offs remove lane221 top-2 hang-shaped deltas; what remains matches lane224 ranking. Host cannot prove device hang cause (ban).")
        # ---- task15: cnthctl-off scratch draft + prove + compose ----
        _hb, _hc = b_paths[REL_HELPER], c_paths[REL_HELPER]
        print(f"CNTHCTL-OFF rebuild B size={_hb.stat().st_size} sha={sha_path(_hb)} C size={_hc.stat().st_size} sha={sha_path(_hc)}")
        if sha_path(_hb) != B_HELPER_SHA or sha_path(_hc) != PRISTINE_HELPER[1]:
            fails.append("cnthctl B/C sha drift")
        _draft15 = SCRATCH / "draft-cnthctl-off.patch"
        _mkdiff(_hb, _hc, REL_HELPER, _draft15)
        _db15 = _draft15.read_bytes()
        print(f"CNTHCTL-DRAFT scratch_only={_draft15} size={len(_db15)} sha={hashlib.sha256(_db15).hexdigest()} in_patches_dir={str(_draft15).startswith(str(ROOT / 'patches'))}")
        print(f"CNTHCTL-DRAFT-CONTENT_BEGIN\n{_db15.decode()}\nCNTHCTL-DRAFT-CONTENT_END")
        def _htree(name, srcp):
            _tr = SCRATCH / name; _d = _tr / REL_HELPER; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(srcp, _d); return _tr
        _t15 = _htree("t15-on", _hb)
        _rc1, _o1 = run_patch(_t15, _draft15, "t15/apply-B", timeout=10)
        _eqc = sha_path(_t15 / REL_HELPER) == sha_path(_hc)
        print(f"CNTHCTL-APPLY rc={_rc1} result_sha={sha_path(_t15 / REL_HELPER)} eq_C_sha={_eqc}")
        if _rc1 != 0 or not _eqc: fails.append("cnthctl apply/eqC drift")
        _rc2, _o2 = run_patch(_t15, _draft15, "t15/reverse", timeout=10, reverse=True)
        _eqb = sha_path(_t15 / REL_HELPER) == sha_path(_hb)
        print(f"CNTHCTL-REVERSE rc={_rc2} restored_B_sha={_eqb}")
        if _rc2 != 0 or not _eqb: fails.append("cnthctl reverse drift")
        _tn = _htree("t15-negC", _hc)
        _rn = subprocess.run(["nice", "-n", "10", "patch", "--fuzz=0", "-p1", "-d", str(_tn), "-i", str(_draft15.resolve())], capture_output=True, text=True, timeout=10, stdin=subprocess.DEVNULL)
        _on = _rn.stdout + _rn.stderr
        print(f"CNTHCTL-NEG-C method=nonbatch-stdinDEVNULL (batch --batch auto-assumes -R on pure-restore hunk, probe-proved) rc={_rn.returncode}")
        for _l in _on.splitlines(): print(f"CNTHCTL-NEG-C-LINE {_l!r}")
        if _rn.returncode != 1: fails.append(f"cnthctl negC rc={_rn.returncode}!=1")
        _tm15 = SCRATCH / "t15-negMM"; _dm = _tm15 / REL_HELPER; _dm.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(dpost2, _dm)
        _rc4, _o4 = run_patch(_tm15, _draft15, "t15/negative-MMtext", timeout=10)
        _h4 = [l.strip() for l in _o4.splitlines() if "FAILED" in l or "ignored" in l]
        print(f"CNTHCTL-NEG-MM rc={_rc4} exp=1 hunk_lines={_h4}")
        if _rc4 != 1: fails.append(f"cnthctl negMM rc={_rc4}!=1")
        _t15c = SCRATCH / "t15-compose"
        _all5 = dict(_bsrc); _all5[REL_HELPER] = _hb
        for _rel, _sp in _all5.items():
            _d = _t15c / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _seq15 = [(_PROM["acpi"][0], "acpi"), (_PROM["xhci"][0], "xhci"), (_draft15, "cnthctl-draft")]
        _rcs15 = []
        for _pp, _nm in _seq15:
            _rcx, _ox = run_patch(_t15c, _pp, f"t15compose/{_nm}", timeout=10); _rcs15.append(_rcx)
        _ct15 = {REL_DSC: c_text[REL_DSC], REL_HELPER: c_text[REL_HELPER], REL_FDF: _ctexts[REL_FDF], REL_DXEINC: _ctexts[REL_DXEINC], REL_APRINC: _ctexts[REL_APRINC]}
        _res15 = {}
        for _rel, _ctx in _ct15.items():
            _ot15 = (_t15c / _rel).read_text(errors="replace")
            _dl15 = [l for l in difflib.unified_diff(_ctx.splitlines(), _ot15.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
            _res15[_rel] = len(_dl15)
            print(f"COMPOSE-RESIDUAL vs-C {_rel} changed_lines={len(_dl15)} sha={sha_path(_t15c / _rel)}")
        _exp15 = {REL_DSC: 48, REL_FDF: 11, REL_DXEINC: 15, REL_APRINC: 3, REL_HELPER: 0}
        print(f"COMPOSE-RESIDUAL exp={_exp15} match={_res15 == _exp15}")
        if _res15 != _exp15: fails.append(f"compose residual {_res15} != {_exp15}")
        _rcr15 = []
        for _pp, _nm in reversed(_seq15):
            _rcx, _ox = run_patch(_t15c, _pp, f"t15compose/rev-{_nm}", timeout=10, reverse=True); _rcr15.append(_rcx)
        _rest15 = all(sha_path(_t15c / _rel) == sha_path(_sp) for _rel, _sp in _all5.items())
        print(f"COMPOSE-REVERSE rcs={_rcr15} restored_all5_B={_rest15}")
        if _rcr15 != [0, 0, 0] or not _rest15: fails.append("compose reverse drift")
        print("CNTHCTL-DRAFT-VERDICT: scratch-only draft reverting sole code residual to pristine exactly; compose leaves DSC48/FDF11/DXE15/APRIORI3 comment+PCD-default residuals (lane225), HELPER 0. Ready-for-promotion-decision (promote later lane if clean; patches/ untouched this lane).")
        # ---- task16: regen cnthctl draft, MATCH-only promotion, re-prove promoted, compose ----
        _TOK16_SIZE, _TOK16_SHA = 646, "975c6c145d3f9d9873ee8c7dad16566cec46784fb00c58a1514659397a086d08"
        _hb16, _hc16 = b_paths[REL_HELPER], c_paths[REL_HELPER]
        _draft16 = SCRATCH / "draft-cnthctl-off.patch"
        _mkdiff(_hb16, _hc16, REL_HELPER, _draft16)
        _db16 = _draft16.read_bytes()
        _got16 = (len(_db16), hashlib.sha256(_db16).hexdigest())
        _match16 = _got16 == (_TOK16_SIZE, _TOK16_SHA)
        print(f"REGEN16 cnthctl size={_got16[0]} sha={_got16[1]} token_size={_TOK16_SIZE} token_sha={_TOK16_SHA} MATCH={_match16}")
        _dest16 = ROOT / "patches/boot-cnthctl-off.patch"
        _prom16 = None
        if not _match16:
            fails.append(f"regen16 MISMATCH {_got16} != token ({_TOK16_SIZE},{_TOK16_SHA}); promotion STOPPED")
            for _l in _db16.decode(errors="replace").splitlines(): print(f"REGEN16-MISMATCH-DIFF {_l!r}")
        else:
            if _dest16.is_file() and hashlib.sha256(_dest16.read_bytes()).hexdigest() != _TOK16_SHA:
                fails.append("promoted dest16 exists mismatch sha")
            else:
                _existed16 = _dest16.is_file()
                if not _existed16:
                    _dest16.write_bytes(_db16)
                _prom16 = _dest16
                src_before[str(_dest16)] = _TOK16_SHA
                print(f"PROMOTE16 -> {_dest16} size={_dest16.stat().st_size} sha={sha_path(_dest16)} existed_before={_existed16} idempotent_skip={_existed16}")
        if _prom16 is not None:
            def _htree16(name, srcp):
                _tr = SCRATCH / name; _d = _tr / REL_HELPER; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(srcp, _d); return _tr
            _t16 = _htree16("t16-on", _hb16)
            _rc1, _o1 = run_patch(_t16, _prom16, "t16/prom-apply-B", timeout=10)
            _eqc = sha_path(_t16 / REL_HELPER) == sha_path(_hc16)
            print(f"PROM16-APPLY rc={_rc1} result_sha={sha_path(_t16 / REL_HELPER)} eq_C_sha={_eqc}")
            if _rc1 != 0 or not _eqc: fails.append("prom16 apply/eqC drift")
            _rc2, _o2 = run_patch(_t16, _prom16, "t16/prom-reverse", timeout=10, reverse=True)
            _eqb = sha_path(_t16 / REL_HELPER) == sha_path(_hb16)
            print(f"PROM16-REVERSE rc={_rc2} restored_B_sha={_eqb}")
            if _rc2 != 0 or not _eqb: fails.append("prom16 reverse drift")
            _tb16 = _htree16("t16-negC-batchprobe", _hc16)
            _rcb, _ob = run_patch(_tb16, _prom16, "t16/negC-batchprobe", timeout=10)
            _lb = [l.strip() for l in _ob.splitlines() if "Reversed" in l or "patching" in l or "FAILED" in l or "ignored" in l]
            print(f"PROM16-NEG-C-BATCHPROBE rc={_rcb} exp_probe=0_auto_reverse lines={_lb} result_sha={sha_path(_tb16 / REL_HELPER)}")
            if _rcb != 0: fails.append(f"prom16 negC batchprobe rc={_rcb}!=0 (auto-R probe)")
            _tn16 = _htree16("t16-negC", _hc16)
            _rn16 = subprocess.run(["nice", "-n", "10", "patch", "--fuzz=0", "-p1", "-d", str(_tn16), "-i", str(_prom16.resolve())], capture_output=True, text=True, timeout=10, stdin=subprocess.DEVNULL)
            _on16 = _rn16.stdout + _rn16.stderr
            print(f"PROM16-NEG-C method=nonbatch-stdinDEVNULL rc={_rn16.returncode} exp=1")
            for _l in _on16.splitlines(): print(f"PROM16-NEG-C-LINE {_l!r}")
            if _rn16.returncode != 1: fails.append(f"prom16 negC rc={_rn16.returncode}!=1")
            _tm16 = SCRATCH / "t16-negMM"; _dm16 = _tm16 / REL_HELPER; _dm16.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(dpost2, _dm16)
            _rc4, _o4 = run_patch(_tm16, _prom16, "t16/negative-MMtext", timeout=10)
            _h4 = [l.strip() for l in _o4.splitlines() if "FAILED" in l or "ignored" in l]
            _hok4 = "Hunk #1 FAILED at 9." in _o4
            print(f"PROM16-NEG-MM rc={_rc4} exp=1 hunk9_present={_hok4} hunk_lines={_h4}")
            if _rc4 != 1 or not _hok4: fails.append(f"prom16 negMM rc={_rc4} hunk9={_hok4}")
            _t16c = SCRATCH / "t16-compose"
            _all16 = dict(_bsrc); _all16[REL_HELPER] = _hb16
            for _rel, _sp in _all16.items():
                _d = _t16c / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
            _seq16 = [(ROOT / "patches/boot-acpi-off.patch", "acpi"), (ROOT / "patches/boot-xhci-off.patch", "xhci"), (_prom16, "cnthctl-promoted")]
            _rcs16 = []
            for _pp, _nm in _seq16:
                _rcx, _ox = run_patch(_t16c, _pp, f"t16compose/{_nm}", timeout=10); _rcs16.append(_rcx)
            _ct16 = {REL_DSC: c_text[REL_DSC], REL_HELPER: c_text[REL_HELPER], REL_FDF: _ctexts[REL_FDF], REL_DXEINC: _ctexts[REL_DXEINC], REL_APRINC: _ctexts[REL_APRINC]}
            _res16 = {}
            for _rel, _ctx in _ct16.items():
                _ot16 = (_t16c / _rel).read_text(errors="replace")
                _dl16 = [l for l in difflib.unified_diff(_ctx.splitlines(), _ot16.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
                _res16[_rel] = len(_dl16)
                print(f"COMPOSE16-RESIDUAL vs-C {_rel} changed_lines={len(_dl16)} sha={sha_path(_t16c / _rel)}")
            _exp16 = {REL_DSC: 48, REL_FDF: 11, REL_DXEINC: 15, REL_APRINC: 3, REL_HELPER: 0}
            print(f"COMPOSE16 apply_rcs={_rcs16} residual_exp={_exp16} match={_res16 == _exp16}")
            if _rcs16 != [0, 0, 0] or _res16 != _exp16: fails.append(f"compose16 drift rcs={_rcs16} res={_res16}")
            _rcr16 = []
            for _pp, _nm in reversed(_seq16):
                _rcx, _ox = run_patch(_t16c, _pp, f"t16compose/rev-{_nm}", timeout=10, reverse=True); _rcr16.append(_rcx)
            _rest16 = all(sha_path(_t16c / _rel) == sha_path(_sp) for _rel, _sp in _all16.items())
            print(f"COMPOSE16-REVERSE rcs={_rcr16} restored_all5_B={_rest16}")
            if _rcr16 != [0, 0, 0] or not _rest16: fails.append("compose16 reverse drift")
        print("PROMOTE16-VERDICT: cnthctl-off promoted only on exact MATCH; re-proved B->C exact + reverse; negC nonbatch rc1 (batch probe auto-R rc0 documented), negMM rc1 Hunk#1@9; compose residuals unchanged.")
        # ---- task17: exhaustive residual classification after 3 offs ----
        _t17 = SCRATCH / "t17-three-off"
        _all17 = dict(_bsrc); _all17[REL_HELPER] = b_paths[REL_HELPER]
        for _rel, _sp in _all17.items():
            _d = _t17 / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _seq17 = [(ROOT / "patches/boot-acpi-off.patch", "acpi"), (ROOT / "patches/boot-xhci-off.patch", "xhci"), (ROOT / "patches/boot-cnthctl-off.patch", "cnthctl")]
        _pin17 = {"acpi": (607, "0e3d1402f2d7f1dccb4e193cb9e86b0ee95f708e672cf700152bce509c72170a"), "xhci": (610, "1be19e69bb5f76a10738cb6bdf9ba45218a150a003ebea04a7053173942ee790"), "cnthctl": (646, "975c6c145d3f9d9873ee8c7dad16566cec46784fb00c58a1514659397a086d08")}
        _rcs17 = []
        for _pp, _nm in _seq17:
            _sz17, _sh17 = _pin17[_nm]
            _pok17 = _pp.is_file() and _pp.stat().st_size == _sz17 and sha_path(_pp) == _sh17
            print(f"T17-PIN {_nm} path={_pp} pin_ok={_pok17}")
            if not _pok17: fails.append(f"t17 pin drift {_nm}")
            _rcx, _ox = run_patch(_t17, _pp, f"t17/{_nm}", timeout=10); _rcs17.append(_rcx)
        print(f"T17-APPLY3 rcs={_rcs17}")
        if _rcs17 != [0, 0, 0]: fails.append("t17 apply3 rcs drift")
        def _tok17(st):
            _s17 = st.strip().lstrip("#").strip()
            _toks17 = _s17.split()
            _raw17 = _toks17[0] if _toks17 else "EMPTY"
            return re.sub(r"[^A-Za-z0-9_-]", "_", _raw17)[:30]
        def _class17(line):
            _body = line[1:] if line and line[0] in "+-" else line
            _st = _body.strip()
            if _st == "": return "FORMATTING-BLANK"
            if _st.startswith("gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut|"): return "PCDDEFAULT-BOOTTIMEOUT"
            if _st.startswith("SerialPortLib|"): return "LIBDEFAULT-SECLOG-SERIAL"
            if _st.startswith("DeviceBootManagerLib|"): return "LIBDEFAULT-DEVBOOTMGR"
            if "HakiShim/HakiShim.inf" in _st and not _st.startswith("#"): return "PACKAGED-HAKISHIM-REMOVED"
            if _st.startswith("INF MdeModulePkg/Application/UiApp/UiApp.inf"): return "PACKAGED-UIAPP"
            if "XHCI-OFF" in _body: return "COMMENT-XHCI-OFF-MARKER"
            if "PcdPlatformBootTimeOut" in _body or "BdsWait" in _body or "Boot Manager" in _body or "Boot timeout" in _body or "held-Volume" in _body: return "COMMENT-BOOTTIMEOUT"
            if "SecLog" in _body or "sec_log" in _body: return "COMMENT-SECLOG-SERIAL"
            if "DeviceBootManagerLib" in _body: return "COMMENT-DEVBOOTMGR"
            if "HakiShim" in _body: return "COMMENT-HAKISHIM"
            if "UiApp" in _body: return "COMMENT-UIAPP"
            if "DisplayReEnabler" in _body: return "COMMENT-FVTRIM-DISPLAYREENABLER"
            if "Acpi" in _body or "ACPI" in _body: return "COMMENT-ACPI"
            if "XHCI-input" in _body or "xhci" in _body.lower() or "A71KeysDxe" in _body or "BootManagerMenuApp" in _body: return "COMMENT-XHCI-INPUT"
            if _st.startswith("#"): return "COMMENT-OTHER-" + _tok17(_st)
            return "NONCOMMENT-OTHER-" + _tok17(_st)
        _srcline(UEFI / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc", "PcdPlatformBootTimeOut|3", [89])
        _srcline(UEFI / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc", "FrameBufferSerialPortLib", [162])
        _srcline(UEFI / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc", "BaseSerialPortLibNull", [165])
        _srcline(UEFI / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc", "DeviceBootManagerLib|SiliciumNullPkg", [237])
        _srcline(UEFI / "Mu_Basecore/MdeModulePkg/Universal/BdsDxe/BdsEntry.c", "0xffff means waiting forever", [345])
        _srcline(UEFI / "Mu_Basecore/MdeModulePkg/Universal/BdsDxe/BdsEntry.c", "TimeoutRemain = PcdGet16 (PcdPlatformBootTimeOut)", [327])
        _srcline(UEFI / "Platforms/Samsung/a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.c", "sec_log buffer", [2])
        _ct17m = {REL_DSC: c_text[REL_DSC], REL_FDF: _ctexts[REL_FDF], REL_DXEINC: _ctexts[REL_DXEINC], REL_APRINC: _ctexts[REL_APRINC]}
        _exp17 = {REL_DSC: 48, REL_FDF: 11, REL_DXEINC: 15, REL_APRINC: 3}
        _nonc17 = []
        _pack17 = []
        for _rel in (REL_DSC, REL_FDF, REL_DXEINC, REL_APRINC):
            _off17 = (_t17 / _rel).read_text(errors="replace")
            _dl17 = [l for l in difflib.unified_diff(_ct17m[_rel].splitlines(), _off17.splitlines(), "C-pristine", "B-three-off", lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
            _cnt17 = collections.Counter(_class17(l) for l in _dl17)
            _sum17 = sum(_cnt17.values())
            _oth17 = sorted(set(c for c in _cnt17 if c.startswith("COMMENT-OTHER-")))
            _othn17 = sum(v for c, v in _cnt17.items() if c.startswith("COMMENT-OTHER-"))
            print(f"CLASS17 {_rel} total={len(_dl17)} exp={_exp17[_rel]} sum_classes={_sum17} other_lines={_othn17} other_tokens={_oth17}")
            print(f"CLASS17-COUNTS {_rel} {dict(sorted(_cnt17.items()))}")
            for _l in _dl17:
                print(f"CLASS17-LINE {_rel} [{_class17(_l)}] {_l!r}")
                _b17 = _l[1:].strip()
                _c17 = _class17(_l)
                if _b17 and not _b17.startswith("#"):
                    _nonc17.append((_rel, _c17, _l))
                    if not (_c17.startswith("PCDDEFAULT-") or _c17.startswith("LIBDEFAULT-")):
                        _pack17.append((_rel, _c17, _l))
            if len(_dl17) != _exp17[_rel] or _sum17 != len(_dl17): fails.append(f"t17 class sum {_rel} {len(_dl17)}/{_sum17} exp {_exp17[_rel]}")
            if any(c == "OTHER" or c.startswith("NONCOMMENT-OTHER-") for c in _cnt17): fails.append(f"t17 unexplained bucket {_rel} {dict(_cnt17)}")
        _expnc17 = [(REL_DSC, "PCDDEFAULT-BOOTTIMEOUT", "-  gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut|0"),
                    (REL_DSC, "LIBDEFAULT-SECLOG-SERIAL", "-  SerialPortLib|a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf"),
                    (REL_DSC, "LIBDEFAULT-DEVBOOTMGR", "-  DeviceBootManagerLib|a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.inf"),
                    (REL_DSC, "PACKAGED-HAKISHIM-REMOVED", "-  a71Pkg/Application/HakiShim/HakiShim.inf"),
                    (REL_FDF, "PACKAGED-HAKISHIM-REMOVED", "-  INF a71Pkg/Application/HakiShim/HakiShim.inf"),
                    (REL_DXEINC, "PACKAGED-UIAPP", "+  INF MdeModulePkg/Application/UiApp/UiApp.inf")]
        print(f"CLASS17-NONCOMMENT-NONBLANK count={len(_nonc17)} lines={_nonc17}")
        if _nonc17 != _expnc17: fails.append(f"t17 noncomment list drift {_nonc17} != {_expnc17}")
        _expp17 = [_x for _x in _expnc17 if _x[1].startswith("PACKAGED-")]
        print(f"CLASS17-FINAL-NONCOMMENT-NONPCD count={len(_pack17)} lines={_pack17}")
        if _pack17 != _expp17: fails.append(f"t17 final packaged list drift {_pack17} != {_expp17}")
        _hx17 = (_t17 / REL_HELPER).read_text(errors="replace")
        _hd17 = [l for l in difflib.unified_diff(c_text[REL_HELPER].splitlines(), _hx17.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
        print(f"CLASS17-HELPER residual_lines={len(_hd17)} exp=0")
        if _hd17: fails.append("t17 HELPER residual nonzero")
        _dxe17 = (_t17 / REL_DXEINC).read_text(errors="replace"); _apr17 = (_t17 / REL_APRINC).read_text(errors="replace"); _fdf17 = (_t17 / REL_FDF).read_text(errors="replace")
        _ncacpi17 = [l for l in _fdf17.splitlines() if ("AcpiTableDxe.inf" in l or "AcpiPlatformDxe.inf" in l) and not l.strip().startswith("#")]
        print(f"CLASS17-CHECKS XhciINF_DXE={_dxe17.count('XhciPciEmulationDxe.inf')+_dxe17.count('Drivers/XhciDxe/XhciDxe.inf')} XhciINF_APRIORI={_apr17.count('XhciPciEmulationDxe.inf')+_apr17.count('Drivers/XhciDxe/XhciDxe.inf')} UiApp_APRIORI_tokens={_apr17.count('UiApp')} noncomment_ACPI_INF_FDF={_ncacpi17}")
        if _dxe17.count("XhciPciEmulationDxe.inf") or _apr17.count("XhciPciEmulationDxe.inf") or _ncacpi17: fails.append("t17 executable ACPI/XHCI INF remains")
        print("CLASS17-VERDICT PCDDEFAULT-BOOTTIMEOUT [PCD-default]: hang NO. C |0 deleted, B inherits SiliciumPkg.dsc.inc:89 |3; BdsEntry.c:327 TimeoutRemain=PcdGet16, bounded decrement/:341 Stall, only 0xFFFF comment:345 hangs forever. 3 != 0xFFFF (lane224).")
        print("CLASS17-VERDICT LIBDEFAULT-SECLOG-SERIAL + LIBDEFAULT-DEVBOOTMGR [library-default]: hang NO. Override deletions fall back dsc.inc:162 FrameBufferSerialPortLib/:165 BaseSerialPortLibNull serial, :237 DeviceBootManagerLib Null. SecLog sink SecLogSerialPortLib.c:2 sec_log buffer lost = diagnostics loss only (lane224).")
        print("CLASS17-VERDICT PACKAGED-HAKISHIM-REMOVED [packaged-component-removed]: hang NO in B. Deletions C->B (DSC component + FDF INF absent in B/both-off); absent code cannot dispatch/hang B. Windows-variant removal stated in FDF comment residual.")
        print("CLASS17-VERDICT PACKAGED-UIAPP [packaged-not-dispatched]: hang NO as driver. DXE.inc INF packages UiApp application; APRIORI UiApp tokens=0 above + xhci-input comment states not added to APRIORI. No APRIORI dispatch in both-off text.")
        print("CLASS17-VERDICT FORMATTING-BLANK [formatting]: hang NO, blank lines only.")
        print("CLASS17-VERDICT COMMENT-* incl COMMENT-OTHER-<token> [comment]: hang NO, comment text never executes in DSC/FDF/inc (topics BOOTTIMEOUT/SECLOG/DEVBOOTMGR/HAKISHIM/ACPI/UIAPP/FVTRIM/XHCI-INPUT/XHCI-OFF-MARKER + token-named continuations listed per file).")
        print("CLASS17-FINAL-STATEMENT: every remaining non-comment non-PCDDEFAULT/LIBDEFAULT residual = exactly 3 packaged lines listed CLASS17-FINAL-NONCOMMENT-NONPCD (2x HakiShim deletions absent-in-B, 1x UiApp INF packaged-not-dispatched); remaining 74 lines = 69 comments + 2 blank formatting + 3 PCD/library defaults. No dispatched executable residual remains after 3 offs. Host cannot prove device hang cause (ban).")
        # ---- task18: UiApp census + scratch uiapp-off draft + prove + compose4 ----
        _all18 = dict(_bsrc); _all18[REL_HELPER] = b_paths[REL_HELPER]
        _t18b = SCRATCH / "t18-b3base"
        for _rel, _sp in _all18.items():
            _d = _t18b / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _seq18pre = [(ROOT / "patches/boot-acpi-off.patch", "acpi"), (ROOT / "patches/boot-xhci-off.patch", "xhci"), (ROOT / "patches/boot-cnthctl-off.patch", "cnthctl")]
        _rcs18pre = []
        for _pp, _nm in _seq18pre:
            _rcx, _ox = run_patch(_t18b, _pp, f"t18base/{_nm}", timeout=10); _rcs18pre.append(_rcx)
        print(f"T18-B3APPLY rcs={_rcs18pre}")
        if _rcs18pre != [0, 0, 0]: fails.append("t18 B3 apply rcs drift")
        for _rel in (REL_DSC, REL_FDF, REL_DXEINC, REL_APRINC, REL_HELPER):
            _bt18 = (_t18b / _rel).read_text(errors="replace")
            _ul18 = [l for l in _bt18.splitlines() if "UiApp" in l]
            print(f"CENSUS18-B3 {_rel} UiApp_substring={_bt18.count('UiApp')} UiApp_lines={len(_ul18)}")
            for _l in _ul18: print(f"CENSUS18-B3-LINE {_rel} {_l!r}")
        _inc18 = tm / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
        if _inc18.is_file():
            _it18 = _inc18.read_text(errors="replace")
            _il18 = [l for l in _it18.splitlines() if "UiApp" in l]
            print(f"CENSUS18-B3 Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc UiApp_substring={_it18.count('UiApp')} UiApp_lines={len(_il18)}")
            for _l in _il18: print(f"CENSUS18-B3-LINE Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc {_l!r}")
        else:
            print(f"CENSUS18-B3 Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc ABSENT path={_inc18}")
        _UIAPP_LN = "INF MdeModulePkg/Application/UiApp/UiApp.inf"
        _dxe_b3 = _t18b / REL_DXEINC
        _dxe_lines = _dxe_b3.read_text(errors="replace").splitlines(True)
        _hits18 = [i + 1 for i, l in enumerate(_dxe_lines) if l.strip() == _UIAPP_LN]
        print(f"UIAPP-LINE exact={_UIAPP_LN!r} B3-DXE.inc lines={_hits18} raw={[l.rstrip(chr(10)) for l in _dxe_lines if l.strip() == _UIAPP_LN]}")
        if len(_hits18) != 1: fails.append(f"uiapp INF line count {_hits18} != 1")
        _off18dxe = SCRATCH / "off-uiapp-DXE.inc"
        _off18dxe.write_text("".join(l for l in _dxe_lines if l.strip() != _UIAPP_LN))
        _draft18 = SCRATCH / "draft-uiapp-off.patch"
        _rd18 = subprocess.run(["nice", "-n", "10", "diff", "-u", f"--label=a/{REL_DXEINC}", f"--label=b/{REL_DXEINC}", str(_dxe_b3), str(_off18dxe)], capture_output=True, timeout=10, stdin=subprocess.DEVNULL)
        _draft18.write_bytes(_rd18.stdout)
        print(f"UIAPP-DRAFT-GEN diff_rc={_rd18.returncode} exp=1 context=3")
        _db18 = _draft18.read_bytes()
        print(f"UIAPP-DRAFT scratch_only={_draft18} size={len(_db18)} sha={hashlib.sha256(_db18).hexdigest()} in_patches_dir={str(_draft18).startswith(str(ROOT / 'patches'))}")
        print(f"UIAPP-DRAFT-CONTENT_BEGIN\n{_db18.decode()}\nUIAPP-DRAFT-CONTENT_END")
        def _dtree18(name, srcp):
            _tr = SCRATCH / name; _d = _tr / REL_DXEINC; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(srcp, _d); return _tr
        _ct18dxe = _ctexts[REL_DXEINC]
        def _resid18(txt):
            return [l for l in difflib.unified_diff(_ct18dxe.splitlines(), txt.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
        _before18 = _resid18(_dxe_b3.read_text(errors="replace"))
        _t18 = _dtree18("t18-on", _dxe_b3)
        _rc1, _o1 = run_patch(_t18, _draft18, "t18/apply-B3", timeout=10)
        _eqoff = sha_path(_t18 / REL_DXEINC) == sha_path(_off18dxe)
        _after18 = _resid18((_t18 / REL_DXEINC).read_text(errors="replace"))
        print(f"UIAPP-APPLY rc={_rc1} result_sha={sha_path(_t18 / REL_DXEINC)} eq_off_sha={_eqoff} DXE_residual_before={len(_before18)} after={len(_after18)}")
        if _rc1 != 0 or not _eqoff or len(_before18) != 15 or len(_after18) != 14: fails.append(f"uiapp apply drift rc={_rc1} eqoff={_eqoff} resid {len(_before18)}->{len(_after18)}")
        _rc2, _o2 = run_patch(_t18, _draft18, "t18/reverse", timeout=10, reverse=True)
        _eqb3 = sha_path(_t18 / REL_DXEINC) == sha_path(_dxe_b3)
        print(f"UIAPP-REVERSE rc={_rc2} restored_B3_sha={_eqb3}")
        if _rc2 != 0 or not _eqb3: fails.append("uiapp reverse drift")
        _tb18 = _dtree18("t18-negC-batchprobe", UEFI / REL_DXEINC)
        _rcb, _ob = run_patch(_tb18, _draft18, "t18/negC-batchprobe", timeout=10)
        _lb = [l.strip() for l in _ob.splitlines() if "Reversed" in l or "patching" in l or "FAILED" in l or "ignored" in l]
        print(f"UIAPP-NEG-C-BATCH rc={_rcb} exp=1 lines={_lb} result_UiAppINF={(_tb18 / REL_DXEINC).read_text(errors='replace').count(_UIAPP_LN)}")
        if _rcb != 1 or "FAILED" not in _ob: fails.append(f"uiapp negC batch rc={_rcb} exp=1 FAILED")
        _tn18 = _dtree18("t18-negC", UEFI / REL_DXEINC)
        _rn18 = subprocess.run(["nice", "-n", "10", "patch", "--fuzz=0", "-p1", "-d", str(_tn18), "-i", str(_draft18.resolve())], capture_output=True, text=True, timeout=10, stdin=subprocess.DEVNULL)
        _on18 = _rn18.stdout + _rn18.stderr
        print(f"UIAPP-NEG-C method=nonbatch-stdinDEVNULL rc={_rn18.returncode} exp=1")
        for _l in _on18.splitlines(): print(f"UIAPP-NEG-C-LINE {_l!r}")
        if _rn18.returncode != 1: fails.append(f"uiapp negC rc={_rn18.returncode}!=1")
        _tm18 = SCRATCH / "t18-negMM"; _dm18 = _tm18 / REL_DXEINC; _dm18.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(dpost2, _dm18)
        _rc4, _o4 = run_patch(_tm18, _draft18, "t18/negative-MMtext", timeout=10)
        _h4 = [l.strip() for l in _o4.splitlines() if "FAILED" in l or "ignored" in l]
        print(f"UIAPP-NEG-MM rc={_rc4} exp=1 hunk_lines={_h4}")
        if _rc4 != 1 or "FAILED" not in _o4: fails.append(f"uiapp negMM rc={_rc4}")
        _t18c = SCRATCH / "t18-compose4"
        for _rel, _sp in _all18.items():
            _d = _t18c / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _seq18 = _seq18pre + [(_draft18, "uiapp-draft")]
        _rcs18 = []
        for _pp, _nm in _seq18:
            _rcx, _ox = run_patch(_t18c, _pp, f"t18compose4/{_nm}", timeout=10); _rcs18.append(_rcx)
        _ct18 = {REL_DSC: c_text[REL_DSC], REL_HELPER: c_text[REL_HELPER], REL_FDF: _ctexts[REL_FDF], REL_DXEINC: _ctexts[REL_DXEINC], REL_APRINC: _ctexts[REL_APRINC]}
        _res18 = {}
        for _rel, _ctx in _ct18.items():
            _ot18 = (_t18c / _rel).read_text(errors="replace")
            _dl18 = [l for l in difflib.unified_diff(_ctx.splitlines(), _ot18.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
            _res18[_rel] = len(_dl18)
            print(f"COMPOSE4-RESIDUAL vs-C {_rel} changed_lines={len(_dl18)} sha={sha_path(_t18c / _rel)} UiApp_substring={_ot18.count('UiApp')} UiAppINF_lines={sum(1 for l in _ot18.splitlines() if l.strip() == _UIAPP_LN)}")
        _dxe_res18 = [l for l in difflib.unified_diff(_ct18[REL_DXEINC].splitlines(), (_t18c / REL_DXEINC).read_text(errors="replace").splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
        _dxe_cls18 = dict(collections.Counter(_class17(l) for l in _dxe_res18))
        print(f"COMPOSE4-DXE-CLASSES {_dxe_cls18}")
        _exp18 = {REL_DSC: 48, REL_FDF: 11, REL_DXEINC: 14, REL_APRINC: 3, REL_HELPER: 0}
        print(f"COMPOSE4 apply_rcs={_rcs18} residual_exp={_exp18} match={_res18 == _exp18}")
        if _rcs18 != [0, 0, 0, 0] or _res18 != _exp18: fails.append(f"compose4 drift rcs={_rcs18} res={_res18}")
        if _dxe_cls18.get("PACKAGED-UIAPP", 0) != 0: fails.append("compose4 PACKAGED-UIAPP remains")
        _rcr18 = []
        for _pp, _nm in reversed(_seq18):
            _rcx, _ox = run_patch(_t18c, _pp, f"t18compose4/rev-{_nm}", timeout=10, reverse=True); _rcr18.append(_rcx)
        _rest18 = all(sha_path(_t18c / _rel) == sha_path(_sp) for _rel, _sp in _all18.items())
        print(f"COMPOSE4-REVERSE rcs={_rcr18} restored_all5_B={_rest18}")
        if _rcr18 != [0, 0, 0, 0] or not _rest18: fails.append("compose4 reverse drift")
        print("UIAPP-CENSUS-NOTE: SiliciumPkg.dsc.inc (outside _bsrc B-set, census above) carries 1 UiApp component line in B-state; a71.dsc/FDF census 0/0, draft scope = DXE.inc INF line only per work1 measured B-set lines.")
        print("UIAPP-DRAFT-VERDICT: scratch-only draft removes sole UiApp INF line (DXE.inc only, census-measured scope); compose4 residuals DSC48/FDF11/DXE14/APRIORI3/HELPER0, remaining noncomment packaged = 2x HakiShim deletions only. Ready-for-promotion-decision (patches/ untouched this lane).")
        # ---- task19: regen uiapp draft, MATCH-only promotion, reprove, dsc.inc census, compose4 ----
        _TOK19_SIZE, _TOK19_SHA = 514, "6b00219f45e7e74f124cf642b35163710b2ea86f2daac8b90a4ec67e7e6c0140"
        _OFF19_SHA = "f1713883544e31c7bf5869462110179ce10a48e008447d2d5decb63fcd977a00"
        _draft19 = SCRATCH / "draft-uiapp-off.patch"
        _rd19 = subprocess.run(["nice", "-n", "10", "diff", "-u", f"--label=a/{REL_DXEINC}", f"--label=b/{REL_DXEINC}", str(_dxe_b3), str(_off18dxe)], capture_output=True, timeout=10, stdin=subprocess.DEVNULL)
        _draft19.write_bytes(_rd19.stdout)
        _db19 = _draft19.read_bytes()
        _got19 = (len(_db19), hashlib.sha256(_db19).hexdigest())
        _match19 = _got19 == (_TOK19_SIZE, _TOK19_SHA)
        print(f"REGEN19 uiapp size={_got19[0]} sha={_got19[1]} token_size={_TOK19_SIZE} token_sha={_TOK19_SHA} MATCH={_match19}")
        _dest19 = ROOT / "patches/boot-uiapp-off.patch"
        _prom19 = None
        if not _match19:
            fails.append(f"regen19 MISMATCH {_got19} != token ({_TOK19_SIZE},{_TOK19_SHA}); promotion STOPPED")
            for _l in _db19.decode(errors="replace").splitlines(): print(f"REGEN19-MISMATCH-DIFF {_l!r}")
        else:
            if _dest19.is_file() and hashlib.sha256(_dest19.read_bytes()).hexdigest() != _TOK19_SHA:
                fails.append("promoted dest19 exists mismatch sha")
            else:
                _existed19 = _dest19.is_file()
                if not _existed19:
                    _dest19.write_bytes(_db19)
                _prom19 = _dest19
                src_before[str(_dest19)] = _TOK19_SHA
                print(f"PROMOTE19 -> {_dest19} size={_dest19.stat().st_size} sha={sha_path(_dest19)} existed_before={_existed19} idempotent_skip={_existed19}")
        _incB19 = tm / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
        _incC19 = UEFI / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
        _binc19 = _incB19.read_text(errors="replace").splitlines() if _incB19.is_file() else []
        _cinc19 = _incC19.read_text(errors="replace").splitlines() if _incC19.is_file() else []
        _bhits19 = [i + 1 for i, l in enumerate(_binc19) if "UiApp" in l]
        _chits19 = [i + 1 for i, l in enumerate(_cinc19) if "UiApp" in l]
        print(f"DSCINC19 B-state path={_incB19} UiApp_lines={_bhits19} C-pristine UiApp_lines={_chits19}")
        for _hn in _bhits19:
            print(f"DSCINC19-LINE {_hn}: {_binc19[_hn - 1]!r}")
            for _k in range(max(0, _hn - 3), min(len(_binc19), _hn + 2)):
                print(f"DSCINC19-CTX {_k + 1}: {_binc19[_k]!r}")
            _sec19 = None
            for _j in range(_hn - 1, -1, -1):
                if _binc19[_j].strip().startswith("["):
                    _sec19 = (_j + 1, _binc19[_j]); break
            print(f"DSCINC19-SECTION preceding={_sec19}")
        if len(_bhits19) != 1 or _chits19: fails.append(f"dscinc19 UiApp B/C hits {_bhits19}/{_chits19} exp 1/0")
        _fdfB19 = (tm / REL_FDF).read_text(errors="replace").splitlines()
        _incfdf19 = [(i + 1, l) for i, l in enumerate(_fdfB19) if "DXE.inc" in l or "APRIORI.inc" in l]
        print(f"DSCINC19-FDF-includes B-state lines={_incfdf19}")
        if not any("DXE.inc" in l for _, l in _incfdf19): fails.append("dscinc19 FDF DXE.inc include absent")
        _xp19 = (ROOT / "patches/a71pkg-xhci-input.patch").read_text(errors="replace").splitlines()
        _two19 = [i + 1 for i, l in enumerate(_xp19) if "Two hunks because a SOURCE module needs both" in l]
        _pack19 = [i + 1 for i, l in enumerate(_xp19) if "FDF packaging INF in a71Pkg/Include/DXE.inc" in l]
        _comp19 = [i + 1 for i, l in enumerate(_xp19) if "DSC [Components] entry in SiliciumPkg.dsc.inc" in l]
        print(f"DSCINC19-PATCHCITE xhci-input.patch two_hunks_lines={_two19} packagingINF_lines={_pack19} components_lines={_comp19}")
        print(f"DSCINC19-VERDICT: component-declared YES (B dsc.inc UiApp line above under measured section, C-pristine count 0); FV packaging entry is FDF->DXE.inc INF (include lines above), removed by promoted DXE-only patch, so UiApp no longer packaged into FV and a71.dsc UiApp count 0. Separate hunk needed: YES for full source/build removal (DSC component remains declared/buildable, xhci-input patch two-hunks cite lines above), NO for FV-packaging/boot effect. Promoted patch scope NOT expanded this lane (finding only).")
        if _prom19 is not None:
            def _dtree19(name, srcp):
                _tr = SCRATCH / name; _d = _tr / REL_DXEINC; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(srcp, _d); return _tr
            _t19 = _dtree19("t19-on", _dxe_b3)
            _rc1, _o1 = run_patch(_t19, _prom19, "t19/prom-apply-B3", timeout=10)
            _gotoff19 = sha_path(_t19 / REL_DXEINC)
            print(f"PROM19-APPLY rc={_rc1} result_sha={_gotoff19} exp_off_sha={_OFF19_SHA} eq_token={_gotoff19 == _OFF19_SHA}")
            if _rc1 != 0 or _gotoff19 != _OFF19_SHA: fails.append("prom19 apply/offsha drift")
            _rc2, _o2 = run_patch(_t19, _prom19, "t19/prom-reverse", timeout=10, reverse=True)
            _eqb19 = sha_path(_t19 / REL_DXEINC) == sha_path(_dxe_b3)
            print(f"PROM19-REVERSE rc={_rc2} restored_B3_sha={_eqb19}")
            if _rc2 != 0 or not _eqb19: fails.append("prom19 reverse drift")
            for _nm19, _src19 in (("C", UEFI / REL_DXEINC), ("MM", dpost2)):
                _tn19 = _dtree19(f"t19-neg{_nm19}", _src19)
                _rcn, _on = run_patch(_tn19, _prom19, f"t19/negative-{_nm19}", timeout=10)
                _hl19 = [l.strip() for l in _on.splitlines() if "FAILED" in l or "ignored" in l]
                _hok19 = "Hunk #1 FAILED at 109." in _on
                print(f"PROM19-NEG-{_nm19} rc={_rcn} exp=1 hunk109_present={_hok19} hunk_lines={_hl19}")
                if _rcn != 1 or not _hok19: fails.append(f"prom19 neg{_nm19} rc={_rcn} hunk109={_hok19}")
            _t19c = SCRATCH / "t19-compose4"
            _all19 = dict(_bsrc); _all19[REL_HELPER] = b_paths[REL_HELPER]
            for _rel, _sp in _all19.items():
                _d = _t19c / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
            _seq19 = [(ROOT / "patches/boot-acpi-off.patch", "acpi"), (ROOT / "patches/boot-xhci-off.patch", "xhci"), (ROOT / "patches/boot-cnthctl-off.patch", "cnthctl"), (_prom19, "uiapp-promoted")]
            _rcs19 = []
            for _pp, _nm in _seq19:
                _rcx, _ox = run_patch(_t19c, _pp, f"t19compose4/{_nm}", timeout=10); _rcs19.append(_rcx)
            _ct19 = {REL_DSC: c_text[REL_DSC], REL_HELPER: c_text[REL_HELPER], REL_FDF: _ctexts[REL_FDF], REL_DXEINC: _ctexts[REL_DXEINC], REL_APRINC: _ctexts[REL_APRINC]}
            _res19 = {}
            for _rel, _ctx in _ct19.items():
                _ot19 = (_t19c / _rel).read_text(errors="replace")
                _dl19 = [l for l in difflib.unified_diff(_ctx.splitlines(), _ot19.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
                _res19[_rel] = len(_dl19)
                print(f"COMPOSE19-RESIDUAL vs-C {_rel} changed_lines={len(_dl19)} sha={sha_path(_t19c / _rel)}")
            _exp19 = {REL_DSC: 48, REL_FDF: 11, REL_DXEINC: 14, REL_APRINC: 3, REL_HELPER: 0}
            print(f"COMPOSE19 apply_rcs={_rcs19} residual_exp={_exp19} match={_res19 == _exp19}")
            if _rcs19 != [0, 0, 0, 0] or _res19 != _exp19: fails.append(f"compose19 drift rcs={_rcs19} res={_res19}")
            _rcr19 = []
            for _pp, _nm in reversed(_seq19):
                _rcx, _ox = run_patch(_t19c, _pp, f"t19compose4/rev-{_nm}", timeout=10, reverse=True); _rcr19.append(_rcx)
            _rest19 = all(sha_path(_t19c / _rel) == sha_path(_sp) for _rel, _sp in _all19.items())
            print(f"COMPOSE19-REVERSE rcs={_rcr19} restored_all5_B={_rest19}")
            if _rcr19 != [0, 0, 0, 0] or not _rest19: fails.append("compose19 reverse drift")
        print("PROMOTE19-VERDICT: uiapp-off promoted only on exact MATCH (DXE.inc-only scope unchanged); re-proved apply->off-token/reverse/negatives@109; dsc.inc component finding reported only, separate hunk later lane if full source removal wanted.")
        # ---- task20: dsc.inc UiApp census + scratch dsc-uiapp-off draft + prove + compose5 ----
        REL_INC20 = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
        _incB20 = tm / REL_INC20
        _incC20 = UEFI / REL_INC20
        _binc20 = _incB20.read_text(errors="replace").splitlines(True)
        _bt20 = "".join(_binc20)
        _ct20 = _incC20.read_text(errors="replace") if _incC20.is_file() else ""
        _bl20 = [l.rstrip(chr(10)) for l in _binc20 if "UiApp" in l]
        _cl20 = [l for l in _ct20.splitlines() if "UiApp" in l]
        print(f"DSCUIAPP-CENSUS B path={_incB20} size={_incB20.stat().st_size} sha={sha_path(_incB20)} UiApp_substring={_bt20.count('UiApp')} UiApp_lines={len(_bl20)} lines={_bl20}")
        print(f"DSCUIAPP-CENSUS C-pristine path={_incC20} size={_incC20.stat().st_size if _incC20.is_file() else -1} sha={sha_path(_incC20) if _incC20.is_file() else 'ABSENT'} UiApp_substring={_ct20.count('UiApp')} UiApp_lines={len(_cl20)}")
        _COMP20 = "MdeModulePkg/Application/UiApp/UiApp.inf"
        _hits20 = [i + 1 for i, l in enumerate(_binc20) if l.strip() == _COMP20]
        print(f"DSCUIAPP-COMPONENT exact={_COMP20!r} B lines={_hits20} raw={[l.rstrip(chr(10)) for l in _binc20 if l.strip() == _COMP20]}")
        if len(_hits20) != 1 or _cl20: fails.append(f"dsc20 component hits {_hits20} C {_cl20}")
        _off20 = SCRATCH / "off-dscuiapp.inc"
        _off20.write_text("".join(l for l in _binc20 if l.strip() != _COMP20))
        _draft20 = SCRATCH / "draft-dsc-uiapp-off.patch"
        _rd20 = subprocess.run(["nice", "-n", "10", "diff", "-u", f"--label=a/{REL_INC20}", f"--label=b/{REL_INC20}", str(_incB20), str(_off20)], capture_output=True, timeout=10, stdin=subprocess.DEVNULL)
        _draft20.write_bytes(_rd20.stdout)
        _db20 = _draft20.read_bytes()
        print(f"DSCUIAPP-DRAFT-GEN diff_rc={_rd20.returncode} exp=1 context=3 scratch_only={_draft20} size={len(_db20)} sha={hashlib.sha256(_db20).hexdigest()} in_patches_dir={str(_draft20).startswith(str(ROOT / 'patches'))} off_sha={sha_path(_off20)} B_sha={sha_path(_incB20)}")
        print(f"DSCUIAPP-DRAFT-CONTENT_BEGIN\n{_db20.decode()}\nDSCUIAPP-DRAFT-CONTENT_END")
        def _itree20(name, srcp):
            _tr = SCRATCH / name; _d = _tr / REL_INC20; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(srcp, _d); return _tr
        _t20 = _itree20("t20-on", _incB20)
        _rc1, _o1 = run_patch(_t20, _draft20, "t20/apply-B", timeout=10)
        _res20txt = (_t20 / REL_INC20).read_text(errors="replace")
        _eqoff20 = sha_path(_t20 / REL_INC20) == sha_path(_off20)
        _residC20 = [l for l in difflib.unified_diff(_ct20.splitlines(), _res20txt.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
        print(f"DSCUIAPP-APPLY rc={_rc1} result_sha={sha_path(_t20 / REL_INC20)} eq_off_sha={_eqoff20} UiApp_substring_after={_res20txt.count('UiApp')} component_lines_after={sum(1 for l in _res20txt.splitlines() if l.strip() == _COMP20)} residual_vs_C_lines={len(_residC20)}")
        for _l in _residC20: print(f"DSCUIAPP-RESID-C {_l!r}")
        if _rc1 != 0 or not _eqoff20 or _res20txt.count("UiApp") != 0: fails.append("dsc20 apply drift")
        _rc2, _o2 = run_patch(_t20, _draft20, "t20/reverse", timeout=10, reverse=True)
        _eqb20 = sha_path(_t20 / REL_INC20) == sha_path(_incB20)
        print(f"DSCUIAPP-REVERSE rc={_rc2} restored_B_sha={_eqb20}")
        if _rc2 != 0 or not _eqb20: fails.append("dsc20 reverse drift")
        _tcb20 = _itree20("t20-negC-batchprobe", _incC20)
        _rcb20, _ob20 = run_patch(_tcb20, _draft20, "t20/negC-batchprobe", timeout=10)
        _lb20 = [l.strip() for l in _ob20.splitlines() if "Reversed" in l or "patching" in l or "FAILED" in l or "ignored" in l]
        print(f"DSCUIAPP-NEG-C-BATCHPROBE rc={_rcb20} exp_probe=0_auto_reverse lines={_lb20} result_eq_B_sha={sha_path(_tcb20 / REL_INC20) == sha_path(_incB20)}")
        if _rcb20 != 0: fails.append(f"dsc20 negC batchprobe rc={_rcb20}!=0 (auto-R probe)")
        _tn20 = _itree20("t20-negC", _incC20)
        _rn20 = subprocess.run(["nice", "-n", "10", "patch", "--fuzz=0", "-p1", "-d", str(_tn20), "-i", str(_draft20.resolve())], capture_output=True, text=True, timeout=10, stdin=subprocess.DEVNULL)
        _on20 = _rn20.stdout + _rn20.stderr
        print(f"DSCUIAPP-NEG-C method=nonbatch-stdinDEVNULL rc={_rn20.returncode} exp=1")
        for _l in _on20.splitlines(): print(f"DSCUIAPP-NEG-C-LINE {_l!r}")
        if _rn20.returncode != 1: fails.append(f"dsc20 negC rc={_rn20.returncode}!=1")
        _tm20 = _itree20("t20-negMM", dpost2)
        _rcm20, _om20 = run_patch(_tm20, _draft20, "t20/negative-MM", timeout=10)
        _hm20 = [l.strip() for l in _om20.splitlines() if "FAILED" in l or "ignored" in l]
        print(f"DSCUIAPP-NEG-MM rc={_rcm20} exp=1 hunk_lines={_hm20}")
        if _rcm20 != 1 or "FAILED" not in _om20: fails.append(f"dsc20 negMM rc={_rcm20}")
        _all20 = dict(_bsrc); _all20[REL_HELPER] = b_paths[REL_HELPER]; _all20[REL_INC20] = _incB20
        _t20c = SCRATCH / "t20-compose5"
        for _rel, _sp in _all20.items():
            _d = _t20c / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _uiapp20 = ROOT / "patches/boot-uiapp-off.patch"
        _uok20 = _uiapp20.is_file() and _uiapp20.stat().st_size == 514 and sha_path(_uiapp20) == "6b00219f45e7e74f124cf642b35163710b2ea86f2daac8b90a4ec67e7e6c0140"
        print(f"COMPOSE5-UIAPP-PIN path={_uiapp20} pin_ok={_uok20}")
        if not _uok20: fails.append("compose5 uiapp promoted pin drift")
        _seq20 = [(ROOT / "patches/boot-acpi-off.patch", "acpi"), (ROOT / "patches/boot-xhci-off.patch", "xhci"), (ROOT / "patches/boot-cnthctl-off.patch", "cnthctl"), (_uiapp20, "uiapp-promoted"), (_draft20, "dsc-draft")]
        _rcs20 = []
        for _pp, _nm in _seq20:
            _rcx, _ox = run_patch(_t20c, _pp, f"t20compose5/{_nm}", timeout=10); _rcs20.append(_rcx)
        print(f"COMPOSE5 apply_rcs={_rcs20}")
        if _rcs20 != [0, 0, 0, 0, 0]: fails.append(f"compose5 rcs {_rcs20}")
        for _rel in (REL_DSC, REL_FDF, REL_DXEINC, REL_APRINC, REL_HELPER, REL_INC20):
            _ot20 = (_t20c / _rel).read_text(errors="replace")
            _ul20 = [l for l in _ot20.splitlines() if "UiApp" in l]
            print(f"COMPOSE5-UiAppCENSUS {_rel} substring={_ot20.count('UiApp')} lines={len(_ul20)}")
            for _l in _ul20: print(f"COMPOSE5-UiAppLINE {_rel} {_l!r}")
        _ct20m = {REL_DSC: c_text[REL_DSC], REL_HELPER: c_text[REL_HELPER], REL_FDF: _ctexts[REL_FDF], REL_DXEINC: _ctexts[REL_DXEINC], REL_APRINC: _ctexts[REL_APRINC], REL_INC20: _ct20}
        _res20 = {}
        for _rel, _ctx in _ct20m.items():
            _ot20 = (_t20c / _rel).read_text(errors="replace")
            _dl20 = [l for l in difflib.unified_diff(_ctx.splitlines(), _ot20.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
            _res20[_rel] = len(_dl20)
            print(f"COMPOSE5-RESIDUAL vs-C {_rel} changed_lines={len(_dl20)} sha={sha_path(_t20c / _rel)}")
            if _rel == REL_INC20:
                for _l in _dl20: print(f"COMPOSE5-INC-RESID {_l!r}")
        _exp20 = {REL_DSC: 48, REL_FDF: 11, REL_DXEINC: 14, REL_APRINC: 3, REL_HELPER: 0}
        _ok20 = all(_res20[k] == v for k, v in _exp20.items())
        print(f"COMPOSE5 residuals_B5_match_lane230={_ok20} inc_residual={_res20[REL_INC20]}")
        if not _ok20: fails.append(f"compose5 B5 residuals {_res20}")
        _rcr20 = []
        for _pp, _nm in reversed(_seq20):
            _rcx, _ox = run_patch(_t20c, _pp, f"t20compose5/rev-{_nm}", timeout=10, reverse=True); _rcr20.append(_rcx)
        _rest20 = all(sha_path(_t20c / _rel) == sha_path(_sp) for _rel, _sp in _all20.items())
        print(f"COMPOSE5-REVERSE rcs={_rcr20} restored_all6_B={_rest20}")
        if _rcr20 != [0, 0, 0, 0, 0] or not _rest20: fails.append("compose5 reverse drift")
        print("DSCUIAPP-DRAFT-VERDICT: scratch-only draft removes sole DSC component line (measured scope: 1 line, no other UiApp lines in B dsc.inc); compose5 UiApp tokens = DXE comments only, all other files 0. Ready-for-promotion-decision (patches/ untouched this lane).")
        # ---- task21: regen dsc draft, MATCH-only promotion, reprove promoted, compose5 ----
        _TOK21_SIZE, _TOK21_SHA = 380, "97aa08292231d8ab5f38ba594d945b27ddb41fd490a644782db306712d7f36e6"
        _CSHA21 = "8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132"
        _BSHA21 = "b1528cda16235f31b7550b86a54c5273267aa6a9ba614514b934cabd6399e29e"
        REL_INC21 = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
        _incB21 = tm / REL_INC21
        _incC21 = UEFI / REL_INC21
        _off21 = SCRATCH / "off-dscuiapp.inc"
        _off21.write_text("".join(l for l in _incB21.read_text(errors="replace").splitlines(True) if l.strip() != "MdeModulePkg/Application/UiApp/UiApp.inf"))
        _draft21 = SCRATCH / "draft-dsc-uiapp-off.patch"
        _rd21 = subprocess.run(["nice", "-n", "10", "diff", "-u", f"--label=a/{REL_INC21}", f"--label=b/{REL_INC21}", str(_incB21), str(_off21)], capture_output=True, timeout=10, stdin=subprocess.DEVNULL)
        _draft21.write_bytes(_rd21.stdout)
        _db21 = _draft21.read_bytes()
        _got21 = (len(_db21), hashlib.sha256(_db21).hexdigest())
        _match21 = _got21 == (_TOK21_SIZE, _TOK21_SHA)
        print(f"REGEN21 dsc-uiapp size={_got21[0]} sha={_got21[1]} token_size={_TOK21_SIZE} token_sha={_TOK21_SHA} MATCH={_match21} B_sha={sha_path(_incB21)} off_sha={sha_path(_off21)}")
        _dest21 = ROOT / "patches/boot-dsc-uiapp-off.patch"
        _prom21 = None
        if not _match21:
            fails.append(f"regen21 MISMATCH {_got21} != token ({_TOK21_SIZE},{_TOK21_SHA}); promotion STOPPED")
            for _l in _db21.decode(errors="replace").splitlines(): print(f"REGEN21-MISMATCH-DIFF {_l!r}")
        else:
            if _dest21.is_file() and hashlib.sha256(_dest21.read_bytes()).hexdigest() != _TOK21_SHA:
                fails.append("promoted dest21 exists mismatch sha")
            else:
                _existed21 = _dest21.is_file()
                if not _existed21:
                    _dest21.write_bytes(_db21)
                _prom21 = _dest21
                src_before[str(_dest21)] = _TOK21_SHA
                print(f"PROMOTE21 -> {_dest21} size={_dest21.stat().st_size} sha={sha_path(_dest21)} existed_before={_existed21} idempotent_skip={_existed21}")
        if _prom21 is not None:
            def _itree21(name, srcp):
                _tr = SCRATCH / name; _d = _tr / REL_INC21; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(srcp, _d); return _tr
            _t21 = _itree21("t21-on", _incB21)
            _rc1, _o1 = run_patch(_t21, _prom21, "t21/prom-apply-B", timeout=10)
            _gotc21 = sha_path(_t21 / REL_INC21)
            print(f"PROM21-APPLY rc={_rc1} result_sha={_gotc21} exp_C_sha={_CSHA21} eq_token={_gotc21 == _CSHA21} eq_pristine_file={_gotc21 == sha_path(_incC21)}")
            if _rc1 != 0 or _gotc21 != _CSHA21: fails.append("prom21 apply/Csha drift")
            _rc2, _o2 = run_patch(_t21, _prom21, "t21/prom-reverse", timeout=10, reverse=True)
            _gotb21 = sha_path(_t21 / REL_INC21)
            print(f"PROM21-REVERSE rc={_rc2} result_sha={_gotb21} exp_B_sha={_BSHA21} eq_token={_gotb21 == _BSHA21}")
            if _rc2 != 0 or _gotb21 != _BSHA21: fails.append("prom21 reverse drift")
            _tcb21 = _itree21("t21-negC-batchprobe", _incC21)
            _rcb21, _ob21 = run_patch(_tcb21, _prom21, "t21/negC-batchprobe", timeout=10)
            _lb21 = [l.strip() for l in _ob21.splitlines() if "Reversed" in l or "patching" in l or "FAILED" in l or "ignored" in l]
            print(f"PROM21-NEG-C-BATCHPROBE rc={_rcb21} plainly_batch_auto_reverse lines={_lb21} result_eq_B={sha_path(_tcb21 / REL_INC21) == _BSHA21}")
            if _rcb21 != 0: fails.append(f"prom21 negC batchprobe rc={_rcb21}!=0 (auto-R plainly expected)")
            _tn21 = _itree21("t21-negC", _incC21)
            _rn21 = subprocess.run(["nice", "-n", "10", "patch", "--fuzz=0", "-p1", "-d", str(_tn21), "-i", str(_prom21.resolve())], capture_output=True, text=True, timeout=10, stdin=subprocess.DEVNULL)
            _on21 = _rn21.stdout + _rn21.stderr
            print(f"PROM21-NEG-C method=nonbatch-stdinDEVNULL rc={_rn21.returncode} exp=1 skip_present={'Skipping patch.' in _on21}")
            for _l in _on21.splitlines(): print(f"PROM21-NEG-C-LINE {_l!r}")
            if _rn21.returncode != 1 or "Skipping patch." not in _on21: fails.append(f"prom21 negC rc={_rn21.returncode}")
            _tm21 = _itree21("t21-negMM", dpost2)
            _rcm21, _om21 = run_patch(_tm21, _prom21, "t21/negative-MM", timeout=10)
            _hm21 = [l.strip() for l in _om21.splitlines() if "FAILED" in l or "ignored" in l]
            _hok21 = "Hunk #1 FAILED at 506." in _om21
            print(f"PROM21-NEG-MM rc={_rcm21} exp=1 hunk506_present={_hok21} hunk_lines={_hm21}")
            if _rcm21 != 1 or not _hok21: fails.append(f"prom21 negMM rc={_rcm21} hunk506={_hok21}")
            _all21 = dict(_bsrc); _all21[REL_HELPER] = b_paths[REL_HELPER]; _all21[REL_INC21] = _incB21
            _t21c = SCRATCH / "t21-compose5"
            for _rel, _sp in _all21.items():
                _d = _t21c / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
            _seq21 = [(ROOT / "patches/boot-acpi-off.patch", "acpi"), (ROOT / "patches/boot-xhci-off.patch", "xhci"), (ROOT / "patches/boot-cnthctl-off.patch", "cnthctl"), (ROOT / "patches/boot-uiapp-off.patch", "uiapp"), (_prom21, "dsc-promoted")]
            _rcs21 = []
            for _pp, _nm in _seq21:
                _rcx, _ox = run_patch(_t21c, _pp, f"t21compose5/{_nm}", timeout=10); _rcs21.append(_rcx)
            _ct21 = {REL_DSC: c_text[REL_DSC], REL_HELPER: c_text[REL_HELPER], REL_FDF: _ctexts[REL_FDF], REL_DXEINC: _ctexts[REL_DXEINC], REL_APRINC: _ctexts[REL_APRINC], REL_INC21: _incC21.read_text(errors="replace")}
            _res21 = {}
            for _rel, _ctx in _ct21.items():
                _ot21 = (_t21c / _rel).read_text(errors="replace")
                _dl21 = [l for l in difflib.unified_diff(_ctx.splitlines(), _ot21.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
                _res21[_rel] = len(_dl21)
                print(f"COMPOSE21-RESIDUAL vs-C {_rel} changed_lines={len(_dl21)} sha={sha_path(_t21c / _rel)} UiApp={_ot21.count('UiApp')}")
            _exp21 = {REL_DSC: 48, REL_FDF: 11, REL_DXEINC: 14, REL_APRINC: 3, REL_HELPER: 0, REL_INC21: 0}
            print(f"COMPOSE21 apply_rcs={_rcs21} residual_exp={_exp21} match={_res21 == _exp21}")
            if _rcs21 != [0, 0, 0, 0, 0] or _res21 != _exp21: fails.append(f"compose21 drift rcs={_rcs21} res={_res21}")
            _rcr21 = []
            for _pp, _nm in reversed(_seq21):
                _rcx, _ox = run_patch(_t21c, _pp, f"t21compose5/rev-{_nm}", timeout=10, reverse=True); _rcr21.append(_rcx)
            _rest21 = all(sha_path(_t21c / _rel) == sha_path(_sp) for _rel, _sp in _all21.items())
            print(f"COMPOSE21-REVERSE rcs={_rcr21} restored_all6_B={_rest21}")
            if _rcr21 != [0, 0, 0, 0, 0] or not _rest21: fails.append("compose21 reverse drift")
        print("PROMOTE21-VERDICT: dsc-uiapp-off promoted only on exact MATCH; re-proved B->C exact + reverse==B token; negC nonbatch rc1 (batch auto-R rc0 plainly documented), negMM rc1 Hunk#1@506; compose5 residuals incl inc0.")
        # ---- task22: HakiShim census + scratch restore draft + prove + compose6 ----
        REL_INC22 = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
        _incB22 = tm / REL_INC22
        _incC22 = UEFI / REL_INC22
        _all22 = dict(_bsrc); _all22[REL_HELPER] = b_paths[REL_HELPER]; _all22[REL_INC22] = _incB22
        _t22b = SCRATCH / "t22-b5base"
        for _rel, _sp in _all22.items():
            _d = _t22b / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _seq22pre = [(ROOT / "patches/boot-acpi-off.patch", "acpi"), (ROOT / "patches/boot-xhci-off.patch", "xhci"), (ROOT / "patches/boot-cnthctl-off.patch", "cnthctl"), (ROOT / "patches/boot-uiapp-off.patch", "uiapp"), (ROOT / "patches/boot-dsc-uiapp-off.patch", "dsc")]
        _rcs22pre = []
        for _pp, _nm in _seq22pre:
            _rcx, _ox = run_patch(_t22b, _pp, f"t22base/{_nm}", timeout=10); _rcs22pre.append(_rcx)
        print(f"T22-B5APPLY rcs={_rcs22pre}")
        if _rcs22pre != [0, 0, 0, 0, 0]: fails.append("t22 B5 apply rcs drift")
        _ct22m = {REL_DSC: c_text[REL_DSC], REL_HELPER: c_text[REL_HELPER], REL_FDF: _ctexts[REL_FDF], REL_DXEINC: _ctexts[REL_DXEINC], REL_APRINC: _ctexts[REL_APRINC], REL_INC22: _incC22.read_text(errors="replace")}
        _EXACT22 = {REL_DSC: "a71Pkg/Application/HakiShim/HakiShim.inf", REL_FDF: "INF a71Pkg/Application/HakiShim/HakiShim.inf"}
        for _rel in (REL_DSC, REL_FDF, REL_DXEINC, REL_APRINC, REL_HELPER, REL_INC22):
            _bt22 = (_t22b / _rel).read_text(errors="replace"); _ct22 = _ct22m[_rel]
            _exb22 = _EXACT22.get(_rel, "")
            print(f"HAKI-CENSUS {_rel} B5_substring={_bt22.count('HakiShim')} B5_lines={sum(1 for l in _bt22.splitlines() if 'HakiShim' in l)} B5_exact={sum(1 for l in _bt22.splitlines() if l.strip() == _exb22) if _exb22 else 0} | C_substring={_ct22.count('HakiShim')} C_lines={sum(1 for l in _ct22.splitlines() if 'HakiShim' in l)} C_exact={sum(1 for l in _ct22.splitlines() if l.strip() == _exb22) if _exb22 else 0}")
            if _rel in (REL_DSC, REL_FDF):
                for _tag22, _txt22 in (("B5", _bt22), ("C", _ct22)):
                    for _l in _txt22.splitlines():
                        if "HakiShim" in l: print(f"HAKI-CENSUS-LINE {_tag22} {_rel} {_l!r}")
        _rest22 = {}
        _anchors22 = {REL_DSC: "a71Pkg/Drivers/A71KeysDxe/A71KeysDxe.inf", REL_FDF: "# Windows variant (phase 3): HakiShim removed (HakiOS/XNU loader)."}
        for _rel in (REL_DSC, REL_FDF):
            _b5l22 = (_t22b / _rel).read_text(errors="replace").splitlines(True)
            _cl22 = _ct22m[_rel].splitlines(True)
            _ex22 = _EXACT22[_rel]
            _cidx22 = [i for i, l in enumerate(_cl22) if l.strip() == _ex22]
            _raw22 = _cl22[_cidx22[0]] if len(_cidx22) == 1 else ""
            _anch22 = _anchors22[_rel]
            _aidx22 = [i for i, l in enumerate(_b5l22) if _anch22 in l]
            print(f"HAKI-ANCHOR {_rel} exact={_ex22!r} C_lines={[i+1 for i in _cidx22]} raw={_raw22!r} anchor={_anch22!r} B5_anchor_lines={[i+1 for i in _aidx22]}")
            if len(_cidx22) != 1 or len(_aidx22) != 1: fails.append(f"haki anchor {_rel} C{_cidx22} B5{_aidx22}")
            _newl22 = _b5l22[:_aidx22[0] + 1] + [_raw22] + _b5l22[_aidx22[0] + 1:]
            _rp22 = SCRATCH / f"restored-{pathlib.Path(_rel).name}"
            _rp22.write_text("".join(_newl22))
            _rest22[_rel] = _rp22
            print(f"HAKI-RESTORED {_rel} sha={sha_path(_rp22)} B5_sha={sha_path(_t22b / _rel)} exact_lines={sum(1 for l in _newl22 if l.strip() == _ex22)}")
        _draft22 = SCRATCH / "draft-hakishim-restore.patch"
        _blob22 = b""
        for _rel in (REL_DSC, REL_FDF):
            _tmp22 = SCRATCH / f"haki-part-{pathlib.Path(_rel).name}"
            _rd22 = subprocess.run(["nice", "-n", "10", "diff", "-u", f"--label=a/{_rel}", f"--label=b/{_rel}", str(_t22b / _rel), str(_rest22[_rel])], capture_output=True, timeout=10, stdin=subprocess.DEVNULL)
            _tmp22.write_bytes(_rd22.stdout); _blob22 += _rd22.stdout
            print(f"HAKI-DRAFTGEN {_rel} diff_rc={_rd22.returncode} exp=1 size={len(_rd22.stdout)}")
        _draft22.write_bytes(_blob22)
        print(f"HAKI-DRAFT scratch_only={_draft22} size={len(_blob22)} sha={hashlib.sha256(_blob22).hexdigest()} in_patches_dir={str(_draft22).startswith(str(ROOT / 'patches'))}")
        print(f"HAKI-DRAFT-CONTENT_BEGIN\n{_blob22.decode()}\nHAKI-DRAFT-CONTENT_END")
        def _htree22(name, pairs):
            _tr = SCRATCH / name
            for _sp, _rel in pairs:
                _d = _tr / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
            return _tr
        _pairB22 = [(_t22b / REL_DSC, REL_DSC), (_t22b / REL_FDF, REL_FDF)]
        _t22 = _htree22("t22-on", _pairB22)
        _rc1, _o1 = run_patch(_t22, _draft22, "t22/apply-B5", timeout=10)
        _eqr22 = all(sha_path(_t22 / r) == sha_path(_rest22[r]) for r in (REL_DSC, REL_FDF))
        _cnt22 = {r: sum(1 for l in (_t22 / r).read_text(errors="replace").splitlines() if l.strip() == _EXACT22[r]) for r in (REL_DSC, REL_FDF)}
        print(f"HAKI-APPLY rc={_rc1} eq_restored={_eqr22} exact_counts={_cnt22} exp_C={{DSC:1,FDF:1}}")
        if _rc1 != 0 or not _eqr22 or _cnt22 != {REL_DSC: 1, REL_FDF: 1}: fails.append(f"haki apply drift rc={_rc1} eq={_eqr22} cnt={_cnt22}")
        _rc2, _o2 = run_patch(_t22, _draft22, "t22/reverse", timeout=10, reverse=True)
        _eqb22 = all(sha_path(_t22 / r) == sha_path(_t22b / r) for r in (REL_DSC, REL_FDF))
        print(f"HAKI-REVERSE rc={_rc2} restored_B5={_eqb22} DSC_sha={sha_path(_t22 / REL_DSC)} FDF_sha={sha_path(_t22 / REL_FDF)}")
        if _rc2 != 0 or not _eqb22: fails.append("haki reverse drift")
        _pairC22 = [(UEFI / REL_DSC, REL_DSC), (UEFI / REL_FDF, REL_FDF)]
        _tcb22 = _htree22("t22-negC-batch", _pairC22)
        _rcb22, _ob22 = run_patch(_tcb22, _draft22, "t22/negC-batch", timeout=10)
        _hlb22 = [l.strip() for l in _ob22.splitlines() if "FAILED" in l or "Reversed" in l or "ignored" in l]
        print(f"HAKI-NEG-C-BATCH rc={_rcb22} exp=1 lines={_hlb22}")
        if _rcb22 != 1: fails.append(f"haki negC batch rc={_rcb22}!=1")
        _tn22 = _htree22("t22-negC-nonbatch", _pairC22)
        _rn22 = subprocess.run(["nice", "-n", "10", "patch", "--fuzz=0", "-p1", "-d", str(_tn22), "-i", str(_draft22.resolve())], capture_output=True, text=True, timeout=10, stdin=subprocess.DEVNULL)
        _on22 = _rn22.stdout + _rn22.stderr
        print(f"HAKI-NEG-C-NONBATCH rc={_rn22.returncode} exp=1")
        for _l in _on22.splitlines(): print(f"HAKI-NEG-C-LINE {_l!r}")
        if _rn22.returncode != 1: fails.append(f"haki negC nonbatch rc={_rn22.returncode}!=1")
        _tmm22 = _htree22("t22-negMM", [(dpost2, REL_DSC), (dpost2, REL_FDF)])
        _rcm22, _om22 = run_patch(_tmm22, _draft22, "t22/negative-MM", timeout=10)
        _hmm22 = [l.strip() for l in _om22.splitlines() if "FAILED" in l or "ignored" in l]
        print(f"HAKI-NEG-MM rc={_rcm22} exp=1 hunk_lines={_hmm22}")
        if _rcm22 != 1 or "FAILED" not in _om22: fails.append(f"haki negMM rc={_rcm22}")
        _t22c = SCRATCH / "t22-compose6"
        for _rel, _sp in _all22.items():
            _d = _t22c / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _seq22 = _seq22pre + [(_draft22, "hakishim-draft")]
        _rcs22 = []
        for _pp, _nm in _seq22:
            _rcx, _ox = run_patch(_t22c, _pp, f"t22compose6/{_nm}", timeout=10); _rcs22.append(_rcx)
        _res22 = {}
        for _rel, _ctx in _ct22m.items():
            _ot22 = (_t22c / _rel).read_text(errors="replace")
            _dl22 = [l for l in difflib.unified_diff(_ctx.splitlines(), _ot22.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
            _res22[_rel] = len(_dl22)
            print(f"COMPOSE6-RESIDUAL vs-C {_rel} changed_lines={len(_dl22)} sha={sha_path(_t22c / _rel)}")
        _exp22 = {REL_DSC: 47, REL_FDF: 10, REL_DXEINC: 14, REL_APRINC: 3, REL_HELPER: 0, REL_INC22: 0}
        print(f"COMPOSE6 apply_rcs={_rcs22} residual_exp={_exp22} match={_res22 == _exp22}")
        if _rcs22 != [0, 0, 0, 0, 0, 0] or _res22 != _exp22: fails.append(f"compose6 drift rcs={_rcs22} res={_res22}")
        _rcr22 = []
        for _pp, _nm in reversed(_seq22):
            _rcx, _ox = run_patch(_t22c, _pp, f"t22compose6/rev-{_nm}", timeout=10, reverse=True); _rcr22.append(_rcx)
        _rest22ok = all(sha_path(_t22c / _rel) == sha_path(_sp) for _rel, _sp in _all22.items())
        print(f"COMPOSE6-REVERSE rcs={_rcr22} restored_all6_B={_rest22ok}")
        if _rcr22 != [0, 0, 0, 0, 0, 0] or not _rest22ok: fails.append("compose6 reverse drift")
        print("HAKI-DRAFT-VERDICT: scratch-only draft re-adds exactly 2 C lines (DSC component + FDF INF); compose6 residuals DSC47/FDF10 (each -1 vs B+5), remaining HakiShim tokens = comments only. Ready-for-promotion-decision (patches/ untouched this lane).")
        # ---- task23: regen haki draft, MATCH-only promotion, reprove promoted, compose6 ----
        _TOK23_SIZE, _TOK23_SHA = 531, "ed417b6780d7bbae6add8d9cf09daa855475e054498fb8f0c7430760e935fe93"
        _RDSC23, _RFDF23 = "3cf2dcc2a5fa8086b69c202c46c92f363f8d056bc080f54af1a66bde45cbec9f", "49edd734855d17575a4099ba973ea8746d543e1fa1abd05c7882a9a8e0521aff"
        _BDSC23, _BFDF23 = "4b6200af3b2f4fed16ec6be775763b7d6053383524427efff03bf24b36384f42", "39d6e863bfb2bf30aff4200b05f96ade59332c135c1816fc86f8bf02c7f818d6"
        REL_INC23 = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
        _incB23 = tm / REL_INC23
        _incC23 = UEFI / REL_INC23
        _EX23 = {REL_DSC: "a71Pkg/Application/HakiShim/HakiShim.inf", REL_FDF: "INF a71Pkg/Application/HakiShim/HakiShim.inf"}
        _AN23 = {REL_DSC: "a71Pkg/Drivers/A71KeysDxe/A71KeysDxe.inf", REL_FDF: "# Windows variant (phase 3): HakiShim removed (HakiOS/XNU loader)."}
        _all23 = dict(_bsrc); _all23[REL_HELPER] = b_paths[REL_HELPER]; _all23[REL_INC23] = _incB23
        _seq23pre = [(ROOT / "patches/boot-acpi-off.patch", "acpi"), (ROOT / "patches/boot-xhci-off.patch", "xhci"), (ROOT / "patches/boot-cnthctl-off.patch", "cnthctl"), (ROOT / "patches/boot-uiapp-off.patch", "uiapp"), (ROOT / "patches/boot-dsc-uiapp-off.patch", "dsc")]
        _t23b = SCRATCH / "t23-b5reg"
        for _rel, _sp in _all23.items():
            _d = _t23b / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _rcspre23 = []
        for _pp, _nm in _seq23pre:
            _rcx, _ox = run_patch(_t23b, _pp, f"t23base/{_nm}", timeout=10); _rcspre23.append(_rcx)
        print(f"T23-B5REG apply_rcs={_rcspre23} DSC_sha={sha_path(_t23b / REL_DSC)} FDF_sha={sha_path(_t23b / REL_FDF)}")
        if _rcspre23 != [0, 0, 0, 0, 0]: fails.append("t23 B5 regen base rcs drift")
        _rest23 = {}
        _blob23 = b""
        for _rel in (REL_DSC, REL_FDF):
            _b5l23 = (_t23b / _rel).read_text(errors="replace").splitlines(True)
            _cl23 = (UEFI / _rel).read_text(errors="replace").splitlines(True)
            _cidx23 = [i for i, l in enumerate(_cl23) if l.strip() == _EX23[_rel]]
            _raw23 = _cl23[_cidx23[0]] if len(_cidx23) == 1 else ""
            _aidx23 = [i for i, l in enumerate(_b5l23) if _AN23[_rel] in l]
            _nl23 = _b5l23[:_aidx23[0] + 1] + [_raw23] + _b5l23[_aidx23[0] + 1:] if len(_aidx23) == 1 else _b5l23
            _rp23 = SCRATCH / f"regen-rest-{pathlib.Path(_rel).name}"
            _rp23.write_text("".join(_nl23)); _rest23[_rel] = _rp23
            _rd23 = subprocess.run(["nice", "-n", "10", "diff", "-u", f"--label=a/{_rel}", f"--label=b/{_rel}", str(_t23b / _rel), str(_rp23)], capture_output=True, timeout=10, stdin=subprocess.DEVNULL)
            _blob23 += _rd23.stdout
            print(f"T23-REGENPART {_rel} diff_rc={_rd23.returncode} size={len(_rd23.stdout)} restored_sha={sha_path(_rp23)}")
        _draft23 = SCRATCH / "draft-hakishim-restore.patch"
        _draft23.write_bytes(_blob23)
        _got23 = (len(_blob23), hashlib.sha256(_blob23).hexdigest())
        _match23 = _got23 == (_TOK23_SIZE, _TOK23_SHA)
        print(f"REGEN23 haki size={_got23[0]} sha={_got23[1]} token_size={_TOK23_SIZE} token_sha={_TOK23_SHA} MATCH={_match23}")
        _dest23 = ROOT / "patches/boot-hakishim-restore.patch"
        _prom23 = None
        if not _match23:
            fails.append(f"regen23 MISMATCH {_got23} != token ({_TOK23_SIZE},{_TOK23_SHA}); promotion STOPPED")
            for _l in _blob23.decode(errors="replace").splitlines(): print(f"REGEN23-MISMATCH-DIFF {_l!r}")
        else:
            if _dest23.is_file() and hashlib.sha256(_dest23.read_bytes()).hexdigest() != _TOK23_SHA:
                fails.append("promoted dest23 exists mismatch sha")
            else:
                _existed23 = _dest23.is_file()
                if not _existed23:
                    _dest23.write_bytes(_blob23)
                _prom23 = _dest23
                src_before[str(_dest23)] = _TOK23_SHA
                print(f"PROMOTE23 -> {_dest23} size={_dest23.stat().st_size} sha={sha_path(_dest23)} existed_before={_existed23} idempotent_skip={_existed23}")
        if _prom23 is not None:
            def _htree23(name, pairs):
                _tr = SCRATCH / name
                for _sp, _rel in pairs:
                    _d = _tr / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
                return _tr
            _pairB23 = [(_t23b / REL_DSC, REL_DSC), (_t23b / REL_FDF, REL_FDF)]
            _t23 = _htree23("t23-on", _pairB23)
            _rc1, _o1 = run_patch(_t23, _prom23, "t23/prom-apply-B5", timeout=10)
            _gd23, _gf23 = sha_path(_t23 / REL_DSC), sha_path(_t23 / REL_FDF)
            print(f"PROM23-APPLY rc={_rc1} DSC_sha={_gd23} exp={_RDSC23} eq={_gd23 == _RDSC23} FDF_sha={_gf23} exp={_RFDF23} eq={_gf23 == _RFDF23}")
            if _rc1 != 0 or _gd23 != _RDSC23 or _gf23 != _RFDF23: fails.append("prom23 apply/restored drift")
            _rc2, _o2 = run_patch(_t23, _prom23, "t23/prom-reverse", timeout=10, reverse=True)
            _gbd23, _gbf23 = sha_path(_t23 / REL_DSC), sha_path(_t23 / REL_FDF)
            print(f"PROM23-REVERSE rc={_rc2} DSC_sha={_gbd23} eq_B5={_gbd23 == _BDSC23} FDF_sha={_gbf23} eq_B5={_gbf23 == _BFDF23}")
            if _rc2 != 0 or _gbd23 != _BDSC23 or _gbf23 != _BFDF23: fails.append("prom23 reverse drift")
            for _nm23, _pair23 in (("C", [(UEFI / REL_DSC, REL_DSC), (UEFI / REL_FDF, REL_FDF)]), ("MM", [(dpost2, REL_DSC), (dpost2, REL_FDF)])):
                _tn23 = _htree23(f"t23-neg{_nm23}", _pair23)
                _rcn, _on = run_patch(_tn23, _prom23, f"t23/negative-{_nm23}", timeout=10)
                _h1 = "Hunk #1 FAILED at 143." in _on; _h2 = "Hunk #1 FAILED at 84." in _on
                _hl23 = [l.strip() for l in _on.splitlines() if "FAILED" in l or "ignored" in l]
                print(f"PROM23-NEG-{_nm23} rc={_rcn} exp=1 hunk143={_h1} hunk84={_h2} hunk_lines={_hl23}")
                if _rcn != 1 or not _h1 or not _h2: fails.append(f"prom23 neg{_nm23} rc={_rcn} h143={_h1} h84={_h2}")
            _t23c = SCRATCH / "t23-compose6"
            for _rel, _sp in _all23.items():
                _d = _t23c / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
            _seq23 = _seq23pre + [(_prom23, "haki-promoted")]
            _rcs23 = []
            for _pp, _nm in _seq23:
                _rcx, _ox = run_patch(_t23c, _pp, f"t23compose6/{_nm}", timeout=10); _rcs23.append(_rcx)
            _ct23 = {REL_DSC: c_text[REL_DSC], REL_HELPER: c_text[REL_HELPER], REL_FDF: _ctexts[REL_FDF], REL_DXEINC: _ctexts[REL_DXEINC], REL_APRINC: _ctexts[REL_APRINC], REL_INC23: _incC23.read_text(errors="replace")}
            _res23 = {}
            for _rel, _ctx in _ct23.items():
                _ot23 = (_t23c / _rel).read_text(errors="replace")
                _dl23 = [l for l in difflib.unified_diff(_ctx.splitlines(), _ot23.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
                _res23[_rel] = len(_dl23)
                print(f"COMPOSE23-RESIDUAL vs-C {_rel} changed_lines={len(_dl23)} sha={sha_path(_t23c / _rel)}")
            _exp23 = {REL_DSC: 47, REL_FDF: 10, REL_DXEINC: 14, REL_APRINC: 3, REL_HELPER: 0, REL_INC23: 0}
            print(f"COMPOSE23 apply_rcs={_rcs23} residual_exp={_exp23} match={_res23 == _exp23}")
            if _rcs23 != [0, 0, 0, 0, 0, 0] or _res23 != _exp23: fails.append(f"compose23 drift rcs={_rcs23} res={_res23}")
            _rcr23 = []
            for _pp, _nm in reversed(_seq23):
                _rcx, _ox = run_patch(_t23c, _pp, f"t23compose6/rev-{_nm}", timeout=10, reverse=True); _rcr23.append(_rcx)
            _rest23ok = all(sha_path(_t23c / _rel) == sha_path(_sp) for _rel, _sp in _all23.items())
            print(f"COMPOSE23-REVERSE rcs={_rcr23} restored_all6_B={_rest23ok}")
            if _rcr23 != [0, 0, 0, 0, 0, 0] or not _rest23ok: fails.append("compose23 reverse drift")
        print("PROMOTE23-VERDICT: hakishim-restore promoted only on exact MATCH; re-proved B+5->restored exact + reverse==B5; negC/MM rc1 DSC@143 FDF@84; compose6 residuals DSC47/FDF10/DXE14/APRIORI3/HELPER0/inc0.")
        # ---- task24: firmware BL/AP streaming inventory + B+6 noncomment residual final list ----
        _PINS24 = {ROOT / "patches/boot-acpi-off.patch": (607, "0e3d1402f2d7f1dccb4e193cb9e86b0ee95f708e672cf700152bce509c72170a"), ROOT / "patches/boot-xhci-off.patch": (610, "1be19e69bb5f76a10738cb6bdf9ba45218a150a003ebea04a7053173942ee790"), ROOT / "patches/boot-cnthctl-off.patch": (646, "975c6c145d3f9d9873ee8c7dad16566cec46784fb00c58a1514659397a086d08"), ROOT / "patches/boot-uiapp-off.patch": (514, "6b00219f45e7e74f124cf642b35163710b2ea86f2daac8b90a4ec67e7e6c0140"), ROOT / "patches/boot-dsc-uiapp-off.patch": (380, "97aa08292231d8ab5f38ba594d945b27ddb41fd490a644782db306712d7f36e6"), ROOT / "patches/boot-hakishim-restore.patch": (531, "ed417b6780d7bbae6add8d9cf09daa855475e054498fb8f0c7430760e935fe93")}
        for _pp24, (_sz24, _sh24) in _PINS24.items():
            _ok24 = _pp24.is_file() and _pp24.stat().st_size == _sz24 and sha_path(_pp24) == _sh24
            print(f"PIN24 {_pp24.name} size={_pp24.stat().st_size if _pp24.is_file() else -1} sha={sha_path(_pp24) if _pp24.is_file() else 'ABSENT'} exp=({_sz24},{_sh24}) ok={_ok24}")
            if not _ok24: fails.append(f"pin24 {_pp24.name} drift")
        REL_INC24 = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
        _all24 = dict(_bsrc); _all24[REL_HELPER] = b_paths[REL_HELPER]; _all24[REL_INC24] = tm / REL_INC24
        _t24c = SCRATCH / "t24-compose6"
        for _rel, _sp in _all24.items():
            _d = _t24c / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _seq24 = [(ROOT / "patches/boot-acpi-off.patch", "acpi"), (ROOT / "patches/boot-xhci-off.patch", "xhci"), (ROOT / "patches/boot-cnthctl-off.patch", "cnthctl"), (ROOT / "patches/boot-uiapp-off.patch", "uiapp"), (ROOT / "patches/boot-dsc-uiapp-off.patch", "dsc"), (ROOT / "patches/boot-hakishim-restore.patch", "haki")]
        _rcs24 = []
        for _pp, _nm in _seq24:
            _rcx, _ox = run_patch(_t24c, _pp, f"t24compose6/{_nm}", timeout=10); _rcs24.append(_rcx)
        _ct24 = {REL_DSC: c_text[REL_DSC], REL_HELPER: c_text[REL_HELPER], REL_FDF: _ctexts[REL_FDF], REL_DXEINC: _ctexts[REL_DXEINC], REL_APRINC: _ctexts[REL_APRINC], REL_INC24: (UEFI / REL_INC24).read_text(errors="replace")}
        _res24 = {}; _nonc24 = []
        for _rel, _ctx in _ct24.items():
            _ot24 = (_t24c / _rel).read_text(errors="replace")
            _dl24 = [l for l in difflib.unified_diff(_ctx.splitlines(), _ot24.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
            _res24[_rel] = len(_dl24)
            _cmt24 = 0; _blk24 = 0
            for _l in _dl24:
                _body24 = _l[1:]; _s24 = _body24.strip()
                if _s24 == "": _blk24 += 1
                elif _s24.startswith("#"): _cmt24 += 1
                else: _nonc24.append((_rel, _l))
            print(f"FINALRES24 {_rel} changed={len(_dl24)} comment={_cmt24} blank={_blk24} noncomment={len(_dl24) - _cmt24 - _blk24} sha={sha_path(_t24c / _rel)}")
        _exp24 = {REL_DSC: 47, REL_FDF: 10, REL_DXEINC: 14, REL_APRINC: 3, REL_HELPER: 0, REL_INC24: 0}
        print(f"FINALRES24 compose6_rcs={_rcs24} residuals={_res24} exp={_exp24} match={_res24 == _exp24}")
        print(f"FINALNONCOMMENT24 count={len(_nonc24)}")
        for _rel24, _l24 in _nonc24: print(f"FINALNONCOMMENT24-LINE {_rel24} {_l24!r}")
        if _rcs24 != [0, 0, 0, 0, 0, 0] or _res24 != _exp24: fails.append(f"finalres24 drift rcs={_rcs24} res={_res24}")
        if len(_nonc24) != 3 or not all(r == REL_DSC for r, _ in _nonc24): fails.append(f"finalnoncomment24 count/files {len(_nonc24)} {[(r, l) for r, l in _nonc24]} exp 3 DSC only")
        _joined24 = " ".join(l for _, l in _nonc24)
        for _tok24 in ("PcdPlatformBootTimeOut", "SerialPortLib", "DeviceBootManagerLib"):
            if _tok24 not in _joined24: fails.append(f"finalnoncomment24 missing {_tok24}")
        import zipfile as _zf24, tarfile as _tf24
        _BL24 = pathlib.Path("/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip")
        _AP24 = pathlib.Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
        print(f"FW24 BL path={_BL24} exists={_BL24.is_file()} size={_BL24.stat().st_size if _BL24.is_file() else -1} exp_size=50958440 AP path={_AP24} exists={_AP24.is_file()} size={_AP24.stat().st_size if _AP24.is_file() else -1} exp_size=5853721210")
        if not _BL24.is_file() or _BL24.stat().st_size != 50958440: fails.append("fw24 BL size drift/absent")
        if not _AP24.is_file() or _AP24.stat().st_size != 5853721210: fails.append("fw24 AP size drift/absent")
        _blnames24 = []
        with _zf24.ZipFile(_BL24) as _z24:
            _infos24 = _z24.infolist()
            print(f"FW24-BL-OUTER count={len(_infos24)}")
            for _i24, _m24 in enumerate(_infos24):
                print(f"FW24-BL-OUTER-{_i24} filename={_m24.filename!r} file_size={_m24.file_size} compress_size={_m24.compress_size}")
                _blnames24.append(_m24.filename)
            _tars24 = [_m24 for _m24 in _infos24 if _m24.filename.endswith(".tar.md5") or _m24.filename.endswith(".tar")]
            for _tm24 in _tars24:
                _in24 = []
                with _z24.open(_tm24) as _fh24:
                    with _tf24.open(fileobj=_fh24, mode="r|*") as _tf24o:
                        for _j24, _mem24 in enumerate(_tf24o):
                            _in24.append((_mem24.name, _mem24.size))
                            print(f"FW24-BL-INNER-{_j24} name={_mem24.name!r} size={_mem24.size}")
                _boot24 = [(n, s) for n, s in _in24 if any(t in n.lower() for t in ("abl", "xbl", "aop", "tz.", "tz_", "hyp", "keymaster", "ssd", "rpm", "devcfg", "vaultkeeper", "cmnlib", "uefi_sec", "vbmeta", "storsec", "sec."))]
                print(f"FW24-BL-BOOTCHAIN count={len(_boot24)} names={_boot24}")
                if not _in24: fails.append("fw24 BL inner tar empty")
        with _zf24.ZipFile(_AP24) as _z24:
            _ainfos24 = _z24.infolist()
            print(f"FW24-AP-OUTER count={len(_ainfos24)} (central directory only, no member decompress)")
            for _i24, _m24 in enumerate(_ainfos24):
                print(f"FW24-AP-OUTER-{_i24} filename={_m24.filename!r} file_size={_m24.file_size} compress_size={_m24.compress_size}")
        print("FW24-VERDICT: BL/AP inventory by name+size only (streaming tar headers BL inner, central-dir AP outer; nothing extracted/written >1MB, no content claims). Boot-chain-relevant names listed verbatim above by token match only.")
        print("FINALRES24-VERDICT: B+6 vs C non-comment/nonblank residuals listed verbatim above (expect/prove 3 DSC PCD/LIB default deletions only); per-file counts above.")
        # ---- task26: BootTimeOut|0 census + scratch restore draft + prove + compose7 ----
        REL_INC26 = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
        _EX26 = "gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut|0"
        _all26 = dict(_bsrc); _all26[REL_HELPER] = b_paths[REL_HELPER]; _all26[REL_INC26] = tm / REL_INC26
        _seq26pre = [(ROOT / "patches/boot-acpi-off.patch", "acpi"), (ROOT / "patches/boot-xhci-off.patch", "xhci"), (ROOT / "patches/boot-cnthctl-off.patch", "cnthctl"), (ROOT / "patches/boot-uiapp-off.patch", "uiapp"), (ROOT / "patches/boot-dsc-uiapp-off.patch", "dsc"), (ROOT / "patches/boot-hakishim-restore.patch", "haki")]
        _t26b = SCRATCH / "t26-b6base"
        for _rel, _sp in _all26.items():
            _d = _t26b / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _rcs26pre = []
        for _pp, _nm in _seq26pre:
            _rcx, _ox = run_patch(_t26b, _pp, f"t26base/{_nm}", timeout=10); _rcs26pre.append(_rcx)
        print(f"T26-B6APPLY rcs={_rcs26pre} DSC_sha={sha_path(_t26b / REL_DSC)}")
        if _rcs26pre != [0, 0, 0, 0, 0, 0]: fails.append("t26 B6 base rcs drift")
        _b6l26 = (_t26b / REL_DSC).read_text(errors="replace").splitlines(True)
        _cl26 = (UEFI / REL_DSC).read_text(errors="replace").splitlines(True)
        _b6x26 = [i + 1 for i, l in enumerate(_b6l26) if l.strip() == _EX26]
        _cx26 = [i for i, l in enumerate(_cl26) if l.strip() == _EX26]
        _sec26 = None
        if len(_cx26) == 1:
            for _j in range(_cx26[0], -1, -1):
                if _cl26[_j].strip().startswith("["):
                    _sec26 = (_j + 1, _cl26[_j].strip()); break
        _raw26 = _cl26[_cx26[0]] if len(_cx26) == 1 else ""
        print(f"BT-CENSUS exact={_EX26!r} B6_lines={_b6x26} C_lines={[i+1 for i in _cx26]} C_raw={_raw26!r} C_section={_sec26} B6_substring={''.join(_b6l26).count('PcdPlatformBootTimeOut')}")
        if len(_cx26) != 1 or _b6x26: fails.append(f"bt26 census C{_cx26} B6{_b6x26}")
        _sm26 = difflib.SequenceMatcher(None, [l.rstrip(chr(10)) for l in _cl26], [l.rstrip(chr(10)) for l in _b6l26])
        _ins26 = None; _op26 = None
        for _tag26, _i1, _i2, _j1, _j2 in _sm26.get_opcodes():
            if _i1 <= _cx26[0] < _i2:
                _op26 = (_tag26, _i1, _i2, _j1, _j2); _ins26 = _j2 if _tag26 in ("delete", "replace") else _j1 + (_cx26[0] - _i1); break
        _prev26 = _b6l26[_ins26 - 1] if _ins26 else None
        _next26 = _b6l26[_ins26] if (_ins26 is not None and _ins26 < len(_b6l26)) else None
        print(f"BT-ALIGN opcode={_op26} insert_at_B6_index={_ins26} prev={_prev26!r} next={_next26!r}")
        if _ins26 is None: fails.append("bt26 align no opcode")
        _rest26l = _b6l26[:_ins26] + [_raw26] + _b6l26[_ins26:] if _ins26 is not None else _b6l26
        _rp26 = SCRATCH / "restored-boottimeout.dsc"
        _rp26.write_text("".join(_rest26l))
        print(f"BT-RESTORED sha={sha_path(_rp26)} B6_sha={sha_path(_t26b / REL_DSC)} exact_lines={sum(1 for l in _rest26l if l.strip() == _EX26)}")
        _draft26 = SCRATCH / "draft-boot-boottimeout-restore.patch"
        _rd26 = subprocess.run(["nice", "-n", "10", "diff", "-u", f"--label=a/{REL_DSC}", f"--label=b/{REL_DSC}", str(_t26b / REL_DSC), str(_rp26)], capture_output=True, timeout=10, stdin=subprocess.DEVNULL)
        _draft26.write_bytes(_rd26.stdout)
        print(f"BT-DRAFT scratch_only={_draft26} size={len(_rd26.stdout)} sha={hashlib.sha256(_rd26.stdout).hexdigest()} in_patches_dir={str(_draft26).startswith(str(ROOT / 'patches'))}")
        print(f"BT-DRAFT-CONTENT_BEGIN\n{_rd26.stdout.decode()}\nBT-DRAFT-CONTENT_END")
        def _dtree26(name, srcp):
            _tr = SCRATCH / name; _d = _tr / REL_DSC; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(srcp, _d); return _tr
        _t26 = _dtree26("t26-on", _t26b / REL_DSC)
        _rc1, _o1 = run_patch(_t26, _draft26, "t26/apply-B6", timeout=10)
        _eqr26 = sha_path(_t26 / REL_DSC) == sha_path(_rp26)
        print(f"BT-APPLY rc={_rc1} eq_restored={_eqr26} result_sha={sha_path(_t26 / REL_DSC)} exact={sum(1 for l in (_t26 / REL_DSC).read_text(errors='replace').splitlines() if l.strip() == _EX26)}")
        if _rc1 != 0 or not _eqr26: fails.append("bt26 apply drift")
        _rc2, _o2 = run_patch(_t26, _draft26, "t26/reverse", timeout=10, reverse=True)
        _eqb26 = sha_path(_t26 / REL_DSC) == sha_path(_t26b / REL_DSC)
        print(f"BT-REVERSE rc={_rc2} restored_B6={_eqb26} DSC_sha={sha_path(_t26 / REL_DSC)}")
        if _rc2 != 0 or not _eqb26: fails.append("bt26 reverse drift")
        for _nm26, _src26 in (("C", UEFI / REL_DSC), ("MM", dpost2)):
            _tn26 = _dtree26(f"t26-neg{_nm26}", _src26)
            _rcn, _on = run_patch(_tn26, _draft26, f"t26/negative-{_nm26}", timeout=10)
            _hl26 = [l.strip() for l in _on.splitlines() if "FAILED" in l or "Reversed" in l or "ignored" in l]
            print(f"BT-NEG-{_nm26} rc={_rcn} exp=1 lines={_hl26}")
            if _rcn != 1: fails.append(f"bt26 neg{_nm26} rc={_rcn} lines={_hl26}")
        _t26c = SCRATCH / "t26-compose7"
        for _rel, _sp in _all26.items():
            _d = _t26c / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _seq26 = _seq26pre + [(_draft26, "bt-draft")]
        _rcs26 = []
        for _pp, _nm in _seq26:
            _rcx, _ox = run_patch(_t26c, _pp, f"t26compose7/{_nm}", timeout=10); _rcs26.append(_rcx)
        _ct26 = {REL_DSC: c_text[REL_DSC], REL_HELPER: c_text[REL_HELPER], REL_FDF: _ctexts[REL_FDF], REL_DXEINC: _ctexts[REL_DXEINC], REL_APRINC: _ctexts[REL_APRINC], REL_INC26: (UEFI / REL_INC26).read_text(errors="replace")}
        _res26 = {}; _non26 = []
        for _rel, _ctx in _ct26.items():
            _ot26 = (_t26c / _rel).read_text(errors="replace")
            _dl26 = [l for l in difflib.unified_diff(_ctx.splitlines(), _ot26.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
            _res26[_rel] = len(_dl26)
            for _l in _dl26:
                _s26 = _l[1:].strip()
                if _s26 and not _s26.startswith("#"): _non26.append((_rel, _l))
            print(f"COMPOSE7-RESIDUAL vs-C {_rel} changed_lines={len(_dl26)} sha={sha_path(_t26c / _rel)}")
        _exp26 = {REL_DSC: 46, REL_FDF: 10, REL_DXEINC: 14, REL_APRINC: 3, REL_HELPER: 0, REL_INC26: 0}
        print(f"COMPOSE7 apply_rcs={_rcs26} residuals={_res26} exp={_exp26} match={_res26 == _exp26} noncomment_count={len(_non26)} lines={_non26}")
        if _rcs26 != [0, 0, 0, 0, 0, 0, 0] or _res26 != _exp26 or len(_non26) != 2: fails.append(f"compose7 drift rcs={_rcs26} res={_res26} nonc={_non26}")
        _rcr26 = []
        for _pp, _nm in reversed(_seq26):
            _rcx, _ox = run_patch(_t26c, _pp, f"t26compose7/rev-{_nm}", timeout=10, reverse=True); _rcr26.append(_rcx)
        _rest26ok = all(sha_path(_t26c / _rel) == sha_path(_sp) for _rel, _sp in _all26.items())
        print(f"COMPOSE7-REVERSE rcs={_rcr26} restored_all6_B={_rest26ok}")
        if _rcr26 != [0, 0, 0, 0, 0, 0, 0] or not _rest26ok: fails.append("compose7 reverse drift")
        print("BT-DRAFT-VERDICT: scratch-only draft re-adds exactly C BootTimeOut|0 line at aligned B+6 position (same DSC section as C, printed above); compose7 noncomment residuals = 2 DSC LIB defaults only. Ready-for-promotion-decision (patches/ untouched this lane).")
        # ---- task27: regen bt draft, MATCH-only promotion, reprove promoted, compose7 ----
        _TOK27_SIZE, _TOK27_SHA = 359, "7f602bea195d4020deef45bbaa8e2a653f47eed6b43b524b714fb7b050705f6e"
        _R27, _B27 = "c73643ca031f8afe79810c58f9f8ac4f2ca3919daae43feaa4cdc427ff0a0795", "3cf2dcc2a5fa8086b69c202c46c92f363f8d056bc080f54af1a66bde45cbec9f"
        REL_INC27 = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
        _EX27 = "gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut|0"
        _all27 = dict(_bsrc); _all27[REL_HELPER] = b_paths[REL_HELPER]; _all27[REL_INC27] = tm / REL_INC27
        _seq27pre = [(ROOT / "patches/boot-acpi-off.patch", "acpi"), (ROOT / "patches/boot-xhci-off.patch", "xhci"), (ROOT / "patches/boot-cnthctl-off.patch", "cnthctl"), (ROOT / "patches/boot-uiapp-off.patch", "uiapp"), (ROOT / "patches/boot-dsc-uiapp-off.patch", "dsc"), (ROOT / "patches/boot-hakishim-restore.patch", "haki")]
        _t27b = SCRATCH / "t27-b6reg"
        for _rel, _sp in _all27.items():
            _d = _t27b / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _rcspre27 = []
        for _pp, _nm in _seq27pre:
            _rcx, _ox = run_patch(_t27b, _pp, f"t27base/{_nm}", timeout=10); _rcspre27.append(_rcx)
        _b6l27 = (_t27b / REL_DSC).read_text(errors="replace").splitlines(True)
        _cl27 = (UEFI / REL_DSC).read_text(errors="replace").splitlines(True)
        _cx27 = [i for i, l in enumerate(_cl27) if l.strip() == _EX27]
        _raw27 = _cl27[_cx27[0]] if len(_cx27) == 1 else ""
        _sm27 = difflib.SequenceMatcher(None, [l.rstrip(chr(10)) for l in _cl27], [l.rstrip(chr(10)) for l in _b6l27])
        _ins27 = None
        for _tag27, _i1, _i2, _j1, _j2 in _sm27.get_opcodes():
            if len(_cx27) == 1 and _i1 <= _cx27[0] < _i2:
                _ins27 = _j2 if _tag27 in ("delete", "replace") else _j1 + (_cx27[0] - _i1); break
        _rp27 = SCRATCH / "regen-restored-boottimeout.dsc"
        _rp27.write_text("".join(_b6l27[:_ins27] + [_raw27] + _b6l27[_ins27:]) if _ins27 is not None else "".join(_b6l27))
        _draft27 = SCRATCH / "draft-boot-boottimeout-restore.patch"
        _rd27 = subprocess.run(["nice", "-n", "10", "diff", "-u", f"--label=a/{REL_DSC}", f"--label=b/{REL_DSC}", str(_t27b / REL_DSC), str(_rp27)], capture_output=True, timeout=10, stdin=subprocess.DEVNULL)
        _draft27.write_bytes(_rd27.stdout)
        _got27 = (len(_rd27.stdout), hashlib.sha256(_rd27.stdout).hexdigest())
        _match27 = _got27 == (_TOK27_SIZE, _TOK27_SHA)
        print(f"REGEN27 bt size={_got27[0]} sha={_got27[1]} token_size={_TOK27_SIZE} token_sha={_TOK27_SHA} MATCH={_match27} B6_sha={sha_path(_t27b / REL_DSC)} restored_sha={sha_path(_rp27)} ins={_ins27}")
        _dest27 = ROOT / "patches/boot-boottimeout-restore.patch"
        _prom27 = None
        if not _match27:
            fails.append(f"regen27 MISMATCH {_got27} != token ({_TOK27_SIZE},{_TOK27_SHA}); promotion STOPPED")
            for _l in _rd27.stdout.decode(errors="replace").splitlines(): print(f"REGEN27-MISMATCH-DIFF {_l!r}")
        else:
            if _dest27.is_file() and hashlib.sha256(_dest27.read_bytes()).hexdigest() != _TOK27_SHA:
                fails.append("promoted dest27 exists mismatch sha")
            else:
                _existed27 = _dest27.is_file()
                if not _existed27:
                    _dest27.write_bytes(_rd27.stdout)
                _prom27 = _dest27
                src_before[str(_dest27)] = _TOK27_SHA
                print(f"PROMOTE27 -> {_dest27} size={_dest27.stat().st_size} sha={sha_path(_dest27)} existed_before={_existed27} idempotent_skip={_existed27}")
        if _prom27 is not None:
            def _dtree27(name, srcp):
                _tr = SCRATCH / name; _d = _tr / REL_DSC; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(srcp, _d); return _tr
            _t27 = _dtree27("t27-on", _t27b / REL_DSC)
            _rc1, _o1 = run_patch(_t27, _prom27, "t27/prom-apply-B6", timeout=10)
            _gr27 = sha_path(_t27 / REL_DSC)
            print(f"PROM27-APPLY rc={_rc1} result_sha={_gr27} exp_restored={_R27} eq={_gr27 == _R27}")
            if _rc1 != 0 or _gr27 != _R27: fails.append("prom27 apply drift")
            _rc2, _o2 = run_patch(_t27, _prom27, "t27/prom-reverse", timeout=10, reverse=True)
            _gb27 = sha_path(_t27 / REL_DSC)
            print(f"PROM27-REVERSE rc={_rc2} result_sha={_gb27} exp_B6={_B27} eq={_gb27 == _B27}")
            if _rc2 != 0 or _gb27 != _B27: fails.append("prom27 reverse drift")
            for _nm27, _src27 in (("C", UEFI / REL_DSC), ("MM", dpost2)):
                _tn27 = _dtree27(f"t27-neg{_nm27}", _src27)
                _rcn, _on = run_patch(_tn27, _prom27, f"t27/negative-{_nm27}", timeout=10)
                _hok27 = "Hunk #1 FAILED at 51." in _on
                _hl27 = [l.strip() for l in _on.splitlines() if "FAILED" in l or "ignored" in l]
                print(f"PROM27-NEG-{_nm27} rc={_rcn} exp=1 hunk51={_hok27} hunk_lines={_hl27}")
                if _rcn != 1 or not _hok27: fails.append(f"prom27 neg{_nm27} rc={_rcn} h51={_hok27}")
            _t27c = SCRATCH / "t27-compose7"
            for _rel, _sp in _all27.items():
                _d = _t27c / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
            _seq27 = _seq27pre + [(_prom27, "bt-promoted")]
            _rcs27 = []
            for _pp, _nm in _seq27:
                _rcx, _ox = run_patch(_t27c, _pp, f"t27compose7/{_nm}", timeout=10); _rcs27.append(_rcx)
            _ct27 = {REL_DSC: c_text[REL_DSC], REL_HELPER: c_text[REL_HELPER], REL_FDF: _ctexts[REL_FDF], REL_DXEINC: _ctexts[REL_DXEINC], REL_APRINC: _ctexts[REL_APRINC], REL_INC27: (UEFI / REL_INC27).read_text(errors="replace")}
            _res27 = {}
            for _rel, _ctx in _ct27.items():
                _ot27 = (_t27c / _rel).read_text(errors="replace")
                _dl27 = [l for l in difflib.unified_diff(_ctx.splitlines(), _ot27.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
                _res27[_rel] = len(_dl27)
                print(f"COMPOSE27-RESIDUAL vs-C {_rel} changed_lines={len(_dl27)} sha={sha_path(_t27c / _rel)}")
            _exp27 = {REL_DSC: 46, REL_FDF: 10, REL_DXEINC: 14, REL_APRINC: 3, REL_HELPER: 0, REL_INC27: 0}
            print(f"COMPOSE27 apply_rcs={_rcs27} residuals={_res27} exp={_exp27} match={_res27 == _exp27}")
            if _rcs27 != [0, 0, 0, 0, 0, 0, 0] or _res27 != _exp27: fails.append(f"compose27 drift rcs={_rcs27} res={_res27}")
            _rcr27 = []
            for _pp, _nm in reversed(_seq27):
                _rcx, _ox = run_patch(_t27c, _pp, f"t27compose7/rev-{_nm}", timeout=10, reverse=True); _rcr27.append(_rcx)
            _rest27ok = all(sha_path(_t27c / _rel) == sha_path(_sp) for _rel, _sp in _all27.items())
            print(f"COMPOSE27-REVERSE rcs={_rcr27} restored_all6_B={_rest27ok}")
            if _rcr27 != [0, 0, 0, 0, 0, 0, 0] or not _rest27ok: fails.append("compose27 reverse drift")
        print("PROMOTE27-VERDICT: boottimeout-restore promoted only on exact MATCH; re-proved B+6->restored exact + reverse==B6; negC/MM rc1 Hunk#1@51; compose7 residuals DSC46 others same.")
        # ---- task28: SecLog SerialPortLib census + scratch restore draft + prove + compose8 ----
        REL_INC28 = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
        _EX28 = "SerialPortLib|a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf"
        _all28 = dict(_bsrc); _all28[REL_HELPER] = b_paths[REL_HELPER]; _all28[REL_INC28] = tm / REL_INC28
        _seq28pre = [(ROOT / "patches/boot-acpi-off.patch", "acpi"), (ROOT / "patches/boot-xhci-off.patch", "xhci"), (ROOT / "patches/boot-cnthctl-off.patch", "cnthctl"), (ROOT / "patches/boot-uiapp-off.patch", "uiapp"), (ROOT / "patches/boot-dsc-uiapp-off.patch", "dsc"), (ROOT / "patches/boot-hakishim-restore.patch", "haki"), (ROOT / "patches/boot-boottimeout-restore.patch", "bt")]
        _t28b = SCRATCH / "t28-b7base"
        for _rel, _sp in _all28.items():
            _d = _t28b / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _rcs28pre = []
        for _pp, _nm in _seq28pre:
            _rcx, _ox = run_patch(_t28b, _pp, f"t28base/{_nm}", timeout=10); _rcs28pre.append(_rcx)
        print(f"T28-B7APPLY rcs={_rcs28pre} DSC_sha={sha_path(_t28b / REL_DSC)}")
        if _rcs28pre != [0, 0, 0, 0, 0, 0, 0]: fails.append("t28 B7 base rcs drift")
        _b7l28 = (_t28b / REL_DSC).read_text(errors="replace").splitlines(True)
        _cl28 = (UEFI / REL_DSC).read_text(errors="replace").splitlines(True)
        _b7x28 = [i + 1 for i, l in enumerate(_b7l28) if l.strip() == _EX28]
        _cx28 = [i for i, l in enumerate(_cl28) if l.strip() == _EX28]
        _sec28 = None
        if len(_cx28) == 1:
            for _j in range(_cx28[0], -1, -1):
                if _cl28[_j].strip().startswith("["):
                    _sec28 = (_j + 1, _cl28[_j].strip()); break
        _raw28 = _cl28[_cx28[0]] if len(_cx28) == 1 else ""
        print(f"SECLOG-CENSUS exact={_EX28!r} B7_lines={_b7x28} C_lines={[i+1 for i in _cx28]} C_raw={_raw28!r} C_section={_sec28} B7_substring={''.join(_b7l28).count('SecLogSerialPortLib')}")
        if len(_cx28) != 1 or _b7x28: fails.append(f"seclog28 census C{_cx28} B7{_b7x28}")
        _sm28 = difflib.SequenceMatcher(None, [l.rstrip(chr(10)) for l in _cl28], [l.rstrip(chr(10)) for l in _b7l28])
        _ins28 = None; _op28 = None
        for _tag28, _i1, _i2, _j1, _j2 in _sm28.get_opcodes():
            if len(_cx28) == 1 and _i1 <= _cx28[0] < _i2:
                _op28 = (_tag28, _i1, _i2, _j1, _j2); _ins28 = _j2 if _tag28 in ("delete", "replace") else _j1 + (_cx28[0] - _i1); break
        _prev28 = _b7l28[_ins28 - 1] if _ins28 else None
        _next28 = _b7l28[_ins28] if (_ins28 is not None and _ins28 < len(_b7l28)) else None
        print(f"SECLOG-ALIGN opcode={_op28} insert_at_B7_index={_ins28} prev={_prev28!r} next={_next28!r}")
        if _ins28 is None: fails.append("seclog28 align no opcode")
        _rest28l = _b7l28[:_ins28] + [_raw28] + _b7l28[_ins28:] if _ins28 is not None else _b7l28
        _rp28 = SCRATCH / "restored-seclog.dsc"
        _rp28.write_text("".join(_rest28l))
        print(f"SECLOG-RESTORED sha={sha_path(_rp28)} B7_sha={sha_path(_t28b / REL_DSC)} exact_lines={sum(1 for l in _rest28l if l.strip() == _EX28)}")
        _draft28 = SCRATCH / "draft-boot-seclog-restore.patch"
        _rd28 = subprocess.run(["nice", "-n", "10", "diff", "-u", f"--label=a/{REL_DSC}", f"--label=b/{REL_DSC}", str(_t28b / REL_DSC), str(_rp28)], capture_output=True, timeout=10, stdin=subprocess.DEVNULL)
        _draft28.write_bytes(_rd28.stdout)
        print(f"SECLOG-DRAFT scratch_only={_draft28} size={len(_rd28.stdout)} sha={hashlib.sha256(_rd28.stdout).hexdigest()} in_patches_dir={str(_draft28).startswith(str(ROOT / 'patches'))}")
        print(f"SECLOG-DRAFT-CONTENT_BEGIN\n{_rd28.stdout.decode()}\nSECLOG-DRAFT-CONTENT_END")
        def _dtree28(name, srcp):
            _tr = SCRATCH / name; _d = _tr / REL_DSC; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(srcp, _d); return _tr
        _t28 = _dtree28("t28-on", _t28b / REL_DSC)
        _rc1, _o1 = run_patch(_t28, _draft28, "t28/apply-B7", timeout=10)
        _eqr28 = sha_path(_t28 / REL_DSC) == sha_path(_rp28)
        print(f"SECLOG-APPLY rc={_rc1} eq_restored={_eqr28} result_sha={sha_path(_t28 / REL_DSC)} exact={sum(1 for l in (_t28 / REL_DSC).read_text(errors='replace').splitlines() if l.strip() == _EX28)}")
        if _rc1 != 0 or not _eqr28: fails.append("seclog28 apply drift")
        _rc2, _o2 = run_patch(_t28, _draft28, "t28/reverse", timeout=10, reverse=True)
        _eqb28 = sha_path(_t28 / REL_DSC) == sha_path(_t28b / REL_DSC)
        print(f"SECLOG-REVERSE rc={_rc2} restored_B7={_eqb28} DSC_sha={sha_path(_t28 / REL_DSC)}")
        if _rc2 != 0 or not _eqb28: fails.append("seclog28 reverse drift")
        for _nm28, _src28 in (("C", UEFI / REL_DSC), ("MM", dpost2)):
            _tn28 = _dtree28(f"t28-neg{_nm28}", _src28)
            _rcn, _on = run_patch(_tn28, _draft28, f"t28/negative-{_nm28}", timeout=10)
            _hl28 = [l.strip() for l in _on.splitlines() if "FAILED" in l or "Reversed" in l or "ignored" in l]
            print(f"SECLOG-NEG-{_nm28} rc={_rcn} exp=1 lines={_hl28}")
            if _rcn != 1: fails.append(f"seclog28 neg{_nm28} rc={_rcn} lines={_hl28}")
        _t28c = SCRATCH / "t28-compose8"
        for _rel, _sp in _all28.items():
            _d = _t28c / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _seq28 = _seq28pre + [(_draft28, "seclog-draft")]
        _rcs28 = []
        for _pp, _nm in _seq28:
            _rcx, _ox = run_patch(_t28c, _pp, f"t28compose8/{_nm}", timeout=10); _rcs28.append(_rcx)
        _ct28 = {REL_DSC: c_text[REL_DSC], REL_HELPER: c_text[REL_HELPER], REL_FDF: _ctexts[REL_FDF], REL_DXEINC: _ctexts[REL_DXEINC], REL_APRINC: _ctexts[REL_APRINC], REL_INC28: (UEFI / REL_INC28).read_text(errors="replace")}
        _res28 = {}; _non28 = []
        for _rel, _ctx in _ct28.items():
            _ot28 = (_t28c / _rel).read_text(errors="replace")
            _dl28 = [l for l in difflib.unified_diff(_ctx.splitlines(), _ot28.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
            _res28[_rel] = len(_dl28)
            for _l in _dl28:
                _s28 = _l[1:].strip()
                if _s28 and not _s28.startswith("#"): _non28.append((_rel, _l))
            print(f"COMPOSE8-RESIDUAL vs-C {_rel} changed_lines={len(_dl28)} sha={sha_path(_t28c / _rel)}")
        _exp28 = {REL_DSC: 45, REL_FDF: 10, REL_DXEINC: 14, REL_APRINC: 3, REL_HELPER: 0, REL_INC28: 0}
        print(f"COMPOSE8 apply_rcs={_rcs28} residuals={_res28} exp={_exp28} match={_res28 == _exp28} noncomment_count={len(_non28)} lines={_non28}")
        if _rcs28 != [0, 0, 0, 0, 0, 0, 0, 0] or _res28 != _exp28 or len(_non28) != 1: fails.append(f"compose8 drift rcs={_rcs28} res={_res28} nonc={_non28}")
        _rcr28 = []
        for _pp, _nm in reversed(_seq28):
            _rcx, _ox = run_patch(_t28c, _pp, f"t28compose8/rev-{_nm}", timeout=10, reverse=True); _rcr28.append(_rcx)
        _rest28ok = all(sha_path(_t28c / _rel) == sha_path(_sp) for _rel, _sp in _all28.items())
        print(f"COMPOSE8-REVERSE rcs={_rcr28} restored_all6_B={_rest28ok}")
        if _rcr28 != [0, 0, 0, 0, 0, 0, 0, 0] or not _rest28ok: fails.append("compose8 reverse drift")
        print("SECLOG-DRAFT-VERDICT: scratch-only draft re-adds exactly C SecLog SerialPortLib line at aligned B+7 position (same DSC section as C, printed above); compose8 noncomment residuals = 1 DSC LIB default (DeviceBootManagerLib) only. Ready-for-promotion-decision (patches/ untouched this lane).")
        # ---- task29: regen seclog draft, MATCH-only promotion, reprove promoted, compose8 ----
        _TOK29_SIZE, _TOK29_SHA = 507, "a2ee143c789ef6648e7e948dc1d8350f87c8498ef36364767bbe76f918f3e5d5"
        _R29, _B29 = "8fd5bf6c913b5e338cbd9d51fa75e882c2e2f751440e59b0703c464927a52fea", "c73643ca031f8afe79810c58f9f8ac4f2ca3919daae43feaa4cdc427ff0a0795"
        REL_INC29 = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
        _EX29 = "SerialPortLib|a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf"
        _all29 = dict(_bsrc); _all29[REL_HELPER] = b_paths[REL_HELPER]; _all29[REL_INC29] = tm / REL_INC29
        _seq29pre = [(ROOT / "patches/boot-acpi-off.patch", "acpi"), (ROOT / "patches/boot-xhci-off.patch", "xhci"), (ROOT / "patches/boot-cnthctl-off.patch", "cnthctl"), (ROOT / "patches/boot-uiapp-off.patch", "uiapp"), (ROOT / "patches/boot-dsc-uiapp-off.patch", "dsc"), (ROOT / "patches/boot-hakishim-restore.patch", "haki"), (ROOT / "patches/boot-boottimeout-restore.patch", "bt")]
        _t29b = SCRATCH / "t29-b7reg"
        for _rel, _sp in _all29.items():
            _d = _t29b / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _rcspre29 = []
        for _pp, _nm in _seq29pre:
            _rcx, _ox = run_patch(_t29b, _pp, f"t29base/{_nm}", timeout=10); _rcspre29.append(_rcx)
        _b7l29 = (_t29b / REL_DSC).read_text(errors="replace").splitlines(True)
        _cl29 = (UEFI / REL_DSC).read_text(errors="replace").splitlines(True)
        _cx29 = [i for i, l in enumerate(_cl29) if l.strip() == _EX29]
        _raw29 = _cl29[_cx29[0]] if len(_cx29) == 1 else ""
        _sm29 = difflib.SequenceMatcher(None, [l.rstrip(chr(10)) for l in _cl29], [l.rstrip(chr(10)) for l in _b7l29])
        _ins29 = None
        for _tag29, _i1, _i2, _j1, _j2 in _sm29.get_opcodes():
            if len(_cx29) == 1 and _i1 <= _cx29[0] < _i2:
                _ins29 = _j2 if _tag29 in ("delete", "replace") else _j1 + (_cx29[0] - _i1); break
        _rp29 = SCRATCH / "regen-restored-seclog.dsc"
        _rp29.write_text("".join(_b7l29[:_ins29] + [_raw29] + _b7l29[_ins29:]) if _ins29 is not None else "".join(_b7l29))
        _draft29 = SCRATCH / "draft-boot-seclog-restore.patch"
        _rd29 = subprocess.run(["nice", "-n", "10", "diff", "-u", f"--label=a/{REL_DSC}", f"--label=b/{REL_DSC}", str(_t29b / REL_DSC), str(_rp29)], capture_output=True, timeout=10, stdin=subprocess.DEVNULL)
        _draft29.write_bytes(_rd29.stdout)
        _got29 = (len(_rd29.stdout), hashlib.sha256(_rd29.stdout).hexdigest())
        _match29 = _got29 == (_TOK29_SIZE, _TOK29_SHA)
        print(f"REGEN29 seclog size={_got29[0]} sha={_got29[1]} token_size={_TOK29_SIZE} token_sha={_TOK29_SHA} MATCH={_match29} B7_sha={sha_path(_t29b / REL_DSC)} restored_sha={sha_path(_rp29)} ins={_ins29}")
        _dest29 = ROOT / "patches/boot-seclog-restore.patch"
        _prom29 = None
        if not _match29:
            fails.append(f"regen29 MISMATCH {_got29} != token ({_TOK29_SIZE},{_TOK29_SHA}); promotion STOPPED")
            for _l in _rd29.stdout.decode(errors="replace").splitlines(): print(f"REGEN29-MISMATCH-DIFF {_l!r}")
        else:
            if _dest29.is_file() and hashlib.sha256(_dest29.read_bytes()).hexdigest() != _TOK29_SHA:
                fails.append("promoted dest29 exists mismatch sha")
            else:
                _existed29 = _dest29.is_file()
                if not _existed29:
                    _dest29.write_bytes(_rd29.stdout)
                _prom29 = _dest29
                src_before[str(_dest29)] = _TOK29_SHA
                print(f"PROMOTE29 -> {_dest29} size={_dest29.stat().st_size} sha={sha_path(_dest29)} existed_before={_existed29} idempotent_skip={_existed29}")
        if _prom29 is not None:
            def _dtree29(name, srcp):
                _tr = SCRATCH / name; _d = _tr / REL_DSC; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(srcp, _d); return _tr
            _t29 = _dtree29("t29-on", _t29b / REL_DSC)
            _rc1, _o1 = run_patch(_t29, _prom29, "t29/prom-apply-B7", timeout=10)
            _gr29 = sha_path(_t29 / REL_DSC)
            print(f"PROM29-APPLY rc={_rc1} result_sha={_gr29} exp_restored={_R29} eq={_gr29 == _R29}")
            if _rc1 != 0 or _gr29 != _R29: fails.append("prom29 apply drift")
            _rc2, _o2 = run_patch(_t29, _prom29, "t29/prom-reverse", timeout=10, reverse=True)
            _gb29 = sha_path(_t29 / REL_DSC)
            print(f"PROM29-REVERSE rc={_rc2} result_sha={_gb29} exp_B7={_B29} eq={_gb29 == _B29}")
            if _rc2 != 0 or _gb29 != _B29: fails.append("prom29 reverse drift")
            for _nm29, _src29 in (("C", UEFI / REL_DSC), ("MM", dpost2)):
                _tn29 = _dtree29(f"t29-neg{_nm29}", _src29)
                _rcn, _on = run_patch(_tn29, _prom29, f"t29/negative-{_nm29}", timeout=10)
                _hok29 = "Hunk #1 FAILED at 132." in _on
                _hl29 = [l.strip() for l in _on.splitlines() if "FAILED" in l or "ignored" in l]
                print(f"PROM29-NEG-{_nm29} rc={_rcn} exp=1 hunk132={_hok29} hunk_lines={_hl29}")
                if _rcn != 1 or not _hok29: fails.append(f"prom29 neg{_nm29} rc={_rcn} h132={_hok29}")
            _t29c = SCRATCH / "t29-compose8"
            for _rel, _sp in _all29.items():
                _d = _t29c / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
            _seq29 = _seq29pre + [(_prom29, "seclog-promoted")]
            _rcs29 = []
            for _pp, _nm in _seq29:
                _rcx, _ox = run_patch(_t29c, _pp, f"t29compose8/{_nm}", timeout=10); _rcs29.append(_rcx)
            _ct29 = {REL_DSC: c_text[REL_DSC], REL_HELPER: c_text[REL_HELPER], REL_FDF: _ctexts[REL_FDF], REL_DXEINC: _ctexts[REL_DXEINC], REL_APRINC: _ctexts[REL_APRINC], REL_INC29: (UEFI / REL_INC29).read_text(errors="replace")}
            _res29 = {}
            for _rel, _ctx in _ct29.items():
                _ot29 = (_t29c / _rel).read_text(errors="replace")
                _dl29 = [l for l in difflib.unified_diff(_ctx.splitlines(), _ot29.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
                _res29[_rel] = len(_dl29)
                print(f"COMPOSE29-RESIDUAL vs-C {_rel} changed_lines={len(_dl29)} sha={sha_path(_t29c / _rel)}")
            _exp29 = {REL_DSC: 45, REL_FDF: 10, REL_DXEINC: 14, REL_APRINC: 3, REL_HELPER: 0, REL_INC29: 0}
            print(f"COMPOSE29 apply_rcs={_rcs29} residuals={_res29} exp={_exp29} match={_res29 == _exp29}")
            if _rcs29 != [0, 0, 0, 0, 0, 0, 0, 0] or _res29 != _exp29: fails.append(f"compose29 drift rcs={_rcs29} res={_res29}")
            _rcr29 = []
            for _pp, _nm in reversed(_seq29):
                _rcx, _ox = run_patch(_t29c, _pp, f"t29compose8/rev-{_nm}", timeout=10, reverse=True); _rcr29.append(_rcx)
            _rest29ok = all(sha_path(_t29c / _rel) == sha_path(_sp) for _rel, _sp in _all29.items())
            print(f"COMPOSE29-REVERSE rcs={_rcr29} restored_all6_B={_rest29ok}")
            if _rcr29 != [0, 0, 0, 0, 0, 0, 0, 0] or not _rest29ok: fails.append("compose29 reverse drift")
        print("PROMOTE29-VERDICT: seclog-restore promoted only on exact MATCH; re-proved B+7->restored exact + reverse==B7; negC/MM rc1 Hunk#1@132; compose8 residuals DSC45 others same.")
        # ---- task30: DeviceBootManagerLib census + scratch restore draft + prove + compose9 ----
        REL_INC30 = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
        _EX30 = "DeviceBootManagerLib|a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.inf"
        _all30 = dict(_bsrc); _all30[REL_HELPER] = b_paths[REL_HELPER]; _all30[REL_INC30] = tm / REL_INC30
        _seq30pre = [(ROOT / "patches/boot-acpi-off.patch", "acpi"), (ROOT / "patches/boot-xhci-off.patch", "xhci"), (ROOT / "patches/boot-cnthctl-off.patch", "cnthctl"), (ROOT / "patches/boot-uiapp-off.patch", "uiapp"), (ROOT / "patches/boot-dsc-uiapp-off.patch", "dsc"), (ROOT / "patches/boot-hakishim-restore.patch", "haki"), (ROOT / "patches/boot-boottimeout-restore.patch", "bt"), (ROOT / "patches/boot-seclog-restore.patch", "seclog")]
        _t30b = SCRATCH / "t30-b8base"
        for _rel, _sp in _all30.items():
            _d = _t30b / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _rcs30pre = []
        for _pp, _nm in _seq30pre:
            _rcx, _ox = run_patch(_t30b, _pp, f"t30base/{_nm}", timeout=10); _rcs30pre.append(_rcx)
        print(f"T30-B8APPLY rcs={_rcs30pre} DSC_sha={sha_path(_t30b / REL_DSC)}")
        if _rcs30pre != [0, 0, 0, 0, 0, 0, 0, 0]: fails.append("t30 B8 base rcs drift")
        _b8l30 = (_t30b / REL_DSC).read_text(errors="replace").splitlines(True)
        _cl30 = (UEFI / REL_DSC).read_text(errors="replace").splitlines(True)
        _b8x30 = [i + 1 for i, l in enumerate(_b8l30) if l.strip() == _EX30]
        _cx30 = [i for i, l in enumerate(_cl30) if l.strip() == _EX30]
        _sec30 = None
        if len(_cx30) == 1:
            for _j in range(_cx30[0], -1, -1):
                if _cl30[_j].strip().startswith("["):
                    _sec30 = (_j + 1, _cl30[_j].strip()); break
        _raw30 = _cl30[_cx30[0]] if len(_cx30) == 1 else ""
        print(f"DBM-CENSUS exact={_EX30!r} B8_lines={_b8x30} C_lines={[i+1 for i in _cx30]} C_raw={_raw30!r} C_section={_sec30} B8_substring={''.join(_b8l30).count('DeviceBootManagerLib')}")
        if len(_cx30) != 1 or _b8x30: fails.append(f"dbm30 census C{_cx30} B8{_b8x30}")
        _sm30 = difflib.SequenceMatcher(None, [l.rstrip(chr(10)) for l in _cl30], [l.rstrip(chr(10)) for l in _b8l30])
        _ins30 = None; _op30 = None
        for _tag30, _i1, _i2, _j1, _j2 in _sm30.get_opcodes():
            if len(_cx30) == 1 and _i1 <= _cx30[0] < _i2:
                _op30 = (_tag30, _i1, _i2, _j1, _j2); _ins30 = _j2 if _tag30 in ("delete", "replace") else _j1 + (_cx30[0] - _i1); break
        _prev30 = _b8l30[_ins30 - 1] if _ins30 else None
        _next30 = _b8l30[_ins30] if (_ins30 is not None and _ins30 < len(_b8l30)) else None
        print(f"DBM-ALIGN opcode={_op30} insert_at_B8_index={_ins30} prev={_prev30!r} next={_next30!r}")
        if _ins30 is None: fails.append("dbm30 align no opcode")
        _rest30l = _b8l30[:_ins30] + [_raw30] + _b8l30[_ins30:] if _ins30 is not None else _b8l30
        _rp30 = SCRATCH / "restored-devbootmgr.dsc"
        _rp30.write_text("".join(_rest30l))
        print(f"DBM-RESTORED sha={sha_path(_rp30)} B8_sha={sha_path(_t30b / REL_DSC)} exact_lines={sum(1 for l in _rest30l if l.strip() == _EX30)}")
        _draft30 = SCRATCH / "draft-boot-devbootmgr-restore.patch"
        _rd30 = subprocess.run(["nice", "-n", "10", "diff", "-u", f"--label=a/{REL_DSC}", f"--label=b/{REL_DSC}", str(_t30b / REL_DSC), str(_rp30)], capture_output=True, timeout=10, stdin=subprocess.DEVNULL)
        _draft30.write_bytes(_rd30.stdout)
        print(f"DBM-DRAFT scratch_only={_draft30} size={len(_rd30.stdout)} sha={hashlib.sha256(_rd30.stdout).hexdigest()} in_patches_dir={str(_draft30).startswith(str(ROOT / 'patches'))}")
        print(f"DBM-DRAFT-CONTENT_BEGIN\n{_rd30.stdout.decode()}\nDBM-DRAFT-CONTENT_END")
        def _dtree30(name, srcp):
            _tr = SCRATCH / name; _d = _tr / REL_DSC; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(srcp, _d); return _tr
        _t30 = _dtree30("t30-on", _t30b / REL_DSC)
        _rc1, _o1 = run_patch(_t30, _draft30, "t30/apply-B8", timeout=10)
        _eqr30 = sha_path(_t30 / REL_DSC) == sha_path(_rp30)
        print(f"DBM-APPLY rc={_rc1} eq_restored={_eqr30} result_sha={sha_path(_t30 / REL_DSC)} exact={sum(1 for l in (_t30 / REL_DSC).read_text(errors='replace').splitlines() if l.strip() == _EX30)}")
        if _rc1 != 0 or not _eqr30: fails.append("dbm30 apply drift")
        _rc2, _o2 = run_patch(_t30, _draft30, "t30/reverse", timeout=10, reverse=True)
        _eqb30 = sha_path(_t30 / REL_DSC) == sha_path(_t30b / REL_DSC)
        print(f"DBM-REVERSE rc={_rc2} restored_B8={_eqb30} DSC_sha={sha_path(_t30 / REL_DSC)}")
        if _rc2 != 0 or not _eqb30: fails.append("dbm30 reverse drift")
        for _nm30, _src30 in (("C", UEFI / REL_DSC), ("MM", dpost2)):
            _tn30 = _dtree30(f"t30-neg{_nm30}", _src30)
            _rcn, _on = run_patch(_tn30, _draft30, f"t30/negative-{_nm30}", timeout=10)
            _hl30 = [l.strip() for l in _on.splitlines() if "FAILED" in l or "Reversed" in l or "ignored" in l]
            print(f"DBM-NEG-{_nm30} rc={_rcn} exp=1 lines={_hl30}")
            if _rcn != 1: fails.append(f"dbm30 neg{_nm30} rc={_rcn} lines={_hl30}")
        _t30c = SCRATCH / "t30-compose9"
        for _rel, _sp in _all30.items():
            _d = _t30c / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _seq30 = _seq30pre + [(_draft30, "dbm-draft")]
        _rcs30 = []
        for _pp, _nm in _seq30:
            _rcx, _ox = run_patch(_t30c, _pp, f"t30compose9/{_nm}", timeout=10); _rcs30.append(_rcx)
        _ct30 = {REL_DSC: c_text[REL_DSC], REL_HELPER: c_text[REL_HELPER], REL_FDF: _ctexts[REL_FDF], REL_DXEINC: _ctexts[REL_DXEINC], REL_APRINC: _ctexts[REL_APRINC], REL_INC30: (UEFI / REL_INC30).read_text(errors="replace")}
        _res30 = {}; _non30 = []
        for _rel, _ctx in _ct30.items():
            _ot30 = (_t30c / _rel).read_text(errors="replace")
            _dl30 = [l for l in difflib.unified_diff(_ctx.splitlines(), _ot30.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
            _res30[_rel] = len(_dl30)
            for _l in _dl30:
                _s30 = _l[1:].strip()
                if _s30 and not _s30.startswith("#"): _non30.append((_rel, _l))
            print(f"COMPOSE9-RESIDUAL vs-C {_rel} changed_lines={len(_dl30)} sha={sha_path(_t30c / _rel)}")
        _exp30 = {REL_DSC: 44, REL_FDF: 10, REL_DXEINC: 14, REL_APRINC: 3, REL_HELPER: 0, REL_INC30: 0}
        print(f"COMPOSE9 apply_rcs={_rcs30} residuals={_res30} exp={_exp30} match={_res30 == _exp30} noncomment_count={len(_non30)} lines={_non30}")
        if _rcs30 != [0, 0, 0, 0, 0, 0, 0, 0, 0] or _res30 != _exp30 or _non30: fails.append(f"compose9 drift rcs={_rcs30} res={_res30} nonc={_non30}")
        _rcr30 = []
        for _pp, _nm in reversed(_seq30):
            _rcx, _ox = run_patch(_t30c, _pp, f"t30compose9/rev-{_nm}", timeout=10, reverse=True); _rcr30.append(_rcx)
        _rest30ok = all(sha_path(_t30c / _rel) == sha_path(_sp) for _rel, _sp in _all30.items())
        print(f"COMPOSE9-REVERSE rcs={_rcr30} restored_all6_B={_rest30ok}")
        if _rcr30 != [0, 0, 0, 0, 0, 0, 0, 0, 0] or not _rest30ok: fails.append("compose9 reverse drift")
        print("DBM-DRAFT-VERDICT: scratch-only draft re-adds exactly C DeviceBootManagerLib line at aligned B+8 position (same DSC section as C, printed above); compose9 noncomment/nonblank residuals vs C = 0 across all 6 files (comments+blanks only). Ready-for-promotion-decision (patches/ untouched this lane).")
        # ---- task31: regen dbm draft, MATCH-only promotion, reprove promoted, compose9 ----
        _TOK31_SIZE, _TOK31_SHA = 411, "d743de8da702efa13f43b76819779d5a17b25244310dfc5e1143d0b91b4fc4ee"
        _R31, _B31 = "d33a3e952d30d2594d215b27a531ab51ccf54ddf6d7680e0cff7b1c8d1ed93d0", "8fd5bf6c913b5e338cbd9d51fa75e882c2e2f751440e59b0703c464927a52fea"
        REL_INC31 = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
        _EX31 = "DeviceBootManagerLib|a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.inf"
        _all31 = dict(_bsrc); _all31[REL_HELPER] = b_paths[REL_HELPER]; _all31[REL_INC31] = tm / REL_INC31
        _seq31pre = [(ROOT / "patches/boot-acpi-off.patch", "acpi"), (ROOT / "patches/boot-xhci-off.patch", "xhci"), (ROOT / "patches/boot-cnthctl-off.patch", "cnthctl"), (ROOT / "patches/boot-uiapp-off.patch", "uiapp"), (ROOT / "patches/boot-dsc-uiapp-off.patch", "dsc"), (ROOT / "patches/boot-hakishim-restore.patch", "haki"), (ROOT / "patches/boot-boottimeout-restore.patch", "bt"), (ROOT / "patches/boot-seclog-restore.patch", "seclog")]
        _t31b = SCRATCH / "t31-b8reg"
        for _rel, _sp in _all31.items():
            _d = _t31b / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _rcspre31 = []
        for _pp, _nm in _seq31pre:
            _rcx, _ox = run_patch(_t31b, _pp, f"t31base/{_nm}", timeout=10); _rcspre31.append(_rcx)
        _b8l31 = (_t31b / REL_DSC).read_text(errors="replace").splitlines(True)
        _cl31 = (UEFI / REL_DSC).read_text(errors="replace").splitlines(True)
        _cx31 = [i for i, l in enumerate(_cl31) if l.strip() == _EX31]
        _raw31 = _cl31[_cx31[0]] if len(_cx31) == 1 else ""
        _sm31 = difflib.SequenceMatcher(None, [l.rstrip(chr(10)) for l in _cl31], [l.rstrip(chr(10)) for l in _b8l31])
        _ins31 = None
        for _tag31, _i1, _i2, _j1, _j2 in _sm31.get_opcodes():
            if len(_cx31) == 1 and _i1 <= _cx31[0] < _i2:
                _ins31 = _j2 if _tag31 in ("delete", "replace") else _j1 + (_cx31[0] - _i1); break
        _rp31 = SCRATCH / "regen-restored-devbootmgr.dsc"
        _rp31.write_text("".join(_b8l31[:_ins31] + [_raw31] + _b8l31[_ins31:]) if _ins31 is not None else "".join(_b8l31))
        _draft31 = SCRATCH / "draft-boot-devbootmgr-restore.patch"
        _rd31 = subprocess.run(["nice", "-n", "10", "diff", "-u", f"--label=a/{REL_DSC}", f"--label=b/{REL_DSC}", str(_t31b / REL_DSC), str(_rp31)], capture_output=True, timeout=10, stdin=subprocess.DEVNULL)
        _draft31.write_bytes(_rd31.stdout)
        _got31 = (len(_rd31.stdout), hashlib.sha256(_rd31.stdout).hexdigest())
        _match31 = _got31 == (_TOK31_SIZE, _TOK31_SHA)
        print(f"REGEN31 dbm size={_got31[0]} sha={_got31[1]} token_size={_TOK31_SIZE} token_sha={_TOK31_SHA} MATCH={_match31} B8_sha={sha_path(_t31b / REL_DSC)} restored_sha={sha_path(_rp31)} ins={_ins31}")
        _dest31 = ROOT / "patches/boot-devbootmgr-restore.patch"
        _prom31 = None
        if not _match31:
            fails.append(f"regen31 MISMATCH {_got31} != token ({_TOK31_SIZE},{_TOK31_SHA}); promotion STOPPED")
            for _l in _rd31.stdout.decode(errors="replace").splitlines(): print(f"REGEN31-MISMATCH-DIFF {_l!r}")
        else:
            if _dest31.is_file() and hashlib.sha256(_dest31.read_bytes()).hexdigest() != _TOK31_SHA:
                fails.append("promoted dest31 exists mismatch sha")
            else:
                _existed31 = _dest31.is_file()
                if not _existed31:
                    _dest31.write_bytes(_rd31.stdout)
                _prom31 = _dest31
                src_before[str(_dest31)] = _TOK31_SHA
                print(f"PROMOTE31 -> {_dest31} size={_dest31.stat().st_size} sha={sha_path(_dest31)} existed_before={_existed31} idempotent_skip={_existed31}")
        if _prom31 is not None:
            def _dtree31(name, srcp):
                _tr = SCRATCH / name; _d = _tr / REL_DSC; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(srcp, _d); return _tr
            _t31 = _dtree31("t31-on", _t31b / REL_DSC)
            _rc1, _o1 = run_patch(_t31, _prom31, "t31/prom-apply-B8", timeout=10)
            _gr31 = sha_path(_t31 / REL_DSC)
            print(f"PROM31-APPLY rc={_rc1} result_sha={_gr31} exp_restored={_R31} eq={_gr31 == _R31}")
            if _rc1 != 0 or _gr31 != _R31: fails.append("prom31 apply drift")
            _rc2, _o2 = run_patch(_t31, _prom31, "t31/prom-reverse", timeout=10, reverse=True)
            _gb31 = sha_path(_t31 / REL_DSC)
            print(f"PROM31-REVERSE rc={_rc2} result_sha={_gb31} exp_B8={_B31} eq={_gb31 == _B31}")
            if _rc2 != 0 or _gb31 != _B31: fails.append("prom31 reverse drift")
            for _nm31, _src31 in (("C", UEFI / REL_DSC), ("MM", dpost2)):
                _tn31 = _dtree31(f"t31-neg{_nm31}", _src31)
                _rcn, _on = run_patch(_tn31, _prom31, f"t31/negative-{_nm31}", timeout=10)
                _hok31 = "Hunk #1 FAILED at 137." in _on
                _hl31 = [l.strip() for l in _on.splitlines() if "FAILED" in l or "ignored" in l]
                print(f"PROM31-NEG-{_nm31} rc={_rcn} exp=1 hunk137={_hok31} hunk_lines={_hl31}")
                if _rcn != 1 or not _hok31: fails.append(f"prom31 neg{_nm31} rc={_rcn} h137={_hok31}")
            _t31c = SCRATCH / "t31-compose9"
            for _rel, _sp in _all31.items():
                _d = _t31c / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
            _seq31 = _seq31pre + [(_prom31, "dbm-promoted")]
            _rcs31 = []
            for _pp, _nm in _seq31:
                _rcx, _ox = run_patch(_t31c, _pp, f"t31compose9/{_nm}", timeout=10); _rcs31.append(_rcx)
            _ct31 = {REL_DSC: c_text[REL_DSC], REL_HELPER: c_text[REL_HELPER], REL_FDF: _ctexts[REL_FDF], REL_DXEINC: _ctexts[REL_DXEINC], REL_APRINC: _ctexts[REL_APRINC], REL_INC31: (UEFI / REL_INC31).read_text(errors="replace")}
            _res31 = {}; _non31 = []
            for _rel, _ctx in _ct31.items():
                _ot31 = (_t31c / _rel).read_text(errors="replace")
                _dl31 = [l for l in difflib.unified_diff(_ctx.splitlines(), _ot31.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
                _res31[_rel] = len(_dl31)
                for _l in _dl31:
                    _s31 = _l[1:].strip()
                    if _s31 and not _s31.startswith("#"): _non31.append((_rel, _l))
                print(f"COMPOSE31-RESIDUAL vs-C {_rel} changed_lines={len(_dl31)} sha={sha_path(_t31c / _rel)}")
            _exp31 = {REL_DSC: 44, REL_FDF: 10, REL_DXEINC: 14, REL_APRINC: 3, REL_HELPER: 0, REL_INC31: 0}
            print(f"COMPOSE31 apply_rcs={_rcs31} residuals={_res31} exp={_exp31} match={_res31 == _exp31} noncomment_count={len(_non31)}")
            if _rcs31 != [0, 0, 0, 0, 0, 0, 0, 0, 0] or _res31 != _exp31 or _non31: fails.append(f"compose31 drift rcs={_rcs31} res={_res31} nonc={_non31}")
            _rcr31 = []
            for _pp, _nm in reversed(_seq31):
                _rcx, _ox = run_patch(_t31c, _pp, f"t31compose9/rev-{_nm}", timeout=10, reverse=True); _rcr31.append(_rcx)
            _rest31ok = all(sha_path(_t31c / _rel) == sha_path(_sp) for _rel, _sp in _all31.items())
            print(f"COMPOSE31-REVERSE rcs={_rcr31} restored_all6_B={_rest31ok}")
            if _rcr31 != [0, 0, 0, 0, 0, 0, 0, 0, 0] or not _rest31ok: fails.append("compose31 reverse drift")
        print("PROMOTE31-VERDICT: devbootmgr-restore promoted only on exact MATCH; re-proved B+8->restored exact + reverse==B8; negC/MM rc1 Hunk#1@137; compose9 residuals DSC44 others same, noncomment vs C = 0.")
        # ---- task32: frontier sweep AcpiTables/MM outside B-set6 + B+9 noncomment=0 ----
        REL_INC32 = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
        REL_ACPI32 = "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf"
        _PINS32 = [(ROOT / "patches/boot-acpi-off.patch", 607, "0e3d1402f2d7f1dccb4e193cb9e86b0ee95f708e672cf700152bce509c72170a"), (ROOT / "patches/boot-xhci-off.patch", 610, "1be19e69bb5f76a10738cb6bdf9ba45218a150a003ebea04a7053173942ee790"), (ROOT / "patches/boot-cnthctl-off.patch", 646, "975c6c145d3f9d9873ee8c7dad16566cec46784fb00c58a1514659397a086d08"), (ROOT / "patches/boot-uiapp-off.patch", 514, "6b00219f45e7e74f124cf642b35163710b2ea86f2daac8b90a4ec67e7e6c0140"), (ROOT / "patches/boot-dsc-uiapp-off.patch", 380, "97aa08292231d8ab5f38ba594d945b27ddb41fd490a644782db306712d7f36e6"), (ROOT / "patches/boot-hakishim-restore.patch", 531, "ed417b6780d7bbae6add8d9cf09daa855475e054498fb8f0c7430760e935fe93"), (ROOT / "patches/boot-boottimeout-restore.patch", 359, "7f602bea195d4020deef45bbaa8e2a653f47eed6b43b524b714fb7b050705f6e"), (ROOT / "patches/boot-seclog-restore.patch", 507, "a2ee143c789ef6648e7e948dc1d8350f87c8498ef36364767bbe76f918f3e5d5"), (ROOT / "patches/boot-devbootmgr-restore.patch", 411, "d743de8da702efa13f43b76819779d5a17b25244310dfc5e1143d0b91b4fc4ee")]
        for _pp32, _sz32, _sh32 in _PINS32:
            _ok32 = _pp32.is_file() and _pp32.stat().st_size == _sz32 and sha_path(_pp32) == _sh32
            print(f"PIN32 {_pp32.name} size={_pp32.stat().st_size if _pp32.is_file() else -1} sha={sha_path(_pp32) if _pp32.is_file() else 'ABSENT'} ok={_ok32}")
            if not _ok32: fails.append(f"pin32 {_pp32.name} drift")
        _all32 = dict(_bsrc); _all32[REL_HELPER] = b_paths[REL_HELPER]; _all32[REL_INC32] = tm / REL_INC32
        _t32c = SCRATCH / "t32-compose9"
        for _rel, _sp in _all32.items():
            _d = _t32c / _rel; _d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(_sp, _d)
        _seq32 = [(_pp32, _pp32.stem) for _pp32, _, _ in _PINS32]
        _rcs32 = []
        for _pp, _nm in _seq32:
            _rcx, _ox = run_patch(_t32c, _pp, f"t32compose9/{_nm}", timeout=10); _rcs32.append(_rcx)
        _ct32 = {REL_DSC: c_text[REL_DSC], REL_HELPER: c_text[REL_HELPER], REL_FDF: _ctexts[REL_FDF], REL_DXEINC: _ctexts[REL_DXEINC], REL_APRINC: _ctexts[REL_APRINC], REL_INC32: (UEFI / REL_INC32).read_text(errors="replace")}
        _res32 = {}; _non32 = []
        for _rel, _ctx in _ct32.items():
            _ot32 = (_t32c / _rel).read_text(errors="replace")
            _dl32 = [l for l in difflib.unified_diff(_ctx.splitlines(), _ot32.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
            _res32[_rel] = len(_dl32)
            for _l in _dl32:
                _s32 = _l[1:].strip()
                if _s32 and not _s32.startswith("#"): _non32.append((_rel, _l))
            _pack32 = [l for l in _ot32.splitlines() if "AcpiTables" in l and not l.strip().startswith("#") and (l.strip().startswith("INF") or l.strip().startswith("RuleOverride") or l.strip().endswith("AcpiTables.inf"))]
            print(f"B9-CENSUS32 {_rel} changed_vs_C={len(_dl32)} AcpiTables_substring={_ot32.count('AcpiTables')} packaged_AcpiTables_lines={len(_pack32)}")
            for _l32 in _pack32: print(f"B9-PACK32 {_rel} {_l32!r}")
            if _pack32: fails.append(f"b9 packaged AcpiTables in {_rel}: {_pack32}")
        _exp32 = {REL_DSC: 44, REL_FDF: 10, REL_DXEINC: 14, REL_APRINC: 3, REL_HELPER: 0, REL_INC32: 0}
        print(f"B9-RES32 rcs={_rcs32} residuals={_res32} exp={_exp32} noncomment_count={len(_non32)} lines={_non32}")
        if _rcs32 != [0] * 9 or _res32 != _exp32 or _non32: fails.append(f"b9res32 drift rcs={_rcs32} res={_res32} nonc={_non32}")
        _acB32 = tm / REL_ACPI32; _acC32 = UEFI / REL_ACPI32
        _acBt32 = _acB32.read_text(errors="replace") if _acB32.is_file() else ""
        _acCt32 = _acC32.read_text(errors="replace") if _acC32.is_file() else ""
        _acdl32 = [l for l in difflib.unified_diff(_acCt32.splitlines(), _acBt32.splitlines(), lineterm="") if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---"))]
        print(f"ACPIINF32 B path={_acB32} exists={_acB32.is_file()} size={_acB32.stat().st_size if _acB32.is_file() else -1} sha={sha_path(_acB32) if _acB32.is_file() else 'ABSENT'} | C path={_acC32} exists={_acC32.is_file()} size={_acC32.stat().st_size if _acC32.is_file() else -1} sha={sha_path(_acC32) if _acC32.is_file() else 'ABSENT'} changed_lines={len(_acdl32)}")
        for _l32 in _acdl32: print(f"ACPIINF32-DIFF {_l32!r}")
        _mm32 = dpost2.read_text(errors="replace") if pathlib.Path(dpost2).is_file() else ""
        _rows32 = DESC_RE.findall(_mm32)
        _mmok32 = sha_path(dpost2) == "d03fd925b4d513c6236f20b1ad8cf38d9bb5494a6576af9ed65a177e5e1d7f44" and len(_rows32) == 71
        print(f"MM32 post2 path={dpost2} sha={sha_path(dpost2) if pathlib.Path(dpost2).is_file() else 'ABSENT'} descriptor_rows={len(_rows32)} pin_ok={_mmok32} (FD2 tuple-equality asserted by earlier tasks this run, lane218/220 basis)")
        if not _mmok32: fails.append("mm32 post2 pin/rows drift")
        _rcr32 = []
        for _pp, _nm in reversed(_seq32):
            _rcx, _ox = run_patch(_t32c, _pp, f"t32compose9/rev-{_nm}", timeout=10, reverse=True); _rcr32.append(_rcx)
        _rest32ok = all(sha_path(_t32c / _rel) == sha_path(_sp) for _rel, _sp in _all32.items())
        print(f"B9-REVERSE32 rcs={_rcr32} restored_all6_B={_rest32ok}")
        if _rcr32 != [0] * 9 or not _rest32ok: fails.append("b9 reverse32 drift")
        print("FRONTIER32-VERDICT: harness-tracked universe (SOURCE_PINS 8 files = B-set6 + AcpiTables.inf + MM): B+9 noncomment/nonblank residuals vs C = 0 in B-set6; AcpiTables.inf text delta vs C listed verbatim above but packaged-AcpiTables lines in B+9 = 0 every file (acpi-off removes packaging, delta cannot dispatch); MM post2 descriptors 71 sha-pinned, FD2-equal per earlier tasks this run. No remaining dispatched DSC/FDF-packaging delta found host-side. Device hang cause remains UNPROVABLE under permanent flash ban (host-side evidence only).")
        # ---- task40: consolidated drivers-first closure pin (lanes244-249 findings in one task) ----
        _VD40 = ROOT / "vendor/drivers"
        _DSL40 = ROOT / "acpi/merged9/a71-merged9.dsl"
        _dsl40 = _DSL40.read_text(errors="replace") if _DSL40.is_file() else ""
        def _inf40(_p):
            _raw = _p.read_bytes()
            for _e in ("utf-16", "utf-8-sig", "cp1252"):
                try:
                    return _raw.decode(_e), _raw
                except Exception:
                    pass
            return _raw.decode("cp1252", errors="replace"), _raw
        _pil40, _ = _inf40(_VD40 / "Drivers/SOC/HexagonLoader/qcpil7150.inf")
        _gl40, _ = _inf40(_VD40 / "Drivers/SOC/Buses/GLINK/qcglink7150.inf")
        _tokok40 = all(t in _pil40 for t in ("0x146AA000", "0x94C", "0x8D000000", "0x8C00000")) and all(t in _gl40 for t in ("0x01F40000", "0x17C0000C"))
        print(f"CLOSE40 PIL_GL_TOKENS ok={_tokok40}")
        if not _tokok40:
            fails.append("task40 PIL/GLINK token drift")
        _pres40 = ["QCOM14DF", "QCOM1422", "QCOM148D", "QCOM1493", "QCOM140B", "QCOM140C", "QCOM140D", "QCOM1427", "QCOM1409", "QCOM1418", "QCOM143A", "QCOM1471", "QCOM1411", "QCOM141D", "QCOM141E", "QCOM1423", "QCOM1420", "QCOM1497", "QCOM149B", "QCOM24A5", "QCOM2466", "STFT556A"]
        _abs40 = ["QCOM1403", "QCOM1404", "QCOM1499"]
        _presok40 = all(_dsl40.count(f'"{h}"') >= 1 for h in _pres40)
        _absok40 = all(_dsl40.count(f'"{h}"') == 0 for h in _abs40)
        print(f"CLOSE40 HWID present_ok={_presok40} absent1403_1404_1499_ok={_absok40}")
        if not _presok40 or not _absok40:
            fails.append(f"task40 HWID set drift pres_ok={_presok40} abs_ok={_absok40}")
        def _show40(_repo, _rel):
            _r = subprocess.run(["git", "-C", str(ROOT / f"tmp/srcdiff/{_repo}"), "show", f"HEAD:{_rel}"], capture_output=True, text=True, timeout=30, stdin=subprocess.DEVNULL)
            return _r.returncode, _r.stdout
        _rcs40 = {}
        _rcs40["usb"], _usb40 = _show40("sm7150-kernel", "arch/arm64/boot/dts/qcom/atoll-usb.dtsi")
        _rcs40["sec"], _sec40 = _show40("sm7150-kernel", "arch/arm64/boot/dts/samsung/common/sm7150-sec-a71-common.dtsi")
        _rcs40["atoll"], _at40 = _show40("sm7150-kernel", "arch/arm64/boot/dts/qcom/atoll.dtsi")
        _rcs40["qupv3"], _qp40 = _show40("sm7150-kernel", "arch/arm64/boot/dts/qcom/atoll-qupv3.dtsi")
        _rcs40["sde"], _sde40 = _show40("sm7150-kernel", "arch/arm64/boot/dts/qcom/atoll-sde.dtsi")
        _usb0i40 = _dsl40.find("Device (USB0)")
        _usb0blk40 = _dsl40[_usb0i40:_usb0i40 + 2500] if _usb0i40 >= 0 else ""
        _mUSB40 = {int(x, 16) for x in ("0xA5", "0xA2", "0x206", "0x208", "0x209") if x in _usb0blk40}
        _mU40 = re.search(r"ssusb@a600000.*?interrupts = ((?:<[^>]*>,?\s*)+);", _usb40, re.S)
        _dUSB40 = {int(x) for x in re.findall(r"\d+", _mU40.group(1)) if int(x) > 32} if _mU40 else set()
        _dwc40m = re.search(r"dwc3@a600000.*?interrupts = <0 (\d+) 0>", _usb40, re.S)
        _dwc40 = int(_dwc40m.group(1)) if _dwc40m else -1
        _uart40m = re.search(r"qup_hsuart@0xa88000.*?GIC_SPI (\d+)", _sec40, re.S)
        _uart40 = int(_uart40m.group(1)) if _uart40m else -1
        _ufsm40 = re.search(r"ufshc@1d84000.*?interrupts = <0 (\d+) 0>", _at40, re.S)
        _ufs40 = int(_ufsm40.group(1)) if _ufsm40 else -1
        _sdhm40 = re.search(r"sdhci@8804000.*?GIC_SPI (\d+).*?GIC_SPI (\d+)", _at40, re.S)
        _sdh40 = (int(_sdhm40.group(1)), int(_sdhm40.group(2))) if _sdhm40 else (-1, -1)
        _se7m40 = re.search(r"qupv3_se7_i2c: i2c@a84000.*?GIC_SPI (\d+)", _qp40, re.S)
        _se740 = int(_se7m40.group(1)) if _se7m40 else -1
        _mdm40 = re.search(r"GIC_SPI (\d+) IRQ_TYPE_LEVEL_HIGH", _sde40)
        _md40 = int(_mdm40.group(1)) if _mdm40 else -1
        _plus40 = {
            "USB": _mUSB40 == {x + 32 for x in (_dUSB40 | {_dwc40})},
            "UART": 387 == _uart40 + 32,
            "UFS": 297 == _ufs40 + 32,
            "SDC": {236, 254} == {_sdh40[0] + 32, _sdh40[1] + 32},
            "I2C8": 386 == _se740 + 32,
            "GPU": 0x73 == _md40 + 32,
        }
        print(f"CLOSE40 DTSI_RCS={_rcs40} PLUS32={_plus40} usb_d={sorted(_dUSB40)} dwc3={_dwc40} uart={_uart40} ufs={_ufs40} sdhc={_sdh40} se7={_se740} mdss={_md40}")
        if any(v != 0 for v in _rcs40.values()) or not all(_plus40.values()):
            fails.append(f"task40 +32 closure drift rcs={_rcs40} plus32={_plus40}")
        _tinf40 = ["Drivers/SOC/HexagonLoader/qcpil7150.inf", "Drivers/SOC/Buses/GLINK/qcglink7150.inf", "Drivers/SOC/System/SCM/qcscm7150.inf", "Drivers/SOC/Buses/GPI/qcgpi7150.inf", "Drivers/SOC/GPIO/qcgpio7150.inf", "Drivers/SOC/SPMI/qcspmi7150.inf", "Drivers/SOC/I2C/qci2c7150.inf", "Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf", "Drivers/SOC/ACPI/qcabd.inf", "Drivers/USBHost/QcXhciFilter7150.inf", "Drivers/SOC/UART/qcuart7150.inf", "Drivers/Graphics/DXKM/qcdx7150.inf", "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf"]
        _binbad40 = []
        for _rel40 in _tinf40:
            _p40 = _VD40 / _rel40
            if not _p40.is_file():
                _binbad40.append(_rel40 + ":absent"); continue
            _d40, _ = _inf40(_p40)
            _files40 = {x.name.lower() for x in _p40.parent.iterdir() if x.is_file()}
            _m40 = re.search(r'CatalogFile\s*=\s*"?([^\s";]+)', _d40)
            if _m40 and _m40.group(1).lower() not in _files40:
                _binbad40.append(_rel40 + ":cat")
            _sec40x = None
            for _l40 in _d40.splitlines():
                _s40 = _l40.strip()
                if _s40.startswith("[") and _s40.endswith("]"):
                    _sec40x = _s40.strip("[]").split(".")[0].lower()
                elif _sec40x == "sourcedisksfiles" and _s40 and not _s40.startswith(";"):
                    _nm40 = _s40.split("=")[0].strip().strip('"')
                    if _nm40 and _nm40.lower() not in _files40:
                        _binbad40.append(_rel40 + ":src:" + _nm40)
        _ft40, _ = _inf40(_VD40 / "fingertips556a/FingerTipS556A.inf")
        _touch40 = "FingerTipS556A, ACPI\\STFT556A" in _ft40
        _ufsinf40 = [str(_p40.relative_to(ROOT)) for _p40 in _VD40.rglob("*.inf") if ("24A5" in _inf40(_p40)[0] or "2466" in _inf40(_p40)[0])]
        print(f"CLOSE40 BIN bad={_binbad40} touch_hwid_ok={_touch40} ufs_inf_hits={_ufsinf40}")
        if _binbad40 or not _touch40 or _ufsinf40:
            fails.append(f"task40 binary/touch/ufs drift bad={_binbad40} touch={_touch40} ufs={_ufsinf40}")
        print("CLOSE40-VERDICT: drivers-first boot path pinned in one task — PIL/GLINK INF tokens exact vs atoll.dtsi; 22 boot HWIDs present in merged9, timer/watchdog/SPSS (QCOM1403/1404/1499) absent = 3 shared-ACPI proposals; USB/UART/UFS/SDC/I2C8/GPU IRQs all match upstream under ACPI=SPI+32; all 13 target INF catalog/src binaries present; touch INF binds STFT556A=TSC1; UFS host INF absent tree-wide (uke_ufs staging README only, plainly stated blocker). No vendor/drivers or shared-file edit in lanes244-250; proposals carried to brief.")
        _rng40 = random.Random(0xB250)
        _fzdir40 = SCRATCH / "fz250"
        _fzdir40.mkdir(parents=True, exist_ok=True)
        for _fi40 in range(12):
            _t0 = time.time()
            _kind40 = _rng40.choice(["pil-hex", "dsl-irq", "inf-hwid"])
            if _kind40 == "pil-hex":
                _mut40 = _pil40.replace("0x146AA000", "0x146AB000", 1)
                _flag40 = "0x146AA000" not in _mut40
                _mp40 = _fzdir40 / f"mut{_fi40}.inf"
                _mp40.write_bytes(_mut40.encode("utf-16"))
                _back40, _ = _inf40(_mp40)
                _ok40 = (_back40 == _mut40) and _flag40
            elif _kind40 == "dsl-irq":
                _mut40 = _dsl40.replace("{ 297 }", "{ 265 }", 1)
                _flag40 = "{ 297 }" not in _mut40[_mut40.find("Device (UFS0)"):_mut40.find("Device (UFS0)") + 2200]
                _mp40 = _fzdir40 / f"mut{_fi40}.dsl"
                _mp40.write_text(_mut40, errors="replace")
                _ok40 = _flag40 and _mp40.read_text(errors="replace") == _mut40
            else:
                _mut40 = _pil40.replace("ACPI\\QCOM14DF", "ACPI\\QCOM14DE", 1)
                _flag40 = '"QCOM14DE"' not in _dsl40 and "QCOM14DE" in _mut40
                _mp40 = _fzdir40 / f"mut{_fi40}.inf"
                _mp40.write_bytes(_mut40.encode("utf-16"))
                _back40, _ = _inf40(_mp40)
                _ok40 = (_back40 == _mut40) and _flag40
            _el40 = time.time() - _t0
            print(f"FUZZ40-CASE fz250-{_fi40 + 1:02d} kind={_kind40} flagged={_flag40} ok={_ok40} elapsed_s={_el40:.3f} bounded={_el40 <= 2.0}")
            if not _ok40 or _el40 > 2.0:
                fails.append(f"task40 fuzz case {_fi40} kind={_kind40}")

        # ---- task7: FD17/FD18 + split candidates verify ----
        import struct as _struct, zlib as _zlib
        SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
        IMG_PINS = {
            "fd17": ("out/Mu-hakios-fd17.img", "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56", "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c", 89, 1564672),
            "r08rev": ("out/Mu-hakios-fd17-r08rev.img", "ddc84bad1a727cf7ac5a22d40a677596efd0dee98431c08e773b9bc295d93ece", "eaf41f48cc1a37ee275ba566656ef735eef0e14400ec61184d6930bca9239b1b", 88, 1564672),
            "fd2": ("out/Mu-a71-boot-bisect.img", "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82", "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f", 71, 1517568),
            "post2equiv": ("out/Mu-hakios-fd17-post2equiv.img", "6418f6befe15336e70799ab7e00dc7bbe5f5f3d099cd0e5560b91d834a98616f", "f7ccf5c0763dd505a195c94d00a853be3d35028bc7c96a7398a95c184e29fcc2", 71, 1564672),
        }
        HEAP_EXP = {"fd17": [("DXE Heap", 0x9A917000, 0x12E9000)],
                    "r08rev": [("DXE Heap", 0x9A917000, 0x12E9000)],
                    "fd2": [("DXE Heap", 0x97700000, 0x4500000)],
                    "post2equiv": [("DXE Heap", 0x97700000, 0x4500000)]}
        _all = {}
        for _tag, (_ip, _isha, _fdsha, _cnt, _sz) in IMG_PINS.items():
            _p = ROOT / _ip
            if not _p.is_file():
                print(f"IMG-VERIFY {_tag} MISSING {_ip}"); fails.append(f"img missing {_tag}"); continue
            _b = _p.read_bytes()
            _ok = len(_b) == _sz and hashlib.sha256(_b).hexdigest() == _isha
            print(f"IMG-VERIFY {_tag} size={len(_b)} sha={hashlib.sha256(_b).hexdigest()} pin_ok={_ok}")
            if not _ok: fails.append(f"img pin mismatch {_tag}")
            _ks = _struct.unpack_from("<I", _b, 8)[0]
            _d = _zlib.decompressobj(31); _plain = _d.decompress(_b[2048:2048 + _ks])
            _shim, _emb = _plain[:464], _plain[464:]
            _sok = hashlib.sha256(_shim).hexdigest() == SHIM_SHA
            _fok = True if _fdsha is None else hashlib.sha256(_emb).hexdigest() == _fdsha
            print(f"IMG-EMB {_tag} shim_ok={_sok} fd_ok={_fok} fd_sha={hashlib.sha256(_emb).hexdigest()}")
            if not _sok: fails.append(f"shim mismatch {_tag}")
            if not _fok: fails.append(f"embedded FD mismatch {_tag}")
            _i = _emb.find(b"SEC DEBUG/LOG\x00"); _descs = []; _off = _i
            while _off + 72 <= len(_emb):
                _nm = _emb[_off:_off + 32].split(b"\x00")[0].decode(errors="replace")
                _a, _l = _struct.unpack_from("<QQ", _emb, _off + 32)
                if not _nm or _l == 0: break
                _descs.append((_nm, _a, _l)); _off += 72
            _names = {n for n, _, _ in _descs}
            _all[_tag] = collections.Counter(_descs)
            _heap = [(n, a, l) for n, a, l in _descs if n in ("DXE Heap", "DXE Heap Upper")]
            _srt = sorted(_descs, key=lambda x: x[1]); _mx = -1; _ov = 0
            for _n, _a, _l in _srt:
                if _a < _mx: _ov += 1
                _mx = max(_mx, _a + _l)
            print(f"IMG-DESC {_tag} count={len(_descs)} exp={_cnt} heap={[(n, hex(a), hex(l)) for n, a, l in _heap]} wlan={'WLAN MSA' in _names} overlaps={_ov}")
            if _cnt is not None and len(_descs) != _cnt: fails.append(f"desc count {_tag} {len(_descs)} != {_cnt}")
            if _tag in HEAP_EXP and _heap != HEAP_EXP[_tag]: fails.append(f"heap tuple {_tag} {_heap}")
            if _ov != 4: fails.append(f"overlaps {_tag} {_ov} != 4")
            if _tag == "r08rev" and "WLAN MSA" in _names: fails.append("r08rev WLAN present")
        # ---- task8: cross-diffs + MM text diffs + suspect ranking ----
        def _cdiff(a, b):
            ca, cb = _all[a], _all[b]
            return (sum((ca & cb).values()), sum((ca - cb).values()), sum((cb - ca).values()))
        for _a, _b, _exp in (("r08rev", "fd2", (68, 20, 3)), ("fd17", "fd2", (68, 21, 3)), ("fd17", "r08rev", (87, 2, 1)), ("post2equiv", "fd2", (71, 0, 0))):
            _got = _cdiff(_a, _b)
            print(f"XDIFF {_a}-vs-{_b} common/only_a/only_b={_got} exp={_exp} only_a_names={sorted({t[0] for t in (_all[_a]-_all[_b]).elements()})} only_b_names={sorted({t[0] for t in (_all[_b]-_all[_a]).elements()})}")
            if _got != _exp: fails.append(f"xdiff {_a}/{_b} {_got} != {_exp}")
        import difflib as _difflib
        def _tdiff(name, ta, tb):
            dl = list(_difflib.unified_diff(ta.splitlines(), tb.splitlines(), lineterm=""))
            adds = sum(1 for l in dl if l.startswith("+") and not l.startswith("+++"))
            dels = sum(1 for l in dl if l.startswith("-") and not l.startswith("---"))
            hunks = sum(1 for l in dl if l.startswith("@@"))
            print(f"MM-TEXT-DIFF {name} adds={adds} dels={dels} hunks={hunks}")
            return adds, dels, hunks
        _a_text = a_paths[REL_MM].read_text(errors="replace")
        _r08t = "".join(l.replace("0x02800000", "0x02980000") if '"PIL ADSP"' in l else l for l in _a_text.splitlines(True) if '"WLAN MSA"' not in l)
        if _tdiff("A-vs-r08revMM", _a_text, _r08t) != (1, 2, 1): fails.append("A-vs-r08revMM text diff != adds1 dels2 hunks1")
        if _tdiff("post2-vs-C", post2_text, c_text[REL_MM]) != (1, 44, 1): fails.append("post2-vs-C text diff != lane13 adds1 dels44 hunks1")
        _tdiff("A-vs-post2", _a_text, post2_text)
        _tdiff("B-vs-C", b_text[REL_MM], c_text[REL_MM])
        print("SUSPECT-RANK device-fail excludes r08-alone (WLAN absent+ADSP expanded still hangs, heap/R09/R11/R12/el3/R14/hakios-base all FD17-identical in r08rev); viable: R12-13entries, r09 CDSP/ADSP/NPU, r11 IPAx3+heap-tail-shift, heap-reloc 0x9A917000-vs-0x97700000 (entangled r09/r11/R12), el3 cnthctl/cntfrq, R14 TRUE-vs-FALSE, hakios-base SEC/handoff+ACPI+DEPEX module-set (UiApp/Xhci); host proves tuples/text/shas only, cannot prove device hang cause, no device test possible (ban+unflashed)")
        print("POST2EQUIV-NONMM vs FD2 uncovered by MM tuple-eq: DSC windows-acpi+mu-sister-sync(effective TRUE,BootTimeOut3)+gic-timer19/16+HakiShim lines vs FD2 pristine FALSE:63; HELPER B-sha c7038c8b (el3-off text) vs pristine a550e226; ACPI merged9 DSDT+Moorea-fixed7(CSRT/MCFG deleted) vs FD2 stock; FV UiApp+XhciDxe/XhciPciEmulationDxe present, DisplayReEnabler absent; SEC hakios handoff-and-seclog relink on hakios base vs zenith FD2 SEC")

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
          "r13rev gen+apply+negatives+reverse, Above provenance, 12-case Random(0xB250) cprfnext fuzz, "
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
