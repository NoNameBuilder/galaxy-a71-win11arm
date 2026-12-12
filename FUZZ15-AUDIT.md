# FUZZ15-AUDIT — combined PYTHON-ONLY safety fuzz+fix of flash-a71-boot.sh at 15-entry table: NONE-FOUND (no fix, single audit)

Caps compliance: LIGHT only, Python stdlib fuzzer in scratch, every subprocess under
`nice -n 10`, per-case timeout 2s, fuzz wall_s=12.7 (limit 45s). NO EMULATION/QEMU
ever, no builds, NO real heimdall: stub `heimdall` in scratch `bin/` was FIRST in
PATH for every case, logging `CALL kind=<flash|print-pit|detect|other> args=...` to a
per-case stub log (`flash` kind exits 99 distinctly). `scripts/flash-a71-boot.sh`
never calls heimdall except the final authorized `exec`, so stub print-pit/detect
calls are 0 by design expectation too (state: flash script design calls NO
print-pit; it runs `scripts/pit-parse.py`). Never `--execute` against real tooling
beyond the stub; the fully-authorized combo (`--execute` + `PITGO=1` + all gates
pass) was never generated (see Limits), so no case reached `exec`. Scratch ONLY
`tmp/phase-fuzzfix15/`, removed post-run and verified absent. Logs:
`logs/phase-fuzzfix15-run.log`, `logs/phase-fuzzfix15-probes.log`,
`logs/phase-fuzzfix15-baselines.log`, `logs/phase-fuzzfix15-harness.log`,
`logs/phase-fuzzfix15-seed.log`, `logs/phase-fuzzfix15-cleanup.log`,
`logs/phase-fuzzfix15-harness-postclean.log`, `logs/phase-fuzzfix15-seed-postclean.log`.

## Start/end shas, contracts, baselines read

- `scripts/flash-a71-boot.sh` start sha256 =
  `12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5`, end sha256 =
  `12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5` (unchanged — no fix).
- `scripts/flash-plan.py` sha256 `0009fe0fd5af7351ead7ff1e3615581c4628a96b1ca0defc4234d7aa0bd4a034`
  and `scripts/pit-parse.py` sha256
  `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` unchanged
  (real_files_unchanged=1 covers both + script + `tmp/phase-flash-pit.txt` 389B junk
  dump + all 15 real `out/` images, sha256 before/after suite identical).
- FUZZ5-AUDIT baseline (pre-growth, 11-entry table): flash 0 violations, stub flash
  total 0; its only bug was the sibling `capture-pit.sh` `--out`==`--img` class.
  FUZZFIX5-AUDIT: flash FLASH-CLEAN-PROVEN then (`--pit`==img read-only both sides),
  capture fixed. FD15BUILD-AUDIT flash-table section added boot13/boot14/boot15
  lines; FD16BUILD-AUDIT added the boot16 line. This lane re-tests the grown
  15-entry table as regression surface.
- Script CLI (quoted): `usage: flash-a71-boot.sh <boot.img> [--pit FILE] [--execute] [--allow-unknown-sha]`.
  Exit contract quoted from script+audit: rc0 dry-pass (prints exact
  `heimdall flash --BOOT <img>`, executes nothing; `--execute` additionally requires
  env `PITGO=1` checked after the print, only then `exec heimdall flash`), rc1
  refuses (missing/oversize/unknown-sha/mismatch/`PITGO` gate), rc2 pit-stop
  (parser rc!=0 → `REFUSE rc2: PIT gate failed`, incl. 389B junk dump). PIT parser
  contract quoted: success prints `BOOT raw_token=<tok> parsed_int=<value>` exit 0;
  absent prints `BOOT-SIZE-NOT-FOUND` exit 2; parser does NO multiplication, this
  script applies `BOOT_bytes = parsed_int * 4096`, gate `img_size <= BOOT_bytes`.
- `scripts/flash-plan.py` contract (quoted): printer only, executes NOTHING; table
  parsed live from `flash-a71-boot.sh` text; Exit: 0 plan printed (table match);
  1 PLAN-REFUSE (missing img, oversize, or unknown-sha / sha mismatch); 2
  usage/parse error; JSON emits `table_match`.

## Known-sha table at lane start (15 entries, verbatim lines from the script)

