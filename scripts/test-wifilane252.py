#!/usr/bin/env python3
"""WIFILANE252 harness: GPU0 (acpi/a71.dsl) vs QWLN (merged9) non-interference proof.

Basis: scripts/test-wifilane251.py imported (lane251); baseline via
lane251.baseline_cheap verbatim. GPU0 block measured: _HID QCOM143A, _CLS
0x0003000000000000, _HRV 0x7C, _DEP {MMU0,PEP0,PMIC,SCM0}, _CRS MMIO/IRQ/GPIO,
_STA 0x0F. QWLN (merged9:1485) _CRS MMIO {0x18800000+0x800000, 0x9A700000+
0x180000}, IRQ {0x01BE..0x01C9}. Parsed range/IRQ sets disjoint x0 overlap;
_DEP overlap = shared prerequisites {PEP0,MMU0} only, neither depends on the
other; _HID disjoint. a71.dsl has no QWLN/AMSS text (WLAN lives in merged9).
Read-only both DSLs; no edit. Scratch ONLY tmp/phase-wifilane252/.
Fuzz Random(0xC252); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane252"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane251 = _load("test_wifilane251", "test-wifilane251.py")
lane10 = lane251.lane10
mut_region, classifier_sanity = lane251.mut_region, lane251.classifier_sanity
baseline_cheap = lane251.baseline_cheap
VERDICT = "WIFILANE252-GPU252-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC252, 12, 2.0, 45.0
A71DSL = ROOT / "acpi/a71.dsl"
MERGED9 = ROOT / "acpi/merged9/a71-merged9.dsl"

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def block(lines, start_sub):
    i = next(i for i, l in enumerate(lines) if start_sub in l)
    depth = 0; out = []
    for j in range(i, len(lines)):
        out.append(lines[j]); depth += lines[j].count("{") - lines[j].count("}")
        if j > i and depth <= 0: break
    return i + 1, out
def ranges(blk):
    out = []
    for l in blk:
        m = re.search(r"Memory32Fixed \(ReadWrite, (0x[0-9A-Fa-f]+), (0x[0-9A-Fa-f]+)\)", l)
        if m: out.append((int(m.group(1), 16), int(m.group(2), 16)))
    return out
def irqs(blk):
    out = []
    for l in blk:
        m = re.search(r"\{\s*(0x[0-9A-Fa-f]+)\s*\}", l)
        if m: out.append(int(m.group(1), 16))
        m2 = re.search(r"Interrupt .* \{\s*(0x[0-9A-Fa-f]+)", l)
        if m2: out.append(int(m2.group(1), 16))
    # decompiled style '{ 0x.. }' on own line handled; also '0x000001BE,' lines
    for l in blk:
        m3 = re.match(r"\s*(0x[0-9A-Fa-f]+),?\s*(//.*)?$", l)
        if m3 and "Interrupt" not in l: out.append(int(m3.group(1), 16))
    return sorted(set(out))

def gpu_pass():
    a = A71DSL.read_text(errors="ignore").splitlines()
    assert not any("QWLN" in l or "QCOM141E" in l for l in a), "a71.dsl QWLN/QCOM141E text x0 (WLAN in merged9)"
    ln, blk = block(a, "Device (GPU0)")
    txt = "\n".join(blk)
    assert '"QCOM143A"' in txt and "_CLS, 0x0003000000000000" in txt and "_HRV, 0x7C" in txt, "GPU0 _HID/_CLS/_HRV pinned"
    assert "Return (0x0F)" in txt, "GPU0 _STA 0x0F present"
    gdep = sorted(set(re.findall(r"\\_SB\.([A-Z0-9]+)", txt)))
    grng = ranges(blk); girq = irqs(blk)
    mlines = MERGED9.read_text(errors="ignore").splitlines()
    qln, qblk = block(mlines, "Device (QWLN)")
    qtxt = "\n".join(qblk)
    qrng = ranges(qblk); qirq = irqs(qblk)
    qdep = sorted(set(re.findall(r"\\_SB\.([A-Z0-9]+)", qtxt)))
    assert grng and qrng == [(0x18800000, 0x800000), (0x9A700000, 0x180000)], f"QWLN ranges exact (got {qrng})"
    overlap = [(g, q) for g in grng for q in qrng if g[0] < q[0] + q[1] and q[0] < g[0] + g[1]]
    assert overlap == [], f"GPU0/QWLN MMIO overlap x0 (got {overlap})"
    assert girq and qirq and not (set(girq) & set(qirq)), f"GPU0/QWLN IRQ disjoint (gpu {girq} qwln {qirq})"
    assert "GPU0" not in qdep and "QWLN" not in gdep and "AMSS" not in gdep, "neither _DEP names the other device"
    assert set(gdep) & set(qdep) <= {"PEP0", "MMU0"}, f"shared _DEP prerequisites only {{PEP0,MMU0}} (got {sorted(set(gdep)&set(qdep))})"
    assert '"QCOM143A"' not in qtxt and '"QCOM141E"' not in txt, "_HID sets disjoint"
    print(f"GPU252 GPU0@{ln} ranges x{len(grng)} irqs {girq} deps {gdep}; QWLN@{qln} ranges x{len(qrng)} irqs x{len(qirq)} deps {qdep} MATCH")
    print("GPU252-VERDICT plainly: GPU0 and QWLN are resource-disjoint; shared _DEP = common platform prerequisites only; lane234/238 claims unaffected; NO edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(['Device (GPU0)', '"QCOM143A"', "Device (QWLN)", "0x18800000", "0x9A700000"] + dem) + "\n").encode()
    assert orig0.decode().count("Device (GPU0)") == 1, "fixture baseline GPU0 x1"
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
    print(f"FUZZ-DONE seed=0xC252 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        gpu_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane252)"
        print(f"live OK: {VERDICT}; GPU0/QWLN disjointness proven (MMIO/IRQ x0 overlap, shared prereq only); "
              f"fuzz12 seed0xC252 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
