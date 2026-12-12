#!/usr/bin/env python3
"""BUGLESSLANE4 harness (stdlib only): full ordered apply proof FD17+FD18.

Scratch copies only under tmp/phase-buglesslane4/, originals read-only,
`nice -n 10 patch --batch --fuzz=0 -p1`, timeout 10s/patch, <=90s.
Main tree: FD17 canonical steps 1-15 (patch files, fuzz=0), steps 16-18
script steps recorded NO-PATCH-FILE (skipped), then FD18 continuation
D1->D2->D3->D4->D5->gpu-v2 on top (all fuzz=0).
Variant tree: heap-fix BEFORE modem (steps 1-12 reordered), fuzz=0.
Probe tree (diagnostic only): gic+heap2 at fuzz=1, rest fuzz=0; canonical
main tree never uses fuzz>0.
--seed flips gpu-v2 marker 0x05060000 -> 0x05060001 in a patch copy under
scratch/seed/ -> DSL marker/post-sha asserts FAIL rc1.
Default run removes its own scratch; post-cleanup run -> PASS rc0.
"""
import hashlib
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-buglesslane4"
AUDIT = ROOT / "BUGLESSLANE4-AUDIT.md"

MM_REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
DSC_REL = "Platforms/Samsung/a71Pkg/a71.dsc"
INF_REL = "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf"
PH_REL = "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"
DSL_REL = "acpi/merged9/a71-merged9.dsl"
HEAP_RENAMED = '  {"DXE Heap", 0x9A917000, 0x012E9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},'
QTIMER_NEW = '  {"QTIMER", 0x17C00000, 0x00100000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},'

# tag: (patch file, sha256, size B, target rels in header order, hunk headers)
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
    "gic-timer-fix": ("a71pkg-gic-timer-fix.patch", "e5638f51de18beb7ea3bb36db429c92a1910018b75d7126ef3013b710ffbcf63", 846,
                    [DSC_REL], ["@@ -63,6 +63,18 @@"]),
    "memmap-modem": ("a71pkg-memmap-modem.patch", "b4226ed27318134ddcd1d597660526bcf5c6d68efb505b1baa902c1b44f34fcd", 1108,
                   [MM_REL], ["@@ -44,6 +44,12 @@"]),
    "memmap-heap-fix": ("memmap-heap-fix.patch", "aefa63a1627be680f698fa01b7ec878b886b55d5fa3b4535e153b56a7d187975", 1282,
                      [MM_REL], ["@@ -94,7 +94,13 @@"]),
    "memmap-heap2-fix": ("memmap-heap2-fix.patch", "490c5228162deac24f9289ba11ea617d21ef2dba57f5c84418aa42480510777f", 1445,
                       [MM_REL], ["@@ -106,6 +106,12 @@"]),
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
             "gic-timer-fix", "memmap-modem", "memmap-heap-fix", "memmap-heap2-fix",
             "el3-cnt-enable", "xhci-input", "dwc3-host"]
