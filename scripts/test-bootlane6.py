#!/usr/bin/env python3
"""BOOTLANE6 harness (stdlib only): prove two NEW suspect-revert patches on
FD17-state copies. Replays FD17 canonical steps 1-15 (fuzz=0, method from
scripts/test-bootlane5.py) on scratch copies under tmp/phase-bootlane6/ only,
then: (1) patches/a71pkg-r14-false.patch adds the FD2 PcdImageLargeAddressLoad
|FALSE line to the FD17-state a71.dsc copy (fuzz=0 rc0), negative control on
the FD2/pristine a71.dsc copy (already FALSE) rc!=0; (2) patches/el3-cnt-disable.patch
deletes exactly the 4-line el3 cntfrq_el0 block from the FD17-state
PlatformHelper.S copy (post el3-cnt-enable step13), negative control on the
pristine pre-el3 helper rc!=0; (3) r12rev + r14false + el3disable apply
sequentially fuzz=0 on one copy set (three distinct files, no combined-image
claim). --seed flips a context line of r14 and a deletion line of el3disable
in scratch patch copies; seeded positive applies must FAIL rc1. Scratch
removed in finally and verified absent. Reference trees read-only."""
import hashlib
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-bootlane6"
HAKIOS = pathlib.Path("/home/signalss/a71/hakios-devices/a71/uefi")
UEFI = pathlib.Path("/home/signalss/a71/uefi")
REL_MM = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
REL_DSC = "Platforms/Samsung/a71Pkg/a71.dsc"
REL_HELPER = "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"
HAKIOS_MM = HAKIOS / REL_MM
UEFI_MM = UEFI / REL_MM
HAKIOS_DSC = HAKIOS / REL_DSC
UEFI_DSC = UEFI / REL_DSC
UEFI_HELPER = UEFI / REL_HELPER
HAKIOS_HELPER = HAKIOS / REL_HELPER
DEC = UEFI / "Mu_Basecore/MdeModulePkg/MdeModulePkg.dec"
MAX_H = UEFI / "Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h"
PEI_C = UEFI / "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c"
R12REV = ROOT / "patches/a71pkg-memmap-r12rev.patch"
R14PATCH = ROOT / "patches/a71pkg-r14-false.patch"
EL3DIS = ROOT / "patches/el3-cnt-disable.patch"
FALSE_LINE = "  gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad|FALSE"
EL3_BLOCK = ["  mrs   x0, cntfrq_el0", "  cbnz  x0, 2f",
             "  ldr   x0, =19200000", "  msr   cntfrq_el0, x0"]
HEAP_LINE = '  {"DXE Heap", 0x9A917000, 0x012E9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},'
# pristine pins (BOOTLANE4/5)
PRISTINE_DSC = (5712, "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53")
PRISTINE_HELPER = (212, "a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8")
PRISTINE_MM = (9123, "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99")
# FD17-state pins (canonical replay steps 1-15; MM pin also BOOTLANE5)
FD17_MM = (13521, "9854437d23ee07c35adeb43a134c3b96fffaca91c0fb83aee9903cc1e2a45d3b")
FD17_DSC = (5415, "40e25882b5ebcda449aea22fa0c7eefcb7c89ad168b368f3c383e40256528d0d")
FD17_HELPER = (701, "2caf2056c6df35389b9c36490ed05b64c61224cae23d37e63d5ce0aec4dbb441")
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


