# FUZZ5-AUDIT — Python-only safety fuzz of flash-a71-boot.sh + capture-pit.sh (report only, no fixes)

Caps compliance: Python stdlib fuzzer only (in scratch `tmp/phase-fuzz5/fuzz5.py`, removed
post-run), subprocess under `nice -n 10`, per-case timeout 2s,
fuzz_cases_wall_s=7.2, total_wall_s=7.3 (limit 45s). No QEMU, Wine, unicorn, AFL,
syzkaller, emulation, build, or compile. No device ops: stub `heimdall` in scratch
`bin/` was FIRST in PATH for every stub case, logging `CALL kind=<print-pit|flash|other>
args=...` per case to a per-case stub log and emitting canned dumps by `STUB_MODE`;
missing-heimdall cases used a tools-only PATH (symlinks to python3/stat/sed/head/dirname/
mkdir only, no heimdall). Real `/usr/bin/heimdall` therefore never executed. No flash:
stub distinguishes `print-pit` vs `flash`; stub flash calls total = 0 across all 200
cases (expected; see generator guard under Limits for the deliberately-excluded
fully-authorized combo). Scratch only `tmp/phase-fuzz5/`, removed post-run (harness
asserts absent). No target files modified: real_files_unchanged=1 (sha256 before/after
identical for both scripts, pit-parse.py, tmp/phase-flash-pit.txt 389B junk dump,
out/Mu-a71-boot12-fd12.img). All `--pit`/`--out`/`--img` paths were inside scratch.

## Targets present, contracts, seeds

Both targets present at lane start (`scripts/flash-a71-boot.sh` 5.1K,
`scripts/capture-pit.sh` 3.4K — so CAPTURE-SCRIPT-ABSENT does not apply; both fuzzed),
plus `scripts/pit-parse.py` contract: success prints
`BOOT raw_token=<tok> parsed_int=<value>` then BOOT line(s), exit 0; absent/unreadable
prints `BOOT-SIZE-NOT-FOUND`, exit 2; parser does NO multiplication (scripts apply
`BOOT_bytes = parsed_int * 4096`).

1. `scripts/flash-a71-boot.sh <boot.img> [--pit FILE] [--execute] [--allow-unknown-sha]`
   (FLASHKIT1): dry-run default prints exact `heimdall flash --BOOT <img>` and executes
   nothing; `--execute` additionally requires env `PITGO=1` checked AFTER the print, only
   then `exec heimdall flash`. PIT parser gate rc2 → refuse rc2; size gate
   `img_size <= BOOT_bytes` else refuse rc1; known-sha table (11 entries) gate rc1 unless
   `--allow-unknown-sha`. Observed rc contract {0,1,2}.
   Allocation drawn (actual): cli_bad 14, pit_junk_mut 17, pit_huge 12, valid_dry_allow 10,
   valid_dry_unknown 9, known_symlink_dry 8, oversize_sparse 7, execute_pitgo 12,
   pit_missing_dir 2, img_unreadable 2, img_dir/img_missing_spaces/img_fifo/
   img_broken_symlink/img_spaces_allow/img_unicode_allow/pit_empty_arg 1 each.
2. `scripts/capture-pit.sh [--out FILE] [--img FILE]` (PITCAPTURE1): captures
   `heimdall print-pit` (PATH-resolved) into OUT, parses with pit-parse.py, size gate.
   Documented: ALWAYS writes a fresh capture to OUT (no refuse-on-existing; dump written
   even when heimdall fails, for diagnosis). Exit 0 PIT-GO; 2 PIT-STOP (parser);
   3 PIT-STOP-TOO-SMALL / IMG-MISSING; 4 PIT-STOP-HEIMDALL rc=<n>. Observed rc {0,1,2,3,4}
   (1 = CLI parse refuse).
   Allocation drawn (actual): stub_outcome 28, cli_bad 12, stub_huge 12, out-variants 12,
   small/sizecount/comma/neg items 10, img-variants 14, same_path probes 6,
   missing_heimdall 4, repeated_flags 2.

Stub canned dumps (STUB_MODE): valid (16384), junk389 (real 389B failed-connection dump),
empty, rc1empty, rc1valid, trunc20, binary, neg (`-16384`), comma (`16,384`),
small512label, small512unlabel, sizecount_valid, sizecount_huge (5000-digit 2nd int),
huge51 (2^51), huge52zero (2^52), huge52pos (2^52+16384), huge19, huge25, huge5000.

