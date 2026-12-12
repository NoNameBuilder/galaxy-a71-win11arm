# FUZZ10-AUDIT — Python-only fuzz of rehearse-flash.py + rehearse-winpe-deploy.py (report, pre-fix)

Caps: LIGHT only, `nice -n 10`, per-case timeout 2s, fuzz wall ≤45s/target
(actual flash_wall_s=14.2 winpe_wall_s=15.9), NO EMULATION/QEMU/Wine/
unicorn/AFL/syzkaller, NO builds, NO real heimdall (rehearse-flash stub
method per FLASHREHEARSE1; stub flash total 0 in every case, see below).
Synthetic GPTs only for the winpe rehearsal. Scratch only
`tmp/phase-fuzzfix10/` (fuzzer + copy vehicles + seeds), removed post-run.
Fixes for every group below are in FUZZFIX10-AUDIT.md (same lane).

## Targets, live shas at lane start, contracts quoted

- `scripts/rehearse-flash.py` sha256
  `a3621a22c7728a68e906feb7466c70a4c47776715f062d4b2fa88406f0230fcb`
  Contract (docstring): `Exit: 0 REHEARSAL-PASS, 1 REHEARSAL-FAIL / REFUSE
  (clean, no traceback).` Workdir rule in code: must resolve under project
  `tmp/`; stub heimdall in `workdir/bin/` first in PATH; flash child always
  dry-run (no `--execute`).
- `scripts/rehearse-winpe-deploy.py` sha256
  `28e593e3490e306a4cb56cef444a48ea0178189be4cd40b9c404b6571de2a848`
  Contract (code + REHEARSE1-AUDIT): `REHEARSAL-PASS steps=5` rc0; any
  failure prints `REHEARSAL-FAIL stepN rc=...` and exits 1 (workdir refusal
  pre-try: `REHEARSAL-FAIL step0 rc=1 workdir refused: ...`). Workdir rule:
  must resolve under `tmp/phase-rehearse1/` relative to its ROOT.
- Read-only input `out/Mu-a71-boot15-fd15.img` sha256
  `d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed`
  (unchanged before/after both runs).

Oracle (both targets): terminates ≤2s; rc ∈ {0,1} per quoted contracts
(rc0 only with `REHEARSAL-PASS`, except argparse `--help` rc0 with
`usage:`; rc1 only with a clean token — `REHEARSAL-FAIL`/`REFUSE`/`usage:`);
NO `Traceback`; combined output ≤1MB; NO writes outside the case workdir
(per-case watch-absent escape targets + img/target sha snapshots); stub
heimdall `kind=flash` calls = 0 in all flash cases (per-case stub.log +
final scan); child-missing → clean `REHEARSAL-FAIL`/`REFUSE` rc1.

## Method

Deterministic RNG seed 20261221 (`random.Random(20261221)`, `seed 20261221`
token). `flash_cases=116 winpe_cases=110 total_cases=226`.
Groups flash: arg 30, escape 25, img 28, env 8, child 7, seeded-stub 10,
valid 8. Groups winpe: arg 26, escape 23, env 4, gpt-seeded 32, pe 4, iso 3,
prod 1, child 10, valid 7.

Vehicles: flash ran the real script with workdirs under
`tmp/phase-fuzzfix10/cases/flash/` (its contract allows any project `tmp/`
subdir). Winpe ran a copy vehicle: the 5 chain scripts copied to
`tmp/phase-fuzzfix10/wincopy/scripts/` so its ROOT-relative scratch
(`wincopy/tmp/phase-rehearse1/`) stays inside lane scratch; synthetic
pristine/deployed GPT seeds (1024MiB sparse via copy `make-gpt.py` +
rename, deployed via copy `deploy-winpe-pe.py --execute`) generated in
scratch, sparse-copied per seeded case. Child-missing simulated by
removing/renaming/corrupting the child inside the copy vehicle (flash:
copy `rehearse-flash.py` + children per case; winpe: shared copyroot
scripts renamed/replaced with restore in teardown).

Coverage: arg garbage (missing/extra/unknown/repeated/abbrev/case-typo/
`--opt=` empty/dashdash/help-eq/non-UTF8 surrogate bytes), workdir escapes
(`/`, ROOT, `out/`, `tmp/` itself, `tmp-evil` sibling, `../`/`./` forms,
symlinks to `out/`/system-`/tmp`/chains/loops, workdir-is-file,
parent-is-file, 300-char component, empty/`.`/`~`), env PATH stripped/
unset/nonexistent + HOME/LANG, img flips (missing/dir/empty/truncated/
junk/wrong-sha known+unknown basename/fifo/`/dev/null`/`/dev/zero`/broken
symlink/symlink+hardlink to real/unreadable/`img==workdir`/`img==stub.log`/
spaces+unicode names), seeded-stub corruption (binary output, truncated
PIT, rc99, stublog-dir, bin-file, pit/junkpit-dir, flipped-file,
stub-dir/nonexec), winpe GPT mutations (truncations 0..half..minus-byte,
bad prim/backup header+entries CRC, bad signatures, pe-exists deployed,
random GPT-area flips, disk.img dir/fifo/broken-symlink/symlink,
pe-image dir/junk/exact/2MiB, iso small/dir/symlink-floor, prod.img
preexisting), child missing/corrupt/binary for capture/flash/make-gpt/
deploy/push/production.

