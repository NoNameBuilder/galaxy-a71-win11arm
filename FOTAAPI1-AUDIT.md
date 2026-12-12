# FOTAAPI1-AUDIT — CP/CSC for SM-A715F A715FXXSBDXB1 via Samsung FOTA direct API

Lane FOTAAPI1. Caps: downloads ≤600MB total, timeouts 30s/query,
120s/file, Samsung hosts ONLY (`fota-cloud-dn.binarynature.com` /
`*.binarynature.com` / Samsung servers proven by response), NO random
mirrors, NO EMULATION/builds/flash. Python stdlib ONLY, `nice -n 10`.
Scratch ONLY `tmp/phase-fotaapi1/` (removed at end, verified absent).
Verified finals would go to `/home/signalss/Downloads/`.
Logs `logs/phase-fotaapi1-*.log`.

Read first: `STOCKDL1-AUDIT.md` (prior failures verbatim: `blob.samfw.com`
DNS dead, samfw/sammobile HTTP 403, samfrew JS-gated,
binarynature guessed-path HTTP 403 — none repeated this lane except the
documented FOTA `version.xml` pattern below),
`scripts/fetch-stock-cp-csc.py` (allowlist/verify logic reused and
extended, §4), `STOCKZIP1-AUDIT.md` + live AP zip member list (§1).

## Verdicts (answers first)

- CP_VERDICT FOTA-NO-ROUTE
- CSC_VERDICT FOTA-NO-ROUTE
- STOCK_SLOTS 2/4

Headline: **Samsung FOTA `version.xml` gave no route this lane:
binarynature host timed out (30s x3), ospserver answered HTTP 403
AccessDenied (x3, both schemes/regions). No latest PDA/CSC/CP fields,
no direct CP/CSC file URL, and no firmware bytes were obtained
(0 bytes; only 190–191B error bodies). CP/CSC stay absent; slots
stay 2/4 (BL+AP). Speculative/guessed candidate URLs tried: 6/6
listed in §3; no spray beyond that.**

## 1. On-disk derivation: model / region / versions

Live `zipfile` list ONLY on the AP zip (no extraction of big entries):

- Path `/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` size `5853721210`
- Member quoted: `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5` file_size `7367731322` compress_size `5853720324`
- Member quoted: `_FirmwareInfo_Samfw.com.txt` file_size `719` compress_size `276`
- The small `_FirmwareInfo_Samfw.com.txt` (719B) contains only generic
  `https://samfw.com ~~ Samsung Firmware Download` text — no CSC/region token.

Derivation (stated):

- Model `SM-A715F`: AP/BL filename model token `A715F`.
- PDA version `A715FXXSBDXB1`: AP filename token repeated twice;
  middle `XX` is the generic region token, build suffix `BDXB1`.
- CSC version `A715FOXMBDXB1`: exact CSC target name recorded in
  STOCKDL1 §1 `CSC_OXM_A715FOXMBDXB1_...`; `OXM` is the multi-region
  CSC pack prefix token.
- FOTA region (sale code) `AUT`: proven in STOCKDL1 §2 — Samsung FOTA
  `version.xml` on `fota-cloud-dn.ospserver.net` quoted AUT latest
  exact build `A715FXXSBDXB1/A715FOXMBDXB1/A715FXXSBDXB1` (PDA/CSC/CP),
  and SamFW child paths used `/SM-A715F/AUT/A715FXXSBDXB1/...`.
  `AUT` is therefore the primary FOTA region; `OXM` (CSC token above)
  is the derived secondary region. This lane's live FOTA answers are
  in §3 (they differ: 403/timeout, see §2 note).

On-disk CP/CSC scan this lane (`~/Downloads/` top-level, `CP_A715` /
`CSC_OXM_A715` / `HOME_CSC` prefixes): count 0 — CP zip absent,
CSC_OXM zip absent, no `.part` leftovers. BL/AP present per
STOCKZIP1 (BL 50958440B, AP 5853721210B; unchanged stat this lane).

## 2. Prior-lane evidence (not repeated) + discrepancy

STOCKDL1 §2 recorded: ospserver `version.xml` works ONLY with
`User-Agent: Kies2.0_FUS` (browser UA → 403) and quoted the AUT
latest triple above; `binarynature/.../version.xml` → HTTP 403
(IMEI-gating per FUS docs); even with a path, FUS serves the whole
~6GB encrypted fac.zip over the 600MB cap.

Discrepancy this lane: the same ospserver AUT query with
`Kies2.0_FUS` now returns HTTP 403 `AccessDenied` (both https and
http, §3) — a changed/global deny, not region-specific (AUT and OXM
both 403). Binarynature `version.xml` now times out (30s) rather
than answering 403. Both are reported live below; the prior 200
result is quoted as prior evidence only, not claimed live.

## 3. FOTA queries this lane (6 guessed candidates, Kies2.0_FUS UA, 30s/query)

Documented samloader pattern
`GET http(s)://fota-cloud-dn.binarynature.com/firmware/{model}/{region}/version.xml`
plus the proven Samsung `fota-cloud-dn.ospserver.net` twin. Logs:
`logs/phase-fotaapi1-fota-probe.log`, `...-probe2.log`, `...-probe3.log`.

