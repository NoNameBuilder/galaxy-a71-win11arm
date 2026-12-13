#!/usr/bin/env python3
"""WIFILANE237 harness: fw-union x26 per-name source-chain table v2 (spec only).

Basis: scripts/test-wifilane236.py imported (lane236) for DEM189 chain; lane233 union
recomputed per source: lane202 SPEC_ROWS x17, kernel FW30/FWDEF (lane200 main.c sha),
demanded12 (baseline), upstream proprietary wifi x3 (lane194: bdwlan.bin+
grippower.info+regdb.bin). Measured bucket counts (spec,fw30,fwdef,dem,prop) sum x26.
PRESENT-loose x3 only; rest SPEC-ONLY (AP+BL absent lanes191/204). Nothing staged.
Scratch ONLY tmp/phase-wifilane237/. Fuzz Random(0xC237); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane237"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane236 = _load("test_wifilane236", "test-wifilane236.py")
lane10 = lane236.lane10
uruns, mut_region, classifier_sanity, aruns = lane236.uruns, lane236.mut_region, lane236.classifier_sanity, lane236.aruns
DEM189, DEM_OFF = lane236.DEM189, lane236.DEM_OFF
VERDICT = "WIFILANE237-FWV2-237-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC237, 12, 2.0, 45.0
FW30 = ["qwlan30.bin", "bdwlan30.bin", "otp30.bin", "utf30.bin", "utfbd30.bin", "epping30.bin", "evicted30.bin"]
FWDEF = ["qwlan.bin", "bdwlan.bin", "otp.bin", "utf.bin", "utfbd.bin", "epping.bin", "evicted.bin"]
PROP3 = {"bdwlan.bin", "grippower.info", "regdb.bin"}
PRESENT_LOOSE = {"wlanmdsp.mbn", "data.msc", "bdwlan.bin"}
BUCKETS = {
 (False, False, False, True, False): 5,
 (True, True, False, False, False): 5,
 (False, False, True, False, False): 4,
 (True, False, False, True, False): 3,
 (True, False, False, False, False): 2,
 (True, True, False, True, False): 2,
 (True, False, False, False, True): 2,
 (True, False, True, True, False): 2,
 (True, False, True, False, True): 1,
}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def fwv2_pass(dem):
    lane202 = lane236.lane235.lane234.lane233.lane202
    lane200 = lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200
    b = lane200.git_show("a71-kernel", "drivers/net/wireless/cnss2/main.c"); t = b.decode()
    assert hashlib.sha256(b).hexdigest() == lane200.CNSS_SHA, "main.c sha MATCH"
    for n in FW30 + FWDEF:
        assert f'"{n}"' in t, f"kernel name {n} pinned in main.c"
    pf = ROOT / "tmp/srcdiff/a71-common/proprietary-files.txt"
    assert pf.exists(), "proprietary-files.txt present"
    pft = pf.read_text(errors="ignore")
    for n in PROP3:
        assert n in pft, f"upstream proprietary name {n} present"
    spec = {r[0].lower() for r in lane202.SPEC_ROWS}
    fw30, fwdef, deml = set(FW30), set(FWDEF), {d.lower() for d in dem}
    union = spec | fw30 | fwdef | deml
    assert len(union) == 26 and len(spec) == 17 and len(spec & union) == 17 and len(fw30 & union) == 7 and len(fwdef & union) == 7 and len(deml & union) == 12 and len(PROP3 & union) == 3, "source-set sizes x26/x17/x7/x7/x12/x3 exact"
    c = Counter()
    for n in union:
        c[(n in spec, n in fw30, n in fwdef, n in deml, n in PROP3)] += 1
    assert dict(c) == BUCKETS, f"bucket counts (spec,fw30,fwdef,dem,prop) exact (got {dict(c)})"
    for k in sorted(BUCKETS):
        names = sorted(n for n in union if (n in spec, n in fw30, n in fwdef, n in deml, n in PROP3) == k)
        print(f"FWV2 bucket spec={int(k[0])} fw30={int(k[1])} fwdef={int(k[2])} dem={int(k[3])} prop={int(k[4])} x{BUCKETS[k]} {','.join(names)}")
    wlandir = ROOT / "vendor/drivers/Drivers/WLAN"
    loose = {p.name.lower() for p in wlandir.iterdir() if p.is_file()}
    assert PRESENT_LOOSE <= loose, "present-loose x3 on disk in WLAN dir"
    others = sorted(union - PRESENT_LOOSE)
    for n in others:
        assert n not in loose, f"spec-only name {n} has no loose file"
    print("FWV2-VERDICT plainly: x26 source-chain buckets pinned; x3 present-loose, x23 spec-only no loose file; nothing staged")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(FW30 + FWDEF + ["grippower.info", "regdb.bin"] + dem) + "\n").encode()
    assert orig0.decode().count("bdwlan30.bin") == 2, "fixture baseline bdwlan30 x2 (FW30+demanded)"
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
    print(f"FUZZ-DONE seed=0xC237 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        fwv2_pass(dem)
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane237)"
        print(f"live OK: {VERDICT}; fw union x26 source buckets pinned (9 buckets, x3 present/x23 spec-only); "
              f"fuzz12 seed0xC237 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
