#!/usr/bin/env python3
"""DATAMSC1 harness: staged Data.msc binary census (stdlib only)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "DATAMSC1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-datamsc1"
REL = "vendor/drivers/Drivers/WLAN/Data.msc"
SIZE = 648168
SHA = "cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b"
MAGIC16 = "56 45 52 53 49 4f 4e 3a 38 34 31 31 32 32 37 33"
# ponytail: counts/rescan pinned to live file; rerun census if staged file changes.
TOKENS = ["wlan", "WLAN", "wlanmdsp", "bdwlan", "calibration", "otp", "nv", "regdb", "modem"]
EXACT = {"wlan": 1113, "WLAN": 288, "wlanmdsp": 0, "bdwlan": 0, "calibration": 11,
         "otp": 3, "nv": 357, "regdb": 0, "modem": 5}
CI = {"wlan": 1435, "WLAN": 1435, "wlanmdsp": 0, "bdwlan": 0, "calibration": 21,
      "otp": 24, "nv": 455, "regdb": 20, "modem": 32}
FIRST20 = [
 (0, "VERSION:841122739"),
 (19, "5,IIII,COEX_MWS_ANT_DIVERSITY: chnmsk completed Rx:0x%x, Tx:0x%x, Cal:%d, ReqId:%d "),
 (103, "4,,COEX_MWS_ANT_DIVERSITY: CHMMGR_TX_CHM_CHANGED "),
 (153, "3,,COEX_MWS_ANT_DIVERSITY: CHMMGR_HW_MODE_CHANGE_PRE_NOTIFY "),
 (214, "2,II,COEX_MWS_ANT_DIVERSITY: [Warr] chnmsk completed but ReqId:%d not matched with RespId:%d "),
 (308, "1,IIIIII,COEX_MWS_ANT_DIVERSITY: Chainmask Req:Rx:0x%x, Tx:0x%x, RxNSS:0x%x, SMPS_Diff:%d, ReqId:%d, Cal:%d "),
 (417, "6,III,%x %x %x "),
 (433, "6,III,%x %x %x "),
 (449, "18,III,WLAN_BWA_UPDATE_VDEV_BW: phy_mode=%d, opmode=%d, Requested operating voltage corner=0x%x "),
 (546, "17,II,Static LP voltage corner = %d for phymode %d = %d "),
 (603, "16,II,WLAN_BWA_GET_VDEV_BW: vdev_id=%d, vdev_bw=%d [>=BW_CNT returned] "),
 (675, "15,IIII,WLAN_BWA_GET_VDEV_BW: vdev_id=%d, vdev_bw=%d, ACTIVE=%d, PAUSED=%d "),
 (751, "14,II,Static operating voltage corner = %d for phymode = %d "),
 (812, "13,II,WLAN_BWA_SET_PMAC_BW: mac_id=%d, pmac_bw=%d "),
 (863, "12,II,WLAN_BWA_SET_PMAC_BW: mac_id=%d, pmac_bw=%d [!WAL_EOK returned] "),
 (934, "11,II,WLAN_BWA_UPDATE_PMAC_BW: mac_id=%d, final_bw=%d "),
 (989, "10,II,WLAN_BWA_UPDATE_VDEV_BW: vdev_id=%d, pmac_id=%d "),
 (1044, "9,I,WLAN_BWA_VDEV_FREE: vdev_id=%d "),
 (1080, "8,I,WLAN_BWA_VDEV_INIT: vdev_id=%d "),
 (1116, "7,II,WLAN_BWA_VDEV_EVT: vdev_id=%d, event=%d "),
]

def runs(b, minlen):
    out, s = [], None
    for i, c in enumerate(b):
        if 32 <= c <= 126:
            if s is None:
                s = i
        elif s is not None:
            if i - s >= minlen:
                out.append((s, b[s:i].decode("ascii")))
            s = None
    if s is not None and len(b) - s >= minlen:
        out.append((s, b[s:].decode("ascii")))
    return out

def check_live():
    p = ROOT / REL
    assert p.exists(), "staged Data.msc present"
    b = p.read_bytes()
    assert len(b) == SIZE, f"size {len(b)} != {SIZE}"
    assert hashlib.sha256(b).hexdigest() == SHA, "sha mismatch vs WIFI18STAGE1 row5"
    assert b[:16].hex(" ") == MAGIC16, "magic16 mismatch"
    assert b[:16].decode("ascii") == "VERSION:841122739"[:16], "header ascii"
    r4, r6 = runs(b, 4), runs(b, 6)
    assert len(r4) == 10143 and sum(len(s) for _, s in r4) == 635344, "runs>=4 count/bytes"
    assert len(r6) == 10139, "runs>=6 count"
    assert r6[:20] == FIRST20, "first20 runs>=6"
    assert b.count(b"\n") == 11200 and b.count(0) == 0, "LF x11200, NUL x0"
    low = b.lower()
    for t in TOKENS:
        assert b.count(t.encode()) == EXACT[t], f"exact {t}={b.count(t.encode())} want {EXACT[t]}"
        assert low.count(t.lower().encode()) == CI[t], f"ci {t}={low.count(t.lower().encode())} want {CI[t]}"
    print(f"live OK: {REL} size={SIZE} sha MATCH WIFI18 row5; magic16={MAGIC16}; "
          f"runs>=4 x10143 (635344 B, 98.02%); runs>=6 x10139; LF x11200; "
          f"tokens exact/CI wlan 1113/1435 WLAN 288/1435 wlanmdsp 0/0 bdwlan 0/0 "
          f"calibration 11/21 otp 3/24 nv 357/455 regdb 0/20 modem 5/32")

AUDIT_TOKENS = [
 "DATAMSC-ROLE-EVIDENCED", SHA, MAGIC16, "VERSION:841122739", REL, "648168",
 "bdwlanFiles      = 13", "data.msc", "DIRID13", "runs>=4",
 "x10143", "635344", "98.02%", "x10139", "x11200",
 "wlanmdsp` exact x0 / CI x0", "bdwlan` exact x0 / CI x0",
 "calibration` exact x11 / CI x21", "otp` exact x3 / CI x24",
 "nv` exact x357 / CI x455", "regdb` exact x0 / CI x20",
 "modem` exact x5 / CI x32", "wlan` exact x1113 / CI x1435",
 "WLAN` exact x288 / CI x1435",
 "0x1c8", "0x7781", "0x52b26", "0x22933", "0x6a7dc",
 "COEX_MWS_ANT_DIVERSITY: chnmsk completed", "InvalidateCalDataOTP",
 "DBSMGR: start calibration", "REGDB set current country",
]

def check_audit(path):
    t = path.read_text(errors="replace")
    for tok in AUDIT_TOKENS:
        assert tok in t, f"audit token missing: {tok!r}"

def main():
    seed = "--seed" in sys.argv
    try:
        check_live()
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            copy = TMP / "DATAMSC1-AUDIT-seed.md"
            copy.write_text(AUDIT.read_text(errors="replace").replace(
                "DATAMSC-ROLE-EVIDENCED", "DATAMSC-ZZZZZZZ-EVIDENCED"))
            check_audit(copy)  # must FAIL
            print("FAIL unexpected: seed passed")
            return 1
        assert not TMP.exists(), "scratch absent pre-PASS"
        check_audit(AUDIT)
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
