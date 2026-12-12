#!/usr/bin/env python3
"""BUGLESSLANE9 harness (stdlib only): binary-step provenance, steps 16/18
copy sha-equality + step17 iasl generation attempt, on scratch copies.

Basis quoted from scripts/test-buglesslane8.py (itself lane6/lane7/lane4):
PATCHES/SOURCE_PINS/POST_SHA for the canonical 15, MM/DSC pre-FD18
(post-step15) pins, SCRIPT_STEPS verbatim (extracted live from lane8).
Steps 1-15 patch-files replayed forward (nice -n 10 patch --batch --fuzz=0)
on copies in tmp/phase-buglesslane9/ only; reference trees + patches/
read-only. Then, on that same post-step15 copy set, in numeric order:
step16 copies the 7 acpi/moorea-fixed/*.aml into the scratch Moorea dest,
step17 runs `iasl -vw 6035` on a scratch copy of the post-step15 DSL and
places the generated .aml at the scratch DSDT.aml dest, step18 copies the
2 vendor .efi into the scratch Binaries dest. Per-file src sha256+size vs
dest sha256+size asserted (7/7, 2/2). No new patch file is created for any
binary step; existing patches untouched. --seed flips one byte in the
first step16 scratch dest copy -> src/dest sha drift -> rc1. Default run
removes scratch; post-cleanup run -> PASS rc0, scratch absent.
"""
import hashlib
import pathlib
import re
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-buglesslane9"
LANE8_SCRIPT = ROOT / "scripts/test-buglesslane8.py"
LANE4_AUDIT = ROOT / "BUGLESSLANE4-AUDIT.md"
PATCHDIR = ROOT / "patches"
GITIGNORE = ROOT / ".gitignore"
# lane6 verbatim pre-FD18 tokens = post-step15 state (where steps 16-18 insert)
MM_PRE_FD18 = (13937, "8e35e293d3a50e4746f997a801fe40dfc182a407b9c83714081d65d84ef68121")
DSC_PRE_FD18 = (6006, "c81bb8cb17b09c27bef11a920eeb1b2a0a1a52fc72aa1cc6157a9122d1c659b9")

MM_REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
DSC_REL = "Platforms/Samsung/a71Pkg/a71.dsc"
INF_REL = "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf"
PH_REL = "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"
DSL_REL = "acpi/merged9/a71-merged9.dsl"
FDF_REL = "Platforms/Samsung/a71Pkg/a71.fdf"
DXE_REL = "Platforms/Samsung/a71Pkg/Include/DXE.inc"
APRIORI_REL = "Platforms/Samsung/a71Pkg/Include/APRIORI.inc"
DSCINC_REL = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"

MOOREA_SRC_DIR = ROOT / "acpi/moorea-fixed"
MOOREA_DEST_ROOT_LIVE = UEFI / "Silicium-ACPI/Silicon/Qualcomm/Moorea"
MOOREA_DEST_REL = "Silicium-ACPI/Silicon/Qualcomm/Moorea"
DSDT_DEST_ROOT_LIVE = UEFI / "Silicium-ACPI/Platforms/Samsung/a71"
DSDT_DEST_REL = "Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml"
REPO_AML = ROOT / "acpi/merged9/a71-merged9.aml"
VENDOR_BIN = ROOT / "vendor/dwc3-host/Binaries"
BINARIES_DEST_ROOT_LIVE = UEFI / "Binaries/a71"

