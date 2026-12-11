# extra-gpu dedupe audit — Galaxy A71 (perfect2-era)

Lane scope: determine the exact delta of `acpi/extra-gpu.dsl` (read-only,
not edited) vs the perfect2-era base, and produce a cleaned fragment
`acpi/extra-gpu-clean.dsl` containing only delta elements.
Host-only, no device. Scratch `tmp/phase-gpuclean/` only, removed.

## Verdict

**Delta = 0.** Every code element of `extra-gpu.dsl` is already present
in perfect2, identically or unit-equivalently. `extra-gpu-clean.dsl` is
therefore comment-only (a valid empty include fragment). Perfect2
supersedes `extra-gpu.dsl` entirely for merge round 2 — see final
instruction. Counts: **kept 0, dropped 2/2 top-level code blocks**
(`Scope(\_SB.GPU0)` _CLS block + `Scope(\_SB)` MMU1 block, incl. all
MMU1 members), plus all comment blocks (disposition below).

## Base snapshot / method

- At lane start `acpi/perfect2/a71-perfect2.dsl` **existed** (AG lane):
  44703 bytes, sha256 `92d797f325de9e8c…` (full:
  `92d797f325de9e8c997fcdd35e3267e7ad061eba280ed1d79ea1d475c219c91c`),
  1070 lines. The harness snapshots it at run start (hash logged), so a
  later AG revision does not affect a run.
- Manual check at lane start: `diff perfect perfect2` shows exactly the
  two patch hunks and nothing else — the cls-fix line change
  (`a71-perfect.dsl:714` len-4 → len-3) and the gpu0-crs insertion
  (GPU0 `_CRS` + `_DOD` stub after `MON0`). So perfect2 ≡
  perfect + `patches/a71-dsl-cls-fix.patch` + `patches/a71-dsl-gpu0-crs.patch`
  (cls first, per CLS-AUDIT §5 / GPU0CRS-AUDIT merge order).
- The harness `--force-stack` mode rebuilds that stack from patches in
  temp space and passes identically (`logs/phase-gpuclean-stack.log`),
  covering the perfect2-absent case.

## Element delta table

Fragment = `acpi/extra-gpu.dsl`. Base = `acpi/perfect2/a71-perfect2.dsl`
(line numbers at snapshot above).

| # | Fragment element (extra-gpu.dsl lines) | In perfect2? (evidence) | Action | Reason |
|---|---|---|---|---|
| 1 | `Scope (\_SB.GPU0) { Name (_CLS, Package (0x03) { 0x01, 0x03, 0x00 }) }` (:21–24) | Yes — identical value inline in `Device(GPU0)`: `Name (_CLS, Package (0x03) { 0x01, 0x03, 0x00 })` at perfect2:714 (from cls-fix patch; CLS-AUDIT §6) | DROP | Identical; appending redefines `\_SB.GPU0._CLS` → iasl Error 6074 (seed-proven by harness) |
| 2 | `Scope (\_SB) { Device (MMU1) { … } }` container (:34–36) | Yes — `Device (MMU1)` at perfect2:378 (absorbed extra-gpu device; GPU0CRS-AUDIT integration note) | DROP | Duplicate device path `\_SB.MMU1`; naive append → Error 6074 ×2 measured (GPU0CRS-AUDIT) |
| 3 | `MMU1._HID = "QCOM1409"` (:38) | Yes — identical, perfect2:380 | DROP | Identical member |
| 4 | `MMU1._UID = One` (:39) | Yes — identical, perfect2:381 | DROP | Identical member |
| 5 | `MMU1._SUB` alias of `\_SB.PSUB` (:40) | Yes — identical, perfect2:382 | DROP | Identical member |
| 6 | `MMU1._HRV` alias of `\_SB.SVMJ` (:41) | Yes — identical, perfect2:383 | DROP | Identical member |
| 7 | `MMU1._DEP = Package (0x01) { \_SB.PEP0 }` (:42) | Yes — equivalent, perfect2:384 `Package (One) { \_SB.PEP0 }` (`0x01` ≡ `One`) | DROP | Identical-equivalent member; same path `\_SB.MMU1._DEP` |
| 8 | `MMU1._CRS` Method (:43–59) | Yes — same path `\_SB.MMU1._CRS`, perfect2:385–402. Form differs only: fragment `Return (ResourceTemplate () {…})` inline vs base `Name (RBUF, ResourceTemplate () {…})` + `Return (RBUF)`. Resource content identical (rows 9–10); `RBUF` is a base-side extra object, not a fragment element | DROP | Duplicate method path; resource-identical. No `_DEP`/`_CRS` addition of the fragment survives — both already in base |
| 9 | `MMU1._CRS` `Memory32Fixed (ReadWrite, 0x05040000, 0x00010000)` (:47) | Yes — identical, perfect2:389 | DROP | Identical resource (DT-traced Adreno SMMU window, GPU-AUDIT) |
| 10 | `MMU1._CRS` IRQs 261, 263, 396–403 `Level/ActiveHigh` (:48–57) | Yes — identical list/order/trigger, perfect2:390–399 | DROP | Identical resources (DT SPI229/231 + SPI364–371, +32) |
| — | GPU0 `_CRS`/`_DEP`/`_DOD`/children additions in fragment | None in fragment (explicitly not claimed, :15–19). Perfect2 GPU0 `_CRS` (perfect2:731–739) + `_DOD` stub (:744) come from the gpu0-crs patch, not this fragment | — (no element) | Nothing to keep or drop; not fragment delta |