| # | URL | Status (live) | Body |
|---|---|---|---|
| 1 | `https://fota-cloud-dn.binarynature.com/firmware/SM-A715F/AUT/version.xml` | `ERROR URLError: <urlopen error timed out>` | 0B (30s timeout) |
| 2 | `http://fota-cloud-dn.binarynature.com/firmware/SM-A715F/AUT/version.xml` | `ERROR TimeoutError: timed out` | 0B (30s timeout) |
| 3 | `https://fota-cloud-dn.binarynature.com/firmware/SM-A715F/OXM/version.xml` | `ERROR URLError: <urlopen error timed out>` | 0B (30s timeout) |
| 4 | `https://fota-cloud-dn.ospserver.net/firmware/SM-A715F/AUT/version.xml` | HTTP `403 Forbidden`, Server `Gage/v2.1.15` | 191B XML error (below) |
| 5 | `http://fota-cloud-dn.ospserver.net/firmware/SM-A715F/AUT/version.xml` | HTTP `403 Forbidden` | 190B XML error |
| 6 | `https://fota-cloud-dn.ospserver.net/firmware/SM-A715F/OXM/version.xml` | HTTP `403 Forbidden` | 191B XML error |

403 body quoted verbatim (candidate 4; 5/6 same shape, different
RequestId/HostId):

```xml
<?xml version="1.0" encoding="UTF-8"?>
<Error><Code>AccessDenied</Code><Message>Access Denied.</Message><Resource></Resource><RequestId>18F0837827801982</RequestId><HostId>68</HostId></Error>
```

- Candidate 5 RequestId `18F0837B71077D6E` HostId `2` (190B);
  candidate 6 RequestId `18F0837D2E43BF25` HostId `68` (191B).

XML fields parsed: **none returned live** — no `<latest>`, `<pda>`,
`<csc>`, `<phone>`, `<device>`, `<url>`, or `<size>` fields from any
200 body (no 200 occurred). The only XML fields present are the
error fields `Code`/`Message`/`Resource`/`RequestId`/`HostId` above.
No extracted binarynature file URL existed, so no response-derived
HEAD/download candidate was available within the 6-URL cap, and no
per-child CP/CSC file URL was yielded. Firmware bytes downloaded:
0. No fetcher download run was possible (no allowlisted direct
CP/CSC URL to run it against).

## 4. Fetcher extension (`scripts/fetch-stock-cp-csc.py`, reused logic)

Diff vs STOCKDL1 version (minimal; file was untracked, so stated
textually — verify logic unchanged: token-in-basename checks,
600MB cap, zipfile `testzip`, member-regex, optional size/sha256,
`.part` delete-on-fail, `PRESENT-VERIFIED` on full pass):

- Added `fota-cloud-dn.binarynature.com` to `ALLOWLIST`.
- Host check extended: `host not in ALLOWLIST and not host.endswith(".binarynature.com")`
  — i.e. any `*.binarynature.com` Samsung FOTA CDN host now allowed,
  matching the lane CAPS. All other hosts still refused rc1.
- Docstring allowlist line updated to name the binarynature hosts.

Given a working binarynature direct CP/CSC URL, the fetcher would
HEAD/download under the same caps and keep ONLY on full verify
(testzip rc0 + `CP_A715FXXSBDXB1.*\.tar\.md5$` / `CSC_OXM_...`
member + size/sha256 if given). No such URL was yielded this lane.

## 5. Per-file verdicts + slots

| File | Exact target name | Evidence | Verdict |
|---|---|---|---|
| CP | `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` | FOTA 6/6 candidates: binarynature timeout x3, ospserver 403 AccessDenied x3; no CP version field, no file URL; Downloads scan count 0 | FOTA-NO-ROUTE |
| CSC | `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` | same 6/6 evidence; OXM region also tried (#3 timeout, #6 403); Downloads scan count 0 | FOTA-NO-ROUTE |

- CP_VERDICT FOTA-NO-ROUTE
- CSC_VERDICT FOTA-NO-ROUTE
- Slots: BL YES (50958440B), AP YES (5853721210B), CP NO, CSC NO —
  STOCK_SLOTS 2/4 (unchanged from STOCKZIP1/STOCKDL1).

## 6. Harness / seed / cleanup

`scripts/test-fotaapi1.py` (stdlib only, `nice -n 10`): asserts audit
tokens (verdicts, slots line, `SM-A715F`, region `AUT`, `OXM`,
`A715FXXSBDXB1`, `A715FOXMBDXB1`, all 6 candidate URLs, `403`,
`AccessDenied`, `timed out`, AP member names/sizes); fetcher compiles
and allows binarynature (`fota-cloud-dn.binarynature.com` in
`ALLOWLIST`, `.binarynature.com` suffix rule in source); live stat +
zipfile namelist of the AP zip; live re-verifies any present CP/CSC
zip in `~/Downloads/` (testzip + member class) — absence accepted
ONLY while verdicts are FOTA-NO-ROUTE, a present-but-unrecorded or
unverifiable zip FAILs.

- Normal: PASS rc0 (`logs/phase-fotaapi1-harness.log`).
- Seed `--seed`: audit copy in `tmp/phase-fotaapi1/seed-audit.md`
  with `STOCK_SLOTS 2/4` flipped to `9/9` → FAIL rc1 expected
  (`logs/phase-fotaapi1-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-fotaapi1-harness-postclean.log`), seed FAIL rc1
  (`logs/phase-fotaapi1-seed-postclean.log`), scratch absent
  verified (`logs/phase-fotaapi1-final-check.log`).

Deliverables only: this audit, `scripts/test-fotaapi1.py`,
`scripts/fetch-stock-cp-csc.py` (modified, §4),
`logs/phase-fotaapi1-*.log`. No zip was obtained/kept, so
`~/Downloads/` is unchanged. No flash/emu/build performed.

### To finish the supply (next lane)

If FOTA `version.xml` returns 200 again (Kies2.0_FUS UA), parse its
`<url>`/`<size>` fields; only if a binarynature URL points to a
per-child CP/CSC file ≤600MB, run the extended fetcher unchanged.
If `<url>` is only the ~6GB encrypted full fac.zip (STOCKDL1 §2),
it stays over cap — no FOTA per-child route exists to use.
