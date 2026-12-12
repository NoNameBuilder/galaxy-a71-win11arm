# DISPLAY1 audit — A71 panel display-path gap analysis for Windows

Lane DISPLAY1 (user priority override; prior FUZZFIX39 fuzz WIP discarded — its scratch deleted, no fuzz deliverables from this lane). Read-only analysis + copy-based patch SPEC only. No builds, no device/flash, no emulation. Scratch only `tmp/phase-display1/` (removed at lane end, verified absent). Harness `scripts/test-display1.py` (stdlib, `nice -n 10`). Logs `logs/phase-display1-*.log`. Prior lane FUZZFIX39 scratch `tmp/phase-fuzzfix39/` was deleted at pivot.

**VERDICT: DISPLAY-GAP-NAMED** — GPU0 INF-bind is YES and pre-Windows GOP/panel-init is present, but the Windows-runtime panel path has named gaps (top: DXKM binary carries no A71 panel identity, `_DOD` is a `{Zero}` stub, no MDP/DSI/panel/backlight ACPI beyond GPU0). Panel timings are present on disk, so this is not DISPLAY-BLOCKED-INFO overall; the INFO-NEEDED items are the valid `_DOD` id, sister `_BCL/_BCM` shape, and on-device DXKM behavior (§5).

Read this lane: `acpi/merged9/a71-merged9.dsl` (+ checker), `vendor/drivers/` INF census, `acpi/GPUWIN-AUDIT.md`, `acpi/DISPDXE-AUDIT.md`, `FD16BUILD-AUDIT.md`, `HAKIOSORIG1-AUDIT.md`, `INVENTORY.md` Display section, feed tree `/home/signalss/a71/uefi`, hakios tree `/home/signalss/a71/hakios`, mainline dtsi/dts under `/home/signalss/a71-mainline/` (checker inputs, labeled as such).

## 1. Panel identity (feed/hakios trees only)

Panel: **Samsung S6E3FA9 AMB667UM06, 1080×2400, DSI COMMAND mode (not video mode), 4 lanes.** The lane premise "DSI video mode?" is contradicted by tree evidence:

- Feed descriptor `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml:2`: `<PanelDescription>ss a71 S6E3FA9 AMB667UM06 Command Mode Panel (1080x2400 24bpp)</PanelDescription>`; `:11` `<HorizontalActive>1080</HorizontalActive>`, `:18` `<VerticalActive>2400</VerticalActive>`, `:35` `<DSIBitClockFrequency>1176500000</DSIBitClockFrequency>`, `:41` `<DSILanes>4</DSILanes>`, `:49` `<DSITEUsingDedicatedTEPin>True</DSITEUsingDedicatedTEPin>`, `:50-51` TE sync pos/init `2400`, `:56-75` `<DSIInitSequence>` (ends `FF 78` / `05 29`), `:76-81` term sequence, `:83-85` BacklightType 3 / PmicControlType 2 / reset `0 1000 1000 10000 0`. Timings: HFP 120 / HBP 122 / HSP 121 (`:12-14`), VFP 248 / VBP 16 / VSP 2 (`:19-21`), refresh `0x3C0000` (`:42`). Source comment `:3-9`: node `ss_dsi_panel_S6E3FA9_AMB667UM06_FHD` of the live bootloader DT.
- Hakios tree: `drivers/board/panel_s6e3fa9_init.inc:4` "TX ON: dsi_panel_S6E3FA9_AMB667UM06_fhd_octa_cmd.dtsi:1225-1264", `:6` TX OFF source, `:8-9` reset sequence `<0 10>, <1 10>`; `build/boards/board_table.h:16,41` panel model `S6E3FA9_AMB667UM06`; `board_table.h:24` backlight `.type = HAKIOS_BACKLIGHT_DCS, .video_mode = 0` (cmd mode); `drivers/board/panel_s6e3fa9.c:90` model-strict gate. Hakios `workbench/panel_s6e3fa9_test.c:7` notes "the real tables live outside the tree" (test synthetics only) — the full DCS table is in `panel_s6e3fa9_init.inc`.
- `INVENTORY.md:23-27`: "Panel `S6E3FA9_AMB667UM06_FHD`, 1080×2400 AMOLED, cmd-mode, 4 DSI lanes, `lcd_id 0xC14400`; reset TLMM GPIO11, TE GPIO10."
- Absent where expected: `Resources/DTBs/a71.dtb` has no `panel` string (DISPDXE §4 string-scan) — panel selection is not in the DTB; it lives in the stock DisplayDxe binary / XML above. Resolution 2400×1080 (portrait 1080×2400) is therefore VERIFIED, mode corrected to CMD.

