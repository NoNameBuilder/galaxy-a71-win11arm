# VERIFY3 — `stage-drivers --verify` final loop close (audio+mcfg integrated)

Lane VERIFY3 (host-only read-only checks + tmp fixtures, no device
ops, no git ops). No modifications to `vendor/` or existing
`scripts/` except deliverable harness `scripts/test-verify3.py`.
Scratch only `tmp/phase-verify3/`, deleted at lane end (and
recreated/removed by post-cleanup harness reruns).
Deliverables: this file, `scripts/test-verify3.py`,
`logs/phase-verify3-*.log`.

**Verdict: PASS (fresh-manifest loop) with one documented stale-manifest
discrepancy.** Live sha == `db6c118e…` (audio+mcfg integrated),
independent counts staged INF 109 (110 on disk − trio INF) /
`&SUBSYS_SEC07150` 20, trio hashes verbatim, fresh-manifest real
`--verify` rc0 PASS 109, fixture all-three rc0, unknown-extra rc1,
`validate.py` drivers PASS / iso FAIL sole. Discrepancy: no extant
manifest matches current vendor — MCFGINT's tmp manifest was deleted
with its scratch (rc1 missing) and `out/driver-manifest.json` predates
AUDINT/MCFGINT (rc1, exactly the 3 delta HASH-MISMATCHes). Loop closes
against a fresh tmp manifest built from current vendor, §2c.

## 1. Live sha — `db6c118e…` MATCH

`sha256sum scripts/stage-drivers.py` =
`db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`
== MCFGINT post-patch sha (`logs/phase-verify3-sha.log`, grep allowlist
suffix line :640; in-memory `compile()` of live script + harness OK,
rc0). Live script carries audio+mcfg step tokens in order
(`AUD_PATCH`/`MCFG_PATCH`, `aud_patch` before `mcfg_patch`, harness
`live-tokens`/`live-step-order-audio-before-mcfg`).

## 2. Real vendor — counts, trio, and three manifest outcomes

Independent counts (`logs/phase-verify3-counts.log`, stdlib decode
utf-16/utf-8 + sha256, no stage-drivers code):

| Measure | Value |
|---|---|
| INFs on disk (case-insensitive `.inf`) | **110** |
| Staged INFs (on-disk − 1 trio `FingerTipS556A.inf`) | **109** |
| `&SUBSYS_SEC07150` lines in vendor INFs (decoded grep) | **20** |
| `out/driver-manifest.json` entries / summary | 109 / patched 10, SEC 17, checklist 18 |

Delta INFs each carry exactly one SEC line (counts log verbatim):
`qcacsp7150.inf` (`ADSP…&DEV_1424&SUBSYS_SEC07150`),
`qcaudminiport_Extension7150.inf` (`AUDD…&DEV_142C&SUBSYS_SEC07150`),
`mcfg_subsys_ext7150.inf` (`ACPI…&DEV_141E&SUBSYS_SEC07150`) — the
AUDINT +2 and MCFGINT +1 over the SEC-17 baseline.

Trio + placeholder present, hashes == TOUCHVENDOR/MCFGINT §3
(prefixes in MCFGINT verdict, full hashes match):

| File | sha256 |
|---|---|
| `fingertips556a/FingerTipS556A.inf` | `9a13578d526205a1ea85c194dbd7b8af11926780264ffdf2a0e4e68626d536d9` |
| `fingertips556a/FingerTipS556A.sys` | `6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7` |
| `fingertips556a/fingertips556a.cat` | `2ac2e523bf2ac94af8b4c3bae66f8c0d509bf59aa6998a3c590e0687b1355052` |
| `uke_ufs/README-STAGING.txt` (only file) | `d045a3a25389eeddb06225e52251a7a51b1fe2badb45dd89f77d89aab24420d8` |

`tas256X_win/` absent in vendor; `uke_ufs/` README-only (0 INFs, so
no uke line in real output); sole EXTRA-IGNORED is fingertips.

### 2a. Exact MCFGINT §4 CLI — rc1 manifest missing

`--verify --out vendor/drivers --manifest tmp/phase-mcfgint/driver-manifest.json`
→ `FAIL: manifest missing: …/tmp/phase-mcfgint/driver-manifest.json`,
rc=1 (`logs/phase-verify3-real-verify-out.log`). That manifest lived
in MCFGINT scratch, deleted at that lane's cleanup; scratch here is
`tmp/phase-verify3/` only, so the literal path cannot PASS now.

### 2b. VERIFY2 CLI vs `out/` manifest — rc1, exactly 3 delta mismatches

```
$ python3 scripts/stage-drivers.py --verify vendor/drivers --manifest out/driver-manifest.json
  EXTRA-IGNORED fingertips556a/FingerTipS556A.inf (allowlisted tas256X_win/fingertips556a/uke_ufs)
VERIFY FAIL: 3 mismatch(es) in …/vendor/drivers vs …/out/driver-manifest.json
  HASH-MISMATCH Extensions/Audio/ACDB/qcacsp7150.inf
  HASH-MISMATCH Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf
  HASH-MISMATCH Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf
rc=1
```

