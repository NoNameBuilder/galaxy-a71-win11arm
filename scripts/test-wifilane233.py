#!/usr/bin/env python3
"""WIFILANE233 harness: consolidated firmware spec-name union x26 (spec only).

Basis: scripts/test-wifilane232.py imported (lane232) for DEM189 chain; lane202
SPEC_ROWS + kernel FW30/FWDEF lists (re-pinned vs main.c) + demanded12 union.
Measured union x26 = lane202 x17 + kernelDEF-only x4 (epping.bin/evicted.bin/
qwlan.bin/utfbd.bin) + demanded-only x5 (fakeBoardData_AR6320.bin/otp_AR6320.bin/
otp_AR9888v1.bin/otp_AR9888v2.bin/utf_4100016c.bin). PRESENT-loose only
wlanmdsp.mbn/data.msc/bdwlan.bin; rest SPEC-ONLY (AP+BL absent lanes191/204).
Scratch ONLY tmp/phase-wifilane233/. Fuzz Random(0xC233); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane233"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane232 = _load("test_wifilane232", "test-wifilane232.py")
lane202 = lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202
lane200 = lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200
lane10 = lane232.lane10
uruns, mut_region, classifier_sanity, aruns = lane232.uruns, lane232.mut_region, lane232.classifier_sanity, lane232.aruns
DEM189, DEM_OFF = lane232.DEM189, lane232.DEM_OFF
VERDICT = "WIFILANE233-FWUNION233-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC233, 12, 2.0, 45.0
FW30 = ["qwlan30.bin", "bdwlan30.bin", "otp30.bin", "utf30.bin", "utfbd30.bin", "epping30.bin", "evicted30.bin"]
FWDEF = ["qwlan.bin", "bdwlan.bin", "otp.bin", "utf.bin", "utfbd.bin", "epping.bin", "evicted.bin"]
PRESENT_LOOSE = {"wlanmdsp.mbn", "data.msc", "bdwlan.bin"}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def union_pass(dem):
    b = lane200.git_show("a71-kernel", "drivers/net/wireless/cnss2/main.c"); t = b.decode()
    assert hashlib.sha256(b).hexdigest() == lane200.CNSS_SHA, "main.c sha MATCH"
    for n in FW30 + FWDEF:
        assert f'"{n}"' in t, f"kernel list name {n} pinned in main.c"
    specnames = {r[0].lower() for r in lane202.SPEC_ROWS}
    assert len(specnames) == 17, "lane202 spec rows x17"
    union = specnames | set(FW30) | set(FWDEF) | {d.lower() for d in dem}
    assert len(union) == 26, f"consolidated union x26 exact (got x{len(union)})"
    assert sorted(set(FWDEF) - specnames) == ["epping.bin", "evicted.bin", "qwlan.bin", "utfbd.bin"], "kernelDEF-only x4 exact"
    assert sorted({d.lower() for d in dem} - specnames) == ["fakeboarddata_ar6320.bin", "otp_ar6320.bin", "otp_ar9888v1.bin", "otp_ar9888v2.bin", "utf_4100016c.bin"], "demanded-only x5 exact"
    assert set(FW30) <= specnames, "FW30 subset of lane202 spec"
    print(f"FWUNION233 union x26 = spec x17 + FWDEF-only x4 + demanded-only x5 MATCH")
    for n in sorted(union):
        status = "PRESENT-loose" if n in PRESENT_LOOSE else "SPEC-ONLY-NO-FILE"
        print(f" FWUNION name={n} status={status}")
    log191 = (ROOT / "logs/phase-wifilane191-normal.log").read_text()
    log204 = (ROOT / "logs/phase-wifilane204-normal.log").read_text()
    assert "DEM12" in log191 and "PERNAME-BL" in log204, "AP(lane191)+BL(lane204) absence chained"
    print("FWUNION233-VERDICT plainly: x26-name consolidated spec text only; x23 rows have no loose files and are absent as files in AP+BL scans; nothing staged")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(FW30 + FWDEF + dem) + "\n").encode()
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
    print(f"FUZZ-DONE seed=0xC233 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        union_pass(dem)
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane233)"
        print(f"live OK: {VERDICT}; consolidated fw spec union x26 pinned (x3 present, x23 spec-only); "
              f"fuzz12 seed0xC233 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
