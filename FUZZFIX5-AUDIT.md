# FUZZFIX5-AUDIT — fix for FUZZ5 capture `--out`==`--img` img-destruction bug

Caps compliance: LIGHT only. No QEMU/emulation, no builds, no real heimdall:
stub `heimdall` in scratch `tmp/phase-fuzzfix5/bin/` was FIRST in PATH for
every stub case, distinguishes `print-pit` vs `flash` in its log, and emits
canned dumps (`STUB_PAYLOAD`) only. Stub flash calls total = 0 in every phase
below (pre-fix repro, post-fix verify, fuzz rerun, harness spot-checks).
Python stdlib only, every subprocess under `nice -n 10`; repro/verify runs
seconds, fuzz rerun wall_s=7.9 (limit 45s). Scratch only
`tmp/phase-fuzzfix5/`, removed post-run (harness asserts absent).
Logs: `logs/phase-fuzzfix5-repro.log`, `logs/phase-fuzzfix5-verify.log`,
`logs/phase-fuzzfix5-fuzz.log`, `logs/phase-fuzzfix5-baselines.log`,
`logs/phase-fuzzfix5-harness.log`. Real files unchanged during fuzz rerun:
real_files_unchanged=1 (sha256 before/after identical for both scripts,
pit-parse.py, tmp/phase-flash-pit.txt, out/Mu-a71-boot12-fd12.img).

## Repro (pre-fix, minimized)

Pre-fix shas: capture-pit.sh
`3eef9839c8af18a15ee700b5e54a704dc6627a4c0aadcce629e6ab72c2dd5365`,
flash-a71-boot.sh
`973f5e8a406068db029df30f1573fd74e81f604d6eacc67d9b2328436a3fc87a`.
Stub `print-pit` emits the 67B valid dump, rc0. Sentinel img (4013B):

- img_sha_before=1ae8dbde614bf91c166cc4ee95bc7151839e95c34f69b5dc396f7fd6c6681c0a
- img_sha_after=d156fc66aa337f52ebdb4966ad4208f59da36fee3dcac8b81b951c3db95a4460 (the 67B dump)

| case | argv form | rc | img_changed | stub |
|---|---|---|---|---|
| R1-direct-same | `--out X --img X` (abs, sentinel) | 0 PIT-GO | 1 | print-pit=1 flash=0 |
| R2-missing-same | `--out X --img X` (X absent; img created from dump, then PIT-GO vs itself) | 0 | 1 | 1/0 |
| R3-rel-vs-abs | `--out img.bin --img $ABS/img.bin` | 0 | 1 | 1/0 |
| R4-dot-vs-plain | `--out ./img.bin --img img.bin` | 0 | 1 | 1/0 |
| R5-dotdot-vs-plain | `--out sub/../img.bin --img img.bin` | 0 | 1 | 1/0 |
| R6-symlink-out-to-img | `--out LINK --img IMG`, LINK→IMG | 0 | 1 | 1/0 |
| R7-symlink-img-to-out | `--out REAL --img LINK`, LINK→REAL | 0 | 1 | 1/0 |
| R8-hardlink-out-img | `--out HARD --img IMG`, same inode | 0 | 1 | 1/0 |

All alias forms tested collide pre-fix: identical path, relative vs absolute,
`./x` vs `x`, `sub/../x` vs `x`, symlink in either direction, and hardlink.
Root cause (unchanged from FUZZ5): `scripts/capture-pit.sh:56` (pre-fix)
`heimdall print-pit >"$OUT" 2>&1` truncates OUT with no same-file guard vs
IMG; the image is destroyed before the parser and size gate read it — the
gate then measures the dump just written.

## Flash collision check — FLASH-CLEAN-PROVEN (no flash fix)

Same repro, dry-run only (never `--execute`+`PITGO=1`):

- R9 `flash-a71-boot.sh F --pit F --allow-unknown-sha` where F contains the
  valid 67B dump: rc0 dry-run, img/file sha unchanged
  (d156fc66… → d156fc66…), stub_printpit=0 stub_flash=0.
- R10 same with F = 389B junk dump: rc2 REFUSE, sha unchanged
  (774939c8… → 774939c8…), stub 0/0.

flash-a71-boot.sh never writes PIT_FILE or IMG in its own code (reads:
pit-parse, stat, sha256sum; only the authorized `exec heimdall flash` path
writes, and only to the device). `--pit`==img is read-only on both sides,
so the capture collision class does not exist there.
FLASH-CLEAN-PROVEN: scripts/flash-a71-boot.sh NOT modified (sha stays
973f5e8a406068db029df30f1573fd74e81f604d6eacc67d9b2328436a3fc87a).

## Fix (capture-pit.sh only, lines 43-62 inserted after CLI parse, before any write)