Secondary context (not feed/hakios): mainline `sm7150-samsung-a71.dts:2206` `compatible = "samsung,s6e3fa9-amb667um06"`, reset `tlmm 11`, `:55-62` simple-framebuffer `width <1080> height <2400>` at `0x9C000000`.

## 2. ACPI scopes (merged9) vs SM7150 dtsi display nodes

Checker (this lane, `logs/phase-display1-checkacpi.log`): `SUMMARY pass=74 fail=0 warn=38`, `RESULT PASS` rc0 — matches the 74/0/38 class. GPU-relevant checker lines: `PASS addr-dts MON0 line1037 0x0ae00000 in DTS reg`, `PASS irq-trigger/irq-complete _SB.GPU0 … nodes=[mdss_mdp: display-subsystem@ae00000 (sm7150.dtsi:1992)]`, `PASS cls-format _SB.GPU0 line999 _CLS … {0x01,0x03,0x00}`.

Merged9 display-pipeline scopes (all under `\_SB`; quote `acpi/merged9/a71-merged9.dsl`):

| Scope | Lines | Identity/resources (verbatim gist) |
|---|---|---|
| `GPU0` | :994-1047 | `_HID "QCOM143A"` :996; `_SUB` alias PSUB :997; `_UID Zero` :998; `_CLS {0x01,0x03,0x00}` :999; `_HRV 0x7C` :1000; `_DEP` 10 targets :1009-1021 (MMU0/MMU1/IMM0/IMM1/PEP0/PMIC/PILC/RPEN/TREE/SCM0); `_CRS` `Memory32Fixed(ReadWrite, 0x0AE00000, 0x00151000)` + `Interrupt … {0x73}` :1033-1041; `_DOD Package (0x01) { Zero }` :1046 |
| `GPU0.MON0` | :1001-1004 | `Device (MON0)` + `_ADR Return (Zero)` only — no `_HID` |
| `IMM0`/`IMM1` | :976-988 | `_HID "QCOM149B"`, `_UID Zero/One` (GPU0 `_DEP` companions) |
| `MMU0`/`MMU1` | :299/:400 (GPUWIN merged8 refs) | `_HID "QCOM1409"`, `_HRV 0x0001` (apps/adreno SMMU) |

Header comment merged9:990-993: "Display/GPU placeholder only … No GPU acceleration claimed; basic display path is UEFI GOP/simplefb (framebuffer @0x9C000000 in A71 dts). DXKM INF carries a SUBSYS_SEC07150 line … but bind is unproven." _DOD comment :1042-1045: "sister _DOD Package {0x24321} is the AVS0 camera child _ADR (surya:38609-38615), not a panel ID; no AVS0/panel child exists here. Zero placeholder keeps sister shape until a real display child is traced." No-backlight grep: `_BCL` 0 hits in merged9, no `_DOS`; `_DOD` appears only at :1046 (+comments). No `Device (MDP/DSI/PANEL/DISP/MDSS/DPU)` scope exists.

SM7150 dtsi display nodes (checker input tree `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi`):

- `:1992-1994` `mdss_mdp: mdss: display-subsystem@ae00000 { compatible = "qcom,sm7150-mdss"; reg <0 0x0ae00000 0 0x1000>; …` IRQ `:2007` `GIC_SPI 83` (= ACPI 0x73, matches GPU0 `_CRS`).
- `:2015-2019` `mdp: display-controller@ae01000 { compatible = "qcom,sm7150-dpu"; reg <0x0ae01000 0x8f000>, <0x0aeb0000 0x2008>; reg-names "mdp","vbif" }`; `:2051-2053` `mdp_intf1_out → &dsi0_in`.
- `:455-458` `mdss_dsi1: dsi@ae96000` (disabled stub), `:460-463` `mdss_dsi0_pll: dsi-pll@ae94a00`, `:465-468` `mdss_dsi1_pll: dsi-pll@ae96a00`; mainline a71 dts `:2200-2227` enables `&dsi0` + `panel@0` + `&mdss_dsi0_phy`, all inside GPU0's `_CRS` window `0xAE00000+0x151000` (covers mdss/mdp/dsi0+pll).
- `:1803-1808` `gpu: gpu@5000000 { compatible = "qcom,adreno-618.0","qcom,adreno"; reg-names "kgsl_3d0_reg_memory","cx_mem","cx_dbgc"; iommus <&adreno_smmu 0> }`; `:1968-1969` `adreno_smmu: iommu@5040000`.

