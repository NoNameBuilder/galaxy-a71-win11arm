#!/usr/bin/env python3
"""BUGLESSLANE10 harness (stdlib only): Python fuzz over canonical patch replay.

Basis quoted from scripts/test-buglesslane8.py / test-buglesslane9.py (lane6):
PATCHES (canonical 15 + FD18-cont 6 = 21), SOURCE_PINS, POST_SHA, MM/DSC
post-step15 tokens. (1) Baseline: 21-step forward replay fuzz0 on scratch
copies (tmp/phase-buglesslane10/ only), final 11 pins vs lane6 POST_SHA.
(2) Fuzz: deterministic random.Random(0xF022) mutator, 20 cases (<=24),
classes cycle whitespace / MM-token-swap / a71.dsc-line-delete / tail-truncate
applied to scratch target copies BEFORE replay; full 21-step replay per case
via subprocess timeout 2s/step (per-case wall <=45s asserted, total fuzz wall
<=600s asserted, actuals printed). Continue-on-fail (no force, --batch
--fuzz=0); timeout breaks the case. Invariants per case: every step rc in
{0,1} and no timeout, no .rej outside scratch (targeted pre/post scans),
copy-tree core file set == staged set (+INF if created), reference sources
re-hashed unchanged, final markers ({"DXE Heap", in MM, 0x05060000 GPU line
in DSL) == baseline counts when rc-all-0. Cases classified all-0 /
first-fail-step (FAILED hunk first line verbatim). (3) Reverse spot-check:
first 3 all-0 fuzz cases (baseline fills if fewer), patch -R fuzz0 exact
reverse order, return vs mutated-pristine pins 11/11 with lane8 INF
zero-byte guard. --seed flips expectation on first known-fail fuzz case
(asserts it rc0) -> FAIL rc1. Default run removes scratch; PASS rc0.
Reference trees + patches/ read-only. nice -n 10 patch.
"""
import hashlib
import pathlib
import random
import re
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-buglesslane10"
PATCHDIR = ROOT / "patches"
MM_REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
DSC_REL = "Platforms/Samsung/a71Pkg/a71.dsc"
INF_REL = "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf"
PH_REL = "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"
DSL_REL = "acpi/merged9/a71-merged9.dsl"
FDF_REL = "Platforms/Samsung/a71Pkg/a71.fdf"
DXE_REL = "Platforms/Samsung/a71Pkg/Include/DXE.inc"
APRIORI_REL = "Platforms/Samsung/a71Pkg/Include/APRIORI.inc"
DSCINC_REL = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
SEC_REL = "Silicon/Silicium/SiliciumPkg/Sec/Sec.c"
MEMINIT_REL = "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c"
EMPTY_PIN = (0, "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
GPU_MARKER = "Memory32Fixed (ReadWrite, 0x05060000, 0x0002D000)"
HEAP_MARKER = '{"DXE Heap",'
MM_POST15 = (13937, "8e35e293d3a50e4746f997a801fe40dfc182a407b9c83714081d65d84ef68121")
DSC_POST15 = (6006, "c81bb8cb17b09c27bef11a920eeb1b2a0a1a52fc72aa1cc6157a9122d1c659b9")
NCASES = 20

# tag: (patch file, sha256, size B, target rels, hunk headers) -- lane8 verbatim, 21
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
SOURCE_PINS = {  # lane8 verbatim: pristine preimage pins (None = absent pristine)
    DSC_REL: (5712, "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53"),
    FDF_REL: (4596, "1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f"),
    INF_REL: None,
    DXE_REL: (5078, "80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3"),
    APRIORI_REL: (4526, "44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a"),
    MM_REL: (9123, "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99"),
    PH_REL: (212, "a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8"),
    DSCINC_REL: (20259, "8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132"),
    SEC_REL: (5158, "9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754"),
    MEMINIT_REL: (4891, "dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb"),
    DSL_REL: (161533, "c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b"),
}
POST_SHA = {  # lane8 verbatim: forward-final pins
    APRIORI_REL: (4813, "aa1c1842ffc87d4005051d816e0d38de5d1dc78499b9d7a13af419f4af26d5a7"),
    DXE_REL: (6169, "d8595cc10651b5496ffa541c7e877d889f2e6a93e166f23c68625db6c4c4f71d"),
    MM_REL: (13947, "0fec3c1dddaa59301ac6a8257fed835cda918979a527e48e9083c7bd96d68366"),
    DSC_REL: (6006, "c81bb8cb17b09c27bef11a920eeb1b2a0a1a52fc72aa1cc6157a9122d1c659b9"),
    FDF_REL: (4580, "ded3248ad1be533e263bee12992d8742a184221341505937eed83a48178b19eb"),
    INF_REL: (464, "ca6a0f430be9379c7237ff1a5aa7327d9b50df20b65efef20f5da0d7f48aef63"),
    PH_REL: (701, "2caf2056c6df35389b9c36490ed05b64c61224cae23d37e63d5ce0aec4dbb441"),
    MEMINIT_REL: (5110, "6a225a3feb4cb50e5f6c4ceedbeffdb2b0ee8629fb34e1b047cbce0c3cdd845c"),
    SEC_REL: (5469, "6c33400b7cc74595b11aadf79353fe12d27950ae2ba8e00c0d14bb7af39ad688"),
    DSCINC_REL: (20302, "b1528cda16235f31b7550b86a54c5273267aa6a9ba614514b934cabd6399e29e"),
    DSL_REL: (162122, "92f0bd22941d82b1e6e20f59ace960b432609541d88c1961c02658ec7298abd4"),
}
TARGET_RELS = sorted(SOURCE_PINS)
WS_FILES = [MM_REL, DSC_REL, DXE_REL, APRIORI_REL, FDF_REL, PH_REL, DSL_REL]
TRUNC_FILES = [MM_REL, DSC_REL, DXE_REL, APRIORI_REL, SEC_REL, PH_REL, MEMINIT_REL]
HEX = "0123456789abcdef"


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


def run_patch(tree, patch_path, tag, timeout=2, reverse=False, quiet_ok=True, label="APPLY"):
    cmd = ["nice", "-n", "10", "patch", "--batch", "--fuzz=0"]
    if reverse:
        cmd.append("-R")
    cmd += ["-p1", "-d", str(tree), "-i", str(pathlib.Path(patch_path).resolve())]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        rc, out = r.returncode, r.stdout + r.stderr
    except subprocess.TimeoutExpired as e:
        rc = "TIMEOUT"
        out = ""
        if e.stdout:
            out += e.stdout.decode(errors="replace") if isinstance(e.stdout, bytes) else str(e.stdout)
        if e.stderr:
            out += e.stderr.decode(errors="replace") if isinstance(e.stderr, bytes) else str(e.stderr)
    if not (quiet_ok and rc == 0):
        print(f"{label} {tag} rc={rc} fuzz=0 timeout={timeout}s")
        for line in out.splitlines()[:12]:
            print(f"  | {line}")
    return rc, out


def failed_line(out):
    for line in out.splitlines():
        if "FAILED" in line:
            return line.strip()
    ls = [l for l in out.splitlines() if l.strip()]
    return ls[0].strip() if ls else "<no output>"


def targeted_rej_outside():
    """*.rej in locations a stray patch could touch, excluding scratch."""
    hits = set()
    dirs = [ROOT, PATCHDIR, ROOT / "acpi/merged9"]
    for rel in TARGET_RELS:
        if not rel.startswith("acpi/"):
            dirs.append((UEFI / rel).parent)
    for d in dirs:
        if d.is_dir():
            for p in d.glob("*.rej"):
                hits.add(str(p))
    return hits


def sources_intact(fails, where):
    bad = []
    for rel, want in SOURCE_PINS.items():
        now = pin_of(src_path(rel))
        if now != want:
            bad.append(f"{where}: source changed {rel} now={now} want={want}")
    if bad:
        fails.extend(bad)
    return bad


def stage(work_dir):
    for rel in TARGET_RELS:
        src = src_path(rel)
        if src.is_file():
            dst = work_dir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)