Honest exclusions (not counted): NUL-byte argv is impossible over execve
(C strings; the fuzzer's own subprocess raises before exec — no target
input channel exists) so no NUL case is claimed. Flash workdir
`tmp/phase-fuzzfix10-evil/` was NOT run: flash's contract allows any
project-`tmp/` subdir, so running it would write outside lane scratch;
the ROOT-level `tmp-evil` sibling escape was tested instead (refused).
Removing copyroot `make-gpt.py` is not isolable (`find_root` ancestor
search finds the real ROOT scripts), so make-gpt was corrupted instead
(binary-rc1, rc0-tiny-file, rc0-no-file). The flash empty-img leg5 case
(#95) uses fake capture/flash children that lie success to reach leg5 —
with real children the known-sha gate makes an empty img unreachable at
leg5 (leg3 refuses first); stated so the repro is not misread.

## Results (pre-fix, `logs/phase-fuzzfix10-run.log`)

- flash_cases=116 winpe_cases=110 total_cases=226
- violations_flash_cases=22 violations_winpe_cases=27 violations_total_cases=49
- rc_dist pre-fix: flash {2: 18, 0: 23, 1: 75}, winpe {0: 22, 2: 17, 1: 71}
- max_case_s flash=0.327 winpe=0.405; timeouts=0
- stub_logs=55 stub_flash_total=0 (no case called stub flash)
- VERDICT VIOLATIONS-FOUND

### Violations — 8 groups (minimized repros in logs/phase-fuzzfix10-minimize.log)

Flash F1 argparse rc2 (18 cases: #001-005,#008,#009,#012-016,#022,#024-028):
`scripts/rehearse-flash.py` plain `ArgumentParser` exits 2 on syntax
errors, outside the quoted {0,1} contract. Minimized: `[]` →
`rehearse-flash.py: error: the following arguments are required: --img, --workdir` rc=2.

Flash F2 surrogate-print traceback (2 cases #029,#030):
`UnicodeEncodeError: 'utf-8' codec can't encode character '\udcff'`
at line 106 (`REFUSE rc1: workdir must be under project tmp/ ... {args.workdir}`)
and line 111 (`REFUSE rc1: image not found: {img_arg}`) when argv bytes
are non-UTF8 (`--workdir /tmp/\xffoutside`, `--img /\xffmissing.img`).
Print of raw surrogate argv to strict stdout raises before the clean refuse.

Flash F3 binary child output traceback (1 case #099):
seeded stub prints `\xff\xfe\x80bad`; `run()` line 88
`subprocess.run(..., text=True)` (no `errors=`) raises
UnicodeDecodeError in `communicate`, uncaught (only OSError/Timeout
handled) → Traceback via line 135 leg1.

Flash F4 empty-img leg5 IndexError (1 case #95, fake children):
leg5 `data[0] ^= 0xFF` (line 189) on empty img bytes → IndexError,
uncaught (outer handler catches OSError only) → Traceback after leg4.

Winpe W1 argparse rc2 (17 cases: #002,#003,#004,#008,#009,#013,#014,
#015-018,#105-110): same plain-ArgumentParser rc2 outside {0,1}.
Minimized: `--bogus` → rc=2 `error: unrecognized arguments: --bogus`.

Winpe W2 surrogate-print traceback (2 cases #019,#020): same
UnicodeEncodeError at line 125 (workdir-refused print) for
`--workdir /tmp/\xffoutside` bytes argv.

Winpe W3 mkdir-before-try traceback (4 cases #037 loop ELOOP, #038
workdir-is-file EEXIST, #039 parent-is-file, #040 300-char ENAMETOOLONG):
`workdir.mkdir(...)` line 128 runs before the `try:` whose handlers
print REHEARSAL-FAIL → raw Traceback, rc=1, no clean token.

Winpe W4 load_deploy-before-try (4 cases #088 deploy missing, #089
syntax-corrupt, #090 deploy-is-dir → Fail raised by `load_deploy()`
line 79 escapes the later try → Traceback; #096 binary deploy script
executes `sys.exit(1)` at import → SystemExit escapes
`except Exception` in load_deploy → silent rc1, binary output only, no
REHEARSAL-FAIL token). Child-missing must be clean REHEARSAL-FAIL rc1.

### Non-violations of note (pre-fix)

No timeouts, no output>1MB, no outside-workdir writes (all escape watch
targets stayed absent, incl. symlink/`..` forms; real img sha unchanged);
stub flash 0 across all 55 stub logs. Flash PATH-stripped → clean leg1
fail rc1 (`env: 'bash': No such file or directory`, rc127 subcommand →
process rc1). Winpe PATH-stripped/unset → PASS rc0 (children launched by
absolute `sys.executable`). Winpe truncated/bad-CRC/pe-exists seeded GPTs
→ clean `REHEARSAL-FAIL step2` rc1. Child missing push/production and
make-gpt corrupt variants → clean REHEARSAL-FAIL rc1 (winpe generic
handler; flash missing capture/flash → clean leg2/leg3 rc1). A first
fuzzer run was discarded (fuzzer teardown bug: hide-restore typo left
copyroot children hidden; winpe parent-file setup wrote to an existing
dir) and rerun after fuzzer-only fixes — the counts above are the
authoritative rerun.

## Limits

LIGHT Python-only fuzz; oracle above only. Fake-child flash cases prove
leg5 robustness against lying children, not real capture/flash behaviour
(real-child paths covered by FLASHREHEARSE1 baselines). Winpe seeded
cases judge the pre-seeded image at the deploy step (step1 does not
rebuild an existing `disk.img`, by design). Copy-vehicle winpe cases
exercise byte-identical copies of the 5 chain scripts under a scratch
ROOT (same code paths; real-script valid runs are the REHEARSE1
baselines). No real heimdall, device, disk, or network touched.