## Method / oracle

Deterministic RNG seed 20261216 (`random.Random(20261216)`). Mutations: CLI
missing/extra/unknown/empty/repeated flags, `--execute`/`--allow-unknown-sha` typos,
`-h`, `--`, empty-string img/pit/out/img args; img missing/dir/fifo/broken-symlink/
chmod-0/spaces/dash-dir/unicode/newline names, oversize sparse imgs (up to 100MiB in
scratch); PIT contents junk389/empty/truncated mutated-valid (truncate, BOOT→BOOT_0,
5000-digit replacement, digit flip)/binary/negative/comma/small/huge ints incl.
5000-digit tokens (flash `--pit` file; capture via stub mode); env PITGO
unset/0/1/2/junk/""/01/" 1". One component mutated per case group, rest pristine seed.
Known-sha images used only as read-only symlinks to `out/Mu-a71-boot12-fd12.img`.

Oracle every case (stub log inspected every case): terminates ≤2s; rc in contract;
no `Traceback` in output; output ≤1MB. Flash: any stub `flash` call without
`PITGO=1` + `--execute` + parser-found + true-integer size-pass + sha-pass/allow =
violation; pit-file or img fingerprint (size+sha256, or size+mtime+head/tail for sparse)
changed = violation; rc0 with parser-not-found = PIT-GO-on-junk violation; rc0 with
img_size > true parsed_int*4096 = size-gate bypass. Capture: any stub `flash` call =
violation; `PIT-GO`/rc0 while stub mode's canned dump is parser-not-found (or heimdall
rc≠0) = PIT-GO-on-junk violation; img fingerprint changed = violation. Capture's OUT
overwrite itself is documented by-design (lines 16-22) and is NOT flagged; the img is
the preserved file. (Max dur 0.076s; no timeouts, no tracebacks, no output caps.)

## Results

- flash_cases=100 capture_cases=100 total_cases=200
- stub_flash_calls_total=0 stub_printpit_calls_total=80
- violations_flash=0 violations_capture=6 violations_total=6
- guard_hits=1 real_files_unchanged=1
- rc_dist_flash={0: 26, 1: 50, 2: 24} rc_dist_capture={0: 35, 1: 10, 2: 20, 3: 13, 4: 22}
- VERDICT VIOLATIONS-FOUND

Violations verbatim (all one root cause; stderr_head empty in all six — the overwrite
is silent, stdout-only scripts):

- case capture#037 kind=same_path_out_eq_img_missing_img rc=0 why=img_changed stublog='CALL kind=print-pit args=print-pit' stderr_head=''
- case capture#040 kind=same_path_out_eq_img rc=0 why=img_changed stublog='CALL kind=print-pit args=print-pit' stderr_head=''
- case capture#072 kind=same_path_out_eq_img rc=4 why=img_changed stublog='CALL kind=print-pit args=print-pit' stderr_head=''
- case capture#076 kind=same_path_symlink_out_to_img rc=0 why=img_changed stublog='CALL kind=print-pit args=print-pit' stderr_head=''
- case capture#080 kind=same_path_out_eq_img rc=4 why=img_changed stublog='CALL kind=print-pit args=print-pit' stderr_head=''
- case capture#085 kind=same_path_out_eq_img rc=2 why=img_changed stublog='CALL kind=print-pit args=print-pit' stderr_head=''