FD18_CONT = ["D1", "D2", "D3", "D4", "D5", "gpu-v2"]
SCRIPT_STEPS = [
    "16 moorea-fixed AML step (acpi/moorea-fixed/*.aml) -> Silicium-ACPI/Silicon/Qualcomm/Moorea/*.aml",
    "17 merged9 DSDT step (acpi/merged9/a71-merged9.dsl, iasl -vw 6035) -> Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml",
    "18 DWC3 vendor step (vendor/dwc3-host/Binaries/) -> uefi Binaries/a71 drivers",
]
CANON_RCS = [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0]
VAR_RCS = [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1]
# rel -> (size B, sha256); None/absent = ABSENT pristine (new file step 1)
SOURCE_PINS = {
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
# main tree final (after FD18 continuation, fuzz=0 canonical) rel -> (size, sha)
POST_SHA_MAIN = {
    "Platforms/Samsung/a71Pkg/Include/APRIORI.inc": (4813, "aa1c1842ffc87d4005051d816e0d38de5d1dc78499b9d7a13af419f4af26d5a7"),
    "Platforms/Samsung/a71Pkg/Include/DXE.inc": (6169, "d8595cc10651b5496ffa541c7e877d889f2e6a93e166f23c68625db6c4c4f71d"),
    MM_REL: (13531, "54fd329da74dab1e0083c967af3677620a10e337b1ee916e7544f7519e0d4609"),
    DSC_REL: (5415, "40e25882b5ebcda449aea22fa0c7eefcb7c89ad168b368f3c383e40256528d0d"),
    "Platforms/Samsung/a71Pkg/a71.fdf": (4580, "ded3248ad1be533e263bee12992d8742a184221341505937eed83a48178b19eb"),
    INF_REL: (464, "ca6a0f430be9379c7237ff1a5aa7327d9b50df20b65efef20f5da0d7f48aef63"),
    PH_REL: (701, "2caf2056c6df35389b9c36490ed05b64c61224cae23d37e63d5ce0aec4dbb441"),
    "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c": (5110, "6a225a3feb4cb50e5f6c4ceedbeffdb2b0ee8629fb34e1b047cbce0c3cdd845c"),
    "Silicon/Silicium/SiliciumPkg/Sec/Sec.c": (5469, "6c33400b7cc74595b11aadf79353fe12d27950ae2ba8e00c0d14bb7af39ad688"),
    "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc": (20302, "b1528cda16235f31b7550b86a54c5273267aa6a9ba614514b934cabd6399e29e"),
    DSL_REL: (162122, "92f0bd22941d82b1e6e20f59ace960b432609541d88c1961c02658ec7298abd4"),
}
MM_PRE_FD18_SHA = "9854437d23ee07c35adeb43a134c3b96fffaca91c0fb83aee9903cc1e2a45d3b"
MM_PRE_FD18_SIZE = 13521
PROBE_MM_SHA = "0fec3c1dddaa59301ac6a8257fed835cda918979a527e48e9083c7bd96d68366"
PROBE_MM_SIZE = 13947
AUDIT_TOKENS = [
    "BUGLESSLANE4-CANONICAL-13OF15-FUZZ0-GIC+HEAP2-REJECT-NOPATCH3-FD18CONT-6OF6-RC0",
    "Hunk #1 FAILED at 63.", "Hunk #1 FAILED at 106.",
    "succeeded at 57 (offset -6 lines)", "succeeded at 70 (offset 26 lines)",
    "succeeded at 100 (offset 6 lines)", "succeeded at 98 (offset 2 lines)",
    "succeeded at 84 (offset 2 lines)", "succeeded at 162 (offset 61 lines)",
    "succeeded at 62 with fuzz 1 (offset -1 lines)", "succeeded at 107 with fuzz 1 (offset 1 line)",
    "NO-PATCH-FILE", "tmp/phase-buglesslane4/", HEAP_RENAMED, QTIMER_NEW,
    MM_PRE_FD18_SHA, PROBE_MM_SHA,
] + [v[1] for v in PATCHES.values()] \
  + [str(s) for v in POST_SHA_MAIN.values() for s in v] \
  + [str(s) for v in SOURCE_PINS.values() if v for s in v]


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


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


def run_patch(tree, patch_path, tag, fuzz=0):
    cmd = ["nice", "-n", "10", "patch", "--batch", f"--fuzz={fuzz}", "-p1",
           "-d", str(tree), "-i", str(pathlib.Path(patch_path).resolve())]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=10,
                       stdin=subprocess.DEVNULL)
    out = r.stdout + r.stderr
    print(f"APPLY {tag} rc={r.returncode} fuzz={fuzz}")
    for line in out.splitlines():
        print(f"  | {line}")
    return r.returncode, out


def build_tree(name, patch_paths):
    t = SCRATCH / name
    rels = sorted({rel for _tag, (_f, _s, _z, files, _h) in PATCHES.items() for rel in files})
    for rel in rels:
        dst = t / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        src = src_path(rel)
        if src.is_file():
            shutil.copyfile(src, dst)
        else:
            print(f"COPY {name} ABSENT-NEW {rel} (src {src} absent pristine)")
    return t


