# Phase-merge6 report — round 6 onto `acpi/merged5/a71-merged5.dsl`

Host-only, no device. Candidate: `acpi/merged6/a71-merged6.dsl`
(3420 lines, 150023 bytes, sha256
`428b5937c2ab305560e42d3512bdaffc411da2c9237eb7b1d0cfca12c3b142f8`).
Harness: `scripts/test-merged6.py` (stdlib verify-mode, **63 PASS / 0 FAIL**,
`logs/phase-merge6-harness.log`, mode **CI-LANDED-STRICT**).
Build was Python in `tmp/phase-merge6/` (removed at end of lane); logs:
`logs/phase-merge6-*.log`. No source DSL, fragment, patch or checker was
edited by this lane; every resolution lives only in the merged6 copy.
Recipe: merged5 copy → AMSS wifi `_DEP` transplant → UCS0 shim block
replacement → extra-ssvc verbatim → dep-complete filtered restores
(AMSS hunk deduped) → touch comment transplant → header swap.

## Snapshot (start / build / final recheck)

Three snapshots (`logs/phase-merge6-inventory.log` start+build,
`logs/phase-merge6-final-inventory.log` final). Shas identical across
all three; checker and dep patch also stable across the harness run
(start/end shas asserted in harness).

| File | Start (build script) | Build | Final |
|---|---|---|---|
| `acpi/merged5/a71-merged5.dsl` (base, 3308 lines) | present sha `7aca8f76…` | present, same | present, same |
| `acpi/perfect3/a71-perfect3.dsl` (UCS0 old-side compare) | present sha `9ce93a37…` | same | same |
| `patches/wifi-complete.patch` (CR, 1783 B) | present sha `622ac7f5…` | same | same |
| `patches/ucs0-complete.patch` (CW, 2485 B) | present sha `46bad68f…` | same | same |
| `patches/dep-complete.patch` (DA, 4084 B) | present sha `091850e8…` (see note) | present, same | present, same |
| `patches/touch-complete.patch` (CG, 1251 B) | present sha `1495ed09…` | same | same |
| `patches/charger-complete.patch` (CH, 998 B) | present sha `d37800bc…` | same | same |
| `acpi/extra-ssvc.dsl` (CU, 2332 B) | present sha `a21ed9a7…` | same | same |
| `acpi/extra-vfe0.dsl` (CQ NEGATIVE, 1849 B) | present sha `7e5c44e7…` | same | same |
| `scripts/check-acpi.py` | v8 sha `2c2c46a1…` (57552 B) | same | same, no drift in harness |

Drift note: `patches/dep-complete.patch` was **absent at the pre-script
probe** (`ls` at lane start) and landed mid-lane (mtime 19:55) before
the build-script start snapshot; every snapshot governing the build
has it present at sha `091850e8…`, so its restores are **in** (below),
not pending. Interim build-script attempts hit a segment-slice
truncation bug in the build script itself (caught by asserts, fixed;
final build asserts post-transplant length) — no effect on the final
candidate, which passed the full harness below.

## Included / omitted

| Item | In merged6? |
|---|---|
| `patches/wifi-complete.patch` (CR) | yes — AMSS `_DEP` `{PEP0}` → `{PEP0,GLNK,PILC,RFS0,RPEN,SSDD}` Package (0x06), manual transplant (below) |
| `patches/ucs0-complete.patch` (CW) | yes — UCS0 shim state + 6 methods + HPDF, **no pin104** (below) |
| `acpi/extra-ssvc.dsl` (CU) | yes, verbatim (SSVC `QCOM1491` header-only, `_DEP {IPC0,QDIG}`) |
| `patches/dep-complete.patch` (DA) | yes — filtered patch (MMU0/I2C8/TZ15/TZ18 restores); AMSS hunk skipped/deduped vs wifi |
| `patches/touch-complete.patch` (CG) | yes — comment-only transplant (13 lines, NEGATIVE, no device) |
| `patches/charger-complete.patch` (CH) | already in merged5; verified present, no-op |
| `acpi/extra-vfe0.dsl` (CQ) | **deliberately NOT added** (NEGATIVE zero-scope; no `Device (VFE0)`) |

## Transplants (manual vs patch)

All in the merged6 copy only, logged in `logs/phase-merge6-build.log`:

