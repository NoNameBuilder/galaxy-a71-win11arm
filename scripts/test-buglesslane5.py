#!/usr/bin/env python3
"""BUGLESSLANE5 harness (stdlib only): regen gic step9 + heap2 step12 fuzz0.

Scratch copies only under tmp/phase-buglesslane5/, originals in patches/
read-only (never edited), `nice -n 10 patch --batch -p1`, timeout 10s.
Regen patches are produced in scratch by `diff -u -U1` between canonical
preimage (step1-8 for gic, step1-11 for heap2) and fuzz1-original end state,
then must apply fuzz0 rc0 with identical end-state sha and identical
changed (+/-) lines vs originals. Deliverable copies must exist at
patches/<orig>.fuzz0.patch (new files) and match scratch regen bytes.
--seed flips regen gic PcdArmArchTimerVirtIntrNum|19 -> |18 in a scratch
copy -> equivalence/marker asserts FAIL rc1. Default run cleans scratch.
"""
import hashlib
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-buglesslane5"
AUDIT = ROOT / "BUGLESSLANE5-AUDIT.md"

MM_REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
DSC_REL = "Platforms/Samsung/a71Pkg/a71.dsc"
INF_REL = "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf"
PH_REL = "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"
HEAP_RENAMED = '  {"DXE Heap", 0x9A917000, 0x012E9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},'

# tag: (fname, sha256, size B, target rels, hunk headers) — canonical 15, lane4 pins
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
}
CANONICAL = list(PATCHES)  # steps 1-15 in lane4 order
STAGE8 = CANONICAL[:8]
TARGETS = [DSC_REL, "Platforms/Samsung/a71Pkg/a71.fdf", INF_REL,
           "Platforms/Samsung/a71Pkg/Include/DXE.inc",
           "Platforms/Samsung/a71Pkg/Include/APRIORI.inc", MM_REL, PH_REL,
           "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"]
SOURCE_PINS = {
    DSC_REL: (5712, "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53"),
    "Platforms/Samsung/a71Pkg/a71.fdf": (4596, "1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f"),
    INF_REL: None,
    "Platforms/Samsung/a71Pkg/Include/DXE.inc": (5078, "80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3"),
    "Platforms/Samsung/a71Pkg/Include/APRIORI.inc": (4526, "44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a"),
    MM_REL: (9123, "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99"),
    PH_REL: (212, "a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8"),
    "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc": (20259, "8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132"),
}
REGEN = {  # tag -> (target rel, regen basename suffix)
    "gic-timer-fix": DSC_REL,
    "memmap-heap2-fix": MM_REL,
}
# Filled after first proven generation; harness asserts these pins vs live regen.
REGEN_PINS = {
    "gic-timer-fix": (721, "d884a39680793468f8837f129bc9921e4910fa18435d571c00b9a3ff4c7a15f3"),
    "memmap-heap2-fix": (724, "b321bd78363d700545e74161331345329b64b0bc848ca5ab750459536754fe35"),
}
END_PINS = {
    "gic-timer-fix": (6006, "c81bb8cb17b09c27bef11a920eeb1b2a0a1a52fc72aa1cc6157a9122d1c659b9"),
    "memmap-heap2-fix": (13937, "8e35e293d3a50e4746f997a801fe40dfc182a407b9c83714081d65d84ef68121"),
}
VERDICT = "BUGLESSLANE5-REGEN2-FUZZ0-RC0-ENDSHA-IDENTICAL-FULLSEQ-ALL-FUZZ0"
AUDIT_TOKENS = [
    VERDICT, "Hunk #1 FAILED at 63.", "Hunk #1 FAILED at 106.",
    "succeeded at 62 with fuzz 1 (offset -1 lines)",
    "succeeded at 107 with fuzz 1 (offset 1 line)",
    "succeeded at 57 (offset -6 lines)", "succeeded at 70 (offset 26 lines)",
    "succeeded at 100 (offset 6 lines)", "tmp/phase-buglesslane5/",
    "patches/a71pkg-gic-timer-fix.patch.fuzz0.patch",
    "patches/memmap-heap2-fix.patch.fuzz0.patch",
    "REGEN_PINS", "END_PINS", HEAP_RENAMED,
    "ALL-FUZZ0", "GCD-AUDIT (heap2 NEGATIVE)",
]  # __TOKENS__


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def size_sha(p):
    p = pathlib.Path(p)
    return (p.stat().st_size, sha(p)) if p.is_file() else (-1, "ABSENT")


