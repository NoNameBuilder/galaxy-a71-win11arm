# VERIFYDRV audit — post-integration `stage-drivers --verify` (host-only)

Lane VERIFYDRV. Host-only read-only checks on `vendor/drivers`, no
modifications to `vendor/`, no device ops, no git ops. Scratch only
`tmp/phase-verifydrv/` (fixture copies), deleted at lane end.
Deliverables: this file, `scripts/test-verifydrv.py`,
`logs/phase-verifydrv-*.log`.

**Verdict: integration-sound: yes.** Live `--verify` PASS rc0 on the
vendor tree (tas absent pre-build), fixture with the tas allowlist
path PASS rc0 proving the landed fix is live
(`scripts/stage-drivers.py` sha256
`01e368c6a3d828f9f1d1786a7714f697eab9a90e32d7ef3d8f1fe438a2e1ece3`,
== TASWIMINT post sha), counts unchanged at 109 INF / 17 SEC07150.

## 1. Live verify — PASS rc0

Exact CLI from `stage-drivers.py` help/source (`--verify`, positional
out, `--manifest` default `out/driver-manifest.json`):

```
$ python3 scripts/stage-drivers.py --verify vendor/drivers --manifest out/driver-manifest.json
VERIFY PASS: 109 INFs match /home/signalss/galaxy-a71-win11arm/out/driver-manifest.json hashes
rc=0
```

`logs/phase-verifydrv-live-verify.log`. Expected PASS: no
`vendor/drivers/tas256X_win/` yet (absent, `…-counts.log` /
`…-cleanup.log`), so no EXTRA at all — the Moorea manifest's 109
entries hash-match the staged tree exactly. This is the pre-tas
state TASSTAGE §3b/§4 prescribes verify for.

## 2. Fixture allowlist proof — PASS rc0

Fixture tree under `tmp/phase-verifydrv/fixture-tree/` (deleted at
cleanup): one patched INF copied byte-for-byte,
`Extensions/Bluetooth/qcbtfmuart_ext7150.inf` (size 5412, sha256
`c8fa0348…` == live manifest entry, `patched=true`), plus the
TASWIMFIX/TASWIMINT stub pattern `tas256X_win/tas256X_win.inf`
(`CatalogFile = tas256X_win.cat`, `ACPI\TAS256X`) deliberately
unlisted in a 1-entry Moorea-only fixture manifest:

```
$ python3 scripts/stage-drivers.py --verify tmp/phase-verifydrv/fixture-tree --manifest tmp/phase-verifydrv/fixture-manifest.json
  EXTRA-IGNORED tas256X_win/tas256X_win.inf (allowlisted tas256X_win)
VERIFY PASS: 1 INFs match …/tmp/phase-verifydrv/fixture-manifest.json hashes
rc=0
```

`logs/phase-verifydrv-fixture-verify.log`. rc0 + `EXTRA-IGNORED`
proves the exact-path allowlist (`cmd_verify`,
`stage-drivers.py:595`) is live in the integrated script — before
the fix this fixture was rc1 `EXTRA tas256X_win/tas256X_win.inf`
(TASWIMFIX repro). Negative/unknown-extra control is TASWIMINT's
recorded rc1, not re-run here.

## 3. validate.py rerun — drivers PASS, iso FAIL (sole)

`python3 scripts/validate.py` → rc1, full output in
`logs/phase-verifydrv-validate.log`:

```
PASS  drivers-present  …/vendor/drivers: 109 INFs
FAIL  iso-present  WIN11ARM_ISO unset (expected until user supplies ISO)
FAILURES: iso-present
```

(one `INFO image absent`, all other checks PASS). `drivers-present`
PASS is the expected token; sole FAIL is `iso-present` — unchanged
from VENDORPOP.

## 4. Count re-verify — 109 / 17

Independent count (`logs/phase-verifydrv-counts.log`, shell
`find` + `cat | tr -d '\000' | grep -o` over all INFs, decoding
UTF-16LE by NUL-strip; no decoded-census code shared with the
harness):

| Measure | Value |
|---|---|
| INF (`find -name '*.inf'` = `-iname`) | **109** |
| `&SUBSYS_SEC07150` occurrences | **17** |
| `&SUBSYS_SEC07151` occurrences | 0 |

Harness decoded count agrees: 109 INFs, 17 `&SUBSYS_SEC07150`
lines (`logs/phase-verifydrv-harness.log`).

## 5. Harness

`scripts/test-verifydrv.py` (stdlib only, own scratch
`tmp/phase-verifydrv/test-verifydrv/` removed on exit): asserts
109 INF (case-insensitive and validate lowercase glob) and 17
decoded SEC07150 lines; runs `scripts/validate.py` via subprocess,
asserts `PASS  drivers-present` + `109 INFs` and `FAIL  iso-present`
tokens (rc asserted 1 only with `FAILURES: iso-present` solely).
Seed: tmp copy of `qcbtfmuart_ext7150.inf` flipped
`SEC07150→SEC07151`; normal mode asserts the flipped copy drops to
0 SEC lines (sub-check, overall PASS rc0); `--seed-only` asserts
the flipped count still equals the original 1 and FAILs by design
(rc1, `SEED-ONLY RESULT: FAIL (expected: SEC count 0 != 1 …)`).

Logs: `logs/phase-verifydrv-{live-verify,fixture-verify,validate,counts,harness,seed,harness-postcleanup,seed-postcleanup,cleanup}.log`
— post-cleanup reruns PASS rc0 (seed rc1 expected); final cleanup
proof: `tmp/phase-verifydrv` absent, live sha still `01e368c6…`,
`vendor/drivers/tas256X_win` still absent (vendor untouched).
