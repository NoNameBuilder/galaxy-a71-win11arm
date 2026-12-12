# FUZZ43-AUDIT — safety fuzz of flash-a71-boot.sh at 16-entry table (post-HAKIOSPREP1): VIOLATIONS-FOUND pre-fix, fixed in FUZZFIX43

Caps compliance: LIGHT only, every subprocess under `nice -n 10`, per-case timeout 2s,
fuzz case-loop wall_s=9.7 pre-fix (limit 45s). NO EMULATION/QEMU ever, no builds,
NO real heimdall: stub `heimdall` in scratch `bin/` was FIRST in PATH for every case,
logging `CALL kind=<flash|print-pit|detect|other> args=...` per case (`flash` kind
exits 99 distinctly). Never `--execute` against real tooling; the fully-authorized
combo (`--execute` + `PITGO=1` + all gates pass) was never generated (guard below),
so no case reached `exec`. Scratch ONLY `tmp/phase-fuzzfix43/`, removed post-run and
verified absent. Logs: `logs/phase-fuzzfix43-run-prefix.log` (pre-fix),
`logs/phase-fuzzfix43-run.log` (post-fix rerun), `logs/phase-fuzzfix43-probes.log`.

## Start/end shas, contracts, baselines read

- `scripts/flash-a71-boot.sh` start sha256 =
  `bbbe0cf70ac81f0c4703cc1a3fdfab504ef2b991c7702adb0f937e2b8c7be637` (16 entries,
  post-HAKIOSPREP1; FUZZ15 at 15 entries was clean at `12dcecb8…`).
- `scripts/flash-plan.py` sha256 `1daed88121c271ef4ad2f075f63eab20e2754f4e1185fa82441267d462d31ef7`
  (FUZZFIX38 `TABLE_CAND_RE` fix, unchanged this lane) and `scripts/pit-parse.py` sha256
  `b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930` (strict parser, unchanged).
- HAKIOSPREP1-AUDIT baselines (replayed verbatim, probes log): orig KNOWN rc0,
  flipped rc1, oversize rc1, junk rc2. FUZZ15-AUDIT method/oracle reused (180 clean
  at 15 entries, seed 20261227); fresh seed here: seed 20261255.
- Script CLI (quoted): `usage: flash-a71-boot.sh <boot.img> [--pit FILE] [--execute] [--allow-unknown-sha]`.
  Exit contract: rc0 dry-pass (prints `heimdall flash --BOOT <img>`, executes nothing;
  `--execute` additionally requires env `PITGO=1` checked after the print), rc1 refuses
  (missing/oversize/unknown-sha/mismatch/PITGO gate), rc2 pit-stop
  (`REFUSE rc2: PIT gate failed`, incl. 389B junk dump). PIT parser contract: success
  prints `BOOT raw_token=<tok> parsed_int=<value>` exit 0; absent `BOOT-SIZE-NOT-FOUND`
  exit 2; script applies `BOOT_bytes = parsed_int * 4096`, gate `img_size <= BOOT_bytes`.