So merged9 collapses the whole DT display hierarchy (mdss+mdp/dpu+dsi0+phy → GPU0 + MDSS window) into one HID-bearing device — correct collapsing for the DXKM INF match (§3), but no child exposes _DOD ids, EDID, or brightness to Windows.

## 3. Windows driver bind (staged INFs vs HID tokens)

Census reproduced live this lane (`logs/phase-display1-inf2.log`): **110 INFs** under `vendor/drivers/` (claim verified). INFs are UTF-16LE; decode accordingly (naive UTF-8 read finds nothing — first-pass log `phase-display1-inf.log` is the negative control). Only Display-class INF in all 110: `Drivers/Graphics/DXKM/qcdx7150.inf` (`Class = Display` :16).

| ACPI token (merged9) | Binder INF (Models line) | Verdict |
|---|---|---|
| `GPU0` `QCOM143A` | `qcdx7150.inf:102` `ACPI\QCOM143A` (plain) + `:103` `VEN_QCOM&DEV_143A`; SEC line `:107` `…&DEV_143A&SUBSYS_SEC07150` → `QCDX_Inst_IDP_7150` (:102-108 full set incl. REV_0D13/0912, SUBSYS_IDP07150/IDPA7150) | **BIND-YES** (plain; SEC-ready) |
| `MMU0/MMU1` `QCOM1409` | `qcsmmu7150.inf:44,47` `ACPI\VEN_QCOM&DEV_1409&REV_0001` ×2 (no plain line; literal `QCOM1409` string occurs in 0 INFs) | **BIND-YES (REV-qualified)** |
| `IMM0/IMM1` `QCOM149B` | `qciommu7150.inf:40` `ACPI\QCOM149B` | **BIND-YES** |
| `GPU0.MON0` (no `_HID`) | none | **NEGATIVE** by design (`_ADR` child, nothing to match) |
| MDP/DSI0/DSI-PHY/panel/backlight scopes | none exist in merged9; no panel/DSI INF among 110 (`S6E3FA9` 0 INFs; full-text `kgsl`/`dsi` 0; `mdp` only IOMMU/SMMU comment/HKR lines) | **NEGATIVE** — not enumerated |

Cross-check vs prior audits: **REPRODUCED, not contradicted.** `acpi/GPUWIN-AUDIT.md` (merged8) verdicts 1-4 match token-for-token on merged9 (same GPU0/IMM/MMU set, qcdx SEC line present via `moorea-a71-subsys.patch`, patch verdict NEGATIVE/no new patch). Differences are line drift only (merged9 GPU0 :994-1047 vs merged8 :994+). GPUWIN §5 already named the panel gap: "the S6E3FA9 panel is not Windows-driver-bound via ACPI stud… GPU0 carries only the MDSS `_CRS` window + `_DOD {Zero}` stub." `INVENTORY.md:31-34`: DXKM "driver-bound on QRD/IDP only; not exercised on A71", sister GPU ❌ in Windows. Static bind-ready ≠ runtime display (§4, §5-G1).

Binary evidence inside DXKM (this lane, `logs/phase-display1-dxkm.log`, `phase-display1-dxkm2.log`): `qcdxkm7150.sys` (2875504 B) contains generic display-engine strings (`DSI` ×105 ASCII, `mdss` ×65, plus `Connection: DSI Video mode` / `Connection: DSI Command mode)`, `MDP_REGS`, `MIPI_DSI_REGS`, clock names) — the miniport programs MDP/DSI itself — but **`S6E3FA9` count 0 (ASCII and UTF-16), `AMB667` 0**. There is no A71-panel identity in the Windows display binary; whichever panel data the SEC/IDP_7150 install section carries was authored for the IDP7150 reference platform, not proven for this cmd-mode Samsung panel.