def sha_path(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def lines_of(p):
    return pathlib.Path(p).read_text(errors="replace").splitlines()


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


def parse_patch(path):
    ls = pathlib.Path(path).read_text(errors="replace").splitlines()
    return ([l for l in ls if l.startswith(("--- ", "+++ "))],
            [l for l in ls if l.startswith("@@")],
            [l[1:] for l in ls if l.startswith("-") and not l.startswith("---")],
            [l[1:] for l in ls if l.startswith("+") and not l.startswith("+++")],
            ls)


def count_desc(text):
    s = text.index("gMemoryDescriptor[] = {")
    e = text.index("\n};", s)
    return sum(1 for l in text[s:e].splitlines() if l.strip().startswith('{"'))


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
    # pristine source pins (read-only reference trees, quoted paths)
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
    for p in (HAKIOS_DSC, UEFI_DSC, UEFI_HELPER, R12REV, R14PATCH, EL3DIS):
        src_before.setdefault(str(p), sha_path(p) if p.is_file() else None)
    print(f"HAKIOS-HELPER absent={not HAKIOS_HELPER.is_file()} path={HAKIOS_HELPER}")
    if HAKIOS_HELPER.is_file():
        fails.append("hakios PlatformHelper.S unexpectedly present")
    # FD2-era a71.dsc evidence: FALSE line + 2 neighbours (hakios == uefi copy)
    for label, p in (("hakios", HAKIOS_DSC), ("uefi", UEFI_DSC)):
        ls = lines_of(p)
        print(f"FD2-DSC {label} {p}:62={ls[61]!r} :63={ls[62]!r} :64={ls[63]!r} assign_count={ls.count(FALSE_LINE)}")
        if not (ls[61] == "  #" and ls[62] == FALSE_LINE and ls[63] == ""):
            fails.append(f"FD2 a71.dsc neighbours {label}")
    # pristine helper evidence
    hls = lines_of(UEFI_HELPER)
    print(f"PRISTINE-HELPER {UEFI_HELPER}:8={hls[7]!r} :9={hls[8]!r} :10={hls[9]!r} cntfrq_el0={pathlib.Path(UEFI_HELPER).read_text(errors='replace').count('cntfrq_el0')}")
    if not (hls[7] == "ASM_FUNC (PlatformAssemblyInitialize)" and hls[8] == "  // Nothing to do Here." and hls[9] == "  ret"):
        fails.append("pristine helper :8-10 mismatch")
    # DEC default TRUE (FD17 inherits it when no DSC override)
    if DEC.is_file():
        dline = lines_of(DEC)[1365]
        print(f"DEC {DEC}:1366={dline!r}")
        src_before[str(DEC)] = sha_path(DEC)
        if dline != "  gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad|TRUE|BOOLEAN|0x30001059":
            fails.append("DEC:1366 mismatch")
    # el3-enable patch: the 4 lines el3-disable deletes (patch lines 19-22)
    el3ls = lines_of(patch_paths["el3-cnt-enable"])
    print(f"EL3ENABLE {patch_paths['el3-cnt-enable']}:19={el3ls[18]!r} :20={el3ls[19]!r} :21={el3ls[20]!r} :22={el3ls[21]!r}")
    if [el3ls[18], el3ls[19], el3ls[20], el3ls[21]] != ["+  mrs   x0, cntfrq_el0", "+  cbnz  x0, 2f", "+  ldr   x0, =19200000", "+  msr   cntfrq_el0, x0"]:
        fails.append("el3-enable patch lines 19-22 mismatch")
    mu_ls = lines_of(patch_paths["mu-sister-sync"])
    print(f"MU-SISTER {patch_paths['mu-sister-sync']}:37={mu_ls[36]!r}")
    if mu_ls[36] != "-  gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad|FALSE":
        fails.append("mu-sister:37 mismatch")
    # NEW patch deliverables: parse only
    parsed = {}
    for label, p, want_heads, want_hunks in (
            ("r14false", R14PATCH, [f"--- a/{REL_DSC}", f"+++ b/{REL_DSC}"], ["@@ -60,6 +60,7 @@"]),
            ("el3disable", EL3DIS, [f"--- a/{REL_HELPER}", f"+++ b/{REL_HELPER}"], ["@@ -17,9 +17,5 @@"])):
        if not p.is_file():
            fails.append(f"{label} patch missing {p}")
            parsed[label] = ([], [], [], [], [])
            continue
        heads, hunks, dels, adds, raw = parse_patch(p)
        parsed[label] = (heads, hunks, dels, adds, raw)
        print(f"{label.upper()} size={p.stat().st_size} sha={sha_path(p)} heads={heads} hunks={hunks} deletions={dels} additions={adds}")
        if heads != want_heads:
            fails.append(f"{label} headers {heads}")
        if hunks != want_hunks:
            fails.append(f"{label} hunks {hunks}")
    if R14PATCH.is_file():
        _h, _u, rdels, radds, rraw = parsed["r14false"]
        # addition index in raw patch; immediate context neighbours must be FD2 :62/:64 verbatim
        ai = rraw.index("+" + FALSE_LINE)
        prev_ctx, next_ctx = rraw[ai - 1][1:], rraw[ai + 1][1:]
        print(f"R14-CTX prev={prev_ctx!r} (FD2 {HAKIOS_DSC}:62) added={FALSE_LINE!r} (FD2 :63) next={next_ctx!r} (FD2 :64)")
        if radds != [FALSE_LINE] or rdels != []:
            fails.append(f"r14false adds/dels {radds}/{rdels}")
        if prev_ctx != "  #" or next_ctx != "":
            fails.append("r14false immediate neighbours != FD2 :62/:64")
    if EL3DIS.is_file():
        _h, _u, edels, eadds, _r = parsed["el3disable"]
        if edels != EL3_BLOCK or eadds != []:
            fails.append(f"el3disable dels/adds {edels}/{eadds}")
    # seed copies (scratch only); positives use seeded patches when --seed
    r14_pos, el3_pos = R14PATCH, EL3DIS
    if seed and R14PATCH.is_file() and EL3DIS.is_file():
        shutil.rmtree(SCRATCH, ignore_errors=True)
        sd = SCRATCH / "seedpatch"
        sd.mkdir(parents=True, exist_ok=True)
        s14 = sd / "a71pkg-r14-false.seed.patch"
        raw14 = R14PATCH.read_bytes().replace(b"# DDR Memory", b"# DDR MemoriX", 1)
        assert raw14 != R14PATCH.read_bytes(), "r14 seed flip had no effect"
        s14.write_bytes(raw14)
        s3 = sd / "el3-cnt-disable.seed.patch"
        raw3 = EL3DIS.read_bytes().replace(b"-  mrs   x0, cntfrq_el0", b"-  mrs   x0, cntfrq_el9", 1)
        assert raw3 != EL3DIS.read_bytes(), "el3 seed flip had no effect"
        s3.write_bytes(raw3)
        r14_pos, el3_pos = s14, s3
        print(f"SEED r14={s14} el3={s3} (positive applies must FAIL rc1)")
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
        # FD17-state zero-states from replay (a71.dsc IS touched: windows-acpi + mu-sister)
        fd17_dsc_p, fd17_helper_p, fd17_mm_p = tm / REL_DSC, tm / REL_HELPER, tm / REL_MM
        for label, pth, pin in (("DSC", fd17_dsc_p, FD17_DSC), ("HELPER", fd17_helper_p, FD17_HELPER), ("MM", fd17_mm_p, FD17_MM)):
            got = (pth.stat().st_size, sha_path(pth)) if pth.is_file() else (-1, "ABSENT")
            print(f"FD17-{label} size={got[0]} sha={got[1]} pin={pin} copy={pth}")
            if got != pin:
                fails.append(f"FD17-state {label} drift {got} != {pin}")
        fd17_dsc = fd17_dsc_p.read_text(errors="replace")
        fd17_dsc_ls = fd17_dsc.splitlines()
        fd17_helper = fd17_helper_p.read_text(errors="replace")
        fd17_helper_ls = fd17_helper.splitlines()
        print(f"ZERO-BASIS replay (not pristine): pristine DSC sha={PRISTINE_DSC[1][:12]} assign x{lines_of(UEFI_DSC).count(FALSE_LINE)} -> FD17 DSC assign x{fd17_dsc_ls.count(FALSE_LINE)} token-PcdImageLargeAddressLoad x{fd17_dsc.count('PcdImageLargeAddressLoad')} (comment {fd17_dsc_ls[57]!r} at copy :58)")
        print(f"FD17-DSC-COPY {fd17_dsc_p}:60={fd17_dsc_ls[59]!r} :61={fd17_dsc_ls[60]!r} :62={fd17_dsc_ls[61]!r} :63={fd17_dsc_ls[62]!r} :64={fd17_dsc_ls[63]!r} :65={fd17_dsc_ls[64]!r}")
        if fd17_dsc_ls.count(FALSE_LINE) != 0:
            fails.append("FD17 DSC FALSE assignment present (expected x0)")
        if fd17_dsc.count("PcdImageLargeAddressLoad") != 1:
            fails.append(f"FD17 DSC token count {fd17_dsc.count('PcdImageLargeAddressLoad')} != 1 (comment only)")
        print(f"FD17-HELPER-COPY {fd17_helper_p}:19={fd17_helper_ls[18]!r} :20={fd17_helper_ls[19]!r} :21={fd17_helper_ls[20]!r} :22={fd17_helper_ls[21]!r} :23={fd17_helper_ls[22]!r} :24={fd17_helper_ls[23]!r} cntfrq_el0={fd17_helper.count('cntfrq_el0')}")
        if fd17_helper_ls[19:23] != EL3_BLOCK:
            fails.append(f"FD17 helper lines20-23 != el3 block: {fd17_helper_ls[19:23]}")
        if fd17_helper.count("cntfrq_el0") != 2:
            fails.append(f"FD17 helper cntfrq_el0 count {fd17_helper.count('cntfrq_el0')} != 2")
        # ---- positive R14 on FD17-state DSC copy ----
        tp14 = SCRATCH / "pos-r14"
        d14 = tp14 / REL_DSC
        d14.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(fd17_dsc_p, d14)
        rc14, out14 = run_patch(tp14, r14_pos, "pos/r14false")
        print(f"R14-POS-RC {rc14}")
        if seed:
            if rc14 == 0:
                fails.append("seed: r14 positive unexpectedly rc0")
            else:
                print("SEED-R14 positive failed as required")
        else:
            if rc14 != 0:
                fails.append(f"r14 positive rc {rc14} != 0")
            for bad in ("FAILED", "offset", "fuzz"):
                if bad in out14:
                    fails.append(f"r14 pos output contains {bad!r}")
            post14 = d14.read_text(errors="replace") if d14.is_file() else ""
            post14_ls = post14.splitlines()
            hits = [i + 1 for i, l in enumerate(post14_ls) if l == FALSE_LINE]
            print(f"R14-POST {d14}:63={post14_ls[62]!r} assign_hits={hits} token_count={post14.count('PcdImageLargeAddressLoad')} sha={sha_path(d14) if d14.is_file() else 'ABSENT'}")
            if hits != [63] or post14_ls[62] != FALSE_LINE:
                fails.append(f"r14 post FALSE line hits {hits} != [63]")
            want14 = fd17_dsc_ls[:62] + [FALSE_LINE] + fd17_dsc_ls[62:]
            if post14_ls != want14:
                fails.append("r14 post != FD17 DSC + FALSE inserted after line62")
        # ---- positive el3-disable on FD17-state helper copy ----
        tp3 = SCRATCH / "pos-el3"
        d3 = tp3 / REL_HELPER
        d3.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(fd17_helper_p, d3)
        rc3, out3 = run_patch(tp3, el3_pos, "pos/el3disable")
        print(f"EL3-POS-RC {rc3}")
        if seed:
            if rc3 == 0:
                fails.append("seed: el3 positive unexpectedly rc0")
            else:
                print("SEED-EL3 positive failed as required")
        else:
            if rc3 != 0:
                fails.append(f"el3 positive rc {rc3} != 0")
            for bad in ("FAILED", "offset", "fuzz"):
                if bad in out3:
                    fails.append(f"el3 pos output contains {bad!r}")
            post3 = d3.read_text(errors="replace") if d3.is_file() else ""
            post3_ls = post3.splitlines()
            label_hits = [i + 1 for i, l in enumerate(post3_ls) if l == "ASM_FUNC (PlatformAssemblyInitialize)"]
            print(f"EL3-POST {d3} cntfrq_el0={post3.count('cntfrq_el0')} 19200000={post3.count('19200000')} label_hits={label_hits} label_line={post3_ls[7]!r} sha={sha_path(d3) if d3.is_file() else 'ABSENT'}")
            if post3.count("cntfrq_el0") != 0:
                fails.append(f"el3 post cntfrq_el0 {post3.count('cntfrq_el0')} != 0")
            if post3.count("19200000") != 0:
                fails.append("el3 post 19200000 present")
            if label_hits != [8] or post3.count("PlatformAssemblyInitialize") != 1:
                fails.append(f"el3 post label hits {label_hits} != [8] x1")
            if post3_ls != fd17_helper_ls[:19] + fd17_helper_ls[23:]:
                fails.append("el3 post != FD17 helper minus exactly lines20-23")
        # ---- negative control R14 on FD2-state (pristine, already FALSE) DSC ----
        tn14 = SCRATCH / "neg-r14"
        n14 = tn14 / REL_DSC
        n14.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(UEFI_DSC, n14)
        rcn14, outn14 = run_patch(tn14, R14PATCH, "neg/r14false-on-FD2DSC")
        first14 = next((l for l in outn14.splitlines() if "FAILED" in l or "offset" in l), "NONE")
        print(f"R14-NEG-RC {rcn14} src={UEFI_DSC} first={first14!r}")
        if rcn14 == 0:
            fails.append("r14 negative control rc == 0 (expected !=0)")
        if first14 == "NONE":
            fails.append("r14 negative: no FAILED/offset line recorded")
        if n14.is_file() and sha_path(n14) != PRISTINE_DSC[1]:
            fails.append("r14 negative copy changed despite failed patch")
        # ---- negative control el3-disable on pristine pre-el3 helper ----
        tn3 = SCRATCH / "neg-el3"
        n3 = tn3 / REL_HELPER
        n3.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(UEFI_HELPER, n3)
        rcn3, outn3 = run_patch(tn3, EL3DIS, "neg/el3disable-on-pristine")
        first3 = next((l for l in outn3.splitlines() if "FAILED" in l or "offset" in l), "NONE")
        print(f"EL3-NEG-RC {rcn3} src={UEFI_HELPER} first={first3!r}")
        if rcn3 == 0:
            fails.append("el3 negative control rc == 0 (expected !=0)")
        if first3 == "NONE":
            fails.append("el3 negative: no FAILED/offset line recorded")
        if n3.is_file() and sha_path(n3) != PRISTINE_HELPER[1]:
            fails.append("el3 negative copy changed despite failed patch")
        # ---- sequential interaction on one copy set (3 distinct files) ----
        print("SEQ-BASIS patches touch 3 distinct files: MemoryMapLib.c (r12rev), a71.dsc (r14false), PlatformHelper.S (el3disable); no combined-image claim")
        ts = SCRATCH / "seq"
        for rel, srcp in ((REL_MM, fd17_mm_p), (REL_DSC, fd17_dsc_p), (REL_HELPER, fd17_helper_p)):
            dst = ts / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(srcp, dst)
        seq_rcs = []
        for tag, pp in (("r12rev", R12REV), ("r14false", r14_pos), ("el3disable", el3_pos)):
            rc, _out = run_patch(ts, pp, f"seq/{tag}")
            seq_rcs.append(rc)
        print(f"SEQ-RCS r12rev={seq_rcs[0]} r14false={seq_rcs[1]} el3disable={seq_rcs[2]}")
        if not seed:
            if seq_rcs != [0, 0, 0]:
                fails.append(f"sequential rcs {seq_rcs} != [0,0,0]")
            else:
                mm_t = (ts / REL_MM).read_text(errors="replace")
                dsc_t = (ts / REL_DSC).read_text(errors="replace")
                h_t = (ts / REL_HELPER).read_text(errors="replace")
                print(f"SEQ-POST desc={count_desc(mm_t)} heap={'yes' if HEAP_LINE in mm_t.splitlines() else 'no'} dsc_assign={dsc_t.splitlines().count(FALSE_LINE)} helper_cntfrq={h_t.count('cntfrq_el0')} label={h_t.count('PlatformAssemblyInitialize')}")
                if count_desc(mm_t) != 76 or HEAP_LINE not in mm_t.splitlines():
                    fails.append("seq MM post != 76 descriptors / heap line missing")
                if dsc_t.splitlines().count(FALSE_LINE) != 1 or h_t.count("cntfrq_el0") != 0 or h_t.count("PlatformAssemblyInitialize") != 1:
                    fails.append("seq DSC/helper post markers wrong")
        else:
            print("SEED-SEQ seeded rcs recorded above; overall seed run must FAIL rc1")
            fails.append(f"seed proof: seeded positive/seq rcs r14={rc14} el3={rc3} seq={seq_rcs} (seed run fails by design)")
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
    print("checks: canonical 1-15 replay fuzz0 rcs, FD17 zero-state pins (DSC/helper/MM), "
          "r14 adds FD2 FALSE only (neighbours FD2:62/:64), el3 deletes exactly 4 lines, "
          "positives fuzz0 rc0 + post markers, negatives rc!=0 first FAILED recorded, "
          "sequential r12rev->r14->el3 rc table (distinct files), sources/new-patches re-hash, scratch absent")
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