# tag: (patch file, sha256, size B, target rels, hunk headers) -- lane8 verbatim, canonical 15
PATCHES = {
    "windows-acpi": ("a71pkg-windows-acpi.patch", "ce60346abdc8709cf97e85901acb4e33d088b0cea3d5a58f5da63100e79949e2", 3205,
                     [DSC_REL, "Platforms/Samsung/a71Pkg/a71.fdf", INF_REL],
                     ["@@ -127,27 +127,19 @@", "@@ -83,8 +83,7 @@", "@@ -93,10 +92,10 @@", "@@ -0,0 +1,19 @@"]),
    "mu-sister-sync": ("a71pkg-mu-sister-sync.patch", "c128c0c7cbf8b3bc166d27769d16072257f52c65d46c95a944e718b1e4719088", 2070,
                      [DSC_REL], ["@@ -43,24 +43,23 @@"]),
    "fv-trim-fix": ("a71pkg-fv-trim-fix.patch", "700a42e7a4687d3f9927d5ab56055f4055562c46ea5a437799514a67e2466655", 1879,
                   ["Platforms/Samsung/a71Pkg/Include/DXE.inc", "Platforms/Samsung/a71Pkg/Include/APRIORI.inc"],
                   ["@@ -65,6 +65,8 @@", "@@ -80,6 +80,8 @@"]),
    "moorea-fixed-acpi": ("a71pkg-moorea-fixed-acpi.patch", "25ba56211301223f7bff7a4057539c6db62152d6660b9925c2ca9505678432b9", 377,
                         [INF_REL], ["@@ -9,11 +9,9 @@"]),
    "memmap-msa": ("a71pkg-memmap-msa.patch", "2e08f24a0113d4b3f183e98ace2e413960dcd1137bde4e82b3f0432e1e9016ef", 1523,
                 [MM_REL], ["@@ -45,7 +45,14 @@"]),
    "memmap-fwregions": ("a71pkg-memmap-fwregions.patch", "f288505573cb79b05a948d78c46617f43ca21d975e408e97eff9a006e35bb16a", 2363,
                        [MM_REL], ["@@ -45,14 +45,19 @@"]),
    "memmap-reserved": ("a71pkg-memmap-reserved.patch", "8c76122e3894f82930642e41c1e4389038ede05fef61deac47ef8c1381308dfd", 1715,
                       [MM_REL], ["@@ -63,7 +63,18 @@"]),
    "memmap-reserved2": ("a71pkg-memmap-reserved2.patch", "9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67", 3579,
                        [MM_REL], ["@@ -33,14 +33,40 @@"]),
    "gic-timer-fix-regen": ("a71pkg-gic-timer-fix.patch.fuzz0.patch", "d884a39680793468f8837f129bc9921e4910fa18435d571c00b9a3ff4c7a15f3", 721,
                            [DSC_REL], ["@@ -64,2 +64,14 @@"]),
    "memmap-modem": ("a71pkg-memmap-modem.patch", "b4226ed27318134ddcd1d597660526bcf5c6d68efb505b1baa902c1b44f34fcd", 1108,
                   [MM_REL], ["@@ -44,6 +44,12 @@"]),
    "memmap-heap-fix": ("memmap-heap-fix.patch", "aefa63a1627be680f698fa01b7ec878b886b55d5fa3b4535e153b56a7d187975", 1282,
                      [MM_REL], ["@@ -94,7 +94,13 @@"]),
    "memmap-heap2-fix-regen": ("memmap-heap2-fix.patch.fuzz0.patch", "b321bd78363d700545e74161331345329b64b0bc848ca5ab750459536754fe35", 724,
                               [MM_REL], ["@@ -108,2 +108,8 @@"]),
    "el3-cnt-enable": ("el3-cnt-enable.patch", "408a7a2bb00c932bbe7d78d9b2b6eb863d6317cd1fe1836122dea804e07200a2", 809,
                     [PH_REL], ["@@ -6,5 +6,20 @@"]),
    "xhci-input": ("a71pkg-xhci-input.patch", "4e8377851fad15b5beb689997bf2507141dfff8de13bbcf2a4513b91bb1acbdb", 5581,
                 ["Platforms/Samsung/a71Pkg/Include/DXE.inc",
                  "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"],
                 ["@@ -96,5 +96,17 @@", "@@ -506,5 +506,6 @@"]),
    "dwc3-host": ("a71pkg-dwc3-host.patch", "aeda9ee006456ee875fbc4f9579525a5384d14af2b78c119def3bb8514dfb6fb", 4448,
                ["Platforms/Samsung/a71Pkg/Include/DXE.inc", "Platforms/Samsung/a71Pkg/Include/APRIORI.inc"],
                ["@@ -82,6 +82,8 @@", "@@ -67,6 +67,8 @@"]),
}
CANONICAL = ["windows-acpi", "mu-sister-sync", "fv-trim-fix", "moorea-fixed-acpi",
             "memmap-msa", "memmap-fwregions", "memmap-reserved", "memmap-reserved2",
             "gic-timer-fix-regen", "memmap-modem", "memmap-heap-fix", "memmap-heap2-fix-regen",
             "el3-cnt-enable", "xhci-input", "dwc3-host"]