## 4. Mu-Silicium display code pre-Windows (feed tree)

- Driver: stock XBL binary `Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi` (316K on disk), packaged `Platforms/Samsung/a71Pkg/Include/DXE.inc:67` + `APRIORI.inc:82` under `!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1` (`a71.dsc:26` sets 1 for a71); the `!else` branch packages `SiliciumPkg/Drivers/SimpleFbDxe` (not taken on a71). No MDP/DSI-named DXE driver directory exists under `Silicon/Qualcomm/QcomPkg/Drivers` (only `DisplayReEnablerDxe` matches display-ish names, §4 below) — MDP/DSI programming pre-Windows is inside the stock DisplayDxe binary.
- Panel data inside DisplayDxe.efi (DISPDXE §4, reproduced): strings `samsung_panel_power_up`, `samsung_panel_reset`, `samsung_check_support_panel`, `samsung_panel_select_xml_data` (×1 each); panel list `S6E3FA9` ×14, `ANA6705` ×14, `NT36672` ×6, `Panel_boe_amoled_fhd_plus_dsc_cmd.xml` ×1. Panel selection/init lives in the Samsung binary; a71 `RAW.inc` carries no panel-XML FREEFORM (the `Panel_ss_a71_S6E3FA9_fhd_cmd.xml` file exists in the tree but is not packaged as RAW — DXE.inc:67 binary path is the live one).
- GOP mode quirk pinned: `a71.dsc:99-117` — stock DisplayDxe leaves `MaxMode == 0xFFFFFFFF`; QueryMode(0) reports `{4096,1080}` (stride/width swap, panel native 1080×2400 at :106-113), so `PcdVideoHorizontalResolution|4096`, `PcdVideoVerticalResolution|1080` (:116-117) pin GraphicsConsole to mode 0. Pre-Windows display therefore works via GOP over the DisplayDxe-initialised panel (INVENTORY: "hakios DisplayDxe GOP exercised").
- `DisplayReEnablerDxe`: panel-neutral Off→On `DisplayPower` protocol toggle, no panel IDs/registers (DISPDXE §2); adjudicated INERT-BLOAT/not-needed on Samsung (§3: 0/27 Samsung packages); dropped by `patches/a71pkg-fv-trim-fix.patch` (comment-only), which FD16BUILD stack applied ("fv-trim-fix" in stack, §Stack 4). Reopen only on on-device evidence, at surya placement after DisplayDxe.
- FD stacks: `FD16BUILD-AUDIT.md` lists no display driver by name; its stack includes the fv-trim-fix (ReEnabler dropped) and "extracted 42 drivers, missing 0" (stock XBL DXE set incl. DisplayDxe from the tree `Binaries/`). `HAKIOSORIG1-AUDIT.md` likewise: 42 stock `.efi` extracted from `xbl.elf` (Step 3), no display enumeration in the audit. Neither audit contradicts the tree state above; neither proves the FD FV contains DisplayDxe by name — tree packaging (DXE.inc:67) is the evidence.
- Split of ownership: pre-Windows (panel bring-up, GOP, splash framebuffer at `0x9C000000` reserve) = DisplayDxe. Windows runtime (MDP pipes, DSI transfers incl. cmd-mode TE streaming, backlight) = DXKM miniport once it starts on GPU0. Windows Boot Manager can paint via inherited GOP framebuffer early, but sustained Windows display depends on DXKM taking over — exactly where §3 binary evidence goes silent on this panel.

## 5. Ranked gaps + copy-based patch SPEC (no edits applied)

