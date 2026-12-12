# STOCKDL1-AUDIT — CP/CSC supply completion for SM-A715F A715FXXSBDXB1

Lane STOCKDL1. Downloads cap 600MB total, per-file timeout ≤120s,
reputable hosts only. NO EMULATION/QEMU, NO builds, NO Odin/heimdall/
flash. Python stdlib only, `nice -n 10`. Scratch only
`tmp/phase-stockdl1/` (seed copy; removed at end, verified absent).
Verified finals would go to `/home/signalss/Downloads/` next to the
existing BL/AP zips. Logs `logs/phase-stockdl1-*.log`.

Read first: `WEBSTOCK2-AUDIT.md` (exact target names below),
`STOCKZIP1-AUDIT.md` (BL/AP ground truth). Live `ls`/`stat`/`sha256sum`
this lane re-confirmed BL/AP on disk (quoted §3).

## Verdicts (answers first)

- CP_VERDICT FETCH-FAILED
- CSC_VERDICT FETCH-FAILED
- STOCK_SLOTS 2/4
- FETCHER scripts/fetch-stock-cp-csc.py

Headline: **CP and CSC_OXM for A715FXXSBDXB1 could not be obtained
from any allowlisted source within caps — both fetcher runs failed
at connect (exact errors §2), partials deleted, nothing kept.**
Stock slots stay **2/4** (BL+AP present since STOCKZIP1; CP/CSC
still missing). The shipped fetcher is ready: given a working
direct URL on an allowlisted host it downloads, verifies
(size/sha256/zipfile/member-class) and keeps the file, or deletes
the partial and reports FETCH-FAILED. **Firmware bytes downloaded
this lane: 0** (page/XML probes only, ~200KB total — far under the
600MB cap).

## 1. Targets (exact names, from WEBSTOCK2 S2/S3)

- CP target: `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
  (SamFW child listing: 39.84 MB; inner member
  `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`).
- CSC target: `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
  (SamFW child listing: 468.9 MB; HOME_CSC_OXM twin 468.83 MB —
  either fills the CSC slot; CSC_OXM was attempted).
- Slot map (WEBSTOCK1/WEBSTOCK2): BL→BL, AP→AP, CP→CP,
  CSC/HOME_CSC→CSC. Was 2/4 (BL+AP); goal 4/4.

## 2. URLs attempted (quoted) + exact errors

Fetcher runs (shipped script, `--timeout 30` ≤120s cap,
`logs/phase-stockdl1-cp-attempt.log`, `...-csc-attempt.log`):

- CP URL: `https://blob.samfw.com/SM-A715F/AUT/A715FXXSBDXB1/CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
  → `rc=1 FETCH-FAILED URLError: <urlopen error timed out>`
- CSC URL: `https://blob.samfw.com/SM-A715F/AUT/A715FXXSBDXB1/CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
  → `rc=1 FETCH-FAILED URLError: <urlopen error timed out>`

Why those URLs are dead here (evidence, `logs/phase-stockdl1-source-probes.log`,
`logs/phase-stockdl1-dns-probe.log`, scratch probe log):

- `blob.samfw.com` (SamFW direct-CDN pattern
  `https://blob.samfw.com/MODEL/CSC/VERSION/FILENAME`, found via
  web search of SamFW download docs): local resolver
  `[Errno -5] No address associated with hostname`; raw DNS query
  to 8.8.8.8 returned **0 answers** — the host currently has no A
  record. HEAD probes timed out (30s each).
- SamFW firmware pages (`https://samfw.com/firmware/SM-A715F/AUT/A715FXXSBDXB1`,
  `.../OMN/...`, `www.` and `http://` variants): **HTTP 403
  Forbidden** to urllib and to webfetch — bot wall; no signed
  download URL obtainable. Search-index snippets (WEBSTOCK2 S3)
  list the child files/sizes but no direct href.
- SamMobile (`https://www.sammobile.com/samsung/galaxy-a71/firmware/SM-A715F/SIO/download/A715FXXSBDXB1/1818679/`):
  **HTTP 403 / RemoteDisconnected** — login wall.
- Samfrew (SamMobile mirror CDN, WEBSTOCK2 S1/S2):
  `https://samfrew.com/files/z4d89aaee95c3/SM-A715F_4_20240304180150_8mip6zo96n_fac.zip`
  returns a JS/Clerk-gated HTML app page (65KB), ignores HTTP
  `Range` (200 HTML), and serves only the ~6GB full fac.zip —
  over the 600MB cap. Its page does list the exact member names
  `CP_A715FXXSBDXB1_CP26043001_...tar.md5` /
  `CSC_OXM_A715FOXMBDXB1_...tar.md5` (proves the files exist in
  that package; not downloadable within caps/rules).
