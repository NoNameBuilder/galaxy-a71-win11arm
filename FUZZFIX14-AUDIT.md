# FUZZFIX14-AUDIT — fix FUZZ14 bugs in `scripts/rehearse-production.py`

Caps: LIGHT only, `nice -n 10`, per-case 2s, rerun wall ≤45s
(rerun_wall_s=11.8), NO EMULATION/QEMU/Wine/unicorn/AFL/syzkaller,
NO builds, NO real ISO/device/disk (synthetic scratch only). Scratch
only `tmp/phase-fuzzfix14/`, removed post-run (see Harness).
Deliverables only: this audit, FUZZ14-AUDIT.md,
`scripts/test-fuzzfix14.py`, `logs/phase-fuzzfix14-*.log`, fixed
`scripts/rehearse-production.py`.

## Target, start/end shas, contracts

Start sha256: `8a0b79daf66310b04c2e1c2054f2333dd94d3fce29b27359dccb56b2547fd342`
(live at lane start; already contained a defined-but-unused `_Parser`
class, child `errors="replace"`, and `except (Exception, SystemExit)`
in `load_deploy` — see FUZZ14-AUDIT.md).
End sha256 (fixed):
`6d7a5be69734a5ed4b1f5193f8aa25651ca9c93644797239c21d666a1bc63f6f`.
prodimg `scripts/make-production-image.py` actual at start and end:
`da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49`
(per FUZZFIX11; supersedes SEAMFIX1's `5770ae88…` pin — unchanged by
this lane), deploy `20ffb34f…`, push `b3de2539…` (read-only use).

Contracts: workdir rule and `REHEARSAL-PASS steps=6` / col0
`REHEARSAL-FAIL stepN` rc1 as quoted in FUZZ14-AUDIT.md. No workdir
escape was found (canonicalising `resolve()` + prefix check held for
`..`, symlink, prefix-evil, `~`, eq/trailing/double-slash forms), so
no inode/canonicalise change was needed — minimal-fix rule.

## Fixes per group (minimal lines, mirror FUZZFIX10 W1-W4)

`scripts/rehearse-production.py` vs start sha (+4 lines moved/added,
1 line modified; pre-existing `_Parser` class, `errors="replace"`,
`SystemExit` catch left as-is and made effective):

- F1/G1 argparse rc2 (13 cases) → rc1: instantiate the existing
  parser class — `ap = argparse.ArgumentParser(...)` →
  `ap = _Parser(description=__doc__)` (1 line modified, line 153).
  Unknown/missing/extra args now exit 1 via `_Parser.error`;
  `--help` still rc0.
- F2/G4 surrogate-print traceback (3 cases) → clean step0 FAIL rc1:
  at `main()` start, before parsing,
  `try: sys.stdout.reconfigure(errors="backslashreplace")` /
  `except Exception: pass` (2 lines added, lines 151-152). Refused
  workdir lines now render `\udcff` literally.
- F3/G2+G3 mkdir/load-before-try tracebacks (11 cases) → clean
  `REHEARSAL-FAIL step0 rc=1`: moved `workdir.mkdir(parents=True,
  exist_ok=True)` and `dep = load_deploy()` inside the existing
  `try:` (lines 165-166; the two lines moved, none added). STEP is
  still 0 there, so mkdir `OSError`s hit the generic clean handler
  and `load_deploy` `Fail`s (missing, syntax-broken, or
  `sys.exit(3)`-at-import deploy — now caught by the pre-existing
  `except (Exception, SystemExit)`) hit the `except Fail` handler.

Minimized repros pre-fix: `logs/phase-fuzzfix14-minimize.log`
(G1 `--bogus` rc2; G4 surrogate-escape `UnicodeEncodeError` line 159;
G2 workdir-is-file mkdir traceback; G3 nodeploy/exitdeploy `Fail:`
tracebacks). Post-fix minimized verify:
`logs/phase-fuzzfix14-verify.log` — `--bogus` rc1, `--help` rc0,
surrogate-escape clean `REHEARSAL-FAIL step0 rc=1 ... \udcff` with
probe not created, surrogate-inside clean step2 fail, workdir-is-file
clean `REHEARSAL-FAIL step0 rc=1 clean error ... [Errno 17]`,
nodeploy/exitdeploy clean `REHEARSAL-FAIL step0 rc=1 cannot import
GPT parser ...`, binary-stub and missing-prodimg children clean
step3/step2 fails; all `has_traceback=False`.

## Rerun, same seed (logs/phase-fuzzfix14-rerun.log)

seed 20261226, same fuzzer/cases/oracle (copyroots rebuilt from fixed
script). Pre-fix was `logs/phase-fuzzfix14-run.log`:
`cases=126 violations=27`, `VERDICT VIOLATIONS-FOUND`.

```
cases=126 violations=0 wall_s=11.8
rc_dist={1: 123, 0: 3} (rc2 gone; rc0 = --help usage-only x3)
out_sentinel_before=d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed after=d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed match=True
VERDICT NONE-FOUND
```

## Baselines verbatim (fixed script)

- SEAMFIX1 chain fresh (`logs/phase-fuzzfix14-baseline-chain.log`,
  wall 3.1s): rc0, verbatim tail
  `ENTRY idx=2 name=userdata first=1058850 last=1060897 sectors=2048`,
  `ENTRY idx=3 name=pe first=1060898 last=2699229 sectors=1638332`,
  `STEP6-PASS rc=0 final GPT table printed, matches plan`,
  `REHEARSAL-PASS steps=6`.
- `scripts/test-prod-rehearse2.py`
  (`logs/phase-fuzzfix14-baseline-prod-rehearse2.log`, wall 6.4s):
  `VERDICT mode=PASS`, rerun clean `REHEARSAL-FAIL step2` rc1,
  outside-tmp workdir refused rc1 not created, `CHECKS 38 FAILURES 0 []`,
  `HARNESS-PASS`.

## New shas

- `scripts/rehearse-production.py` sha256
  `6d7a5be69734a5ed4b1f5193f8aa25651ca9c93644797239c21d666a1bc63f6f`
- `scripts/make-production-image.py` unchanged
  `da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49`
- `out/Mu-a71-boot15-fd15.img` unchanged
  `d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed`.

Counts token: `cases=126 violations=27` pre-fix;
`cases=126 violations=0` post-fix rerun, rerun_wall_s=11.8.

## Harness

`scripts/test-fuzzfix14.py`: validates this audit + FUZZ14-AUDIT.md
tokens and the phase-fuzzfix14 logs; live spot checks — workdir-escape
(real `out/` probe) refused rc1 step0 no Traceback nothing created;
child-missing deploy clean FAIL step0 rc1 no Traceback via a scratch
copyroot vehicle (method: children resolve via the script's own
`SCRIPTS` path, so PATH manipulation cannot hide them — the copy
omits `deploy-winpe-pe.py`); fresh chain rc0 `REHEARSAL-PASS steps=6`
token (chain wall ~3s of the ≤60s harness budget, printed by the
harness). `--seed` flips the pre-fix counts token
(`cases=126 violations=27`→`=0`) in a tmp copy — validation FAILs rc1
by design (`logs/phase-fuzzfix14-seed.log`); default run then requires
scratch absent and PASSes post-cleanup
(`logs/phase-fuzzfix14-harness-postclean.log`). Scratch
`tmp/phase-fuzzfix14/` removed and verified absent at lane end.
