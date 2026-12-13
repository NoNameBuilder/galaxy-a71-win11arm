#!/usr/bin/env python3
"""WIFILANE254 harness: a71 (merged9) vs surya QWLN/AMSS final comparison.

Basis: scripts/test-wifilane253.py imported (lane253); baseline via
lane253.baseline_cheap verbatim. Parses Device(AMSS)+Device(QWLN) blocks in
merged9 (read-only) and surya Decompiled DSDT. Pin: _HID QCOM141E both,
QWLN no _HID both, _DEP PEP0+MMU0 both, AMSS IRQ 0x012A both, QWLN IRQ
0x01BE.. first both; MMIO diff = surya extra 0x0C250000/0x10 + fw base
0x97500000 (surya) vs 0x9A700000 (a71). No edit.
Scratch ONLY tmp/phase-wifilane254/. Fuzz Random(0xC254); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane254"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane253 = _load("test_wifilane253", "test-wifilane253.py")
lane10 = lane253.lane10
mut_region, classifier_sanity = lane253.mut_region, lane253.classifier_sanity
baseline_cheap = lane253.baseline_cheap
VERDICT = "WIFILANE254-QWLN254-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC254, 12, 2.0, 45.0
MERGED9 = ROOT / "acpi/merged9/a71-merged9.dsl"
SURYA = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def block(lines, sub):
    i = next(i for i, l in enumerate(lines) if sub in l)
    depth = 0; out = []
    for j in range(i, len(lines)):
        out.append(lines[j]); depth += lines[j].count("{") - lines[j].count("}")
        if j > i and depth <= 0: break
    return i + 1, out
def ranges(blk):
    out = []
    for l in blk:
        m = re.search(r"Memory32Fixed \(ReadWrite,?\s*(0x[0-9A-Fa-f]+),?\s*(0x[0-9A-Fa-f]+)", l)
        if m: out.append((int(m.group(1), 16), int(m.group(2), 16)))
        m2 = re.search(r"0x([0-9A-Fa-f]{8}),\s*// Address Base", l)
        if m2 and not m: out.append((int(m2.group(1), 16), None))
    # surya split-line form: base line has // Address Base, length next line
    txt = "\n".join(blk)
    pairs = re.findall(r"(0x[0-9A-Fa-f]+),?\s*// Address Base\s*\n\s*(0x[0-9A-Fa-f]+),", txt)
    split = [(int(a, 16), int(b, 16)) for a, b in pairs]
    if split: return split
    return [(a, b) for a, b in out if b is not None]
def irqvals(blk):
    txt = "\n".join(blk)
    vals = [int(x, 16) for x in re.findall(r"\{\s*(0x0*[0-9A-Fa-f]+)\s*,?\s*\}", txt)]
    if not vals:
        vals = [int(x, 16) for x in re.findall(r"\{\s*\n\s*(0x[0-9A-Fa-f]+),", txt)]
    return vals

def qwln_pass():
    m = MERGED9.read_text(errors="ignore").splitlines()
    s = SURYA.read_text(errors="ignore").splitlines()
    mln, am = block(m, "Device (AMSS)")
    sln, asu = block(s, "Device (AMSS)")
    aq_ln, aq = block(m, "Device (QWLN)")
    sq_ln, sq = block(s, "Device (QWLN)")
    for tag, amss, qwln in [("merged9", am, aq), ("surya", asu, sq)]:
        at, qt = "\n".join(amss), "\n".join(qwln)
        assert '"QCOM141E"' in at, f"{tag} AMSS _HID QCOM141E"
        assert "_HID" not in qt, f"{tag} QWLN _HID x0"
        assert "\\_SB.PEP0" in qt and "\\_SB.MMU0" in qt, f"{tag} QWLN _DEP PEP0+MMU0"
        assert "Name (_ADR, Zero)" in qt.replace("  // _ADR: Address", ""), f"{tag} QWLN _ADR Zero"
        assert "WRST" in qt, f"{tag} QWLN WRST PowerResource"
        assert 0x012A in irqvals(amss), f"{tag} AMSS IRQ 0x012A"
        assert irqvals(qwln)[:1] == [0x01BE], f"{tag} QWLN first IRQ 0x01BE (got {irqvals(qwln)[:2]})"
    mr, sr = ranges(aq), ranges(sq)
    assert mr == [(0x18800000, 0x800000), (0x9A700000, 0x180000)], f"merged9 QWLN MMIO exact (got {mr})"
    assert sr == [(0x18800000, 0x800000), (0x0C250000, 0x10), (0x97500000, 0x180000)], f"surya QWLN MMIO exact (got {sr})"
    mi, si = irqvals(aq), irqvals(sq)
    assert mi == list(range(0x01BE, 0x01CA)), f"merged9 QWLN IRQ 0x01BE..0x01C9 x12 (got {[hex(x) for x in mi]})"
    assert si[:12] == list(range(0x01BE, 0x01CA)), f"surya QWLN IRQ prefix 0x01BE.. x12 (got x{len(si)})"
    print(f"QWLN254 merged9 AMSS@{mln} QWLN@{aq_ln} MMIO x2 IRQ x12; surya AMSS@{sln} QWLN@{sq_ln} MMIO x3 IRQ x{len(si)} MATCH")
    print("QWLN254-DIFF plainly: identical _HID/_DEP/_ADR/WRST/IRQ shape; only MMIO bases differ (a71 fw 0x9A700000 vs surya 0x97500000, surya extra 0x0C250000/0x10) + merged9 AMSS _DEP adds PEP0 (x6 vs x5)")
    print("QWLN254-VERDICT plainly: a71 merged9 QWLN is clean surya-shape port; no WiFi defect proven textually; NO edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(['Device (AMSS)', '"QCOM141E"', 'Device (QWLN)', "0x18800000", "0x9A700000"] + dem) + "\n").encode()
    assert orig0.decode().count("Device (QWLN)") == 1, "fixture baseline QWLN x1"
    for i in range(N_FUZZ):
        kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig0, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes(); assert data == mutated
            classifier_sanity(data)
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S
            print(f"FUZZ case={i:02d} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - ts
    print(f"FUZZ-DONE seed=0xC254 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    assert wall <= WALL_MAX_S and violations == []
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated demanded count 12->11\n")
            baseline_cheap(expect_count=11)
            print("FAIL unexpected: seed passed"); return 1
        dem = baseline_cheap(expect_count=12)
        qwln_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane254)"
        print(f"live OK: {VERDICT}; a71 vs surya QWLN/AMSS final comparison pinned; "
              f"fuzz12 seed0xC254 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
