#!/usr/bin/env python3
"""WIFILANE236 harness: ini-key vs INF-param vs sys-string disjointness map (no edit).

Basis: scripts/test-wifilane235.py imported (lane235) for DEM189 chain. Measured:
WCNSS_qcom_cfg.ini keys x131 uniq x131; qcwlan INF Ndi params x13 + direct x28;
ini(CI, *-stripped) ∩ INF params = empty; ini ∩ INF direct = empty; exact-case
also empty. ini ∩ sys-U exact x4 (lane232 set), CI x8 (+InfraUapsd x4).
Map proves Android ini namespace separate from Windows INF params; ini
consumption by qcwlan.sys NOT-EVIDENCED (lane199/232). NO edit.
Scratch ONLY tmp/phase-wifilane236/. Fuzz Random(0xC236); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane236"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane235 = _load("test_wifilane235", "test-wifilane235.py")
lane10 = lane235.lane10
uruns, mut_region, classifier_sanity, aruns = lane235.uruns, lane235.mut_region, lane235.classifier_sanity, lane235.aruns
DEM189, DEM_OFF = lane235.DEM189, lane235.DEM_OFF
VERDICT = "WIFILANE236-INIMAP236-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC236, 12, 2.0, 45.0
INI_PATH = ROOT / "tmp/srcdiff/a71-common/configs/wifi/WCNSS_qcom_cfg.ini"
INF_PARAMS = ["*LsoV2IPv4", "*LsoV2IPv6", "*ReceiveBuffers", "*RscIPv4", "*RscIPv6",
              "*TransmitBuffers", "D0PCEnable", "EnableACS", "NetworkAddress",
              "PreferredSapBand", "roamPolicy", "scanTimeValid", "shortPreamble"]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def inimap_pass():
    assert INI_PATH.exists(), "upstream ini present (tmp/srcdiff)"
    ikeys = []
    for l in INI_PATH.read_text(errors="ignore").splitlines():
        if l.strip().startswith("#"): continue
        m = re.match(r"\s*([A-Za-z0-9_]+)\s*=", l)
        if m: ikeys.append(m.group(1))
    assert len(ikeys) == 131 and len(set(ikeys)) == 131, f"ini keys x131 uniq exact (got x{len(ikeys)}/x{len(set(ikeys))})"
    inf = (ROOT / "vendor/drivers/Drivers/WLAN/qcwlan7150.inf").read_bytes()[2:].decode("utf-16le").splitlines()
    pkeys = set(); dvals = set()
    for l in inf:
        m = re.match(r"HKR,\s*Ndi\\params\\([^\\,]+)(?:\\enum)?\s*,", l, re.I)
        if m: pkeys.add(m.group(1).strip())
        m2 = re.match(r"HKR,\s*,\s*([^,]+),", l)
        if m2: dvals.add(m2.group(1).strip())
    assert sorted(pkeys) == INF_PARAMS and len(dvals) == 28, "INF params x13/direct x28 re-pinned (lane210)"
    il = {k.lower() for k in ikeys}
    inter_p = sorted(k for k in pkeys if k.lstrip("*").lower() in il)
    inter_d = sorted(k for k in dvals if k.lower() in il)
    assert inter_p == [] and inter_d == [], f"ini disjoint from INF names CI (params={inter_p} direct={inter_d})"
    assert not (pkeys & set(ikeys)), "ini disjoint from INF params exact-case"
    qw = ROOT / lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    d = qw.read_bytes()
    uni = {u.decode("utf-16le") for u in re.findall(rb"(?:[\x20-\x7e]\x00){3,40}", d)}
    unil = {x.lower() for x in uni}
    n_exact = sum(1 for k in set(ikeys) if k in uni)
    n_ci = sum(1 for k in set(ikeys) if k.lower() in unil)
    assert n_exact == 4 and n_ci == 8, f"ini∩sys-U exact x4/CI x8 exact (got x{n_exact}/x{n_ci})"
    print("INIMAP236 ini x131 disjoint INF params/direct (CI+exact); ini∩sys-U exact x4/CI x8 MATCH")
    print("INIMAP236-VERDICT plainly: Android ini namespace disjoint from Windows INF params by name; sys consumption of ini keys NOT-EVIDENCED; NO edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(INF_PARAMS + ["RTSThreshold", "BandCapability"] + dem) + "\n").encode()
    assert orig0.decode().count("BandCapability") == 1, "fixture baseline BandCapability x1"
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
    print(f"FUZZ-DONE seed=0xC236 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        inimap_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane236)"
        print(f"live OK: {VERDICT}; ini/INF/sys name map pinned (disjoint namespaces, no edit); "
              f"fuzz12 seed0xC236 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