1. **Wifi CR — manual** (real patch also verified): merged5 AMSS
   context check passed (old trimmed comment ×1, trimmed `_DEP` ×1 in
   AMSS segment); the real patch applied cleanly in tmp on a merged5
   copy (rc=0, offset 9). Final copy uses the equivalent manual
   transplant: wifi comment lines + `_DEP Package (0x06) {PEP0,GLNK,
   PILC,RFS0,RPEN,SSDD}`. All six targets present once in merged6.
2. **UCS0 CW — manual block replacement**: perfect3 old side matches
   merged5 UCS0 stub **exactly** (count 1 in each, byte-identical
   block; no deviation on the old side). Replacement: `_SB` shim state
   HPDS/CCST/HSFL/DPPN/MUXC/HDFL, UCS0 methods CCOT/CCVL/MUXV/DPVL/
   HPDM/HSEN, `_SB` HPDF(5) notifying GPU0+UCS0 — every patch-added
   line verified present (Counter diff empty). **No `_CRS`/GpioIo:
   pin 104 code absent** (104 appears only in comments explaining it
   is the A71 fuel-gauge IRQ). One contextual deviation vs perfect3:
   the merged5 charger comment block now follows HPDF (in perfect3
   the DWC3 comment follows directly); no code effect.
3. **SSVC CU — verbatim insertion** before the final `\_SB` close
   (SSVC absent in merged5; IPC0+QDIG present once each, so the
   `_DEP {IPC0,QDIG}` resolves). Header-only: HID `QCOM1491`, CID
   `ACPIQCOM1491`, `_UID Zero`, no `_CRS`/`_STA`/`_DSM`/`_SUB`.
4. **Dep DA — filtered patch via `patch` tool (rc=0)**: 5 hunks in
   patch; AMSS hunk **skipped/deduped** (its `_DEP` line is identical
   to the wifi transplant already in; wifi comment kept, dep comment
   differs — logged). Kept hunks applied at offset +41 (UCS0
   expansion): MMU0 `_DEP {PEP0,MMU1}`, I2C8 `_DEP {PEP0,QGP1}`,
   TZ15/TZ18 Method `_DEP {PEP0,ADC1,ADC2}`. All targets present once.
5. **Touch CG — manual comment-only**: 13 patch-added `//` lines
   transplanted before `Device (I2C1)` (anchor unique), preceded by a
   MERGED6 marker. No touch device added (patch is NEGATIVE).
6. **Charger CH — verified no-op**: merged5 transplant marker +
   first comment line present ×1 in merged6, no BAT1 device.
7. **Header**: merged5 header block replaced with a merged6 header
   (base merged5 sha, transplant order/notes). Original perfect3
   header text follows unchanged.

## Collisions

| Collision | Resolution in merged6 copy |
|---|---|
| UCS0 shim names/methods (HPDS…HDFL, CCOT…HPDF) vs merged5 | **None**: all counts 0 in merged5 before transplant; final scan 626 objects, 0 duplicates (`logs/phase-merge6-harness.log`, seed SSVC dup detected). |
| SSVC vs merged5 | **None**: SSVC absent in merged5 (count 0); single insertion. |
| Dep AMSS hunk vs wifi transplant | **Deduped**: AMSS `_DEP` full-set line present exactly once (wifi); dep AMSS hunk skipped, its alternate comment wording not taken (logged). |
| Dep filtered patch context vs merged6 offsets | Applied cleanly (offset +41 from UCS0 expansion; hunks 2–4 logged). No manual _DEP edits needed beyond the filtered patch. |
| UCS0 patch context (perfect3) vs merged5 | Old side byte-identical (see transplant 2); only following-content deviation is the pre-existing charger block. |
| Touch patch context (perfect3) vs merged5 | Anchor (GENI comment + `Device (I2C1)`) unique in merged5; comment transplant applied there. |
| VFE0 fragment vs merged6 | Zero-scope negative: not added; harness asserts no `Device (VFE0)`. |

Delta vs merged5 (`logs/phase-merge6-diff-merged5.log`): 9 hunks
(header, MMU0 dep, UCS0 block, touch comment, I2C8 dep, AMSS dep,
TZ15 dep, TZ18 dep, SSVC tail); 3308 → 3420 lines. Nothing else changed.