No element is fragment-unique, and no element differs in value: there is
no DROP+document conflict beyond the duplicate-path conflicts in rows
1–2 (same path, same/equivalent value ⇒ drop is lossless).

## Comment disposition (extra-gpu.dsl)

| Lines | Content | Disposition |
|---|---|---|
| 1–5 | Header: provenance, include note, harness pointer | DROP (superseded by this audit + clean fragment header) |
| 6–13 | `_CLS` apply-by-replacement rationale (delete old len-4 line; 6074/2106/6105 measurements) | DROP — **stale**: cls-fix patch now owns the replacement (perfect2:714). Per CLS-AUDIT §6. History preserved in CLS-AUDIT/GPU-AUDIT, not needed in fragment |
| 15–19 | "NOT claimed: GPU acceleration, GPU0._CRS, MDSS/DSS0, AVS0…" | DROP — partially stale: GPU0._CRS now exists in perfect2 via gpu0-crs patch (fragment still adds none, which remains true). Disclaimer lives in GPU0CRS-AUDIT/perfect2:720–730 comments |
| 26–33 | MMU1 provenance (DT-trace, HID analogy, IRQ divergence) | DROP as fragment text — historically accurate but the device is already absorbed (perfect2:377 comment + GPU-AUDIT). No compile effect either way |

Comments have no compile effect; all are dropped because the clean
fragment is comment-only by design and carries its own superseded-notice.

## Harness result

`scripts/test-gpu-clean.py` (stdlib; `--force-stack` exercises the
perfect+cls+gpu0crs fallback): **11/11 PASS**, exit 0, both modes
(`logs/phase-gpuclean-test.log`, `logs/phase-gpuclean-stack.log`).

- Merged `extra-gpu-clean.dsl` into temp base: iasl 0 errors / 0 warnings
  (58 remarks, pre-existing base remarks); GPU0 ×1, `_CLS` ×1 len-3
  (perfect2:714), MMU1 ×1.
- Scope-aware scan: 0 duplicate paths in merged; fragment-vs-base path
  overlap = ∅ (fragment adds 0 paths).
- Validator v3 (`scripts/check-acpi.py` subprocess): base and merged both
  `PASS cls-format … declared=0x03 elements=3`, SUMMARY pass=31 fail=0
  warn=14, exit 0 — no new FAIL vs base.
- **Seed (load-bearing)**: original `Scope(\_SB.GPU0)` _CLS block
  (extra-gpu.dsl:21–24) appended to the merged copy → duplicate path
  `_SB.GPU0._CLS` + iasl rc=255, 1 error (6074). Harness asserts this
  detection; it passes, proving the dedupe necessity is detected, not
  assumed.

## Final instruction for merge round 2

**Drop `acpi/extra-gpu.dsl` entirely. Do not append it (in whole or in
part) to perfect2.** Its `_CLS` Scope and MMU1 device duplicate
perfect2:714 and perfect2:378–403 respectively (iasl 6074).

If a merge step mechanically requires an extra-gpu include slot, use
`acpi/extra-gpu-clean.dsl` instead — it is comment-only, merges clean
(iasl 0/0, validator unchanged), and states the supersession in-file.
No other action needed: perfect2 already contains the cls-fix and
gpu0-crs results, and no fragment element remains outstanding.

## Files

- `acpi/extra-gpu-clean.dsl` (new; comment-only, delta = 0)
- `scripts/test-gpu-clean.py` (new harness, 11/11 PASS both base modes)
- `acpi/GPU-CLEAN-AUDIT.md` (this file)
- `logs/phase-gpuclean-test.log`, `logs/phase-gpuclean-stack.log`
- Edited by this lane: none of `extra-gpu.dsl`, `a71-perfect.dsl`,
  `perfect2/a71-perfect2.dsl`, patches. Scratch `tmp/phase-gpuclean/`
  removed by harness on exit.
