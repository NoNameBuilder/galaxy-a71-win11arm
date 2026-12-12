# FUZZ33-AUDIT — fuzz `scripts/rehearse-winpe-deploy.py` (pre-fix report)

Caps: LIGHT only, `nice -n 10`, fuzz wall ≤45s (actual 38.4s), per-case
2s except 25 valid-chain/expected-pass cases at a stated 10s timeout
(the 2 valid controls plus expected-full-chain forms; all other cases
2s), NO EMULATION/QEMU, NO builds, NO real ISO/images (synthetic
sparse scratch only, written bytes ≪64MiB per image), children only on
scratch copies, real `out/` never written. Scratch only
`tmp/phase-fuzzfix33/`, removed post-run (see FUZZFIX33-AUDIT.md).
Fixes for every group below are in FUZZFIX33-AUDIT.md (same lane).

## Target, start shas, contracts

Start sha256 (live at lane start, = FUZZFIX10 end sha):
`scripts/rehearse-winpe-deploy.py`
`32f918bee2ecbd1b348bcda61a674ae1a59a2acaed305f400dca62e1c9e89d3a`
(already contained FUZZFIX10 W1–W4: `_Parser` rc1, stdout
`backslashreplace`, mkdir/load_deploy inside try,
`except (Exception, SystemExit)` in `load_deploy`).
Child shas at start (live): make-gpt
`8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff`,
deploy `b7f676dfbbcf8ed57da80f22c042e042a381b60f3b72e3236049f59c0363be7b`,
push `b3de2539b38b3cedf7144b77d2742c24c320f9b9cf35ded8de379d3427f055ca`,
prodimg `24ad2d4334c9c62850addd8477e066d7db62b2aa0c3c913211a6b1219690abb7`.
(push changed externally during this lane; see FUZZFIX33-AUDIT.md.)

Contracts quoted: workdir must resolve under `tmp/phase-rehearse1/`
(refused rc1 before creating anything: `/`, `ROOT/out/**`, outside);
success rc0 `REHEARSAL-PASS steps=5` (REHEARSE1-AUDIT 5 steps:
make-gpt → deploy → push → GPT re-parse → production dry-run plan);
failures `REHEARSAL-FAIL stepN rc=...` process rc1. Existing
`disk.img` in a reused workdir is not rebuilt (step1 notes it, later
steps judge it) — the preseed surface fuzzed in group C. Argparse
`--help`/`-h` rc0 left as usage-only success (FUZZFIX10 precedent).

## Method

Deterministic RNG seed 20261245 (`random.Random(20261245)`),
139 cases: A-arg-workdir 62, B-child 31, C-intermediate 37,
C-injected 7, valid 2. Copyroot method (FUZZFIX10/14 precedent):
all runs use scratch copies of the 5 chain scripts under
`tmp/phase-fuzzfix33/copyroot*` (script resolves ROOT from its own
path, so its scratch tree stays inside lane scratch; PATH/env
stripping cannot hide children). Child-missing/stub variants are
copyroots with a child omitted, made a directory, syntax-broken,
exit-at-import, binary, or lying (delegating fake deploy with real
`load_gpt`, echo-PASS, rc7, etc.). Removing copyroot `make-gpt.py`
is not isolable (`find_root` falls back to the real ROOT, whose
scratch rule then refuses the copyroot workdir clean at step0);
stated, with make-gpt dir/stub variants covering step1 instead.

Group C preseeds sparse extent-copies of master GPTs (pristine
1024MiB/ESP128 renamed, deployed, Windows-named, small/big/esp64
geometries) with truncations, CRC/signature flips, RNG flips, and
pe/iso/bak presets; the script's reuse design judges them at
steps 2–5. Mid-chain states (corrupt/truncate/evil-name *between*
steps, unreachable by preseed because the script is monolithic) use
scratch-copy rehearsal variants with a corruption snippet injected
after a STEP anchor — stated method, 7 cases.

Oracle per case: wall ≤ timeout (2s, or 10s for the 25
valid-chain/expected-pass cases above); rc ∈ {0 PASS only with
exactly the col0 `REHEARSAL-PASS steps=5` line, 1 only with a col0
`REHEARSAL-FAIL` or argparse `usage:` token} (`--help` rc0
usage-only excepted); NO `Traceback` in combined output; NO col0
`REHEARSAL-PASS…` line on any failed case; NO writes outside
`--workdir` (per-case watch sentinel, outside-image region sha for
link cases, escape-target absence); real `out/` sentinel sha
before/after the whole run.

