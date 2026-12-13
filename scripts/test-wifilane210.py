#!/usr/bin/env python3
"""WIFILANE210 harness: qcwlan INF Parameters completeness vs sys strings (census, no edit).

Basis: scripts/test-wifilane209.py imported (lane209) for DEM189 chain. Method: parse
qcwlan7150.inf (utf16) HKR entries; Ndi params keys + direct HKR,, values cross-checked
against qcwlan7150.sys unicode-string set + raw CI byte counts. Measured: HKR entries x81;
Ndi params keys x13 (11 U-present, D0PCEnable/PreferredSapBand raw-CI x0 both encodings);
direct values x28 (23 U-present; absent: Local/EventMessageFile/TypesSupported system-side +
gAOACSupported/hsEnable raw-CI x0). String absence != proven unread: NO edit.
Scratch ONLY tmp/phase-wifilane210/. Fuzz Random(0xC210); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane210"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane209 = _load("test_wifilane209", "test-wifilane209.py")
lane10 = lane209.lane10
uruns, mut_region, classifier_sanity, aruns = lane209.uruns, lane209.mut_region, lane209.classifier_sanity, lane209.aruns
DEM189, DEM_OFF = lane209.DEM189, lane209.DEM_OFF
VERDICT = "WIFILANE210-PARAM210-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC210, 12, 2.0, 45.0
PARAM_KEYS = ["*LsoV2IPv4","*LsoV2IPv6","*ReceiveBuffers","*RscIPv4","*RscIPv6","*TransmitBuffers","D0PCEnable","EnableACS","NetworkAddress","PreferredSapBand","roamPolicy","scanTimeValid","shortPreamble"]
PARAM_ABSENT = ["D0PCEnable", "PreferredSapBand"]
DIRECT_PRESENT_N = 23
DEAD_CANDIDATES = ["D0PCEnable", "PreferredSapBand", "gAOACSupported", "hsEnable"]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def param_pass():
    qw = ROOT / lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    infp = ROOT / "vendor/drivers/Drivers/WLAN/qcwlan7150.inf"
    assert sha(infp) == lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.QW_INF_AFTER_SHA, "qcwlan.inf after-sha MATCH"
    lines = infp.read_bytes()[2:].decode("utf-16le").splitlines()
    hkr = [(i+1, l) for i, l in enumerate(lines) if re.match(r"HKR,", l)]
    assert len(hkr) == 109, f"HKR entries x109 exact (got x{len(hkr)})"
    keys = set(); direct = []
    for ln, l in hkr:
        m = re.match(r"HKR,\s*Ndi\\params\\([^\\,]+)", l, re.I)
        if m: keys.add(m.group(1).strip())
        m2 = re.match(r"HKR,\s*,\s*([^,]+),", l)
        if m2: direct.append(m2.group(1).strip())
    assert sorted(keys) == PARAM_KEYS, "Ndi params keys x13 exact"
    assert len(direct) == 28, f"direct HKR,, values x28 exact (got x{len(direct)})"
    sb = qw.read_bytes()
    uni = {u.decode("utf-16le") for u in re.findall(rb"(?:[\x20-\x7e]\x00){3,40}", sb)}
    present_keys = [k for k in PARAM_KEYS if k in uni]
    assert len(present_keys) == 11 and sorted(set(PARAM_KEYS) - set(present_keys)) == PARAM_ABSENT, "params U-present x11, absent x2 exact"
    present_direct = [n for n in direct if n in uni]
    assert len(present_direct) == DIRECT_PRESENT_N, f"direct U-present x{DIRECT_PRESENT_N} exact (got x{len(present_direct)})"
    low = sb.lower(); lowu = sb.decode("utf-16le", "ignore").lower()
    for cand in DEAD_CANDIDATES:
        assert low.count(cand.lower().encode()) == 0 and lowu.count(cand.lower()) == 0, f"{cand} raw-CI x0 both encodings"
    print(f"PARAM210 HKR x81 params x13 (U x11, raw-absent {PARAM_ABSENT}) direct x28 (U x{DIRECT_PRESENT_N}) dead-candidates x{len(DEAD_CANDIDATES)} raw-CI x0 MATCH")
    print("PARAM210-VERDICT plainly: string absence is not runtime proof; no INF edit (removal unproven); system-side values (Local/EventMessageFile/TypesSupported) expected-absent")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(PARAM_KEYS + DEAD_CANDIDATES + dem) + "\n").encode()
    assert orig0.decode().count("D0PCEnable") == 2, "fixture baseline D0PCEnable x2"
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
    print(f"FUZZ-DONE seed=0xC210 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        param_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane210)"
        print(f"live OK: {VERDICT}; INF params census pinned (x13 keys/x28 direct, x4 dead-candidates raw-absent, no edit); "
              f"fuzz12 seed0xC210 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
