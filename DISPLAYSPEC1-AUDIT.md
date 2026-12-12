# DISPLAYSPEC1 audit — DISPLAY1 top gap G1 spec validation on scratch copy of merged9

Lane DISPLAYSPEC1 (display priority). LIGHT: no repo ACPI edits, no builds, no device, no QEMU. Python stdlib + `scripts/check-acpi.py` only, `nice -n 10`, ≤10s/checker case, wall ≤45s/run. Scratch only `tmp/phase-displayspec1/` (created by harness, deleted + verified absent at end of every run). Parallel lane MERGED10GPU1 owns `patches/merged10-gpu0-crs.patch` — untouched by this lane (exists on disk, never read for edit, never modified). This lane's (not exported) patch would base on merged9: base=merged9, combine-check-needed-with-gpu0-patch.

**VERDICT: DISPLAYSPEC-STOP-SPEC-GAP** — DISPLAY1 §5-G1 is a negative/deferred spec: it forbids inventing an MDP/DSI/panel child and defers any `_DOD` change until USER-HARDWARE-INFO-NEEDED values exist. Those values are still missing (below), so no child scope and no `_DOD` change were applied, NO-PATCH-EXPORTED, `patches/merged10-display-child.patch` absent, NOT-APPLIED. No guessing.

Base DSL (full path): `/home/signalss/galaxy-a71-win11arm/acpi/merged9/a71-merged9.dsl` — 161533 B, sha256 `c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b` (spot-checked before/after, §4; identical to MERGED9-AUDIT.md §1).

## 1. G1 spec as written in DISPLAY1-AUDIT.md (quoted, not reinterpreted)

- Panel identity (DISPLAY1 §1): Samsung S6E3FA9 AMB667UM06, **1080x2400**, DSI **COMMAND mode** (not video), 4 lanes. Feed XML `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml`: HorizontalActive 1080 (:11), VerticalActive 2400 (:18), DSIBitClockFrequency 1176500000 (:35), DSILanes 4 (:41), timings HFP 120 / HBP 122 / HSP 121 (:12-14), VFP 248 / VBP 16 / VSP 2 (:19-21), refresh `0x3C0000` (:42).
- Current merged9 state (DISPLAY1 §2, re-verified this lane): single `GPU0` scope (`acpi/merged9/a71-merged9.dsl:994-1047`), `_HID "QCOM143A"` :996, `_CRS Memory32Fixed(ReadWrite, 0x0AE00000, 0x00151000)` + `Interrupt … {0x73}` :1037-1038, child `MON0` (_ADR only, no _HID) :1001-1004, `_DOD Package (0x01) { Zero }` stub :1046. No `Device (MDP/DSI/PANEL/DISP/MDSS/DPU)` scope exists. No `_BCL` (0 hits — G4, not G1).
- UEFI GOP path present (DISPLAY1 §4): stock DisplayDxe + GOP mode pins in `a71.dsc:99-117`; pre-Windows panel bring-up is NOT the gap.
- G1 spec text (DISPLAY1 §5, G1 row, verbatim gist): "do **not** invent `Device (MDP0/DSI0/PANEL)` — no INF among 110 matches such a HID (GPUWIN §1/§5 reproduced), so an invented node binds nothing and only risks checker/duplicate breakage. The only disk-evidence-safe change is deferred until INFO: **USER-HARDWARE-INFO-NEEDED** — (i) valid A71 `_DOD` id(s) (sister `0x24321` is a camera `_ADR`, merged9:1042-1045 — copying it is wrong; no valid id exists on disk this lane), and (ii) on-device log: does `QCDX_Inst_IDP_7150` (SEC07150 install) drive the cmd-mode panel or fail/black? Panel timings themselves are NOT missing (§1 XML + hakios inc)."

So the spec'd change set is: child scopes = none (explicitly forbidden), `_DOD` change = deferred. There is no positive child/_DOD edit to apply "exactly as spec'd".

## 2. Present vs missing spec values

Present (NOT gaps — verified in DISPLAY1 §1/§2 and merged9):

| Value | Present evidence |
|---|---|
| Panel timings | S6E3FA9 cmd-mode 1080x2400, HFP/HBP/HSP 120/122/121, VFP/VBP/VSP 248/16/2, bitclock 1176500000, 4 lanes (XML above) |
| GPU0 base / IRQ | `0x0AE00000+0x151000`, ACPI `0x73` (merged9:1037-1038; DT mdss `display-subsystem@ae00000` sm7150.dtsi:1992, GIC_SPI 83 → 83+32=115=0x73) |
| DT display bases (context only) | mdp/dpu `0x0ae01000+0x8f000` + vbif `0x0aeb0000+0x2008` (sm7150.dtsi:2015-2019) — quoted in DISPLAY1 §2 as checker-input context, **not** assigned by the spec to any new ACPI child `_CRS` |
| GOP path | DisplayDxe + pins (DISPLAY1 §4) |

Missing (the STOP reasons — exact values needed, none guessed):

