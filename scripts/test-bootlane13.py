#!/usr/bin/env python3
"""BOOTLANE13 harness: post2 (B+r13rev+above-restore) vs C full-diff characterization. Tuple equality (name,base,size,type), text diff hunk/comment classification, @@-33 comment-block provenance search in patches/*.patch. Uses existing r13rev/above-restore patches read-only; writes NO patch files. Fuzz Random(0xB13) mutated post2 tuple-equality stability. --seed flips identical 71->70 FAIL rc1. Scratch tmp/phase-bootlane13 cleaned+absent. No builds/device/QEMU/network/git."""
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
SCRATCH = ROOT / "tmp/phase-bootlane13"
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
        # ---- task1: rebuild post (r13rev) + post2 (above-restore, existing patch read-only) ----
        R13REV = ROOT / "patches/a71pkg-memmap-r13rev.patch"
        ABOVE_PATCH = ROOT / "patches/a71pkg-memmap-above-restore.patch"
        POST_SHA = "1361159fd68e30f4be6b30e2533e564c527a4512638a2b92748899df7f765760"
        POST2_SHA = "d03fd925b4d513c6236f20b1ad8cf38d9bb5494a6576af9ed65a177e5e1d7f44"
        C_SHA = sha_path(c_paths[REL_MM])
        B_SHA = sha_path(b_paths[REL_MM])
        print(f"PATCHES-READONLY r13rev_sha={sha_path(R13REV) if R13REV.is_file() else 'ABSENT'} above_sha={sha_path(ABOVE_PATCH) if ABOVE_PATCH.is_file() else 'ABSENT'}")

        def fresh_mm(name, src):
            tr = SCRATCH / name
            d = tr / REL_MM
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, d)
            return tr, d

        tpost, dpost = fresh_mm("post", b_paths[REL_MM])
        prc, _ = run_patch(tpost, R13REV, "post/r13rev", timeout=10)
        post_sha = sha_path(dpost) if dpost.is_file() else "ABSENT"
        print(f"POST rc={prc} sha={post_sha} token_ok={post_sha == POST_SHA}")
        if prc != 0 or post_sha != POST_SHA:
            fails.append(f"post rebuild rc={prc} sha_ok={post_sha == POST_SHA}")
        tpost2, dpost2 = fresh_mm("post2", dpost)
        arc, _ = run_patch(tpost2, ABOVE_PATCH, "post2/above-restore", timeout=10)
        post2_sha = sha_path(dpost2) if dpost2.is_file() else "ABSENT"
        post2_text = dpost2.read_text(errors="replace") if dpost2.is_file() else ""
        print(f"POST2 rc={arc} sha={post2_sha} token_ok={post2_sha == POST2_SHA} B_sha={B_SHA} C_sha={C_SHA}")
        if arc != 0 or post2_sha != POST2_SHA:
            fails.append(f"post2 rebuild rc={arc} sha_ok={post2_sha == POST2_SHA}")
        if B_SHA != "a7fd2fa6cbe73799b89592def229c279437d54d586dbbdca9abd5e814e78f7ce":
            fails.append("B sha drift vs lane11 token")
        if C_SHA != "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99":
            fails.append("C sha drift vs token")
        # ---- task2: tuple-level equality post2 vs C (name,base,size,type) ----
        def parse_typed(text):
            out = []
            for l in text.splitlines():
                if l.strip().startswith('{"'):
                    body = l.strip().rstrip(",}").strip()
                    if body.startswith("{"):
                        body = body[1:]
                    parts = [x.strip() for x in body.split(",")]
                    try:
                        nm = parts[0].strip('"')
                        out.append((nm, int(parts[1], 16), int(parts[2], 16), parts[6] if len(parts) > 6 else "?"))
                    except Exception:
                        out.append((None, None, None, "?"))
            return out

        def tuple_diff(t1, t2):
            c1, c2 = collections.Counter(t1), collections.Counter(t2)
            ident = sum((c1 & c2).values())
            return ident, list((c1 - c2).elements()), list((c2 - c1).elements())

        p2_tuples = parse_typed(post2_text)
        c_tuples_t = parse_typed(c_text[REL_MM])
        ident, only_p2, only_c = tuple_diff(p2_tuples, c_tuples_t)
        expect_ident = 70 if seed else 71
        print(f"TUPLE-EQ method=(name,base,size,type) comma-field parse; post2={len(p2_tuples)} C={len(c_tuples_t)} identical={ident} (expected->{expect_ident}) only_post2={len(only_p2)} only_C={len(only_c)}")
        for t in only_p2[:10]:
            print(f"TUPLE-DIFF post2-only name={t[0]!r} base=0x{t[1]:08X} size=0x{t[2]:08X} type={t[3]!r}")
        for t in only_c[:10]:
            print(f"TUPLE-DIFF C-only name={t[0]!r} base=0x{t[1]:08X} size=0x{t[2]:08X} type={t[3]!r}")
        p2_names = {t[0] for t in p2_tuples}
        c_names_t = {t[0] for t in c_tuples_t}
        print(f"NAME-DIFF missing_vs_C={sorted(c_names_t - p2_names)} extra_vs_C={sorted(p2_names - c_names_t)}")
        if any(t[0] is None for t in p2_tuples + c_tuples_t):
            fails.append("unparsable typed descriptor in post2/C")
        if ident != expect_ident:
            fails.append(f"identical tuples {ident} != expected {expect_ident}")
        if sorted(c_names_t - p2_names) != [] or sorted(p2_names - c_names_t) != []:
            fails.append("name-set diff post2 vs C nonzero")
        # ---- task3: full text diff post2->C, hunks classified ----
        print("DIFF-RULE comment line = stripped content startswith '//' or '#' (MM file convention //)")
        fr = subprocess.run(["nice", "-n", "10", "diff", "-u", f"--label=post2/{REL_MM}", f"--label=C/{REL_MM}",
                             str(dpost2), str(c_paths[REL_MM])],
                            capture_output=True, text=True, timeout=10, stdin=subprocess.DEVNULL)
        flines = fr.stdout.splitlines()
        hunks = []
        cur = None
        for l in flines:
            if l.startswith("@@"):
                cur = {"header": l, "plus": [], "minus": []}
                hunks.append(cur)
            elif cur is not None and l.startswith("+") and not l.startswith("+++"):
                cur["plus"].append(l)
            elif cur is not None and l.startswith("-") and not l.startswith("---"):
                cur["minus"].append(l)
        print(f"TEXTDIFF rc={fr.returncode} hunks={len(hunks)} total_diff_lines={len(flines)}")
        for i, h in enumerate(hunks[:20], 1):
            def cls(lines):
                cm = sum(1 for l in lines if l[1:].strip().startswith("//") or l[1:].strip().startswith("#"))
                return cm, len(lines) - cm
            pc, pk = cls(h["plus"])
            mc, mk = cls(h["minus"])
            print(f"HUNK {i} {h['header']!r} plus_comment={pc} plus_code={pk} minus_comment={mc} minus_code={mk}")
        all_plus = [l for h in hunks for l in h["plus"]]
        all_minus = [l for h in hunks for l in h["minus"]]
        tot_pc = sum(1 for l in all_plus if l[1:].strip().startswith("//") or l[1:].strip().startswith("#"))
        tot_mc = sum(1 for l in all_minus if l[1:].strip().startswith("//") or l[1:].strip().startswith("#"))
        print(f"TEXTDIFF-CLASS adds={len(all_plus)} (comment={tot_pc} code={len(all_plus) - tot_pc}) dels={len(all_minus)} (comment={tot_mc} code={len(all_minus) - tot_mc})")
        for l in all_plus:
            print(f"TEXTDIFF-ADD-VERBATIM {l!r}")
        for i, l in enumerate(all_minus[:10], 1):
            print(f"TEXTDIFF-DEL-SAMPLE {i}: {l!r}")
        if fr.returncode not in (0, 1):
            fails.append(f"text diff rc {fr.returncode}")
        # ---- task4: @@ -33,61 region provenance via distinctive substring search ----
        region = next((h for h in hunks if h["header"].startswith("@@ -33,")), None)
        if region is not None:
            reg_mc = sum(1 for l in region["minus"] if l[1:].strip().startswith("//"))
            reg_pc = sum(1 for l in region["plus"] if l[1:].strip().startswith("//"))
            print(f"REGION33 header={region['header']!r} post2_side_minus_comment={reg_mc} C_side_plus_comment={reg_pc} minus_total={len(region['minus'])} plus_total={len(region['plus'])}")
            # distinctive substring: longest minus comment line's stripped text (first 48 chars)
            cand_lines = [l[1:].strip() for l in region["minus"] if l[1:].strip().startswith("//")]
            probe = ""
            if cand_lines:
                longest = max(cand_lines, key=len)
                probe = longest[2:].strip()[:48]
            print(f"REGION33-PROBE substring={probe!r} len={len(probe)}")
            patch_files_now = sorted((ROOT / "patches").glob("*.patch"))
            hits = []
            if probe:
                for pf in patch_files_now:
                    if probe in pf.read_text(errors="replace"):
                        hits.append(pf.name)
            print(f"REGION33-PROVENANCE scope={len(patch_files_now)} patches/*.patch hits={hits[:5]} hit_count={len(hits)}")
            if not hits:
                print("REGION33-PROVENANCE x0: distinctive substring absent from all patch files")
        else:
            print("REGION33 no @@ -33 hunk (recorded)")
            fails.append("no @@ -33 region hunk in post2->C diff")
        # ---- task5: fuzz Random(0xB13) mutated post2 copies, tuple-equality stable ----
        print(f"FUZZ-BASELINE verbatim identical={ident} post2_tuples={len(p2_tuples)} C_tuples={len(c_tuples_t)} only_post2={len(only_p2)} only_C={len(only_c)} hunks={len(hunks)} adds={len(all_plus)} dels={len(all_minus)}")
        rng = random.Random(0xB13)
        ref_tuples = c_tuples_t
        post2_lines = post2_text.splitlines()
        comment_idxs = [i for i, l in enumerate(post2_lines) if l.strip().startswith("//")]
        desc_idxs = [i for i, l in enumerate(post2_lines) if l.strip().startswith('{"')]
        cases = []
        for j in range(12):
            mut = list(post2_lines)
            if j % 2 == 0:
                li = rng.choice(comment_idxs)
                mut[li] = mut[li] + " #fz"
                cases.append((f"fz-{j + 1:02d}", mut, f"comment-edit line{li + 1}"))
            else:
                li = rng.choice(desc_idxs)
                m = DESC_RE.search(mut[li])
                old_t = m.group(2) if rng.random() < 0.5 else m.group(3)
                new_t = old_t[:-1] + ("1" if old_t[-1] != "1" else "2")
                mut[li] = mut[li].replace(old_t, new_t, 1)
                cases.append((f"fz-{j + 1:02d}", mut, f"tuple-swap line{li + 1} {new_t}"))
        print(f"FUZZ-CASES total={len(cases)} rng=Random(0xB13)={0xB13}")
        violations = []
        diffs_recorded = []
        fuzz_t0 = time.time()
        for case_id, mut, detail in cases:
            ct0 = time.time()
            try:
                mt = parse_typed("\n".join(mut))
                mi, mo_p, mo_c = tuple_diff(mt, ref_tuples)
                dt = time.time() - ct0
                total_diff = len(mo_p) + len(mo_c)
                diffs_recorded.append(total_diff)
                ok = dt <= 2 and total_diff <= 4
                print(f"FUZZ-CASE {case_id} {detail} identical={mi} tuple_diff_total={total_diff} elapsed_s={dt:.3f} stable={ok}")
                if dt > 2:
                    violations.append(f"{case_id} >2s/case")
                if total_diff > 4:
                    violations.append(f"{case_id} tuple_diff {total_diff} > bound4")
            except Exception as exc:
                print(f"FUZZ-CASE {case_id} {detail} EXCEPTION {exc!r}")
                violations.append(f"{case_id} exception {exc!r}")
        fuzz_wall = time.time() - fuzz_t0
        print(f"FUZZ-SUMMARY cases={len(cases)} violations={len(violations)} tuple_diffs={diffs_recorded} wall_s={fuzz_wall:.2f}")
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
          "r13rev gen+apply+negatives+reverse, Above provenance, 12-case Random(0xB13) post2 tuple fuzz, "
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
