#!/usr/bin/env python3
"""WIFILANE209 harness: PD-name -> staging-slot mapping SPEC (text only, no staging).\n\nBasis: scripts/test-wifilane208.py imported (lane208) for DEM189 chain; lane200 FWPATH_BLOCK\n+ git_show reused. Pinned sources: qcsubsys7150.inf WLAN PD (PDName/GUID lines192-193,\nGUID/name strings 508-509 post-lane198-shift, WLAN_Hashmapping @467), kernel cnss plat ids\n(qca6174/6290/6390/qcaconv) + fw_path_table, DTS icnss compatible (lane197 constants via\nmain.c/atoll substrings fresh-fetched). SPEC rows map PD/service -> slot -> fw names;\nslots = lane202 dest13 / qca_cld android / qca6174 kernel-subdir. Absent files spec-only.\nScratch ONLY tmp/phase-wifilane209/. Fuzz Random(0xC209); seed expect 11 FAIL rc1.\n"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane209"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane208 = _load("test_wifilane208", "test-wifilane208.py")
lane200 = lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200
lane10 = lane208.lane10
uruns, mut_region, classifier_sanity, aruns = lane208.uruns, lane208.mut_region, lane208.classifier_sanity, lane208.aruns
DEM189, DEM_OFF = lane208.DEM189, lane208.DEM_OFF
VERDICT = "WIFILANE209-PDMAP209-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC209, 12, 2.0, 45.0
PD_NAME_LINE = 'WLAN_PD_NAME  = "msm/modem/wlan_pd"'
PD_GUID_LINE = 'GUID_WLAN_PD  = "{AAC57310-BE12-4727-8523-76C215D1EC39}"'
SPEC_MAP = [  # (pd_or_service, slot, fw_names, status)
 ("msm/modem/wlan_pd (qcsubsys PDInfo\\0)", "%13% via qcwlan CopyFiles", "wlanmdsp.mbn+data.msc+bdwlan.bin", "PRESENT-loose-staged"),
 ("msm/modem/wlan_pd Remote path", "rfs/msm/mpss/readonly/firmware/image", "wlanmdsp.mbn", "modem-side(name-only)"),
 ("qcom,icnss (DTS)", "qca6174/ kernel-subdir (converged)", "FW30: qwlan30/bdwlan30/otp30/utf30/utfbd30/epping30/evicted30", "SPEC-ONLY-NO-FILE"),
 ("qcom,cnss-qca-converged", "<fw_path>/", "FWDEF: qwlan/bdwlan/otp/utf/utfbd/epping/evicted", "SPEC-ONLY-NO-FILE(except bdwlan.bin staged)"),
 ("android qca_cld3 (BoardConfig)", "/vendor/firmware/wlan/qca_cld/", "bdwlan.bin+grippower.info+regdb.bin", "bdwlan PRESENT; other2 ABSENT-loose"),
 ("qcwlan service (INF AddService)", "%13%\\qcwlan7150.sys", "qcwlan7150.sys+cat", "PRESENT-loose"),
]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def check_map(dem):
    qs = ROOT / lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.QS_REL
    assert sha(qs) == lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.QS_AFTER_SHA, "qcsubsys after-sha MATCH"
    qst = qs.read_bytes()[2:].decode("utf-16le"); qsl = qst.splitlines()
    assert qsl[507] == PD_GUID_LINE and qsl[508] == PD_NAME_LINE, "PD GUID/name strings lines508-509 exact"
    assert 'HKR, PDInfo\\0, "PDName", %REG_SZ%,    %WLAN_PD_NAME%' in qsl[191], "PDInfo\\0 PDName line192 exact"
    assert 'HKR, PDInfo\\0, "GUID",   %REG_SZ%,    %GUID_WLAN_PD%' in qsl[192], "PDInfo\\0 GUID line193 exact"
    assert "[WLAN_Hashmapping]" == qsl[466], "WLAN_Hashmapping section @467 exact"
    b = lane200.git_show("a71-kernel", "drivers/net/wireless/cnss2/main.c"); t = b.decode()
    assert hashlib.sha256(b).hexdigest() == lane200.CNSS_SHA, "main.c sha MATCH (lane197/200)"
    assert lane200.FWPATH_BLOCK in t, "fw_path_table verbatim"
    for pn in ["qca6174", "qca6290", "qca6390", "qcaconv"]:
        assert f'.name = "{pn}"' in t, f"plat id {pn} present"
    atoll = lane200.git_show("a71-kernel", "arch/arm64/boot/dts/qcom/atoll.dtsi").decode()
    assert 'compatible = "qcom,icnss";' in atoll, "icnss compatible pinned"
    print(f"PDMAP209 sources pinned: PDName/GUID + plat x4 + fw_path + icnss MATCH; SPEC rows x{len(SPEC_MAP)}:")
    for pd, slot, names, status in SPEC_MAP:
        print(f" MAP pd={pd} slot={slot} fw={names} status={status}")
    print("PDMAP209-VERDICT: mapping spec text only; SPEC-ONLY rows have no loose files (lane201/202 chained), nothing staged")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join([r[0] + "|" + r[1] for r in SPEC_MAP] + dem) + "\n").encode()
    assert orig0.decode().count("wlan_pd") == 2, "fixture baseline wlan_pd x2"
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
    print(f"FUZZ-DONE seed=0xC209 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        check_map(dem)
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane209)"
        print(f"live OK: {VERDICT}; PD->slot SPEC x{len(SPEC_MAP)} pinned, absent rows spec-only; "
              f"fuzz12 seed0xC209 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
