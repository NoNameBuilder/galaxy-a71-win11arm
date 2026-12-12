# DATAMSCFMT1 audit — Data.msc text line-format census (phase-datamscfmt1)

Lane DATAMSCFMT1. Read-only, Python stdlib text parse only, `nice -n 10`,
≤30s. No builds, no device, no network, no QEMU. Scratch only
`tmp/phase-datamscfmt1/` (seed copy, removed, verified absent).
Read first: `DATAMSC1-AUDIT.md` (staged path/sha/size, first runs,
wlan CI x1435, calibration CI x21, otp CI x24).
Harness: `scripts/test-datamscfmt1.py`. Logs: `logs/phase-datamscfmt1-*.log`.

Method (regex-free, stdlib prefix): read live bytes, `split(b'\n')`.
File ends LF, so split yields 11201 parts; last part is empty artifact
after final LF, not a line. LF-terminated lines = all but last part =
11200 lines (1-indexed). Class per line, in order: starts with
`VERSION` (`startswith(b'VERSION')`), else first byte digit
(`line[:1].isdigit()` on bytes), else `other`. Quoted lines verbatim
(trailing space retained); lengths in bytes (= chars for quoted lines,
all ASCII). Cap 200 chars/line where stated; no first-6 or trailing
line reaches cap.

## Verdict (answer first)

**DATAMSCFMT-FORMAT-NAMED** — staged `Data.msc` is LF line text:
1 `VERSION:` header line, 1 blank line, then numbered WLAN
debug-format lines (`<digit-id>,<level>,<format...>`), plus 1338
`other` lines (mostly single-space separators). Live sha MATCH
DATAMSC1 (mismatch: none). No gaps for line-level format.

## 1. Identity, line split

| Field | Live actual |
|---|---|
| Path | `vendor/drivers/Drivers/WLAN/Data.msc` present, 648168 B |
| sha256 | `cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b` MATCH DATAMSC1 |
| LF count | x11200 |
| Split parts (`split(b'\n')`) | 11201 (last part empty artifact) |
| LF-terminated lines | 11200 |

## 2. First 6 lines (verbatim, cap 200; all ≤93 chars, none capped)

| Line# | Len | Quoted line |
|---|---|---|
| 1 | 17 | `VERSION:841122739` |
| 2 | 0 | `` (empty line) |
| 3 | 83 | `5,IIII,COEX_MWS_ANT_DIVERSITY: chnmsk completed Rx:0x%x, Tx:0x%x, Cal:%d, ReqId:%d ` |
| 4 | 49 | `4,,COEX_MWS_ANT_DIVERSITY: CHMMGR_TX_CHM_CHANGED ` |
| 5 | 60 | `3,,COEX_MWS_ANT_DIVERSITY: CHMMGR_HW_MODE_CHANGE_PRE_NOTIFY ` |
| 6 | 93 | `2,II,COEX_MWS_ANT_DIVERSITY: [Warr] chnmsk completed but ReqId:%d not matched with RespId:%d ` |

## 3. Line-pattern classes (11200 LF-terminated lines)

| Class (prefix method above) | Count |
|---|---|
| `VERSION` | 1 (line 1 only) |
| digit-start | 9861 |
| other | 1338 |
| total | 11200 |

`other` subdivision (1338): empty 12, space-start 1320, non-space
text 6 (lines 8645 `RegDomain: ...`, 10079 `rc = RECIPE_FAILURE!`,
10082/10085 `Binary search failed ...`, 10422
`dpdRxiq_rdbk_txgain_index: ...`, 10832 `org_rc_mask_null ...`).
Space-start lines are mostly single-space separators (1300 of 1320
are len 1). On raw split-part basis (11201 incl. trailing empty
artifact) other = 1339 / empty = 13; LF-terminated basis above is
the line count.

## 4. Labeled-line census, longest, trailing

- Lines containing `:` : 5208 of 11200 (VERSION 1, digit 5199,
  other 8). Lines without `:` : 5992.
- Longest line: line# 1414, class digit, len 306, byte offset 99485
  (0x1849d). Verbatim (306 chars, >200 cap — quoted full here for
  evidence; harness asserts exact):
  `1217,IIIIII,ROAM_FINAL_BMISS_RECVD  curr_rssi_avg = -%d dBm bcn_rssi_last = -%d dBm roam_scan_state(IDLE 0/ACTIVE_SCAN 1/ACTIVE_ROAM 2) = %d scan_param.mode(5-7)/fina_scan(0-4) = 0x%02x scan_status(bit3)/candidate_found(bit2)/send_beacon_to_host(bit1)/final_bmiss_recvd(bit0) = 0x%02x is_qnull_fbmiss = %d `
- Trailing LF-terminated line: line# 11200, len 54, verbatim
  (cap 200, not capped): `8880,I,TX: WLS -> WLAN, signal to WLAN thread with %x `
- Split artifact after final LF: part #11201 = `` (empty), not a line.

Wifi priority (context, DATAMSC1): numbered digit lines are WLAN
firmware debug-format strings (wlan CI x1435, calibration CI x21,
otp CI x24, all inside those lines per DATAMSC1 §2). Line format
itself carries no binary header beyond line 1 `VERSION:`.

## 5. Harness

`scripts/test-datamscfmt1.py` (stdlib only, `nice -n 10`, ≤30s):
live size/sha pin vs DATAMSC1; LF x11200 / split 11201 / lines 11200;
first-6 lines exact; class counts VERSION x1 / digit x9861 /
other x1338 (+ empty x12 / space x1320 / text x6); colon x5208
(digit x5199, VERSION x1, other x8); longest line#1414 len306
offset99485 exact; trailing line#11200 exact; this audit's tokens
(verdict, sha, counts, quoted lines). `--seed` copies this audit
into `tmp/phase-datamscfmt1/`, flips `DATAMSCFMT-FORMAT-NAMED` ->
`DATAMSCFMT-ZZZZZZZ-NAMED` in the copy -> token check must FAIL rc1
(expected). Scratch removed on exit in all modes; normal mode
asserts scratch absent. Logs: `logs/phase-datamscfmt1-harness.log`
(PASS rc0), `logs/phase-datamscfmt1-seed.log` (FAIL rc1, expected),
`logs/phase-datamscfmt1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
