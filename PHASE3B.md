# Phase 3b — WLAN/BT ACPI fragment + touch/charger survey

Host-side only (no device touched). Parallel lane B: nothing in
README/RESEARCH/Makefile/fd-build/a71Pkg edited. `acpi/a71.dsl`
read-only input; fragment proven against a temp merged copy.

## Status

- **Fragment compiles: YES.** `scripts/test-extra-acpi.sh` →
  merged 620-line DSDT (a71.dsl + `acpi/extra-wlan-bt.dsl`) →
  iasl 0 errors, 1 pre-existing warning, 27 remarks, 3509-byte AML.
  Log: `logs/phase3b-iasl.log`.
- New files only: `acpi/extra-wlan-bt.dsl`, `acpi/extra-AUDIT.md`,
  `PHASE3B.md`, `scripts/test-extra-acpi.sh`, `logs/phase3b-iasl.log`.
  Scratch clones in `tmp/phase3b/` removed after run.
- Sources cloned shallow into scratch at exact commits:
  Silicium-ACPI@d95abf4, windows_silicon_qcom_moorea@3a2f39b
  (both `git rev-parse` verified), Lineage
  android_kernel_samsung_a71@1ba7a90 (sparse). A71 DT from local
  `/home/signalss/a71-mainline/` trees (mainline + android).

## Evidence table

Confidence: declared < enumerated < driver-bound (per INVENTORY scale).

| Device (ACPI name) | HID | SUBSYS | Source | Confidence |
|---|---|---|---|---|
| UAR4 (SE3 HS-UART) | QCOM1418 | SEC07150 (_SUB) | surya:27122-27159; A71: r07:2752 frag27 + :8216 symbol, sdmmagpie-qupv3.dtsi:132-150, dtsi:1925 | enumerated (MMIO/IRQ/GPIO); BT assignment **declared** (inferred, see blockers) |
| BTH0 | QCOM1471 | SEC07150 | surya:43718-43752 verbatim; morea BT INF :44-47 + phase2 patch | driver-bound (Moorea INF names it); A71 bind unproven |
| AMSS | QCOM141E | SEC07150 (**divergence**: sisters have no _SUB) | surya:29379-29401; A71 IRQ SPI266 dtsi:2582 / sdmmagpie.dtsi:2653 | enumerated IRQ; _SUB propagation to QCMS child driver-bound (qcsubsys INF:55-59 shape) |
| AMSS.QWLN | (none, _ADR 0) | — | surya:29403-29504; A71 MMIO1 dtsi:2306, MMIO3 dtsi:309/r07:4171, IRQs SPI414-425 dtsi:2309-2320 | enumerated except MMIO2 0x0C250000 (**sisters-only, unverified A71**) |
| COEX | QCOM145F | SEC07150 | surya:29508-29511; morea QcLteCoexMgr7150.inf:35 plain | driver-bound (plain HID) |
| WLAN (QCOM142B) | — **not an ACPI device** | SEC07150 on QCMS child | morea qcsubsys7150.inf:194-202 creates QCMS child; WLAN INF:30-34 binds QCMS\VEN_QCOM&DEV_142B&SUBSYS_SEC07150 (phase2 patch) | driver-bound via AMSS/qcsubsys; **no SDIO/PCIe/DiagPort ACPI form exists on any sister** |

No duplicate device names vs phase-2 DSDT (UFS0/USB0-child/UARD/
IC00/IC07/IC09 etc.): fragment adds UAR4/BTH0/AMSS/QWLN/COEX —
zero collisions, zero MMIO/IRQ overlaps (programmatic check;
detail in extra-AUDIT.md). UARD (SE8 debug) untouched; BT uses UAR4.

## What still blocks bind/start

1. **Not wired in yet** — fragment is proven only as a temp merge.
   FD-wiring agent owns the real include (steps below).
2. **AMSS INF gap:** phase-2 patch added SEC07150 to WLAN/BT INFs
   but **not** to qcsubsys7150.inf AMSS lines (:55-59 plain/IDP
   only). With fragment AMSS `_SUB=SEC07150`, the exact-match ID
   `ACPI\VEN_QCOM&DEV_141E&SUBSYS_SEC07150` has no INF line; bind
   would rely on the plain `ACPI\QCOM141E` compat ID (:59) — rank
   unproven. Add the SEC line(s) in phase 4 (step 3 below).
