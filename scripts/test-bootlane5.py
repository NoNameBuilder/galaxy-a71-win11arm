#!/usr/bin/env python3
"""BOOTLANE5 harness (stdlib only): R12-only revert patch proof.

Replays FD17 canonical patch steps 1-15 (fuzz=0) on scratch copies only
under tmp/phase-bootlane5/, identifies the 13 R12 entry lines added by
the memmap-reserved2 step from the replay diff, validates
patches/a71pkg-memmap-r12rev.patch (changed lines = exactly those 13
deletions), applies it fuzz=0 to an FD17-state copy (89 -> 76 descriptors,
DXE Heap line byte-identical), and applies it to the pristine 71-entry
hakios-base copy as a negative control (rc != 0). No audit file is read
or required. Never forced. Scratch removed in finally.
--seed flips one deletion-line base in a scratch copy of the revert
patch; the seeded positive apply must FAIL rc1.
Descriptor count method: lines between the gMemoryDescriptor[] = {
opening line and the closing ^}; line whose stripped form starts
with {" .
"""
import difflib
import hashlib
import pathlib
import re
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-bootlane5"
REL_MM = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
HAKIOS_MM = pathlib.Path("/home/signalss/a71/hakios-devices/a71/uefi") / REL_MM
UEFI = pathlib.Path("/home/signalss/a71/uefi")
UEFI_MM = UEFI / REL_MM
MAX_H = UEFI / "Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h"
PEI_C = UEFI / "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c"
R12REV = ROOT / "patches/a71pkg-memmap-r12rev.patch"
HEAP_LINE = '  {"DXE Heap", 0x9A917000, 0x012E9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},'
FD17_SHA = "9854437d23ee07c35adeb43a134c3b96fffaca91c0fb83aee9903cc1e2a45d3b"
FD17_SIZE = 13521
PRISTINE_SHA = "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99"
PRISTINE_SIZE = 9123
EXPECTED_R12 = [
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
# tag: (patch file, sha256, size B) -- BUGLESSLANE4 pins, steps 1-15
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
# rel -> (size, sha) or None=absent pristine; MM base taken from hakios clone
SOURCE_PINS = {
    "Platforms/Samsung/a71Pkg/a71.dsc": (5712, "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53"),
    "Platforms/Samsung/a71Pkg/a71.fdf": (4596, "1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f"),
    "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf": None,
    "Platforms/Samsung/a71Pkg/Include/DXE.inc": (5078, "80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3"),
    "Platforms/Samsung/a71Pkg/Include/APRIORI.inc": (4526, "44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a"),
    REL_MM: (PRISTINE_SIZE, PRISTINE_SHA),
    "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S": (212, "a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8"),
    "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc": (20259, "8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132"),
}
DESC_RE = re.compile(r'^\s*\{"([^"]+)", (0x[0-9A-Fa-f]+), (0x[0-9A-Fa-f]+), .*?\b(Reserv|Conv)\b.*\},?\s*$')


def sha_path(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def count_desc(text):
    s = text.index("gMemoryDescriptor[] = {")
    e = text.index("\n};", s)
    return sum(1 for l in text[s:e].splitlines() if l.strip().startswith('{"'))


def heap_raw_lines(text):
    return [l for l in text.splitlines(True) if l.strip().startswith('{"DXE Heap",')]


def run_patch(tree, patch_path, tag):
    cmd = ["nice", "-n", "10", "patch", "--batch", "--fuzz=0", "-p1",
           "-d", str(tree), "-i", str(pathlib.Path(patch_path).resolve())]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=10,
                       stdin=subprocess.DEVNULL)
    out = r.stdout + r.stderr
    print(f"APPLY {tag} rc={r.returncode} fuzz=0")
    for line in out.splitlines():
        print(f"  | {line}")
    return r.returncode, out


def parse_r12rev(path):
    lines = pathlib.Path(path).read_text(errors="replace").splitlines()
    heads = [l for l in lines if l.startswith(("--- ", "+++ "))]
    hunks = [l for l in lines if l.startswith("@@")]
    dels = [l[1:] for l in lines if l.startswith("-") and not l.startswith("---")]
    adds = [l[1:] for l in lines if l.startswith("+") and not l.startswith("+++")]
    ctx = [l for l in lines if l.startswith(" ")]
    return heads, hunks, dels, adds, ctx


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    print(f"SEED {seed}")
    # pins: canonical patches
    patch_paths = {}
    for tag, (fname, pin, size) in PATCH_PINS.items():
        p = ROOT / "patches" / fname
        patch_paths[tag] = p
        ok = p.is_file() and sha_path(p) == pin and p.stat().st_size == size
        print(f"PATCH-SHA {tag} {fname} size={p.stat().st_size if p.is_file() else -1} sha={sha_path(p) if p.is_file() else 'ABSENT'} pin_ok={ok}")
        if not ok:
            fails.append(f"patch pin mismatch {tag}")
    # pins: pristine targets (hakios clone MM == uefi MM) + uefi targets
    src_before = {}
    for rel, pin in SOURCE_PINS.items():
        sp = HAKIOS_MM if rel == REL_MM else UEFI / rel
        if pin is None:
            print(f"SOURCE-SHA {rel} ABSENT pristine (new file, step 1 creates)")
            if sp.is_file():
                fails.append(f"source {rel} unexpectedly present pristine")
            src_before[str(sp)] = None
        else:
            ok = sp.is_file() and (sp.stat().st_size, sha_path(sp)) == pin
            print(f"SOURCE-SHA {rel} size={sp.stat().st_size if sp.is_file() else -1} sha={sha_path(sp) if sp.is_file() else 'ABSENT'} pin_ok={ok} src={sp}")
            if not ok:
                fails.append(f"source pin mismatch {rel}")
            src_before[str(sp)] = sha_path(sp) if sp.is_file() else None
    if not (UEFI_MM.is_file() and sha_path(UEFI_MM) == sha_path(HAKIOS_MM)):
        fails.append("hakios clone MM != uefi MM")
    else:
        print(f"MM-CLONE-EQ hakios={HAKIOS_MM} uefi={UEFI_MM} sha={sha_path(HAKIOS_MM)}")
    # MAX128 cap + ARRAY_SIZE lines (quoted file:line; uefi/clone trees read-only)
    for path, lineno, want in [
            (HAKIOS_MM, 122, "  *MemoryDescriptorCount = ARRAY_SIZE (gMemoryDescriptor);"),
            (MAX_H, 11, "#define MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128"),
            (PEI_C, 50, "  ASSERT (MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT);")]:
        got = path.read_text(errors="replace").splitlines()[lineno - 1] if path.is_file() else "ABSENT"
        print(f"CAP-SRC {path}:{lineno}: {got!r}")
        src_before[str(path)] = sha_path(path) if path.is_file() else None
        if got != want:
            fails.append(f"cap/array line mismatch {path}:{lineno}")
    print("ARITHMETIC 89-13=76; MAX128 cap: MemoryDescriptorCount-1 < 128 (MemoryInitPei.c:50), def 128 (MemoryMapLib.h:11); ARRAY_SIZE(gMemoryDescriptor) (hakios MemoryMapLib.c:122) returns table size, so 89 and 76 both <=128")
    if not (89 - 13 == 76 and 89 <= 128 and 76 <= 128):
        fails.append("descriptor arithmetic vs MAX128")
    # r12rev deliverable: parse only, no audit token required
    if not R12REV.is_file():
        fails.append(f"r12rev patch missing {R12REV}")
        heads = hunks = dels = adds = ctx = []
    else:
        print(f"R12REV size={R12REV.stat().st_size} sha={sha_path(R12REV)} path={R12REV}")
        heads, hunks, dels, adds, ctx = parse_r12rev(R12REV)
        print(f"R12REV heads={heads} hunks={hunks} deletions={len(dels)} additions={len(adds)} context={len(ctx)}")
        src_before[str(R12REV)] = sha_path(R12REV)
        if heads != [f"--- a/{REL_MM}", f"+++ b/{REL_MM}"]:
            fails.append(f"r12rev headers {heads}")
        if hunks != ["@@ -43,16 +43,6 @@", "@@ -64,9 +54,6 @@"]:
            fails.append(f"r12rev hunks {hunks}")
        if dels != EXPECTED_R12:
            fails.append("r12rev deletions != expected R12 13 lines")
        if adds != []:
            fails.append(f"r12rev additions not empty: {adds}")
        if HEAP_LINE in dels:
            fails.append("r12rev deletes heap line")
    # seed copy (scratch only) of the revert patch, used for positive apply
    pos_patch = R12REV
    if seed and R12REV.is_file():
        shutil.rmtree(SCRATCH, ignore_errors=True)
        seed_dir = SCRATCH / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        flipped = seed_dir / "a71pkg-memmap-r12rev.seed.patch"
        raw = R12REV.read_bytes().replace(b'-  {"DRAM Above Kernel", 0xA2B00000', b'-  {"DRAM Above Kernel", 0xA2B00001', 1)
        assert raw != R12REV.read_bytes(), "seed flip had no effect"
        flipped.write_bytes(raw)
        pos_patch = flipped
        print(f"SEED flipped r12rev copy at {flipped} (positive apply must FAIL rc1)")
        _h, _u, sdels, sadds, _c = parse_r12rev(flipped)
        if sdels == EXPECTED_R12:
            fails.append("seed: seeded deletions still match expected (seed ineffective)")
        else:
            print(f"SEED deletions differ from expected at first: {sdels[0] if sdels else None!r}")
    # ---- replay canonical steps 1-15 on scratch main tree ----
    try:
        shutil.rmtree(SCRATCH, ignore_errors=True) if not seed else None
        tm = SCRATCH / "main"
        for rel in SOURCE_PINS:
            dst = tm / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            sp = HAKIOS_MM if rel == REL_MM else UEFI / rel
            if sp.is_file():
                shutil.copyfile(sp, dst)
            else:
                print(f"COPY ABSENT-NEW {rel}")
        r12_before = r12_after = None
        rcs, outs = [], {}
        for tag in CANONICAL:
            if tag == "memmap-reserved2":
                r12_before = (tm / REL_MM).read_text(errors="replace")
            rc, out = run_patch(tm, patch_paths[tag], f"main/{tag}")
            rcs.append(rc)
            outs[tag] = out
            if tag == "memmap-reserved2":
                r12_after = (tm / REL_MM).read_text(errors="replace")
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
        # R12 lines from replay diff (before/after reserved2 step)
        diff = list(difflib.unified_diff(r12_before.splitlines(), r12_after.splitlines(), lineterm=""))
        r12_diff = [l[1:] for l in diff if l.startswith("+") and not l.startswith("+++")
                    and l[1:].strip().startswith('{"')]
        print(f"R12-REPLAY-DIFF count={len(r12_diff)}")
        for i, l in enumerate(r12_diff, 1):
            m = DESC_RE.match(l)
            parsed = m.groups() if m else ("?", "?", "?", "?")
            print(f"R12 {i}: name={parsed[0]!r} base={parsed[1]} size={parsed[2]} type={parsed[3]} line={l!r}")
        if r12_diff != EXPECTED_R12:
            fails.append(f"R12 replay diff != expected 13 entries (got {len(r12_diff)})")
        res = sum(1 for l in r12_diff if DESC_RE.match(l) and DESC_RE.match(l).group(4) == "Reserv")
        conv = sum(1 for l in r12_diff if DESC_RE.match(l) and DESC_RE.match(l).group(4) == "Conv")
        print(f"R12-CLASSES Reserv={res} Conv={conv}")
        if (res, conv) != (6, 7):
            fails.append(f"R12 classes Reserv/Conv {res}/{conv} != 6/7")
        # FD17-state = main tree MemoryMapLib.c after canonical steps 1-15
        fd17_path = tm / REL_MM
        fd17_text = fd17_path.read_text(errors="replace")
        fd17_sha, fd17_size = sha_path(fd17_path), fd17_path.stat().st_size
        drift = "MATCH" if (fd17_sha, fd17_size) == (FD17_SHA, FD17_SIZE) else "DRIFT"
        print(f"FD17-STATE size={fd17_size} sha={fd17_sha} vs BUGLESSLANE4-preFD18-token size={FD17_SIZE} sha={FD17_SHA} drift={drift}")
        if drift == "DRIFT":
            fails.append("FD17-state sha/size drift vs BUGLESSLANE4 token")
        pre_count = count_desc(fd17_text)
        print("COUNT-METHOD pre stripped-startswith-{count=" + str(pre_count))
        if pre_count != 89:
            fails.append(f"FD17 descriptor count {pre_count} != 89")
        pristine_text = HAKIOS_MM.read_text(errors="replace")
        print(f"COUNT pristine hakios={count_desc(pristine_text)} path={HAKIOS_MM}")
        if count_desc(pristine_text) != 71:
            fails.append("pristine descriptor count != 71")
        pre_heap = heap_raw_lines(fd17_text)
        print(f"HEAP-PRE lines={pre_heap!r}")
        if pre_heap != [HEAP_LINE + "\n"]:
            fails.append("FD17 heap raw line mismatch")
        # ---- positive: apply r12rev fuzz=0 to FD17-state copy ----
        tp = SCRATCH / "pos"
        dst = tp / REL_MM
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(fd17_path, dst)
        rc_pos, out_pos = run_patch(tp, pos_patch, "pos/r12rev")
        print(f"POS-RC {rc_pos}")
        for bad in ["FAILED", "offset", "fuzz"]:
            if bad.lower() in out_pos.lower():
                fails.append(f"pos output contains {bad!r} (not clean fuzz0)")
                print(f"POS-UNCLEAN token={bad!r}")
        if rc_pos != 0:
            fails.append(f"pos r12rev rc {rc_pos} != 0")
        post_text = dst.read_text(errors="replace") if dst.is_file() else ""
        post_count = count_desc(post_text) if post_text else -1
        print(f"COUNT-POST {post_count} (required 76 = 89-13)")
        if post_count != 76:
            fails.append(f"post descriptor count {post_count} != 76")
        post_heap = heap_raw_lines(post_text)
        print(f"HEAP-POST lines={post_heap!r}")
        def line_shas(raw_list):
            return [(hashlib.sha256(l.encode()).hexdigest(),
                     hashlib.sha256(l.rstrip("\n").encode()).hexdigest()) for l in raw_list]
        print(f"HEAP-SHA pre (with-newline,without-newline)={line_shas(pre_heap)}")
        print(f"HEAP-SHA post (with-newline,without-newline)={line_shas(post_heap)}")
        if post_heap != pre_heap:
            fails.append("heap line not byte-identical pre/post")
        if rc_pos == 0:
            for e in EXPECTED_R12:
                if e in post_text.splitlines():
                    fails.append(f"R12 line still present post: {e!r}")
            if post_text.splitlines() != [l for l in fd17_text.splitlines() if l not in EXPECTED_R12]:
                fails.append("post text != FD17 text minus exactly the 13 R12 lines")
        # ---- negative control: pristine pre-R12 copy ----
        tn = SCRATCH / "neg"
        ndst = tn / REL_MM
        ndst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(HAKIOS_MM, ndst)
        rc_neg, out_neg = run_patch(tn, R12REV, "neg/r12rev-on-pristine")
        print(f"NEG-RC {rc_neg} src={HAKIOS_MM}")
        if rc_neg == 0:
            fails.append("negative control rc == 0 (expected !=0)")
        failed_lines = [l for l in out_neg.splitlines() if "FAILED" in l]
        first_failed = failed_lines[0] if failed_lines else "NONE"
        rej = tn / (REL_MM + ".rej")
        rej_text = rej.read_text(errors="replace") if rej.is_file() else ""
        rej_hunks = [l for l in rej_text.splitlines() if l.startswith("@@")]
        first_rej_hunk = rej_hunks[0] if rej_hunks else "NONE"
        print(f"NEG-FIRST-FAILED {first_failed!r}")
        print(f"NEG-FIRST-HUNK {first_rej_hunk!r} rej={rej}")
        if first_failed != "Hunk #1 FAILED at 43.":
            fails.append(f"negative first FAILED {first_failed!r} != 'Hunk #1 FAILED at 43.'")
        if first_rej_hunk != "@@ -43,16 +43,6 @@":
            fails.append(f"negative first rej hunk {first_rej_hunk!r} != '@@ -43,16 +43,6 @@'")
        if ndst.is_file() and sha_path(ndst) != PRISTINE_SHA:
            fails.append("negative copy changed despite failed patch")
        if ndst.is_file() and count_desc(ndst.read_text(errors="replace")) != 71:
            fails.append("negative copy count != 71")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH-CLEANED present={SCRATCH.exists()}")
    if SCRATCH.exists():
        fails.append("scratch still present after cleanup")
    for path_s, before in src_before.items():
        p = pathlib.Path(path_s)
        now = sha_path(p) if p.is_file() else None
        if now != before:
            fails.append(f"source changed by harness: {p}")
    for tag, (fname, pin, _z) in PATCH_PINS.items():
        p = ROOT / "patches" / fname
        if p.is_file() and sha_path(p) != pin:
            fails.append(f"patch changed by harness: {tag}")
    if R12REV.is_file() and src_before.get(str(R12REV)) not in (None, sha_path(R12REV)):
        fails.append("r12rev patch changed by harness")
    print("checks: canonical 1-15 fuzz0 rcs/offsets, R12 replay-diff 13 entries (6 Reserv/7 Conv), "
          "FD17-state sha/size vs BUGLESSLANE4 token, counts 71/89/76 by stated method, "
          "r12rev headers/hunks/deletions-only, pos fuzz0 clean rc0, heap byte-identical + sha, "
          "negative rc!=0 first FAILED/hunk, MAX128/ARRAY_SIZE lines, sources+patches re-hash, scratch absent")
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