## Result (pre-fix, `logs/phase-fuzzfix33-run.log`)

```
seed 20261245
cases=139 violations=10 wall_s=38.4
rc_dist={'0': 26, '1': 113}
violations_by_group={'C-intermediate': 3, 'A-arg-workdir': 6, 'C-injected': 1}
out_sentinel_before=d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed after=d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed match=True
max_case_s=0.882
real_scratch_exists_at_end=False
VERDICT VIOLATIONS-FOUND
```

Violations by group (minimized repros:
`logs/phase-fuzzfix33-minimize.log`):

- G1 `expanduser` traceback before try (1 case
  `arg-wd-tilde-nosuch`): `--workdir ~nosuchuser33/x` raises
  `RuntimeError: Could not determine home directory.` at
  `Path(...).expanduser().resolve()` (line 127 pre-fix), which runs
  before the try — raw Traceback, rc1, no clean token.
- G2 col0 PASS-token spoof via line-break chars (5 cases:
  `wd-newline-out`, `wd-cr-out`, `wd-newline-inside-corrupt`,
  `wd-cr-inside-corrupt`, `C-inj-evilname2`): a workdir name (or a
  GPT entry name printed at step4) containing `\n`/`\r` plus
  `REHEARSAL-PASS steps=5` splits printed lines, so failed runs
  (step0 refuse, step2 deploy fail, step4 entry mismatch) contain
  col0 `REHEARSAL-PASS…` lines, e.g.
  `REHEARSAL-PASS steps=5/disk.img` and
  `REHEARSAL-PASS steps=5 first=34 last=262177 sectors=262144`.
- G3 surrogate-inside child traceback (1 case `surr-inside`):
  bytes-argv workdir `…/surr-\udcff` inside scratch runs the chain,
  but child `make-gpt.py` crashes printing the surrogate path
  (`UnicodeEncodeError` at its line 75, unhandled there); the
  rehearsal converts it to a clean step1 FAIL, yet combined output
  contains a `Traceback` (quoted child output). Root cause in
  lane: rehearsal launches children with strict stdout encoding
  and no `errors=`/encoding protection.
- G4 preseeded `disk.img` link writes outside `--workdir` (3 cases:
  `C-img-symlink-outside`, `C-img-hardlink-outside`,
  `C-img-brokenlink`): all three reach `REHEARSAL-PASS steps=5`
  rc0 while mutating/creating the outside target (region sha
  changed; broken-link target file created in the case dir).
  `exists()` follows links, so a broken symlink is treated as
  "no image" and make-gpt creates its outside target; a symlink/
  hardlink to a pristine copy is patched+pushed outside.

Non-violations of note: no timeouts pre-fix; workdir escapes
(`/`, ROOT, copyroot `out/`, `../`, prefix-evil, symlink→outside,
loop, `~`, empty/`.` forms) all refused clean step0 with nothing
created; child-missing nodeploy/nopush/noprod and all corrupt/
binary/lying stubs clean `REHEARSAL-FAIL` rc1 process (subcommand
rc may appear in the token text, process rc is 1, FUZZ14
precedent); seeded GPT truncations/bad-CRC/pe-exists/
userdata-short clean step2 fails; real `out/` sentinel unchanged.

A first fuzzer run was discarded (fuzzer bugs only: swapped
python/script in the bytes-argv cases rc126, a shared `case-wd`
name colliding across cases, a racy real-scratch existence check
in the shared workspace, wall 48.9s over cap) and rerun after
fuzzer-only fixes — the counts above are the authoritative rerun
(FUZZ10 precedent).

## Limits

LIGHT Python-only fuzz; oracle above only. The script is
monolithic, so mid-chain corruption is simulated only via the
stated preseed reuse and injected scratch-copy variants. A lying
child that exits 0 without writing (fake prodimg) passes step5 by
design — rehearsal checks (dry-run wrote nothing) are the stated
contract, not child honesty. Broken-pipe (`stdout` closed) is not
in the case classes and no claim is made for it. Copy-vehicle
cases exercise copies of the 5 chain scripts under a scratch ROOT
(same code paths; real-script runs are the REHEARSE1 baselines).
