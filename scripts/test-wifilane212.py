#!/usr/bin/env python3
"""WIFILANE212 harness: service-section census both INFs vs loose binaries (text pin, no edit).

Basis: scripts/test-wifilane211.py imported (lane211) for DEM189 chain. Measured:
qcwlan AddService = qcwlan in NORMAL+NMODEM Services sections, QcWlan.Service
Type1/Start3/Error1/LoadOrderGroup=NDIS, ServiceBinary=%13%\\qcwlan7150.sys (loose
PRESENT), Name string "qcwlan" (sys raw-A x2, service-name embedding NOT-EVIDENCED).
qcsubsys AddService=qcsubsys x9 (TI x4 -> %13%\\qcsubsysti7150.sys loose PRESENT;
normal x5 -> %13%\\qcsubsys7150.sys loose PRESENT), both inst Type1/Start3/Error1.
Scratch ONLY tmp/phase-wifilane212/. Fuzz Random(0xC212); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane212"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane211 = _load("test_wifilane211", "test-wifilane211.py")
lane10 = lane211.lane10
uruns, mut_region, classifier_sanity, aruns = lane211.uruns, lane211.mut_region, lane211.classifier_sanity, lane211.aruns
DEM189, DEM_OFF = lane211.DEM189, lane211.DEM_OFF
VERDICT = "WIFILANE212-SVC212-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC212, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def inf_lines(rel):
    raw = (ROOT / rel).read_bytes()
    return (raw[2:].decode("utf-16le") if raw[:2] == b"\xff\xfe" else raw.decode()).splitlines()

def baseline_cheap(expect_count):
    qw = ROOT / lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def svc_pass():
    q = inf_lines("vendor/drivers/Drivers/WLAN/qcwlan7150.inf")
    qadd = [l.strip() for l in q if "AddService" in l]
    assert len(qadd) == 2 and all("qcwlan" in l for l in qadd), f"qcwlan AddService x2 exact (got {qadd})"
    assert q[160] == "DisplayName    = %QcWlan.Service.DispName%", "qcwlan svc DisplayName line161 exact"
    assert q[161].startswith("ServiceType    = 1"), "qcwlan svc ServiceType=1 line162"
    assert q[162].startswith("StartType      = 3"), "qcwlan svc StartType=3 line163"
    assert q[163].startswith("ErrorControl   = 1"), "qcwlan svc ErrorControl=1 line164"
    assert q[164] == "ServiceBinary  = %13%\\qcwlan7150.sys", "qcwlan svc ServiceBinary line165 exact"
    assert q[165] == "LoadOrderGroup = NDIS", "qcwlan svc LoadOrderGroup line166 exact"
    assert 'QcWlan.Service.Name     = "qcwlan"' in [l.strip() for l in q], "service Name string exact (shown stripped in explore)"
    qw = ROOT / lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists(), "qcwlan7150.sys loose PRESENT (ServiceBinary target)"
    s = inf_lines("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf")
    sadd = [l.strip() for l in s if "AddService" in l]
    assert len(sadd) == 9 and all("qcsubsys" in l for l in sadd), f"qcsubsys AddService x9 exact (got x{len(sadd)})"
    assert sum("SUBSYS_TI_Service_Inst" in l for l in sadd) == 4, "TI inst refs x4 exact"
    assert sum(l.endswith("SUBSYS_Service_Inst") for l in sadd) == 5, "normal inst refs x5 exact"
    assert s[441] == "ServiceBinary = %13%\\qcsubsysti7150.sys", "TI ServiceBinary line442 exact"
    assert s[448] == "ServiceBinary = %13%\\qcsubsys7150.sys", "normal ServiceBinary line449 exact"
    for fn in ["qcsubsysti7150.sys", "qcsubsys7150.sys"]:
        assert (ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem" / fn).exists(), f"{fn} loose PRESENT"
    print("SVC212 qcwlan AddService x2 + qcsubsys AddService x9 (TI x4/normal x5), Type1/Start3/Error1, binaries loose PRESENT MATCH")
    print("SVC212-VERDICT plainly: service-name embedding in .sys NOT-EVIDENCED (qcwlan raw-A x2 only); no edit indicated")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(["qcwlan", "qcsubsys", "qcwlan7150.sys", "qcsubsys7150.sys", "qcsubsysti7150.sys"] + dem) + "\n").encode()
    assert orig0.decode().count("qcwlan7150.sys") == 1, "fixture baseline qcwlan7150.sys x1"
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
    print(f"FUZZ-DONE seed=0xC212 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        svc_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane212)"
        print(f"live OK: {VERDICT}; AddService census pinned (qcwlan x2, qcsubsys x9 TI4/normal5), binaries present; "
              f"fuzz12 seed0xC212 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
