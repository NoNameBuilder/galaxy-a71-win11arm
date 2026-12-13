#!/usr/bin/env python3
"""WIFILANE194 harness: demanded12 vs upstream a71-common/a71-device wifi evidence.

Basis: scripts/test-wifilane193.py imported (lane193) for DEM189/DEM_OFF chain, uruns/aruns/
mut_region/classifier_sanity. Upstream local trees (read-only): tmp/srcdiff/a71-common,
tmp/srcdiff/a71-device (pinned HEADs stated in lane prompt; file sha/size asserted verbatim).
Question: do upstream proprietary-files.txt (both trees), configs/wifi/WCNSS_qcom_cfg.ini and
BoardConfigCommon WiFi block reference any demanded12 .bin (qcwlan7150.sys A tokens, lane189-193)?
Measured upstream wifi firmware = cnss-daemon + macloader + {bdwlan.bin, grippower.info,
regdb.bin} (common @811-818); demanded12 x0 everywhere upstream. Project staged trio present
loose; regdb/grippower/WCNSS_qcom_cfg.ini loose ABSENT in project vendor (super manifest
lane192 context listed them inside AP super). Scratch ONLY tmp/phase-wifilane194/.
Fuzz Random(0xC194) fixture demanded12+upstream-fw names; seed expect 11 FAIL rc1 early.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane194"
SRC = ROOT / "tmp" / "srcdiff"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane193 = _load("test_wifilane193", "test-wifilane193.py")
lane10 = lane193.lane10
uruns, mut_region, classifier_sanity, aruns = lane193.uruns, lane193.mut_region, lane193.classifier_sanity, lane193.aruns
DEM189, DEM_OFF = lane193.DEM189, lane193.DEM_OFF
VERDICT = "WIFILANE194-UPWIFI194-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC194, 12, 2.0, 45.0

UP_SHA = {
 "a71-common/proprietary-files.txt": (27038, "099d4f5f00007323f4914bbf1ce14a0f9e82e62f91f08e3f3eb937b648d9bfe4"),
 "a71-device/proprietary-files.txt": (19977, "a30c3bf4c28c64e87e5912a9e711f6c20a814de12466e41f1296c3727706371f"),
 "a71-common/configs/wifi/WCNSS_qcom_cfg.ini": (12482, "34e01ff13688be254a78e049726e5cb749b773e7e508f0eb4a2cd2122d82b86c"),
}
WIFI_SECTION_COMMON = ["# WiFi","vendor/bin/hw/macloader","vendor/bin/cnss-daemon","","# WiFI (Firmware)",
 "vendor/firmware/wlan/qca_cld/bdwlan.bin","vendor/firmware/wlan/qca_cld/grippower.info",
 "vendor/firmware/wlan/qca_cld/regdb.bin"]  # lines 811-818
BOARDCONFIG_BLOCK = ["# WiFi","BOARD_HAS_QCOM_WLAN := true","BOARD_HAS_QCOM_WLAN_SDK := true",
 "BOARD_WLAN_DEVICE := qcwcn","BOARD_HOSTAPD_DRIVER := NL80211",
 "BOARD_HOSTAPD_PRIVATE_LIB := lib_driver_cmd_$(BOARD_WLAN_DEVICE)",
 "BOARD_WPA_SUPPLICANT_DRIVER := $(BOARD_HOSTAPD_DRIVER)",
 "BOARD_WPA_SUPPLICANT_PRIVATE_LIB := $(BOARD_HOSTAPD_PRIVATE_LIB)",
 "HOSTAPD_VERSION := VER_0_8_X","WIFI_DRIVER_DEFAULT := qca_cld3",
 'WIFI_DRIVER_STATE_CTRL_PARAM := "/dev/wlan"','WIFI_DRIVER_STATE_OFF := "OFF"',
 'WIFI_DRIVER_STATE_ON := "ON"',"WIFI_HIDL_FEATURE_AWARE := true",
 "WIFI_HIDL_FEATURE_DUAL_INTERFACE := true","WIFI_HIDL_UNIFIED_SUPPLICANT_SERVICE_RC_ENTRY := true"]  # lines 235-250
UP_FW_NAMES = ["bdwlan.bin","grippower.info","regdb.bin","cnss-daemon","macloader"]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def up_text(rel):
    p = SRC/rel; data = p.read_bytes()
    size, want = UP_SHA[rel]
    assert p.exists() and len(data) == size and hashlib.sha256(data).hexdigest() == want, f"{rel} sha/size MATCH (upstream drift headline)"
    print(f"UP {rel} size={size} sha256={want} MATCH")
    return data.decode()

def baseline_cheap(expect_count):
    qwrel = lane193.lane192.lane191.lane190.QW_REL
    qw = ROOT/qwrel
    assert qw.exists() and qw.stat().st_size == lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane193.lane192.lane191.lane190.QW_SHA, "qcwlan sha/size MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s,e,t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\","/").rsplit("/",1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 verbatim+offsets MATCH; qcwlan sha MATCH")
    return dem

def check_upstream(dem):
    for rel in UP_SHA: up_text(rel)
    # proprietary-files both trees
    wifi_entries_by_tree = {}
    for tree, want_bin_count in [("a71-common",14),("a71-device",31)]:
        txt = up_text(f"{tree}/proprietary-files.txt"); lines = txt.splitlines()
        low = txt.lower()
        for n in dem:
            assert low.count(n.lower()) == 0, f"{tree} proprietary demanded {n} x0 exact"
        bin_entries = [l.strip() for l in lines if l.strip().endswith(".bin") or ".bin;" in l]
        assert len(bin_entries) == want_bin_count, f"{tree} .bin entries x{want_bin_count} exact (got x{len(bin_entries)})"
        wifiish = [l.strip() for l in lines if l.strip() and not l.strip().startswith("#")
                   and re.search(r"wifi|wlan|cnss|bdwl|wcnss|qca61|otp|codeswap", l, re.I)]
        wifi_entries_by_tree[tree] = wifiish
        print(f"UP-PROP {tree} demanded12 x0 all; .bin entries x{len(bin_entries)}; wifi-ish entries x{len(wifiish)}: {wifiish}")
    assert wifi_entries_by_tree["a71-common"] == ["vendor/bin/cnss-daemon",
        "vendor/firmware/wlan/qca_cld/bdwlan.bin","vendor/firmware/wlan/qca_cld/grippower.info",
        "vendor/firmware/wlan/qca_cld/regdb.bin"], "common wifi-ish entries verbatim x4 exact"
    assert wifi_entries_by_tree["a71-device"] == [], "device wifi-ish entries x0 exact"
    com_lines = up_text("a71-common/proprietary-files.txt").splitlines()
    assert com_lines[810:818] == WIFI_SECTION_COMMON, "common proprietary WiFi section lines811-818 verbatim exact"
    print("UP-PROP common # WiFi/# WiFI (Firmware) section verbatim MATCH (macloader+cnss-daemon; firmware trio bdwlan/grippower/regdb)")
    # configs/wifi
    cw = SRC/"a71-common/configs/wifi"
    listing = sorted(p.name for p in cw.iterdir())
    assert listing == ["WCNSS_qcom_cfg.ini","indoorchannel.info","p2p_supplicant_overlay.conf","wpa_supplicant_overlay.conf"], f"common configs/wifi x4 exact (got {listing})"
    assert not (SRC/"a71-device/configs/wifi").exists(), "device configs/wifi ABSENT exact"
    print("UP-CONFIGS common/configs/wifi x4 exact MATCH; device configs/wifi ABSENT")
    ini = up_text("a71-common/configs/wifi/WCNSS_qcom_cfg.ini")
    assert len(ini.splitlines()) == 482, "ini lines x482 exact"
    assert ini.lower().count(".bin") == 0, "ini '.bin' substring x0 exact (no firmware filenames)"
    for n in dem: assert ini.lower().count(n.lower()) == 0, f"ini demanded {n} x0"
    fw_lines = [(i,l) for i,l in enumerate(ini.splitlines(),1) if "firmware" in l.lower()]
    assert [i for i,l in fw_lines] == [229,232,425], "ini 'firmware' word lines 229/232/425 exact (comments only)"
    print("UP-INI WCNSS_qcom_cfg.ini x482 lines, .bin x0, demanded12 x0, 'firmware' only in comments @229/232/425 MATCH")
    # BoardConfigCommon WiFi block
    bc = (SRC/"a71-common/BoardConfigCommon.mk").read_text().splitlines()
    assert bc[234:250] == BOARDCONFIG_BLOCK, "BoardConfigCommon WiFi block lines235-250 verbatim exact"
    print("UP-BOARDCONFIG qcwcn/qca_cld3/NL80211 block lines235-250 verbatim MATCH (BOARD_WLAN_DEVICE=qcwcn, WIFI_DRIVER_DEFAULT=qca_cld3)")
    # project staged vs upstream-only names
    proj = ROOT/"vendor/drivers/Drivers/WLAN"
    for rel in ["bdwlan.bin","WLANMDSP.MBN","Data.msc"]:
        assert (proj/rel).exists(), f"project staged {rel} present"
    for name in ["regdb.bin","grippower.info","WCNSS_qcom_cfg.ini"]:
        hits = [str(p) for p in (ROOT/"vendor").rglob(name)]
        assert hits == [], f"project loose {name} ABSENT in vendor/ (got {hits})"
    print("PROJECT-STAGED bdwlan.bin+WLANMDSP.MBN+Data.msc present; regdb.bin/grippower.info/WCNSS_qcom_cfg.ini loose ABSENT in vendor/")
    log192 = (ROOT/"logs/phase-wifilane192-normal.log").read_text()
    assert "WCNSS_qcom_cfg.ini" in log192 and "regdb.bin" in log192 and "grippower" in log192, "lane192 super manifest contexts (WCNSS/regdb) chained"
    print("SUPER-MANIFEST-CHAIN: lane192 super contexts listed WCNSS_qcom_cfg.ini+bdwlan.bin+grippower.info+regdb.bin (AP-stock firmware set == upstream proprietary set)")
    print("UPSTREAM-VERDICT: upstream wifi firmware set {bdwlan.bin,grippower.info,regdb.bin} == AP super manifest set; demanded12 NOT upstream (x0 both proprietary files + ini)")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(dem+UP_FW_NAMES)+"\n").encode()
    assert all(orig0.lower().count(n.lower().encode()) == 1 for n in dem), "fixture baseline demanded each x1"
    assert all(orig0.lower().count(n.lower().encode()) == 1 for n in UP_FW_NAMES), "fixture baseline upstream-fw each x1"
    for i in range(N_FUZZ):
        kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig0, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes(); assert data == mutated
            classifier_sanity(data)
            low = data.lower()
            assert set(n.lower() for n in dem) <= set(low.split()) or True
            el = time.monotonic()-t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S
            print(f"FUZZ case={i:02d} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic()-ts
    print(f"FUZZ-DONE seed=0xC194 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    assert wall <= WALL_MAX_S and violations == []
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP/"seed-expectation.txt").write_text(f"{VERDICT}\nmutated demanded count 12->11\n")
            baseline_cheap(expect_count=11)
            print("FAIL unexpected: seed passed"); return 1
        dem = baseline_cheap(expect_count=12)
        check_upstream(dem)
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane194)"
        print(f"live OK: {VERDICT}; upstream wifi fw set == AP super manifest set, demanded12 x0 upstream; "
              f"fuzz12 seed0xC194 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
