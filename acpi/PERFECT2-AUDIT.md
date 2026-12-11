# perfect2 consolidation audit — perfect + CLS fix + GPU0-CRS

Lane AG. Host-only, no device. `acpi/a71-perfect.dsl` **not edited**
(sha256 `408a1631…`, still len-4 `_CLS` at :714). Candidate:
`acpi/perfect2/a71-perfect2.dsl` (new dir, 1069 lines,
sha256 `92d797f3…`) = perfect with the two patches applied in scratch.
Harness: `scripts/test-perfect2.py` (stdlib, `patch`+`iasl`+checker
subprocess) — **25/25 PASS, exit 0**
(`logs/phase-perfect2-harness.log`). Order trial log:
`logs/phase-perfect2-patch-orders.log`. Validator logs:
`logs/phase-perfect2-validator-{perfect,perfect2}.log`.
Scratch `tmp/phase-perfect2/` removed at end of lane.

Inputs (present at lane start, so FULL path, not the NEGATIVE
gpu0crs-only fallback): `patches/a71-dsl-cls-fix.patch`
(sha256 `0fb939d1…`, 11 lines) and `patches/a71-dsl-gpu0-crs.patch`
(sha256 `2bd83d3d…`, 34 lines).

## 1. Patch order verdict — both orders clean, byte-identical

Hunks are disjoint: CLS `@@ -711,7 +711,7 @@` changes only line 714;
GPU0-CRS `@@ -717,6 +717,31 @@` inserts 25 lines after the `MON0`
close (old line ~720). They share only context, no changed line.

| Order | Result |
|---|---|
| A: CLS first, then GPU0-CRS (`patch -p1 --batch`) | rc=0 both, `patching file acpi/a71-perfect.dsl` only — no offset/fuzz messages, no `.rej`/`.orig` |
| B: GPU0-CRS first, then CLS | rc=0 both, no offset/fuzz messages, no `.rej`/`.orig` |

`cmp` of the two results: **IDENTICAL**. No manual/3-way merge was
needed; no manual decisions taken. Order A (CLS first, then
GPU0-CRS) is the documented order and the one saved as perfect2;
the harness re-runs both orders on temp copies and asserts
byte-equality with the candidate.

## 2. Combined diff vs perfect — exactly the two patches

`diff perfect perfect2`: **1 line removed, 26 lines added**
(1044 → 1069 lines, net +25). Per patch: CLS = −1/+1 (line 714 len-4
→ len-3); GPU0-CRS = +25/−0 (comments + `Method (_CRS …)` with
`Memory32Fixed (ReadWrite, 0x0AE00000, 0x00151000)` +
`Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x73 }`
at perfect2:731–739, and `Name (_DOD, Package (0x01) { Zero })` stub
at :744). No other lines differ (harness `diff-stat-exact`,
`diff-only-patch-lines`; full diff in `logs/phase-perfect2-patch-orders.log`).

Structure in perfect2 (comment-blanked counts, harness): `Device (GPU0)`
once (:709), `Name (_CLS, Package (0x03) …)` once (:714), `Device (MMU1)`
once (:378, pre-existing), `_DOD` once, exact `_CRS` strings once
each (:735–736), `Name (PSUB, "SEC07150")` once (:15).

## 3. Validator before / after (`scripts/check-acpi.py` v3)

| Run | Exit | Summary | Key lines |
|---|---|---|---|
| perfect (before) | 1 | pass=28 fail=1 warn=14 | `FAIL cls-format _SB.GPU0 line714 … declared=0x04 elements=4`; GPU0 `irq-trigger` ABSENT (no `_CRS`) |
| perfect2 (after) | **0** | **pass=31 fail=0 warn=14** | `PASS cls-format _SB.GPU0 line714 … declared=0x03 elements=3 ints=True {0x01, 0x03, 0x00}`; `PASS irq-trigger _SB.GPU0 matched=1/1 trigger+polarity ok nodes=[mdss_mdp: display-subsystem@ae00000 (sm7150.dtsi:1569)]` |

No FAIL lines at all in the perfect2 run. Delta vs perfect:
+3 pass / −1 fail (cls FAIL→PASS, GPU0 `irq-trigger` and `addr-dts`
appear from the new `_CRS`).

iasl: perfect 0 errors / 0 warnings / 57 remarks (2106 present) →
perfect2 **0/0/58** (2106 gone; +2 remarks for named `ABUF` object,
2120/2173 sister shape — net +1). Warnings unchanged.

Seed control (harness): perfect2 copy with `_CLS` reverted to len-4
in tmp → checker exit 1, `FAIL cls-format … elements=4`,
summary 30/1/14. The len-3 PASS is load-bearing.

## 4. extra-gpu.dsl dedupe instruction (updated for perfect2 base)

