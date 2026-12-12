#!/usr/bin/env python3
"""BUGLESSLANE8 harness (stdlib only): AcpiTables.inf leftover proof+clean,
steps 16-18 NO-PATCH-FILE materialisation attempt.

Basis quoted from scripts/test-buglesslane6.py / test-buglesslane7.py:
PATCHES, SOURCE_PINS, POST_SHA, CANONICAL15 + FD18-cont6 (=21 patch-files),
SCRIPT_STEPS verbatim. (A) Stepwise forward apply on scratch copies only
(tmp/phase-buglesslane8/), AcpiTables.inf existence checked after EVERY
patch to name the creating patch (+ its hunk header verbatim + size/sha at
creation); full reverse `patch -R --fuzz=0` exact-reverse-order; leftover
re-verified; clean-handling guard: rm ONLY if `test -f && wc -c == 0`, then
11/11 existence+sha+size == pristine table. (B) Steps 16-18 extracted
verbatim from scripts/test-buglesslane4.py SCRIPT_STEPS and classified from
that harness evidence + on-disk artefact kinds; textual-edit steps would
get NEW patches/buglesslane8-stepNN.patch (existing patches untouched),
non-textual steps SKIP with evidence, no force. No new patch file is
created for a binary-copy / DSL-generation / vendor-binary step.
nice -n 10 patch --batch --fuzz=0, timeout 10s/patch. Reference trees +
existing patches/ read-only. --seed flips gpu-v2 marker 0x05060000 ->
0x05060001 in a scratch patch copy -> forward-final drift -> rc1. Default
run removes scratch; post-cleanup run -> PASS rc0, scratch absent.
"""
import hashlib
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-buglesslane8"
LANE4_SCRIPT = ROOT / "scripts/test-buglesslane4.py"
# lane6 verbatim pre-FD18 tokens (post-step15 state, where steps 16-18 insert)
MM_PRE_FD18 = (13937, "8e35e293d3a50e4746f997a801fe40dfc182a407b9c83714081d65d84ef68121")
DSC_PRE_FD18 = (6006, "c81bb8cb17b09c27bef11a920eeb1b2a0a1a52fc72aa1cc6157a9122d1c659b9")
PATCHDIR = ROOT / "patches"

MM_REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
DSC_REL = "Platforms/Samsung/a71Pkg/a71.dsc"
INF_REL = "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf"
PH_REL = "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"
DSL_REL = "acpi/merged9/a71-merged9.dsl"
GPU_MARKER = "Memory32Fixed (ReadWrite, 0x05060000, 0x0002D000)"
EMPTY_PIN = (0, "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")

# tag: (patch file, sha256, size B, target rels, hunk headers) -- lane6 verbatim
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
    "D1": ("sec-heap-lookup-fix.patch", "daa822eb96f2035963734a04c401fb6e7537928941bbb0278b25f6ac79a574df", 1777,
         ["Silicon/Silicium/SiliciumPkg/Sec/Sec.c"], ["@@ -55,19 +55,21 @@"]),
    "D2": ("silicbug1-d2-framebuffer-zero.patch", "bf5515f73a4c9b2e9d27ae4771ba370a3241f2cced340b3c8573052a5d639792", 1847,
         ["Silicon/Silicium/SiliciumPkg/Sec/Sec.c"], ["@@ -23,14 +23,17 @@"]),
    "D3": ("silicbug1-d3-dram-unique.patch", "8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f", 4033,
         [MM_REL], ["@@ -45,14 +45,14 @@", "@@ -66,7 +66,7 @@"]),
    "D4": ("silicbug1-d4-qtimer-skipdebug.patch", "1ee90d79a54f715a461bf2541083c572cfd75ab0c3ed50d23246e78d6a6d0828", 3035,
         ["Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c", MM_REL],
         ["@@ -63,6 +63,9 @@", "@@ -101,7 +101,7 @@"]),
    "D5": ("silicbug1-d5-sec-deadloop.patch", "dc3bfb45656599deeda087529878609db252a92ed7baeca671770e0a7c24b055", 1978,
         ["Silicon/Silicium/SiliciumPkg/Sec/Sec.c"],
        ["@@ -103,6 +103,7 @@", "@@ -117,6 +118,7 @@", "@@ -129,6 +131,7 @@", "@@ -145,6 +148,7 @@", "@@ -152,6 +156,7 @@"]),
    "gpu-v2": ("merged10-gpu0-crs-v2.patch", "44f75e77dc742a21e780620a99c70dd2056629131a338eaa0ff18422c95f13bc", 1732,
             [DSL_REL], ["@@ -1036,6 +1036,14 @@"]),
}
CANONICAL = ["windows-acpi", "mu-sister-sync", "fv-trim-fix", "moorea-fixed-acpi",
             "memmap-msa", "memmap-fwregions", "memmap-reserved", "memmap-reserved2",
             "gic-timer-fix-regen", "memmap-modem", "memmap-heap-fix", "memmap-heap2-fix-regen",
             "el3-cnt-enable", "xhci-input", "dwc3-host"]
