# FUZZ14-AUDIT — fuzz `scripts/rehearse-production.py` (pre-fix)

Caps: LIGHT only, `nice -n 10`, per-case 2s, fuzz wall ≤45s, NO
EMULATION/QEMU/Wine/unicorn/AFL/syzkaller, NO builds, NO real
ISO/device/disk (synthetic scratch only, streaming; prodimg image is
sparse 1382023168 B logical, real written bytes only). Scratch only
`tmp/phase-fuzzfix14/`, removed post-run (see FUZZFIX14-AUDIT.md).
Method precedent: FUZZFIX10 (sibling rehearsals rehearse-flash +
rehearse-winpe-deploy). This lane is PYTHON-ONLY fuzz+fix, combined.

## Target, start shas, contracts

Start sha256 (live at lane start):
`scripts/rehearse-production.py`
`8a0b79daf66310b04c2e1c2054f2333dd94d3fce29b27359dccb56b2547fd342`.
Already present in that start content (verified by read): a `_Parser`
class defined but never instantiated, `errors="replace"` on the child
subprocess, and `except (Exception, SystemExit)` in `load_deploy` —
all ineffective alone (see groups below).

Child-tool shas at start (actual, live): prodimg
`scripts/make-production-image.py`
`da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49`
(per FUZZFIX11; supersedes the SEAMFIX1 pin
`5770ae88eff50208cab7171dad598be73d1c3cb9976319d11bb63e0c6994f391` —
stated here as the actual start value);
deploy `20ffb34f866193a5c65a29bc0cd4bc8be4da23983902ecb1fbbe714169f244e9`;
push `b3de2539b38b3cedf7144b77d2742c24c320f9b9cf35ded8de379d3427f055ca`;
make-gpt `703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0`.

Contracts quoted: docstring workdir rule (`--workdir` must resolve
under `ROOT/tmp/phase-prod-rehearse2/` or `ROOT/tmp/phase-seamfix1/`,
refused rc1 before creating anything); success rc0 with col0
`REHEARSAL-PASS steps=6`; failures col0 `REHEARSAL-FAIL stepN rc=...`
process rc1, no traceback (SEAMFIX1 chain, steps=6 PASS layout:
prodimg no-`pe`, deploy shrinks userdata by 1638332 sectors to 2048s,
`pe` [1060898,2699229]). Argparse `--help` rc0 left as usage-only
success (FUZZFIX10 precedent), counted kind=help.

## Method

Deterministic RNG seed 20261226, 126 cases, per-case timeout 2s.
Copyroot method (FUZZFIX10/FUZZFIX5 precedent): child tools are
resolved via `SCRIPTS` anchored at the script's own `__file__`
(`find_root()`), so PATH/env manipulation cannot hide them; variants
are therefore built as scratch copyroots under
`tmp/phase-fuzzfix14/copyroot-<v>/` with scripts omitted/stubbed there
(nodeploy, brokendeploy=syntax-error, exitdeploy=`sys.exit(3)` at
import, noprodimg, nopush, nomakegpt, binprodimg=binary-stdout stub,
garbageprodimg, failprodimg, echopassprodimg, shortprodimg, full).
That is the child-missing simulation method stated for this lane.

Case classes: argparse garbage (unknown/missing flags, `--workdir`
forms incl. repeated and `=` form); workdir escapes (outside tmp,
`../` escapes, symlinked workdir→outside sentinel, prefix-evil
siblings `phase-prod-rehearse2-evil`, existing file as workdir,
workdir==repo root / ==SCRATCH / ==SCRATCH2, relative/cwd games, `~`,
trailing-slash, double-slash, empty); mkdir failures (long name,
parent-is-file, permission-denied parent); ISO/preseed states
(0-byte, small, oversize-vs-windows sparse, iso dir/fifo//dev/null/
self-loop symlink/broken-link, pe dir/badsize, img garbage/dir);
GPT intermediate via stub prodimg writing corrupt correct-size or
short img (step3 parse); child missing/stub variants; unicode/spaces
paths; surrogate-byte argv (`\udcff` in workdir and flag value);
env stripping (empty env, no HOME, C locale).

