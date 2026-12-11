# perfect3 consolidation audit — perfect2 + SMMU `_HRV` patch

Lane BJ. Host-only, no device. `acpi/perfect2/a71-perfect2.dsl` **not
edited** (sha256 `92d797f325de9e8c997fcdd35e3267e7ad061eba280ed1d79ea1d475c219c91c`,
1069 lines). Candidate: `acpi/perfect3/a71-perfect3.dsl` (new dir,
1069 lines, sha256 `9ce93a37ed4a0f1b27264fef419dc01355d9561c9c53c857659646e9509253e5`)
= perfect2 with `patches/smmu-hrv-complete.patch` (sha256
`d5a74cfc967a6494354d81fca4cdb2c51d88b51640a47af92f8b8967006f39b2`)
applied in scratch (`tmp/phase-perfect3/`, removed at lane end).
Harness: `scripts/test-perfect3.py` (stdlib; `patch`+`iasl`+checker
subprocess) — **25/25 PASS, exit 0** (`logs/phase-perfect3-harness.log`).
Seed run: `logs/phase-perfect3-seed.log` (exit 1, see §4).
Validator logs: `logs/phase-perfect3-validator-{perfect2,perfect3}.log`.
Patch/diff logs: `logs/phase-perfect3-diff.log`,
`logs/phase-perfect3-checker-sha-start.log`,
`logs/phase-perfect3-iasl.log`.

Evidence base (read-only): `acpi/SMMU7150-AUDIT.md` (BSP INF
`qcsmmu7150.inf` @3a2f39b: only HWID is
`ACPI\VEN_QCOM&DEV_1409&REV_0001`, INF :44/:47, so `_HRV` must be
`0x0001` for MMU0/MMU1 to bind `qcsmmu7150.sys`), and
`acpi/PERFECT2-AUDIT.md` (consolidation method precedent).

## 1. Patch application

Tmp copy of perfect2 under `tmp/phase-perfect3/tree/acpi/perfect2/`,
`patch -p1 --batch` rc=0 (`patching file acpi/perfect2/a71-perfect2.dsl`
only, no offset/fuzz, no `.rej`/`.orig`), saved as
`acpi/perfect3/a71-perfect3.dsl`. Harness independently re-applies the
patch to a fresh perfect2 copy and asserts byte-equality with the
saved candidate (`patch-reconstructs-perfect3-byte-exact`).

BA check — `patches/gpu0-dod-complete.patch` (sha256
`c69907e1199e73eeb868519a7bf6f18e95978d0e6226a24438bcfff504db53ac`):
**comment-only no-op, not applied functionally.** All 13 changed
lines are `//` comments (the `_DOD` negative-verdict rationale,
DOD-AUDIT); the sole code line `Name (_DOD, Package (0x01) { Zero })`
is unchanged context. Harness asserts this (`gpu0-dod-patch-comment-only-noop`,
`dod-zero-kept-not-applied-functionally`); perfect3 keeps the perfect2
`_DOD` stub and its TODO comment verbatim. Applying it would change
comments only — skipped by design, no functional delta lost.

## 2. Diff vs perfect2 — exactly 2 hunks

`diff -u` (harness `diff-exactly-2-hunks`, `diff-only-hrv-lines`;
full text in `logs/phase-perfect3-diff.log`): **2 hunks, 2 lines
removed, 2 lines added, line count unchanged (1069 → 1069).**

| Hunk | perfect2 | perfect3 |
|---|---|---|
| MMU0 `@@ -281,7 +281,7 @@` (:284) | `Alias (\_SB.SVMJ, _HRV)` | `Name (_HRV, 0x0001)` |
| MMU1 `@@ -380,7 +380,7 @@` (:383) | `Alias (\_SB.SVMJ, _HRV)` | `Name (_HRV, 0x0001)` |