def changed_lines(path):
    out = []
    for l in pathlib.Path(path).read_text(errors="replace").splitlines():
        if (l.startswith("+") and not l.startswith("+++")) or (l.startswith("-") and not l.startswith("---")):
            out.append(l)
    return out


def run_patch(tree, patch_path, tag, fuzz=0):
    cmd = ["nice", "-n", "10", "patch", "--batch", f"--fuzz={fuzz}", "-p1",
           "-d", str(tree), "-i", str(pathlib.Path(patch_path).resolve())]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=10, stdin=subprocess.DEVNULL)
    out = r.stdout + r.stderr
    print(f"APPLY {tag} rc={r.returncode} fuzz={fuzz}")
    for line in out.splitlines():
        print(f"  | {line}")
    return r.returncode, out


def apply_seq(tree, paths, seq, label, fuzz_map=None):
    fuzz_map = fuzz_map or {}
    rcs, outs = [], {}
    for tag in seq:
        rc, out = run_patch(tree, paths[tag], f"{label}/{tag}", fuzz_map.get(tag, 0))
        rcs.append(rc); outs[tag] = out
    return rcs, outs


def build_tree(name):
    t = SCRATCH / name
    for rel in TARGETS:
        dst = t / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        src = UEFI / rel
        if src.is_file():
            shutil.copyfile(src, dst)
        else:
            print(f"COPY {name} ABSENT-NEW {rel} (src absent pristine)")
    return t


def clone(src_tree, name):
    dst = SCRATCH / name
    shutil.copytree(src_tree, dst)
    return dst