FD18_CONT = ["D1", "D2", "D3", "D4", "D5", "gpu-v2"]
FORWARD_SEQ = CANONICAL + FD18_CONT
SCRIPT_STEPS = [
    "16 moorea-fixed AML step (acpi/moorea-fixed/*.aml) -> Silicium-ACPI/Silicon/Qualcomm/Moorea/*.aml",
    "17 merged9 DSDT step (acpi/merged9/a71-merged9.dsl, iasl -vw 6035) -> Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml",
    "18 DWC3 vendor step (vendor/dwc3-host/Binaries/) -> uefi Binaries/a71 drivers",
]
SOURCE_PINS = {  # lane6 verbatim: pristine preimage pins (None = absent pristine)
    DSC_REL: (5712, "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53"),
    "Platforms/Samsung/a71Pkg/a71.fdf": (4596, "1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f"),
    INF_REL: None,
    "Platforms/Samsung/a71Pkg/Include/DXE.inc": (5078, "80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3"),
    "Platforms/Samsung/a71Pkg/Include/APRIORI.inc": (4526, "44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a"),
    MM_REL: (9123, "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99"),
    PH_REL: (212, "a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8"),
    "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc": (20259, "8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132"),
    "Silicon/Silicium/SiliciumPkg/Sec/Sec.c": (5158, "9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754"),
    "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c": (4891, "dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb"),
    DSL_REL: (161533, "c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b"),
}
POST_SHA = {  # lane6 verbatim: forward-final pins (MM 0fec3c1d..., DSC c81bb8cb...)
    "Platforms/Samsung/a71Pkg/Include/APRIORI.inc": (4813, "aa1c1842ffc87d4005051d816e0d38de5d1dc78499b9d7a13af419f4af26d5a7"),
    "Platforms/Samsung/a71Pkg/Include/DXE.inc": (6169, "d8595cc10651b5496ffa541c7e877d889f2e6a93e166f23c68625db6c4c4f71d"),
    MM_REL: (13947, "0fec3c1dddaa59301ac6a8257fed835cda918979a527e48e9083c7bd96d68366"),
    DSC_REL: (6006, "c81bb8cb17b09c27bef11a920eeb1b2a0a1a52fc72aa1cc6157a9122d1c659b9"),
    "Platforms/Samsung/a71Pkg/a71.fdf": (4580, "ded3248ad1be533e263bee12992d8742a184221341505937eed83a48178b19eb"),
    INF_REL: (464, "ca6a0f430be9379c7237ff1a5aa7327d9b50df20b65efef20f5da0d7f48aef63"),
    PH_REL: (701, "2caf2056c6df35389b9c36490ed05b64c61224cae23d37e63d5ce0aec4dbb441"),
    "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c": (5110, "6a225a3feb4cb50e5f6c4ceedbeffdb2b0ee8629fb34e1b047cbce0c3cdd845c"),
    "Silicon/Silicium/SiliciumPkg/Sec/Sec.c": (5469, "6c33400b7cc74595b11aadf79353fe12d27950ae2ba8e00c0d14bb7af39ad688"),
    "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc": (20302, "b1528cda16235f31b7550b86a54c5273267aa6a9ba614514b934cabd6399e29e"),
    DSL_REL: (162122, "92f0bd22941d82b1e6e20f59ace960b432609541d88c1961c02658ec7298abd4"),
}
TARGET_RELS = sorted({rel for (_f, _s, _z, files, _h) in PATCHES.values() for rel in files})


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def pin_of(p):
    return (p.stat().st_size, sha(p)) if p.is_file() else None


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


