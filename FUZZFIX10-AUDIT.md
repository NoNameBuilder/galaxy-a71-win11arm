# FUZZFIX10-AUDIT — fix FUZZ10 bugs in rehearse-flash.py + rehearse-winpe-deploy.py

Caps: LIGHT only, `nice -n 10`, per-case 2s, rerun wall ≤45s/target
(flash_wall_s=20.0 winpe_wall_s=21.0), NO EMULATION/QEMU/Wine/unicorn/
AFL/syzkaller, NO builds, NO real heimdall (stub flash 0 throughout),
synthetic GPTs only. Scratch only `tmp/phase-fuzzfix10/`, removed
post-run (see Harness). Deliverables only: this audit, FUZZ10-AUDIT.md,
`scripts/test-fuzzfix10.py`, `logs/phase-fuzzfix10-*.log`, fixed
`scripts/rehearse-flash.py`, fixed `scripts/rehearse-winpe-deploy.py`.

## Targets, pre-fix shas, contracts

Pre-fix sha256 (live at lane start, = FUZZ10 run start):
`scripts/rehearse-flash.py` `a3621a22c7728a68e906feb7466c70a4c47776715f062d4b2fa88406f0230fcb`;
`scripts/rehearse-winpe-deploy.py` `28e593e3490e306a4cb56cef444a48ea0178189be4cd40b9c404b6571de2a848`.

Contracts quoted (FUZZ10 oracle rc ∈ {0,1}): flash docstring `Exit: 0
REHEARSAL-PASS, 1 REHEARSAL-FAIL / REFUSE (clean, no traceback).` Winpe:
`REHEARSAL-PASS steps=5` rc0, failures `REHEARSAL-FAIL stepN ...` exits 1.
Argparse `--help` rc0 left untouched (usage-only success, FUZZFIX8 precedent).

## Fixes per group (minimal lines)

Flash (`scripts/rehearse-flash.py`, +8 lines, 3 lines modified):

- F1 argparse rc2 (18 cases) → rc1: added
  `class _Parser(argparse.ArgumentParser): def error(...): print_usage(stderr); exit(1, ...)`
  (6 lines incl. blanks) and `ap = _Parser(description=__doc__)`.
- F2 surrogate-print traceback (2 cases) → clean REFUSE rc1: at main()
  start `try: sys.stdout.reconfigure(errors="backslashreplace")` /
  `except Exception: pass` (2 lines). Refuse lines now render `\udcff`.
- F3 binary child output decode traceback (1 case): `run()` subprocess
  gains `errors="replace"` (1 line modified). Binary stub now decoded,
  leg1 proceeds, leg2 fails clean (pit-parse BOOT-SIZE-NOT-FOUND).
- F4 empty-img leg5 IndexError (1 case, fake children): `data[0] ^= 0xFF`
  → `if data: data[0] ^= 0xFF` (1 line modified).

Winpe (`scripts/rehearse-winpe-deploy.py`, git diff +13/-5):

- W1 argparse rc2 (17 cases) → rc1: same `_Parser` subclass (6 lines)
  and `ap = _Parser(...)`.
- W2 surrogate-print traceback (2 cases): same stdout
  `backslashreplace` reconfigure (2 lines) at main() start.
