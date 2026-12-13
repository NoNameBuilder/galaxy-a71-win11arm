#!/usr/bin/env python3
"""WIFILANE257 harness: GPU-landed acpi/a71.dsl (sha 1c1e4a88...) vs QWLN interference FINAL.

Basis: scripts/test-wifilane256.py imported (lane256); baseline via
lane256.baseline_cheap verbatim. Re-parses CURRENT a71.dsl GPU0 block
(_HID QCOM143A, _CLS 0x0003000000000000, _HRV 0x7C, _DEP MMU0/PEP0/PMIC/SCM0,
_CRS ranges+IRQs+GPIO, _STA 0x0F) against merged9 QWLN block. Asserts MMIO
disjoint, IRQ disjoint, shared _DEP subset {PEP0,MMU0}, neither names other,
'PORT' text x0 in a71.dsl (PORT10 mention not present in landed text).
sha256 prefix 1c1e4a88 pinned. Read-only; no edit.
Scratch ONLY tmp/phase-wifilane257/. Fuzz Random(0xC257); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane257"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane256 = _load("test_wifilane256", "test-wifilane256.py")
lane10 = lane256.lane10
mut_region, classifier_sanity = lane256.mut_region, lane256.classifier_sanity
baseline_cheap = lane256.baseline_cheap
VERDICT = "WIFILANE257-GPU257-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC257, 12, 2.0, 45.0
A71DSL = ROOT / "acpi/a71.dsl"
MERGED9 = ROOT / "acpi/merged9/a71-merged9.dsl"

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
        m = re.search(r"Memory32Fixed \(ReadWrite, (0x[0-9A-Fa-f]+), (0x[0-9A-Fa-f]+)\)", l)
        if m: out.append((int(m.group(1), 16), int(m.group(2), 16)))
    return out
def irqs(blk):
    out = []
    for l in blk:
        m = re.search(r"\{\s*(0x[0-9A-Fa-f]+)\s*\}", l)
        if m: out.append(int(m.group(1), 16))
    return sorted(set(out))

def gpu_pass():
    dsha = sha(A71DSL)
    assert dsha.startswith("1c1e4a88"), f"a71.dsl sha prefix 1c1e4a88 (got {dsha[:8]})"
    a = A71DSL.read_text(errors="ignore").splitlines()
    assert not any("QWLN" in l or "QCOM141E" in l for l in a), "a71.dsl QWLN/QCOM141E x0"
    assert not any("PORT" in l.upper() for l in a), "a71.dsl PORT text x0 (no PORT10 in landed text)"
    ln, blk = block(a, "Device (GPU0)")
    txt = "\n".join(blk)
    assert '"QCOM143A"' in txt and "_CLS, 0x0003000000000000" in txt and "_HRV, 0x7C" in txt, "GPU0 _HID/_CLS/_HRV pinned"
    assert "Return (0x0F)" in txt, "GPU0 _STA 0x0F"
    depseg = txt[txt.index("_DEP"):txt.index("Method (_CRS")]
    gdep = sorted(set(re.findall(r"\\_SB\.([A-Z0-9]+)", depseg)))
    assert gdep == ["MMU0", "PEP0", "PMIC", "SCM0"], f"GPU0 _DEP exact (got {gdep})"
    grng, girq = ranges(blk), irqs(blk)
    mlines = MERGED9.read_text(errors="ignore").splitlines()
    qln, qblk = block(mlines, "Device (QWLN)")
    qtxt = "\n".join(qblk)
    qrng, qirq = ranges(qblk), irqs(qblk)
    qdepseg_start = qtxt.index("_DEP") if "_DEP" in qtxt else 0
    qdep = sorted(set(re.findall(r"\\_SB\.([A-Z0-9]+)", qtxt[qdepseg_start:qdepseg_start+300])))
    assert qrng == [(0x18800000, 0x800000), (0x9A700000, 0x180000)], f"QWLN ranges exact (got {qrng})"
    overlap = [(g, q) for g in grng for q in qrng if g[0] < q[0] + q[1] and q[0] < g[0] + g[1]]
    assert overlap == [], f"GPU0/QWLN MMIO overlap x0 (got {overlap})"
    assert girq and qirq and not (set(girq) & set(qirq)), f"IRQ disjoint gpu={girq} qwln_x{len(qirq)}"
    assert "GPU0" not in qdep and "QWLN" not in gdep and "AMSS" not in gdep, "neither _DEP names other"
    assert set(gdep) & set(qdep) <= {"PEP0", "MMU0"}, f"shared _DEP prereq only (got {sorted(set(gdep)&set(qdep))})"
    print(f"GPU257 a71.dsl sha={dsha[:8]} GPU0@{ln} ranges x{len(grng)} irqs {girq} _DEP {gdep}; QWLN@{qln} ranges x{len(qrng)} irqs x{len(qirq)} _DEP {qdep} MATCH")
    print("GPU257-VERDICT plainly: landed GPU0 changes (_CLS/_DEP/_CRS/_STA) do not interfere with QWLN census claims lane234/238/252/254; PORT10 text absent from landed a71.dsl; NO edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(['Device (GPU0)', '"QCOM143A"', "_CLS, 0x0003000000000000", "Device (QWLN)", "0x18800000", "0x9A700000"] + dem) + "\n").encode()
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
    print(f"FUZZ-DONE seed=0xC257 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane257)"
        print(f"live OK: {VERDICT}; GPU0/QWLN interference recheck final (disjoint, sha 1c1e4a88); "
              f"fuzz12 seed0xC257 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