def run_patch(tree, patch_path, tag, reverse=False):
    cmd = ["nice", "-n", "10", "patch", "--batch", "--fuzz=0"]
    if reverse:
        cmd.append("-R")
    cmd += ["-p1", "-d", str(tree), "-i", str(pathlib.Path(patch_path).resolve())]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=10,
                       stdin=subprocess.DEVNULL)
    out = r.stdout + r.stderr
    mode = "REVERSE" if reverse else "APPLY"
    print(f"{mode} {tag} rc={r.returncode} fuzz=0")
    for line in out.splitlines():
        print(f"  | {line}")
    return r.returncode, out


def fmt_pin(pin):
    return "ABSENT" if pin is None else f"size={pin[0]} sha={pin[1]}"


def hunk_for_file(patch_path, rel):
    """First @@ hunk header under the --- a/<rel> section, verbatim (or None)."""
    lines = pathlib.Path(patch_path).read_bytes().decode(errors="replace").splitlines()
    hdr = f"--- a/{rel}"
    for i, l in enumerate(lines):
        if l == hdr:
            for l2 in lines[i + 1:]:
                if l2.startswith("--- a/"):
                    break
                if l2.startswith("@@"):
                    return l2
            return None
    return None


def lane4_script_steps(fails):
    """Extract SCRIPT_STEPS literals verbatim from test-buglesslane4.py."""
    if not LANE4_SCRIPT.is_file():
        fails.append(f"lane4 script missing: {LANE4_SCRIPT}")
        return []
    lines = LANE4_SCRIPT.read_text(errors="replace").splitlines()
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
    print(f"B-EXTRACT lane4 SCRIPT_STEPS count={len(out)}")
    for s in out:
        print(f"B-STEP-DEF {s}")
    if out != SCRIPT_STEPS:
        fails.append(f"lane4 SCRIPT_STEPS drift: {out} != lane7-basis {SCRIPT_STEPS}")
    if len(out) != 3:
        fails.append(f"lane4 SCRIPT_STEPS count {len(out)} != 3")
    return out