- W3 mkdir-before-try traceback (4 cases) + W4 load_deploy-before-try
  (4 cases): moved `workdir.mkdir(...)`, image/pe/iso assignment, and
  `dep = load_deploy()` inside the existing try (sentinels defined
  before try); STEP is still 0 there, so failures print clean
  `REHEARSAL-FAIL step0 rc=1 ...`. Also `load_deploy` handler widened
  `except (Exception, SystemExit)` (1 line) so a deploy script that
  sys.exit()s at import (case #096) becomes a clean Fail instead of a
  silent SystemExit escape. Winpe binary child *subprocess* outputs
  needed no change (already clean via the generic handler, cases
  #093-095,#097 pre-fix).

Minimized repros pre-fix: `logs/phase-fuzzfix10-minimize.log` (one live
run per group: flash `[]` rc2, surrogate workdir/img UnicodeEncodeError
lines 106/111, binary-stub decode traceback line 88/135, fake-child
empty-img leg5 traceback; winpe `--bogus` rc2, surrogate line 125,
workdir-is-file mkdir traceback line 128, missing-deploy traceback).
Post-fix minimized verify: `logs/phase-fuzzfix10-verify.log` — flash
`[]` rc=1 usage, `--help` rc=0, both surrogates clean REFUSE rc1
no-Traceback, binary stub clean leg2 fail rc1, fake-child empty img
`REHEARSAL-PASS legs=5` rc0 with stub flash count 0; winpe `--bogus`
rc=1, `--help` rc=0, surrogate clean REHEARSAL-FAIL step0 rc1.

## Rerun, same seed (logs/phase-fuzzfix10-rerun.log)

seed 20261221, same fuzzer/cases/oracle (copyroot rebuilt from fixed
scripts). Pre-fix was `logs/phase-fuzzfix10-run.log`
(`VERDICT VIOLATIONS-FOUND`):
`violations_flash_cases=22 violations_winpe_cases=27 violations_total_cases=49`.

```
flash_cases=116 winpe_cases=110 total_cases=226
violations_flash_cases=0 violations_winpe_cases=0 violations_total_cases=0
rc_dist rerun: flash {1: 92, 0: 24}, winpe {0: 22, 1: 88} (no rc2)
flash_wall_s=20.0 winpe_wall_s=21.0, max_case_s flash=0.646 winpe=0.613
stub_logs=58 stub_flash_total=0
VERDICT NONE-FOUND
```

## Baselines verbatim (official harnesses, fixed scripts)

- FLASHREHEARSE1 (`scripts/test-flashrehearse1.py`,
  `logs/phase-fuzzfix10-baseline-flashrehearse1.log`): legs1-5 live —
  `REHEARSAL-PASS legs=5 stub_printpit=1 stub_detect=1 stub_flash=0
  stub_other=0`; `RESULT PASS: 0 failure(s), 16 checks` (workdir-outside
  refuse rc1 incl. not-created, missing-img rc1 clean, img+script shas
  untouched, scratch `exists=False`).
- REHEARSE1 (`scripts/test-rehearse1.py`,
  `logs/phase-fuzzfix10-baseline-rehearse1.log`): 5/5 steps both fresh
  runs — `STEP1-PASS`..`STEP5-PASS`, `REHEARSAL-PASS steps=5`,
  `ENTRYTABLE-HASH sha256=15604720fdd3302374f782443dfc13d8af26c19443710604b5fae77e64971244`
  (identical to REHEARSE1-AUDIT.md, idempotence), rerun same workdir
  clean `REHEARSAL-FAIL step2` rc1 (pe exists), out/ workdir refused
  rc1 not created; `CHECKS 30 FAILURES 0 []`, `HARNESS-PASS`.

## New shas

- `scripts/rehearse-flash.py` sha256 `52a994d9343713030477e2a221f1fcaa620c4e7ec549419df392f3bef0d48e3d`
- `scripts/rehearse-winpe-deploy.py` sha256 `32f918bee2ecbd1b348bcda61a674ae1a59a2acaed305f400dca62e1c9e89d3a`
- `out/Mu-a71-boot15-fd15.img` unchanged
  `d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed`.

Counts token: `flash_cases=116 winpe_cases=110 total_cases=226`;
pre-fix `violations_flash_cases=22 violations_winpe_cases=27 violations_total_cases=49`;
post-fix `violations_flash_cases=0 violations_winpe_cases=0 violations_total_cases=0`.

## Harness

`scripts/test-fuzzfix10.py`: validates this audit + FUZZ10-AUDIT.md
tokens and the phase-fuzzfix10 logs; live spot checks — rehearse-flash
workdir-escape (`out/` probe) refused rc1 with no Traceback and nothing
created, rehearse-winpe truncated-GPT (1500B seeded disk.img in a
scratch copy vehicle) refused `REHEARSAL-FAIL step2` rc1 no Traceback;
both no-Traceback asserted. `--seed` flips the counts token
(`violations_total_cases=49`→`=0`) in a tmp copy — validation FAILs rc1
by design (`logs/phase-fuzzfix10-seed.log`); default run then requires
scratch absent and PASSes post-cleanup
(`logs/phase-fuzzfix10-harness-postclean.log`). Scratch
`tmp/phase-fuzzfix10/` removed and verified absent at lane end.
