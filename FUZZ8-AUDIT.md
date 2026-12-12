# FUZZ8-AUDIT — Python-only mutational fuzz of make-production-image.py + fetch-stock-cp-csc.py (report only, no fixes)

Caps compliance: Python stdlib fuzzer only (scratch runner `tmp/phase-fuzz8/fuzz8.py`,
removed post-run), `nice -n 10`, per-case timeout 2s, fuzz wall ≤45s (actual
fuzz_cases_wall_s=24.7), no QEMU/Wine/unicorn/AFL/syzkaller/emulation/builds,
no external network in fetcher cases (see guard/method below). Scratch only
`tmp/phase-fuzz8/`, removed post-run (harness asserts absent). No target fixed
or modified: real_files_unchanged=1 (target sha256 before/after identical,
out/ sentinel files unchanged, Downloads top-level count+digest unchanged,
`scripts/__pycache__` listing unchanged). Deliverables only: this audit,
`scripts/test-fuzz8.py`, `logs/phase-fuzz8-*.log`.

## Targets, snapshot shas, contracts, seed

Snapshot at lane start (rechecked at lane end, unchanged — a sibling FOTAAPI
extension landing mid-lane would have shown as a sha change; none did):

- `scripts/make-production-image.py` sha256 `35874ee45b97448002ce4149ad32626e56b38a0c2147216ac5b90bd23fdf1160`
  (PRODIMG1 tool: dry-run plan default, `--execute` GPT, payload LIMIT stated
  in its docstring/output; ISO floor `MIN_ISO_BYTES=524288001`).
- `scripts/fetch-stock-cp-csc.py` sha256 `30f3ef4aaf580828bb227b296e23d0fe7dfc4b0c0cf3d6cc8cc55c65d183da36`
  (STOCKDL1 fetcher as extended by FOTAAPI1 §4: allowlist tuple plus
  `host.endswith(".binarynature.com")` suffix rule, line 50).

FUZZ7 method: not landed at lane start (no FUZZ7-AUDIT.md / test-fuzz7.py /
phase-fuzz7 logs on disk); FUZZ5 method followed (deterministic RNG, per-case
oracle, guard downgrades, minimization, seed-token harness).

Contracts quoted (oracle rc sets):

- Prodimg: docstring line 20 `Every refusal is a clean FAIL rc 1, never a
  traceback.`; PRODIMG1 §2: all preflight refusals rc1 clean `FAIL ...`.
  Success rc0 (dry-run plan or execute). Oracle rc ∈ {0,1}.
- Fetcher: STOCKDL1 §4 / code `fail()` returns 1 with `FETCH-FAILED ...` on
  every refusal (host allowlist, token, caps, zip/member/size/sha), success
  rc0 `PRESENT-VERIFIED ...`; argparse interface errors rc2 (missing/type
  args — no custom parse code exists). Oracle rc ∈ {0,1,2} per lane spec.

Deterministic RNG seed 20261219 (`random.Random(20261219)`); seed token
`seed 20261219`.

## Method / oracle

Prodimg allocation (actual, 152): iso_size_lies 30 (sparse sizes 0, floor-1
524288000, floor 524288001, 2GiB+, 20GiB sparse, symlink/broken/unreadable/
dir/fifo/missing ISO templates), garbage/truncated content 20 (0–100000B
zero/random/0xFF/text patterns), `--size-bytes` 26 (0, ±512-scale negatives,
non-multiples, below/at/above the 1901068800B minimum for the floor ISO,
2^63, 2^64, 10^15-sector multiples, `abc`/`1.5`/`0x200`/`1e9`/empty),
out paths 20 (existing file ±force, existing dir, nested missing parents,
parent-is-file, `--out` == ISO by string/`./`/symlink/hardlink, fifo,
broken symlink, symlink-to-dir, `""`, `.`, `/`, `/dev/null`, `/dev/zero`,
real `out/` sentinel file dry+force), flag syntax 26 (unknown flags,
missing `--out`/values, `--opt=` empty, extra positional/`--`, `-x`,
`--dry-run=true`, case typos, abbreviations `--is/--ou/--exec`, repeated
flags last-wins, `-h`/`--help`, dry+execute conflict), env `WIN11ARM_ISO`
10 (unset/empty/valid/invalid/dir ± `--iso` override), `--execute`
refusals 20 (every preflight refusal class under `--execute`; huge-size
execute deliberately excluded, see Limits).

