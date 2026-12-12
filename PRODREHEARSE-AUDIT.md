# PRODREHEARSE audit — production-image rehearsal rerun post-manifest-refresh (host-only)

Lane PRODREHEARSE. Host-only harness runs (existing test scripts, tmp
fixtures only), no ISO, no device ops, no git ops, no live script/vendor
edits. Scratch only `tmp/phase-prodreh/` plus subprocess harnesses' own
hardcoded `tmp/phase-{wimstage,prodimg,prodimg2,preinj}/test` dirs, all
removed at lane end / by harness exit. Sources: `MANIFEST-AUDIT.md`
(out manifest refreshed, sha `6a8325ed…`), `VERIFY3-AUDIT.md`.
Deliverables: this file, `scripts/test-prodreh.py`,
`logs/phase-prodreh-*.log`.

**Verdict: manifest-refresh consumers FIXED and proven live —
`--drivers-dir` fallback and rehearsal copy now ship the fresh manifest
(ESP sha == live `6a8325ed8b9bd1fa4296fc480263bb9c6f9c3162e2d2efd34c1fca0da2b143e2`);
`validate.py` drivers PASS / iso FAIL sole as expected; wim-stage and
preinjected fixture paths PASS. But production is NOT "sound except ISO
absent": the default self-stage path is broken by pre-existing DSDT
candidate drift (`test-production-e2e.py` rc1 at its stage step, and
`make-production-image.py` default path calls `stage-drivers.py` the
same dsdt-less way). That breakage predates the manifest refresh
(documented at MANIFEST baseline), so the refresh caused no new
breakage; it surfaced between the IMAGE-E2E/PREINJ PASS era and VERIFY3
(untested there). Harness PASS post-cleanup, seed FAIL as expected.**

Logs: `logs/phase-prodreh-{baseline,validate,verify,wim-stage,
production-e2e,preinjected-skipreg,harness,seed,cleanup,
harness-postcleanup,seed-postcleanup,final-check}.log`.

## 1. Existing harnesses — exact names, rc, tails

Run directly first (clean env, no real ISO; all fixtures fake/tiny):

| Script (exact) | Command | rc | Tail / result |
|---|---|---|---|
| `scripts/test-wim-stage.py` | `python3 scripts/test-wim-stage.py` | **0** | `ALL PASS` (incl. internal `test-production-image.py` regression PASS) — `phase-prodreh-wim-stage.log` |
| `scripts/test-production-e2e.py` | `python3 scripts/test-production-e2e.py` | **1** | `FAIL  stage-drivers-exit0  exit=1 …/tmp/phase-prodimg2/test/staging` / `FAILURES: stage-drivers-exit0`; cause line verbatim: `FAIL: no DSDT at ['acpi/perfect2/a71-perfect2.dsl', 'acpi/merged/a71-merged.dsl'] (or --dsdt)` — `phase-prodreh-production-e2e.log` (§4) |
| `scripts/test-preinjected-wim.py` | `python3 scripts/test-preinjected-wim.py --skip-regression` | **0** | `ALL PASS`; `--skip-regression` only skips its internal `test-production-e2e.py` regression, which §1 row above ran directly (avoids a duplicate nested e2e) — `phase-prodreh-preinjected-skipreg.log` |

`scripts/test-production-image.py` also PASSes as the wim-stage
harness's internal regression (rc0 `ALL PASS` inside
`phase-prodreh-wim-stage.log`). `scripts/test-image-rehearsal.py` runs
rc0 inside the wrapper harness (§2).

## 2. Manifest fallback + rehearsal copy — fresh sha proven live

Live manifest (baseline + final-check logs, unchanged throughout):

```
6a8325ed8b9bd1fa4296fc480263bb9c6f9c3162e2d2efd34c1fca0da2b143e2  out/driver-manifest.json  (122097 B)
```

Matches MANIFEST-AUDIT §4 full sha. FD used: `out/SILICIUM_UEFI-windows3.fd`
sha `e5c80aaf7186bd29440e7d79c229379ac14f3d14445070db3cac721475f9542b`.

**Production `--drivers-dir` fallback** (harness segment, tmp dest):
fixture drivers dir `PkgA/{fakedev.inf,fakedev.sys,fakedev.cat}` with
assertably **no** `driver-manifest.json` inside; tiny real WIM capture
+ xorriso fake ISO (bootmgfw/BCD/memtest + `sources/install.wim`);
real builder `make-production-image.py --fd …windows3.fd --drivers-dir
<fixture> --wim-stage-dir` with **no `--manifest`** (env
`IMAGE_SIZE_MIB=768 ESP_SIZE_MIB=512 WIN11ARM_ISO=<fake>`, `DRIVERS_DIR`
dropped). Resolution `make-production-image.py:356–361` therefore fell
back to `out/driver-manifest.json`. Asserts PASS: builder rc0,
`SNAP  manifest sha256 = 6a8325ed…143e2 (…/out/driver-manifest.json …)`,
`WIM-STATUS STAGED-DIR`, ESP slice extraction
`mcopy ::/A71DRV/driver-manifest.json` sha ==
`6a8325ed8b9bd1fa4296fc480263bb9c6f9c3162e2d2efd34c1fca0da2b143e2` == live,
wim-stage injected `fakedev.sys` hash-equal. (Harness log:
`fallback-*` PASS lines.)

