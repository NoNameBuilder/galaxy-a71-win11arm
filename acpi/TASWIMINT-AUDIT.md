# TASWIMINT — land wim-stage-tasfix patch on live stage-drivers.py

Lane TASWIMINT (host-only fixture tests, no device ops, no git ops).
Only live project file edited: `scripts/stage-drivers.py`.
Scratch `tmp/phase-taswimint/` only (fixtures), deleted at lane end.
Source spec: `acpi/TASWIMFIX-AUDIT.md`, patch `patches/wim-stage-tasfix.patch`
(fix B: exact-path allowlist `tas256X_win/tas256X_win.inf` in `cmd_verify`;
all other EXTRA still FAIL). Fixtures never touched `vendor/drivers`.

## Apply

| Item | Value |
|---|---|
| pre-patch live sha256 | `5eddbd192f2779af28d8a199ac0136557c2dc3c82079bc687fd57b6438c26568` (== audit pre, `logs/phase-taswimint-pre.log`) |
| backup | `tmp/phase-taswimint/backup/stage-drivers.py.pre` (deleted with scratch) |
| `patch -p1 -i patches/wim-stage-tasfix.patch` | rc=0 (`logs/phase-taswimint-apply.log`) |
| post-patch live sha256 | `01e368c6a3d828f9f1d1786a7714f697eab9a90e32d7ef3d8f1fe438a2e1ece3` (== audit post) |
| `py_compile scripts/stage-drivers.py` | rc=0 (`logs/phase-taswimint-pycompile.log`, pycache in own scratch) |

Note (from TASWIMFIX §3, out of this lane's edit scope):
`scripts/test-prodimg.py` pins the pre sha `5eddbd19…`; landing changes
it to `01e368c6…`, so that one expected pin needs updating by its owner.
Not edited here (lane scope: only `scripts/stage-drivers.py`).
`test-wim-stage.py` regression uses `test-production-image.py`, unaffected.

## Verify

| Check | Result | Log |
|---|---|---|
| fixture tas stub INF, Moorea-only manifest, live `--verify` | rc=0 `VERIFY PASS`, `EXTRA-IGNORED tas256X_win/tas256X_win.inf (allowlisted tas256X_win)`, no bare EXTRA | `phase-taswimint-fixture-tas.log`, `phase-taswimint-harness.log` |
| negative control: unknown-extra dir (`UnknownPkg/unknown.inf`), live `--verify` | rc=1 `EXTRA UnknownPkg/unknown.inf` | `phase-taswimint-fixture-unknown.log`, `phase-taswimint-harness.log` |
| `scripts/test-wim-stage.py` (live) | ALL PASS rc=0 (incl. `test-production-image.py` regression) | `phase-taswimint-wimstage.log` |
| `scripts/test-taswimint.py` | ALL PASS rc=0 | `phase-taswimint-harness.log` |
| seed: tmp copy, allowlist if-line/branch removed → tas fixture | rc=1 `EXTRA tas256X_win/tas256X_win.inf` (harness PASS) | `phase-taswimint-harness.log` |
| post-cleanup rerun of `scripts/test-taswimint.py` | ALL PASS rc=0 | `phase-taswimint-harness-postcleanup.log` |

Harness `scripts/test-taswimint.py` (stdlib only): asserts post sha,
live tokens (`HWID_RE`/`--verify`/`cmd_verify`/`EXTRA`/
`tas256X_win/tas256X_win.inf`/`EXTRA-IGNORED`), live compiles, tas
fixture PASS, unknown-extra FAIL, seed-removal FAIL, live untouched.
Scratch recreated under `tmp/phase-taswimint/test` per run.

## Cleanup

`tmp/phase-taswimint/` deleted; `tmp/phase-wimstage/` and
`tmp/phase-prodimg/` fixtures created by the mandated live
`test-wim-stage.py` run also deleted; `scripts/__pycache__` removed.
Proof: `logs/phase-taswimint-cleanup.log` (all three absent, live
sha still `01e368c6…`). Post-cleanup harness PASS recorded before
final scratch deletion.
