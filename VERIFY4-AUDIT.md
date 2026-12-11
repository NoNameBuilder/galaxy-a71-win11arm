# VERIFY4 — post-DSDTFIX validate+verify rerun (host-only, read-only)

Lane VERIFY4 (host-only read-only runs, no device ops, no git ops,
no vendor writes/restage). Sources: `VERIFY3-AUDIT.md`,
`PRODREHEARSE-AUDIT.md`, `DSDTFIX-AUDIT.md`, `MANIFEST-AUDIT.md`,
`scripts/validate.py` (full read, 88 lines).
Scratch only `tmp/phase-verify4/` (harness `test/` subdir, removed
on exit; absent at lane end).
Deliverables: this file, `scripts/test-verify4.py`,
`logs/phase-verify4-*.log`.

**Verdict: PASS — no new failures post-DSDTFIX.** Live
`stage-drivers.py` sha `7b45ef9cee…` matches DSDTFIX;
`validate.py` rc1 with sole FAIL `iso-present` exactly as VERIFY3;
`stage-drivers.py --verify vendor/drivers` rc0 `VERIFY PASS: 109`;
`out/driver-manifest.json` sha still `6a8325ed…143e2` with summary
`sec07150_subsys_lines == 20`. Harness PASS post-cleanup, seed FAIL
as expected.

**Validate read-only check (method gate):** `validate.py` header
(lines 2–5: "No device access, no network"), `check()` only prints
and appends to in-memory `FAIL`, `load_env()`/rglob/`read_bytes()`
(reads image only if present) and doc `stat()` are reads; no write
calls in the file. ∴ direct run from project root per VERIFY3
method (`python3 scripts/validate.py`), no tmp-copy needed.
`stage-drivers` run in `--verify` mode only (per MANIFEST §3,
`cmd_verify` only reads; never restaged).

## 1. Pre-check — stage sha MATCH

`logs/phase-verify4-sha.log`:

```
7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39  scripts/stage-drivers.py
```

== DSDTFIX §3 new sha `7b45ef9cee…54db39` exactly (mismatch would
have been STOP NEGATIVE; not triggered). DSDT candidate line live
at `:93` carries `acpi/merged8/a71-merged8.dsl` (sha-log run grep).

## 2. validate.py — rc1, sole FAIL iso-present, no new fail

`python3 scripts/validate.py` cwd project root →
`logs/phase-verify4-validate.log`, rc=1, verbatim:

```
PASS  config-exists  /home/signalss/galaxy-a71-win11arm/config/a71.env
PASS  partition-sizes  ESP=512 MiB IMAGE=32768 MiB
FAIL  iso-present  WIN11ARM_ISO unset (expected until user supplies ISO)
PASS  drivers-present  /home/signalss/galaxy-a71-win11arm/vendor/drivers: 110 INFs
INFO  image absent (/home/signalss/galaxy-a71-win11arm/out/a71-win11arm.img); run `make image` with ISO+drivers
PASS  doc-README.md  21205 bytes
PASS  doc-INVENTORY.md  6486 bytes
PASS  doc-RESEARCH.md  20708 bytes

FAILURES: iso-present
```

Every FAIL token verbatim: sole `FAIL  iso-present`.
No new FAIL — expected sole-iso result holds (matches VERIFY3 §4
and PRODREHEARSE §3 tokens). `drivers-present` PASS notes 110 INFs
on disk (validate counts all `.inf`; staged/manifest count is 109,
§3 — same distinction as VERIFY3 §4).

## 3. stage-drivers --verify — rc0 PASS 109

`python3 scripts/stage-drivers.py --verify vendor/drivers`
(`logs/phase-verify4-verify.log`), tail verbatim:

```
  EXTRA-IGNORED fingertips556a/FingerTipS556A.inf (allowlisted tas256X_win/fingertips556a/uke_ufs)
VERIFY PASS: 109 INFs match /home/signalss/galaxy-a71-win11arm/out/driver-manifest.json hashes
rc=0
```

Expected PASS 109 holds; identical result to PRODREHEARSE §3
(pre-DSDTFIX, post-manifest-refresh) and DSDTFIX §4. Read-only
mode only; vendor untouched.

## 4. Manifest freshness — sha MATCH, SEC field 20

`logs/phase-verify4-sha.log`:

```
6a8325ed8b9bd1fa4296fc480263bb9c6f9c3162e2d2efd34c1fca0da2b143e2  out/driver-manifest.json
```

