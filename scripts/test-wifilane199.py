#!/usr/bin/env python3
"""WIFILANE199 harness: WCNSS_qcom_cfg.ini keys vs qcwlan7150 INF/sys names census (no edit).\n\nBasis: scripts/test-wifilane198.py imported (lane198) for DEM189 chain, uruns/aruns/mut_region/\nclassifier_sanity; lane196/198 INF after-shas asserted unchanged (no edit this lane).\nIni: tmp/srcdiff/a71-common/configs/wifi/WCNSS_qcom_cfg.ini sha 34e01ff1... (lane194 pinned).\nMeasured: ini keys x131 (no sections); exactly x9 key-names occur in qcwlan7150.sys\n(8x UTF16LE + RTSThreshold ASCII) and x0 of those x9 occur in qcwlan7150.inf registry text.\nVerdict stated plainly: INF omission NOT proven a bug (driver compiled defaults unknown\nhost-side, no execution); Android ini values listed for the x9 only. INF-only caps keys\n(CountryName/ignore11dBeacon/TxBfeeEnable/AdaptiveSchedulerEnable/NetBand/wModeSelect)\nabsent from ini by exact name. Scratch ONLY tmp/phase-wifilane199/. Fuzz Random(0xC199).\n"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane199"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane198 = _load("test_wifilane198", "test-wifilane198.py")
lane10 = lane198.lane10
uruns, mut_region, classifier_sanity, aruns = lane198.uruns, lane198.mut_region, lane198.classifier_sanity, lane198.aruns
DEM189, DEM_OFF = lane198.DEM189, lane198.DEM_OFF
VERDICT = "WIFILANE199-INICNS199-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC199, 12, 2.0, 45.0
INI_REL = "tmp/srcdiff/a71-common/configs/wifi/WCNSS_qcom_cfg.ini"
INI_SHA = "34e01ff13688be254a78e049726e5cb749b773e7e508f0eb4a2cd2122d82b86c"
# key -> (ini_value_exact_line, sys_encoding, first_offset)
OVERLAP9 = {
 "InfraUapsdVoSrvIntv": ("InfraUapsdVoSrvIntv=0", "U", 0x1e1858),
 "InfraUapsdViSrvIntv": ("InfraUapsdViSrvIntv=0", "U", 0x1e1830),
 "InfraUapsdBeSrvIntv": ("InfraUapsdBeSrvIntv=0", "U", 0x1e17e0),
 "InfraUapsdBkSrvIntv": ("InfraUapsdBkSrvIntv=0", "U", 0x1e1808),
 "RTSThreshold": ("RTSThreshold=1048576", "A", 0x196cf7),
 "BandCapability": ("BandCapability=0", "U", 0x1e1c08),
 "gChannelBondingMode5GHz": ("gChannelBondingMode5GHz=1", "U", 0x1e1630),
 "gVhtRxMCS": ("gVhtRxMCS=2", "U", 0x1e1ce0),
 "gVhtTxMCS": ("gVhtTxMCS=2", "U", 0x1e1cf8),
}
INF_ONLY_KEYS = ["CountryName", "ignore11dBeacon", "TxBfeeEnable", "AdaptiveSchedulerEnable", "NetBand", "wModeSelect"]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem, d

def check_census(dem, sysdata):
    ini_p = ROOT / INI_REL
    assert sha(ini_p) == INI_SHA, "ini sha MATCH (lane194 pinned)"
    ini = ini_p.read_text()
    keys = []
    for l in ini.splitlines():
        s = l.strip()
        if "=" in s and not s.startswith("#") and not s.startswith(";"):
            keys.append(s.split("=", 1)[0].strip())
    assert len(keys) == 131, f"ini keys x131 exact (got x{len(keys)})"
    assert not any(l.strip().startswith("[") for l in ini.splitlines()), "ini sections x0 exact"
    inf = (ROOT / "vendor/drivers/Drivers/WLAN/qcwlan7150.inf").read_bytes()
    assert sha(ROOT / "vendor/drivers/Drivers/WLAN/qcwlan7150.inf") == lane198.QW_INF_AFTER_SHA, "qcwlan.inf lane196 after-sha unchanged"
    assert sha(ROOT / lane198.QS_REL) == lane198.QS_AFTER_SHA, "qcsubsys.inf lane198 after-sha unchanged"
    inft = inf[2:].decode("utf-16le"); low = sysdata.lower()
    overlap = []
    for k in keys:
        ininf = k.lower() in inft.lower()
        insys = k.encode().lower() in low or k.encode("utf-16le").lower() in low
        if insys: overlap.append((k, ininf))
    assert sorted(k for k, _ in overlap) == sorted(OVERLAP9), f"ini∩sys keys x9 exact (got {[k for k,_ in overlap]})"
    assert all(not ii for _, ii in overlap), "overlap x9 in INF x0 exact (registry omission census)"
    for k, (line, enc, off) in OVERLAP9.items():
        assert line in ini.splitlines(), f"ini line verbatim {line!r}"
        needle = k.encode() if enc == "A" else k.encode("utf-16le")
        assert low.find(needle.lower()) == off, f"{k} sys {enc} first-offset {hex(off)} exact"
        print(f"OVERLAP9 {k}: ini={line!r} sys-{enc}@{hex(off)} inf=x0")
    for k in INF_ONLY_KEYS:
        assert k.lower() in inft.lower(), f"{k} in INF x>=1"
        assert k not in keys, f"{k} not an ini key exact"
    print(f"INI-CENSUS keys x131 sections x0 ini∩sys x9 (INF x0) INF-only-keys x{len(INF_ONLY_KEYS)} MATCH")
    print("VERDICT plainly: INF omission of x9 NOT proven bug (compiled defaults unknown, no execution); no INF edit this lane")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(list(OVERLAP9) + dem) + "\n").encode()
    assert all(n.encode().lower() in orig0.lower() for n in OVERLAP9), "fixture baseline overlap9 present"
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
    print(f"FUZZ-DONE seed=0xC199 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        dem, sysdata = baseline_cheap(expect_count=12)
        check_census(dem, sysdata)
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane199)"
        print(f"live OK: {VERDICT}; ini keys x131, ini∩sys x9 exact offsets, INF omissions x9 not proven bug (no edit); "
              f"fuzz12 seed0xC199 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
