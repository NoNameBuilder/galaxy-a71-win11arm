# Phase-merge2 report — round 2 onto `acpi/perfect2/a71-perfect2.dsl`

Host-only, no device. Candidate: `acpi/merged2/a71-merged2.dsl`
(2193 lines, sha256 `b04fa1a1659a5384d662270ed213665c8f6fae85aef4c9dc184b940ba583b43a`).
Harness: `scripts/test-merged2.py` (stdlib verify-mode, PASS,
`logs/phase-merge2-harness.log`). Build was Python in
`tmp/phase-merge2/` (removed at end of lane); logs:
`logs/phase-merge2-*.log`. No source DSL, fragment, patch, checker or
FD file was edited; every resolution lives only in the merged2 copy.
Recipe: patches on temp perfect2 copy first (GPIO, then BTNS), temp-copy
fragment patches (pep0-thtz, amss-pilc), pep0 trim re-derived, then all
fragments inserted before the `\_SB` close in this order: wlan-bt,
amss-deps, usb-sdc-fix, power, pep0-trimmed, thermal, abd, display,
tmp, gpu-clean.

## Snapshot (start, `logs/phase-merge2-inventory.log`)

Everything in the round-2 set was PRESENT at snapshot; nothing pending:

- Base `acpi/perfect2/a71-perfect2.dsl` (1069 lines, sha256 `92d797f3…`),
  merged v1 `acpi/merged/a71-merged.dsl` (1740 lines).
- Fragments: `extra-wlan-bt`, `extra-amss-deps`, `extra-usb-sdc-fix`,
  `extra-power` (comment-only), `extra-pep0`, `extra-thermal`,
  `extra-abd`, `extra-display` (comment-only), `extra-tmp`
  (comment-only), `extra-gpu-clean` (comment-only), `extra-gpu`.
- Patches: `a71-dsl-gpio-completion`, `a71-dsl-btns-complete`,
  `a71-dsl-usb-sdc-fix`, `pep0-thtz-table`, `amss-pilc-subsys`, plus
  `a71-dsl-cls-fix` / `a71-dsl-gpu0-crs` (in perfect2, not re-applied).
- `scripts/check-acpi.py` sha256 at snapshot
  `34671ce92bcdfb304d905d3ead4399fbc6dfaacc18b4e5a87b0b402b1c11d442`;
  identical at validator time and at harness time (no concurrent
  validator-v4 edit observed during this lane). All validator numbers
  below are that version, default mode (no `--moorea`; the borrowed
  Moorea dir from v1 was absent at snapshot, `tmp/phase-moorea/` gone).

## Included / omitted

| Item | In merged2? |
|---|---|
| `extra-wlan-bt.dsl` | yes, verbatim (UAR4, BTH0, AMSS>QWLN, COEX) |
| `extra-amss-deps.dsl` | yes, verbatim + `amss-pilc-subsys` patch on temp copy (PILC `_SUB` alias) |
| `extra-usb-sdc-fix.dsl` | yes, verbatim (`Scope (\_SB.SDC2)` `_PRS`/`_SRS`) |
| `extra-power.dsl` | yes, verbatim (comment-only, zero-scope by design) |
| `extra-pep0.dsl` | yes, trimmed vs perfect2 (below) + `pep0-thtz-table` patch on temp copy |
| `extra-thermal.dsl` | yes, verbatim (new in round 2: TZ1/3/5/9/15/18/40) |
| `extra-abd.dsl` | yes, verbatim (new in round 2: `PEP0.FLD0` Field over `ABD.ROP1`) |
| `extra-display.dsl` | yes, verbatim (comment-only zero-scope negative; harmless include) |
| `extra-tmp.dsl` | yes, verbatim (comment-only zero-scope negative) |
| `extra-gpu-clean.dsl` | yes, verbatim (comment-only, delta 0 vs perfect2) |
| `extra-gpu.dsl` | **omitted** (both blocks already in perfect2; GPU-CLEAN-AUDIT) |

## Collisions — v2 vs v1 (`MERGE-REPORT.md` rows)

13 duplicate elements dropped in the merged2 copy, all in the pep0 trim,
re-derived against perfect2 (each dropped path verified present in
perfect2, `logs/phase-merge2-pep0trim.log`). No other collisions; no
manual patch hand-fixes.

