#!/usr/bin/env python3
"""WIFILANE232 harness: ini x9 key-name census in qcwlan.sys encodings (no edit).

Basis: scripts/test-wifilane231.py imported (lane231) for DEM189 chain; lane199 ini x9
overlap revisited with encoding split. Measured per key (Uexact in 3-40 run set,
raw A-CI, raw U16-CI, raw A-CS): InfraUapsd x4 = (F,0,1,0) with lowercase-first
'infraUapsd...' variants in U set; RTSThreshold = (F,2,0,2) both hits are
MpQuery/MpSetRTSThreshold OID names (substring, not standalone key);
BandCapability/gChannelBondingMode5GHz/gVhtRxMCS/gVhtTxMCS = (T,0,1,0).
Name census != ini-consumption proof (lane199): NO edit. Scratch ONLY
tmp/phase-wifilane232/. Fuzz Random(0xC232); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane232"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane231 = _load("test_wifilane231", "test-wifilane231.py")
lane10 = lane231.lane10
uruns, mut_region, classifier_sanity, aruns = lane231.uruns, lane231.mut_region, lane231.classifier_sanity, lane231.aruns
DEM189, DEM_OFF = lane231.DEM189, lane231.DEM_OFF
VERDICT = "WIFILANE232-ININAME232-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC232, 12, 2.0, 45.0
# key -> (Uexact, A-CI, U16-CI, A-CS)
TABLE = {
 "InfraUapsdVoSrvIntv": (False, 0, 1, 0),
 "InfraUapsdViSrvIntv": (False, 0, 1, 0),
 "InfraUapsdBeSrvIntv": (False, 0, 1, 0),
 "InfraUapsdBkSrvIntv": (False, 0, 1, 0),
 "RTSThreshold": (False, 2, 0, 2),
 "BandCapability": (True, 0, 1, 0),
 "gChannelBondingMode5GHz": (True, 0, 1, 0),
 "gVhtRxMCS": (True, 0, 1, 0),
 "gVhtTxMCS": (True, 0, 1, 0),
}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def ininame_pass():
    qw = ROOT / lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    d = qw.read_bytes()
    low = d.lower(); lowu = d.decode("utf-16le", "ignore").lower()
    uni = {u.decode("utf-16le") for u in re.findall(rb"(?:[\x20-\x7e]\x00){3,40}", d)}
    for k, (ue, aci, uci, acs) in TABLE.items():
        got = (k in uni, low.count(k.lower().encode()), lowu.count(k.lower()), d.count(k.encode()))
        assert got == (ue, aci, uci, acs), f"{k} census (Uexact,A-CI,U16-CI,A-CS) exact (got {got})"
        print(f"ININAME232 {k} Uexact={ue} A-CI x{aci} U16-CI x{uci} A-CS x{acs} MATCH")
    for k in ["infraUapsdVoSrvIntv", "infraUapsdViSrvIntv", "infraUapsdBeSrvIntv", "infraUapsdBkSrvIntv"]:
        assert k in uni, f"lowercase-first variant {k} in U set"
    assert b"MpQueryRTSThreshold" in d and b"MpSetRTSThreshold" in d, "RTS hits are OID-handler substrings x2"
    print("ININAME232-VERDICT plainly: name encoding map pinned (U16 x8 case-var, RTS-printable-substring x2); ini consumption/defaults NOT-EVIDENCED (lane199 stands); NO edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(list(TABLE) + dem) + "\n").encode()
    assert orig0.decode().count("RTSThreshold") == 1, "fixture baseline RTS x1"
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
    print(f"FUZZ-DONE seed=0xC232 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        ininame_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane232)"
        print(f"live OK: {VERDICT}; ini x9 encoding census pinned, ini consumption NOT-EVIDENCED (lane199 stands); "
              f"fuzz12 seed0xC232 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
