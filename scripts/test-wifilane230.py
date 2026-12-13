#!/usr/bin/env python3
"""WIFILANE230 harness: Children HID vs merged9 ACPI shape (read-only, no edit).

Basis: scripts/test-wifilane229.py imported (lane229) for DEM189 chain. Merged9 DSL
(read-only) measured: comments lines1396-1400 + 1482-1484 state QCOM142B is a
qcsubsys-created QCMS bus child, NOT an ACPI device; Device(AMSS) _HID=QCOM141E
line1468; Device(QWLN) @1485 with no _HID. Regex Device(QCOM142B) count x0.
Consistent with lane225/227 INF Children. Scratch ONLY tmp/phase-wifilane230/.
Fuzz Random(0xC230); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane230"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane229 = _load("test_wifilane229", "test-wifilane229.py")
lane10 = lane229.lane10
uruns, mut_region, classifier_sanity, aruns = lane229.uruns, lane229.mut_region, lane229.classifier_sanity, lane229.aruns
DEM189, DEM_OFF = lane229.DEM189, lane229.DEM_OFF
VERDICT = "WIFILANE230-ACPI230-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC230, 12, 2.0, 45.0
DSL = ROOT / "acpi/merged9/a71-merged9.dsl"

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def acpi_pass():
    t = DSL.read_text(errors="ignore").splitlines()
    assert 'Name (_HID, "QCOM141E")' in t[1467], "AMSS _HID QCOM141E line1468"
    assert t[1484].strip() == "Device (QWLN)", "Device(QWLN) line1485"
    assert "_HID" not in t[1485] and "_HID" not in t[1486], "QWLN block has no _HID (lines1486-1487 _ADR/_DEP)"
    joined = "\n".join(t)
    assert not re.search(r"Device\s*\(\s*QCOM142B\s*\)", joined), "no ACPI Device(QCOM142B) in merged9 DSL"
    assert "creates the QCOM142B WLAN child" in joined, "DSL comment: qcsubsys creates QCOM142B child"
    assert "NO ACPI" in t[1397] and "QCOM142B device on surya/a52q either" in t[1398], "DSL comment lines1398-1399 traced"
    # INF side re-pin: child0 HID in qcsubsys
    qs = (ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf").read_bytes()[2:].decode("utf-16le").splitlines()
    assert '"QCOM142B"' in qs[197], "INF AMSS_Children child0 QCOM142B line198 (lane225)"
    print("ACPI230 merged9: AMSS QCOM141E + QWLN no-_HID, Device(QCOM142B) x0, comments traced; INF child0 QCOM142B MATCH")
    print("ACPI230-VERDICT plainly: ACPI/INF shapes consistent (QCMS child created by qcsubsys, not ACPI); read-only, no edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(['Name (_HID, "QCOM141E")', "Device (QWLN)", '"QCOM142B"'] + dem) + "\n").encode()
    assert orig0.decode().count("QCOM141E") == 1, "fixture baseline QCOM141E x1"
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
    print(f"FUZZ-DONE seed=0xC230 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        acpi_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane230)"
        print(f"live OK: {VERDICT}; merged9 ACPI shape vs INF Children consistent (QCOM142B QCMS-only); "
              f"fuzz12 seed0xC230 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
