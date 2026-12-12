# FUZZ29-AUDIT — fresh fuzz of scripts/fetch-stock-cp-csc.py (pre-fix)

Lane FUZZFIX29. Caps: LIGHT only, `nice -n 10`, PYTHON-ONLY, no emulation,
no builds, no real network, no writes outside scratch
`tmp/phase-fuzzfix29/` (removed at end). Logs
`logs/phase-fuzzfix29-fuzz.log` (this pre-fix run),
`logs/phase-fuzzfix29-rerun.log` (post-fix, see FUZZFIX29-AUDIT.md),
`logs/phase-fuzzfix29-baselines.log`.

## Target, sha, contract

- Fetcher `scripts/fetch-stock-cp-csc.py` pre-fix sha256
  `244b13e1d5b9a560a652cc0cf64e58399351eff3a733881ba2842f394daadfcd`
  (identical to FUZZFIX8-AUDIT.md new sha; rechecked live this lane).
- Job context: supply CP `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
  (39.84 MB), CSC `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
  (468.9 MB; HOME_CSC twin 468.83 MB) per STOCKDL1-AUDIT.md/WEBSTOCK2.
  All real routes dead (STOCKDL1: `blob.samfw.com` DNS-dead/timeout,
  samfw/sammobile HTTP 403; FOTAAPI1-AUDIT.md: binarynature timeout x3,
  ospserver 403 AccessDenied x3) — fetcher must fail clean on
  dead/403/timeout, never partial-install.
- Pre-fix code quoted (line numbers pre-fix file): caps docstring L11-12
  `Caps: per-run byte cap (default 600MB total budget), per-file timeout 120s`;
  allowlist L21-23 `ALLOWLIST = ("blob.samfw.com", "samfw.com",
  "fota-cloud-dn.ospserver.net", "www.sammobile.com", "sammobile.com",
  "samfrew.com", "fota-cloud-dn.binarynature.com")`; validation L49-64
  (urlparse/hostname/port try-guard from FUZZFIX8, host allowlist-or-
  `.binarynature.com` suffix, token in URL/out basename, expect>max,
  out-exists — no scheme/userinfo/port-range/token-empty/numeric/regex/
  parent checks); download L70-92 (`urllib.request.urlopen(req,
  timeout=a.timeout)`, `open(part,"wb")`, `Content-Length` int>max
  check only, `r.read(1<<20)` loop with streamed max-bytes cap, generic
  `except Exception` deletes `.part`); verify L94-117 (expect-size,
  sha256 if given, `zipfile.testzip()`, `re.search(a.member_regex,...)`
  unguarded, `os.replace(part, a.out)`).
- Contract quoted (docstring L16-17 + FUZZFIX8 oracle):
  `Any FAIL: partial deleted, FETCH-FAILED printed, rc1.`
  `Success: file moved to --out, PRESENT-VERIFIED line printed, rc0.`
  Oracle rc ∈ {0,1,2} (argparse rc2 accepted, FUZZFIX8), no Traceback,
  no partial/sentinel change on any failure, ≤2s/case (slow class
  harness kill 5s), pre-connect refusals prove 0 stub hits.

## Method (stub, seed)

- Deterministic `random.Random(20261241)` (seed 20261241), 164 cases:
  A URL-lies 74, B server-lies 56, C CLI/fs 34. Per-case harness timeout
  2s (slow class 5s). Subprocess per case: real fetcher CLI +
  scratch `sitecustomize` shim on PYTHONPATH scrubbing `*_proxy` env:
  `http.client.HTTP(S)Connection.connect` is patched to TCP-connect to
  a raw-socket stub server on `127.0.0.1:<ephemeral>` (URL identity
  preserved, so fetcher/redirect logic sees true URLs; no TLS to stub),
  and `OpenerDirector.open` is patched to log-and-block every
  non-http/https scheme with URLError (no file/ftp connection ever).
  Stub server (runner thread) serves per-case scripted status/headers/
  body modes: normal, truncated close, chunked valid/garbage/truncated,
  stall, trickle (1 byte/0.4s), redirects. Valid canned body: small
  stored zip (member `CP_A715FXXSBDXB1_...tar.md5` + README).
  No real DNS by construction: patched connect() only dials 127.0.0.1,
  other schemes blocked before any handler, proxies scrubbed; shim log
  delta per case is the hit counter.
- Note: an earlier pre-run draft used a URL-rewrite shim; it produced
  2 shim artifacts on relative redirects, so the shim was replaced by
  the connection-level patch above and the pre-fix run was redone with
  it (log quoted here). Runner also fixed 2 oracle false positives
  (--help rc0, out named `*.zip.part`) before the quoted pre-run.

## Result (pre-fix verbatim)

```
SUMMARY cases=164 viol_cases=40 kind_viol={'A': 18, 'B': 9, 'C': 13} rc_dist={1: 109, 0: 47, 2: 7} maxdur=5.03 wall=32.2
VERDICT VIOLATIONS-FOUND
```

## Violations (grouped, minimized)