SCRIPT_STEPS = [  # lane8 verbatim
    "16 moorea-fixed AML step (acpi/moorea-fixed/*.aml) -> Silicium-ACPI/Silicon/Qualcomm/Moorea/*.aml",
    "17 merged9 DSDT step (acpi/merged9/a71-merged9.dsl, iasl -vw 6035) -> Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml",
    "18 DWC3 vendor step (vendor/dwc3-host/Binaries/) -> uefi Binaries/a71 drivers",
]
SOURCE_PINS = {  # lane8 verbatim subset: pristine preimage pins (None = absent pristine)
    DSC_REL: (5712, "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53"),
    FDF_REL: (4596, "1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f"),
    INF_REL: None,
    DXE_REL: (5078, "80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3"),
    APRIORI_REL: (4526, "44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a"),
    MM_REL: (9123, "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99"),
    PH_REL: (212, "a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8"),
    DSCINC_REL: (20259, "8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132"),
}
DSL_PIN = (161533, "c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b")
POST15_PINS = {  # post-step15 pins: MM/DSC = lane6 pre-FD18; other 6 untouched by FD18-cont = lane8 POST_SHA
    MM_REL: MM_PRE_FD18,
    DSC_REL: DSC_PRE_FD18,
    FDF_REL: (4580, "ded3248ad1be533e263bee12992d8742a184221341505937eed83a48178b19eb"),
    INF_REL: (464, "ca6a0f430be9379c7237ff1a5aa7327d9b50df20b65efef20f5da0d7f48aef63"),
    DXE_REL: (6169, "d8595cc10651b5496ffa541c7e877d889f2e6a93e166f23c68625db6c4c4f71d"),
    APRIORI_REL: (4813, "aa1c1842ffc87d4005051d816e0d38de5d1dc78499b9d7a13af419f4af26d5a7"),
    PH_REL: (701, "2caf2056c6df35389b9c36490ed05b64c61224cae23d37e63d5ce0aec4dbb441"),
    DSCINC_REL: (20302, "b1528cda16235f31b7550b86a54c5273267aa6a9ba614514b934cabd6399e29e"),
}
TARGET_RELS = sorted({rel for (_f, _s, _z, files, _h) in PATCHES.values() for rel in files})


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def pin_of(p):
    return (p.stat().st_size, sha(p)) if p.is_file() else None


def fmt_pin(pin):
    return "ABSENT" if pin is None else f"size={pin[0]} sha={pin[1]}"


def src_path(rel):
    return ROOT / rel if rel.startswith("acpi/") else UEFI / rel


def scope(tag, path, files, hunks):
    fails = []
    if not path.is_file():
        return [f"{tag}: patch missing {path}"]
    lines = path.read_bytes().decode(errors="replace").splitlines()
    if not any(l.startswith("--- a/") for l in lines):
        return [f"{tag}: no --- a/ header"]
    start = next(i for i, l in enumerate(lines) if l.startswith("--- a/"))
    want = []
    for rel in files:
        want += [f"--- a/{rel}", f"+++ b/{rel}"]
    got = [l for l in lines[start:] if l.startswith(("--- a/", "+++ b/"))]
    if got != want:
        fails.append(f"{tag}: headers {got} != {want}")
    if [l for l in lines if l.startswith("@@")] != hunks:
        fails.append(f"{tag}: hunks mismatch")
    return fails


def run_patch(tree, patch_path, tag):
    cmd = ["nice", "-n", "10", "patch", "--batch", "--fuzz=0", "-p1", "-d", str(tree),
           "-i", str(pathlib.Path(patch_path).resolve())]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=10, stdin=subprocess.DEVNULL)
    out = r.stdout + r.stderr
    print(f"APPLY {tag} rc={r.returncode} fuzz=0")
    for line in out.splitlines():
        print(f"  | {line}")
    return r.returncode, out