def markers(work_dir):
    mm = (work_dir / MM_REL).read_text(errors="replace") if (work_dir / MM_REL).is_file() else ""
    dsl = (work_dir / DSL_REL).read_text(errors="replace") if (work_dir / DSL_REL).is_file() else ""
    return {HEAP_MARKER: mm.count(HEAP_MARKER), GPU_MARKER: dsl.count(GPU_MARKER)}


def mutate(rng, cls, work_dir):
    """One seeded mutation on scratch copies; returns spec dict (logged verbatim)."""
    if cls == "whitespace":
        rel = rng.choice(WS_FILES)
        text = (work_dir / rel).read_text(errors="replace")
        parts = text.split("\n")
        real = len(parts) - 1 if parts and parts[-1] == "" else len(parts)
        line = rng.randrange(real)
        parts[line] += " "
        (work_dir / rel).write_text("\n".join(parts))
        return {"class": cls, "file": rel, "line1": line + 1, "detail": "append-trailing-space",
                "line": parts[line].strip()[:90]}
    if cls == "token":
        rel = MM_REL
        text = (work_dir / rel).read_text(errors="replace")
        cands = []
        for li, line in enumerate(text.split("\n")):
            for m in re.finditer(r"0x[0-9A-Fa-f]+", line):
                cands.append((li, m.group(0)))
        li, tok = rng.choice(cands)
        pos = rng.randrange(2, len(tok))
        repl = rng.choice([c for c in HEX if c != tok[pos].lower()])
        newtok = tok[:pos] + repl + tok[pos + 1:]
        lines = text.split("\n")
        lines[li] = lines[li].replace(tok, newtok, 1)
        (work_dir / rel).write_text("\n".join(lines))
        return {"class": cls, "file": rel, "line1": li + 1, "detail": f"token {tok}->{newtok} digitpos={pos}"}
    if cls == "dsc-delete":
        rel = DSC_REL
        text = (work_dir / rel).read_text(errors="replace")
        lines = text.split("\n")
        real = len(lines) - 1 if lines and lines[-1] == "" else len(lines)
        li = rng.randrange(real)
        deleted = lines.pop(li)
        (work_dir / rel).write_text("\n".join(lines))
        return {"class": cls, "file": rel, "line1": li + 1, "detail": "delete-line",
                "line": deleted.strip()[:90]}
    # truncate
    rel = rng.choice(TRUNC_FILES)
    p = work_dir / rel
    data = p.read_bytes()
    k = rng.randint(1, 120)
    if k >= len(data):
        k = max(1, len(data) - 9)
    p.write_bytes(data[:len(data) - k])
    return {"class": cls, "file": rel, "line1": None,
            "detail": f"truncate-tail-{k}B keep={len(data) - k}B of {len(data)}B"}


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    print(f"TARGETS {len(TARGET_RELS)} {TARGET_RELS}")
    print(f"PATCH-STEPS 21 canonical15+FD18cont6 fuzz-cases={NCASES} seed=0xF022")
    if seed:
        print("SEED-ARMED expectation-flip: first known-fail fuzz case asserted rc0 -> FAIL expected")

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
    sources_intact(fails, "pre-run")
    rej_out0 = targeted_rej_outside()
    print(f"REJ-OUTSIDE-INITIAL {sorted(rej_out0)}")

    shutil.rmtree(SCRATCH, ignore_errors=True)
    baseline_work = SCRATCH / "baseline/work"
    baseline_work.mkdir(parents=True, exist_ok=True)
    stage(baseline_work)
    pristine_pins = {rel: pin_of(baseline_work / rel) for rel in TARGET_RELS}
    for rel in TARGET_RELS:
        print(f"BASELINE-PRISTINE {rel} {fmt_pin(pristine_pins[rel])}")
        if pristine_pins[rel] != SOURCE_PINS[rel]:
            fails.append(f"baseline pristine mismatch {rel}: {pristine_pins[rel]} != {SOURCE_PINS[rel]}")
    baseline_markers = None
    kept = []  # (caseid, work_path, mutated_pins) for reverse spot-check
    fuzz_wall = 0.0
    classifications = []  # (caseid, cls, kind, firstfail)
    try:
        # --- Task 1: baseline 21-step replay fuzz0 ---
        rcs = []
        for i, tag in enumerate(FORWARD_SEQ, 1):
            rc, out = run_patch(baseline_work, patch_paths[tag], f"base/{i}/{tag}", timeout=10, quiet_ok=False)
            rcs.append(rc)
            print(f"BASELINE step={i} tag={tag} patch={PATCHES[tag][0]} rc={rc}")
            if rc != 0:
                print(f"BASELINE-FAILURE step={i} tag={tag} firstline={failed_line(out)!r}")
        print(f"BASELINE-RCS {rcs}")
        if rcs != [0] * 21:
            fails.append(f"baseline rcs {rcs} != all 0 x21")
        match = 0
        for rel in TARGET_RELS:
            got = pin_of(baseline_work / rel)
            want = POST_SHA[rel]
            ok = got == want
            match += ok
            print(f"BASELINE-FINAL {rel} {fmt_pin(got)} expect={fmt_pin(want)} {'MATCH' if ok else 'DRIFT'}")
        print(f"BASELINE-FINAL-MATCH {match}/{len(TARGET_RELS)}")
        if match != len(TARGET_RELS):
            fails.append(f"baseline final pins {match}/{len(TARGET_RELS)} != all (drift headline above)")
        print(f"BASELINE-HEADLINE-MM final={fmt_pin(pin_of(baseline_work / MM_REL))} "
              f"post15-token={fmt_pin(MM_POST15)} lane6final={fmt_pin(POST_SHA[MM_REL])}")
        print(f"BASELINE-HEADLINE-DSC final={fmt_pin(pin_of(baseline_work / DSC_REL))} "
              f"post15-token={fmt_pin(DSC_POST15)}")
        baseline_markers = markers(baseline_work)
        print(f"BASELINE-MARKERS {baseline_markers}")
        if baseline_markers[HEAP_MARKER] != 1 or baseline_markers[GPU_MARKER] != 1:
            fails.append(f"baseline markers != 1/1: {baseline_markers}")
        rej_b = sorted(str(p.relative_to(baseline_work)) for p in baseline_work.rglob("*.rej"))
        print(f"BASELINE-REJ {rej_b}")

        # --- Task 2: seeded fuzz over scratch copies before replay ---
        rng = random.Random(0xF022)
        classes = ["whitespace", "token", "dsc-delete", "truncate"]
        present_base = {r for r in TARGET_RELS if SOURCE_PINS[r] is not None}
        fuzz_t0 = time.time()
        for ci in range(NCASES):
            caseid = f"case{ci:02d}"
            cls = classes[ci % 4]
            cdir = SCRATCH / caseid
            work = cdir / "work"
            work.mkdir(parents=True, exist_ok=True)
            stage(work)
            before = {rel: pin_of(work / rel) for rel in TARGET_RELS}
            spec = mutate(rng, cls, work)
            mut_pins = {rel: pin_of(work / rel) for rel in TARGET_RELS}
            print(f"CASE {caseid} SPEC class={spec['class']} file={spec['file']} line1={spec['line1']} "
                  f"detail={spec['detail']!r} line={spec.get('line')!r} "
                  f"pin-before={fmt_pin(before[spec['file']])} pin-after={fmt_pin(mut_pins[spec['file']])}")
            case_t0 = time.time()
            case_rcs, first_fail = [], None
            for i, tag in enumerate(FORWARD_SEQ, 1):
                rc, out = run_patch(work, patch_paths[tag], f"{caseid}/{i}/{tag}", timeout=2)
                case_rcs.append(rc)
                if rc == 0:
                    print(f"CASE-STEP {caseid} step={i} tag={tag} rc=0")
                else:
                    fl = failed_line(out)
                    print(f"CASE-STEP {caseid} step={i} tag={tag} rc={rc} first={fl!r}")
                    if first_fail is None:
                        first_fail = (i, tag, fl)
                    if rc not in (0, 1):
                        fails.append(f"{caseid} step{i} {tag} rc={rc} violates rc-in-{{0,1}} (timeout={rc == 'TIMEOUT'})")
                if rc == "TIMEOUT":
                    break
            elapsed = time.time() - case_t0
            fuzz_wall += elapsed
            # copy-tree core set (rej/orig artifacts are inside scratch, recorded separately)
            allfiles = {str(p.relative_to(work)) for p in work.rglob("*") if p.is_file()}
            artifacts = sorted(f for f in allfiles if f.endswith((".rej", ".orig")))
            core = allfiles - set(artifacts)
            missing = sorted(present_base - core)
            extra = sorted(core - present_base - {INF_REL})
            outside_bad = sources_intact(fails, caseid)
            rej_out = targeted_rej_outside()
            if rej_out != rej_out0:
                fails.append(f"{caseid}: .rej outside scratch changed {sorted(rej_out)} != {sorted(rej_out0)}")
            all0 = case_rcs == [0] * 21
            mk = markers(work) if all0 else None
            if all0 and mk != baseline_markers:
                fails.append(f"{caseid}: all-0 markers {mk} != baseline {baseline_markers}")
            if missing or extra:
                fails.append(f"{caseid}: copy-tree set missing={missing} extra={extra} core={sorted(core)}")
            if elapsed > 45:
                fails.append(f"{caseid}: wall {elapsed:.1f}s > 45s")
            if all0:
                kind = "all-0"
            elif first_fail and first_fail[2] and case_rcs and case_rcs[-1] == "TIMEOUT" and len(case_rcs) < 21:
                kind = f"timeout-step{first_fail[0]}"
            else:
                kind = f"first-fail-step{first_fail[0]}" if first_fail else "unknown"
            classifications.append((caseid, cls, kind, first_fail))
            print(f"CASE-RESULT {caseid} class={cls} kind={kind} rcs={case_rcs} wall={elapsed:.2f}s "
                  f"artifacts={artifacts} markers={mk} outside-changed={bool(outside_bad)} "
                  f"core-missing={missing} core-extra={extra}")
            if all0 and len(kept) < 3:
                kept.append((caseid, work, dict(mut_pins)))
                print(f"CASE-KEPT {caseid} for reverse spot-check ({len(kept)}/3)")
            else:
                shutil.rmtree(cdir, ignore_errors=True)
        fuzz_wall = time.time() - fuzz_t0
        print(f"FUZZ-WALL total={fuzz_wall:.1f}s cap=600s cases={NCASES} (per-case cap 45s, per-step timeout 2s)")
        if fuzz_wall > 600:
            fails.append(f"fuzz total wall {fuzz_wall:.1f}s > 600s")
        from collections import Counter
        print(f"FUZZ-CLASSIFY {Counter(k for _c, _cl, k, _f in classifications)}")
        shown = 0
        for caseid, cls, kind, ff in classifications:
            if ff is not None and shown < 6:
                print(f"FIRST-FAIL-QUOTE {caseid} class={cls} step={ff[0]} tag={ff[1]} line={ff[2]!r}")
                shown += 1
        print(f"FIRST-FAIL-QUOTED {shown}/6-cap total-first-fail-cases={sum(1 for _c, _cl, k, _f in classifications if k.startswith('first-fail'))}")

        # marker counts per class (all-0 cases only, actuals from CASE-RESULT markers)
        # (recomputed from kept/all-0 is unnecessary: markers asserted inline above)

        # --- Task 3: reverse spot-check on 3 all-0 fuzz cases (baseline fills) ---
        selected = list(kept[:3])
        if len(selected) < 3:
            selected.append(("baseline", baseline_work, dict(pristine_pins)))
            print(f"REVERSE-FILL baseline added (all-0 fuzz kept={len(kept)} <3)")
        print(f"REVERSE-SELECT {[s[0] for s in selected]}")
        for caseid, work, mut in selected:
            rev_rcs = []
            for i, tag in enumerate(reversed(FORWARD_SEQ), 1):
                rc, out = run_patch(work, patch_paths[tag], f"rev/{caseid}/{i}/{tag}", timeout=2, reverse=True)
                rev_rcs.append(rc)
                print(f"REV {caseid} step={i} tag={tag} rc={rc}" + (f" first={failed_line(out)!r}" if rc != 0 else ""))
                if rc not in (0, 1):
                    fails.append(f"reverse {caseid} step{i} {tag} rc={rc} violates rc-in-{{0,1}}")
                if rc == "TIMEOUT":
                    break
            inf_path = work / INF_REL
            leftover = pin_of(inf_path)
            print(f"REV-INF {caseid} after-reverse {fmt_pin(leftover)} mutated={fmt_pin(mut[INF_REL])}")
            if leftover == EMPTY_PIN and mut[INF_REL] is None:
                inf_path.unlink()
                print(f"REV-INF-RM {caseid} removed 0B leftover (lane8 guard: test -f && size==0)")
            same = 0
            for rel in TARGET_RELS:
                got = pin_of(work / rel)
                ok = got == mut[rel]
                same += ok
                print(f"REV-RETURN {caseid} {rel} mutated={fmt_pin(mut[rel])} after={fmt_pin(got)} identical={'YES' if ok else 'NO'}")
            rej_r = sorted(str(p.relative_to(work)) for p in work.rglob("*.rej"))
            print(f"REV-RESULT {caseid} rcs={rev_rcs} return-identical={same}/11 rej={rej_r}")
            if rev_rcs != [0] * 21:
                fails.append(f"reverse {caseid} rcs != all0: {rev_rcs}")
            if same != 11:
                fails.append(f"reverse {caseid} return {same}/11 != 11/11")
            if rej_r:
                fails.append(f"reverse {caseid} rej after reverse: {rej_r}")

        # --- Task 4: seed expectation-flip ---
        if seed:
            ff_cases = [(c, k, f) for (c, _cl, k, f) in classifications if k.startswith("first-fail")]
            if ff_cases:
                c0, k0, f0 = ff_cases[0]
                fails.append(f"SEED expectation-flip: asserted {c0} known-fail {k0} step{f0[0]} rc0 (actual first line {f0[2]!r})")
                print(f"SEED-FLIP asserted {c0} {k0} == rc0 -> FAIL required")
            else:
                fails.append("SEED expectation-flip: asserted baseline Heap marker count==999 (actual 1)")
                print("SEED-FLIP fallback marker assertion -> FAIL required")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH-CLEANED present={SCRATCH.exists()}")

    if SCRATCH.exists():
        fails.append("scratch still present after cleanup")
    sources_intact(fails, "post-cleanup")
    for tag, (fname, pin, size, _f, _h) in PATCHES.items():
        if pin_of(PATCHDIR / fname) != (size, pin):
            fails.append(f"patches/ file changed by harness: {fname}")
    rej_final = targeted_rej_outside()
    print(f"REJ-OUTSIDE-FINAL {sorted(rej_final)} initial={sorted(rej_out0)}")
    if rej_final != rej_out0:
        fails.append(f".rej outside scratch appeared: {sorted(rej_final)} != {sorted(rej_out0)}")

    from collections import Counter
    print("checks: baseline 21 rc0 + POST_SHA 11/11 headline MM/DSC, fuzz 20 seeded cases (Random 0xF022) "
          "2s/step timeout, rc-in-{0,1} no-timeout, copy-tree core set, sources re-hash per case, "
          "markers Heap/GPU==baseline when all-0, reverse 3-case spot-check 11/11 with INF guard, "
          "seed-flip in --seed mode, sources+patches re-hash, scratch clean")
    print(f"FUZZ-SUMMARY cases={NCASES} wall={fuzz_wall:.1f}s classify={dict(Counter(k.split('-step')[0] for _c, _cl, k, _f in classifications))} "
          f"first-fail-steps={dict(Counter(k for _c, _cl, k, _f in classifications))}")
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
