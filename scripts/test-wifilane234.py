#!/usr/bin/env python3
"""WIFILANE234 harness: QWLN-child-no-_HID DSL evidence pack for ACPI owner (text only).

Basis: scripts/test-wifilane233.py imported (lane233) for DEM189 chain. Pack refs
(merged9 DSL read-only): AMSS _HID QCOM141E line1468; QWLN comment lines1482-1484;
Device(QWLN) @1485 no _HID; _CRS MMIO 0x18800000/0x800000 line1497 +
0x9A700000/0x180000 line1498 (lane197 DTS icnss/fw_mem); IRQ 0x01BE line1500.
INF side: AMSS_Children child0 QCOM142B (lane225). NO DSL edit proposed/applied;
pack = printed proposal block in log only. Scratch ONLY tmp/phase-wifilane234/.
Fuzz Random(0xC234); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane234"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane233 = _load("test_wifilane233", "test-wifilane233.py")
lane10 = lane233.lane10
uruns, mut_region, classifier_sanity, aruns = lane233.uruns, lane233.mut_region, lane233.classifier_sanity, lane233.aruns
DEM189, DEM_OFF = lane233.DEM189, lane233.DEM_OFF
VERDICT = "WIFILANE234-QWLNPACK234-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC234, 12, 2.0, 45.0
DSL = ROOT / "acpi/merged9/a71-merged9.dsl"

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def pack_pass():
    t = DSL.read_text(errors="ignore").splitlines()
    refs = [
        ('Name (_HID, "QCOM141E")' in t[1467], "merged9.dsl:1468 AMSS _HID QCOM141E"),
        ("No _HID" in t[1482], "merged9.dsl:1483 comment No-_HID rationale"),
        (t[1484].strip() == "Device (QWLN)", "merged9.dsl:1485 Device(QWLN)"),
        ("_HID" not in t[1485] + t[1486] + t[1487], "merged9.dsl:1486-1488 QWLN opens _ADR/_DEP (no _HID)"),
        ("0x18800000, 0x00800000" in t[1496], "merged9.dsl:1497 MMIO icnss 0x18800000/0x800000 (DTS lane197)"),
        ("0x9A700000, 0x00180000" in t[1497], "merged9.dsl:1498 MMIO wlan_fw_mem 0x9A700000/0x180000 (DTS lane197)"),
        ("0x01BE" in t[1499], "merged9.dsl:1500 IRQ 0x01BE first"),
    ]
    for ok, label in refs:
        assert ok, f"pack ref resolves: {label}"
        print(f"QWLNPACK234 ref {label} MATCH")
    qs = (ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf").read_bytes()[2:].decode("utf-16le").splitlines()
    assert '"QCOM142B"' in qs[197], "INF child0 QCOM142B line198 (lane225)"
    print("QWLNPACK234 ref qcsubsys7150.inf:198 AMSS_Children child0 _HID QCOM142B MATCH")
    print("QWLNPACK234-PROPOSAL-FOR-ACPI-OWNER: keep QWLN _HID-less (QCOM142B is QCMS child via qcsubsys, not ACPI); merged9 read-only here, no DSL edit made or applied by WIFI lane")
    print("QWLNPACK234-VERDICT plainly: evidence pack resolves textually; shape consistent INF<->DSL<->DTS; no edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(['Name (_HID, "QCOM141E")', "Device (QWLN)", "0x18800000, 0x00800000", "0x9A700000, 0x00180000"] + dem) + "\n").encode()
    assert orig0.decode().count("0x18800000") == 1, "fixture baseline MMIO x1"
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
    print(f"FUZZ-DONE seed=0xC234 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        pack_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane234)"
        print(f"live OK: {VERDICT}; QWLN evidence pack x8 refs resolve (proposal text only, merged9 untouched); "
              f"fuzz12 seed0xC234 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