def is_binary(p):
    data = pathlib.Path(p).read_bytes()
    return b"\x00" in data[:4096]


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    print(f"TARGETS {len(TARGET_RELS)} {TARGET_RELS}")

    # --- 21 patch pins + headers/hunks on originals (patches/ read-only) ---
    patch_paths = {}
    for tag, (fname, pin, size, files, hunks) in PATCHES.items():
        p = ROOT / "patches" / fname
        patch_paths[tag] = p
        actual = pin_of(p)
        print(f"PATCH-SHA {tag} {fname} {fmt_pin(actual)}")
        if actual != (size, pin):
            fails.append(f"{tag}: replay patch pin mismatch {actual} != {(size, pin)}")
        fails += scope(tag, p, files, hunks)
    print(f"PATCHFILES-COUNT {len(PATCHES)}")

    # --- Task 1: stage pristine + work copies BEFORE any patch ---
    shutil.rmtree(SCRATCH, ignore_errors=True)
    pristine_dir = SCRATCH / "pristine"
    work_dir = SCRATCH / "work"
    pristine = {}
    for rel in TARGET_RELS:
        src = src_path(rel)
        expected = SOURCE_PINS.get(rel)
        if src.is_file():
            for base in (pristine_dir, work_dir):
                dst = base / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst)
            pristine[rel] = pin_of(pristine_dir / rel)
            print(f"PRISTINE {rel} {fmt_pin(pristine[rel])} src={src}")
        else:
            pristine[rel] = None
            print(f"PRISTINE {rel} ABSENT src={src} (new file created by forward patch)")
        if pristine[rel] != expected:
            fails.append(f"pristine pin mismatch {rel}: {pristine[rel]} != {expected}")
    present = [r for r in TARGET_RELS if pristine[r] is not None]
    print(f"PRISTINE-COUNT targets={len(TARGET_RELS)} present={len(present)} absent={len(TARGET_RELS) - len(present)}")

    # --- B1/B2: steps 16-18 definitions + kinds from lane4 verbatim evidence ---
    pre_existing_new = sorted(p.name for p in PATCHDIR.glob("buglesslane8-step*.patch"))
    print(f"B-NEWPATCH-PREEXISTING {pre_existing_new}")
    if pre_existing_new:
        fails.append(f"buglesslane8-step patches already exist before run: {pre_existing_new}")
    steps_def = lane4_script_steps(fails)
    amls = sorted((ROOT / "acpi/moorea-fixed").glob("*.aml")) if (ROOT / "acpi/moorea-fixed").is_dir() else []
    dsl_src = ROOT / "acpi/merged9/a71-merged9.dsl"
    aml_out = ROOT / "acpi/merged9/a71-merged9.aml"
    efi_files = sorted((ROOT / "vendor/dwc3-host/Binaries").rglob("*.efi")) if (ROOT / "vendor/dwc3-host/Binaries").is_dir() else []
    kinds = {}
    if len(steps_def) == 3:
        kinds[16] = ("binary-AML-copy",
                     f"src acpi/moorea-fixed/*.aml count={len(amls)} "
                     f"binary={[p.name for p in amls if is_binary(p)]} "
                     f"dest=Silicium-ACPI/Silicon/Qualcomm/Moorea/*.aml | lane4: {steps_def[0]}")
        kinds[17] = ("DSL-generation (iasl compile to binary .aml)",
                     f"iasl-in-step={'iasl' in steps_def[1]} dsl-exists={dsl_src.is_file()} "
                     f"aml-exists={aml_out.is_file()} dsl-text={dsl_src.is_file()} aml-binary={is_binary(aml_out) if aml_out.is_file() else False} "
                     f"dest=Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml | lane4: {steps_def[1]}")
        kinds[18] = ("vendor-binary-copy (.efi)",
                     f"src vendor/dwc3-host/Binaries/ .efi={[str(p.relative_to(ROOT)) for p in efi_files]} "
                     f"binary={[p.name for p in efi_files if is_binary(p)]} | lane4: {steps_def[2]}")
    for nn in (16, 17, 18):
        kind, ev = kinds.get(nn, ("UNKNOWN", "no lane4 step def"))
        print(f"B-STEP{nn}-KIND {kind} evidence: {ev}")
        print(f"B-STEP{nn} SKIP non-textual ({kind}); NO new patch file authored, no force")
        print(f"SKIP NO-PATCH-FILE step{nn} {kind}")
    if len(amls) != 7 or not all(is_binary(p) for p in amls):
        fails.append(f"B16 evidence drift: amls={[p.name for p in amls]} binary={[is_binary(p) for p in amls]}")
    if not (len(steps_def) == 3 and "iasl -vw 6035" in steps_def[1] and dsl_src.is_file()
            and aml_out.is_file() and is_binary(aml_out)):
        fails.append("B17 evidence drift: iasl/dsl/aml-binary proof incomplete")
    if not efi_files or not all(is_binary(p) for p in efi_files):
        fails.append(f"B18 evidence drift: efi={[str(p) for p in efi_files]}")
    print("B-STEP18-TOKENS note: lane4/lane6 harnesses carry NO sha tokens for steps16-18 targets "
          "(AML/.efi outside the 11 patch targets); available comparisons are the 11 POST_SHA finals "
          "(post-FD18-cont) and lane6 pre-FD18 MM/DSC pins captured post-step15 below")
    print("B3-REPLAY: no applicable textual step materialised -> 18-step patch-only replay N/A; "
          "replay = 21 patch-files + 3 NOFILE(skips16-18 non-textual)")

    if seed:
        seed_dir = SCRATCH / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        flipped = seed_dir / "merged10-gpu0-crs-v2.seed.patch"
        raw = patch_paths["gpu-v2"].read_bytes().replace(b"0x05060000", b"0x05060001")
        assert raw != patch_paths["gpu-v2"].read_bytes(), "seed flip had no effect"
        flipped.write_bytes(raw)
        print(f"SEED flipped gpu-v2 copy at {flipped} (forward-final DSL must drift -> FAIL)")
        patch_paths["gpu-v2"] = flipped

    fwd_rcs, fwd_failures, applied = [], [], []
    creator = None  # (tag, patch basename, hunk header, pin at creation)
    pre_fd18_capture = {}
    try:
        # --- Task 2 forward: canonical 15, steps 16-18 skip, FD18-cont 6 ---
        step = 0
        for tag in FORWARD_SEQ:
            if tag == "D1":  # first FD18-cont tag: emit step 16-18 skip lines here
                for s in SCRIPT_STEPS:
                    print(f"SKIP NO-PATCH-FILE {s} (never applied forward in this replay; nothing to reverse)")
            step += 1
            inf_before = pin_of(work_dir / INF_REL)
            rc, out = run_patch(work_dir, patch_paths[tag], f"fwd/{tag}")
            fwd_rcs.append(rc)
            base = pathlib.Path(PATCHES[tag][0]).name
            inf_after = pin_of(work_dir / INF_REL)
            print(f"FWD step={step} tag={tag} patch={base} rc={rc}")
            print(f"INF-STEP step={step} tag={tag} before={fmt_pin(inf_before)} after={fmt_pin(inf_after)}")
            if inf_before is None and inf_after is not None and creator is None:
                hunk = hunk_for_file(patch_paths[tag], INF_REL)
                creator = (tag, base, hunk, inf_after)
                print(f"A1-CREATOR tag={tag} patch={base} hunk={hunk!r} at-creation={fmt_pin(inf_after)}")
            if tag == "dwc3-host":  # canonical step15 done: state where steps16-18 insert
                pre_fd18_capture = {MM_REL: pin_of(work_dir / MM_REL), DSC_REL: pin_of(work_dir / DSC_REL)}
                print(f"POST-STEP15 MM {fmt_pin(pre_fd18_capture[MM_REL])} expect={fmt_pin(MM_PRE_FD18)} "
                      f"{'MATCH' if pre_fd18_capture[MM_REL] == MM_PRE_FD18 else 'DRIFT'}")
                print(f"POST-STEP15 DSC {fmt_pin(pre_fd18_capture[DSC_REL])} expect={fmt_pin(DSC_PRE_FD18)} "
                      f"{'MATCH' if pre_fd18_capture[DSC_REL] == DSC_PRE_FD18 else 'DRIFT'}")
                if pre_fd18_capture[MM_REL] != MM_PRE_FD18 or pre_fd18_capture[DSC_REL] != DSC_PRE_FD18:
                    fails.append(f"post-step15 pins drift vs lane6 pre-FD18: {pre_fd18_capture}")
            if rc != 0:
                fwd_failures.append(f"FAILURE-FWD step={step} tag={tag} patch={base} rc={rc} out={out.strip()!r}")
                break
            applied.append(tag)
        print(f"A1-CREATOR-FINAL {creator}")
        if creator is None:
            fails.append("A1: no patch created AcpiTables.inf (existence never flipped absent->present)")
        else:
            _tag, _base, _hunk, _pin = creator
            if _hunk != "@@ -0,0 +1,19 @@":
                fails.append(f"A1 creator hunk {_hunk!r} != '@@ -0,0 +1,19 @@'")
            if creator[0] != "windows-acpi" or creator[1] != "a71pkg-windows-acpi.patch":
                fails.append(f"A1 creator identity drift: {creator[:2]}")
        print(f"FWD-RCS {fwd_rcs}")
        print(f"FWD-APPLIED {len(applied)}/21 {applied}")
        if fwd_rcs != [0] * 21:
            fails.append(f"forward rcs {fwd_rcs} != all 0 x21")
        for f in fwd_failures:
            print(f"FAILURES {f}")
            fails.append(f)

        # forward-final pins vs lane6 POST_SHA (MM/DSC headline required)
        final_match = 0
        for rel in TARGET_RELS:
            got = pin_of(work_dir / rel)
            want = POST_SHA[rel]
            ok = got == want
            final_match += ok
            print(f"FORWARD-FINAL {rel} {fmt_pin(got)} expect={fmt_pin(want)} {'MATCH' if ok else 'DRIFT'}")
        for rel in (MM_REL, DSC_REL):
            got = pin_of(work_dir / rel)
            verdict = "MATCH" if got == POST_SHA[rel] else "DRIFT"
            print(f"FORWARD-FINAL-HEADLINE {rel} {verdict} actual={fmt_pin(got)} want={fmt_pin(POST_SHA[rel])}")
            if verdict != "MATCH":
                fails.append(f"forward-final DRIFT {rel}: actual={got} want={POST_SHA[rel]}")
        print(f"FORWARD-FINAL-MATCH {final_match}/{len(TARGET_RELS)}")
        if len(applied) == 21 and final_match != len(TARGET_RELS):
            fails.append(f"forward-final matches {final_match}/{len(TARGET_RELS)} != all")
        dsl_text = (work_dir / DSL_REL).read_text(errors="replace") if (work_dir / DSL_REL).is_file() else ""
        print(f"FORWARD-FINAL-DSL gpu-marker count={dsl_text.count(GPU_MARKER)} seeded01={dsl_text.count('0x05060001')}")
        if seed and "0x05060001" not in dsl_text:
            fails.append("seed: flipped gpu marker 0x05060001 missing in DSL (seed ineffective)")
        rej_fwd = sorted(str(p.relative_to(work_dir)) for p in work_dir.rglob("*.rej"))
        print(f"REJ-AFTER-FWD {rej_fwd}")

        # --- Task 3 reverse: exact reverse order of applied, continue on rc!=0 ---
        rev_seq = list(reversed(applied))
        print(f"REVERSE-ORDER {rev_seq}")
        for s in SCRIPT_STEPS:
            print(f"REVERSE-SKIP NO-PATCH-FILE {s.split()[0]} (never applied forward in this replay)")
        rev_rcs, rev_failures = [], []
        for i, tag in enumerate(rev_seq, 1):
            base = pathlib.Path(PATCHES[tag][0]).name
            rc, out = run_patch(work_dir, patch_paths[tag], f"rev/{tag}", reverse=True)
            rev_rcs.append(rc)
            print(f"REV step={i} tag={tag} patch={base} rc={rc}")
            if rc != 0:
                entry = (f"FAILURE-REV step={i} tag={tag} patch={base} rc={rc} "
                         f"hunks={PATCHES[tag][4]} out={out.strip()!r}")
                rev_failures.append(entry)
                print(f"FAILURES {entry}")
        print(f"REV-RCS {rev_rcs}")
        print(f"REV-FAILURES-COUNT {len(rev_failures)}")
        for f in rev_failures:
            fails.append(f)
        rej = sorted(str(p.relative_to(work_dir)) for p in work_dir.rglob("*.rej"))
        orig = sorted(str(p.relative_to(work_dir)) for p in work_dir.rglob("*.orig"))
        print(f"REJ-AFTER-REVERSE {rej}")
        print(f"ORIG-AFTER-REVERSE {orig}")
        if rej:
            fails.append(f"rej files after reverse: {rej}")

        # --- Task 4 return proof vs pristine table ---
        print("RETURN-TABLE rel pristine -> after identical")
        strict_same, present_same, content_diff, empty_leftover, differing = 0, 0, [], [], []
        for rel in TARGET_RELS:
            before, after = pristine[rel], pin_of(work_dir / rel)
            same = before == after
            strict_same += same
            if before is not None:
                present_same += before == after
            if not same:
                differing.append(rel)
                if before is None and after == EMPTY_PIN:
                    empty_leftover.append(rel)
                else:
                    content_diff.append(rel)
            print(f"RETURN {rel} pristine={fmt_pin(before)} after={fmt_pin(after)} identical={'YES' if same else 'NO'}")
        content_same = len(TARGET_RELS) - len(content_diff)
        print(f"RETURN-IDENTICAL-STRICT {strict_same}/{len(TARGET_RELS)}")
        print(f"RETURN-IDENTICAL-PRESENT {present_same}/{len(present)}")
        print(f"RETURN-CONTENT-IDENTICAL {content_same}/{len(TARGET_RELS)} (absent==0B-empty content)")
        print(f"RETURN-DIFFERING {differing}")
        print(f"RETURN-DIFFERING-CONTENT {content_diff}")
        print(f"RETURN-EMPTY-LEFTOVER {empty_leftover} (absent pristine -> 0B file; creation-hunk reverse artifact)")
        for rel in differing[:4]:
            pp = pristine_dir / rel
            wp = work_dir / rel
            r = subprocess.run(["nice", "-n", "10", "diff", "-u",
                                str(pp) if pp.is_file() else "/dev/null",
                                str(wp) if wp.is_file() else "/dev/null"],
                               capture_output=True, text=True)
            lines = (r.stdout + r.stderr).splitlines()
            print(f"DIFF5 {rel} (first 5 lines of diff -u pristine after):")
            if lines:
                for line in lines[:5]:
                    print(f"  | {line}")
            else:
                print("  | (no diff lines: absent vs 0-byte empty file)")
        if len(differing) > 4:
            print(f"DIFF5-OMITTED {differing[4:]} (quoted-file cap 4)")
        if content_diff:
            fails.append(f"return content diffs (pristine-present must be identical): {content_diff}")

        # --- A1/A2: leftover re-verify + guarded clean-handling ---
        leftover = pin_of(work_dir / INF_REL)
        print(f"A1-LEFTOVER {INF_REL} after-full-reverse {fmt_pin(leftover)} expect={fmt_pin(EMPTY_PIN)} "
              f"{'MATCH' if leftover == EMPTY_PIN else 'DRIFT'}")
        if leftover != EMPTY_PIN:
            fails.append(f"A1 leftover re-verify drift: {leftover} != {EMPTY_PIN}")
        if empty_leftover != [INF_REL]:
            fails.append(f"A1 empty-leftover class drift: {empty_leftover} != {[INF_REL]}")
        inf_path = work_dir / INF_REL
        print(f"A2-GUARD test -f {inf_path} exists={inf_path.is_file()} "
              f"wc-c={inf_path.stat().st_size if inf_path.is_file() else 'n/a'} rm-only-if-zero-byte")
        if inf_path.is_file() and inf_path.stat().st_size == 0:
            inf_path.unlink()
            print(f"A2-RM removed zero-byte leftover {INF_REL} (guard: test -f && wc -c==0)")
        elif not inf_path.exists():
            print("A2-RM skipped: leftover absent (nothing to remove)")
        else:
            fails.append(f"A2 guard blocked: leftover present non-zero {pin_of(inf_path)}; rm NOT performed")
        print(f"A2-AFTER-CLEAN exists={inf_path.exists()} pin={fmt_pin(pin_of(inf_path))}")
        clean_same = 0
        for rel in TARGET_RELS:
            before, after = pristine[rel], pin_of(work_dir / rel)
            ok = before == after
            clean_same += ok
            print(f"CLEAN-RETURN {rel} pristine={fmt_pin(before)} after-clean={fmt_pin(after)} identical={'YES' if ok else 'NO'}")
        print(f"A2-CLEAN-11OF11 {clean_same}/{len(TARGET_RELS)}")
        if clean_same != len(TARGET_RELS):
            fails.append(f"A2 clean table {clean_same}/{len(TARGET_RELS)} != 11/11")
        rebuilt_new = sorted(p.name for p in PATCHDIR.glob("buglesslane8-step*.patch"))
        print(f"B-NEWPATCH-POST {rebuilt_new} (expect []: all steps16-18 non-textual SKIP)")
        if rebuilt_new:
            fails.append(f"B: unexpected new patch files (non-textual steps must not author patches): {rebuilt_new}")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH-CLEANED present={SCRATCH.exists()}")

    if SCRATCH.exists():
        fails.append("scratch still present after cleanup")
    for rel in TARGET_RELS:  # reference trees + patches/ read-only re-hash
        sp = src_path(rel)
        now = pin_of(sp)
        if now != SOURCE_PINS.get(rel):
            fails.append(f"source changed by harness: {rel} now={now}")
    for tag, (fname, pin, size, _f, _h) in PATCHES.items():
        if pin_of(PATCHDIR / fname) != (size, pin):
            fails.append(f"patches/ file changed by harness: {fname}")

    print("checks: 21 patch pins+headers/hunks, 11 pristine pins, A1 stepwise INF existence (creator "
          "patch+hunk+creation pin), B steps16-18 verbatim from lane4 + kind evidence (binary-copy/"
          "iasl-gen/vendor-.efi) SKIP no-force, no buglesslane8-stepNN.patch authored, post-step15 "
          "lane6 pre-FD18 pins, forward fuzz0 21 rc table, forward-final POST_SHA (MM 0fec3c1d/DSC "
          "c81bb8cb headline), reverse -R exact-reverse-order rc table, A1 leftover 0B re-verify, "
          "A2 guarded rm (test -f && wc -c==0 only) then clean 11/11 vs pristine, diff -u <=4, "
          "sources+patches re-hash, scratch clean")
    print("PASS-BASIS: A2 clean table 11/11 identical after guarded zero-byte rm; B16-18 SKIP "
          "non-textual with lane4 verbatim evidence, zero new patch files (see B-STEP lines)")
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