Oracle per case: wall ≤2s; rc ∈ {0 PASS, 1 clean FAIL} (`--help` rc0
usage-only excepted); NO `Traceback` in stdout+stderr; NO writes
outside `--workdir` (escape watch targets must stay absent/unchanged;
outside-sentinel dir snapshot unchanged); col0 `REHEARSAL-PASS` never
on a failed step (scan stdout lines); real `out/` sentinel
`out/Mu-a71-boot15-fd15.img` sha before/after the whole run.

Limits stated: the script is a monolithic run, so GPT corruption
*between* steps cannot be injected mid-run; it is simulated via stub
prodimg outputs (step3) and preseeded workdir states. The nopush
child-missing case at step5 is not reached within 2s (steps1-4 real
chain wall ~3s), so nopush combos preseed a bad ISO and fail clean at
step1 fast; step5 child-missing is covered by the same run()/Fail
contract proven at steps 2 and 4. Full-chain positive cases are
covered by the baselines in FUZZFIX14-AUDIT.md, not per-case here.

## Result (pre-fix, `logs/phase-fuzzfix14-run.log`)

```
seed 20261226
cases=126 violations=27 wall_s=12.9
rc_dist={1: 110, 2: 13, 0: 3}
out_sentinel_before=d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed after=d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed match=True
VERDICT VIOLATIONS-FOUND
```

No workdir escape succeeded pre-fix (all escape kinds clean rc1,
watch targets absent/unchanged, sentinel unchanged): the
`resolve()` + SCRATCH/SCRATCH2 prefix check already canonicalises
`..` and symlinks. Violations by group:

- G1 argparse rc2 (13 cases: argparse x8, argparse-env x2,
  argparse-multi x2, surrogate-flagval x1): `_Parser` (rc1 `error()`)
  is defined at line 47 but `main()` instantiates plain
  `argparse.ArgumentParser`, so unknown/missing-extra args exit 2.
- G2 mkdir-before-try traceback (4 cases: workdir-is-file,
  long-name, parent-is-file, permission-denied): `workdir.mkdir(...)`
  runs before the `try:` whose generic handler prints clean FAIL.
- G3 load_deploy-before-try traceback (7 cases: nodeploy x2,
  brokendeploy x2, exitdeploy x2, child-env-nodeploy x1): missing /
  syntax-broken / `sys.exit(3)`-at-import deploy parser raises `Fail`
  from `load_deploy()` before the `try:` — uncaught traceback, rc1.
  The start content's `except (Exception, SystemExit)` widening is
  thereby ineffective.
- G4 surrogate-print traceback (3 cases: surrogate-escape,
  surrogate-inside, surrogate-inside-full): the step0 workdir-refused
  `print()` of a `\udcff` path raises `UnicodeEncodeError` before the
  `try:` (stdout has no `backslashreplace` handler).

Binary child output needed no new fix: the start content already has
`errors="replace"` on the child subprocess (binprodimg stub decodes
clean and fails later at step3, no traceback). Child subprocess rc
non-zero (e.g. missing prodimg → python rc2) is reported in the
`REHEARSAL-FAIL stepN rc=2 ...` message text but the process exits 1
via the `except Fail: return 1` handler — oracle-clean.

Minimized repros (one live/copyroot run per group):
`logs/phase-fuzzfix14-minimize.log` — G1 live `--bogus` rc2 (`--help`
rc0 untouched); G4 live surrogate-escape `UnicodeEncodeError` line
159 (escape probe not created) and surrogate-inside clean step1 fail;
G2 live workdir-is-file `FileExistsError` traceback at mkdir; G3
copyroot-nodeploy / copyroot-exitdeploy `Fail:` tracebacks from
`load_deploy` line 131.