| # | Gap | Class | Minimal copy-based SPEC (files+lines in copy tree) / INFO-NEEDED |
|---|---|---|---|
| G1 (top) | **Windows-runtime panel bring-up**: no MDP/DSI/panel ACPI child; `_DOD {Zero}` stub (merged9:1046, invalid as a display-out id); DXKM binary has no A71 panel (`S6E3FA9`=0, §3). If DXKM starts with IDP7150 panel data, expect black/garbled after GOP handoff. | (a) no ACPI scope + (c) no Windows panel-init | SPEC (negative-safe, copy only): in a scratch copy of `acpi/merged9/a71-merged9.dsl`, do **not** invent `Device (MDP0/DSI0/PANEL)` — no INF among 110 matches such a HID (GPUWIN §1/§5 reproduced), so an invented node binds nothing and only risks checker/duplicate breakage. The only disk-evidence-safe change is deferred until INFO: **USER-HARDWARE-INFO-NEEDED** — (i) valid A71 `_DOD` id(s) (sister `0x24321` is a camera `_ADR`, merged9:1042-1045 — copying it is wrong; no valid id exists on disk this lane), and (ii) on-device log: does `QCDX_Inst_IDP_7150` (SEC07150 install) drive the cmd-mode panel or fail/black? Panel timings themselves are NOT missing (§1 XML + hakios inc). |
| G2 | **No panel/DSI INF** | (b) no INF | SPEC NEGATIVE: none. `qcdx7150.inf` is the sole Display INF and already binds GPU0 (§3); a panel INF without an ACPI HID to match it is inert. Revisit only if G1 device log shows DXKM expects a separate display device. |
| G3 | **GOP/panel-init pre-Windows** | (c) | **No gap (UEFI side)** — DisplayDxe + pins present (§4). SPEC: none in DXE. `DisplayReEnablerDxe` re-add only per DISPDXE FD9 instruction on on-device evidence, exact placement after DisplayDxe in `DXE.inc`/`APRIORI.inc` — not recommended from disk evidence. |
| G4 | **Backlight / pwr sequencing** | (d) | Gap named: merged9 has no `_BCL`/`_BCM` (0 hits) under GPU0/DPPN; brightness control to Windows is therefore unspecified. Panel-side data exists: XML `BacklightType 3 / PmicControlType 2` (:83-84), hakios backlight DCS `video_mode=0` (board_table.h:24), reset/TE GPIOs (INVENTORY §1). SPEC (copy tree): add `_BCL`/`_BCM` under `GPU0` in the merged9 DSL copy mirroring a traced sister shape — sister DSL lines are not on disk in this lane → **USER-HARDWARE-INFO-NEEDED**: sister `_BCL/_BCM` verbatim shape (surya/a52q) or DXKM registry brightness keys, whichever the on-device DXKM log shows it consuming. Touch itself is not gapped here: `TSC1` present (merged9:781). |

Net: boot-splash display path (UEFI GOP → Windows Boot Manager framebuffer) is bindable-as-is; sustained Windows display is **not proven and statically gapped at G1/G4**. First device test that resolves G1: boot FD16-class image with DXKM installed, capture whether display survives DXKM start and what `QCDX_Inst_IDP_7150` programmed (panel on/off/black), plus Device Manager hardware IDs for GPU0 (confirm plain vs SUBSYS match, cf. GPUWIN MMU residual).

## 6. Harness

`scripts/test-display1.py` (stdlib only): runs `scripts/check-acpi.py` on merged9 (rc0 + `SUMMARY pass=74 fail=0 warn=38` + `RESULT PASS`); merged9 token asserts (GPU0 `QCOM143A`, `_DOD` Zero stub, MON0, `QCOM149B`×2, `QCOM1409`×2, MDP/DSI/PANEL/DISP negatives, no `_BCL`); live INF census (110, Display-class == {qcdx} only, plain 143A/149B lines, SEC07150 DEV line, REV_0001 1409 lines, no `S6E3FA9` INF); DXKM binary asserts (`DSI` strings present, `S6E3FA9`/`AMB667` absent); feed-tree asserts (panel XML cmd 1080×2400/4 lanes/init-seq, DXE.inc DisplayDxe packaging, DisplayDxe.efi present); audit tokens (`DISPLAY-GAP-NAMED`, `BIND-YES`, `USER-HARDWARE-INFO-NEEDED`). `--seed` flips `QCOM143A→QCOM9999` in a tmp copy of `qcdx7150.inf` under `tmp/phase-display1/seed/` → bound check FAILs, exit 1 (expected). Logs: `logs/phase-display1-harness.log`, `logs/phase-display1-seed.log`, `logs/phase-display1-harness-postcleanup.log`.