3. **AMSS _DEP trimmed** to {PEP0}: sisters require
   GLNK/PILC/RFS0/RPEN/SSDD (surya:29382-29389), none exist in
   phase-2 DSDT. qcsubsys start will likely defer/fail until the
   PIL/GLink/RPM subsystem chain exists.
4. **Firmware PIL loading:** WLAN child appears only after AMSS
   brings up the WLAN protection domain (qcsubsys AMSS_PDInfo
   `msm/modem/wlan_pd`, GUID AAC57310-…, inf:186-189;
   `WLAN_Hashmapping` → `\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn`
   inf:464; PIL/TFTP/GLink interfaces inf:402). TZ-authenticated
   modem/WLAN firmware load on Windows is unproven on SM7150-A71
   (hakios PILDxe covers regions for Darwin only). WLAN firmware
   files ship in the Moorea WLAN INF (wlanmdsp.mbn/bdwlan.bin,
   inf:141-149) but the loader chain is the blocker, not the files.
5. **Service order:** qcsubsys (demand start, associated service,
   inf:433-446) must reach D0 and spawn the QCMS WLAN child before
   qcwlan (demand start, LoadOrderGroup NDIS, WLAN INF:158-164)
   can create its adapter. BT (demand start, BT INF:77-82) needs
   UAR4 enumerated + SerialBus connect first. Cold-boot ordering
   unproven.
6. **BT specifics unproven on A71:** SE3⇒BT is inferred (stock
   overlay enables SE3; no A71 DT node names it Bluetooth;
   mainline models no BT node). Baud/flow from surya (SM7125).
   WCN3990 BT rails match WiFi rails (sdmmagpie.dtsi:1127-1143 vs
   a71dts:1604-1614) but Windows sequencing via PMIC driver
   (phase-2 stub, no PMCF body) is unproven. BT firmware
   (apbtfw11.tlv etc.) ships in Moorea BT INF (:24-35).
7. **MMIO2 0x0C250000+0x10** sisters-only (extra-AUDIT.md). Confirm
   vs SM7150 IDP DSDT or drop before trusting QWLN on hardware.
8. **PEP0/PMIC power bodies** remain phase-2 stubs (no PMCF/_LPI/
   thermal copied — intentionally; bodies reference absent
   GLNK/PILC/RPEN devices). Suspend/resume and regulator votes
   unproven; enumeration-only stub.

## Exact integration steps (FD-wiring agent / phase 4)

1. In `acpi/a71.dsl`, inside `Scope (\_SB)` before its closing
   brace (i.e. before the final two `}` lines), insert the entire
   contents of `acpi/extra-wlan-bt.dsl` (it is a self-contained
   `Scope (\_SB) { … }`). Equivalent merge: `head -n -1 a71.dsl` +
   fragment + `}` (what test-extra-acpi.sh does).
2. Re-run: `iasl -p acpi/DSDT acpi/a71.dsl` — expect 0 errors,
   AML 3509 bytes; or `scripts/test-extra-acpi.sh` for the
   temp-merge proof. Then wire the AML into the FD AcpiTables
   component (phase-3 main lane).
3. Patch Moorea INF (UTF-16LE, mirror phase-2 style — dedupe per
   install section): in `qcsubsys7150.inf` add
   `ACPI\VEN_QCOM&DEV_141E&SUBSYS_SEC07150` beside each IDP07150
   AMSS line (:55 MSM, :73 MSM_MQBI of the 18912 section; A71 has a
   modem ⇒ MSM sections, not the NMODEM/APQ :57-58 lines).
   WLAN/BT SEC07150 lines already exist (patches/moorea-a71-subsys.patch).
4. Collision recheck before merging future fragments: device names
   {UAR4,BTH0,AMSS,QWLN,COEX} free; MMIO {0x88C000,0x18800000,
   0x0C250000,0x9A700000} and IRQ {298,446-457,636} free vs phase-2.
5. Phase-4 follow-ups in order: (a) GLNK/PILC/RPEN/RFS0/SSDD +
   ADSP/CDSP/QSM subsystem nodes, then restore full AMSS _DEP;
   (b) confirm/drop QWLN MMIO2; (c) WRST _STA (needs SOID/PLST);
   (d) PEP0/PMCF real bodies only with the subsystem chain;
   (e) PIL/TFTP chain test ⇒ WLAN PD up ⇒ QCMS child ⇒ qcwlan.