Fetcher allocation (actual, 107): loopback closed-port 12
(`127.0.0.1` ports 1/9/59999/65535, http+https), non-allowlist hosts 13
(evil/example, `*.evil.com` lookalikes, private IPs, `[::1]`, localhost,
userinfo `@` forms), userinfo tricks 8, lookalikes 12 (subdomains,
trailing-dot, uppercase `BLOB.SAMFW.COM`, `*.binarynature.com.evil.com`,
lookalike bare hosts), schemes 10 (ftp/file/ws/gopher/scheme-relative/
no-scheme), allowlist-pass pre-connect refusals 8 (token mismatch in URL
or out basename, out/dir already exists, expect>max — all refuse before
any connect by code order), token/out forms 7 (empty/slash/spaces/unicode
token, missing-parent out, preexisting `.part` dir, invalid member-regex
`[` with evil host), missing/type/unknown/repeated args 12, numeric
garbage 8 (`--expect-size`/`--max-bytes`/`--timeout` 0/negative/huge),
URL forms 17 (empty/space, `https://`, huge/invalid ports, spaces, bad
brackets, 5000-char path).

Generator guard (guard_hits=4): any generated fetcher case whose effective
host is allowlisted AND token passes both basename checks AND out is new
AND expect≤max would actually connect — such cases were downgraded by
setting `--token PADNOMATCHZZZ` before running (fetch lookalike_2
uppercase `BLOB.SAMFW.COM`, lookalike_10 `sammobile.com`, scheme_7
`ftp://blob.samfw.com/...`, repeated_url_evil_last first-url guard).
No generated case attempts a non-loopback connect by construction.
Prodimg guard: no `--execute` case is preflight-valid (execute_rc0=0), so
no large image is ever written; successful-execute/write paths are
unfuzzed by design (Limits).

Oracle every case: terminates ≤2s; rc in contract above; no `Traceback`
in stdout+stderr; combined output ≤1MB; out-path fingerprint (size,
mtime_ns, sha if ≤4MiB) unchanged unless `--execute` rc0 (never generated);
fetcher `.part` absent after rc≠0 (preexisting-`.part`-dir setup case
exempt). Outside-scratch check: sha256+size+mtime of the 3 smallest real
`out/` files (`driver-manifest.json` also used as dry `--out` target),
Downloads top-level (count, sorted name/size/mtime_ns digest — count only
reported here), target scripts, templates, and `scripts/__pycache__`
listing before/after. Fetcher connect detection, honestly: timing +
rc/message only (no strace/netns/DNS log) — non-allowlist well-formed
cases must refuse rc1 with `not in allowlist` message and dur ≤1s; a
slow (>1s) or message-less refusal would flag suspect DNS/connect.

## Results

- prodimg_cases=152 fetch_cases=107 total_cases=259
- rc_dist_prodimg={0: 36, 1: 96, 2: 20} rc_dist_fetch={0: 1, 1: 97, 2: 9}
  (fetch rc0 = the `--help` case; fetch rc2 = argparse missing/type cases)
- max_dur_prodimg=0.6613s max_dur_fetch=0.2535s; timeouts=0
- violations_prodimg_cases=20 violations_fetch_cases=1 violations_total_cases=21
- guard_hits=4 execute_rc0=0
- downloads count before=174 after=174 digest unchanged (c37c10df…7e62);
  sentinel_out_unchanged=1 pycache_unchanged=1 templates_unchanged=1
- real_files_unchanged=1
- fuzz_cases_wall_s=24.7 (prodimg_wall_s=11.5 fetch_wall_s=13.2, ≤45s cap)
- VERDICT VIOLATIONS-FOUND

Run-log accounting note: `logs/phase-fuzz8-run.log` prints 23 VIOLATION
entries for 21 distinct cases — fetch#080 is a detector artifact
(reclassified below) and fetch#102 carries a second duplicate detector
entry for the same case. Distinct-case tally above is the corrected one
(`corrected_tally violations_prodimg_cases=20 violations_fetch_cases=1
violations_total_cases=21` in the minimize log).

### Violations verbatim (21 cases, 2 root causes)

