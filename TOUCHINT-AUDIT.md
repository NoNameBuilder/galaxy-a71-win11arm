# TOUCHINT — land stage-drivers-touchfix patch on live stage-drivers.py

Lane TOUCHINT (host-only fixture tests, no device ops, no git ops).
Only live project file edited: `scripts/stage-drivers.py`.
Scratch `tmp/phase-touchint/` only (fixtures), deleted at lane end.
Source spec: `acpi/TOUCHSTAGE-AUDIT.md` §3b, patch
`patches/stage-drivers-touchfix.patch` (one-line exact-path allowlist
`fingertips556a/FingerTipS556A.inf` stacked on the tas allowlist in
`cmd_verify`; all other EXTRA still FAIL). Pre-touchfix live sha per
`acpi/TASWIMINT-AUDIT.md`. Fixtures never touched `vendor/drivers`
(no `--verify` run on real vendor; sibling TOUCHVENDOR lane stages
the real trio concurrently).

## Apply

| Item | Value |
|---|---|
| pre-patch live sha256 | `01e368c6a3d828f9f1d1786a7714f697eab9a90e32d7ef3d8f1fe438a2e1ece3` (== TASWIMINT post, `logs/phase-touchint-pre.log`, `PRE_SHA_MATCH`) |
| backup | `tmp/phase-touchint/backup/stage-drivers.py.pre` (deleted with scratch) |
| `patch -p1 -i patches/stage-drivers-touchfix.patch` | rc=0 (`logs/phase-touchint-apply.log`) |
| post-patch live sha256 | `5471eb7cf50a22e2b7602ff591884784ae68deaa72bdb9d2c642f2285250e796` (computed from patched live file; diff = exactly the one patch line, in apply log) |
| `py_compile scripts/stage-drivers.py` (+ harness) | rc=0 (`logs/phase-touchint-pycompile.log`, pycache in own scratch via `PYTHONPYCACHEPREFIX`) |

Changed line (live :595):

```python
if rel in ("tas256X_win/tas256X_win.inf", "fingertips556a/FingerTipS556A.inf"):
```

## Verify

| Check | Result | Log |
|---|---|---|
| fixture `fingertips556a/FingerTipS556A.inf` stub, Moorea-only manifest, live `--verify` | rc=0 `VERIFY PASS`, `EXTRA-IGNORED fingertips556a/FingerTipS556A.inf`, no bare EXTRA | `phase-touchint-harness.log` |
| fixture `tas256X_win/tas256X_win.inf` stub alone, live `--verify` | rc=0 `VERIFY PASS`, `EXTRA-IGNORED tas256X_win/tas256X_win.inf` (prior allowlist intact) | `phase-touchint-harness.log` |
| both stubs together, live `--verify` | rc=0, both `EXTRA-IGNORED` | `phase-touchint-harness.log` |
| negative control: unknown-extra (`UnknownPkg/unknown.inf`) + both stubs, live `--verify` | rc=1 `VERIFY FAIL`, `EXTRA UnknownPkg/unknown.inf` | `phase-touchint-harness.log` |
| `scripts/test-wim-stage.py` (live) | ALL PASS rc=0 (incl. `test-production-image.py` regression) | `phase-touchint-wimstage.log` |
| `scripts/test-touchint.py` | ALL PASS rc=0 | `phase-touchint-harness.log` |
| seed: tmp copy, allowlist line/block removed → touch fixture | rc=1 `EXTRA fingertips556a/FingerTipS556A.inf` (harness PASS) | `phase-touchint-harness.log` |
| post-cleanup rerun of `scripts/test-touchint.py` | ALL PASS rc=0 | `phase-touchint-harness-postcleanup.log` |

Harness `scripts/test-touchint.py` (stdlib only): asserts post sha
`5471eb7c…`, live tokens (`HWID_RE`/`--verify`/`cmd_verify`/`EXTRA`/
`EXTRA-IGNORED`/both exact allowlist paths/new `if rel in (…)` line,
old tas-only line absent), patch-file tokens, live compiles, touch
fixture PASS, tas fixture PASS, both PASS, unknown-extra FAIL,
seed-removal FAIL, live untouched. Scratch recreated under
`tmp/phase-touchint/test` per run. `vendor/drivers` untouched by
this lane (fixtures in tmp only).

## Cleanup

`tmp/phase-touchint/` deleted; `tmp/phase-wimstage/` and
`tmp/phase-prodimg/` fixtures created by the mandated live
`test-wim-stage.py` run also deleted; our `make-gpt` pyc in
`scripts/__pycache__` removed (sibling pyc left). Proof:
`logs/phase-touchint-cleanup.log` (all three scratch dirs absent,
live sha still `5471eb7c…`). Post-cleanup harness PASS recorded
before final scratch deletion.