`acpi/extra-gpu.dsl` contains exactly two blocks, and **both are now
already in perfect2** — the fragment contributes nothing new on a
perfect2 base. Drop both:

```
// DROP extra-gpu.dsl:21-24 (CLS Scope; perfect2:714 already len-3 inline):
Scope (\_SB.GPU0)
{
    Name (_CLS, Package (0x03) { 0x01, 0x03, 0x00 })
}

// DROP extra-gpu.dsl:34-61 (MMU1 Scope; already perfect2:378):
Scope (\_SB)
{
    Device (MMU1)
    {
        Name (_HID, "QCOM1409")
        ...
    }
}
```

Keeping the `_CLS` Scope redefines `\_SB.GPU0._CLS` → iasl Error 6074
(measured, GPU-AUDIT/CLS-AUDIT); keeping MMU1 duplicates `\_SB.MMU1`
(Error 6074, `acpi/GPU0CRS-AUDIT.md` naive-append measurement). Also
drop/rewrite the stale explanatory comment at `extra-gpu.dsl:6–13`
(comment-only). Do **not** reuse the merged candidate's form
(trailing `Scope (\_SB.GPU0)` after `\_SB` close, len-4 deleted
inline) on a perfect2 base — pick one `_CLS` placement only.

## 5. Readiness — NOT yet a merged-candidate replacement

perfect2 is a consolidated **base**, not the merged DSDT.
`acpi/merged/a71-merged.dsl` is still perfect v1 + fragments
(1741 lines, `MERGE-REPORT.md`), and FD2 still carries that merged
AML (`scripts/test-fd2.py:185` defaults `--merged-dsl` to
`acpi/merged/a71-merged.dsl`). perfect2 has no wlan/amss/pep0/usb-sdc
fragments and no GPIO patch. Nothing in FD files was touched.

Exact re-merge steps for the next merge round:

1. Copy `acpi/perfect2/a71-perfect2.dsl` as the new base. Do **not**
   re-apply `a71-dsl-cls-fix.patch` or `a71-dsl-gpu0-crs.patch`
   (already in; CLS patch will not apply — no len-4 line remains).
2. Re-insert fragments with the same trims as `MERGE-REPORT.md`
   collisions 3–15: `extra-wlan-bt.dsl` verbatim, `extra-amss-deps.dsl`
   verbatim, `extra-usb-sdc-fix.dsl` verbatim (`Scope (\_SB.SDC2)`
   `_PRS`/`_SRS`), `extra-power.dsl` verbatim (empty by design),
   `extra-pep0.dsl` **trimmed** (keep `PEP0._DEP`, NPUR…THTZ block,
   CPU0–7 `_LPI` ×8; drop duplicate `_SUB`/`_CRS`/GEPT/ROST/SPMI/PMCF/
   PM01/PMAP/AGR0 elements).
3. `extra-gpu.dsl`: insert **nothing** (both blocks dropped per §4;
   this replaces merged-route collision #1/#2 handling).
4. Apply `patches/a71-dsl-gpio-completion.patch` to the merged copy
   only (offset-only, as before). Skip `patches/a71-dsl-usb-sdc-fix.patch`
   (obsolete on perfect base). Moorea INF patches unchanged
   (`moorea-a71-subsys.patch`, `moorea-amss-subsys.patch`).
5. Verify the merged result differs from old merged in exactly the
   GPU0 area: `_CLS` inline len-3 once (no trailing Scope), `_CRS`
   MDSS window + IRQ 0x73, `_DOD` stub, MMU1 once. Re-run iasl
   (expect 0 errors; remarks ≈ 72 = perfect2 base 58 + the same
   fragment delta that took perfect 57 → merged 71, report actual),
   `scripts/check-acpi.py`, and
   `scripts/test-merged-dsl.py` + `scripts/test-perfect2.py`
   (expect the stale `test-gpu0-crs.py:429–430` assertion noted in
   `acpi/CLS-AUDIT.md` §5 to fail on the combined tree — superseded
   by design, do not revert CLS to satisfy it).
6. Only then rebuild FD (FD lane owns that); FD2 keeps the old merged
   AML until the re-merge lands.

## Files

- `acpi/perfect2/a71-perfect2.dsl` (new candidate base)
- `scripts/test-perfect2.py` (harness, 25/25 PASS)
- `acpi/PERFECT2-AUDIT.md` (this file)
- `logs/phase-perfect2-patch-orders.log`,
  `logs/phase-perfect2-harness.log`,
  `logs/phase-perfect2-validator-{perfect,perfect2}.log`
- Edited by this lane: none of `acpi/a71-perfect.dsl`, patches,
  fragments, merged DSL, or FD files. Scratch `tmp/phase-perfect2/`
  removed.