No other line differs: GPU0 block is byte-identical (harness
`gpu0-block-byte-identical`; `_CLS` len-3 once at :714, `_CRS` MDSS
`Memory32Fixed (ReadWrite, 0x0AE00000, 0x00151000)` + IRQ `0x73`
string-identical), `Name (PSUB, "SEC07150")` once (:15), and
`Name (SVMJ, 0xFFFF)` (:16) remains defined but is no longer aliased
by MMU0/MMU1 (its only perfect2 consumers were those two aliases;
left in place per SMMU7150-AUDIT §5 minimal-diff rule).

## 3. Validator table (`scripts/check-acpi.py`)

Checker sha256 snapshot at lane start, at harness time, and after:
**identical throughout, no concurrent-edit drift observed** —
`ac4d5fe120730e63a3391e4c41b82cada03ab807741dfcd3244c229a38c43d6b`
(`logs/phase-perfect3-checker-sha-start.log`; harness logs sha before
and after each subprocess run and re-runs base on drift — not triggered).

| Run | Exit | Summary | FAIL lines |
|---|---|---|---|
| perfect2 (base) | 0 | pass=43 fail=0 warn=16 | none |
| perfect3 | 0 | pass=43 fail=0 warn=16 | none |

Validator outputs are byte-identical except the `INFO input dsl=`
path line. FAIL-line sets: both empty, so perfect3 FAILs ⊆ perfect2
FAILs holds trivially and no `_HRV`-related FAIL exists. The USB
SPI131/ACPI163 artifact expected from the concurrent validator lane
is **absent in this checker version**: USB0 reads `PASS irq-complete
exact gic-n=2 source-set=stock:sdmmagpie-usb.dtsi` (stock set excludes
SPI131; mainline-only entry is `dt-not-in-dsl=1 first=[131]` in the
`irq-trigger` PASS line, not a FAIL). Had it persisted it would have
appeared in both runs and still satisfied the subset assert.

iasl (`logs/phase-perfect3-iasl.log`): perfect2 0 errors / 0 warnings
/ 58 remarks → perfect3 **0/0/58** (warnings not increased; remark
count unchanged — `_HRV` Name vs Alias emits no new named-object
remarks).

## 4. Seed control

- Internal seed (default harness run): tmp copy with first
  `Name (_HRV, 0x0001)` flipped to `0xFFFF` → parse resolves MMU0
  `_HRV=0xFFFF`, `== 0x0001` assert would FAIL → harness
  `seed-hrv-ffff-detected` PASS.
- External seed (`--seed-hrv-ffff`, `logs/phase-perfect3-seed.log`):
  candidate copy flipped the same way → `FAIL MMU0-hrv-0001
  resolved=0xffff`, SUMMARY 23/1, **exit 1**. The `_HRV==0x0001`
  asserts are load-bearing.

## 5. Readiness — merged3 re-merge delta vs MERGE2

perfect3 is a consolidated **base**, not a merged DSDT (no fragments,
no GPIO/BTNS patches — same status perfect2 had before MERGE2).
Re-merge to merged3 = MERGE2 recipe (`MERGE2-REPORT.md`) with base
swapped perfect2 → perfect3; nothing else changes structurally:

1. Base = `acpi/perfect3/a71-perfect3.dsl`. Patches **already in
   base, do not re-apply**: `a71-dsl-cls-fix` (len-3 `_CLS`),
   `a71-dsl-gpu0-crs` (GPU0 `_CRS`/`_DOD` stub), and now
   `smmu-hrv-complete` (MMU0/MMU1 `_HRV 0x0001` — re-applying fails,
   no `Alias (\_SB.SVMJ, _HRV)` remains in MMU0/MMU1).
   `gpu0-dod-complete` stays not-applied (comment-only, §1).
2. Patches on temp copy first, same as MERGE2:
   `a71-dsl-gpio-completion`, then `a71-dsl-btns-complete`
   (offsets shift by 0 lines vs MERGE2 — perfect3 is line-count
   identical to perfect2; expect the same offsets, verify anyway).
   `a71-dsl-usb-sdc-fix` remains N/A (proven in MERGE2). Moorea INF
   patches unchanged.