| Token | Missing value | Why it blocks |
|---|---|---|
| GAP-DOD-ID | Valid A71 `_DOD` id(s) for the S6E3FA9 panel output | `_DOD {Zero}` at merged9:1046 is invalid as a display-out id, but the only candidate on disk, sister `0x24321`, is the AVS0 **camera** child `_ADR` (surya:38609-38615, merged9:1042-1045 comment) — copying it is wrong. No valid id exists in DISPLAY1, merged9, or the cited trees. |
| GAP-CHILD-HID | Exact child scope name(s) + `_HID` + `_CRS` partition for any MDP/DSI/panel child | Spec forbids inventing `Device (MDP0/DSI0/PANEL)`: no INF among 110 matches such a HID, so it would bind nothing. Any child `_CRS` carved from GPU0's `0x0AE00000+0x151000` window also risks checker Memory32Fixed overlap FAIL. No spec assignment of DT bases (mdp/dsi0/phy) to ACPI children exists to apply. |
| GAP-DXKM-ONDEVICE | On-device log: does `QCDX_Inst_IDP_7150` (SEC07150) drive the cmd-mode S6E3FA9 panel, or fail/black after GOP handoff? | DISPLAY1 §3: DXKM binary has `S6E3FA9` count 0 — panel data is IDP7150-authored, unproven for this panel. Applying a `_DOD`/child change before this log exists is guessing at driver expectations. |

Adjacent, out of G1 scope (not a patch input here): G4 backlight — sister `_BCL`/`_BCM` verbatim shape also USER-HARDWARE-INFO-NEEDED (DISPLAY1 §5-G4).

## 3. Checker (scratch copy only, same mode as baseline)

Invocation (MERGED9-AUDIT §3 / DISPLAY1 §2): `nice -n 10 python3 scripts/check-acpi.py <dsl>`. AML compile method: the checker itself compiles the DSL in-process via `iasl -vw 6035 -p <tmpdir>/DSDT <input>` (`scripts/check-acpi.py:874`, §1 gate) — no separate AML build step, nothing written to repo.

This lane copied merged9 to `tmp/phase-displayspec1/a71-merged9.dsl` (hash identical to repo, c7941fae…435b) and ran the checker on the scratch copy:

- Before (= only state in STOP branch; no change applied, so no "after" exists): rc0, `SUMMARY pass=74 fail=0 warn=38`, `RESULT PASS` — exactly the DISPLAY1/MERGED9 baseline 74/0/38 (`logs/phase-displayspec1-checker-before.log`; display-scope: `PASS addr-dts MON0/GPU0 … 0x0ae00000 in DTS reg`, `PASS irq-trigger _SB.GPU0 … mdss_mdp: display-subsystem@ae00000 (sm7150.dtsi:1992)`, `PASS cls-format _SB.GPU0 line999`).
- After: N/A — STOP-SPEC-GAP, zero spec'd edits applied. Checker delta: none (pass/fail/warn unchanged by construction; display-scope warnings delta = 0). Inventing a child would have been the only way to produce a delta, and the spec forbids it.

## 4. Diff scope / patch status

- Diff vs repo merged9: 0 hunks, 0 lines (no edits applied to the scratch copy). Out-of-scope hunks: none. (FAIL token for out-of-scope diff: not triggered — there is no diff.)
- Patch: `patches/merged10-display-child.patch` — **absent** (checked before export decision; absent = correct for STOP branch). If a future lane exports it from resolved GAP values, header must state: DISPLAY1 G1 ref, base=merged9 + combine-check-needed-with-gpu0-patch (`patches/merged10-gpu0-crs.patch`, parallel MERGED10GPU1 lane), base counts 74/0/38, NOT-APPLIED.
- Repo merged9 hash spot: before `c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b`, after harness runs identical (harness asserts equality every run; `logs/phase-displayspec1-hash.log`).

## 5. Harness

`scripts/test-displayspec1.py` (stdlib only): asserts DISPLAY1 spec tokens (`do **not** invent`, `USER-HARDWARE-INFO-NEEDED`, `0x24321`, valid `_DOD` id phrase); merged9 state tokens (`QCOM143A`, `_DOD {Zero}` stub, `0x0AE00000, 0x00151000`, `{ 0x73 }`, no MDP0/DSI0/PANEL child, no `_BCL`); audit gap tokens (GAP-DOD-ID, GAP-CHILD-HID, GAP-DXKM-ONDEVICE, DISPLAYSPEC-STOP-SPEC-GAP, base=merged9, combine-check-needed-with-gpu0-patch, NOT-APPLIED); no patch file; scratch copy + live checker rc0 `SUMMARY pass=74 fail=0 warn=38` on the scratch copy; repo merged9 hash before==after; scratch self-cleaned + verified absent. `--seed` flips `GAP-DOD-ID`→`GAP-DOD-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Logs: `logs/phase-displayspec1-checker-before.log`, `logs/phase-displayspec1-hash.log`, `logs/phase-displayspec1-harness.log`, `logs/phase-displayspec1-seed.log`, `logs/phase-displayspec1-harness-postclean.log`, `logs/phase-displayspec1-seed-postclean.log`, `logs/phase-displayspec1-cleanup.log`.

Verdict: **DISPLAYSPEC-STOP-SPEC-GAP**. Resolve GAP-DOD-ID + GAP-DXKM-ONDEVICE on device first; only then can a base=merged9 display patch be spec'd without inventing nodes.