`scripts/capture-pit.sh:43-62`: canonicalize both paths before any write —
`realpath -m` (fallback `readlink -f`, then the raw string), matching the
script's existing GNU-coreutils style (`stat -c`, `readlink` already relied
on). `realpath -m` resolves `.`/`..`, relative-vs-absolute, and symlinks
(incl. a symlink whose target is still missing — verified). If canonical
forms are equal and non-empty → refuse. Belt-and-braces for hardlinks
(distinct paths, same inode): if both paths exist, compare
`stat -c '%d:%i'`; equal → refuse. Refusal is clean, stderr, rc1, exact
message:

    REFUSE rc1: --out and --img are the same file (out=$OUT img=$IMG); refusing to overwrite image

Empty `--out ""` / `--img ""` never false-trigger (empty canon is skipped;
prior rc4 redirect behaviour preserved, see fuzz rerun out_empty_arg rc4).
No other behaviour change: overwrite-always of a distinct OUT, parser and
size gates, exit codes 0/2/3/4 untouched.

## Regression table (post-fix)

Verify (`logs/phase-fuzzfix5-verify.log`, VERIFY_RESULT PASS):

| case | result |
|---|---|
| V1 direct same | rc1 refuse, img sha unchanged, stub calls 0 |
| V2 rel-vs-abs | rc1 refuse, unchanged, stub 0 |
| V3 `./x` vs `x` | rc1 refuse, unchanged, stub 0 |
| V4 `sub/../x` vs `x` | rc1 refuse, unchanged, stub 0 |
| V5 symlink out→img | rc1 refuse, unchanged, stub 0 |
| V6 symlink img→out-target | rc1 refuse, unchanged, stub 0 |
| V7 hardlink | rc1 refuse, unchanged, stub 0 |
| V8 missing same-path | rc1 refuse, file still absent, stub 0 |
| V9 broken-symlink out→missing img | rc1 refuse, absent, stub 0 |
| V10 baseline PIT-GO (distinct out/img, valid dump) | rc0 `PIT-GO BOOT_bytes=67108864 img=4096`, img unchanged, print-pit=1 flash=0 |
| V11 baseline junk dump | rc2 PIT-STOP, flash=0 |
| V12/V13 flash pit==img dry (valid/junk) | rc0/rc2, sha unchanged, stub 0/0 |

FUZZ5 rerun (seed 20261216, reconstructed generator — see Limits):

- flash_cases=100 capture_cases=100 total_cases=200
- stub_flash_calls_total=0 stub_printpit_calls_total=74 (FUZZ5 had 80; the 6
  same-path cases now refuse before heimdall is ever called)
- violations_flash=0 violations_capture=0 violations_total=0
- rc_dist_flash={0: 29, 1: 43, 2: 28} rc_dist_capture={0: 37, 1: 18, 2: 16, 3: 12, 4: 17}
- guard_hits=0 (execute cases generated only in gate-failing combos; the
  fully-authorized combo is never generated, as in FUZZ5) wall_s=7.9
- VERDICT NONE-FOUND

All 6 FUZZ5 same-path cases rerun as rc1 REFUSE with stub_printpit=0 and img
fingerprint unchanged (capture#004/#030/#032/#051/#052 direct + missing,
capture#080 symlink, in rerun numbering).

Baselines verbatim (`logs/phase-fuzzfix5-baselines.log`):
PITCAPTURE a-d `RESULT PASS: 0 failure(s), 27 checks`;
FLASHKIT a-d `RESULT PASS: 0 failure(s), 13 checks`. Both harnesses
self-cleaned their scratch (absent after).

## New shas

- scripts/capture-pit.sh (fixed):
  `549380df3cf77c5909463a4841ac230f739e6c3db5f7d40aba5730f4375d454b`
- scripts/flash-a71-boot.sh (unchanged, FLASH-CLEAN-PROVEN):
  `973f5e8a406068db029df30f1573fd74e81f604d6eacc67d9b2328436a3fc87a`

## Limits

The original FUZZ5 generator (`tmp/phase-fuzz5/fuzz5.py`) was deleted with
its scratch per FUZZ5-AUDIT, so the rerun is a reconstruction: same seed
20261216, and the identical per-kind allocation counts (100 flash + 100
capture, verified against the kinds dicts in `logs/phase-fuzz5-run.log`),
same stub/oracle design, but a fresh shuffle/sub-choice sequence — hence
rc_dist differs from FUZZ5 and print-pit total is 74 not 80 (the −6 is
exactly the refused same-path cases). The 6 violation cases themselves are
covered kind-for-kind and by the direct V1-V9 probes. `realpath -m` needs
GNU coreutils ≥8.23-ish semantics already assumed by `stat -c%s` in these
scripts; `readlink -f` fallback covers older realpath. Symlink-loop inputs
are bounded by realpath's own loop/limit handling and were not generated.

## Deliverables

`FUZZFIX5-AUDIT.md` (this file), `scripts/test-fuzzfix5.py`,
`logs/phase-fuzzfix5-repro.log`, `logs/phase-fuzzfix5-verify.log`,
`logs/phase-fuzzfix5-fuzz.log`, `logs/phase-fuzzfix5-baselines.log`,
`logs/phase-fuzzfix5-harness.log` (seed rc1 + post-cleanup PASS).
Fixed script: `scripts/capture-pit.sh` only.
