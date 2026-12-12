# DATAMSC1 audit — staged Data.msc binary census (phase-datamsc1)

Lane DATAMSC1. Read-only census of staged `Data.msc`, Python stdlib
strings only, `nice -n 10`, ≤30s. No builds, no device, no network, no
QEMU, no disassemblers. Scratch only `tmp/phase-datamsc1/` (seed copy,
removed, verified absent).
Evidence read first: `WIFI18STAGE1-AUDIT.md` row 5 (staged path/sha/size,
DIRID13 dest), `WIFI6INF1-AUDIT.md` §2-§3 (`bdwlanFiles      = 13`,
`data.msc` entry, `%13%` dest), `WIFI2-AUDIT.md` §1 (staged WLAN inventory).
Harness: `scripts/test-datamsc1.py`. Logs: `logs/phase-datamsc1-*.log`.

Counting basis: raw bytes of live staged file. Printable run = maximal
contiguous bytes 0x20-0x7e; a run counts at threshold >=4B (or >=6B
where stated). Token counts = Python `bytes.count` (non-overlapping
substring) exact-case, and case-insensitive (lowercased needle in
lowercased bytes). Offsets decimal, hex in parentheses.

## Verdict (answer first)

**DATAMSC-ROLE-EVIDENCED** — `Data.msc` is ASCII text, not an opaque
binary blob and not evidenced calibration data: `VERSION:841122739`
header, then 11200 LF-terminated numbered WLAN debug-format lines
(`%d`/`%x`/`%u` placeholders). Calibration/OTP/REGDB/modem words occur
only inside those log-format strings. Live sha256/size MATCH
WIFI18STAGE1 row 5 exactly (mismatch: none).

Role context from cited audits only: INF name `data.msc` (case-only gap
vs on-disk `Data.msc`) installs via DIRID13 — `bdwlanFiles      = 13`
(qcwlan7150.inf :137, WIFI6INF1 §2-§3), CopyFiles entry `data.msc` :150,
`%13%` = `Windows\System32\drivers` (WIFI18STAGE1 row 5).

## 1. Identity, magic, density class

| Field | Live actual | Cited (WIFI18STAGE1 row 5 / WIFI6INF1 §3) |
|---|---|---|
| Path (`vendor/drivers/Drivers/WLAN/Data.msc`) | present, 648168 B | 648168 B, MATCH |
| sha256 | `cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b` | same, MATCH |
| Magic first 16B hex | `56 45 52 53 49 4f 4e 3a 38 34 31 31 32 32 37 33` | — (new) |
| Magic first 16B ASCII | `VERSION:84112273` (first line `VERSION:841122739`, 17 chars, then LF LF) | — (new) |

Density (method above):

- runs>=4B: x10143 runs, 635344 B in runs = 98.02% of 648168 B.
- runs>=6B: x10139 runs, 635328 B.
- LF x11200 (line separators, outside runs>=4B bytes); TAB x276;
  NUL x0. Printable incl TAB/CR/LF: 648162 B. Only 6 bytes outside
  printable/TAB/LF: 2x `e2 80 8b` sequences @44457, @542832 (inside
  otherwise-ASCII lines).
- Class: **text** (ASCII-dominant, line-oriented; runs>=4B cover
  98.02%, remainder is overwhelmingly LF/TAB separators). Not binary,
  not mixed in any material proportion.

## 2. ASCII token census (actuals)

Counts: `wlan` exact x1113 / CI x1435; `WLAN` exact x288 / CI x1435;
`wlanmdsp` exact x0 / CI x0; `bdwlan` exact x0 / CI x0;
`calibration` exact x11 / CI x21; `otp` exact x3 / CI x24;
`nv` exact x357 / CI x455; `regdb` exact x0 / CI x20;
`modem` exact x5 / CI x32.

CI `wlan`/`WLAN` are the same lowercased count (1435 = 1113 `wlan` +
288 `WLAN` + 34 `Wlan`, the only case variants present). CI `regdb` x20 is entirely
uppercase `REGDB` x20 (exact lowercase x0). CI `nv` x455 is substring
noise inside words (word-boundary `nv` x0 CI, rescan-checked); it is
not NV-item evidence. No `wlanmdsp`/`bdwlan` token at either case.

Quoted hits (8 of <=15 allowed; offset = token start, line quoted):

| Token (CI unless exact noted) | Offset | Quoted line (verbatim) |
|---|---|---|
| `WLAN` exact | 456 (0x1c8) | `18,III,WLAN_BWA_UPDATE_VDEV_BW: phy_mode=%d, opmode=%d, Requested operating voltage corner=0x%x ` |
| `calibration` exact | 30593 (0x7781) | `377,II,DBSMGR: start calibration, cur_hw_mode = %d, home_chan_mhz=0x%x ` |
| `Calibration` (in CI calibration) | 30667 (0x77cb) | `376,II,DBSMGR Loopback Calibration Fake HW mode change complete: cur_hw_mode = %d, Loopback_Calibration_Dur = %d ` |
| `otp` CI (in `...CalDataOTP`) | 338726 (0x52b26) | `4235,II,InvalidateCalDataOTP Input: phy Id %d  section Id %d ` |
| `OTP` exact | 339834 (0x52f7a) | `4216,II,Write to OTP offset %d numbytes %d ` |
| `nv` CI (in `invalid`; noise example) | 16853 (0x41d5) | `208,I,OFLD status hdlr invalid eth type,l2 present:%x ` |
| `REGDB` exact (CI regdb) | 141619 (0x22933) | `1726,II,REGDB set current country command pdev_id=%d cc=%x ` |
| `modem` exact | 436188 (0x6a7dc) | `5613,,COEX_MWS_OTHER: modem qdi obj rec ` |