## iasl result

`logs/phase-merge6-iasl.log`: **0 Errors, 0 Warnings, 95 Remarks**
(same remark count as merged5). Harness: PASS — iasl 0/0, AML
produced, 0 duplicate paths among 626 objects (seed detected).

## Validator before/after (`scripts/check-acpi.py` v8 sha256 `2c2c46a1…`, default mode, run as-is)

| Run | Exit | pass | fail | warn |
|---|---|---|---|---|
| merged5 (base) | 0 | 66 | 0 | 58 |
| **merged6** | **0** | **66** | **0** | **58** |

Exact merged6 FAIL lines: **none**
(`logs/phase-merge6-validator-merged6.log`). Harness mode:
**CI-LANDED-STRICT** (checker sha ≠ v7 at harness start, stable to
validator end; dep patch sha likewise stable).

## Pending / blockers

Pending round-6 inputs: **none**. Dep (DA) was present at the build
snapshot (landed mid-lane before it, see snapshot note) and its
restores are in; the “pending DA if absent” path was not taken.

Blockers owned elsewhere (none is a merged6 DSL defect):

1. **FD rebuild** (FD9 lane): FD files untouched by this lane;
   merged6 is the FD9 candidate input (below), not yet in any FD.
2. Standing merged5 blockers, updated: AMSS `_DEP` **resolved**
   (full set in), UCS0 pin104 stub **resolved as shim** (state +
   methods in; pin104 deliberately absent — FG IRQ), SSVC **added**.
   Still open: `_TMP` bodies stub `Zero`, PEP stub bodies, PEP0
   IRQ 613 dropped, iasl remarks gate (95 remarks block a
   0-remark `--strict` pass), SVMJ sister contradiction, SDC2
   `_CID PNP0D40` device test, IPA/GSI windows unproven until
   device test, GPU0 sister `_DEP` not added (IMM0/IMM1 absent —
   dep lane note).
3. Round-6 device caveats (lane audits): UCS0/HPDF shim is
   firmware-protocol state only (no standard UCSI device, by
   design); dep-restored targets (MMU1/QGP1/ADC1/ADC2) resolve in
   ACPI but are unproven on device; SSVC is header-only firmware
   service (enumeration ≠ live service); touch child still absent
   (comment records why); charger populations still deliberately
   unpicked; VFE0/camera capture still absent (CQ negative);
   CAMP/JPGE/MPCS windows/IRQs remain stock-DT traced.

## FD9-ready statement

`acpi/merged6/a71-merged6.dsl` is **FD9-ready as a candidate
input**: iasl 0 errors / 0 warnings, 0 duplicate namespace paths
(626 objects), merged5 additions-only preserved (PSUB, JPGE
`_DEP {CAMP,MMU0}` spot-checked), wifi AMSS `_DEP` full set in,
UCS0 shim (state + CCOT/CCVL/MUXV/DPVL/HPDM/HSEN + HPDF) in with
pin104 code absent, SSVC header-only in once, dep restores
MMU0/I2C8/TZ15/TZ18 in (AMSS deduped vs wifi), touch comment in,
charger verified from merged5, VFE0 deliberately absent, checker
v8 sha `2c2c46a1…` and dep patch sha `091850e8…` stable across the
harness run with merged5 and merged6 both validator exit 0.
**DSDT.aml size: merged6 15792 B vs merged5 15498 B (+294 B).**
It is **not yet in any FD** (FD lane owns the rebuild).

## Files produced by this lane

- `acpi/merged6/a71-merged6.dsl` — merged6 candidate
- `scripts/test-merged6.py` — verify-mode harness (63 PASS / 0 FAIL, CI-LANDED-STRICT)
- `MERGE6-REPORT.md` — this file
- `logs/phase-merge6-inventory.log`, `logs/phase-merge6-build.log`,
  `logs/phase-merge6-final-inventory.log`,
  `logs/phase-merge6-harness.log`, `logs/phase-merge6-iasl.log`,
  `logs/phase-merge6-validator-merged5.log`,
  `logs/phase-merge6-validator-merged6.log`,
  `logs/phase-merge6-diff-merged5.log`

Scratch `tmp/phase-merge6/` removed at end of lane.