def apply_seq(tree, patch_paths, seq, label, fuzz_map=None):
    fuzz_map = fuzz_map or {}
    rcs, outs = [], {}
    for tag in seq:
        rc, out = run_patch(tree, patch_paths[tag], f"{label}/{tag}", fuzz_map.get(tag, 0))
        rcs.append(rc)
        outs[tag] = out
    return rcs, outs


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    if AUDIT.is_file():
        atext = AUDIT.read_text(errors="replace")
        fails += [f"audit token missing: {t!r}" for t in AUDIT_TOKENS if t not in atext]
    else:
        fails.append(f"audit missing: {AUDIT}")
    patch_paths = {}
    for tag, (fname, pin, size, files, hunks) in PATCHES.items():
        p = ROOT / "patches" / fname
        patch_paths[tag] = p
        actual = sha(p) if p.is_file() else "ABSENT"
        print(f"PATCH-SHA {tag} {fname} size={p.stat().st_size if p.is_file() else -1} sha={actual}")
        if actual != pin or (p.is_file() and p.stat().st_size != size):
            fails.append(f"{tag}: patch pin mismatch")
        fails += scope(tag, p, files, hunks)
    # source pins (read-only before/after)
    src_before = {}
    for rel, pin in SOURCE_PINS.items():
        sp = src_path(rel)
        if pin is None:
            if sp.is_file():
                fails.append(f"source {rel} unexpectedly present pristine")
            print(f"SOURCE-SHA {rel} ABSENT pristine (new file, step 1 creates)")
            src_before[rel] = None
        else:
            ok = sp.is_file() and (sp.stat().st_size, sha(sp)) == pin
            print(f"SOURCE-SHA {rel} size={sp.stat().st_size if sp.is_file() else -1} sha={sha(sp) if sp.is_file() else 'ABSENT'}")
            if not ok:
                fails.append(f"source pin mismatch {rel}")
            src_before[rel] = sha(sp) if sp.is_file() else None
    # static failure-cause asserts (patch texts only)
    gic_txt = patch_paths["gic-timer-fix"].read_text(errors="replace")
    mu_txt = patch_paths["mu-sister-sync"].read_text(errors="replace")
    false_line = "gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad|FALSE"
    if f" {false_line}" not in gic_txt and false_line not in gic_txt:
        fails.append("gic first context FALSE line not in gic patch")
    if f"-  {false_line}" not in mu_txt:
        fails.append("mu-sister removal of FALSE line not verbatim (gic root cause)")
    heap2_lines = patch_paths["memmap-heap2-fix"].read_text(errors="replace").splitlines()
    hi = heap2_lines.index("@@ -106,6 +106,12 @@")
    ctx = [l for l in heap2_lines[hi + 1:] if l.startswith(" ")]
    adds = [l for l in heap2_lines[hi + 1:] if l.startswith("+") and not l.startswith("+++")]
    print(f"HEAP2-STATIC header_old=6 context_lines={len(ctx)} added_lines={len(adds)}")
    if len(ctx) != 5 or len(adds) != 6:
        fails.append("heap2 static count drift (expected 5 context / 6 added vs header 6/12)")

    shutil.rmtree(SCRATCH, ignore_errors=True)
    if seed:
        seed_dir = SCRATCH / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        flipped = seed_dir / "merged10-gpu0-crs-v2.seed.patch"
        raw = patch_paths["gpu-v2"].read_bytes().replace(b"0x05060000", b"0x05060001")
        assert raw != patch_paths["gpu-v2"].read_bytes(), "seed flip had no effect"
        flipped.write_bytes(raw)
        print(f"SEED flipped gpu-v2 copy at {flipped} (must FAIL rc1)")
        patch_paths["gpu-v2"] = flipped

    try:
        # --- main: canonical 1-15 (fuzz=0), 16-18 NO-PATCH-FILE, then FD18 cont ---
        tm = build_tree("main", patch_paths)
        rcs, outs = apply_seq(tm, patch_paths, CANONICAL, "main")
        print(f"CANONICAL-RCS {rcs}")
        if rcs != CANON_RCS:
            fails.append(f"canonical rcs {rcs} != {CANON_RCS}")
        for tag, tok in [("memmap-reserved", "succeeded at 57 (offset -6 lines)"),
                         ("memmap-modem", "succeeded at 70 (offset 26 lines)"),
                         ("memmap-heap-fix", "succeeded at 100 (offset 6 lines)"),
                         ("xhci-input", "succeeded at 98 (offset 2 lines)"),
                         ("dwc3-host", "succeeded at 84 (offset 2 lines)"),
                         ("gic-timer-fix", "Hunk #1 FAILED at 63."),
                         ("memmap-heap2-fix", "Hunk #1 FAILED at 106.")]:
            if tok not in outs[tag]:
                fails.append(f"main {tag}: expected {tok!r}")
        for s in SCRIPT_STEPS:
            print(f"SKIP NO-PATCH-FILE {s}")
        mm_pre = tm / MM_REL
        pre_sha, pre_size = sha(mm_pre), mm_pre.stat().st_size
        print(f"MAIN-PRE-FD18 MM size={pre_size} sha={pre_sha}")
        if (pre_sha, pre_size) != (MM_PRE_FD18_SHA, MM_PRE_FD18_SIZE):
            fails.append("main pre-FD18 MM sha/size mismatch (BUGLESSLANE3 C pin)")
        rcs18, outs18 = apply_seq(tm, patch_paths, FD18_CONT, "main-fd18")
        print(f"FD18CONT-RCS {rcs18}")
        if rcs18 != [0] * 6:
            fails.append(f"FD18 cont rcs {rcs18} != all 0")
        if "succeeded at 162 (offset 61 lines)" not in outs18["D4"]:
            fails.append("FD18 D4: expected QTIMER succeeded at 162 (offset 61 lines)")
        for tok in ["succeeded at 108 (offset 5 lines).", "succeeded at 123 (offset 5 lines).",
                    "succeeded at 136 (offset 5 lines).", "succeeded at 153 (offset 5 lines).",
                    "succeeded at 161 (offset 5 lines)."]:
            if tok not in outs18["D5"]:
                fails.append(f"FD18 D5: expected {tok!r}")

        # --- variant: heap-fix BEFORE modem (steps 1-12 reordered peer swap) ---
        tv = build_tree("variant", patch_paths)
        var_seq = CANONICAL[:8] + ["gic-timer-fix", "memmap-heap-fix", "memmap-modem", "memmap-heap2-fix"]
        rcs_v, outs_v = apply_seq(tv, patch_paths, var_seq, "var")
        print(f"VARIANT-RCS {rcs_v}")
        if rcs_v != VAR_RCS:
            fails.append(f"variant rcs {rcs_v} != {VAR_RCS}")
        mm_var = tv / MM_REL
        print(f"VARIANT MM size={mm_var.stat().st_size} sha={sha(mm_var)}")
        if sha(mm_var) != pre_sha or mm_var.stat().st_size != pre_size:
            fails.append("variant MM != main pre-FD18 MM (heap/modem order-sensitive)")

        # --- probe (diagnostic only): gic+heap2 fuzz=1, rest fuzz=0, + FD18 cont ---
        tp = build_tree("probe", patch_paths)
        rcs_p, outs_p = apply_seq(tp, patch_paths, CANONICAL, "probe", {"gic-timer-fix": 1, "memmap-heap2-fix": 1})
        print(f"PROBE-RCS {rcs_p}")
        if rcs_p != [0] * 15:
            fails.append(f"probe canonical-with-fuzz1 rcs {rcs_p} != all 0")
        if "succeeded at 62 with fuzz 1 (offset -1 lines)" not in outs_p["gic-timer-fix"]:
            fails.append("probe gic: expected succeeded at 62 with fuzz 1 (offset -1 lines)")
        if "succeeded at 107 with fuzz 1 (offset 1 line)" not in outs_p["memmap-heap2-fix"]:
            fails.append("probe heap2: expected succeeded at 107 with fuzz 1 (offset 1 line)")
        rcs_p18, _ = apply_seq(tp, patch_paths, FD18_CONT, "probe-fd18")
        if rcs_p18 != [0] * 6:
            fails.append(f"probe FD18 cont rcs {rcs_p18} != all 0")

        # --- markers + post shas on main final ---
        mm_text = (tm / MM_REL).read_text(errors="replace")
        heap_lines = [l for l in mm_text.splitlines() if "DXE Heap" in l and l.strip().startswith("{")]
        print(f"MARKER DXE-Heap-exact count={mm_text.count(chr(34) + 'DXE Heap' + chr(34) + ',')} lines={heap_lines}")
        if heap_lines != [HEAP_RENAMED] or mm_text.count('{"DXE Heap Upper",') != 0:
            fails.append("main final DXE Heap sole-site marker mismatch")
        for name in ["DRAM Above Kernel", "DRAM Above Kernel 2", "DRAM Above Kernel 3",
                     "DRAM Above Kernel 4", "DRAM Above Kernel 5",
                     "DRAM Above Payload", "DRAM Above Payload 2"]:
            c = mm_text.count(f'"{name}",')
            print(f"MARKER name {name!r} count={c}")
            if c != 1:
                fails.append(f"main final name {name!r} count {c} != 1")
        qt = [l for l in mm_text.splitlines() if '"QTIMER"' in l]
        print(f"MARKER QTIMER lines={qt}")
        if qt != [QTIMER_NEW]:
            fails.append("main final QTIMER line mismatch")
        ph_text = (tm / PH_REL).read_text(errors="replace")
        cntfrq = [l for l in ph_text.splitlines() if "cntfrq_el0" in l]
        cnthctl = [l for l in ph_text.splitlines() if "cnthctl_el2" in l]
        print(f"MARKER cntfrq_el0 lines={cntfrq} count={ph_text.count('cntfrq_el0')} cnthctl_el2 count={ph_text.count('cnthctl_el2')} 19200000 count={ph_text.count('19200000')}")
        if len(cntfrq) != 2 or ph_text.count("cnthctl_el2") != 2 or ph_text.count("19200000") != 1:
            fails.append("main final el3 cntfrq/cnthctl marker mismatch")
        dsl_text = (tm / DSL_REL).read_text(errors="replace")
        gpu_marker = "Memory32Fixed (ReadWrite, 0x05060000, 0x0002D000)"
        print(f"MARKER DSL gpu-v2 {gpu_marker!r} count={dsl_text.count(gpu_marker)} 0x0000014C count={dsl_text.count('0x0000014C')}")
        if dsl_text.count(gpu_marker) != 1 or dsl_text.count("0x0000014C") != 1:
            fails.append("main final gpu-v2 DSL marker mismatch")
        dsc_text = (tm / DSC_REL).read_text(errors="replace")
        print(f"MARKER main a71.dsc PcdArmArchTimerVirtIntrNum|19 count={dsc_text.count('PcdArmArchTimerVirtIntrNum|19')} (gic fuzz0-rejected, expect 0)")
        if dsc_text.count("PcdArmArchTimerVirtIntrNum|19") != 0:
            fails.append("main a71.dsc unexpectedly has gic PCD (canonical must stay fuzz0)")
        probe_mm = (tp / MM_REL).read_text(errors="replace")
        probe_dsc = (tp / DSC_REL).read_text(errors="replace")
        print(f"PROBE MM heap2-comment count={probe_mm.count('GCD-AUDIT (heap2 NEGATIVE)')} gic-PCD counts={probe_dsc.count('PcdArmArchTimerVirtIntrNum|19')}/{probe_dsc.count('PcdArmArchTimerHypIntrNum|16')}")
        if probe_mm.count("GCD-AUDIT (heap2 NEGATIVE)") != 1 \
                or probe_dsc.count("PcdArmArchTimerVirtIntrNum|19") != 1 \
                or probe_dsc.count("PcdArmArchTimerHypIntrNum|16") != 1:
            fails.append("probe gic/heap2 applied-marker mismatch")
        if seed and "0x05060001" not in dsl_text:
            fails.append("seed: flipped gpu marker 0x05060001 missing in DSL (seed ineffective)")

        rej = {}
        for label, tree in [("main", tm), ("variant", tv), ("probe", tp)]:
            rej[label] = sorted(str(p.relative_to(tree)) for p in tree.rglob("*.rej"))
        print(f"REJ {rej}")
        want_rej = sorted([f"{MM_REL}.rej", f"{DSC_REL}.rej"])
        if rej["main"] != want_rej or rej["variant"] != want_rej:
            fails.append(f"main/variant rej mismatch {rej}")
        if rej["probe"] != []:
            fails.append(f"probe rej unexpected {rej['probe']}")
        for rel, pin in sorted(POST_SHA_MAIN.items()):
            p = tm / rel
            got = (p.stat().st_size, sha(p)) if p.is_file() else (-1, "ABSENT")
            print(f"POST-SHA main {rel} size={got[0]} sha={got[1]}")
            if not seed and got != pin:
                fails.append(f"main post sha/size mismatch {rel}")
        if not seed:
            pp = tp / MM_REL
            print(f"POST-SHA probe {MM_REL} size={pp.stat().st_size} sha={sha(pp)}")
            if (pp.stat().st_size, sha(pp)) != (PROBE_MM_SIZE, PROBE_MM_SHA):
                fails.append("probe MM post sha/size mismatch")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH-CLEANED present={SCRATCH.exists()}")

    for rel, before in src_before.items():
        sp = src_path(rel)
        now = sha(sp) if sp.is_file() else None
        if now != before:
            fails.append(f"source changed by harness: {rel}")
    for tag, (fname, pin, _z, _f, _h) in PATCHES.items():
        p = ROOT / "patches" / fname
        if p.is_file() and sha(p) != pin:
            fails.append(f"patch changed by harness: {tag}")

    print("checks: 21 patch pins+headers/hunks, 11 source pins (INF absent-new), "
          "static gic-false-line/heap2-count causes, main canonical fuzz0 rcs + offsets + "
          "16-18 NO-PATCH-FILE + pre-FD18 MM pin, FD18 cont rcs + D4/D5 offsets, "
          "variant heap-before-modem MM equality, probe fuzz1 markers/sha, "
          "final markers (DXE Heap sole, DRAM names x1, QTIMER, cntfrq x2, gpu-v2 DSL), "
          "rej sets, 11 main post shas, audit tokens, sources/patches re-hash")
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