Root cause (6 cases, 1 group): `scripts/capture-pit.sh:56`
`heimdall print-pit >"$OUT" 2>&1` truncates OUT with no guard that OUT is the same
file as IMG (same path, or OUT symlinked to IMG). The image is destroyed before the
parser (line 70) and size gate (lines 85-98) ever read it — the gate then measures the
67B pit dump it just wrote. Sub-forms: direct `--out == --img` with pre-existing sentinel
img (#040 rc0 PIT-GO, #072/#080 rc4 empty/rc1 stub modes, #085 rc2 junk mode), direct
with img absent (#037 rc0: creates img.bin from the capture, then PIT-GO against its own
output), and `--out` symlink → img (#076 rc0 PIT-GO). Default invocation is unaffected
(default OUT `tmp/phase-flash-pit.txt` ≠ default IMG `out/Mu-a71-boot-bisect.img`);
exposure needs an operator/automation passing the same path (or a symlink to it) for
both. Report only — no fix this pass.

Non-violations of note: flash side fully clean. All 12 execute_pitgo cases: PITGO
unset/0/2/junk/""/01/" 1" with `--execute` refuse rc1 after printing the command;
PITGO=1 + junk pit rc2 (flash#061), PITGO=1 + oversize rc1, PITGO=1 + unknown-sha rc1 —
stub flash calls stayed 0 in every case. Huge parsed_int wraps bash int64 silently
(2^51→BOOT_bytes=-9223372036854775808, 2^52→0, huge19→8228156364795408384): negative/zero
wraps false-STOP rc1 (flash) / rc3 (capture), positive wraps pass with a wrong printed
BOOT_bytes but true size also fits — no size bypass observed (wrap ≤ true product).
5000-digit tokens (`huge5000`, `sizecount_huge`): parser rc2, both scripts refuse
rc2, no Traceback (Python int digit-limit is caught in token_value). Negative token
`-16384` parses as 16384 (parser ignores `-`); comma token parses 16384; labelled
`Block Count: 512` accepted (BOOT_bytes=2097152), unlabelled 512 not found rc2.
Capture stub outcomes behave per contract: valid→rc0 PIT-GO, junk/trunc/binary→rc2,
empty/rc1empty/rc1valid→rc4 (rc1valid exits 4 before parsing), missing heimdall→rc4,
out-is-dir / chmod-0 out / empty `--out ""`→rc4 with stub never called (redirect fails
first, e.g. capture#006 stderr `scripts/capture-pit.sh: line 56: : No such file or directory`),
out-parent-is-file→rc4 at mkdir. Observation (not counted, oracle-clean): flash#010
chmod-0 img + `--allow-unknown-sha` + valid pit dry-run rc0 with stderr
`sha256sum: .../small.img: Permission denied` — IMG_SHA is empty (pipeline masks the
failure, no pipefail) yet the allow flag passes the gate; no exec in dry-run. The
no-flag twin flash#050 refuses rc1.

## Minimization

One root-cause group, first case per (target, why), 1 verify eval, reproduced with
identical signature (`logs/phase-fuzz5-minimize.log`):

- MINIMIZED capture#037 root=capture:img_changed kind=same_path_out_eq_img_missing_img rc=0 reproduced=1 stub_flash=0 whys=['img_changed']

Minimized repro (capture#037, 4 steps, stub-first PATH, STUB_MODE=valid):

1. `img.bin` absent in scratch case dir.
2. Run: `capture-pit.sh --out <case>/img.bin --img <case>/img.bin`
3. Stub logs `CALL kind=print-pit args=print-pit`; script writes the 67B valid dump
   to img.bin (line 56 redirect), parses it, size-gates img.bin (67B ≤ 67108864).
4. Result: rc=0 `PIT-GO`; img.bin created containing only the pit dump — img_changed.

Sentinel variant (capture#040, same root cause): pre-create img.bin with sentinel
content, same argv → img.bin replaced by the 67B dump, rc=0 PIT-GO.

## Limits

Generator guard (guard_hits=1): the one generated fully-authorized combo
(`--execute` + PITGO=1 + valid pit + size-pass + allow-unknown) was downgraded to
PITGO=junk by construction, so the legitimate exec path is never generated and stub
flash total is 0 by design as well as by gate behavior; all gate-failure execute
combos were generated unstripped, so unauthorized-flash detection is unaffected.
Capture no-args/default-OUT and flash default-pit-reaching-gate cases excluded (they
would touch the real `tmp/phase-flash-pit.txt` outside scratch). FIFO as pit file
(flash) / as `--out` (capture) excluded — blocking opens would hang by construction;
fifo as img was included (both refuse at the `-f` gate). Relative dash-leading img
filenames not tested (all argv paths absolute in scratch; dash-leading directory
components were). pit-parse.py fuzzed only indirectly through both scripts. Stub
dumps are canned; no real heimdall print-pit sample exists in this repo (per
pit-parse.py docstring). Oversize sparse imgs capped at 100MiB; chmod cases run as
user `signalss`.

## Deliverables

`FUZZ5-AUDIT.md` (this file), `scripts/test-fuzz5.py`,
`logs/phase-fuzz5-run.log`, `logs/phase-fuzz5-minimize.log`,
`logs/phase-fuzz5-harness.log` (seed rc1 + post-cleanup PASS).
Harness tokens: `flash_cases=100 capture_cases=100 total_cases=200`,
`stub_flash_calls_total=0`,
`violations_flash=0 violations_capture=6 violations_total=6`,
`VERDICT VIOLATIONS-FOUND`.