| v1 row | Collision | v2 resolution (delta vs v1) |
|---|---|---|
| #1 | GPU fragment `MMU1` vs base | **N/A in v2**: perfect2 already carries MMU1 once; `extra-gpu.dsl` omitted, `extra-gpu-clean.dsl` (comment-only) included instead |
| #2 | GPU `_CLS` len-4 vs len-3 | **N/A in v2**: perfect2 has inline len-3 once (cls-fix in base); no trailing `Scope (\_SB.GPU0)` in merged2 |
| #3 | PEP0 `_SUB` | dropped fragment element (same as v1) |
| #4 | PEP0 `_CRS` (+ IRQ 613) | dropped (same as v1; 613 still has no SM7150 evidence) |
| #5 | PEP0 `GEPT` | dropped (same) |
| #6 | PEP0 `ROST` | dropped (same) |
| #7 | SPMI `_CRS`/`CONF` | dropped both (same) |
| #8 | PMIC `PMCF` | dropped (same) |
| #9 | PM01 `_CRS`/`_DSM` | dropped both (same) |
| #10 | PMAP `_STA`/`GEPT`/`_CRS` | dropped all three (same) |
| #11 | `Device (AGR0)` | dropped fragment device (same; base AGR0 kept, `NPUR` targets it) |
| #12–13 | PEP0 `_DEP`, `NPUR…THTZ`, CPU `_LPI`×8 | kept (same), **plus** `S2ZN` + real `THTZ` dispatch from thtz-table patch (new in v2) |
| #15 | USB-SDC `_PRS`/`_SRS` | kept verbatim (same) |
| new | Thermal `TZ1/3/5/9/15/18/40` vs perfect2 | no collision: none of the seven names exists in perfect2 |
| new | ABD `PEP0.FLD0` vs perfect2 | no collision: perfect2's only `FLD0` is `PRTC.FLD0` (different scope); `ABD.ROP1` exists in base |
| new | PILC `_SUB` alias (pilc patch) | no collision: base/temp PILC had no `_SUB` |

## Patch verdicts (`logs/phase-merge2-{patches,fragpatches,usbpatch}.log`)

| Patch | Verdict |
|---|---|
| `a71-dsl-gpio-completion.patch` (vs old `a71.dsl`, UFS0) | **applied** to temp perfect2 copy: both hunks rc=0, offset +223 lines only, no fuzz/hand-fix (`patch` `.orig` backup from the offset removed in scratch) |
| `a71-dsl-btns-complete.patch` (vs perfect v1, BTNS) | **applied** to the GPIO-patched temp copy: both hunks rc=0, offset +31 lines (= +25 GPU0-CRS insert in perfect2 + 6 GPIO-added lines before BTNS), no hand-fix. Effect: BTNS `PullDown`→`PullUp` + vol-down/power comment. Semantics still unverified (BTNS-AUDIT) |
| `a71-dsl-usb-sdc-fix.patch` (vs old `a71.dsl`, SDC2 `_DIS` drop) | **N/A — not applied**, proof: perfect2 `Device (SDC2)` block contains no `Method (_DIS` and carries the comment `_DIS/_SRS/_PRS dropped: optional methods` (perfect2:454); dry-run on perfect2: rc=1, hunk 1 FAILED at 228 (the `_DIS` line it deletes is already gone), hunk 2 (comment-only USB0 IRQ trace) succeeds at offset +224. Same verdict as v1 |
| `pep0-thtz-table.patch` (vs `extra-pep0.dsl`) | **applied** to temp copy of the fragment (exact, rc=0) before trimming; the patched `S2ZN`/`THTZ` block survives the trim (kept `NPUR…THTZ` segment) and its `\_SB.TZ*` references resolve against the included thermal fragment |
| `amss-pilc-subsys.patch` (vs `extra-amss-deps.dsl`) | **applied** to temp copy (exact, rc=0; patch present at snapshot, so not pending): PILC gains `Alias (\_SB.PSUB, _SUB)` |
| `a71-dsl-cls-fix` / `a71-dsl-gpu0-crs` | **not re-applied** (already in perfect2 base, per PERFECT2-AUDIT §5) |

## iasl result

`logs/phase-merge2-iasl.log`: **0 Errors, 0 Warnings, 69 Remarks**
(perfect2 base 0/0/58; merged v1 0/0/71). Remark codes: `2120`×31,
`2173`×36, `2089`×2 (sister-style named objects). Delta vs v1: −4×`2146`
(THTZ stub unused Arg0–3 gone, patched `THTZ` uses its args), +1×`2120`
+1×`2173` from the new thermal/abd/thtz objects; remark 2106 absent
(both rounds). Harness: PASS — iasl 0/0, 0 duplicate paths among 453
objects (ThermalZone-aware scan; injected-duplicate seed detected),
all fragment paths present, `SEC07150` once, GPIO/BTNS/THTZ/PILC patch
effects present, SDC2 `_DIS`-free.