def extract_lane8_script_steps(fails):
    """Extract SCRIPT_STEPS literals verbatim from scripts/test-buglesslane8.py."""
    if not LANE8_SCRIPT.is_file():
        fails.append(f"lane8 script missing: {LANE8_SCRIPT}")
        return []
    lines = LANE8_SCRIPT.read_text(errors="replace").splitlines()
    out, inside = [], False
    for l in lines:
        if l.startswith("SCRIPT_STEPS = ["):
            inside = True
            continue
        if inside:
            if l.strip() == "]":
                break
            s = l.strip()
            if s.startswith('"') and s.endswith('",'):
                out.append(s[1:-2])
    print(f"EXTRACT lane8 SCRIPT_STEPS count={len(out)}")
    for s in out:
        print(f"STEP-DEF {s}")
    if out != SCRIPT_STEPS:
        fails.append(f"lane8 SCRIPT_STEPS drift: {out} != lane9 basis {SCRIPT_STEPS}")
    if len(out) != 3:
        fails.append(f"lane8 SCRIPT_STEPS count {len(out)} != 3")
    return out


def is_binary(p):
    return b"\x00" in pathlib.Path(p).read_bytes()[:4096]


def ls_names(p, cap=20):
    if not p.is_dir():
        return "ABSENT"
    names = sorted(x.name for x in p.iterdir())
    return f"count={len(names)} {names[:cap]}"


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    print(f"TARGETS15 {len(TARGET_RELS)} {TARGET_RELS}")
    if seed:
        print("SEED-ARMED flip one byte in first step16 scratch dest copy after cp -> src/dest drift -> FAIL expected")

    # .gitignore exception note, lines 14-16 live
    if GITIGNORE.is_file():
        gl = GITIGNORE.read_text(errors="replace").splitlines()
        for i in (14, 15, 16):
            print(f"GITIGNORE-L{i} {gl[i - 1] if i <= len(gl) else '<missing>'}")
    else:
        fails.append(f".gitignore missing: {GITIGNORE}")

    # --- Task 1: SCRIPT_STEPS 16/17/18 verbatim from lane8 + source-tree roots ---
    steps_def = extract_lane8_script_steps(fails)
    amls_src = sorted(MOOREA_SRC_DIR.glob("*.aml")) if MOOREA_SRC_DIR.is_dir() else []
    efi_src = sorted(VENDOR_BIN.rglob("*.efi")) if VENDOR_BIN.is_dir() else []
    root_checks = [
        (16, MOOREA_SRC_DIR, MOOREA_DEST_ROOT_LIVE, f"src-glob=acpi/moorea-fixed/*.aml count={len(amls_src)}"),
        (17, ROOT / "acpi/merged9", DSDT_DEST_ROOT_LIVE,
         f"src=acpi/merged9/a71-merged9.dsl exists={(ROOT / DSL_REL).is_file()}"),
        (18, VENDOR_BIN, BINARIES_DEST_ROOT_LIVE, f"src-rglob=vendor/dwc3-host/Binaries/**/*.efi count={len(efi_src)}"),
    ]
    for nn, src_root, dest_root, note in root_checks:
        exists = src_root.is_dir()
        print(f"STEP{nn}-SOURCE-ROOT {src_root} exists={exists} ls: {ls_names(src_root) if exists else 'ABSENT'} {note}")
        if not exists:
            print(f"SKIP STEP{nn} SOURCE-ROOT-MISSING path={src_root}")
            fails.append(f"step{nn}: source root missing {src_root}")
        print(f"STEP{nn}-DEST-ROOT-LIVE {dest_root} exists={dest_root.is_dir()} ls: {ls_names(dest_root) if dest_root.is_dir() else 'ABSENT'}")
        if nn == 17 and not dest_root.is_dir():
            print("STEP17-DEST-ROOT-NOTE pristine UEFI dest root absent; scratch dest dir is created by step1 INF patch in work copy (asserted there)")
    if len(steps_def) == 3:
        for needle, step_text in [("acpi/moorea-fixed/*.aml", steps_def[0]),
                                  ("iasl -vw 6035", steps_def[1]), ("acpi/merged9/a71-merged9.dsl", steps_def[1]),
                                  ("vendor/dwc3-host/Binaries/", steps_def[2])]:
            if needle not in step_text:
                fails.append(f"quoted step missing {needle!r}: {step_text}")

    # --- 15 patch pins + headers/hunks on originals (patches/ read-only) ---
    patch_paths = {}
    for tag, (fname, pin, size, files, hunks) in PATCHES.items():
        p = ROOT / "patches" / fname
        patch_paths[tag] = p
        actual = pin_of(p)
        print(f"PATCH-SHA {tag} {fname} {fmt_pin(actual)}")
        if actual != (size, pin):
            fails.append(f"{tag}: patch pin mismatch {actual} != {(size, pin)}")
        fails += scope(tag, p, files, hunks)
    print(f"PATCHFILES-COUNT {len(PATCHES)}")
    pre_new = sorted(p.name for p in PATCHDIR.glob("buglesslane9-step*.patch"))
    print(f"NEWPATCH-PREEXISTING {pre_new} (expect []: binary steps author no patch files)")
    if pre_new:
        fails.append(f"buglesslane9-step patches already exist before run: {pre_new}")

    # --- Stage pristine + work copies BEFORE any patch (8 patch targets + DSL) ---
    shutil.rmtree(SCRATCH, ignore_errors=True)
    pristine_dir = SCRATCH / "pristine"
    work_dir = SCRATCH / "work"
    for rel in TARGET_RELS + [DSL_REL]:
        src = src_path(rel)
        if src.is_file():
            for base in (pristine_dir, work_dir):
                dst = base / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst)
            pin = pin_of(pristine_dir / rel)
            want = DSL_PIN if rel == DSL_REL else SOURCE_PINS.get(rel)
            print(f"PRISTINE {rel} {fmt_pin(pin)} src={src}")
            if pin != want:
                fails.append(f"pristine pin mismatch {rel}: {pin} != {want}")
        else:
            print(f"PRISTINE {rel} ABSENT src={src} (new file created by forward patch)")
            if SOURCE_PINS.get(rel) is not None:
                fails.append(f"pristine {rel} absent but SOURCE_PINS expects {SOURCE_PINS.get(rel)}")

    binary_src_pins = {}  # src path -> pin at first hash (re-verified after cleanup)
    dest_pins = {}        # work-relative dest -> pin recorded at copy time
    iasl_result = "SKIP"
    try:
        # --- Tasks 2/5: replay steps 1-15 only, lane6 method ---
        rcs, applied = [], []
        for i, tag in enumerate(CANONICAL, 1):
            rc, out = run_patch(work_dir, patch_paths[tag], f"fwd/{i}/{tag}")
            rcs.append(rc)
            print(f"FWD step={i} tag={tag} patch={PATCHES[tag][0]} rc={rc}")
            if rc != 0:
                print(f"FAILURE-FWD step={i} tag={tag} rc={rc} out={out.strip()!r}")
                fails.append(f"forward step{i} {tag} rc={rc}")
                break
            applied.append(tag)
        print(f"FWD-RCS {rcs}")
        print(f"FWD-APPLIED {len(applied)}/15 {applied}")
        if rcs != [0] * 15:
            fails.append(f"forward rcs {rcs} != all 0 x15")

        # post-step15 pins (state where steps 16-18 insert)
        match15 = 0
        for rel in TARGET_RELS:
            got = pin_of(work_dir / rel)
            want = POST15_PINS[rel]
            ok = got == want
            match15 += ok
            print(f"POST-STEP15 {rel} {fmt_pin(got)} expect={fmt_pin(want)} {'MATCH' if ok else 'DRIFT'}")
        print(f"POST-STEP15-MM {fmt_pin(pin_of(work_dir / MM_REL))} expect={fmt_pin(MM_PRE_FD18)} "
              f"{'MATCH' if pin_of(work_dir / MM_REL) == MM_PRE_FD18 else 'DRIFT'}")
        print(f"POST-STEP15-DSC {fmt_pin(pin_of(work_dir / DSC_REL))} expect={fmt_pin(DSC_PRE_FD18)} "
              f"{'MATCH' if pin_of(work_dir / DSC_REL) == DSC_PRE_FD18 else 'DRIFT'}")
        print(f"POST-STEP15-MATCH {match15}/{len(TARGET_RELS)}")
        if match15 != len(TARGET_RELS):
            fails.append(f"post-step15 pins {match15}/{len(TARGET_RELS)} != all")
        dsl_work_pin = pin_of(work_dir / DSL_REL)
        print(f"POST-STEP15-DSL (untouched by steps1-15) {fmt_pin(dsl_work_pin)} expect={fmt_pin(DSL_PIN)}")
        if dsl_work_pin != DSL_PIN:
            fails.append(f"post-step15 DSL pin drift: {dsl_work_pin} != {DSL_PIN}")
        print(f"STEP17-DEST-DIR-IN-WORK exists={(work_dir / DSDT_DEST_ROOT_LIVE.relative_to(UEFI)).is_dir()} "
              f"path={work_dir / DSDT_DEST_ROOT_LIVE.relative_to(UEFI)}")
        rej = sorted(str(p.relative_to(work_dir)) for p in work_dir.rglob("*.rej"))
        print(f"REJ-AFTER-FWD15 {rej}")
        if rej:
            fails.append(f"rej files after forward15: {rej}")
        print("SEQUENCE steps1-15 replay complete -> steps16-18 binary ops below on SAME work copy set")

        # --- Task 2: step16, 7 .aml copies source->dest on copy tree ---
        print(f"STEP16-DEF {steps_def[0] if len(steps_def) == 3 else 'MISSING'}")
        dest16_dir = work_dir / MOOREA_DEST_REL
        dest16_dir.mkdir(parents=True, exist_ok=True)
        ok16 = 0
        for idx, src in enumerate(amls_src):
            rel = f"{MOOREA_DEST_REL}/{src.name}"
            dst = work_dir / rel
            shutil.copyfile(src, dst)
            if seed and idx == 0:
                data = bytearray(dst.read_bytes())
                assert data, "seed: empty aml"
                data[0] ^= 0xFF
                dst.write_bytes(bytes(data))
                print(f"SEED flipped first byte of scratch dest {rel} (dest sha must drift -> FAIL)")
            sp, dp = pin_of(src), pin_of(dst)
            binary_src_pins[str(src)] = sp
            dest_pins[rel] = dp
            same = sp == dp
            ok16 += same
            print(f"STEP16-COPY {src.name} src={src.relative_to(ROOT)} dest={rel} "
                  f"src-pin={fmt_pin(sp)} dest={fmt_pin(dp)} identical={'YES' if same else 'NO'} binary={is_binary(src)} destbinary={is_binary(dst)}")
        print(f"STEP16-DESTS {[f'{MOOREA_DEST_REL}/{p.name}' for p in amls_src]}")
        print(f"STEP16-MATCH {ok16}/{len(amls_src)}")
        if len(amls_src) != 7 or ok16 != 7:
            fails.append(f"step16 copy equality {ok16}/{len(amls_src)} != 7/7")

        # --- Task 4: step17, iasl generation attempt on post-step15 DSL copy ---
        print(f"STEP17-DEF {steps_def[1] if len(steps_def) == 3 else 'MISSING'}")
        cv = subprocess.run(["bash", "-c", "command -v iasl"], capture_output=True, text=True)
        print(f"IASL-COMMANDV rc={cv.returncode} out={cv.stdout.strip()!r} err={cv.stderr.strip()!r}")
        iasl_path = shutil.which("iasl")
        if not iasl_path:
            iasl_result = "SKIP"
            print("SKIP STEP17 iasl absent (command -v evidence above); no installs performed")
            fails.append("step17: iasl absent, generation skipped")
        else:
            iasl_result = "ATTEMPTED"
            print(f"IASL-PRESENT path={iasl_path}")
            v = subprocess.run([iasl_path, "-v"], capture_output=True, text=True, timeout=10)
            vlines = [l for l in (v.stdout + v.stderr).splitlines() if l.strip()]
            print(f"IASL-VERSION rc={v.returncode} firstline={vlines[0]!r}" if vlines else f"IASL-VERSION rc={v.returncode} firstline=None")
            iasl_dir = SCRATCH / "iasl17"
            iasl_dir.mkdir(parents=True, exist_ok=True)
            dsl_copy = iasl_dir / "a71-merged9.dsl"
            shutil.copyfile(work_dir / DSL_REL, dsl_copy)
            print(f"STEP17-DSL-COPY {fmt_pin(pin_of(dsl_copy))} work-dsl={fmt_pin(dsl_work_pin)} "
                  f"identical={'YES' if pin_of(dsl_copy) == dsl_work_pin else 'NO'}")
            if pin_of(dsl_copy) != dsl_work_pin:
                fails.append("step17 DSL scratch copy pin != work DSL pin")
            # quoted-token search (lane8 harness + BUGLESSLANE4 audit), before run
            token_size = None
            for label, path in (("lane8", LANE8_SCRIPT), ("lane4-audit", LANE4_AUDIT)):
                if not path.is_file():
                    continue
                text = path.read_text(errors="replace")
                m = re.search(r"DSDT\.aml`?\s*\|\s*APPLIES \((\d+) B\)", text) or re.search(r"\(16327 B\)", text)
                if m and token_size is None:
                    token_size = int(m.group(1))
                    print(f"STEP17-TOKEN {label} quoted-size={token_size}B match={m.group(0)!r}")
                sha_near = re.search(r"(?:a71-merged9\.aml|DSDT\.aml)[^\n]{0,120}?\b([0-9a-f]{64})\b", text)
                print(f"STEP17-SHA-TOKEN {label} {'found '+sha_near.group(1) if sha_near else 'no-token (no sha256 quoted near step17 aml)'}")
            if token_size is None:
                print("STEP17-TOKEN none-found in lane8 harness/BUGLESSLANE4 tokens (no quoted size)")
            t1 = time.time()
            try:
                r = subprocess.run(["nice", "-n", "10", "iasl", "-vw", "6035", "a71-merged9.dsl"],
                                   cwd=iasl_dir, capture_output=True, text=True, timeout=60)
                rc, out = r.returncode, r.stdout + r.stderr
            except subprocess.TimeoutExpired as e:
                rc, out = "TIMEOUT60", ((e.stdout or b"") + (e.stderr or b"")).decode(errors="replace") if isinstance(e.stdout, bytes) else str(e)
            olines = out.splitlines()
            print(f"IASL-RUN cmd=nice -n 10 iasl -vw 6035 a71-merged9.dsl rc={rc} elapsed={time.time() - t1:.1f}s")
            for line in olines[:6]:
                print(f"  | {line}")
            if len(olines) > 6:
                print(f"  | ... ({len(olines) - 6} more lines)")
            gen_aml = iasl_dir / "a71-merged9.aml"
            gen_pin = pin_of(gen_aml)
            print(f"STEP17-GEN {gen_aml} {fmt_pin(gen_pin)} binary={is_binary(gen_aml) if gen_pin else False}")
            repo_pin = pin_of(REPO_AML)
            print(f"STEP17-REPO-AML {REPO_AML.relative_to(ROOT)} {fmt_pin(repo_pin)}")
            if token_size is not None:
                print(f"STEP17-COMPARE-SIZE gen={gen_pin[0] if gen_pin else None}B token={token_size}B "
                      f"{'MATCH' if gen_pin and gen_pin[0] == token_size else 'DRIFT'}")
            print(f"STEP17-COMPARE-SHA gen={gen_pin[1] if gen_pin else None} repo={repo_pin[1] if repo_pin else None} "
                  f"{'MATCH' if gen_pin and repo_pin and gen_pin[1] == repo_pin[1] else 'DRIFT'}")
            if rc != 0 or gen_pin is None:
                fails.append(f"step17 iasl rc={rc} gen-pin={gen_pin}")
            else:
                if token_size is not None and gen_pin[0] != token_size:
                    fails.append(f"step17 generated size {gen_pin[0]} != lane4 quoted token {token_size}")
                if repo_pin is None or gen_pin[1] != repo_pin[1]:
                    fails.append(f"step17 generated sha {gen_pin} != repo aml {repo_pin}")
                dst17 = work_dir / DSDT_DEST_REL
                dst17.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(gen_aml, dst17)
                dest_pins[DSDT_DEST_REL] = pin_of(dst17)
                print(f"STEP17-DEST {DSDT_DEST_REL} {fmt_pin(pin_of(dst17))} identical-to-gen={'YES' if pin_of(dst17) == gen_pin else 'NO'}")
                if pin_of(dst17) != gen_pin:
                    fails.append("step17 dest pin != generated pin")

        # --- Task 3: step18, 2 .efi vendor copies ---
        print(f"STEP18-DEF {steps_def[2] if len(steps_def) == 3 else 'MISSING'}")
        ok18 = 0
        for src in efi_src:
            rel = "Binaries/" + str(src.relative_to(VENDOR_BIN))
            dst = work_dir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
            sp, dp = pin_of(src), pin_of(dst)
            binary_src_pins[str(src)] = sp
            dest_pins[rel] = dp
            same = sp == dp
            ok18 += same
            print(f"STEP18-COPY {src.name} src={src.relative_to(ROOT)} dest={rel} "
                  f"src-pin={fmt_pin(sp)} dest={fmt_pin(dp)} identical={'YES' if same else 'NO'} binary={is_binary(src)}")
        print(f"STEP18-DESTS {['Binaries/' + str(p.relative_to(VENDOR_BIN)) for p in efi_src]}")
        print(f"STEP18-MATCH {ok18}/{len(efi_src)} (companions .inf/.depex in vendor tree out of scope: task is 2 .efi copies)")
        if len(efi_src) != 2 or ok18 != 2:
            fails.append(f"step18 copy equality {ok18}/{len(efi_src)} != 2/2")

        # --- Task 5: final copy-set re-verification on same work tree ---
        print("FINAL-SEQUENCE steps1-15 replay, then step16 copies, then step17 iasl, then step18 copies (numeric order, same work tree)")
        final_ok = 0
        for rel in sorted(dest_pins):
            got = pin_of(work_dir / rel)
            ok = got == dest_pins[rel]
            final_ok += ok
            print(f"FINAL-DEST {rel} {fmt_pin(got)} recorded={fmt_pin(dest_pins[rel])} identical={'YES' if ok else 'NO'}")
        want_final = len(amls_src) + len(efi_src) + (1 if DSDT_DEST_REL in dest_pins else 0)
        print(f"FINAL-DEST-MATCH {final_ok}/{want_final}")
        if final_ok != want_final:
            fails.append(f"final dest re-verify {final_ok}/{want_final} != all")
        for rel, want in ((MM_REL, MM_PRE_FD18), (DSC_REL, DSC_PRE_FD18)):
            got = pin_of(work_dir / rel)
            print(f"POST15-REVERIFY {rel} {fmt_pin(got)} expect={fmt_pin(want)} {'MATCH' if got == want else 'DRIFT'}")
            if got != want:
                fails.append(f"post-step15 pin changed by binary ops: {rel} {got}")
        post_new = sorted(p.name for p in PATCHDIR.glob("buglesslane9-step*.patch"))
        print(f"NEWPATCH-POST {post_new} (expect [])")
        if post_new:
            fails.append(f"unexpected new patch files for binary steps: {post_new}")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH-CLEANED present={SCRATCH.exists()}")

    if SCRATCH.exists():
        fails.append("scratch still present after cleanup")
    for rel in TARGET_RELS:
        now = pin_of(src_path(rel))
        if now != SOURCE_PINS.get(rel):
            fails.append(f"source changed by harness: {rel} now={now}")
    if pin_of(ROOT / DSL_REL) != DSL_PIN:
        fails.append("DSL source changed by harness")
    for tag, (fname, pin, size, _f, _h) in PATCHES.items():
        if pin_of(PATCHDIR / fname) != (size, pin):
            fails.append(f"patches/ file changed by harness: {fname}")
    for spath, spin in binary_src_pins.items():
        if pin_of(pathlib.Path(spath)) != spin:
            fails.append(f"binary source changed by harness: {spath}")

    print("checks: SCRIPT_STEPS16-18 verbatim from lane8 + source roots, gitignore L14-16, 15 patch pins+headers/hunks, "
          "8 pristine pins + DSL pin, forward fuzz0 15 rc table, post-step15 8-pin table (MM/DSC pre-FD18 headlined), "
          "step16 7 src-vs-dest sha/size, step17 command -v iasl + iasl -vw 6035 on post-step15 DSL copy (rc/size/sha vs "
          "lane4 quoted token + repo aml), step18 2 src-vs-dest sha/size, final dest re-verify on same copy set, "
          "no buglesslane9-step patch authored, sources+patches re-hash, scratch clean")
    print(f"PASS-BASIS: step16 7/7 identical, step18 2/2 identical, step17 {iasl_result} (see IASL-RUN/STEP17-GEN lines), "
          "zero new patch files (see NEWPATCH-POST)")
    print(f"ELAPSED-S {time.time() - t0:.1f}")
    if fails:
        for f in fails:
            print(f"FAIL: {f}")
        print(f"RESULT FAIL ({len(fails)} failures)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
