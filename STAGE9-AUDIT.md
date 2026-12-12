# STAGE9 audit — regression-stage 13-INF subset vs merged8 and merged9 DSDTs

**Verdict: STAGE9-CLEAR.** Both stagings rc0 `staged 13 INFs (13 patched)`, both `--verify` rc0 `VERIFY PASS: 13 INFs`. Per-INF entries, staged bytes, checklist (59 HIDs), gap audit and parsed DSDT devices are identical merged8 vs merged9. Manifest diff = 3 nodes only (`dsdt.path`, `dsdt.sha256`, `staging.out` run-dir artifact), `unexplained_deltas=0`. No `scripts/stage-drivers.py` fix needed or made (sha unchanged, §1).

Caps: LIGHT only, NO EMULATION/QEMU, NO builds/compiles. Python stdlib only, `nice -n 10`, ≤60s/run. Scratch only `tmp/phase-stage9/`, cleaned and verified absent (§6). Real `vendor/` tree never modified (read-only evidence only, §4); scratch copies only.

## 1. Inputs and seed subset (FUZZFIX3 method)

- Stage script: `scripts/stage-drivers.py` sha256 `9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5` (FUZZFIX3 hardened pin, unchanged by this lane; interface `--src/--out/--manifest/--dsdt/--verify`).
- DSDTs: merged8 `acpi/merged8/a71-merged8.dsl` 161791B sha256 `4109e684e25d4f231651739b20a1c625d8bd8737fc03b4eb548eb0c7f4aba4d4`; merged9 `acpi/merged9/a71-merged9.dsl` 161533B sha256 `c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b`, merged9 AML `801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc` (16327B, per MERGED9-AUDIT). The 3 fixes between them (MERGED9-AUDIT §2, DSL diff 3 hunks / 3 deletions / 0 additions): LLC IRQ614 del (`{ 0x00000266 }` in LLC `_CRS`), BAME IRQ199 del (`{ 0x000000C7 }` in BAME `_CRS`), QWLN window del (`Memory32Fixed … 0x0C250000, 0x00000010` in QWLN `_CRS`).
- Seed src subset (state): 13 patch-target INFs reverse-derived per FUZZ3 seed-copy method as hardened in FUZZFIX3 — synthesized in scratch from each patch's pre-image (context + removed lines, padded with `; filler (stage9 seed)` to hunk line numbers, UTF-16LE+BOM CRLF), because `git apply -R` on live vendor copies fails for mcfg (FUZZFIX3-AUDIT method note). Targets are disjoint across the 6 patches: `moorea-a71-subsys` 4 + `moorea-amss-subsys` 1 + `moorea-pil-pgm` 2 + `moorea-pil-ext-subsys` 3 + `audio-subsys-fix` 2 + `mcfg-subsys-fix` 1 = 13. `seed_bytes=66930`, targets=13 (list in §3). This is the patch-target subset, not the full 109-INF Moorea tree; non-patch-target INFs (e.g. CacheController/BusAccessModule for QCOM148C/QCOM140A, FingerTipS556A, future uke_ufs) are not staged from this subset — see §4 for their unchanged bind evidence read-only.
- Runs (both, same seed src, distinct out dirs for byte compare):
  `nice -n 10 python3 scripts/stage-drivers.py --src tmp/phase-stage9/src --out tmp/phase-stage9/out8 --manifest tmp/phase-stage9/manifest8.json --dsdt acpi/merged8/a71-merged8.dsl`
  and the same with `out9`/`manifest9.json`/`acpi/merged9/a71-merged9.dsl`; then `--verify` per out/manifest pair.

## 2. Per-DSDT stage table

| Run | stage rc | stage output | verify rc | verify output | summary |
|---|---|---|---|---|---|
| merged8 | 0 | `staged 13 INFs (13 patched)`; all 6 patches `git apply` (4+1+2+3+2+1) | 0 | `VERIFY PASS: 13 INFs` | `patched_inf_count=13`, checklist below |
| merged9 | 0 | `staged 13 INFs (13 patched)`; all 6 patches `git apply` (4+1+2+3+2+1) | 0 | `VERIFY PASS: 13 INFs` | identical |

