# VERIFY2 — `stage-drivers --verify` full-loop close (tas + fingertips + uke)

Lane VERIFY2 (host-only read-only checks + tmp fixtures, no device
ops, no git ops). No modifications to `vendor/` or `scripts/` except
deliverable harness `scripts/test-verify2.py`. Scratch only
`tmp/phase-verify2/`, deleted at lane end (and recreated/removed by
post-cleanup harness reruns).
Deliverables: this file, `scripts/test-verify2.py`,
`logs/phase-verify2-*.log`.

**Verdict: PASS.** Real vendor `--verify` rc0 (109 manifest INFs +
ignored fingertips), fixture with all three allowlisted stubs rc0,
unknown-extra control rc1, `validate.py` drivers PASS / iso FAIL sole,
live sha == `070ccd46…` (UKEINT post sha, all three allowlist entries).

## 1. Real vendor — PASS rc0, 109 INFs

Exact CLI from `UKEINT-AUDIT.md` (`--verify vendor/drivers
--manifest out/driver-manifest.json`, `logs/phase-ukeint-vendor-verify.log`):

```
$ python3 scripts/stage-drivers.py --verify vendor/drivers --manifest out/driver-manifest.json
  EXTRA-IGNORED fingertips556a/FingerTipS556A.inf (allowlisted tas256X_win/fingertips556a/uke_ufs)
VERIFY PASS: 109 INFs match /home/signalss/galaxy-a71-win11arm/out/driver-manifest.json hashes
rc=0
```

`logs/phase-verify2-real-verify.log`. 109 = manifest entries hashed.
Vendor state (`logs/phase-verify2-vendor-state.log`): `uke_ufs/` holds
only `README-STAGING.txt` (0 INFs — confirmed, so no uke line in real
output), `fingertips556a/` holds `FingerTipS556A.inf` (+ `.cat`/`.sys`,
the sole EXTRA-IGNORED), `tas256X_win/` absent. Total INFs on disk
= 110 (109 manifest + fingertips).

## 2. Fixture all-three + unknown control

Tmp drivers-dir (`tmp/phase-verify2/fixture-tree`, deleted):
1-entry Moorea-only manifest (`QcomPkg/qcomtest.inf`) + stubs
`tas256X_win/tas256X_win.inf` (`ACPI\TAS256X`),
`fingertips556a/FingerTipS556A.inf` (`ACPI\STFT556A`),
`uke_ufs/uke_ufs.inf` (`ACPI\QCOM24A5`, SCSIAdapter) — minimal INF
stubs per `test-ukeint.py` patterns. Live `--verify` rc0
(`logs/phase-verify2-fixture-verify.log`):

```
  EXTRA-IGNORED fingertips556a/FingerTipS556A.inf (allowlisted tas256X_win/fingertips556a/uke_ufs)
  EXTRA-IGNORED tas256X_win/tas256X_win.inf (allowlisted tas256X_win/fingertips556a/uke_ufs)
  EXTRA-IGNORED uke_ufs/uke_ufs.inf (allowlisted tas256X_win/fingertips556a/uke_ufs)
VERIFY PASS: 1 INFs match …/tmp/phase-verify2/fixture-manifest.json hashes
rc=0
```

Unknown-extra control (same + `UnknownPkg/unknown.inf`), rc1
(`logs/phase-verify2-control-unknown.log`):
`VERIFY FAIL: 1 mismatch(es)`, `EXTRA UnknownPkg/unknown.inf`,
all three `EXTRA-IGNORED` lines still printed. No bare `EXTRA` for
any allowlisted path in fixture runs.

## 3. validate.py — drivers PASS, iso FAIL sole

`python3 scripts/validate.py` → rc1 (`logs/phase-verify2-validate.log`):

```
PASS  drivers-present  …/vendor/drivers: 110 INFs
FAIL  iso-present  WIN11ARM_ISO unset (expected until user supplies ISO)
FAILURES: iso-present
```

Sole FAIL = `iso-present`. Note count: validate uses
`rglob("*.inf")` over the whole vendor tree (`scripts/validate.py:55`),
so 110 = 109 manifest INFs + ignored `FingerTipS556A.inf`; this differs
from the manifest-scoped 109 in §1 by design.

## 4. Live sha

`sha256sum scripts/stage-drivers.py` =
`070ccd46f3af7bd1695320f2f11d23d7493fad68747a72ad298c2365cd54949d`
== UKEINT post sha (`SHA_MATCH`, `logs/phase-verify2-sha.log`,
`logs/phase-verify2-cleanup.log`). `py_compile` live + harness rc0
(pycache in own scratch, `logs/phase-verify2-pycompile.log`).

## 5. Harness + seed

`scripts/test-verify2.py` (stdlib only, scratch
`tmp/phase-verify2/test` recreated per run, removed on exit): asserts
live sha/tokens (all three exact allowlist paths, `EXTRA-IGNORED`,
new suffix, `UKESTAGE`, old 2-entry line absent), live compiles,
vendor uke-no-INF + fingertips-INF present, real `--verify` PASS 109 +
fingertips ignored + no bare EXTRA, validate tokens (drivers PASS
with computed lowercase-glob count 110, iso FAIL sole), fixture
all-three PASS with each `EXTRA-IGNORED` line, unknown-extra FAIL,
seed sub-check, live untouched.

| Check | Result | Log |
|---|---|---|
| `scripts/test-verify2.py` | ALL PASS rc=0 | `phase-verify2-harness.log` |
| seed sub-check: tmp copy, uke entry reverted to 2-entry line → uke fixture | rc=1 `EXTRA uke_ufs/uke_ufs.inf` (harness PASS) | `phase-verify2-harness.log`, `phase-verify2-seed.log` |
| `--seed-only` (seeded script expected to PASS uke fixture) | rc=1 `SEED-ONLY RESULT: FAIL (expected: seeded verify rc=1 …)` | `phase-verify2-seed.log` |
| post-cleanup rerun `test-verify2.py` | ALL PASS rc=0 | `phase-verify2-harness-postcleanup.log` |
| post-cleanup `--seed-only` | rc=1 expected FAIL | `phase-verify2-seed-postcleanup.log` |

## Cleanup

`tmp/phase-verify2/` deleted; post-cleanup harness/seed reruns
recreate then remove their own scratch. Proof:
`logs/phase-verify2-cleanup.log` (`SCRATCH_ABSENT tmp/phase-verify2`,
live sha still `070ccd46…`, `uke_inf_count=0`, tas absent, fingertips
trio intact, no verify2/stage-driver pyc in `scripts/__pycache__`).

Logs: `logs/phase-verify2-{real-verify,fixture-verify,control-unknown,validate,vendor-state,sha,pycompile,harness,seed,harness-postcleanup,seed-postcleanup,cleanup}.log`