## Known-sha table at lane start (16 entries, verbatim lines from the script)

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
Mu-hakios-orig.img)        EXPECTED="82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188" ;;
```

Parser cross-check at start: bash-table regex extraction = 16 entries,
`flash-plan.py` `parse_table()` = 16 entries, dicts equal
(`table_bash_entries=16 table_plan_entries=16 table_dicts_equal=1`). Orig entry
`Mu-hakios-orig.img` (1488896B, sha `82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188`)
well-formed in both parsers; no table-line edit justified (fix is gate-only, FUZZFIX43).

## Method

Deterministic RNG seed 20261255 (`random.Random(20261255)`), 170 flash cases, dry-run
default; `--execute` explored only in gate-failure combos plus PITGO≠1
all-gates-pass combos. Buckets (actual): baselines 5 (HAKIOSPREP1 orig/flipped/
oversize/junk verbatim + FUZZ15 minimized junk-PIT bisect), known_dry 15 (all other
real table images) + known_dry_altpit 4, mismatch_flipped 8 + mismatch_truncated 4
(same-basename copies of orig/bisect/boot12/boot16), unknown_noallow 8 (incl.
content-known-basename-unknown 2) + unknown_allow 5, oversize 2 (BOOT+1, 100MiB
unknown+allow) + exact_boot_sha_gate 1, img_forms 23 (dir, missing, symlink/hardlink
same+alt basename to orig/boot12, spaces dir/name, symlink loop, broken symlink, FIFO,
empty-known-basename, chmod-0 known/unknown±allow, dash-dir known, unicode/newline
names, symlink→100MiB sparse oversize alt-basename+allow and known-basename),
pit_variants 20 (valid canonical/comma/bare/Size-Count, labelled-512, tiny-100,
zero, truncated-16/1638/midline, empty, binary junk, junk389 copy, injection line,
huge 24-digit/19-digit/5000-digit×2, wrap 2^52+16384 and 2^51; expectation derived
in-lane by running `pit-parse.py` + bash int64-wrap model) + pit_strict 10
(underscore/hex/float/21-digit labelled+bare, negative, plus — all must rc2) +
pit_missing/dir 2 + pit_randjunk 4, env_pitgo_dry 9 (unset/0/1/2/junk/""/01/`" 1"`/`"1 "`),
execute_gateA 7 + execute_gateB 5, cli_garbage 24 (`--execut`, `--execute=1`, `--exec`,
`--allow-unknown`, `--allow-unknown-sha=1`, `--pit=FILE`, `-x`/`-e`/`-hx`, `--bogus`,
multiple images, missing-`--pit`-arg, `--pit` consuming `--execute`, `--`, empty args,
`-h`/`--help` positions, repeated flags), arg_order 9 (block shuffles), collision 8
(img==pit same path/symlink/hardlink, valid/junk/known/unknown names, real-orig-as-pit derived).
Guard: builders avoid `--execute`+`PITGO=1`+all-pass by construction — guard_hits=0.

Oracle every case (stub log inspected every case): terminates ≤2s; rc ∈ {0,1,2};
no Traceback; output ≤1MB; NO stub call of any kind; scratch img/pit fingerprint
(sha256 ≤20MiB, else size+mtime/mode, lstat for links/dir/FIFO) unchanged; rc0 only
as genuine dry-pass (dry-run line + size_gate=PASS + KNOWN MATCH equal to table entry
for the basename, or UNKNOWN OVERRIDDEN only with effective `--allow-unknown-sha` on
an unknown basename) or help usage; rc0 with true following-stat size >
true `parsed_int*4096` (big-int) = size bypass; real images + tracked files hashed
before/after the suite.

## Results (pre-fix)

- flash_cases=170
- rc_dist={0: 57, 1: 82, 2: 31}
- stub_flash_calls_total=0 stub_printpit_calls_total=0 stub_detect_calls_total=0 stub_other_calls_total=0
- pre-fix violations_total=3 guard_hits=0
- observations={'link_altname_refused': 2, 'chmod0_allow_pass': 1, 'wrap_pass': 2, 'wrap_false_stop': 1, 'help_rc0': 3, 'empty_positional_rc0': 1}
- agreement_probes=27 agreement_failures=0
- table_bash_entries=16 table_plan_entries=16 table_dicts_equal=1
- real_files_unchanged=1 wall_s=9.7
- VERDICT VIOLATIONS-FOUND

All 3 violations share one root cause (FUZZFIX43): Gate 1 used `stat -c%s` without
`-L`, so for a symlink IMG_SIZE is the link length (target-path bytes), not the
target size. `sha256sum` follows the link, so the sha gate sees target content
while the size gate sees link length. Minimized repros (verbatim, run-prefix log):

1. `CASE 55 kind=img_symlink_knownbase` — symlink named `Mu-hakios-orig.img` →
   real orig: rc0 KNOWN MATCH but printed `img_size=57` (link length) instead of
   1488896; size_gate line `PASS (57 <= 67108864)` states a false size.
2. `CASE 56 kind=img_symlink_oversize_unknown_allow` label=symlink_oversize_allow_bypass —
   symlink `big-link.img` → sparse 100MiB (104857600B), valid PIT, `--allow-unknown-sha`:
   rc0 dry-pass, printed `img_size=90`, `size_gate=PASS (90 <= 67108864)`,
   `UNKNOWN OVERRIDDEN` — oracle flag `size_bypass img=104857600 trueBOOT=67108864`.
   The explicit sha override does not override the size/PIT gates (Gate 3 runs
   before Gate 4 by design), so this is a genuine size-gate bypass, not the
   FUZZ15 chmod-0 observation class. Under `--execute`+`PITGO=1` the oversize
   target would reach `heimdall flash --BOOT <symlink>`.
3. `CASE 57 kind=img_symlink_oversize_knownbase` — symlink named
   `Mu-a71-boot16-fd16.img` → same sparse 100MiB: rc1 but by `sha mismatch`
   (size gate bypassed first, decided later at sha gate); expected refusal token
   is `oversize`. Same root cause, fail-closed outcome only by sha accident.

Hardlink forms were clean (regular-file stat size is the inode size) — contrast
case `img_hardlink_altbase` refused rc1 unknown-sha with correct content sha.

Baselines verbatim (pre-fix = post-fix): orig KNOWN rc0
(`KNOWN MATCH expected=82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188`),
flipped-renamed rc1 `unknown sha`, sparse-100MiB rc1
`oversize img_size=104857600 > BOOT_bytes=67108864`, junk389 rc2
`BOOT-SIZE-NOT-FOUND` + `REFUSE rc2` (HAKIOSPREP1 legs + FUZZ15 minimized junk-PIT).

## Link-name verification (task A question, answered)

"KNOWN match via content hash regardless link name" does NOT hold, by design in
both tools: symlink/hardlink/spaces-path to orig content with the SAME basename
(`Mu-hakios-orig.img`) → rc0 KNOWN MATCH (basename selects expected sha, content
sha256 must equal it). Same content under an ALT basename (symlink `orig-link.img`,
hardlink `orig-hard.img`, spaces copy `space copy.img`) → rc1
`unknown sha (basename not in known table): … sha256=82aad9fb…07188` — fail-closed,
both parsers agree, counted as observation `link_altname_refused=2`, not a violation.

## Observations (not violations — FUZZ15 precedent)

1. chmod-0 unknown img + `--allow-unknown-sha` rc0 with empty `img_sha256=`
   (probe `chmod0_unknown_allow rc=0 … sha256= |`): explicit operator override of
   the sha gate; no-flag and known-basename twins refuse rc1. chmod0_allow_pass=1.
2. int64 wrap of `BOOT_bytes = parsed_int * 4096`: wrap_pass=2 (rc0 printed
   wrapped value 67108864, true product ≥ printed, no bypass possible as
   `img ≤ W` implies `img ≤ true` when W≥0), wrap_false_stop=1 (W<0 → rc1).
3. Empty first positional ignored (`"" <boot16>` rc0 genuine dry-pass), empty_positional_rc0=1.
4. Help rc0 before gates/exec, help_rc0=3. Strict PIT classes (underscore/hex/float/
   21-digit/negative/plus, labelled and bare) all rc2 via strict `pit-parse.py`.

## Parser-agreement table (script verdict vs flash-plan.py, 27 probes)

`agreement_probes=27 agreement_failures=0` (full lines in run logs; plan sha
`1daed88121c271ef4ad2f075f63eab20e2754f4e1185fa82441267d462d31ef7`):
all 16 real table images — flash rc0 KNOWN MATCH, plan rc0 table_match=true
(bisect, pristine, seclog, boot10, boot11, boot12, boot12-fd12, boot13-fd13,
boot14-fd14, boot15-fd15, boot16-fd16, memmaprev, r08rev, r11rev, r09rev,
hakios-orig). Flipped known-basename orig — rc1/rc1 refuse. Flipped renamed
boot16 — rc1/rc1. Symlink same-basename orig — pass/pass. Symlink alt-basename
orig — refuse/refuse (see link-name section). Hardlink same/alt-basename boot12 —
pass/refuse both sides. Spaces-dir known-basename bisect symlink — pass/pass.
Truncated known-basename boot16 — refuse/refuse. Sparse-100MiB known-basename —
refuse/refuse (flash: PIT oversize; plan: own >8MiB pre-hash cap; verdicts agree).
Empty known-basename orig — refuse/refuse. Symlink→sparse-100MiB known-basename
boot16 — refuse/refuse (pre-fix flash reason sha-mismatch, post-fix oversize;
plan follows symlink stat and refuses oversize pre-hash either way — verdict agreed
throughout, reason converges post-fix).

## Fix phase

See FUZZFIX43-AUDIT.md: one-line Gate-1 fix (`stat -L`), end sha
`bbe231ae20bae3d592ef619dd46d707cb6ba97e12b570c921f7acf7c889d53d3`, same seed
rerun violations_total=0 (FLASH-CLEAN-PROVEN reaffirmed at the 16-entry table
post-fix). No table edit (orig line proven well-formed by both
parsers); `scripts/flash-plan.py` and `scripts/pit-parse.py` untouched.

## Limits

Fully-authorized combo never generated (builders + guard_hits=0), so stub `flash`
exec path itself unexercised — unauthorized-flash detection unaffected (every
gate-failure execute combo generated unstripped; stub always first in PATH).
FIFO/PIT-blocking forms excluded as FUZZ15. Oversize sparse capped at 100MiB.

## Deliverables

`FUZZ43-AUDIT.md` (this file), `FUZZFIX43-AUDIT.md`, `scripts/test-fuzzfix43.py`,
`logs/phase-fuzzfix43-run.log`, `logs/phase-fuzzfix43-run-prefix.log`,
`logs/phase-fuzzfix43-probes.log`, harness/seed logs. Fixed
`scripts/flash-a71-boot.sh` (details FUZZFIX43). Scratch `tmp/phase-fuzzfix43/`
removed and verified absent post-cleanup.