- `patched8=13 patched9=13`
- `verify8_rc=0 verify9_rc=0`
- Summary identical both sides: `inf_total=13 pil_ext_patch=APPLIED aud_patch=APPLIED mcfg_patch=APPLIED patched_inf_count=13 sec07150_subsys_lines=20 checklist_total=59 ready=7 gap=0 no-inf=52` → token `checklist_total=59 ready=7 gap=0 no-inf=52`.
- Logs: `logs/phase-stage9-stage8.log`, `logs/phase-stage9-stage9.log`, `logs/phase-stage9-verify8.log`, `logs/phase-stage9-verify9.log`, `logs/phase-stage9-compare.log`.

## 3. Per-INF diff (merged8 vs merged9)

Manifest `infs` entries equal for all 13 (`entry_equal=True` each), staged file bytes equal 13/13, `patched=True` both sides for every INF, `sha256_after`/`size` identical. sha prefix = first 16 hex of `sha256_after` (identical both runs; full hashes in compare log/manifests).

| INF (relative path) | patched 8→9 | size 8→9 | sha256_after[:16] (both) | hid_codes |
|---|---|---|---|---|
| `Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf` | True→True | 2764→2764 | `f7ca2e8600232d0b` | 1471 |
| `Drivers/Graphics/DXKM/qcdx7150.inf` | True→True | 5670→5670 | `51ef5166facaf632` | 143A |
| `Drivers/SOC/HexagonLoader/qcpil7150.inf` | True→True | 5318→5318 | `df048317047fe56a` | — |
| `Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf` | True→True | 4956→4956 | `d177f03bdefd60b1` | 141E |
| `Drivers/WLAN/qcwlan7150.inf` | True→True | 2746→2746 | `6e3fc1de08bb98a6` | 142B |
| `Extensions/Audio/ACDB/qcacsp7150.inf` | True→True | 3712→3712 | `8892ec2c97431e16` | 1424 |
| `Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf` | True→True | 1792→1792 | `55327e5d133ad9e2` | 142C |
| `Extensions/Bluetooth/qcbtfmuart_ext7150.inf` | True→True | 1760→1760 | `3562e32246e14e4c` | 1471 |
| `Extensions/HexagonLoader/qcpilEXT7150.inf` | True→True | 2240→2240 | `fab245fae6b45d39` | 14DF |
| `Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf` | True→True | 10360→10360 | `407c932470fc2c02` | 141D,14DC,14DF |
| `Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf` | True→True | 7256→7256 | `d337240831c90b11` | 1423,14DC,14DF |
| `Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf` | True→True | 5460→5460 | `5354b2ac1e14703f` | 141E,14DC,14DF |
| `Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf` | True→True | 13740→13740 | `f46b880065e2300d` | 141E |

No per-INF delta at all: the patches applied to INFs do not depend on the DSDT, and neither do the INF-derived manifest fields.

## 4. HID / _HRV binds — affected devices, TSC1 touch, QCOM24A5 UFS

Parsed live with stage-drivers' own `parse_dsdt` (the manifest checklist is built from it): `devices_equal=True` — 82 parsed devices both DSDTs, `psub=SEC07150` both, device lists identical field-by-field (`name/hid/cid/subsys/hrv`). `_HRV` distribution identical: `None`×78, `1`×3, `124`×1 both sides. `checklist` (59 QCOM HID rows), `gap_hid_audit`, `gaps` identical both sides.

| Device / HID | merged8 | merged9 | checklist verdict (both) |
|---|---|---|---|
| LLC `QCOM148C` | hid QCOM148C, `LLC _HRV=1`, subsys SEC07150 | identical | `NO-INF-GAP` (no QCOM148C INF in the 13-patch subset) |
| BAME `QCOM140A` (+ BAM1 same HID) | hid QCOM140A, `BAME _HRV=None` (no `_HRV` name in block), subsys SEC07150 | identical | `NO-INF-GAP` (no QCOM140A INF in subset) |
| QWLN (child of AMSS) | no `_HID`/`_HRV` ( `_ADR Zero` + `_CRS` only) → absent from parsed device list | identical | parent AMSS `QCOM141E` = `READY-SEC07150-PATCHED` both, INFs `qcsubsys7150`/`qcsubsys_ext_mpss7150`/`mcfg_subsys_ext7150` patched identical (§3) |
| TSC1 `STFT556A` | hid STFT556A, subsys SEC07150, hrv None | identical | no checklist row (checklist filters QCOM HIDs); bind via external INF below |
| UFS0 `QCOM24A5` | hid QCOM24A5, subsys SEC07150, hrv None | identical | `NO-INF-INBOX-STORAGE` both |