== MANIFEST-AUDIT §4 recorded sha `6a8325ed8b9b…143e2` full
(122097 B, unchanged). Summary verbatim:
`inf_total 109, patched_inf_count 13, sec07150_subsys_lines 20,
checklist_total 59 (ready 55 / gap 1 / no_inf 3)`,
`pil_ext_patch`/`aud_patch`/`mcfg_patch` all `APPLIED`.
**SEC count field `summary.sec07150_subsys_lines == 20`** ✓, and
harness corroborates: counted `SEC07150` lines in
`infs[].subsys_lines` == 20 across 109 entries.

## 5. Delta vs VERIFY3 (each check: same/changed)

Source: `VERIFY3-AUDIT.md` §4 log (validate) and §2b (verify vs
`out/` manifest); intermediate refresh documented in
MANIFEST-AUDIT / PRODREHEARSE §3.

| Check | VERIFY3 | VERIFY4 | Delta |
|---|---|---|---|
| `config-exists` | PASS | PASS | same |
| `partition-sizes` | PASS ESP=512 IMAGE=32768 | PASS ESP=512 IMAGE=32768 | same |
| `iso-present` | FAIL `WIN11ARM_ISO unset …` | FAIL `WIN11ARM_ISO unset …` | same (sole FAIL, verbatim) |
| `drivers-present` | PASS 110 INFs | PASS 110 INFs | same |
| image (absent INFO) | INFO image absent | INFO image absent | same |
| `doc-README.md` | PASS 17179 bytes | PASS 21205 bytes | changed detail only (PASS same; README grew between lanes) |
| `doc-INVENTORY.md` | PASS 6486 bytes | PASS 6486 bytes | same |
| `doc-RESEARCH.md` | PASS 20708 bytes | PASS 20708 bytes | same |
| validate overall | rc1 `FAILURES: iso-present` | rc1 `FAILURES: iso-present` | same |
| `stage-drivers.py` sha | `db6c118e…645831` | `7b45ef9cee…54db39` | changed — DSDTFIX 1-line `DSDT_CANDIDATES` +merged8 (:93); staging-mode only, `--verify` result unaffected |
| `--verify vendor` vs `out/` manifest | rc1, exactly 3 HASH-MISMATCH (audio×2+mcfg×1), SEC 17/patched 10 baseline | rc0 `VERIFY PASS: 109` | changed — expected effect of MANIFEST refresh between lanes (PRODREHEARSE §3 already rc0 pre-DSDTFIX); not a regression |
| `out/driver-manifest.json` summary | patched 10, SEC 17, checklist 18 | patched 13, SEC 20, checklist 59 | changed — same refresh as row above |

No other validate check exists (image-present GPT checks absent in
both lanes because image absent → INFO line). No NEW fail anywhere.

## 6. Harness + seed

`scripts/test-verify4.py` (stdlib only; scratch
`tmp/phase-verify4/test` recreated per run, removed on exit):
stage sha == `7b45ef9c…54db39` assert; manifest sha ==
`6a8325ed…143e2` assert; summary SEC field == 20 (+ counted 20,
entries 109); subprocess `validate.py` rc==1 with fail-token list
== `['iso-present']` sole + drivers PASS 110; subprocess
`stage-drivers.py --verify vendor/drivers` rc0 PASS 109 +
fingertips `EXTRA-IGNORED`; seed sub-check; live stage/manifest
untouched at end.

| Check | Result | Log |
|---|---|---|
| `scripts/test-verify4.py` | ALL PASS rc=0 | `phase-verify4-harness.log` |
| seed sub-check: flipped manifest sha expectation `0a8325ed…` ≠ live | mismatch detected (harness PASS) | `phase-verify4-harness.log` |
| `--seed-only` (primary assert vs flipped sha) | rc=1 `FAIL live-manifest-sha-eq-expected … expected=0a8325ed…` | `phase-verify4-seed.log` |
| post-cleanup rerun `test-verify4.py` | ALL PASS rc=0 | `phase-verify4-harness-postcleanup.log` |
| post-cleanup `--seed-only` | rc=1 expected FAIL | `phase-verify4-seed-postcleanup.log` |

## Cleanup

`tmp/phase-verify4/` absent at lane end (harness removes scratch
on exit; post-cleanup reruns recreate then remove their own).
Proof: `logs/phase-verify4-cleanup.log` (scratch absent, live
stage+manifest shas intact, no verify4 pyc in
`scripts/__pycache__`) and `logs/phase-verify4-final-check.log`
(scratch absent after post-cleanup reruns, deliverables listed).

Logs: `logs/phase-verify4-{sha,validate,verify,harness,seed,harness-postcleanup,seed-postcleanup,cleanup,final-check}.log`