3. Fragments inserted before the `\_SB` close in MERGE2 order:
   wlan-bt, amss-deps, usb-sdc-fix, power, pep0-trimmed, thermal,
   abd, display, tmp, gpu-clean (pep0 trim re-derived vs perfect3 —
   identical outcome expected since perfect2→perfect3 touches only
   MMU `_HRV` lines; `extra-gpu.dsl` still omitted, both blocks in base).
   Temp-copy fragment patches unchanged: `pep0-thtz-table`,
   `amss-pilc-subsys`.
4. **Pending inputs to fold in if landed by merge3 time** (not
   present at BJ snapshot; no files matching `*BI*`/`*BF*`/LPI/BF
   patch names existed): any BI LPI outcomes (PEP0/CPU `_LPI`
   entries — MERGE2 kept the sister-pattern fragment `_LPI`×8 with
   standing FFixedHW risk) and any BF device-gap outcomes (fragments
   or patches filling base device gaps). MERGE2's pep0 trim dropped
   fragment elements already in base; re-check dropped items against
   BI/BF additions before inserting, and re-derive the trim if BI
   changes PEP0/CPU content.
5. Verify merged3 vs merged2 differs only in the two MMU `_HRV`
   lines (plus any BI/BF deltas from step 4): iasl 0 errors expected
   (remarks ≈ merged2's 69), `scripts/check-acpi.py` with the
   then-current checker sha, `scripts/test-merged2.py` adapted /
   `scripts/test-perfect3.py` (expect merged2-era checker
   ThermalZone false-FAIL class only if the checker regresses —
   current sha `ac4d5fe1…` handles ThermalZone: 43/0/16 on both bases).
6. FD rebuild stays the FD lane's; FD files untouched by BJ.

Downstream note (SMMU7150-AUDIT §6): `scripts/stage-drivers.py`
parses direct `Name (_HRV, …)`, so after merged3 + re-stage the
QCOM1409 row should leave GAP-REV-ONLY. On-device confirmation
(Device Manager shows `ACPI\VEN_QCOM&DEV_1409&REV_0001`, binds
`qcsmmu`) still required.

Blockers for merged3: none in perfect3 itself (iasl 0/0, checker
exit 0, diff exact). Merge3 waits on: BI LPI / BF device-gap lane
outcomes (step 4, unknown until they land) and the FD lane rebuild.

## 6. Residual — SVMJ sister contradiction (restated, unresolved)

Neither sister (surya SM7150, a52q SM7125, Silicium-ACPI @d95abf4)
emits `_HRV 0x0001`: both alias `_HRV` to `SVMJ = 0xFFFF`, exactly
like unpatched perfect2 (SMMU7150-AUDIT §2). Copied verbatim, the
sister pattern does **not** satisfy the REV_0001-only INF — so either
the sisters bind SMMU by another mechanism (patched/different INF,
force-install) or their SMMU is unbound yet booting; not derivable
from available sources. perfect3 follows the INF requirement
(`_HRV=0x0001`), not the sister pattern, deliberately. A sister
Device Manager showing `qcsmmu` bound under `REV_FFFF` would force
revision of the REV-from-`_HRV` reading; device test settles it.
Also standing: INF stream/CB config (`Parameters\0/\1`, `SMMC.bin`,
IORT stream IDs) untouched — bind ≠ correct DMA translation.

## Files

- `acpi/perfect3/a71-perfect3.dsl` (new candidate base)
- `scripts/test-perfect3.py` (harness, 25/25 PASS; seed exit 1)
- `acpi/PERFECT3-AUDIT.md` (this file)
- `logs/phase-perfect3-checker-sha-start.log`,
  `logs/phase-perfect3-diff.log`, `logs/phase-perfect3-harness.log`,
  `logs/phase-perfect3-seed.log`, `logs/phase-perfect3-iasl.log`,
  `logs/phase-perfect3-validator-{perfect2,perfect3}.log`
- Edited by this lane: none of perfect2, patches, fragments, checker,
  merged DSLs, or FD files. Scratch `tmp/phase-perfect3/` removed.
