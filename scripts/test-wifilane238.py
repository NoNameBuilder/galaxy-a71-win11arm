#!/usr/bin/env python3
"""WIFILANE238 harness: QWLN pack vs checker census stability (read-only, no edit).

Basis: scripts/test-wifilane237.py imported (lane237) for DEM189 chain. Checker
scripts/check-acpi.py (live, read-only) measured: QWLN x7 lines 30,44,48,606,926,
928,931 (all comment/docstring, QWLN-AUDIT Q1/Q2 refs), _HID x0, QCOM x0;
Device census regex line347, spans line427/433, INFO devices_top line924,
dup Device registry line6/353. Lane234 pack has no checker _HID contradiction.
Proposal text only in log; checker untouched.
Scratch ONLY tmp/phase-wifilane238/. Fuzz Random(0xC238); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane238"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane237 = _load("test_wifilane237", "test-wifilane237.py")
lane10 = lane237.lane10
uruns, mut_region, classifier_sanity, aruns = lane237.uruns, lane237.mut_region, lane237.classifier_sanity, lane237.aruns
DEM189, DEM_OFF = lane237.DEM189, lane237.DEM_OFF
VERDICT = "WIFILANE238-CHKCENS238-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC238, 12, 2.0, 45.0
CHK = ROOT / "scripts/check-acpi.py"
QWLN_LINES = [30, 44, 48, 606, 926, 928, 931]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane237.lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane237.lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane237.lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def chkcens_pass():
    t = CHK.read_text(errors="ignore").splitlines()
    assert len(t) == 1368, f"checker lines x1368 exact (got x{len(t)})"
    qwln = [i + 1 for i, l in enumerate(t) if "QWLN" in l]
    assert qwln == QWLN_LINES, f"checker QWLN lines exact (got {qwln})"
    assert sum("_HID" in l for l in t) == 0, "checker _HID lines x0"
    assert sum("QCOM" in l for l in t) == 0, "checker QCOM lines x0"
    assert "duplicate Device()" in t[5], "checker doc line6 dup-Device registry"
    assert "(Device|ThermalZone" in t[346], "checker Device regex line347"
    assert "devices_top=" in t[923], "checker INFO devices_top line924"
    assert "reserved-ok (DT-owned, e.g. QWLN wlan_msa_mem)" in t[927], "checker reserved-ok QWLN line928"
    print("CHKCENS238 checker QWLN x7 comment-lines, _HID/QCOM x0, Device-registry/regex/top census pinned MATCH")
    print("CHKCENS238-PROPOSAL-FOR-ACPI-OWNER: optional _HID census would formalize lane234 pack; current stability rests on dup-Device registry + MMIO/IRQ census; checker read-only here, no edit")
    print("CHKCENS238-VERDICT plainly: no checker contradiction to QWLN-no-_HID pack; textual pin; no edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(["QWLN-AUDIT.md Q1", "QWLN-AUDIT Q2", "devices_top=", "duplicate Device()"] + dem) + "\n").encode()
    assert orig0.decode().count("QWLN") == 2, "fixture baseline QWLN x2"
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
    print(f"FUZZ-DONE seed=0xC238 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        chkcens_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane238)"
        print(f"live OK: {VERDICT}; checker census pinned (QWLN x7 comments, _HID/QCOM x0, proposal text only); "
              f"fuzz12 seed0xC238 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