## Touch survey (research only, no nodes emitted)

**Selection mechanism (found in kernel@1ba7a90):** all touch chips
sit on SE7 I2C (r07:8251 `qupv3_se7_i2c = fragment@35+fragment@88+…`
targets). Population chosen at boot by bootloader cmdline:
`include/linux/input.h:546-569` `active_tp_setup()` registers
`__setup("touch",…)` parsing `touch=<compatible>`; `:571-614`
`check_assigned_tp()` requires the node's compatible to appear in
that string, else falls back to DT parent property
`qcom,i2c-touch-active`. ST (fts.c:138 setup, :4448-4450 gate,
of_match :4874-4878 `st,fts`) and Synaptics (synaptics_dsx_i2c.c:57,
:483-485 gate, :577-581 `synaptics,dsx-i2c`) both gate this way —
r07 DT fallback default is `"st,fts"` (r07:2873). **SEC Y771 does
not gate:** sec_ts/y771/sec_ts.c has no check_assigned call;
probe (:2617) powers the chip and reads device ID (:2775-2781,
log-only on failure) — on a non-SEC unit it just fails I2C reads.
So: bootloader (ABL, outside kernel tree) writes `touch=` per
board-ID; kernel DT carries every population's node enabled and
drivers self-select / fail harmlessly.

Populations in r07 merged DT: ST FTS @0x49 (r07:2876-2893),
Synaptics @0x20 (:2895-2917), SEC Y771 @0x48 (:4793-4824, fw
`y771_a71_1l.bin` :4809), plus Melfas @0x48 in same fragment@88
(:4740, node :4766-4791 — another declared population).
Conflicts preserved: hakios baseline measured **SEC Y771 exercised**
(INVENTORY.md:38-41), while the user-tree mainline a71dts models
ST @0x49 (a71dts:1484-1499). Neither proves a given unit.

**Recommendation:** Windows touch must **probe-all** — try each
address and validate chip ID (SEC READ_DEVICE_ID style,
sec_ts.c:2775) before binding; never hardcode one population.
Support order: **(1) SEC Y771** — only population with
measured-on-A71 + exercised evidence (hakios) and named firmware;
**(2) ST FTS** — DT fallback default (r07:2873) and mainline
choice; **(3) Synaptics** — node-only evidence; Melfas @0x48
declared-only, last. First deliverable: SEC + ST probe paths;
a unit with Synaptics/Melfas stays touchless until those land.

## Charger survey (research only, no nodes emitted)

Populations in r07 (all on Samsung custom I2C buses, gpio-breaking
except SE7 touch): **s2mu106 stack** — MFD @0x3D (r07:3043-3051,
IRQ GPIO 0x44), usbpd @0x3C (frag133 r07:7208-7214), FG @0x3B on
i2c@14 (frag146 r07:7883-7898), pca9468 direct charger @0x57
(r07:7850-7863); **s2mu107 stack** — switching charger + FG @0x3B
on i2c@13 (frag116 r07:6266-6304, battery name :6112). Frag146 is
later in the same dtbo and overrides frag116 on the same targets:
battery `fuelgauge_name="s2mu106-fuelgauge"` (r07:7826) and
`s2mu107-fuelgauge@3B status="disabled"` (r07:7846-7848) — i.e.
**last-fragment-wins ⇒ s2mu106 is the effective r07 population**.
Kernel has both driver sets (battery_v2/s2mu106_charger.c:2407,
s2mu107_switching_charger.c:1945, s2mu106_fuelgauge.c:2446,
s2mu107_fuelgauge.c:2332, pca9468_charger.c) selected by
sec-battery DT name strings. smb1390 nodes exist but `disabled`
(r07:3000,3015,3033) — not the A71 path.

**Recommendation:** support **s2mu106 first** (effective merged
r07 + INVENTORY primary), s2mu107 second. Windows driver must
detect by chip ID read before any charge control; ship
fuel-gauge read-only first. Wrong-population charge config can
damage the cell — no charging enable until detection is proven
on the target unit.