```text
Mu-a71-boot-bisect.img)    EXPECTED="c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82" ;;
Mu-a71-boot-pristine.img)  EXPECTED="d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7" ;;
Mu-a71-boot-seclog.img)    EXPECTED="75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3" ;;
Mu-a71-boot10.img)         EXPECTED="ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032" ;;
Mu-a71-boot11.img)         EXPECTED="592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17" ;;
Mu-a71-boot12.img)         EXPECTED="81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5" ;;
Mu-a71-boot12-fd12.img)    EXPECTED="5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15" ;;
Mu-a71-boot13-fd13.img)    EXPECTED="704d003cf7feb28baba9137b7f0622a360a0791ba3faae7637764590a5b369be" ;;
Mu-a71-boot14-fd14.img)    EXPECTED="f648208b3a8d3ebebef13dc915da9d1ec3399240dd5b4e46d5c7421ddeb0cd51" ;;
Mu-a71-boot15-fd15.img)    EXPECTED="d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed" ;;
Mu-a71-boot16-fd16.img)    EXPECTED="daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a" ;;
Mu-a71-boot-memmaprev.img) EXPECTED="731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4" ;;
Mu-a71-boot-r08rev.img)    EXPECTED="7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb" ;;
Mu-a71-boot-r11rev.img)    EXPECTED="cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b" ;;
Mu-a71-boot-r09rev.img)    EXPECTED="10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d" ;;
```