## Validator before/after (`scripts/check-acpi.py` sha256 `34671ce9…`, default mode)

| Run | Exit | pass | fail | warn |
|---|---|---|---|---|
| perfect2 (base) | 0 | 31 | 0 | 14 |
| merged v1 (`acpi/merged/`) | 0 | 34 | 0 | 19 |
| **merged2** | **1** | **35** | **54** | 19 |

All 54 merged2 FAILs are one class: `FAIL duplicate _SB._HID/_UID/_STA/
_TZD/TPSV/_PSV/_TMP/_TZP/_DEP defined at lines …` — the checker's scope
parser registers only `Device\s*\(` (check-acpi.py:366,388) and has no
`ThermalZone` token, so the members of TZ3…TZ40 (6 zones × 9 members)
are misattributed to `\_SB` and collide with TZ1's. iasl (0 errors) and
the harness's ThermalZone-aware scan (0 duplicates) prove the namespace
is clean; this is a checker gap, not a DSL defect, and this lane did
not edit the checker. Gains vs merged v1: `PASS irq-trigger _SB.GPU0`
and `PASS addr-dts MON0` (perfect2 GPU0 `_CRS`), `_CLS` now correctly
attributed to GPU0 inline (v1 attributed its trailing Scope to RFS0);
`irq-dts` 133/137 (v1: 132/136, +GPU0 IRQ 0x73). WARN set identical to
v1 modulo line numbers and remark count. Note the v1 QWLN reserved-map
FAIL is gone under this checker version in both merged files
(`PASS reserved-ok QWLN … exact DT reserved node wlan-msa`).

## Pending / blockers

Snapshot pending: **none** — every round-2 fragment and patch was
present at start and is included or adjudicated above.

Outstanding, owned elsewhere (none is a merged2 DSL defect):

1. **Checker ThermalZone token** (validator lane): teach
   `check-acpi.py` the `ThermalZone` keyword and merged2 validator
   should read 36/0/19 exit 0. Until then, validator exit 1 on merged2
   is the documented false-positive class above.
2. **FD rebuild** (FD lane): FD files untouched by this lane; FD2 still
   defaults to merged v1. Merged2 is ready to consume as the FD4
   candidate input (see below).
3. **Moorea-mode validation**: not rerun (Moorea dir absent at
   snapshot); v1's `--moorea` numbers stand for v1 only.
4. `_TMP` bodies still stub `Zero` (extra-tmp negative): OSPM sees 0 K,
   no thermal protection can fire from temperature — unchanged safety
   caveat; `THTZ` now dispatches trips for the 7 zones but reads no
   sensor.
5. Standing v1 blockers unchanged: PEP stub bodies
   (`INTR`/`STND`/`DPRF`/`DMRF`/`MPRF`/`MMRF` return 0), CPU `_LPI`
   FFixedHW sister-pattern risk, no BAT1/charger, UCS0 pin104 stub,
   BTNS single-entry `_DSD` semantics unverified, PEP0 IRQ 613 dropped,
   AMSS `_DEP` still `{PEP0}` only (expansion is an owner decision),
   iasl remarks gate (69 remarks block a 0-remark `--strict` pass).

## FD4-ready statement

`acpi/merged2/a71-merged2.dsl` is **FD4-ready as a candidate input**:
iasl 0 errors / 0 warnings, 0 duplicate namespace paths, SEC07150,
all snapshot fragments and applicable patches merged (13 pep0 duplicate
elements dropped, GPU handled by the perfect2 base, USB-SDC patch
proven N/A). It is **not yet in any FD** (FD lane owns the rebuild) and
a validator-exit-0 claim waits on the checker ThermalZone fix in
blocker 1 — the DSL itself needs no further merge work.

## Files produced by this lane

- `acpi/merged2/a71-merged2.dsl` — merged2 candidate
- `scripts/test-merged2.py` — verify-mode harness (PASS)
- `MERGE2-REPORT.md` — this file
- `logs/phase-merge2-inventory.log`, `logs/phase-merge2-patches.log`,
  `logs/phase-merge2-fragpatches.log`, `logs/phase-merge2-pep0trim.log`,
  `logs/phase-merge2-usbpatch.log`, `logs/phase-merge2-build.log`,
  `logs/phase-merge2-iasl.log`, `logs/phase-merge2-harness.log`,
  `logs/phase-merge2-validator.log`,
  `logs/phase-merge2-validator-{perfect2,merged1,merged2}.log`

Scratch `tmp/phase-merge2/` removed at end of lane.