- Why the 3 fixes cannot move any bind here: all three deletions are inside `_CRS` `ResourceTemplate`s (LLC IRQ614, BAME IRQ199, QWLN window). `parse_dsdt` reads only `_HID`/`_CID`/`_SUB`/`_HRV`/`PSUB` from the direct device segment — none of those lines changed (MERGED9 DSL diff = exactly the 3 `_CRS` deletions). INF patching likewise never reads the DSDT.
- TSC1 / STFT556A touch: TSC1 `_HID "STFT556A"` unchanged both DSDTs (parsed device above). Its INF is the external package `vendor/drivers/fingertips556a/FingerTipS556A.inf` (4968B, read-only check: binds `ACPI\STFT556A`), not a Moorea patch target, so it is not in the 13-INF subset staging; stage `--verify` allowlists `fingertips556a/FingerTipS556A.inf` for when it is staged alongside. No change on either side.
- QCOM24A5 UFS: UFS0 row `NO-INF-INBOX-STORAGE` both (in-box Windows storage driver binds it on sisters; no Moorea BSP INF). The future `vendor/drivers/uke_ufs/uke_ufs.inf` is not present yet (that dir holds only `README-STAGING.txt`: built trio lands there after a Windows build) and is allowlisted in `--verify` anticipatorily. No change on either side.
- `gaps` identical both: `hids_without_inf` 52 HIDs (incl. QCOM148C, QCOM140A, QCOM24A5, QCOM2466), `inf_hid_codes_without_dsdt_hid_or_cid` = [1424, 142B, 142C] both.

## 5. Manifest delta — named, nothing unexplained

Recursive manifest diff merged8 vs merged9: `manifest_diff_nodes=3`, `unexplained_deltas=0`.

| # | Manifest path | merged8 → merged9 | Classification |
|---|---|---|---|
| 1 | `dsdt.path` | `acpi/merged8/a71-merged8.dsl` → `acpi/merged9/a71-merged9.dsl` | direct consequence of the `--dsdt` switch under test; the two DSLs differ by exactly the 3 fixes (MERGED9 §2) |
| 2 | `dsdt.sha256` | `4109e684…4d4` → `c7941fae…35b` | same — hash of the DSL changed by the 3 `_CRS` deletions |
| 3 | `staging.out` | `tmp/phase-stage9/out8` → `tmp/phase-stage9/out9` | run artifact: distinct out dirs deliberately chosen so both staged trees could be byte-compared; named here, zero effect on any INF/bind field |

Every other manifest node is identical: `infs` (13 entries, §3), `patches` (6 applied, same sha/targets/method), `summary`, `checklist`, `gap_hid_audit`, `gaps`, `pil_ext_patch`/`aud_patch`/`mcfg_patch` (=APPLIED), `source`. There is no delta beyond rows 1–3, and rows 1–2 are the 3 fixes seen through the DSL hash. Verdict `STAGE9-CLEAR` (not DELTA-NAMED: no unexplained driver-binding delta exists to name; not BUG-FIXED: no stage bug exposed, `scripts/stage-drivers.py` untouched at sha `9d873d38…c5`).

## 6. Harness, seed, cleanup, deliverables

`scripts/test-stage9.py` (stdlib, `nice -n 10`, ≤60s): validates this audit's tokens + live stage sha, rebuilds the §1 seed in fresh `tmp/phase-stage9/`, re-stages merged8 AND merged9 live asserting `staged 13 INFs (13 patched)` + `VERIFY PASS: 13 INFs` for merged9 (and merged8), asserts per-INF/checklist/gap equality, staged-byte equality 13/13, manifest diff == exactly the 3 named nodes, parsed-device equality with LLC/BAME/TSC1/UFS0/QWLN spot checks, then removes scratch and asserts absent.
- Normal: PASS rc0 (`logs/phase-stage9-harness.log`).
- Seed `--seed`: flips count token `staged 13 INFs (13 patched)` → `staged 99 INFs (99 patched)` in a tmp copy, token check FAIL rc1 (`logs/phase-stage9-seed.log`); post-cleanup rerun PASS + seed FAIL again (`logs/phase-stage9-harness-postclean.log`, `logs/phase-stage9-seed-postclean.log`), then scratch removal verified absent (`logs/phase-stage9-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this file, `scripts/test-stage9.py`, `logs/phase-stage9-*.log`. No `scripts/stage-drivers.py` change (no bug exposed). Scratch `tmp/phase-stage9/` removed and verified absent. No EDK2 build, no emulation.
