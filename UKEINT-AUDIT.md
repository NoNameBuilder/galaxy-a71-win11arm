# UKEINT — land stage-drivers-ukefix patch on live stage-drivers.py

Lane UKEINT (host-only fixture tests, no device ops, no git ops).
Only live project file edited: `scripts/stage-drivers.py`.
Scratch `tmp/phase-ukeint/` only (fixtures), deleted at lane end.
Source spec: `acpi/UKESTAGE-AUDIT.md` §4, patch
`patches/stage-drivers-ukefix.patch` (exact-path allowlist addition
`uke_ufs/uke_ufs.inf` stacked on tas + fingertips entries in
`cmd_verify`; all other EXTRA still FAIL). Base: post-touchfix live
sha per `TOUCHINT-AUDIT.md`. Real-vendor `--verify` read-only only
(step 4); fixtures never touched `vendor/drivers`.

## Apply

| Item | Value |
|---|---|
| pre-patch live sha256 | `5471eb7cf50a22e2b7602ff591884784ae68deaa72bdb9d2c642f2285250e796` (== post-touchfix, `logs/phase-ukeint-pre.log`, `PRE_SHA_MATCH`) |
| backup | `tmp/phase-ukeint/backup/stage-drivers.py.pre` (deleted with scratch) |
| `patch -p1 -i patches/stage-drivers-ukefix.patch` | rc=0 (`logs/phase-ukeint-apply.log`) |
| post-patch live sha256 | `070ccd46f3af7bd1695320f2f11d23d7493fad68747a72ad298c2365cd54949d` (diff = exactly the patch hunks, in apply log) |
| `py_compile scripts/stage-drivers.py` (+ harness) | rc=0 (`logs/phase-ukeint-pycompile.log`, pycache in own scratch via `PYTHONPYCACHEPREFIX`) |

Changed lines (live :595-597, :607):

```python
# UKESTAGE: uke_ufs/uke_ufs.inf (ACPI\QCOM24A5) staged
# outside Moorea tree, Moorea manifest never lists it.
if rel in ("tas256X_win/tas256X_win.inf", "fingertips556a/FingerTipS556A.inf", "uke_ufs/uke_ufs.inf"):
```

`EXTRA-IGNORED` suffix widened to
`(allowlisted tas256X_win/fingertips556a/uke_ufs)`.

## Verify

| Check | Result | Log |
|---|---|---|
| fixture `uke_ufs/uke_ufs.inf` stub (`ACPI\QCOM24A5`, SCSIAdapter), Moorea-only manifest, live `--verify` | rc=0 `VERIFY PASS`, `EXTRA-IGNORED uke_ufs/uke_ufs.inf`, no bare EXTRA | `phase-ukeint-harness.log` |
| fixture `tas256X_win/tas256X_win.inf` stub alone, live `--verify` | rc=0 `VERIFY PASS`, `EXTRA-IGNORED tas256X_win/tas256X_win.inf` (prior allowlist intact) | `phase-ukeint-harness.log` |
| fixture `fingertips556a/FingerTipS556A.inf` stub alone, live `--verify` | rc=0 `VERIFY PASS`, `EXTRA-IGNORED fingertips556a/FingerTipS556A.inf` (prior allowlist intact) | `phase-ukeint-harness.log` |
| all three stubs together, live `--verify` | rc=0, all three `EXTRA-IGNORED` | `phase-ukeint-harness.log` |
| negative control: unknown-extra (`UnknownPkg/unknown.inf`) + all three stubs, live `--verify` | rc=1 `VERIFY FAIL`, `EXTRA UnknownPkg/unknown.inf` | `phase-ukeint-harness.log` |
| `scripts/test-wim-stage.py` (live) | ALL PASS rc=0 (incl. `test-production-image.py` regression) | `phase-ukeint-wimstage.log` |
| `scripts/test-ukeint.py` | ALL PASS rc=0 | `phase-ukeint-harness.log` |
| seed: tmp copy, uke entry reverted to 2-entry line → uke fixture | rc=1 `EXTRA uke_ufs/uke_ufs.inf` (harness PASS) | `phase-ukeint-harness.log` |
| post-cleanup rerun of `scripts/test-ukeint.py` | ALL PASS rc=0 | `phase-ukeint-harness-postcleanup.log` |
| real vendor read-only: `--verify vendor/drivers --manifest out/driver-manifest.json` | rc=0 `VERIFY PASS: 109 INFs match`, `EXTRA-IGNORED fingertips556a/FingerTipS556A.inf` (TOUCHVENDOR staged trio present); `uke_ufs/` holds only README placeholder (no INF yet), `tas256X_win/` absent — nothing else EXTRA | `phase-ukeint-vendor-verify.log` |

Harness `scripts/test-ukeint.py` (stdlib only): asserts post sha
`070ccd46…`, live tokens (`HWID_RE`/`--verify`/`cmd_verify`/`EXTRA`/
`EXTRA-IGNORED`/new suffix/all three exact allowlist paths/UKESTAGE
comment/new `if rel in (…)` line, old 2-entry line absent), patch-file
tokens, live compiles, uke fixture PASS, tas fixture PASS, fingertips
fixture PASS, all-three PASS, unknown-extra FAIL, seed-revert FAIL,
live untouched. Scratch recreated under `tmp/phase-ukeint/test` per
run. Fixtures never touched `vendor/drivers`.

## Cleanup

`tmp/phase-ukeint/` deleted; `tmp/phase-wimstage/` and
`tmp/phase-prodimg/` fixtures created by the mandated live
`test-wim-stage.py` run also deleted (regenerated per run; TOUCHINT
precedent). Our runs used `PYTHONPYCACHEPREFIX` in own scratch — no
new pyc in `scripts/__pycache__`. Proof: `logs/phase-ukeint-cleanup.log`
(all three scratch dirs absent, live sha still `070ccd46…`).
Post-cleanup harness PASS recorded before final scratch deletion.