V1 — URL scheme/userinfo/port/host-strictness missing pre-connect (A, 18):
`https://samfw.com:0/dl/CP_A715FXXSBDXB1_X.zip` installs rc0;
`https://user@samfw.com/dl/CP_A715FXXSBDXB1_X.zip` and
`https://user:pass@samfw.com/...`-family variants (8 userinfo cases:
named user/user:pass + 6 RNG) install rc0 via stub;
`https://.binarynature.com/...` and `https://x..binarynature.com/...`
pass the `.binarynature.com` suffix check and install rc0;
leading-space URL and newline-in-path URLs install rc0 (urlparse
strips them). Schemes `ftp://`, `file://samfw.com/`,
`javascript://`, `gopher://`, `httpx://`, `http+https://` on
allowlisted hosts reach `urlopen` (shim BLOCKED log = attempted
connect; fetcher then rc1 only because shim blocked the transport —
unshimmed, urllib ftp/file handlers would act). IPv6 forms, port
>65535/abc/negative, empty host, unicode/lookalike hosts, query/
fragment/dir token tricks all refused clean rc1, 0 hits (FUZZFIX8
guard holds).

V2 — redirect to disallowed target followed and installed (B, 6):
stub `301 https://samfw.com/... -> Location: https://evil.com/dl/CP_A715FXXSBDXB1...zip`
then valid zip body → rc0 PRESENT-VERIFIED install (allowlist bypass;
fetcher never revalidates redirect host). Same rc0 install for
redirects to `http://127.0.0.1:<stub>/...`, 307 to evil.com,
`https://.binarynature.com/...`, `https://user@samfw.com/...`,
`https://samfw.com:0/...`. Redirect to `ftp://samfw.com/...` was
attempted (shim=2, BLOCKED; stdlib redirect handler permits ftp).
Redirects to `file://`/`javascript:` refused rc1 by stdlib handler
scheme list (not by fetcher). Relative/absolute-allowlist redirect
chains install rc0 correctly.

V3 — Content-Length lies accepted (B, 2): `Content-Length: -5` with
complete valid body installs rc0; declared CL = actual+500 with
complete valid body then close installs rc0 (total never compared to
CL). Correctly refused rc1: CL garbage `abc` (generic except path),
CL 10GB/huge-int > max-bytes pre-stream, CL smaller (10) truncating
zip, mid-body truncation, streamed cap.

V4 — no total-transfer deadline (B, 1): slow-trickle case
(`--timeout 2`, CL 1000000, 1 byte/0.4s, harness kill 5s) → harness
TIMEOUT, `.part` left by the kill. Fetcher timeout is per-socket-op
only (`urlopen(timeout=a.timeout)`; each drip resets it) and
`r.read(1<<20)` blocks accumulating — unbounded total time (finding).
Idle stall and no-headers cases correctly rc1 at ~2.1s via socket
timeout.

V5 — CLI numeric/token validation missing or post-connect (C, 6):
`--timeout=-1`, `--timeout=0`, `--max-bytes=0`, `--max-bytes=-5`,
`--expect-size=-1` all reach the transport (shim hit) before failing
rc1; `--token ''` disables both token checks and installs rc0.

V6 — out-parent checks post-connect (C, 2): missing parent dir and
parent-is-file both connect first (shim hit), then rc1
FileNotFound/NotADirectory from `open(part)`. Clean rc1, no partial,
but connection happens before the fs refusal.

V7 — pre-existing `.part` truncated/replaced (C, 2): regular-file
`out.part` sentinel is overwritten by the download and then
`os.replace`d (rc0); `.part` symlink to a sentinel target is followed
by `open(part,"wb")`, target bytes replaced/changed and symlink
renamed to out (rc0). Sentinel-target sha changed (violates
no-change-on-failure/existing-file policy).

V8 — invalid `--member-regex` → Traceback + `.part` leftover (C, 3):
`[`, `(?P<x`, `*bad` each: valid stub body downloads, then unguarded
`re.search` at pre-fix L111 raises `re.PatternError`, traceback
printed, rc1 by interpreter crash, `.part` file left behind
(contract `Any FAIL: partial deleted` broken).

## Passed clean (no violation)

Status 403/404/500/401/204, zero-byte 200, garbage/HTML/gzip bodies,
chunked valid rc0 / garbage / truncated / zero rc1, truncated archive,
bad-CRC zip (testzip), wrong sha, correct sha (upper) rc0,
expect-size mismatch/correct, member-regex mismatch / case-mismatch /
second-member rc0, empty zip, redirect loop self rc1, 301-no-location
rc1, redirect-then-403 rc1, max-bytes via CL and via streamed chunked,
CL-correct+extra-garbage rc0, duplicate/spaced CL clean,
argparse garbage rc2 (accepted contract), --help rc0, existing-out
and out-is-directory rc1 0 hits sentinel intact, token mismatches rc1
0 hits, dangling-symlink out installs rc0 (link itself replaced),
slow idle/no-headers rc1 ~2.1s. On every rc!=0 case except V8 (and
the harness-killed V4) `.part` was absent and sentinel out unchanged;
no case installed a partial file to `--out`.

Verdict: VIOLATIONS-FOUND (40 cases, 8 root-cause groups) — fixes in
FUZZFIX29-AUDIT.md.