def gen_regen(tag, rel, pre_file, end_file, out_path):
    cmd = ["nice", "-n", "10", "diff", "-U1",
           f"--label=a/{rel}", f"--label=b/{rel}", str(pre_file), str(end_file)]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
    print(f"GEN {tag} diff rc={r.returncode} (1=differs expected)")
    for line in r.stdout.splitlines():
        print(f"  | {line}")
    if r.returncode != 1 or not r.stdout:
        return None
    out_path.write_text(r.stdout)
    return out_path


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH} seed={seed}")
    if AUDIT.is_file():
        atext = AUDIT.read_text(errors="replace")
        toks = AUDIT_TOKENS + [v[1] for v in REGEN_PINS.values()] + [str(s) for v in REGEN_PINS.values() for s in v] \
            + [v[1] for v in END_PINS.values()] + [str(s) for v in END_PINS.values() for s in v]
        # END_PINS values are tuples; flatten above already handled via str(s) loop fix below
        flat = []
        for _sz, _sh in list(REGEN_PINS.values()) + list(END_PINS.values()):
            flat += [str(_sz), _sh]
        fails += [f"audit token missing: {t!r}" for t in toks + flat if t not in atext]
    else:
        fails.append(f"audit missing: {AUDIT}")

    # 1. pin originals; copy verbatim into scratch/patches-orig/
    orig_paths = {}
    for tag, (fname, pin, size, files, hunks) in PATCHES.items():
        p = ROOT / "patches" / fname
        sz, actual = size_sha(p)
        print(f"PATCH-SHA {tag} {fname} size={sz} sha={actual}")
        if (sz, actual) != (size, pin):
            fails.append(f"{tag}: patch pin mismatch")
        if p.is_file():
            lines = p.read_text(errors="replace").splitlines()
            got_hunks = [l for l in lines if l.startswith("@@")]
            if got_hunks != hunks:
                fails.append(f"{tag}: hunk headers mismatch {got_hunks}")
        orig_paths[tag] = p
    src_before = {}
    for rel, pin in SOURCE_PINS.items():
        sp = UEFI / rel
        if pin is None:
            if sp.is_file():
                fails.append(f"source {rel} unexpectedly present pristine")
            print(f"SOURCE-SHA {rel} ABSENT pristine (new file step 1)")
            src_before[rel] = None
        else:
            got = size_sha(sp)
            print(f"SOURCE-SHA {rel} size={got[0]} sha={got[1]}")
            if got != pin:
                fails.append(f"source pin mismatch {rel}")
            src_before[rel] = got[1] if sp.is_file() else None

    shutil.rmtree(SCRATCH, ignore_errors=True)
    (SCRATCH / "patches-orig").mkdir(parents=True)
    (SCRATCH / "patches-regen").mkdir(parents=True)
    (SCRATCH / "snapshots").mkdir(parents=True)
    scratch_orig = {}
    for tag, p in orig_paths.items():
        dst = SCRATCH / "patches-orig" / p.name
        shutil.copyfile(p, dst)
        scratch_orig[tag] = dst
        if sha(dst) != sha(p):
            fails.append(f"scratch copy differs: {tag}")
    print(f"ORIG-COPY gic {size_sha(scratch_orig['gic-timer-fix'])} heap2 {size_sha(scratch_orig['memmap-heap2-fix'])}")

    # stage8 = steps 1-8 fuzz0 (lane4 stage method)
    stage8 = build_tree("stage8")
    rcs8, outs8 = apply_seq(stage8, scratch_orig, STAGE8, "stage8")
    print(f"STAGE8-RCS {rcs8}")
    if rcs8 != [0] * 8:
        fails.append(f"stage1-8 rcs {rcs8} != all 0")
    if "succeeded at 57 (offset -6 lines)" not in outs8["memmap-reserved"]:
        fails.append("stage8 reserved offset text mismatch")

    regen_paths = {}
    end_info = {}  # tag -> dict(pre=(sz,sha), fuzz1=(sz,sha), regen=(sz,sha), regen_patch=(sz,sha))
    try:
        # ---- STEP 9 gic: preimage = stage8 DSC ----
        pre_dsc = stage8 / DSC_REL
        snap_dsc = SCRATCH / "snapshots" / "pre9-a71.dsc"
        shutil.copyfile(pre_dsc, snap_dsc)
        pre9 = size_sha(snap_dsc)
        print(f"PRE9 DSC size={pre9[0]} sha={pre9[1]}")
        # fuzz0 original must FAIL rc1
        t = clone(stage8, "gic-fuzz0-fail")
        rc, out = run_patch(t, scratch_orig["gic-timer-fix"], "gic-fuzz0-fail/gic-timer-fix", 0)
        print(f"GIC-FUZZ0-FAIL rc={rc}")
        if rc != 1 or "Hunk #1 FAILED at 63." not in out:
            fails.append(f"gic fuzz0 orig expected rc1 FAILED at 63, got rc={rc} {out!r}")
        if size_sha(t / DSC_REL) != pre9:
            fails.append("gic fuzz0 fail mutated DSC (unexpected)")
        # fuzz1 original end-state
        t = clone(stage8, "gic-fuzz1")
        rc, out = run_patch(t, scratch_orig["gic-timer-fix"], "gic-fuzz1/gic-timer-fix", 1)
        if rc != 0 or "succeeded at 62 with fuzz 1 (offset -1 lines)" not in out:
            fails.append(f"gic fuzz1 orig expected rc0 succeeded-at-62, got rc={rc}")
        end9_fuzz1 = size_sha(t / DSC_REL)
        print(f"GIC-FUZZ1-END DSC size={end9_fuzz1[0]} sha={end9_fuzz1[1]}")
        # regen via diff -U1 preimage -> fuzz1 end
        regen_name = PATCHES["gic-timer-fix"][0] + ".fuzz0.patch"
        rp = SCRATCH / "patches-regen" / regen_name
        if gen_regen("gic-timer-fix", DSC_REL, snap_dsc, t / DSC_REL, rp) is None:
            fails.append("gic regen diff failed")
        regen_paths["gic-timer-fix"] = rp
        # +/- identity vs original (ordered == set identity too)
        oc, rc_lines = changed_lines(scratch_orig["gic-timer-fix"]), changed_lines(rp) if rp.is_file() else []
        print(f"GIC-CHANGED orig={len(oc)} regen={len(rc_lines)} identical_ordered={oc == rc_lines} identical_set={set(oc) == set(rc_lines)}")
        if oc != rc_lines:
            fails.append("gic regen changed (+/-) lines != original")
        # fuzz0 regen apply
        t2 = clone(stage8, "gic-regen")
        rc, out = run_patch(t2, rp, "gic-regen/gic-timer-fix", 0)
        print(f"GIC-REGEN-FUZZ0 rc={rc} out_lines={[l for l in out.splitlines() if 'Hunk' in l or 'patching' in l]}")
        if rc != 0:
            fails.append(f"gic regen fuzz0 rc={rc} != 0")
        end9_regen = size_sha(t2 / DSC_REL)
        print(f"GIC-REGEN-END DSC size={end9_regen[0]} sha={end9_regen[1]} identical_to_fuzz1={end9_regen == end9_fuzz1}")
        if end9_regen != end9_fuzz1:
            fails.append("gic end-state sha fuzz1-orig != fuzz0-regen")
        end_info["gic-timer-fix"] = dict(pre=pre9, fuzz1=end9_fuzz1, regen=end9_regen,
                                         patch=size_sha(rp))

        # ---- STEP 12 heap2: preimage = stage8 + modem(10) + heap-fix(11) ----
        stage11 = build_tree("stage11")
        rcs_pre, outs_pre = apply_seq(stage11, scratch_orig, STAGE8 + ["memmap-modem", "memmap-heap-fix"], "stage11")
        print(f"STAGE11-RCS {rcs_pre}")
        if rcs_pre != [0] * 10:
            fails.append(f"stage1-11 (MM) rcs {rcs_pre} != all 0")
        if "succeeded at 70 (offset 26 lines)" not in outs_pre["memmap-modem"]:
            fails.append("stage11 modem offset text mismatch")
        if "succeeded at 100 (offset 6 lines)" not in outs_pre["memmap-heap-fix"]:
            fails.append("stage11 heap-fix offset text mismatch")
        pre_mm = stage11 / MM_REL
        snap_mm = SCRATCH / "snapshots" / "pre12-MemoryMapLib.c"
        shutil.copyfile(pre_mm, snap_mm)
        pre12 = size_sha(snap_mm)
        print(f"PRE12 MM size={pre12[0]} sha={pre12[1]}")
        t = clone(stage11, "heap2-fuzz0-fail")
        rc, out = run_patch(t, scratch_orig["memmap-heap2-fix"], "heap2-fuzz0-fail/memmap-heap2-fix", 0)
        print(f"HEAP2-FUZZ0-FAIL rc={rc}")
        if rc != 1 or "Hunk #1 FAILED at 106." not in out:
            fails.append(f"heap2 fuzz0 orig expected rc1 FAILED at 106, got rc={rc} {out!r}")
        if size_sha(t / MM_REL) != pre12:
            fails.append("heap2 fuzz0 fail mutated MM (unexpected)")
        t = clone(stage11, "heap2-fuzz1")
        rc, out = run_patch(t, scratch_orig["memmap-heap2-fix"], "heap2-fuzz1/memmap-heap2-fix", 1)
        if rc != 0 or "succeeded at 107 with fuzz 1 (offset 1 line)" not in out:
            fails.append(f"heap2 fuzz1 orig expected rc0 succeeded-at-107, got rc={rc}")
        end12_fuzz1 = size_sha(t / MM_REL)
        print(f"HEAP2-FUZZ1-END MM size={end12_fuzz1[0]} sha={end12_fuzz1[1]}")
        regen_name2 = PATCHES["memmap-heap2-fix"][0] + ".fuzz0.patch"
        rp2 = SCRATCH / "patches-regen" / regen_name2
        if gen_regen("memmap-heap2-fix", MM_REL, snap_mm, t / MM_REL, rp2) is None:
            fails.append("heap2 regen diff failed")
        regen_paths["memmap-heap2-fix"] = rp2
        oc, rc_lines = changed_lines(scratch_orig["memmap-heap2-fix"]), changed_lines(rp2) if rp2.is_file() else []
        print(f"HEAP2-CHANGED orig={len(oc)} regen={len(rc_lines)} identical_ordered={oc == rc_lines} identical_set={set(oc) == set(rc_lines)}")
        if oc != rc_lines:
            fails.append("heap2 regen changed (+/-) lines != original")
        t2 = clone(stage11, "heap2-regen")
        rc, out = run_patch(t2, rp2, "heap2-regen/memmap-heap2-fix", 0)
        print(f"HEAP2-REGEN-FUZZ0 rc={rc} out_lines={[l for l in out.splitlines() if 'Hunk' in l or 'patching' in l]}")
        if rc != 0:
            fails.append(f"heap2 regen fuzz0 rc={rc} != 0")
        end12_regen = size_sha(t2 / MM_REL)
        print(f"HEAP2-REGEN-END MM size={end12_regen[0]} sha={end12_regen[1]} identical_to_fuzz1={end12_regen == end12_fuzz1}")
        if end12_regen != end12_fuzz1:
            fails.append("heap2 end-state sha fuzz1-orig != fuzz0-regen")
        end_info["memmap-heap2-fix"] = dict(pre=pre12, fuzz1=end12_fuzz1, regen=end12_regen,
                                           patch=size_sha(rp2))

        # deliverable copies at project patches/ (new files) must match scratch regen
        for tag in ("gic-timer-fix", "memmap-heap2-fix"):
            deliver = ROOT / "patches" / regen_paths[tag].name
            got = size_sha(deliver)
            want = size_sha(regen_paths[tag])
            print(f"REGEN-PATCH {tag} scratch={want} deliverable={deliver} {got} match={got == want}")
            if got != want:
                fails.append(f"deliverable regen mismatch/missing {tag}: {got} != {want}")
            if tag in REGEN_PINS and want != REGEN_PINS[tag]:
                fails.append(f"regen pin mismatch {tag}: {want} != {REGEN_PINS[tag]}")
            if tag in END_PINS and end_info[tag]["fuzz1"] != END_PINS[tag]:
                fails.append(f"end pin mismatch {tag}: {end_info[tag]['fuzz1']} != {END_PINS[tag]}")

        # seed substitution (after pins/equality on generated regen)
        apply_regen = dict(regen_paths)
        if seed:
            sd = SCRATCH / "seed"; sd.mkdir(parents=True, exist_ok=True)
            flipped = sd / regen_paths["gic-timer-fix"].name
            raw = regen_paths["gic-timer-fix"].read_bytes().replace(b"PcdArmArchTimerVirtIntrNum|19", b"PcdArmArchTimerVirtIntrNum|18")
            assert raw != regen_paths["gic-timer-fix"].read_bytes(), "seed flip had no effect"
            flipped.write_bytes(raw)
            oc, sc = changed_lines(scratch_orig["gic-timer-fix"]), changed_lines(flipped)
            print(f"SEED flipped gic regen {flipped} changed_identical={oc == sc} (must FAIL)")
            if oc == sc:
                fails.append("seed ineffective: changed lines still identical")
            apply_regen["gic-timer-fix"] = flipped
            # re-check equivalence with seeded patch on a fresh stage8 clone
            t3 = clone(stage8, "gic-seedcheck")
            rc3, _o = run_patch(t3, flipped, "gic-seedcheck/gic-timer-fix", 0)
            if rc3 == 0 and size_sha(t3 / DSC_REL) == end9_fuzz1:
                fails.append("seed ineffective: seeded end sha still identical")

        # ---- 4. full sequence, regenerated pair substituted, fuzz0 ----
        paths_full = dict(scratch_orig)
        paths_full.update(apply_regen)
        tf = build_tree("full")
        rcs_f, outs_f = apply_seq(tf, paths_full, CANONICAL, "full")
        print(f"FULL-RCS {rcs_f}")
        if rcs_f != [0] * 15:
            fails.append(f"full-seq rcs {rcs_f} != all 0 (ALL-FUZZ0 claim fails)")
        else:
            print("ALL-FUZZ0 full canonical 15/15 rc0 with regenerated pair")
        mm_text = (tf / MM_REL).read_text(errors="replace")
        dsc_text = (tf / DSC_REL).read_text(errors="replace")
        print(f"FULL-END DSC size={size_sha(tf / DSC_REL)[0]} sha={size_sha(tf / DSC_REL)[1]}")
        print(f"FULL-END MM size={size_sha(tf / MM_REL)[0]} sha={size_sha(tf / MM_REL)[1]}")
        if size_sha(tf / DSC_REL) != end9_fuzz1:
            fails.append("full DSC != gic fuzz1/regen end (13-15 must not touch DSC)")
        if size_sha(tf / MM_REL) != end12_fuzz1:
            fails.append("full MM != heap2 fuzz1/regen end (13-15 must not touch MM)")
        c_heap = mm_text.count('{"DXE Heap",')
        c_upper = mm_text.count('{"DXE Heap Upper",')
        heap_lines = [l for l in mm_text.splitlines() if l.strip().startswith('{"DXE Heap"')]
        print(f"MARKER DXE-Heap-exact count={c_heap} Upper count={c_upper} lines={heap_lines}")
        print(f"MARKER heap2-comment count={mm_text.count('GCD-AUDIT (heap2 NEGATIVE)')} "
              f"gic virt19={dsc_text.count('PcdArmArchTimerVirtIntrNum|19')} hyp16={dsc_text.count('PcdArmArchTimerHypIntrNum|16')} "
              f"virt18-seed={dsc_text.count('PcdArmArchTimerVirtIntrNum|18')}")
        if c_heap != 1 or c_upper != 0 or heap_lines != [HEAP_RENAMED]:
            fails.append("full DXE Heap sole-site marker mismatch (expect x1 / Upper x0)")
        if mm_text.count("GCD-AUDIT (heap2 NEGATIVE)") != 1:
            fails.append("full heap2 comment marker != x1")
        if dsc_text.count("PcdArmArchTimerVirtIntrNum|19") != 1 or dsc_text.count("PcdArmArchTimerHypIntrNum|16") != 1:
            fails.append("full gic PCD markers != x1/x1")
        rej = sorted(str(p.relative_to(tf)) for p in tf.rglob("*.rej"))
        print(f"REJ full={rej}")
        if rej != []:
            fails.append(f"full rej unexpected {rej}")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH-CLEANED present={SCRATCH.exists()}")

    for rel, before in src_before.items():
        sp = UEFI / rel
        now = sha(sp) if sp.is_file() else None
        if now != before:
            fails.append(f"source changed by harness: {rel}")
    for tag, (fname, pin, _z, _f, _h) in PATCHES.items():
        p = ROOT / "patches" / fname
        if p.is_file() and sha(p) != pin:
            fails.append(f"original patch changed by harness: {tag}")

    print("checks: 15 original pins + scratch verbatim copies, stage1-8 fuzz0, "
          "gic/heap2 fuzz0-fail rc1 FAILED63/106 + fuzz1 rc0 texts, diff -U1 regen, "
          "changed-line identity, regen fuzz0 rc0, end-sha equivalence, deliverable "
          "patches/*.fuzz0.patch match, full 15-step ALL-FUZZ0 + markers DXE-Heap x1/Upper x0, "
          "rej empty, sources/originals re-hash")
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
