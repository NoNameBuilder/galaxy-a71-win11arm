#!/usr/bin/env python3
"""WIFILANE219 harness: Interfaces chain + device-category pin (final INF section, no edit).

Basis: scripts/test-wifilane218.py imported (lane218) for DEM189 chain. Measured:
qcwlan [QcWlan.ndi.NTARM64.Interfaces] @87 + NMODEM @90 both
AddInterface=%wlanInterfaceGuid%,,QcWlan.I.addPath; @93 AddReg
QcWlan.addPath.AddReg; @97 HKR,,Local,,%13%\\WLANMDSP.MBN (lane187/200 path).
WDTFSOCDeviceCategory GUID {5D078032-...} line52 cat=0 (qcwlan) vs qcsubsys
cat=2 (lane214 explore). Scratch ONLY tmp/phase-wifilane219/.
Fuzz Random(0xC219); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane219"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane218 = _load("test_wifilane218", "test-wifilane218.py")
lane10 = lane218.lane10
uruns, mut_region, classifier_sanity, aruns = lane218.uruns, lane218.mut_region, lane218.classifier_sanity, lane218.aruns
DEM189, DEM_OFF = lane218.DEM189, lane218.DEM_OFF
VERDICT = "WIFILANE219-IFACE219-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC219, 12, 2.0, 45.0
CAT_GUID = "{5D078032-6378-437B-8DA5-9B32B7CA3FDD}"

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def inf_lines(rel):
    raw = (ROOT / rel).read_bytes()
    return (raw[2:].decode("utf-16le") if raw[:2] == b"\xff\xfe" else raw.decode()).splitlines()

def baseline_cheap(expect_count):
    qw = ROOT / lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def iface_pass():
    q = inf_lines("vendor/drivers/Drivers/WLAN/qcwlan7150.inf")
    assert q[51] == f"{CAT_GUID}, 2, 7,, 0", "qcwlan device-category line52 cat0 exact"
    assert q[86] == "[QcWlan.ndi.NTARM64.Interfaces]", "Interfaces NORMAL @87 exact"
    assert q[87] == "AddInterface = %wlanInterfaceGuid%,, QcWlan.I.addPath", "AddInterface NORMAL line88 exact"
    assert q[89] == "[QcWlan.NMODEM.ndi.NTARM64.Interfaces]", "Interfaces NMODEM @90 exact"
    assert q[90] == "AddInterface = %wlanInterfaceGuid%,, QcWlan.I.addPath", "AddInterface NMODEM line91 exact"
    assert q[92] == "[QcWlan.I.addPath]" and q[93] == "AddReg = QcWlan.addPath.AddReg", "addPath @93-94 exact"
    assert q[96] == "HKR,, Local,, %13%\\WLANMDSP.MBN", "Local path line97 exact (lane187/200)"
    assert any(l.startswith("wlanInterfaceGuid") for l in q), "wlanInterfaceGuid string defined in [Strings]"
    s = inf_lines("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf")
    assert s[42] == f"{CAT_GUID}, 2, 7,, 2", "qcsubsys device-category line43 cat2 exact"
    print("IFACE219 Interfaces chain x2 -> addPath -> Local %13%\\WLANMDSP.MBN; category GUID cat0(wlan)/cat2(subsys) MATCH")
    print("IFACE219-VERDICT plainly: category-number semantics NOT-EVIDENCED host-side; textual pin only; no edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(["AddInterface = %wlanInterfaceGuid%,, QcWlan.I.addPath", "HKR,, Local,, %13%\\WLANMDSP.MBN", CAT_GUID] + dem) + "\n").encode()
    assert orig0.decode().count("wlanInterfaceGuid") == 1, "fixture baseline guid-ref x1"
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
    print(f"FUZZ-DONE seed=0xC219 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        iface_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane219)"
        print(f"live OK: {VERDICT}; Interfaces chain + category pinned; "
              f"fuzz12 seed0xC219 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
