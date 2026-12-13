#!/usr/bin/env python3
"""WIFILANE225 harness: AMSS/ADSP Children + ADSP_PDInfo census (no edit).

Basis: scripts/test-wifilane224.py imported (lane224) for DEM189 chain. Measured:
[AMSS_Children_MSM] @195 NumChildren=3 line196; child0 WLAN _HID QCOM142B
DeviceType 0x12 FriendlyName "WLAN Device" SurpriseRemovePD=%GUID_WLAN_PD%
lines198-206. [ADSP_PDInfo] @306 NumPDs=1 AUDIO_PD_NAME/GUID_AUDIO_PD lines307-309.
[ADSP_Children] @311 NumChildren=3 line312. Scratch ONLY tmp/phase-wifilane225/.
Fuzz Random(0xC225); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane225"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane224 = _load("test_wifilane224", "test-wifilane224.py")
lane10 = lane224.lane10
uruns, mut_region, classifier_sanity, aruns = lane224.uruns, lane224.mut_region, lane224.classifier_sanity, lane224.aruns
DEM189, DEM_OFF = lane224.DEM189, lane224.DEM_OFF
VERDICT = "WIFILANE225-CHILDREN225-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC225, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def children_pass():
    qs = ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf"
    s = qs.read_bytes()[2:].decode("utf-16le").splitlines()
    assert s[194] == "[AMSS_Children_MSM]", "AMSS_Children_MSM @195 exact"
    assert '"NumChildren", %REG_DWORD%, 0x00000003' in s[195], "AMSS NumChildren=3 line196"
    assert '"QCOM142B"' in s[197], "child0 _HID QCOM142B line198 (WLAN HID)"
    assert "0x00000012" in s[198], "child0 DeviceType 0x12 line199"
    assert '"WLAN Device"' in s[203], "child0 FriendlyName line204"
    assert "%GUID_WLAN_PD%" in s[204], "child0 SurpriseRemovePD WLAN GUID line205"
    assert s[305] == "[ADSP_PDInfo]", "ADSP_PDInfo @306 exact"
    assert "%AUDIO_PD_NAME%" in s[307] and "%GUID_AUDIO_PD%" in s[308], "ADSP PD AUDIO lines308-309"
    assert s[310] == "[ADSP_Children]", "ADSP_Children @311 exact"
    assert '"NumChildren", %REG_DWORD%, 0x00000003' in s[311], "ADSP NumChildren=3 line312"
    print("CHILDREN225 AMSS-MSM NumChildren3 child0=WLAN QCOM142B/0x12; ADSP_PDInfo AUDIO x1; ADSP_Children x3 MATCH")
    print("CHILDREN225-VERDICT plainly: textual pins; child-enumeration runtime NOT-EVIDENCED; no edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(['"QCOM142B"', '"WLAN Device"', "%GUID_WLAN_PD%", "%AUDIO_PD_NAME%"] + dem) + "\n").encode()
    assert orig0.decode().count("QCOM142B") == 1, "fixture baseline HID x1"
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
    print(f"FUZZ-DONE seed=0xC225 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        children_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane225)"
        print(f"live OK: {VERDICT}; Children/PDInfo census pinned (WLAN=AMSS child0 QCOM142B); "
              f"fuzz12 seed0xC225 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