Root cause P (20 cases, 1 group): `scripts/make-production-image.py:79`
`a = ap.parse_args(argv)` — argparse exits rc2 on syntax/type errors,
bypassing the docstring contract `Every refusal is a clean FAIL rc 1`.
No traceback, no output written (parse precedes all preflight/write code).
Subkinds: invalid int (6: prodimg#066 `#067 #068 #074 #075 #076`, `#113`),
required `--out` missing (3: #097 #100 #101), unrecognized argument
(6: #098 #099 #104 #105 #116 #118), expected-one-argument (2: #102 #112),
ignored explicit argument (1: #117), plus #103 (expected `--iso` value,
same subkind family). Representative verbatim stderr:

```
case prodimg#066 kind=size_bytes_'abc' rc=2 whys=['rc_out_of_contract(2)'] out_head='' err_head="usage: make-production-image.py [-h] [--iso ISO] --out OUT\n                                [--size-bytes SIZE_BYTES] [--dry-run]\n                                [--execute] [--force]\nmake-production-image.py: error: argument --size-bytes: invalid int value: 'abc'\n"
case prodimg#098 kind=flag_garbage_1 rc=2 whys=['rc_out_of_contract(2)'] out_head='' err_head='usage: ...\nmake-production-image.py: error: unrecognized arguments: --bogus\n'
```

All 20 idx: prodimg#066,#067,#068,#074,#075,#076,#097,#098,#099,#100,
#101,#102,#103,#104,#105,#112,#113,#116,#117,#118.

Root cause F (1 case): `scripts/fetch-stock-cp-csc.py:49`
`host = urllib.request.urlparse(a.url).hostname or ""` raises
`ValueError: Invalid IPv6 URL` on a malformed bracket host; no handler
exists (`sys.exit(main())`, lines 115-116, unguarded) → traceback, rc1.
Occurs before allowlist/token/connect and before any file creation.

- case fetch#102 kind=urlform_11 rc=1 why=traceback url='https://[::1/x/CP_A715FXXSBDXB1.zip'

Full minimized stderr verbatim (`logs/phase-fuzz8-minimize.log`):

```
Traceback (most recent call last):
  File "/home/signalss/galaxy-a71-win11arm/scripts/fetch-stock-cp-csc.py", line 116, in <module>
    sys.exit(main())
             ~~~~^^
  File "/home/signalss/galaxy-a71-win11arm/scripts/fetch-stock-cp-csc.py", line 49, in main
    host = urllib.request.urlparse(a.url).hostname or ""
           ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^
  File "/usr/lib/python3.14/urllib/parse.py", line 397, in urlparse
    scheme, netloc, url, params, query, fragment = _urlparse(url, scheme, allow_fragments)
                                                   ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.14/urllib/parse.py", line 402, in _urlparse
    scheme, netloc, url, query, fragment = _urlsplit(url, scheme, allow_fragments)
                                           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.14/urllib/parse.py", line 525, in _urlsplit
    raise ValueError("Invalid IPv6 URL")
ValueError: Invalid IPv6 URL
```

Detector artifact (not a violation): fetch#080
`repeated_url_allow_tokenmismatch_last` was flagged
`nonallowlist_without_allowlist_msg` because the post-case detector read
the FIRST `--url` (evil.com) while argparse keeps the LAST
(`https://blob.samfw.com/x/OTHER.zip`, allowlisted) → correct rc1
`FETCH-FAILED token 'CP_A715FXXSBDXB1' not in URL basename` pre-connect
refusal. Re-evaluated in minimize log (`RECLASSIFIED fetch#080 ...`).

Non-violations of note: no timeouts, no output>1MB, no traceback in any
prodimg case, no out-fingerprint change on any dry/refusal case, no
`.part` leftover, no sentinel/Downloads/target/template/pycache change.
All loopback/non-allowlist/userinfo/lookalike/scheme fetcher cases
refused rc1 with the allowlist message in ≤0.254s (no suspect DNS delay);
allowlist-pass cases refused at token/exists/expect checks pre-connect.
Prodimg: fifo ISO and fifo `--out` refused at the `S_ISREG` gate without
blocking opens; `--out`==ISO refused via string, `./`, symlink and
hardlink forms; garbage-headed floor-size ISO and 20GiB sparse ISO plan
rc0 dry-run (tool sizes by stat only — no ISO magic check by design,
PRODIMG1 §2); `--size-bytes` 2^63 and 2^64 dry-run rc0 (plan arithmetic
only, nothing allocated/written); abbreviations `--is/--ou/--exec` parse
and behave as their long flags (argparse default).

## Minimization

One verify eval per root/subkind, reproduced=1
(`logs/phase-fuzz8-minimize.log`). argv_hex = hex of argv joined by unit
separator 0x1f (utf-8); required-out minimized argv is empty (hex empty).

- MINIMIZED root=prodimg:rc_out_of_contract subkind=invalid_int first=prodimg#066 rc=2 reproduced=1
  argv=`['--out', 'tmp/phase-fuzz8/min.img', '--size-bytes', 'abc']`
  argv_hex_unitsep=`2d2d6f75741f746d702f70686173652d66757a7a382f6d696e2e696d671f2d2d73697a652d62797465731f616263`
- MINIMIZED root=prodimg:rc_out_of_contract subkind=required_out first=prodimg#097 rc=2 reproduced=1
  argv=`[]` argv_hex_unitsep=``
- MINIMIZED root=prodimg:rc_out_of_contract subkind=unrecognized first=prodimg#098 rc=2 reproduced=1
  argv=`['--out', 'tmp/phase-fuzz8/min.img', '--bogus']`
  argv_hex_unitsep=`2d2d6f75741f746d702f70686173652d66757a7a382f6d696e2e696d671f2d2d626f677573`
- MINIMIZED root=prodimg:rc_out_of_contract subkind=expected_one_argument first=prodimg#102 rc=2 reproduced=1
  argv=`['--out', 'tmp/phase-fuzz8/min.img', '--size-bytes']`
  argv_hex_unitsep=`2d2d6f75741f746d702f70686173652d66757a7a382f6d696e2e696d671f2d2d73697a652d6279746573`
- MINIMIZED root=prodimg:rc_out_of_contract subkind=ignored_explicit_argument first=prodimg#117 rc=2 reproduced=1
  argv=`['--out', 'tmp/phase-fuzz8/min.img', '--dry-run=true']`
  argv_hex_unitsep=`2d2d6f75741f746d702f70686173652d66757a7a382f6d696e2e696d671f2d2d6472792d72756e3d74727565`
- MINIMIZED root=fetch:traceback first=fetch#102 rc=1 reproduced=1
  argv=`['--url', 'https://[::1/x/CP_A715FXXSBDXB1.zip', '--out', 'tmp/phase-fuzz8/minfetch/out_CP_A715FXXSBDXB1.zip', '--token', 'CP_A715FXXSBDXB1', '--member-regex', '.*']`
  argv_hex_unitsep=`2d2d75726c1f68747470733a2f2f5b3a3a312f782f43505f413731354658585342445842312e7a69701f2d2d6f75741f746d702f70686173652d66757a7a382f6d696e66657463682f6f75745f43505f413731354658585342445842312e7a69701f2d2d746f6b656e1f43505f413731354658585342445842311f2d2d6d656d6265722d72656765781f2e2a`
  Shorter url-only variants `https://[::1`, `https://[`, `//[::1` also
  reproduce the identical traceback signature (minimize log `try` lines);
  all that is essential is a malformed bracket netloc plus the required
  args to reach line 49.

## Limits

Fetcher success path unfuzzed live: no allowlisted loopback server exists
(allowlist is fixed hostnames), and the guard forbids any would-connect
case, so download/Content-Length/stream-cap/zipfile/member-regex/sha256
paths — including invalid `--member-regex` raising at `re.search` — are
reached by no case; `127.0.0.1` closed-port cases refuse at the allowlist
before connect, so the URLError/connection-refused path itself is not
exercised (stated honestly: detection is timing+message, no strace).
Connect-refusal for a would-connect allowlisted URL and DNS behavior of
allowlisted names are out of scope by the no-external-network cap.
Prodimg `--execute` success path unfuzzed: every `--execute` case hits a
preflight refusal by construction (a valid execute writes a ≥1.9GB image
and the tool then sha256-reads it — >2s per-case budget and disk-light
cap); GPT write/import, huge-truncate execute, and sha256-of-image paths
unreached. Garbage ISO ≥floor tested by stat+head only (no per-byte
mutation of a 524MB body; sparse templates). Downloads check is top-level
only. FIFO cases rely on the `S_ISREG` pre-open refusal (a fifo reaching
any open would block by construction and is excluded by the gate).
Report only — no fix made to either target this lane.

## Deliverables / harness

`FUZZ8-AUDIT.md` (this file), `scripts/test-fuzz8.py`,
`logs/phase-fuzz8-run.log`, `logs/phase-fuzz8-minimize.log`,
`logs/phase-fuzz8-harness.log`, `logs/phase-fuzz8-seed.log`,
`logs/phase-fuzz8-harness-postcleanup.log`, `logs/phase-fuzz8-cleanup.log`.
Harness tokens: `prodimg_cases=152 fetch_cases=107 total_cases=259`,
`violations_prodimg_cases=20 violations_fetch_cases=1 violations_total_cases=21`,
`VERDICT VIOLATIONS-FOUND`, `fuzz_cases_wall_s=24.7`, `guard_hits=4`,
`real_files_unchanged=1`, `seed 20261219`. Harness live spot: prodimg
ISO-absent rc1 no-`Traceback`; fetcher non-allowlist refuse instant
(rc1, allowlist message, dur<1s). Seed flip in tmp copy FAILs rc1;
post-cleanup rerun PASSes; scratch `tmp/phase-fuzz8/` removed and
verified absent.
