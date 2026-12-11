# CHECKINT-AUDIT — campfix + 6035fix integrated into live checker

Host-only, no device ops, no git ops (no commit; push lane later).
Only project file edited: `scripts/check-acpi.py`. Stacking order
campfix → 6035fix per `acpi/VAL6035-AUDIT.md`.

Deliverables: `scripts/check-acpi.py` (integrated),
`acpi/CHECKINT-AUDIT.md` (this file), `scripts/test-checkint.py`,
`logs/phase-checkint-*.log`.

## Sha256 pre / post

| Item | sha256 |
|---|---|
| Live checker before (= audits/logs baseline, verified) | `2c2c46a1d91b2be92579c2ed01622a584c403e36bde45bfe8e379f4f08ac2f6f` |
| Live checker after | `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` |
| `patches/check-acpi-campfix.patch` | `6c72b44ef899f57c2cf44a2a76a57210f55d9869239986d92c6710f742c3d814` |
| `patches/check-acpi-6035fix.patch` | `b9bd89cef957385bf14297e1b9bb2bdeeddd634cfbbac89c2c8fbcce347744a1` |
| merged6 DSL | `428b5937c2ab305560e42d3512bdaffc411da2c9237eb7b1d0cfca12c3b142f8` |
| merged7 DSL | `315e300a32274bef2fd99cb8179890c2b3933fb4822915fd4f827ea54e514f8c` |
| merged8 DSL | `4109e684e25d4f231651739b20a1c625d8bd8737fc03b4eb548eb0c7f4aba4d4` |
| `acpi/a71.dsl` (era control) | `b1fd0b1dcba2c312f44f87cc47fa043dc00584ffba5a5ce36e74b8189f60cedd` |

Pre-check matched the audit baseline exactly (no concurrent edit);
backup of the pre-patch checker was taken in `tmp/phase-checkint/`
only, used for the diff proof below, then deleted with scratch.
Post sha equals the VAL6035 stacked-copy sha (`1a70f677…`).

## Apply

```
patch -p1 --batch < patches/check-acpi-campfix.patch   rc=0  (logs/phase-checkint-apply-campfix.log)
patch -p1 --batch < patches/check-acpi-6035fix.patch   rc=0  (logs/phase-checkint-apply-6035fix.log)
python3 -m py_compile scripts/check-acpi.py            rc=0  (logs/phase-checkint-postsha.log; pyc removed at cleanup)
```

## Diff proof (live backup vs live new)

`logs/phase-checkint-diffstat.log`: 6 hunks, +33/−7 lines,
1234 → 1260 lines. Hunks are exactly the two patches, nothing else:

```
@@ -677,11 +677,15 @@   campfix: default_stock_dts docstring + cands (+sdmmagpie-camera.dtsi)
@@ -692,8 +696,9 @@    campfix: --stock-dts help text
@@ -779,7 +784,7 @@    6035fix: iasl compile gains "-vw", "6035" (patch-file hunk @@ -784,7 +784,7 @@ on campfix base)
@@ -1041,6 +1046,14 @@ campfix: 5e primary-window comment
@@ -1088,6 +1101,17 @@ campfix: primary_addr / primary_filter helpers
@@ -1110,6 +1134,8 @@ campfix: matched/stock_matched primary_filter calls
```

## Verdicts (integrated live checker)

| DSL | rc | SUMMARY | CAMP line |
|---|---|---|---|
| merged6 | 0 | `pass=74 fail=0 warn=45` RESULT PASS | `PASS irq-complete _SB.CAMP exact gic-n=3 … source-set=stock:sdmmagpie-camera.dtsi` |
| merged7 | 0 | `pass=74 fail=0 warn=45` RESULT PASS | same PASS |
| merged8 | 0 | `pass=74 fail=0 warn=45` RESULT PASS | same PASS |

Logs: `logs/phase-checkint-merged{6,7,8}.log` (74/0/45 as declared
by CHECKFIX for 6/7 and VAL6035 stacked for 8).

Era control: `acpi/perfect2/a71.dsl` is absent in this tree
(`ls acpi/perfect2` → no such directory), so the substitute control
`acpi/a71.dsl` was run pre- and post-patch: both rc=1,
`SUMMARY pass=34 fail=2 warn=2` RESULT FAIL, verdict unchanged;
the only output diff is the INFO stock-dts lines (425/51 →
camera file 502/70), plus the appended rc echo in the pre log
(`logs/phase-checkint-era-{pre,post}.log`, diff in
`logs/phase-checkint-diffstat.log`).

## Negative controls (tmp DSL copies, integrated checker)

- CAMP seed (`logs/phase-checkint-seed-camp.log`): merged8 copy,
  CAMP `0x000001EB` (491) → `0x000001EC` (492) at DSL line 3238 →
  rc=1, `FAIL irq-complete missing-_SB.CAMP ACPI=[491] …` (74/1/43).
- Dup SPK1 seed (`logs/phase-checkint-seed-spk1.log`): merged8 copy
  with `Device (SPK1)` block (lines 906–944) duplicated → rc=1,
  72/8/45; iasl FAIL codes include `'6074'` and exclude `'6035'`,
  plus `FAIL duplicate _SB.SPK1 …`. The `-vw 6035` suppression
  stays narrow (6035fix retained, no blanket suppression).

## Harness (`scripts/test-checkint.py`, stdlib only)

Runs the live checker on merged6/7/8, asserts rc0 + 74/0/45 +
CAMP PASS line; CAMP 491→492 seed via a tmp copy under
`tmp/phase-checkint/` asserts rc1 + missing-491 FAIL. Tracked DSLs
are used read-only at `acpi/merged{6,7,8}/a71-merged{6,7,8}.dsl`;
only if a file is absent (sparse-pruned checkout) it falls back to
`git show HEAD:<path>` into the same scratch dir (stated fallback;
no git op ran in this lane — all three DSLs were present).

Results: pre-cleanup PASS (`logs/phase-checkint-harness-pre.log`,
harness rc=0), post-cleanup PASS (`logs/phase-checkint-harness.log`,
harness rc=0, 16 PASS / 0 FAIL checks) — same run after scratch
deletion, so the harness needs nothing from scratch.

## Integration note for the FD11 gate

The validator is now exit0-capable on merged8: both blockers are
gone in the live checker — campfix matches stock CPAS SPI459 →
ACPI 491 (primary-window filtering keeps VFE 497/499 out), and
`-vw 6035` suppresses only the non-hex `TAS256X` HID error 6035.
FD11 gate command: `python3 scripts/check-acpi.py
acpi/merged8/a71-merged8.dsl` → exit 0, 74/0/45, CAMP PASS; then
`python3 scripts/test-checkint.py` → PASS. No DSL rebuild needed;
DSLs unchanged (shas above). No commit made here — push lane later.

## Cleanup

`tmp/phase-checkint/` (backup, seeds, diffs) deleted; verified
absent (0 entries) after the post-cleanup harness run. The
`py_compile` by-product `scripts/__pycache__/check-acpi.*.pyc`
was also removed. Clean set of new/changed project files is only:
`scripts/check-acpi.py`, `acpi/CHECKINT-AUDIT.md`,
`scripts/test-checkint.py`, `logs/phase-checkint-*.log`.