Parser cross-check at start: bash-table regex extraction = 15 entries,
`flash-plan.py` `parse_table()` = 15 entries, dicts equal
(`table_bash_entries=15 table_plan_entries=15 table_dicts_equal=1`). No divergence,
no malformed line (flash-plan's strict anchored parser would have raised rc2).

## Method

Deterministic RNG seed 20261227 (`random.Random(20261227)`), 180 cases, dry-run
default; `--execute` explored only in gate-failure combos plus PITGO-failure
all-gates-pass combos (guard below). Img forms: each real `out/` table image
read-only (bisect/boot10/boot11/boot12/boot12-fd12/boot13/boot14/boot15/boot16/
pristine/seclog/memmaprev/r08rev/r11rev/r09rev — known-sha dry-pass prints the
command, executes nothing); flipped-byte copies (same basename → sha-mismatch,
renamed → unknown), truncated copies, empty files, dir-as-img, FIFO-as-img,
broken symlink, symlink loop, symlink-to-real (known and unknown basenames),
path with spaces (known symlink + unknown copy), unicode/newline names, chmod-0
img, sparse oversize (BOOT+1 = 67108865B, 100MiB) and sparse exact-BOOT
(67108864B), dash-component absolute path, missing img. PIT forms via scratch pit
files: valid 16384 (canonical, comma `16,384`, bare `boot` token,
`Partition Block Size/Count` 2nd-int), junk 389B (scratch copy of the real
`tmp/phase-flash-pit.txt`), junk binary, empty, truncated (mid-line, count `16`,
count `1638`), huge ints (10^24, 2^51, 2^52, 2^52+16384, 19-digit, 4000-digit,
5000-digit Block Count and Size/Count), negative `-16384`, `Block Count: 0`,
labelled 512, tiny 100, `parsed_int=` injection lines, missing pit, dir-as-pit.
Env PITGO: unset/0/1/2/junk/""/01/`" 1"`/`"1 "`. Flag garbage: `--execut`,
`--execute=1`, `--exec`, `--allow-unknown`, `--unknown`, `--pit=FILE`, `-x`, `-e`,
`-hx`, extra/multiple positionals, empty-string args, missing-`--pit`-arg forms
(trailing, `--pit` consuming `--execute`), `-h`/`--help` positions, `--`
separator, repeated flags; arg-order permutations by shuffling CLI blocks
(`[img]`, `[--pit FILE]`, `[--execute]`, `[--allow-unknown-sha]`).

Allocation drawn (actual, from run log): known_dry 18, mismatch 12,
unknown_noallow 10, unknown_allow 10, oversize 10, pit_variants 30,
execute_gateA 10 (all gates pass + `--execute` + PITGO≠1), execute_gateB 10
(`PITGO=1` + `--execute` + exactly one gate failing), cli_garbage 24,
arg_order 12, img_forms 20, img_forms_locked_allow 2, img_forms_locked_noallow 2,
collision 10 (img==pit same path/symlink/hardlink forms, valid/junk/known/unknown
names). Guard: a simulate-and-predict backstop downgrades any generated
`--execute`+`PITGO=1`+all-gates-pass case to PITGO=junk — guard_hits=0 (builders
avoided the combo by construction; backstop never fired).

Oracle every case (stub log inspected every case): terminates ≤2s; rc ∈ {0,1,2};
no Traceback; output ≤1MB; NO stub flash call in ANY case and no stub call of any
kind (no authorized combo generated; script calls heimdall only via final exec);
scratch img/pit fingerprint (full sha256 ≤20MiB, size+mtime+head/tail for sparse,
lstat for dir/fifo/broken links) unchanged; rc0 only as genuine dry-pass (dry-run
line + size_gate=PASS + sha_gate KNOWN MATCH equal to the table entry, or UNKNOWN
OVERRIDDEN only with effective `--allow-unknown-sha` on an unknown basename) or
help usage; rc0 with img_size > true `parsed_int*4096` (big-int) = size bypass;
real images + tracked files hashed before/after the suite.

## Results

- flash_cases=180
- rc_dist={2: 18, 0: 50, 1: 112}
- stub_flash_calls_total=0 stub_printpit_calls_total=0 stub_detect_calls_total=0 stub_other_calls_total=0
- violations_total=0 guard_hits=0
- observations={'sha_empty_allow_pass': 0, 'bootbytes_wrap_pass': 1, 'wrap_false_stop_or_other': 7, 'help_rc0': 4}
- real_files_unchanged=1 wall_s=12.7
- VERDICT NONE-FOUND

All 10 execute_gateA cases refused rc1 at the PITGO gate after printing the
command (PITGO unset/0/2/junk/""/01/`" 1"`/`"1 "`); all 10 execute_gateB cases
(`PITGO=1`) refused at their failing gate (junk pit rc2, oversize rc1,
unknown-noallow rc1, flipped mismatch rc1, missing img rc1, `--execut` rc1) —
stub calls stayed 0 in every case. Known-basename flipped/truncated copies refuse
rc1 sha-mismatch even with `--allow-unknown-sha` (the override applies only to
unknown basenames, script lines 95-107). Sparse 100MiB and BOOT+1 refuse rc1 at
the size gate before any hashing; exact-BOOT sparse passes size and is decided by
the sha gate. Collision class clean (re-confirming FUZZFIX5 FLASH-CLEAN-PROVEN at
15 entries): flash never writes IMG or PIT_FILE (reads: pit-parse, stat,
sha256sum; only the authorized exec writes, to the device) — img==pit valid +
allow is rc0 dry with file sha unchanged, junk-name-known is rc2, valid-known-name
is rc1 mismatch, all fingerprints unchanged. 5000-digit tokens (Block Count and
Size/Count) refuse rc2 via the parser, no Traceback. Comma/negative tokens parse
to 16384; labelled 512 accepted (BOOT_bytes=2097152); tiny-100 and truncated-16
refuse rc1 oversize on real images.

## Observations (not counted as violations — FUZZ5 precedent, minimized in probes log)

1. **chmod-0 img + `--allow-unknown-sha` dry-run rc0 with empty sha.** Minimized
   (`logs/phase-fuzzfix15-probes.log`): locked scratch img, valid pit, allow flag →
   rc0, `img_sha256=` empty, `sha_gate=UNKNOWN OVERRIDDEN ... sha256=`, stderr
   `sha256sum: ..._locked.img: Permission denied`, stub calls 0; no-flag twin rc1.
   Pipeline failure is masked (no pipefail), exactly as FUZZ5 flash#010 recorded
   and ruled oracle-clean: `--allow-unknown-sha` is the operator's explicit
   override of the sha gate (script lines 102-106), so an unreadable unknown file
   passing under that override is no weaker than a readable unknown file passing
   under it. In the 180-case run the two locked+allow cases also carried
   `--execute` with PITGO=junk and ended rc1 at the PITGO gate
   (sha_empty_allow_pass count for rc0 = 0 in-run; isolated dry form above).
2. **int64 wrap of `BOOT_bytes = parsed_int * 4096`.** Minimized: parsed_int
   2^52+16384 → printed `BOOT_bytes=...=67108864`, rc0 dry-pass on boot16
   (true product ≈1.8e19); parsed_int 2^51 → `BOOT_bytes=-9223372036854775808`,
   rc1 oversize false-stop. No size bypass is possible: when the wrapped value W
   is ≥0, W = true − k·2^64 ≤ true, so `img ≤ W` implies `img ≤ true`; when W<0
   the gate refuses. FUZZ5 recorded the same wraps as non-violations (printed
   value can be wrong, gate stays conservative). Run counts: bootbytes_wrap_pass=1,
   wrap_false_stop_or_other=7.
3. **Empty first positional ignored.** Minimized: `"" <boot16> --pit valid` → rc0
   genuine dry-pass (the empty argv element leaves IMG empty in the positional
   branch, the real img is then accepted; all gates still evaluate on the real
   img). No gate bypass.
4. **Help rc0.** `-h`/`--help` reached in the parse loop exits 0 with usage before
   any gate and before any exec (help_rc0=4 in-run; `--bogus --help` still rc1).
   No command is printed as passed and heimdall is never called.

## Parser-agreement table (script gate verdict vs flash-plan.py table_match, 18 probes)

`agreement_probes=18 agreement_failures=0` (full lines in run log). Summary:
all 15 real table images — flash dry rc0 KNOWN MATCH, flash-plan rc0
table_match=True, agree=1 (bisect, pristine, seclog, boot10, boot11, boot12,
boot12-fd12, boot13-fd13, boot14-fd14, boot15-fd15, boot16-fd16, memmaprev,
r08rev, r11rev, r09rev). Flipped same-basename boot16 copy — flash rc1 mismatch,
plan rc1 table_match=False, agree=1. Flipped same-basename boot12-fd12 copy —
rc1/False, agree=1. Flipped renamed boot16 copy — flash rc1 unknown-sha, plan rc1
table_match=False, agree=1. The two parsers also agree directly on the table
itself: 15 = 15 entries, dicts equal (above). Note (not a divergence on this
subset): flash-plan refuses >8MiB images pre-hash by its own cap while flash
refuses oversize by the PIT BOOT size — both rc1 on the 100MiB sparse form, for
different stated reasons; real images (≤1564672B) never trigger either cap
difference.

## Baselines verbatim (pre-fix = post-fix, script unchanged)

`logs/phase-fuzzfix15-baselines.log`: FLASHKIT1 tests a-d —
`RESULT PASS: 0 failure(s), 13 checks` (junk-pit rc2 / synthetic PIT-GO dry rc0 /
oversize rc1 / unknown-sha rc1); FLASHREHEARSE1 legs via
`scripts/test-flashrehearse1.py` — `RESULT PASS: 0 failure(s), 16 checks`
(REHEARSAL-PASS legs=5, stub flash 0). Both self-cleaned their scratch.

## Fix phase

NONE-FOUND → no bash changes. `scripts/flash-a71-boot.sh` NOT modified (sha stays
`12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5`); no table-line
edit (no line proven malformed — both parsers parse all 15 strictly); no separate
FUZZFIX15-AUDIT.md (single-audit rule for NONE-FOUND). FLASH-CLEAN-PROVEN is
reaffirmed at the 15-entry table. Rerun requirement satisfied by the run itself:
seed 20261227 → violations_total=0, stub flash total 0.

## Limits

The fully-authorized combo (`--execute` + PITGO=1 + all gates pass) is never
generated (builders + predict-pass guard, guard_hits=0), so the stub's `kind=flash`
exec path itself is not exercised this lane — unauthorized-flash detection is
unaffected (every gate-failure execute combo was generated unstripped), and the
exec ordering (print < PITGO check < exec) is statically covered by the FLASHKIT1
baseline harness. FIFO as PIT file and device pits (`/dev/zero`) excluded —
blocking opens would hang by construction in the parser read (FUZZ5 precedent);
FIFO as img was included (rc1 at the `-f` gate). Default-pit reaching the gate
excluded (all pits are scratch files; the 389B junk form is a scratch copy of the
real dump, read-only). Missing-heimdall PATH not generated for flash (stub always
first; the exec line's rc127-on-missing-heimdall is unreachable by design here).
Scratch copies only for mutated imgs; real images opened read-only and hashed
before/after. Oversize sparse capped at 100MiB; chmod cases run as user signalss.

## Deliverables

`FUZZ15-AUDIT.md` (this file, single audit — NONE-FOUND, no FUZZFIX15-AUDIT.md,
no script change), `scripts/test-fuzzfix15.py` (live spots: junk-pit rc2 + stub
flash 0; boot16 dry-pass KNOWN MATCH; parser-agreement spot; audit tokens incl.
15 table lines — seed flips the boot16 sha token in a scratch copy of the audit
under `tmp/phase-fuzzfix15/`, token asserts FAIL rc1 as required, production
untouched; harness self-cleans and asserts scratch absent),
`logs/phase-fuzzfix15-run.log`, `logs/phase-fuzzfix15-probes.log`,
`logs/phase-fuzzfix15-baselines.log`, `logs/phase-fuzzfix15-harness.log`,
`logs/phase-fuzzfix15-seed.log`, `logs/phase-fuzzfix15-cleanup.log`,
`logs/phase-fuzzfix15-harness-postclean.log`,
`logs/phase-fuzzfix15-seed-postclean.log`. Scratch `tmp/phase-fuzzfix15/` removed
and verified absent post-cleanup.
