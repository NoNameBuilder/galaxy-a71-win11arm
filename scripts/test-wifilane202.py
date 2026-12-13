#!/usr/bin/env python3
"""WIFILANE202 harness: firmware staging layout SPEC (pinned text, no files staged/invented).\n\nBasis: scripts/test-wifilane201.py imported (lane201) for DEM189 chain, staged truth table;\nINF dest lines + proprietary lines811-818 + kernel FW lists are the pinned sources.\nSPEC (if binaries existed): Windows target = INF DestinationDirs dest 13 (%13% driver dir,\nCopyFiles sections WlanFWFiles/bdwlanFiles lines143-151) names = SourceDisksFiles entries;\nAndroid target = /vendor/firmware/wlan/qca_cld/<name> (proprietary-files common 816-818:\nbdwlan.bin/grippower.info/regdb.bin only); kernel lookup = cnss2 fw_path subdir prefix\n(qca6174/ etc, converged only, lane200) + FW30/FWDEF name lists (lane197).\nStatus per row measured: PRESENT-loose only for staged trio in WLAN dir; all other rows\nABSENT-loose in vendor/ + ABSENT as files in AP (lanes189-193 chained from lane201 log).\nSPEC forbids staging absent binaries: rows SPEC-ONLY-NO-FILE. Scratch lane202 only.\nFuzz Random(0xC202) on spec-table fixture; seed expect 11 FAIL rc1 pre-checks.\n"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane202"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane201 = _load("test_wifilane201", "test-wifilane201.py")
lane10 = lane201.lane10
uruns, mut_region, classifier_sanity, aruns = lane201.uruns, lane201.mut_region, lane201.classifier_sanity, lane201.aruns
DEM189, DEM_OFF = lane201.DEM189, lane201.DEM_OFF
VERDICT = "WIFILANE202-STAGESPEC202-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC202, 12, 2.0, 45.0
# SPEC rows: (name, win_target, android_target, kernel_list, status)
SPEC_ROWS = [
 ("wlanmdsp.mbn", "%13%/wlanmdsp.mbn", "(modem rfs image, qcsubsys Remote)", "-", "PRESENT-loose(WLANMDSP.MBN)"),
 ("data.msc", "%13%/data.msc", "-", "-", "PRESENT-loose(Data.msc)"),
 ("bdwlan.bin", "%13%/bdwlan.bin", "/vendor/firmware/wlan/qca_cld/bdwlan.bin", "FWDEF", "PRESENT-loose"),
 ("grippower.info", "-", "/vendor/firmware/wlan/qca_cld/grippower.info", "-", "ABSENT-loose(spec-android-only)"),
 ("regdb.bin", "-", "/vendor/firmware/wlan/qca_cld/regdb.bin", "-", "ABSENT-loose(spec-android-only)"),
 ("qwlan30.bin", "%13%/qwlan30.bin", "qca6174/qwlan30.bin", "FW30", "SPEC-ONLY-NO-FILE"),
 ("bdwlan30.bin", "%13%/bdwlan30.bin", "qca6174/bdwlan30.bin", "FW30", "SPEC-ONLY-NO-FILE"),
 ("otp30.bin", "%13%/otp30.bin", "qca6174/otp30.bin", "FW30", "SPEC-ONLY-NO-FILE"),
 ("utf30.bin", "%13%/utf30.bin", "qca6174/utf30.bin", "FW30", "SPEC-ONLY-NO-FILE"),
 ("utfbd30.bin", "%13%/utfbd30.bin", "qca6174/utfbd30.bin", "FW30", "SPEC-ONLY-NO-FILE"),
 ("epping30.bin", "%13%/epping30.bin", "qca6174/epping30.bin", "FW30", "SPEC-ONLY-NO-FILE"),
 ("evicted30.bin", "%13%/evicted30.bin", "qca6174/evicted30.bin", "FW30", "SPEC-ONLY-NO-FILE"),
 ("otp.bin", "%13%/otp.bin", "<fw_path>/otp.bin", "FWDEF", "SPEC-ONLY-NO-FILE"),
 ("utf.bin", "%13%/utf.bin", "<fw_path>/utf.bin", "FWDEF", "SPEC-ONLY-NO-FILE"),
 ("bdwlctl.bin", "%13%/bdwlctl.bin", "-", "demanded-only", "SPEC-ONLY-NO-FILE(debug-string-in-super-lane192)"),
 ("codeswap.bin", "%13%/codeswap.bin", "-", "demanded-only", "SPEC-ONLY-NO-FILE"),
 ("qca61x4.bin", "%13%/qca61x4.bin", "-", "demanded-only", "SPEC-ONLY-NO-FILE"),
]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def check_spec(dem):
    # pin sources: INF dest + proprietary + kernel lists (via lane201 constants)
    infp = ROOT / "vendor/drivers/Drivers/WLAN/qcwlan7150.inf"
    assert sha(infp) == lane201.lane200.lane199.lane198.QW_INF_AFTER_SHA, "qcwlan.inf after-sha MATCH"
    lines = infp.read_bytes()[2:].decode("utf-16le").splitlines()
    assert lines[135:138] == ["QcWlan.CopyFiles = 13", "bdwlanFiles      = 13", "WlanFWFiles      = 13"], "dest13 x3 pinned"
    prop = (ROOT / "tmp/srcdiff/a71-common/proprietary-files.txt").read_text().splitlines()
    assert prop[815:818] == ["vendor/firmware/wlan/qca_cld/bdwlan.bin", "vendor/firmware/wlan/qca_cld/grippower.info", "vendor/firmware/wlan/qca_cld/regdb.bin"], "android fw trio pinned lines816-818"
    kern_demanded = {"qwlan30.bin", "bdwlan30.bin", "otp.bin", "utf.bin"}
    assert kern_demanded <= {d.lower() for d in dem}, "kernel∩demanded x4 pinned (lane197)"
    print(f"SPEC202 rows x{len(SPEC_ROWS)} dest13/android-qca_cld(FWDEF+FW30 subdir)/kernel-lists pinned MATCH")
    for name, win, andr, klist, status in SPEC_ROWS:
        print(f" SPEC {name} win={win} android={andr} kernel={klist} status={status}")
    # status verification: PRESENT rows exist loose (CI), SPEC-ONLY rows absent loose
    wdir = ROOT / "vendor/drivers/Drivers/WLAN"
    loose = {p.name.lower() for p in wdir.iterdir() if p.is_file()}
    for name, win, andr, klist, status in SPEC_ROWS:
        if status.startswith("PRESENT"):
            assert name.lower() in loose, f"{name} PRESENT-loose verified"
        elif status.startswith("SPEC-ONLY"):
            hits = [str(p) for p in (ROOT / "vendor").rglob(name)]
            assert hits == [], f"{name} SPEC-ONLY no-file verified (got {hits})"
    log201 = (ROOT / "logs/phase-wifilane201-normal.log").read_text()
    assert "staged∩demanded=∅" in log201, "lane201 staged truth chained"
    print("SPEC202-VERDICT: layout pinned as text only; absent binaries NOT staged/invented; PRESENT trio = wlanmdsp.mbn+data.msc+bdwlan.bin")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join([r[0] for r in SPEC_ROWS] + dem) + "\n").encode()
    assert all(orig0.lower().count(r[0].lower().encode()) >= 1 for r in SPEC_ROWS), "fixture baseline spec names present"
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
    print(f"FUZZ-DONE seed=0xC202 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        check_spec(dem)
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane202)"
        print(f"live OK: {VERDICT}; staging SPEC pinned (dest13 + qca_cld + fw_path), absent binaries spec-only; "
              f"fuzz12 seed0xC202 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
