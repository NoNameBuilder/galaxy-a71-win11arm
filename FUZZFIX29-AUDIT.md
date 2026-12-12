# FUZZFIX29-AUDIT — fixes for FUZZ29 bugs in fetch-stock-cp-csc.py

Companion: FUZZ29-AUDIT.md (pre-fix findings, 40 viol cases / 8 groups,
minimized repros, stub method, contract). Caps as FUZZ29: LIGHT,
`nice -n 10`, stub-only 127.0.0.1, no real network/DNS, scratch
`tmp/phase-fuzzfix29/` only, removed at end.

## Shas

- Pre-fix `scripts/fetch-stock-cp-csc.py` sha256
  `244b13e1d5b9a560a652cc0cf64e58399351eff3a733881ba2842f394daadfcd`
- Post-fix `scripts/fetch-stock-cp-csc.py` sha256
  `e68a5e8739e930a399276d93a2f1e835952416b9a8a773cba7fd01cd60ebf828`

## Fixes (minimal, grouped to FUZZ29 V1–V8; post-fix line numbers)

- V1/V5 pre-connect URL/CLI strictness (L79–104): reject
  whitespace/control chars in URL; scheme must be http/https
  (`scheme {parsed.scheme!r} not in ('http', 'https')`); reject
  userinfo (`userinfo not allowed in URL`); port must be 1..65535
  (`port {port} out of range`; >65535/abc already ValueError-guarded
  from FUZZFIX8); strict host helper `_host_ok` (L32: non-empty, no
  leading dot, no `..` label gaps, exact allowlist or
  `.binarynature.com` suffix — kills `.binarynature.com` /
  `x..binarynature.com`); `token must be non-empty`; numeric ranges
  timeout>=1, max-bytes>=1, expect-size>=0 pre-connect.
- V2 redirect revalidation (L38–52 `_RedirectHandler`, opener at
  L120 `build_opener(_RedirectHandler())` replaces `urlopen`):
  every redirect target re-parsed and refused with
  `redirect to disallowed URL` unless scheme http/https, no
  userinfo, port 1..65535 or absent, `_host_ok(host)` — raising
  URLError before any connection to the target (blocks evil,
  loopback, ftp, leading-dot, userinfo, port-0 redirects; plus
  stdlib already blocks file/javascript). Token-in-redirect-path is
  deliberately NOT required: signed CDN redirects may rename the
  path; host/scheme allowlist is the trust boundary and
  zip/member/size/sha checks still gate the content.
- V3 Content-Length strictness (L125–160): parse failure or negative
  → `invalid Content-Length`; >max-bytes pre-stream refusal kept;
  post-loop `size {total} != Content-Length {clen_val}` exact check.
- V4 total deadline (L121, L142, L156): `deadline = time.monotonic()
  + a.timeout` bounds connect+transfer total (docstring already
  promised per-file timeout); loop reads via `r.read1(1 << 16)`
  (at most one syscall per iteration, so drip cannot block-progress
  past the deadline check) and refuses with
  `download exceeded timeout`. Socket idle timeout remains
  `a.timeout`. Semantic note: callers wanting >120s total for a big
  file pass a larger `--timeout` (STOCKDL1 used 30–120s).
- V6/V7 fs preflight + atomic part (L107–113, L123, L117):
  out parent must be a directory pre-connect
  (`out parent not a directory`); `part already exists` lexists
  refusal pre-connect; part opened `open(part, "xb")` (exclusive —
  symlink/regular sentinel never followed/truncated);
  `part_created` flag so the generic except only deletes a part
  this run created. Install stays temp-then-`os.replace`.
- V8 regex (L101–104, L162): `member_re = re.compile(...)` validated
  pre-connect (`invalid --member-regex`), compiled pattern reused —
  no Traceback, no `.part` leftover on bad regex.

All refusals remain `FETCH-FAILED ...` rc1, no Traceback; success
path unchanged (`PRESENT-VERIFIED`, rc0, argparse rc2 contract kept).

## Rerun same seed/method (logs/phase-fuzzfix29-rerun.log)

seed 20261241, 164 cases (A74 B56 C34), connection-level stub shim
(see FUZZ29 method; pre-fix run redone with the same shim).

```
SUMMARY cases=164 viol_cases=0 kind_viol={} rc_dist={1: 133, 0: 24, 2: 7} maxdur=2.17 wall=28.1
VERDICT NONE-FOUND
```

All V1–V8 groups now 0: bad schemes/userinfo/port0/leading-space/
leading-dot hosts refuse rc1 with 0 shim hits; evil/loopback/ftp/
userinfo/port0 redirects refuse rc1 after exactly the first stub
hit, nothing installed; negative and bigger CL refuse rc1; trickle
refuses rc1 at the 2s total deadline (maxdur 2.17 incl. startup);
bad regex/numerics/empty-token/parent/part-sentinel refuse rc1
0 hits with sentinels byte-identical; valid, chunked-valid,
allowlist-redirect-chain, correct-sha/size controls still rc0.

## Baselines (logs/phase-fuzzfix29-baselines.log, verbatim)

```
fuzzfix8-minimized-ipv6 rc=1 dur=0.08 out_exists=False part=False ok=True :: FETCH-FAILED invalid URL 'https://[::1/x/CP_A715FXXSBDXB1.zip': Invalid IPv6 URL
loopback-closed-port rc=1 dur=0.07 out_exists=False part=False ok=True :: FETCH-FAILED host '127.0.0.1' not in allowlist (...)
existing-sentinel-out rc=1 dur=0.07 out_exists=True part=False ok=True :: FETCH-FAILED out already exists: ...
help rc=0 ok=True
BASELINES PASS fails=0
```

FUZZFIX8 minimized IPv6 case clean rc1 (no Traceback); dead-route
spot `127.0.0.1:<closed-port>` clean rc1 allowlist refusal, no
`.part`, out absent (refusal precedes any connect; STOCKDL1/FOTAAPI1
dead routes therefore still fail clean, never partial-install).

## Harness / cleanup

`scripts/test-fuzzfix29.py`: token audit of both FUZZ29/FUZZFIX29
audits + logs; live spots with its own 127.0.0.1 stub + connection
shim — bad-URL (ftp scheme) refuse rc1 with 0 stub hits, truncated
body rc1 out-absent/part-absent, redirect-to-evil rc1 out-absent,
valid stub body installs rc0 (bytes verified), FUZZ8 IPv6 minimized
rc1; `--seed` flips `viol_cases=0` in a tmp copy → FAIL rc1 by
design; default run FAILs while scratch present, PASSes post-cleanup.
Scratch `tmp/phase-fuzzfix29/` removed at lane end (verified absent,
`logs/phase-fuzzfix29-cleanup.log`). Deliverables only:
FUZZ29-AUDIT.md, FUZZFIX29-AUDIT.md, scripts/test-fuzzfix29.py,
scripts/fetch-stock-cp-csc.py (fixed),
logs/phase-fuzzfix29-*.log.
