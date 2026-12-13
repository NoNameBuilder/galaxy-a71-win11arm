#!/usr/bin/env python3
"""WIFILANE201 harness: qcwlan INF staged-set vs demanded12/kernel-FW truth table (no edit).\n\nBasis: scripts/test-wifilane200.py imported (lane200); lanes189-197 chained (demanded12 absent\nas files in AP/loops, kernel FW lists lane197, ini lane199). Measured INF lines119-151:\nSourceDisksFiles {wlanmdsp.mbn,data.msc,bdwlan.bin,qcwlan7150.sys}, CopyFiles dest13 all sections;\nWlanFWFiles={wlanmdsp.mbn}, bdwlanFiles={data.msc,bdwlan.bin}. On-disk WLAN dir x6 files exact.\nTruth table: staged_fw ∩ demanded12 = ∅; staged_fw ∩ kernel(FW30∪FWDEF) = {bdwlan.bin};\ndemanded ∩ kernel = {qwlan30.bin,bdwlan30.bin,otp.bin,utf.bin}. Verdict: adding CopyFiles for\nqwlan30/bdwlan30/otp/utf NOT done — files absent vendor-wide (lane194 rglob x0 for regdb-class\nnames; demanded names absent AP lanes189-193), staging absent source breaks install (proven\nabsence). ARM64-section fallback semantics NOT-EVIDENCED host-side, stated. Scratch lane201 only.\nFuzz Random(0xC201); seed expect 11 FAIL rc1 pre-checks.\n"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane201"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane200 = _load("test_wifilane200", "test-wifilane200.py")
lane10 = lane200.lane10
uruns, mut_region, classifier_sanity, aruns = lane200.uruns, lane200.mut_region, lane200.classifier_sanity, lane200.aruns
DEM189, DEM_OFF = lane200.DEM189, lane200.DEM_OFF
VERDICT = "WIFILANE201-STAGED201-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC201, 12, 2.0, 45.0
SRC_FILES = ["wlanmdsp.mbn", "data.msc", "bdwlan.bin", "qcwlan7150.sys"]
STAGED_FW = ["wlanmdsp.mbn", "data.msc", "bdwlan.bin"]
KERNEL_FW = ["qwlan30.bin", "bdwlan30.bin", "otp30.bin", "utf30.bin", "utfbd30.bin", "epping30.bin", "evicted30.bin",
             "qwlan.bin", "bdwlan.bin", "otp.bin", "utf.bin", "utfbd.bin", "epping.bin", "evicted.bin"]
WLAN_DIR_EXPECT = ["Data.msc", "WLANMDSP.MBN", "bdwlan.bin", "qcwlan7150.cat", "qcwlan7150.inf", "qcwlan7150.sys"]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def check_staged(dem):
    infp = ROOT / "vendor/drivers/Drivers/WLAN/qcwlan7150.inf"
    assert sha(infp) == lane200.lane199.lane198.QW_INF_AFTER_SHA, "qcwlan.inf lane196 after-sha MATCH"
    lines = infp.read_bytes()[2:].decode("utf-16le").splitlines()
    assert lines[120] == "wlanmdsp.mbn = 1," and lines[123] == "data.msc   = 1," and lines[124] == "bdwlan.bin = 1,", "SourceDisksFiles fw lines121/124/125 exact"
    assert lines[126] == "qcwlan7150.sys = 1" and lines[129] == "qcwlan7150.sys = 1", "sys lines127+129(ARM64) exact"
    assert lines[135:138] == ["QcWlan.CopyFiles = 13", "bdwlanFiles      = 13", "WlanFWFiles      = 13"], "DestinationDirs dest13 x3 exact"
    assert lines[144] == "wlanmdsp.mbn" and lines[149] == "data.msc" and lines[150] == "bdwlan.bin", "CopyFiles sections lines145/150/151 exact"
    wdir = ROOT / "vendor/drivers/Drivers/WLAN"
    listing = sorted(p.name for p in wdir.iterdir() if p.is_file())
    assert listing == WLAN_DIR_EXPECT, f"WLAN dir x6 exact (got {listing})"
    dem_lower = {d.lower() for d in dem}; staged_lower = {s.lower() for s in STAGED_FW}
    assert staged_lower & dem_lower == set(), "staged_fw ∩ demanded12 = ∅ exact"
    assert (staged_lower & {k.lower() for k in KERNEL_FW}) == {"bdwlan.bin"}, "staged_fw ∩ kernelFW = {bdwlan.bin} exact"
    assert (dem_lower & {k.lower() for k in KERNEL_FW}) == {"qwlan30.bin", "bdwlan30.bin", "otp.bin", "utf.bin"}, "demanded ∩ kernelFW x4 exact"
    for name in ["qwlan30.bin", "bdwlan30.bin", "otp.bin", "utf.bin"]:
        hits = [str(p) for p in (ROOT / "vendor").rglob(name)]
        assert hits == [], f"{name} loose ABSENT in vendor/ (got {hits})"
    log193 = (ROOT / "logs/phase-wifilane193-normal.log").read_text()
    assert "PERNAME-FOTA bdwlctl.bin: ABSENT" in log193, "lane193 fota ABSENT chained"
    print("STAGED-TRUTH staged={wlanmdsp.mbn,data.msc,bdwlan.bin} ∩demanded=∅ ∩kernel={bdwlan.bin}; demanded∩kernel={qwlan30,bdwlan30,otp,utf} all loose-ABSENT MATCH")
    print("VERDICT plainly: no CopyFiles additions (source files proven absent; staging absent breaks install); ARM64 fallback NOT-EVIDENCED")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(SRC_FILES + dem) + "\n").encode()
    assert all(orig0.lower().count(n.lower().encode()) == 1 for n in SRC_FILES), "fixture baseline staged x1 each"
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
    print(f"FUZZ-DONE seed=0xC201 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        check_staged(dem)
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane201)"
        print(f"live OK: {VERDICT}; staged∩demanded=∅, demanded∩kernel x4 loose-ABSENT (no staging edit possible); "
              f"fuzz12 seed0xC201 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