- Samsung FOTA (`fota-cloud-dn.ospserver.net`): `version.xml`
  works ONLY with `User-Agent: Kies2.0_FUS` (browser UA → 403)
  and quotes AUT latest
  `A715FXXSBDXB1/A715FOXMBDXB1/A715FXXSBDXB1` — exact build match
  (§4). But `binarynature/.../version.xml` (path+decrypt key for
  the full firmware) → **403** (Samsung IMEI-gating per current
  FUS tools' docs); and even with a path, FUS serves the whole
  ~6GB encrypted fac.zip — over cap, no per-child-file endpoint.

No non-allowlisted/random host was tried for file bytes.

## 3. On-disk ground truth (live this lane)

- `/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
  size 50958440
- `BL_SHA256 a6d6fa4a569d4ee719e45ec40f76799390bc6a335e53f45a98abcd975ff3ee50`
- `/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`
  size 5853721210
- `AP_SHA256 e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`
- CP zip: **absent** (no `.part` leftovers either — fetcher deletes
  partials; verified by `ls` after runs).
- CSC_OXM zip: **absent** (same).

Stock slot status: **2/4** (BL ✓, AP ✓, CP ✗, CSC ✗) — unchanged
from STOCKZIP1/WEBSTOCK2.

## 4. Fetcher shipped (`scripts/fetch-stock-cp-csc.py`)

Stdlib `urllib` only, `nice -n 10`, no resume. Behaviour:

- Host allowlist (refuses anything else, rc1 `FETCH-FAILED`):
  `blob.samfw.com`, `samfw.com`, `fota-cloud-dn.ospserver.net`,
  `www.sammobile.com`, `sammobile.com`, `samfrew.com`.
- Arg-driven: `--url --out --token --member-regex --expect-size
  --sha256 --max-bytes (default 600MB) --timeout (default 120)`.
- Refuses: non-allowlisted host; token missing from URL basename
  or out basename; `Content-Length` or streamed bytes over
  `--max-bytes`; pre-existing `--out`.
- Downloads to `<out>.part`; on success requires ALL of:
  size == `--expect-size` (if given), sha256 == `--sha256` (if
  given), `zipfile.testzip()` clean, ≥1 member matching
  `--member-regex` (CP: `CP_A715FXXSBDXB1.*\.tar\.md5$` — the
  modem/baseband tar; CSC: `CSC_OXM_A715FOXMBDXB1.*\.tar\.md5$`).
  Then atomic move to `--out`, prints
  `PRESENT-VERIFIED path=... size=... sha256=... members=[...]`.
- Any FAIL: `.part` deleted, `FETCH-FAILED <exact error>`, rc1.
  Nothing is ever kept unverified. (CP+CSC run this lane: two
  `FETCH-FAILED URLError: <urlopen error timed out>`, zero bytes
  kept, exactly per design.)

## 5. Harness / seed / cleanup

`scripts/test-stockdl1.py` (stdlib, `nice -n 10`): asserts audit
tokens (verdicts, `STOCK_SLOTS 2/4`, BL/AP sha256, exact CP/CSC
filenames, quoted URLs, allowlist hosts); live-checks the fetcher
exists and carries the allowlist + 600MB-cap + FETCH-FAILED
tokens; live-re-verifies any present CP/CSC zip in
`/home/signalss/Downloads/` (testzip + sha256 vs audit `CP_SHA256`/
`CSC_SHA256` token) — absence is accepted ONLY while the audit
verdict is FETCH-FAILED; a present-but-unrecorded file FAILs.

- Normal: PASS rc0 (`logs/phase-stockdl1-harness.log`).
- Seed `--seed`: audit copy in `tmp/phase-stockdl1/seed-audit.md`
  with the BL sha256 token flipped → FAIL rc1 expected
  (`logs/phase-stockdl1-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-stockdl1-harness-postclean.log`), seed FAIL rc1
  (`logs/phase-stockdl1-seed-postclean.log`), scratch absent
  verified (`logs/phase-stockdl1-final-check.log`).

Deliverables only: this audit, `scripts/fetch-stock-cp-csc.py`,
`scripts/test-stockdl1.py`, `logs/phase-stockdl1-*.log`. No zip
was kept (none verified), so `~/Downloads/` is unchanged. No
flash/Odin/heimdall operation performed.

### To finish the supply (next lane, no new source needed)

Re-run the fetcher unchanged when a direct allowlisted URL works,
e.g.:

```
python3 scripts/fetch-stock-cp-csc.py --timeout 120 \
  --url 'https://blob.samfw.com/SM-A715F/AUT/A715FXXSBDXB1/CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip' \
  --out '/home/signalss/Downloads/CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip' \
  --token 'CP_A715FXXSBDXB1_CP26043001' \
  --member-regex 'CP_A715FXXSBDXB1.*\.tar\.md5$' --max-bytes 600000000
```

(CP 39.84MB + CSC_OXM 468.9MB ≈ 509MB < 600MB cap; pass
`--max-bytes 150000000` for the CSC run alone if a strict
per-lane budget split is wanted. If SamFW's CDN host returns,
the same child-file URL pattern applies to CSC_OXM/Home_CSC.)