All hits are inside numbered debug-format lines, none in a binary
header/structure (only header present is the `VERSION:` text line).

## 3. First 20 printable runs >=6 chars (format/header evidence)

`offset dec (hex) len 'run'` — runs quoted verbatim (trailing space
before LF retained inside quotes):

- 0 (0x0) len17 `'VERSION:841122739'`
- 19 (0x13) len83 `'5,IIII,COEX_MWS_ANT_DIVERSITY: chnmsk completed Rx:0x%x, Tx:0x%x, Cal:%d, ReqId:%d '`
- 103 (0x67) len49 `'4,,COEX_MWS_ANT_DIVERSITY: CHMMGR_TX_CHM_CHANGED '`
- 153 (0x99) len60 `'3,,COEX_MWS_ANT_DIVERSITY: CHMMGR_HW_MODE_CHANGE_PRE_NOTIFY '`
- 214 (0xd6) len93 `'2,II,COEX_MWS_ANT_DIVERSITY: [Warr] chnmsk completed but ReqId:%d not matched with RespId:%d '`
- 308 (0x134) len108 `'1,IIIIII,COEX_MWS_ANT_DIVERSITY: Chainmask Req:Rx:0x%x, Tx:0x%x, RxNSS:0x%x, SMPS_Diff:%d, ReqId:%d, Cal:%d '`
- 417 (0x1a1) len15 `'6,III,%x %x %x '`
- 433 (0x1b1) len15 `'6,III,%x %x %x '`
- 449 (0x1c1) len96 `'18,III,WLAN_BWA_UPDATE_VDEV_BW: phy_mode=%d, opmode=%d, Requested operating voltage corner=0x%x '`
- 546 (0x222) len56 `'17,II,Static LP voltage corner = %d for phymode %d = %d '`
- 603 (0x25b) len71 `'16,II,WLAN_BWA_GET_VDEV_BW: vdev_id=%d, vdev_bw=%d [>=BW_CNT returned] '`
- 675 (0x2a3) len75 `'15,IIII,WLAN_BWA_GET_VDEV_BW: vdev_id=%d, vdev_bw=%d, ACTIVE=%d, PAUSED=%d '`
- 751 (0x2ef) len60 `'14,II,Static operating voltage corner = %d for phymode = %d '`
- 812 (0x32c) len50 `'13,II,WLAN_BWA_SET_PMAC_BW: mac_id=%d, pmac_bw=%d '`
- 863 (0x35f) len70 `'12,II,WLAN_BWA_SET_PMAC_BW: mac_id=%d, pmac_bw=%d [!WAL_EOK returned] '`
- 934 (0x3a6) len54 `'11,II,WLAN_BWA_UPDATE_PMAC_BW: mac_id=%d, final_bw=%d '`
- 989 (0x3dd) len54 `'10,II,WLAN_BWA_UPDATE_VDEV_BW: vdev_id=%d, pmac_id=%d '`
- 1044 (0x414) len35 `'9,I,WLAN_BWA_VDEV_FREE: vdev_id=%d '`
- 1080 (0x438) len35 `'8,I,WLAN_BWA_VDEV_INIT: vdev_id=%d '`
- 1116 (0x45c) len45 `'7,II,WLAN_BWA_VDEV_EVT: vdev_id=%d, event=%d '`

Pattern: `<id>,<level-ish field>,<format string with % placeholders> `
per LF line, max line 306 chars. That is a WLAN firmware message/debug
string table in text form. Whether the WLAN firmware/driver parses it
as calibration-adjacent data at runtime is not evidenced by content
alone (no calibration-blob header, no `bdwlan`/`wlanmdsp` token);
loader/dest semantics rest on WIFI6INF1/WIFI18STAGE1 citations above.

## 4. Harness

`scripts/test-datamsc1.py` (stdlib only, `nice -n 10`, <=30s/run):
live size/sha pin vs WIFI18STAGE1 row 5; magic16 exact; runs>=4
x10143 / 635344 B / 98.02%, runs>=6 x10139, first20 runs exact;
LF x11200 / NUL x0; token exact+CI counts for all 9 requested tokens
(actuals in §2); this audit's tokens (verdict, sha, magic, counts,
quoted-hit offsets/strings).
`--seed` copies this audit into `tmp/phase-datamsc1/`, flips
`DATAMSC-ROLE-EVIDENCED` -> `DATAMSC-ZZZZZZZ-EVIDENCED` in the copy ->
token check must FAIL rc1 (expected). Scratch removed on exit in all
modes; normal mode asserts scratch absent. Logs:
`logs/phase-datamsc1-census.log` (exploratory census, read-only),
`logs/phase-datamsc1-harness.log` (PASS rc0),
`logs/phase-datamsc1-seed.log` (FAIL rc1, expected),
`logs/phase-datamsc1-harness-postcleanup.log` (PASS rc0 after cleanup,
scratch absent).
