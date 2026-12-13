#!/usr/bin/env python3
"""WIFILANE213 harness: version-section + CatalogFile + loose-set pin both INFs (no edit).

Basis: scripts/test-wifilane212.py imported (lane212) for DEM189 chain. Measured:
qcwlan ver lines12-18 (Class=Net GUID 4d36e972, DriverVer 06/22/2025,1.0.2160.0000,
CatalogFile=qcwlan7150.cat) + loose x6 exact; qcsubsys lines14-19 (Class=SYSTEM GUID
4d36e97d, DriverVer 11/19/2024,1.0.1030.0000, CatalogFile=qcsubsys7150.cat) + loose x4.
CatalogFile targets loose-PRESENT both. Scratch ONLY tmp/phase-wifilane213/.
Fuzz Random(0xC213); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane213"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane212 = _load("test_wifilane212", "test-wifilane212.py")
lane10 = lane212.lane10
uruns, mut_region, classifier_sanity, aruns = lane212.uruns, lane212.mut_region, lane212.classifier_sanity, lane212.aruns
DEM189, DEM_OFF = lane212.DEM189, lane212.DEM_OFF
VERDICT = "WIFILANE213-VERSION213-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC213, 12, 2.0, 45.0
QW_VER = [  # (lineno1based_index0, exact_line)
 (11, 'Signature   = "$Windows NT$"'),
 (12, "Class       = Net"),
 (13, "ClassGUID   = {4d36e972-e325-11ce-bfc1-08002be10318}"),
 (14, "Provider    = %QUALCOMM%"),
 (15, "DriverVer   = 06/22/2025, 1.0.2160.0000"),
 (17, "CatalogFile = qcwlan7150.cat"),
]
QS_VER = [
 (13, 'Signature   = "$WINDOWS NT$"'),
 (14, "Class       = SYSTEM"),
 (15, "ClassGuid   = {4d36e97d-e325-11ce-bfc1-08002be10318}"),
 (16, "Provider    = %QUALCOMM%"),
 (17, "DriverVer   = 11/19/2024, 1.0.1030.0000"),
 (18, "CatalogFile = qcsubsys7150.cat"),
]
QW_LOOSE = {"Data.msc": 648168, "WLANMDSP.MBN": 3983056, "bdwlan.bin": 26328,
            "qcwlan7150.cat": 14287, "qcwlan7150.inf": 28484, "qcwlan7150.sys": 2604808}
QS_LOOSE = {"qcsubsys7150.cat": 10743, "qcsubsys7150.inf": 41698,
            "qcsubsys7150.sys": 784600, "qcsubsysti7150.sys": 783752}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def inf_lines(rel):
    raw = (ROOT / rel).read_bytes()
    return (raw[2:].decode("utf-16le") if raw[:2] == b"\xff\xfe" else raw.decode()).splitlines()

def baseline_cheap(expect_count):
    qw = ROOT / lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def version_pass():
    q = inf_lines("vendor/drivers/Drivers/WLAN/qcwlan7150.inf")
    for idx, want in QW_VER:
        assert q[idx] == want, f"qcwlan ver line{idx+1} {want!r} exact (got {q[idx]!r})"
    s = inf_lines("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf")
    for idx, want in QS_VER:
        assert s[idx] == want, f"qcsubsys ver line{idx+1} {want!r} exact (got {s[idx]!r})"
    for rel, loose in [("vendor/drivers/Drivers/WLAN", QW_LOOSE),
                       ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem", QS_LOOSE)]:
        d = ROOT / rel
        got = {p.name: p.stat().st_size for p in d.iterdir() if p.is_file()}
        assert got == loose, f"{rel.split('/')[-1]} loose set exact (got {got})"
    print("VERSION213 ver-sections x2 + CatalogFile targets + loose sets x6/x4 exact MATCH")
    print("VERSION213-VERDICT plainly: Class Net vs SYSTEM GUIDs distinct as expected; DriverVer differs (2025 wlan vs 2024 subsys); no edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join([w for _, w in QW_VER + QS_VER] + dem) + "\n").encode()
    assert orig0.decode().count("CatalogFile") == 2, "fixture baseline CatalogFile x2"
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
    print(f"FUZZ-DONE seed=0xC213 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        version_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane213)"
        print(f"live OK: {VERDICT}; version/CatalogFile/loose pinned x2 INFs; "
              f"fuzz12 seed0xC213 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
