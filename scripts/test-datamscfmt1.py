#!/usr/bin/env python3
"""DATAMSCFMT1 harness: Data.msc LF line-format census (stdlib only)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "DATAMSCFMT1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-datamscfmt1"
REL = "vendor/drivers/Drivers/WLAN/Data.msc"
SIZE = 648168
SHA = "cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b"
# ponytail: counts pinned to live file; rerun census if staged file changes.
FIRST6 = [
    "VERSION:841122739",
    "",
    "5,IIII,COEX_MWS_ANT_DIVERSITY: chnmsk completed Rx:0x%x, Tx:0x%x, Cal:%d, ReqId:%d ",
    "4,,COEX_MWS_ANT_DIVERSITY: CHMMGR_TX_CHM_CHANGED ",
    "3,,COEX_MWS_ANT_DIVERSITY: CHMMGR_HW_MODE_CHANGE_PRE_NOTIFY ",
    "2,II,COEX_MWS_ANT_DIVERSITY: [Warr] chnmsk completed but ReqId:%d not matched with RespId:%d ",
]
LONGEST = ("1217,IIIIII,ROAM_FINAL_BMISS_RECVD  curr_rssi_avg = -%d dBm bcn_rssi_last = -%d dBm "
           "roam_scan_state(IDLE 0/ACTIVE_SCAN 1/ACTIVE_ROAM 2) = %d scan_param.mode(5-7)/fina_scan(0-4) = 0x%02x "
           "scan_status(bit3)/candidate_found(bit2)/send_beacon_to_host(bit1)/final_bmiss_recvd(bit0) = 0x%02x "
           "is_qnull_fbmiss = %d ")
TRAILING = "8880,I,TX: WLS -> WLAN, signal to WLAN thread with %x "

def cls(line):
    if line.startswith(b"VERSION"):
        return "VERSION"
    if line[:1].isdigit():
        return "digit"
    return "other"

def check_live():
    p = ROOT / REL
    assert p.exists(), "staged Data.msc present"
    b = p.read_bytes()
    assert len(b) == SIZE, f"size {len(b)} != {SIZE}"
    assert hashlib.sha256(b).hexdigest() == SHA, "sha mismatch vs DATAMSC1"
    assert b.count(b"\n") == 11200, "LF x11200"
    assert b.endswith(b"\n"), "ends LF"
    parts = b.split(b"\n")
    assert len(parts) == 11201 and parts[-1] == b"", "split 11201, trailing empty artifact"
    lines = parts[:-1]
    assert len(lines) == 11200, "LF-terminated lines 11200"
    first6 = [l.decode("ascii") for l in lines[:6]]
    assert first6 == FIRST6, f"first6 {first6!r}"
    assert all(len(s) <= 200 for s in FIRST6), "first6 within cap200, none capped"
    counts = {"VERSION": 0, "digit": 0, "other": 0}
    colon_by = {"VERSION": 0, "digit": 0, "other": 0}
    for l in lines:
        c = cls(l)
        counts[c] += 1
        if b":" in l:
            colon_by[c] += 1
    assert counts == {"VERSION": 1, "digit": 9861, "other": 1338}, f"classes {counts}"
    others = [l for l in lines if cls(l) == "other"]
    assert sum(1 for l in others if l == b"") == 12, "other empty x12"
    assert sum(1 for l in others if l.startswith(b" ")) == 1320, "other space-start x1320"
    assert sum(1 for l in others if l and not l.startswith(b" ")) == 6, "other text x6"
    assert sum(1 for l in lines if b":" in l) == 5208, "colon lines x5208"
    assert colon_by == {"VERSION": 1, "digit": 5199, "other": 8}, f"colon by class {colon_by}"
    idx, longest = max(enumerate(lines, 1), key=lambda x: len(x[1]))
    offset = sum(len(l) + 1 for l in lines[:idx - 1])
    assert (idx, len(longest), offset) == (1414, 306, 99485), f"longest {(idx, len(longest), offset)}"
    assert longest.decode("ascii") == LONGEST, "longest line exact"
    assert lines[-1].decode("ascii") == TRAILING and len(lines[-1]) == 54, "trailing line11200 exact"
    print(f"live OK: {REL} size={SIZE} sha MATCH DATAMSC1; LF x11200 split x11201 lines=11200; "
          f"VERSION x1 digit x9861 other x1338 (empty x12 space x1320 text x6); colon x5208 "
          f"(digit x5199 VERSION x1 other x8); longest line1414 len306 offset99485; trailing line11200 len54")

AUDIT_TOKENS = [
    "DATAMSCFMT-FORMAT-NAMED", SHA, REL, "648168", "11200 LF-terminated lines",
    "VERSION:841122739", "COEX_MWS_ANT_DIVERSITY: chnmsk completed",
    "CHMMGR_HW_MODE_CHANGE_PRE_NOTIFY", "9861", "1338", "5208",
    "99485", "0x1849d", "8880,I,TX: WLS -> WLAN", "ROAM_FINAL_BMISS_RECVD",
    "x1435", "x21", "x24",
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
            copy = TMP / "DATAMSCFMT1-AUDIT-seed.md"
            copy.write_text(AUDIT.read_text(errors="replace").replace(
                "DATAMSCFMT-FORMAT-NAMED", "DATAMSCFMT-ZZZZZZZ-NAMED"))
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