**Rehearsal manifest-copy step** (tmp dest, rehearsal-harness pattern):
`make-image-rehearsal.py --out tmp/…/rehearsal.img --work-dir tmp/…/
rehearsal-work --fd …windows3.fd --manifest out/driver-manifest.json`
rc0, SNAP sha == live; then `test-image-rehearsal.py --image
tmp/…/rehearsal.img --fd … --manifest out/driver-manifest.json
--work-dir tmp/…/rehearsal-test` rc0 `ALL PASS` incl.
`PASS  esp-manifest-sha256` (extracted ESP manifest == live `out/`
manifest). Both stale-verbatim consumers from MANIFEST §5 now carry
the refreshed manifest. Default self-stage and `wim-stage.py`
live-scan remain unaffected by the manifest (MANIFEST §5), consistent
with §1 wim-stage/preinjected PASSes.

## 3. validate.py + stage verify

```
$ python3 scripts/validate.py        # rc1, logs/phase-prodreh-validate.log
PASS  drivers-present  …/vendor/drivers: 110 INFs
FAIL  iso-present  WIN11ARM_ISO unset (expected until user supplies ISO)
FAILURES: iso-present
```

Sole FAIL = `iso-present`, exactly as expected (VERIFY3 §4 same
tokens). Additionally `stage-drivers.py --verify --out vendor/drivers
--manifest out/driver-manifest.json` now rc0 `VERIFY PASS: 109 INFs
match …` (`phase-prodreh-verify.log`) — vs VERIFY3 §2b rc1
exactly-3-delta: the expected effect of the MANIFEST refresh, not a
breakage.

## 4. Verdict — sound except ISO? New breakage since VERIFY3?

**No (default path) / Yes (`--drivers-dir` + rehearsal paths).**

One load-bearing pre-existing breakage, unrelated to the refresh:

- `scripts/stage-drivers.py:93` `DSDT_CANDIDATES =
  ["acpi/perfect2/a71-perfect2.dsl", "acpi/merged/a71-merged.dsl"]`;
  both paths absent; `acpi/merged8/a71-merged8.dsl` exists but is not
  a candidate. Staging without `--dsdt` fails rc1 at `:463–468`.
- Two callers stage without `--dsdt` and therefore fail today:
  `scripts/test-production-e2e.py:293` (its own staging step, §1 rc1 —
  the harness never reaches the builder) and
  `scripts/make-production-image.py:372` (production default
  self-stage path). The production `--drivers-dir` path (§2),
  rehearsal path, `wim-stage.py`, and preinjected fixture path do not
  stage and are proven sound above.
- Timeline: IMAGE-E2E PASS (19:37) required default staging success,
  so candidates existed then; IMAGE-PREINJ PASS 19:48. By VERIFY3
  (22:28) the dirs were gone but VERIFY3 never ran default staging.
  MANIFEST baseline (pre-refresh, §3) already recorded both candidates
  absent and refreshed only via explicit `--dsdt
  acpi/merged8/a71-merged8.dsl`. ∴ breakage arose between 19:48 and
  MANIFEST baseline, was present-but-untested at VERIFY3, and was
  **not caused by the manifest refresh** (the refresh itself needed
  the explicit `--dsdt` and succeeded rc0).
- Coordinator fix (not applied here, live edits out of scope): add
  `acpi/merged8/a71-merged8.dsl` to `DSDT_CANDIDATES` in
  `stage-drivers.py`, or pass `--dsdt` from `test-production-e2e.py`
  and the production default path — then update the wrapper harness's
  known-failure assert (§5).

No other new breakage since VERIFY3: every other existing harness run
here passes rc0, validate tokens unchanged, vendor verify improved
rc1→rc0 solely from the refresh.

## 5. Harness + seed

`scripts/test-prodreh.py` (stdlib only; subprocess tools as in the
harnesses it wraps): live manifest sha == `6a8325ed…143e2`; stage
`--verify` rc0 PASS 109; §2 fallback builder segment; §2 rehearsal
segment; subprocess `test-production-e2e.py` asserted as known-failure
rc1 with exactly the DSDT-candidates token (§4 — PASS only if e2e
fails that way); subprocess `test-wim-stage.py` rc0 ALL PASS;
subprocess `test-preinjected-wim.py --skip-regression` rc0 ALL PASS;
`validate.py` rc1 drivers-PASS-110/iso-FAIL-sole; seed sub-check;
live manifest untouched. Scratch `tmp/phase-prodreh/test` recreated
per run and removed on exit, as are subprocess harnesses' own `test/`
dirs (parents removed only if empty).

| Check | Result | Log |
|---|---|---|
| `scripts/test-prodreh.py` | ALL PASS rc=0 (6m34s) | `phase-prodreh-harness.log` |
| seed sub-check: flipped expectation `0a8325ed…` ≠ live | mismatch detected (harness PASS) | `phase-prodreh-harness.log` |
| `--seed-only` (primary assert vs flipped sha) | rc=1 `FAIL live-manifest-sha-eq-expected … expected=0a8325ed…` | `phase-prodreh-seed.log` |
| Post-cleanup rerun | ALL PASS rc=0 (6m19s) | `phase-prodreh-harness-postcleanup.log` |
| Post-cleanup `--seed-only` | rc=1 expected FAIL | `phase-prodreh-seed-postcleanup.log` |

## Cleanup

`tmp/phase-prodreh/`, `tmp/phase-wimstage/`, `tmp/phase-prodimg/`,
`tmp/phase-prodimg2/test`, `tmp/phase-preinj/` absent at lane end
(harness removes its scratch on exit; post-cleanup reruns recreate
then remove their own). Proof: `logs/phase-prodreh-cleanup.log` and
`logs/phase-prodreh-final-check.log` (scratch absent, live manifest +
`stage-drivers.py` sha `db6c118e…` intact). Note: a concurrent second
harness instance ran 23:00–23:02 and left fallback artifacts under
`tmp/phase-prodreh/test/`; removed (seed-only cleanup + `rmdir`).
Other lanes' `tmp/phase-image/` and `tmp/phase-prodimg2/test-prodimg2/`
(pyc) were left untouched.