No other mismatches, no bare EXTRA. The 3 are precisely the
audio (×2) + mcfg (×1) delta INFs; `out/` summary (patched 10,
SEC 17) is the pre-AUDINT/MCFGINT baseline, superseded for the live
tree. `out/driver-manifest.json` is stale — updating it was out of
scope (read-only lane, no vendor/scripts edits beyond harness).

### 2c. Fresh tmp manifest, MCFGINT CLI form — rc0 PASS 109

Fresh manifest (109 entries = staged INFs excl. trio, size+sha256
computed harness-independently, `tmp/phase-verify3/driver-manifest.json`,
deleted with scratch), exact MCFGINT form:

```
$ python3 scripts/stage-drivers.py --verify --out vendor/drivers --manifest tmp/phase-verify3/driver-manifest.json
  EXTRA-IGNORED fingertips556a/FingerTipS556A.inf (allowlisted tas256X_win/fingertips556a/uke_ufs)
VERIFY PASS: 109 INFs match …/tmp/phase-verify3/driver-manifest.json hashes
rc=0
```

`logs/phase-verify3-real-verify-fresh.log`; harness rebuilds its own
fresh manifest under `tmp/phase-verify3/test/` and re-verifies rc0
109 (`real-verify-fresh-pass-109`). Together with §2 counts/delta
SEC lines, vendor equals the AUDINT+MCFGINT restage; only manifest
artifacts are stale/missing as documented above.

## 3. Fixture all-three + unknown control

Tmp drivers-dir (`tmp/phase-verify3/fixture-tree`, deleted):
1-entry Moorea-only manifest (`QcomPkg/qcomtest.inf`) + stubs
`tas256X_win/tas256X_win.inf`, `fingertips556a/FingerTipS556A.inf`,
`uke_ufs/uke_ufs.inf`. Live `--verify` rc0
(`logs/phase-verify3-fixture-verify.log`): all three
`EXTRA-IGNORED` lines quoted, `VERIFY PASS: 1 INFs match …`, rc=0.

Unknown-extra control (same + `UnknownPkg/unknown.inf`), rc1
(`logs/phase-verify3-control-unknown.log`): `VERIFY FAIL: 1
mismatch(es)`, `EXTRA UnknownPkg/unknown.inf`, all three
`EXTRA-IGNORED` lines still printed, no bare `EXTRA` for any
allowlisted path in fixture runs.

## 4. validate.py — drivers PASS, iso FAIL sole

`python3 scripts/validate.py` → rc1 (`logs/phase-verify3-validate.log`):

```
PASS  drivers-present  …/vendor/drivers: 110 INFs
FAIL  iso-present  WIN11ARM_ISO unset (expected until user supplies ISO)
FAILURES: iso-present
```

Sole FAIL = `iso-present`. Note count: validate counts all INFs on
disk (110 = 109 staged + ignored `FingerTipS556A.inf`), differing
from the staged/manifest 109 in §2 by design.

## 5. Harness + seed

`scripts/test-verify3.py` (stdlib only, scratch
`tmp/phase-verify3/test` recreated per run, removed on exit): asserts
live sha/tokens (3-entry allowlist, `EXTRA-IGNORED`, suffix,
`UKESTAGE`, audio/mcfg tokens + order, old 2-entry line absent),
live compiles, vendor counts 110/109 + SEC 20 + 3 delta SEC lines,
trio+uke hashes, tas-absent/uke-no-INF, real `--verify` vs `out/`
rc1 exactly-3-delta + fingertips ignored, fresh-manifest `--verify`
rc0 PASS 109, validate tokens (drivers PASS 110, iso FAIL sole rc1),
fixture all-three PASS each `EXTRA-IGNORED`, unknown-extra FAIL,
seed sub-check, live untouched. Fixtures/verify read-only on vendor.

| Check | Result | Log |
|---|---|---|
| `scripts/test-verify3.py` | ALL PASS rc=0 | `phase-verify3-harness.log` |
| seed sub-check: tmp copy, uke entry reverted to 2-entry line → uke fixture | rc=1 `EXTRA uke_ufs/uke_ufs.inf` (harness PASS) | `phase-verify3-harness.log`, `phase-verify3-seed.log` |
| `--seed-only` (seeded script expected to PASS uke fixture) | rc=1 `SEED-ONLY RESULT: FAIL (expected: …)` | `phase-verify3-seed.log` |
| post-cleanup rerun `test-verify3.py` | ALL PASS rc=0 | `phase-verify3-harness-postcleanup.log` |
| post-cleanup `--seed-only` | rc=1 expected FAIL | `phase-verify3-seed-postcleanup.log` |

## Cleanup

`tmp/phase-verify3/` deleted; post-cleanup harness/seed reruns
recreate then remove their own scratch. Proof:
`logs/phase-verify3-cleanup.log` (`SCRATCH_ABSENT tmp/phase-verify3`,
live sha still `db6c118e…`, trio+uke hashes intact, tas absent, no
verify3/stage-driver pyc in `scripts/__pycache__`) and
`logs/phase-verify3-final-check.log` (scratch absent after
post-cleanup reruns, deliverables listed).

Logs: `logs/phase-verify3-{sha,counts,real-verify-out,real-verify-fresh,fixture-verify,control-unknown,validate,harness,seed,harness-postcleanup,seed-postcleanup,cleanup,final-check}.log`
