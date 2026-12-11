# A71 vs sister device-completeness audit (phase-devgap)

Host-only audit. No DSL edited. Sister DSDTs cloned to scratch
`tmp/phase-devgap/Silicium-ACPI` @ `d95abf48088db3ee186d9c218d924fdfecd0673d`
(log `logs/phase-devgap-clone.log`), extracted with a scope-aware parser
(`logs/phase-devgap-extract.log`, scratch `extract.py`), then scratch removed.
Moorea INF evidence: `out/driver-manifest.json` (109 INFs decoded @
`3a2f39bc612f648c1e12c6dfa38821229b0e95c7`) plus scratch Moorea clone
(`logs/phase-devgap-moorea-clone.log`). Reproduce: `python3 scripts/test-device-gap.py`.

## Method and counts

All-path extraction (`Device`/`ThermalZone`/`Processor`; no `Processor`
objects in any of the four DSLs, CPUs are `Device`). Paths normalized
`\_SB.X.Y`. `_HID` = first occurrence in device body (see Limitations).

| Set | Devices (all-path) |
|---|---|
| surya (Silicium-ACPI@d95abf4) | 135 |
| a52q (Silicium-ACPI@d95abf4) | 139 |
| A71 perfect2 union merged2 | 60 (perfect2 40, merged2 60; perfect2 subset of merged2) |
| surya ∩ a52q | 126 |
| **sister-only = (surya ∩ a52q) − A71 union** | **79** |

Classification counts: PRESENT-MISSING-ACPI 28, DEFERRED-BY-DESIGN 36,
A71-HARDWARE-ABSENT 3, UNKNOWN 12. Sum 79.

Class rules: PRESENT-MISSING requires a verified SM7150/A71 DT node
(file:line below) **and** a Moorea BSP INF binding the sister HID (or, for
\_SB.SEN2, its _CID). DEFERRED requires an existing audit/doc decision
(stub, trim, _STA-Zero in sisters, placeholder _CRS, documented conflict).
HARDWARE-ABSENT requires DT absence evidence for that specific hardware.
Everything else UNKNOWN. DT evidence tags: `sm7150.dtsi` =
`linux-mainline/.../qcom/sm7150.dtsi`, `sm7150-samsung-a71.dts` = mainline A71
board DT, `sm7150-sec-a71-eur-overlay-r07.dts` = stock r07 overlay,
`sdmmagpie-camera.dtsi` / `sdmmagpie-coresight.dtsi` / `sdmmagpie.dtsi` /
`sdmmagpie-usb.dtsi` = stock SM7150 (sdmmagpie) DTs. Full paths in harness log sources.

## Boot-critical assessment

**No sister-only device is boot-critical.** The boot chain (PEP0, PMIC/SPMI,
GIO0, MMU0/MMU1, UFS0, SDC2, URS0/USB0, SCM0, flat CPU0-7) is already present
in perfect2/merged2. Closest dependencies are post-boot function starts:
ADSP/CDSP firmware load already runs through PILC + ext INFs without the
ADSP/CDSP ACPI devices (PIL-EXT-AUDIT.md:94-95, devices "still inert"), IPA/GSI
gate cellular data (not boot), QGP/BAM1 gate DMA engines used by QUP/crypto
drivers that also have SE-controller fallbacks in-tree. Thermal zones missing
here are throttle/protection stubs only (PEP0 THTZ returns 0xFFFF sentinel,
THERMAL-AUDIT.md:144-152); merged2 already carries TZ1/3/5/9/15/18/40.

## Classification table (79 sister-only paths)

<!-- classification-table-start -->
| Path | Class | Sister identity | DT evidence (SM7150/A71) | Moorea INF | Rationale |
|---|---|---|---|---|---|
| \_SB.ADSP | A71-PRESENT-MISSING-ACPI | Device surya=QCOM141D a52q=QCOM081D (surya:29221) | sm7150.dtsi:2367 remoteproc_adsp (qcom,sm7150-adsp-pas); sm7150.dtsi:304 adsp_mem@97f00000; sm7150-samsung-a71.dts:1993 &remoteproc_adsp | qcsubsys7150.inf ACPI\QCOM141D; qcsubsys_ext_adsp7150.inf | Audio PD. _CRS IRQ 194 traces SPI162 (AMSS-AUDIT.md:96, stale dtsi lines). PILC load path already present; ACPI device itself inert until added (PIL-EXT-AUDIT.md:97). Lane: audio. |
| \_SB.ADSP.ADCM | DEFERRED-BY-DESIGN | Device surya=- a52q=- (surya:29272) | No DT node (ACPI container). SMMU-AUDIT.md:272 do-not-re-add; MOOREA-AUDIT.md:71 DROP | - | Null-_HID container (_ADR 1, _DEP MMU0). Audio driver child QCOM1424 is created by qcsubsys ADSP_Children, not bound via this ACPI node. Decision belongs to audio lane with \_SB.ADSP. |
| \_SB.ADSP.ADCM.AUDD | DEFERRED-BY-DESIGN | Device surya=- a52q=- (surya:29300) | sm7150.dtsi:2418 q6asmdai SID 0x1001 (SMMU-AUDIT.md:161 MATCH) | qcaudminiport_Base7150.inf binds child PDO QCOM142C | Null-_HID container. AUDD miniport binds the ADCM child device (142C), not this ACPI node. Audio lane together with ADSP. |
| \_SB.ADSP.ADCM.AUDD.MBHC | DEFERRED-BY-DESIGN | Device surya=- a52q=- (surya:29358) | No DT node | - | Null-_HID _ADR container under AUDD (surya:29358). Headset MBHC binds via ADCM child QCOM1425 (qcauddev7150.inf), not here. Audio lane. |
| \_SB.ADSP.ADCM.AUDD.QCRT | DEFERRED-BY-DESIGN | Device surya=- a52q=- (surya:29371) | No DT node | - | Null-_HID _ADR container under AUDD (surya:29371). No direct INF. Audio lane. |
| \_SB.ADSP.SLM1 | DEFERRED-BY-DESIGN | Device surya=- a52q=- (surya:29251) | sm7150.dtsi:500 slim_aud slim@62dc0000 | - | Null-_HID SLIMbus container inside ADSP (surya:29251, CRS 0x62DC0000 matches DT). No direct INF; rides with ADSP lane. |
| \_SB.ARPC | A71-PRESENT-MISSING-ACPI | Device surya=QCOM1460 a52q=QCOM0860 (surya:39210) | sm7150.dtsi:2367 remoteproc_adsp; sm7150.dtsi:2405 glink apr_audio_svc channel | qcadsprpc7150.inf ACPI\QCOM1460 | ADSP RPC service device, header-only, _DEP {MMU0,GLNK,SCM0} all present in merged2. No AP DT node of its own (firmware channel). Lane: audio (AMSS-AUDIT.md:95 future ADSP lane). |
| \_SB.ARPD | UNKNOWN | Device surya=QCOM148A a52q=QCOM088A (surya:39222) | sm7150.dtsi:2367 remoteproc_adsp (indirect only) | qcadsprpcd7150.inf ACPI\QCOM148A | Header-only, _DEP {ADSP,ARPC}. RPC-daemon function unverified against any A71 DT node; cannot confirm population beyond ADSP presence. Revisit in audio lane. |
| \_SB.AUDS | A71-PRESENT-MISSING-ACPI | Device surya=QCOM14D2 a52q=QCOM08D2 (surya:104) | sm7150-samsung-a71.dts:2134 sound; sm7150-samsung-a71.dts:2069 wcd937x_tx | AudioService7150.inf ACPI\QCOM14D2 | Header-only audio service device. Codec hardware on A71 I2C/SoundWire (INVENTORY.md audio section). Lane: audio, after ADSP. |
| \_SB.BAM1 | A71-PRESENT-MISSING-ACPI | Device surya=QCOM140A a52q=QCOM080A (surya:26984) | sm7150.dtsi:1213 cryptobam dma-controller@1dc4000 reg 0x1DC4000/0x24000 = sister _CRS exact | qckmbam7150.inf ACPI\QCOM140A _UID 1 | Crypto BAM. Address/size match sister verbatim. Lane: dma. |
| \_SB.BAM5 | UNKNOWN | Device surya=QCOM140A a52q=QCOM080A (surya:27007) | sdmmagpie.dtsi:1145 slim_aud@62dc0000 reg 0x62D84000/0x2A000 but status=disabled (sdmmagpie.dtsi:1155); sister len 0x30000 differs | qckmbam7150.inf ACPI\QCOM140A _UID 5 | LPASS/SLIM BAM window exists in stock DT but node disabled and size mismatches sister _CRS. Cannot verify A71 enablement. Revisit with audio lane. |
| \_SB.BAME | A71-PRESENT-MISSING-ACPI | Device surya=QCOM140A a52q=QCOM080A (surya:27076) | sdmmagpie-coresight.dtsi:105 tmc_etr@6048000 reg bam-base 0x6064000/0x15000 (sdmmagpie-coresight.dtsi:110) = sister _CRS exact | qckmbam7150.inf ACPI\QCOM140A _UID 0x0E | CoreSight TMC BAM. Debug-only relevance. Lane: dma (optional, last). |
| \_SB.BAMF | UNKNOWN | Device surya=QCOM140A a52q=QCOM080A (surya:27099) | No sm7150.dtsi/a71 hit for 0xA604000. Stock USB BAM is sdmmagpie-usb.dtsi:105 usbbam@a704000 (different address) | qckmbam7150.inf ACPI\QCOM140A _UID 0x0F | Sister _CRS 0xA604000 unverified on SM7150; stock DT places USB BAM at 0xA704000. Address must be re-derived, not copied. UNKNOWN. |
| \_SB.BCL1 | DEFERRED-BY-DESIGN | Device surya=QCOM147F a52q=QCOM087F (surya:501) | sm7150-samsung-a71.dts:827 samsung,s2mu106-fuelgauge (I2C); overlay s2mu107 variants | qcfgbcl7150.inf ACPI\QCOM147F (exists, unused) | Deliberately absent: A71 fuel gauge is Samsung s2mu106/107 on I2C, conflicting populations (PERFECT-AUDIT.md:78, UNRESOLVED #2). PM6150 BCL path not proven on A71 board. |
| \_SB.CAMF | DEFERRED-BY-DESIGN | Device surya=QCOM1406 a52q=QCOM0806 (surya:41659) | surya:41667-41670 _STA Return (Zero); no qcom,camf DT node. A71 flash via sm7150-samsung-a71.dts:1562 &pm6150l_flash (PM6150L:112 led-controller@d300) | - | Sister-disabled flash module with board-specific sensor bins (truly_imx476, surya:41678). No Moorea INF for QCOM1406. Camera lane must retarget, not copy. |
| \_SB.CAMP | DEFERRED-BY-DESIGN | Device surya=QCOM1435 a52q=QCOM0835 (surya:41421) | surya:41431-41434 _STA Return (Zero). DT CCI exists: sm7150.dtsi:510 cci@ac4a000, sm7150.dtsi:514 cci@ac4b000 | qccamplatform7150.inf ACPI\QCOM1435 (exists) | Camera platform device disabled in both sisters (_STA Zero). Enabling on A71 needs sensor/clock retarget decision in camera lane; verbatim copy binds nothing. |
| \_SB.CAMS | DEFERRED-BY-DESIGN | Device surya=QCOM1429 a52q=QCOM0829 (surya:41585) | surya:41593-41596 _STA Return (Zero); sensor bins sunny_imx519 (surya:41604) are SM7125 board modules. A71 sensors: sm7150-sec-a71-eur-overlay-r07.dts:6757 qcom,cam-sensor@0 | - | Sister-disabled sensor module, no Moorea INF for QCOM1429, wrong sensor bins for A71. Camera lane retarget. |
| \_SB.CCID | A71-PRESENT-MISSING-ACPI | Device surya=QCOM14A7 a52q=QCOM08A7 (surya:41280) | sm7150.dtsi:484 pil_modem mss@4080000 (MPSS firmware) (UIM service in MPSS; no AP DT node, esim/uim 0 hits in searched DTs) | qcccidbridge7150.inf ACPI\QCOM14A7 | SIM/UIM bridge (physical SIM on A71; no eSIM DT evidence). Header-only. Lane: cellular. |
| \_SB.CDI | UNKNOWN | Device surya=QCOM1432 a52q=QCOM0832 (surya:29206) | No DT node identifies CDI hardware (no _CRS in sister, surya:29206) | qccdi7150.inf ACPI\QCOM1432 | Header-only, _DEP {PILC,RPEN} present, but function/hardware unverified on A71 DT. UNKNOWN until audio/compute lane identifies it. |
| \_SB.CDSP | A71-PRESENT-MISSING-ACPI | Device surya=QCOM1423 a52q=QCOM0823 (surya:29594) | sm7150.dtsi:2513 remoteproc_cdsp (qcom,sm7150-cdsp-pas); sm7150.dtsi:371 cdsp_mem@96100000; sm7150-samsung-a71.dts:1997 &remoteproc_cdsp | qcsubsys7150.inf ACPI\QCOM1423; qcsubsys_ext_cdsp7150.inf | Compute PD. _CRS IRQ 610 traces SPI578 (AMSS-AUDIT.md:96). SEC07150 ext lines already patched (PIL-EXT-AUDIT.md:97). No Windows compute consumer proven; still a real ACPI gap. Lane: audio/compute. |
| \_SB.DBUS | A71-PRESENT-MISSING-ACPI | Device surya=QCOM14CF a52q=QCOM08CF (surya:43666) | sm7150.dtsi:484 pil_modem mss@4080000 (MPSS firmware) (DataBus service over GLINK; no AP DT node) | qcdatabus7150.inf ACPI\QCOM14CF | Header-only with CHLD QCOM14D0 child link. Lane: cellular. |
| \_SB.DPLB | A71-PRESENT-MISSING-ACPI | Device surya=QCOM1477 a52q=QCOM0877 (surya:41274) | sm7150.dtsi:484 pil_modem mss@4080000 (MPSS firmware) (data logging bridge in MPSS; no AP DT node) | qcdplbridge7150.inf ACPI\QCOM1477 | Header-only debug/logging bridge. Low relevance. Lane: cellular (optional). |
| \_SB.FMSL | UNKNOWN | Device surya=QCOM146F a52q=QCOM086F (surya:43708) | sm7150-sec-a71-eur-overlay-r07.dts:4592 fm-lna-gpios only; no FM tuner DT node found. sm7150-samsung-a71.dts:1818 SLIMbus FM codec comment (disabled side) | qcfmtransport7150.inf ACPI\QCOM146F | FM transport over BT/WCD. Tuner population on A71 unverified in DT; _DEP BTH0 present in merged2. UNKNOWN, low priority. |
| \_SB.GPS | A71-PRESENT-MISSING-ACPI | Device surya=QCOM1472 a52q=QCOM0872 (surya:40873) | sm7150.dtsi:484 pil_modem mss@4080000 (MPSS firmware) (GNSS service in MPSS; gnss/gps 0 hits in all searched DTs = no AP node) | qcgnss7150.inf ACPI\QCOM1472 | Header-only; sister _STA conditional on SOID 0x0194/0x0154 (surya:40888-40898), neither is A71 SEC07150, so device would enumerate. Lane: cellular. |
| \_SB.GPU0.AVS0 | DEFERRED-BY-DESIGN | Device surya=- a52q=- (surya:38613) | No avs DT node (MOOREA-AUDIT.md:71 DROP, 0 hits). GPU0CRS-AUDIT.md:172 deliberately absent | - | Null-_HID camera AVStream child, _DEP {MMU0,IMM0,VFE0} cannot be satisfied (IMM/VFE absent by design). SMMU-AUDIT.md:272 do-not-re-add. Camera/GPU lane decision, not a copyable gap. |
| \_SB.GSI | A71-PRESENT-MISSING-ACPI | Device surya=QCOM1483 a52q=QCOM0883 (surya:39328) | sm7150-samsung-a71.dts:896 ipa@1e40000 reg-names gsi @0x1E04000 (sm7150-samsung-a71.dts:906); node status=disabled at sm7150-samsung-a71.dts:932 pending cmd-db BCM check | qcgsi7150.inf ACPI\QCOM1483 | GSI engine window 0x1E00000/0x30000 (sister _CRS). IPA data-path prerequisite. Caveat: mainline DT disables IPA until RPMH BCM 'IP0' verified live (comment sm7150-samsung-a71.dts:889-895). Lane: cellular. |
| \_SB.HWN0 | UNKNOWN | Device surya=QCOM146D a52q=QCOM086D (surya:41340) | No DT node for QCOM146D found | qchwnled7150.inf ACPI\QCOM146D | Sister _STA returns Zero while \_SB.HWNL==Zero (surya:41347-41354; default Name HWNL Zero surya:41339). Function/default-off state unverified on A71. UNKNOWN. |
| \_SB.HWN1 | UNKNOWN | Device surya=QCOM146E a52q=QCOM086E (surya:43409) | No DT node for QCOM146E found | - | No Moorea INF for QCOM146E. Sister _STA conditional on \_SB.HWNH (surya:43416-43423). UNKNOWN. |
| \_SB.IMM0 | DEFERRED-BY-DESIGN | Device surya=QCOM149B a52q=QCOM089B (surya:30004) | No DT node. GPU-AUDIT.md:27-28,110-112 _DEP trimmed deliberately; GPU0CRS-AUDIT.md:200-203 lacks IMM0/1 by design | qciommu7150.inf ACPI\QCOM149B _UID 0 (exists) | Header-only IOMMU companion in GPU0 _DEP. Adding without GPU0 _CRS/_DEP lane design risks unsatisfiable deps. Deferred to GPU lane. |
| \_SB.IMM1 | DEFERRED-BY-DESIGN | Device surya=QCOM149B a52q=QCOM089B (surya:30011) | No DT node. GPU-AUDIT.md:27-28,110-112 _DEP trimmed deliberately | qciommu7150.inf ACPI\QCOM149B _UID 1 (exists) | As IMM0 (_UID 1). GPU lane. |
| \_SB.IPA | A71-PRESENT-MISSING-ACPI | Device surya=QCOM1470 a52q=QCOM0870 (surya:39289) | sm7150-samsung-a71.dts:896 ipa@1e40000 reg 0x1E40000 = sister _CRS exact; status=disabled sm7150-samsung-a71.dts:932 pending cmd-db check | qcipa7150.inf ACPI\QCOM1470 | IPA data offload. _DEP {PEP0,RPEN,TREE,MMU0,GSI,GLNK,IPC0}: TREE placeholder must be retargeted first (see TREE). Lane: cellular. |
| \_SB.JPGE | A71-PRESENT-MISSING-ACPI | Device surya=QCOM1436 a52q=QCOM0836 (surya:41782) | sdmmagpie-camera.dtsi:921 cam_jpeg_enc qcom,jpegenc@ac4e000 reg 0xAC4E000/0x4000 = sister _CRS exact (sdmmagpie-camera.dtsi:925) | qccamjpege7150.inf ACPI\QCOM1436; qccamjpege_ffu7150.inf | JPEG encode engine. Contradicts MOOREA-AUDIT.md:65 DROP ('jpeg 0 hits') which grepped mainline only; stock SM7150 camera DT has the node. _DEP CAMP must be retargeted (CAMP _STA Zero). Lane: camera. |
| \_SB.LLC | A71-PRESENT-MISSING-ACPI | Device surya=QCOM148C a52q=QCOM088C (surya:29675) | sm7150.dtsi:2060 system-cache-controller@9200000 (qcom,sm7150-llcc) reg includes 0x9600000/0x50000 (sm7150.dtsi:2063) = sister _CRS window | qcsyscache7150.inf ACPI\QCOM148C | LLCC. Sister _CRS covers only broadcast window; DT has 3 windows. Lane must adapt _CRS, not copy verbatim. Lane: dma/low-power. |
| \_SB.MBRG | A71-PRESENT-MISSING-ACPI | Device surya=QCOM1407 a52q=QCOM0807 (surya:41262) | sm7150.dtsi:484 pil_modem mss@4080000 (MPSS firmware) (modem bridge in MPSS) | qcmbrg7150.inf ACPI\QCOM1407 | Header-only. Lane: cellular. |
| \_SB.MPCS | A71-PRESENT-MISSING-ACPI | Device surya=QCOM14A4 a52q=QCOM08A4 (surya:41733) | sdmmagpie-camera.dtsi:19 cam_csiphy0 qcom,csiphy@ace0000 reg 0xACE0000/0x2000 = sister _CRS exact; sdmmagpie-camera.dtsi:554 cam_csid0 qcom,csid0@acb3000 | qccammipicsi7150.inf ACPI\QCOM14A4 | MIPI CSI receiver (CSIPHY+CSID). _DEP CAMP retarget needed. Lane: camera. |
| \_SB.MPTM | A71-PRESENT-MISSING-ACPI | Device surya=QCOM14AF a52q=QCOM08AF (surya:29572) | sm7150.dtsi:484 pil_modem mss@4080000 (MPSS firmware); sm7150-samsung-a71.dts:563 mdm-dsp-thermal | qcsubsys7150.inf ACPI\QCOM14AF | Modem MP thermal device, header-only, _DEP {AMSS} present in merged2. Lane: cellular/thermal. |
| \_SB.QCDB | A71-PRESENT-MISSING-ACPI | Device surya=QCOM1461 a52q=QCOM0461 (surya:41250) | sm7150.dtsi:484 pil_modem mss@4080000 (MPSS firmware) (diag bridge in MPSS; debug only) | QCDiagBridge.inf ACPI\QCOM1461 | Diag bridge, header-only. Debug relevance only. Lane: cellular (optional, last). |
| \_SB.QDCI | A71-PRESENT-MISSING-ACPI | Device surya=QCOM1413 a52q=QCOM0813 (surya:43698) | sm7150.dtsi:484 pil_modem mss@4080000 (MPSS firmware) (diag CSI in MPSS; debug only) | qcdiagcsi7150.inf ACPI\QCOM1413 | Header-only, _DEP {GLNK} present. Lane: cellular (optional). |
| \_SB.QDIG | A71-PRESENT-MISSING-ACPI | Device surya=QCOM1414 a52q=QCOM0814 (surya:39362) | sm7150.dtsi:484 pil_modem mss@4080000 (MPSS firmware) (diag router in MPSS; debug only) | qcdiagrouter7150.inf ACPI\QCOM1414 | Header-only, _DEP {GLNK} present. SSVC depends on it. Lane: cellular (optional). |
| \_SB.QDSS | DEFERRED-BY-DESIGN | Device surya=QCOM145A a52q=QCOM085A (surya:41207) | surya:41217-41220 _STA Return (Zero); MOOREA-AUDIT.md:70 DROP (0 hits mainline); DISPLAY-AUDIT.md:81 | - | CoreSight debug device disabled in sisters themselves; no Moorea INF for QCOM145A (stock coresight DT exists but debug-only, SMMU-AUDIT.md:272 do-not-re-add). DEFERRED. |
| \_SB.QGP0 | A71-PRESENT-MISSING-ACPI | Device surya=QCOM1493 a52q=QCOM0893 (surya:40903) | sm7150.dtsi:1859 gpi_dma0 dma-controller@800000 IRQ SPI244 = sister IRQ 276 (GSI) | qcgpi7150.inf ACPI\QCOM1493 _UID 0 | GPI DMA engine wrap0. _CRS window 0x804000/0x50000 inside DT 0x800000/0x60000. Lane: dma. |
| \_SB.QGP1 | A71-PRESENT-MISSING-ACPI | Device surya=QCOM1493 a52q=QCOM0893 (surya:40934) | sm7150.dtsi:1876 gpi_dma1 dma-controller@a00000 IRQs SPI279+ incl. 280/282 = sister 312/314 (GSI) | qcgpi7150.inf ACPI\QCOM1493 _UID 1 | GPI DMA engine wrap1, _CRS 0xA04000/0x50000 inside DT window. Lane: dma. |
| \_SB.QSM | A71-PRESENT-MISSING-ACPI | Device surya=QCOM1420 a52q=QCOM0820 (surya:29531) | sm7150.dtsi:304 adsp_mem@97f00000 = sister _CRS 0x97F00000/0x600000 exact; sm7150.dtsi:2367 remoteproc_adsp | qcsubsys7150.inf ACPI\QCOM1420 | ADSP service manager. _DEP {GLNK,IPC0,PILC,RPEN} all present in merged2. Lane: audio with ADSP. |
| \_SB.QWPP | DEFERRED-BY-DESIGN | Device surya=QCOM1481 a52q=QCOM0881 (surya:40965) | surya:40974-40977 _STA Return (Zero). No DT node for 0x09000000 window found | - | Sister-disabled device, no Moorea INF for QCOM1481. DEFERRED (reference design disables it). |
| \_SB.RMAT | A71-PRESENT-MISSING-ACPI | Device surya=QCOM1408 a52q=QCOM0808 (surya:41268) | sm7150.dtsi:484 pil_modem mss@4080000 (MPSS firmware) (Remote AT in MPSS) | qcremoteat7150.inf ACPI\QCOM1408 | Header-only. Lane: cellular. |
| \_SB.RMNT | A71-PRESENT-MISSING-ACPI | Device surya=QCOM14A1 a52q=QCOM08A1 (surya:41256) | sm7150.dtsi:484 pil_modem mss@4080000 (MPSS firmware) (RmNet bridge to IPA/GSI data path) | qcrmnetbridge7150.inf ACPI\QCOM14A1 | Header-only, sister _STA 0x0F (surya:41286-41292). Windows cellular data needs RMNT+IPA+GSI chain. Lane: cellular. |
| \_SB.RVRM | A71-PRESENT-MISSING-ACPI | Device surya=QCOM14A8 a52q=QCOM08A8 (surya:43660) | sm7150.dtsi:484 pil_modem mss@4080000 (MPSS firmware) (reverse RmNet in MPSS) | qcrevrmnet7150.inf ACPI\QCOM14A8 | Header-only. Lane: cellular with RMNT. |
| \_SB.SDC1 | A71-HARDWARE-ABSENT | Device surya=QCOM24BF a52q=QCOM24BF (surya:150) | sm7150.dtsi:480 sdhc_1 sdhci@7c4000 is stub-only (PERFECT-AUDIT.md:77); emmc 0 hits in all searched DTs | - | A71 has no eMMC (UFS0 is storage). Sister SDC1 is conditional-eMMC topology (surya:150-204). HARDWARE-ABSENT. |
| \_SB.SDC1.EMMC | A71-HARDWARE-ABSENT | Device surya=- a52q=- (surya:188) | As SDC1: no eMMC DT node anywhere searched | - | Child card device of absent SDC1. HARDWARE-ABSENT. |
| \_SB.SEN2 | A71-PRESENT-MISSING-ACPI | Device surya=QCOM149F a52q=QCOM089F CID=QCOM146C (surya:42221) | sm7150-sec-a71-eur-overlay-r07.dts:5698 ssc_core (compatible ssc_core, sm7150-sec-a71-eur-overlay-r07.dts:5700). SLPI literal 0 hits: SM7150 sensors run on ADSP SSC | qcSensors7150.inf via _CID QCOM146C (HID QCOM149F itself has no INF) | Sensor device, header-only, _CID QCOM146C binds SSC driver. _DEP {IPC0,ADSP,ARPC} needs ADSP lane first. Lane: audio/sensors. |
| \_SB.SOCP | UNKNOWN | Device surya=QCOM14AA a52q=QCOM04AA (surya:41200) | No DT node for QCOM14AA found | QcSOCPartition.inf ACPI\QCOM14AA | Header-only (+alias STOR), function unverified on A71 DT. UNKNOWN. |
| \_SB.SSM | DEFERRED-BY-DESIGN | Device surya=QCOM1415 a52q=QCOM0815 (surya:39372) | surya:39381-39384 _STA Return (Zero) | - | Sister-disabled device, no Moorea INF for QCOM1415. DEFERRED. |
| \_SB.SSVC | UNKNOWN | Device surya=QCOM1491 a52q=QCOM0491 CID=ACPIQCOM1491 (surya:41326) | No DT node for QCOM1491 found | qcshutdownsvc.inf ACPI\QCOM1491 | Header-only, _DEP {IPC0,QDIG}; QDIG itself absent. Shutdown-service population unverified. UNKNOWN until cellular lane. |
| \_SB.SYSM | DEFERRED-BY-DESIGN | Device surya=ACPI0010 a52q=ACPI0010 (surya:39387) | A71 CPUs present flat: perfect2/merged2 \_SB.CPU0-CPU7. PERFECT-AUDIT.md:75 flat layout safe (PPTT by APIC id); ABD-AUDIT.md:74+ SYSM trace | - | Processor container (ACPI0010). A71 uses flat CPU0-7 instead; hierarchy is a representation choice, not missing hardware. DEFERRED-BY-DESIGN. |
| \_SB.SYSM.CLUS | DEFERRED-BY-DESIGN | Device surya=ACPI0010 a52q=ACPI0010 (surya:39426) | As SYSM (PERFECT-AUDIT.md:75, UNRESOLVED #3 no SM7150 _LPI evidence) | - | Cluster container (ACPI0010 _UID 0x10). Flat-CPU representation in A71 DSDTs. DEFERRED. |
| \_SB.SYSM.CLUS.CPU0 | DEFERRED-BY-DESIGN | Device surya=ACPI0007 a52q=ACPI0007 (surya:39495) | sm7150.dtsi:69+ cpu device_type nodes (8 CPUs); A71 flat \_SB.CPU0-CPU7 present in perfect2+merged2 | - | ACPI0007 processor under SYSM.CLUS in sisters; A71 represents same CPUs flat (PERFECT-AUDIT.md:75). _LPI FFixedHW IDs are SM7125/IDP values, not copied (UNRESOLVED #3). DEFERRED-BY-DESIGN (representation). |
| \_SB.SYSM.CLUS.CPU1 | DEFERRED-BY-DESIGN | Device surya=ACPI0007 a52q=ACPI0007 (surya:39667) | sm7150.dtsi:69+ cpu device_type nodes (8 CPUs); A71 flat \_SB.CPU0-CPU7 present in perfect2+merged2 | - | ACPI0007 processor under SYSM.CLUS in sisters; A71 represents same CPUs flat (PERFECT-AUDIT.md:75). _LPI FFixedHW IDs are SM7125/IDP values, not copied (UNRESOLVED #3). DEFERRED-BY-DESIGN (representation). |
| \_SB.SYSM.CLUS.CPU2 | DEFERRED-BY-DESIGN | Device surya=ACPI0007 a52q=ACPI0007 (surya:39839) | sm7150.dtsi:69+ cpu device_type nodes (8 CPUs); A71 flat \_SB.CPU0-CPU7 present in perfect2+merged2 | - | ACPI0007 processor under SYSM.CLUS in sisters; A71 represents same CPUs flat (PERFECT-AUDIT.md:75). _LPI FFixedHW IDs are SM7125/IDP values, not copied (UNRESOLVED #3). DEFERRED-BY-DESIGN (representation). |
| \_SB.SYSM.CLUS.CPU3 | DEFERRED-BY-DESIGN | Device surya=ACPI0007 a52q=ACPI0007 (surya:40011) | sm7150.dtsi:69+ cpu device_type nodes (8 CPUs); A71 flat \_SB.CPU0-CPU7 present in perfect2+merged2 | - | ACPI0007 processor under SYSM.CLUS in sisters; A71 represents same CPUs flat (PERFECT-AUDIT.md:75). _LPI FFixedHW IDs are SM7125/IDP values, not copied (UNRESOLVED #3). DEFERRED-BY-DESIGN (representation). |
| \_SB.SYSM.CLUS.CPU4 | DEFERRED-BY-DESIGN | Device surya=ACPI0007 a52q=ACPI0007 (surya:40183) | sm7150.dtsi:69+ cpu device_type nodes (8 CPUs); A71 flat \_SB.CPU0-CPU7 present in perfect2+merged2 | - | ACPI0007 processor under SYSM.CLUS in sisters; A71 represents same CPUs flat (PERFECT-AUDIT.md:75). _LPI FFixedHW IDs are SM7125/IDP values, not copied (UNRESOLVED #3). DEFERRED-BY-DESIGN (representation). |
| \_SB.SYSM.CLUS.CPU5 | DEFERRED-BY-DESIGN | Device surya=ACPI0007 a52q=ACPI0007 (surya:40355) | sm7150.dtsi:69+ cpu device_type nodes (8 CPUs); A71 flat \_SB.CPU0-CPU7 present in perfect2+merged2 | - | ACPI0007 processor under SYSM.CLUS in sisters; A71 represents same CPUs flat (PERFECT-AUDIT.md:75). _LPI FFixedHW IDs are SM7125/IDP values, not copied (UNRESOLVED #3). DEFERRED-BY-DESIGN (representation). |
| \_SB.SYSM.CLUS.CPU6 | DEFERRED-BY-DESIGN | Device surya=ACPI0007 a52q=ACPI0007 (surya:40527) | sm7150.dtsi:69+ cpu device_type nodes (8 CPUs); A71 flat \_SB.CPU0-CPU7 present in perfect2+merged2 | - | ACPI0007 processor under SYSM.CLUS in sisters; A71 represents same CPUs flat (PERFECT-AUDIT.md:75). _LPI FFixedHW IDs are SM7125/IDP values, not copied (UNRESOLVED #3). DEFERRED-BY-DESIGN (representation). |
| \_SB.SYSM.CLUS.CPU7 | DEFERRED-BY-DESIGN | Device surya=ACPI0007 a52q=ACPI0007 (surya:40699) | sm7150.dtsi:69+ cpu device_type nodes (8 CPUs); A71 flat \_SB.CPU0-CPU7 present in perfect2+merged2 | - | ACPI0007 processor under SYSM.CLUS in sisters; A71 represents same CPUs flat (PERFECT-AUDIT.md:75). _LPI FFixedHW IDs are SM7125/IDP values, not copied (UNRESOLVED #3). DEFERRED-BY-DESIGN (representation). |
| \_SB.TREE | DEFERRED-BY-DESIGN | Device surya=QCOM1476 a52q=QCOM0876 (surya:39029) | No DT node; _CRS is dummy placeholder 0xDEADBEEF <- \_SB.TCMA (surya:39043-39052). AMSS-AUDIT.md:98 | QcTrEE7150.inf ACPI\QCOM1476 (exists) | TrEE/IPA-lane device with placeholder _CRS pattern (cf. RFS0). Cannot copy until TCMA/TCML values are designed in IPA lane. DEFERRED-BY-DESIGN (blocked prerequisite for IPA). |
| \_SB.TSC1 | A71-HARDWARE-ABSENT | Device surya=NTTS36672C a52q=STFT556A (surya:43486) | 0 hits for both sister touch ICs (36672C/STFT556A) in sm7150.dtsi, sm7150-samsung-a71.dts, overlay r07. A71 touch is stmfts@49 (sm7150-samsung-a71.dts:1775) / sec_ts (overlay:4795), multiple populations | - | Sister-unique touch ICs: surya NTTS36672C (surya:43488) vs a52q STFT556A. Neither IC is on A71; path match is nominal only. HARDWARE-ABSENT for these ICs (A71 touch ACPI is a separate, conflicted-population lane). |
| \_SB.TZ0 | DEFERRED-BY-DESIGN | ThermalZone surya=QCOM145C a52q=QCOM085C (surya:42736) | sm7150-samsung-a71.dts:82 thermal-zones (DT zones exist; sister zone mapping is per-cluster, THERMAL-AUDIT.md:197-205) | qcpep.wd7150.inf/qcpep.wp7150.inf (145C-1467 family) | THERMAL-AUDIT.md:186 SKIP trip-less silver companion of TZ1; SYSM.CLUS absent. PEP0 THTZ stub returns 0xFFFF for unimplemented zones (THERMAL-AUDIT.md:144-152). |
| \_SB.TZ16 | DEFERRED-BY-DESIGN | ThermalZone surya=QCOM1462 a52q=QCOM0862 (surya:43052) | sm7150-samsung-a71.dts:82 thermal-zones (DT zones exist; sister zone mapping is per-cluster, THERMAL-AUDIT.md:197-205) | qcpep.wd7150.inf/qcpep.wp7150.inf (145C-1467 family) | THERMAL-AUDIT.md:189 SKIP no DT critical trip; pair of TZ15. PEP0 THTZ stub returns 0xFFFF for unimplemented zones (THERMAL-AUDIT.md:144-152). |
| \_SB.TZ17 | DEFERRED-BY-DESIGN | ThermalZone surya=QCOM1462 a52q=QCOM0862 (surya:43102) | sm7150-samsung-a71.dts:82 thermal-zones (DT zones exist; sister zone mapping is per-cluster, THERMAL-AUDIT.md:197-205) | qcpep.wd7150.inf/qcpep.wp7150.inf (145C-1467 family) | THERMAL-AUDIT.md:190 SKIP no mainline low-temp zone. PEP0 THTZ stub returns 0xFFFF for unimplemented zones (THERMAL-AUDIT.md:144-152). |
| \_SB.TZ19 | DEFERRED-BY-DESIGN | ThermalZone surya=QCOM1465 a52q=QCOM0865 (surya:43207) | sm7150-samsung-a71.dts:82 thermal-zones (DT zones exist; sister zone mapping is per-cluster, THERMAL-AUDIT.md:197-205) | qcpep.wd7150.inf/qcpep.wp7150.inf (145C-1467 family) | THERMAL-AUDIT.md:191 SKIP pair of TZ18. PEP0 THTZ stub returns 0xFFFF for unimplemented zones (THERMAL-AUDIT.md:144-152). |
| \_SB.TZ2 | DEFERRED-BY-DESIGN | ThermalZone surya=QCOM145D a52q=QCOM085D (surya:42801) | sm7150-samsung-a71.dts:82 thermal-zones (DT zones exist; sister zone mapping is per-cluster, THERMAL-AUDIT.md:197-205) | qcpep.wd7150.inf/qcpep.wp7150.inf (145C-1467 family) | THERMAL-AUDIT.md:187 SKIP trip-less gold companion of TZ3. PEP0 THTZ stub returns 0xFFFF for unimplemented zones (THERMAL-AUDIT.md:144-152). |
| \_SB.TZ22 | DEFERRED-BY-DESIGN | ThermalZone surya=QCOM1463 a52q=QCOM0863 (surya:43257) | sm7150-samsung-a71.dts:82 thermal-zones (DT zones exist; sister zone mapping is per-cluster, THERMAL-AUDIT.md:197-205) | qcpep.wd7150.inf/qcpep.wp7150.inf (145C-1467 family) | THERMAL-AUDIT.md:192 SKIP no trips, covered by TZ3. PEP0 THTZ stub returns 0xFFFF for unimplemented zones (THERMAL-AUDIT.md:144-152). |
| \_SB.TZ23 | DEFERRED-BY-DESIGN | ThermalZone surya=QCOM1467 a52q=QCOM0867 (surya:43277) | sm7150-samsung-a71.dts:82 thermal-zones (DT zones exist; sister zone mapping is per-cluster, THERMAL-AUDIT.md:197-205) | qcpep.wd7150.inf/qcpep.wp7150.inf (145C-1467 family) | THERMAL-AUDIT.md:193 SKIP no trips. PEP0 THTZ stub returns 0xFFFF for unimplemented zones (THERMAL-AUDIT.md:144-152). |
| \_SB.TZ41 | DEFERRED-BY-DESIGN | ThermalZone surya=QCOM145F a52q=QCOM085F (surya:43339) | sm7150-samsung-a71.dts:82 thermal-zones (DT zones exist; sister zone mapping is per-cluster, THERMAL-AUDIT.md:197-205) | qcpep.wd7150.inf/qcpep.wp7150.inf (145C-1467 family) | THERMAL-AUDIT.md:194 SKIP _TSP/_TZP only (LTE-coex, QcLteCoexMgr7150.inf exists). PEP0 THTZ stub returns 0xFFFF for unimplemented zones (THERMAL-AUDIT.md:144-152). |
| \_SB.TZ7 | DEFERRED-BY-DESIGN | ThermalZone surya=QCOM144F a52q=QCOM084F (surya:42904) | sm7150-samsung-a71.dts:82 thermal-zones (DT zones exist; sister zone mapping is per-cluster, THERMAL-AUDIT.md:197-205) | qcpep.wd7150.inf/qcpep.wp7150.inf (145C-1467 family) | THERMAL-AUDIT.md:188 SKIP _TZD GPU0.AVS0 absent, no DT gpuss-1 sister zone. PEP0 THTZ stub returns 0xFFFF for unimplemented zones (THERMAL-AUDIT.md:144-152). |
| \_SB.TZ99 | DEFERRED-BY-DESIGN | ThermalZone surya=QCOM145E a52q=QCOM085E (surya:43347) | sm7150-samsung-a71.dts:82 thermal-zones (DT zones exist; sister zone mapping is per-cluster, THERMAL-AUDIT.md:197-205) | qcpep.wd7150.inf/qcpep.wp7150.inf (145C-1467 family) | THERMAL-AUDIT.md:195 SKIP no DT global zone. PEP0 THTZ stub returns 0xFFFF for unimplemented zones (THERMAL-AUDIT.md:144-152). |
| \_SB.URS0.UFN0 | UNKNOWN | Device surya=- a52q=- (surya:42431) | sm7150.dtsi:1249 usb@a600000 (DWC3); sm7150.dtsi:1250 qcom,sm7150-dwc3 | - | Null-_HID USB function-mode child (_ADR 1, surya:42431). No direct INF (QcUsbFnSsFilter7150.inf binds URS0 HID QCOM1497). Device-mode population/model unverified. UNKNOWN; USB gadget lane if wanted. |
| \_SB.URS0.UFN0.RHUB | UNKNOWN | Device surya=- a52q=- (surya:42435) | sm7150.dtsi:1249 usb@a600000 | - | Null-_HID root-hub container (_ADR 0). As UFN0. UNKNOWN. |
| \_SB.URS0.UFN0.RHUB.PRT1 | UNKNOWN | Device surya=- a52q=- (surya:42438) | sm7150.dtsi:1249 usb@a600000; port _PLD surya:42448-42466 | - | Null-_HID port with _UPC/_PLD (BACK/CENTER/LEFT). No direct INF. UNKNOWN with UFN0. |
| \_SB.VFE0 | A71-PRESENT-MISSING-ACPI | Device surya=QCOM1428 a52q=QCOM0828 (surya:41866) | sdmmagpie-camera.dtsi:592 cam_vfe0 qcom,vfe0@acaf000; sdmmagpie-camera.dtsi:554 cam_csid0; sister _CRS 0xAC42000 window matches DT reg (sdmmagpie-camera.dtsi:596) | qccamisp7150.inf ACPI\QCOM1428 | ISP/VFE. _DEP CAMP must be retargeted (CAMP _STA Zero in sister). No proven Windows camera consumer (INVENTORY.md cameras: declared only). Lane: camera. |
<!-- classification-table-end -->

## PRESENT-MISSING ranked by Windows relevance + next lanes

| Rank | Device | Lane | Why / prerequisite |
|---|---|---|---|
| 1 | \_SB.ADSP | audio | Audio PD start; ext INF SEC07150 lines already patched (PIL-EXT-AUDIT.md:94-97). Prereq present: PILC/GLNK/IPC0/RPEN/SSDD in merged2. |
| 2 | \_SB.IPA + \_SB.GSI | cellular-data | Cellular data offload; DT IPA node disabled pending cmd-db BCM check (sm7150-samsung-a71.dts:889-895,932). TREE _CRS retarget is prerequisite. |
| 3 | \_SB.RMNT + \_SB.RVRM | cellular-data | RmNet bridges; useless without IPA/GSI chain above. |
| 4 | \_SB.CCID + \_SB.GPS | cellular | SIM/UIM + location services over MPSS. Header-only, low risk. |
| 5 | \_SB.AUDS, \_SB.ARPC, \_SB.QSM | audio | Follow ADSP in same lane; AUDS binds AudioService, ARPC/QSM are ADSP-channel devices. |
| 6 | \_SB.SEN2 | audio/sensors | SSC sensors via ADSP; needs ADSP+ARPC present first (_DEP). |
| 7 | \_SB.CDSP | compute | Compute PD; no proven Windows consumer yet. Same lane shape as ADSP. |
| 8 | \_SB.QGP0, \_SB.QGP1, \_SB.BAM1 | dma | DMA engines for QUP/crypto. BAM1 _CRS copies verbatim; QGP windows sit inside DT DMA windows. |
| 9 | \_SB.MBRG, \_SB.RMAT, \_SB.DBUS, \_SB.MPTM | cellular | Modem services (bridge/AT/databus/thermal). Header-only. |
| 10 | \_SB.VFE0, \_SB.MPCS, \_SB.JPGE | camera | ISP/CSI/JPEG. Blocked on CAMP _STA-Zero decision + A71 sensor tables; no Windows camera consumer proven. |
| 11 | \_SB.LLC | dma | LLCC; adapt 3-window DT _CRS (sister has 1). |
| 12 | \_SB.DPLB, \_SB.QCDB, \_SB.QDCI, \_SB.QDIG | cellular-diag | Diag/logging bridges. Debug only, last. |
| 13 | \_SB.BAME | dma-debug | CoreSight TMC BAM. Debug only, last. |

Next-lane definitions (exact candidates):

- **audio**: ADSP, ARPC, AUDS, QSM, SEN2 (+ ADCM/AUDD/MBHC/QCRT/SLM1 container decision).
  Retarget: ADSP _CRS IRQ 194 (SPI162) per DT; SEN2 needs ADSP present (_DEP).
  Open: IORT ADSP.ADCM ownership (SMMU-AUDIT.md UNRESOLVED-8); CDI still UNKNOWN.
- **cellular-data**: GSI, IPA, RMNT, RVRM, then CCID, GPS, MBRG, RMAT, DBUS, MPTM.
  Prerequisite: design TREE _CRS (replace 0xDEADBEEF/TCMA placeholder) and verify
  IPA RPMH BCM "IP0" live (mainline DT disables IPA, sm7150-samsung-a71.dts:889-895).
  Diag bridges QCDB/QDCI/QDIG/DPLB last (debug only).
- **camera**: CAMP enable decision first (_STA Zero in sisters), then VFE0, MPCS, JPGE.
  Sensor module bins for A71 sensors (overlay cam-sensor@0/@1/@8…) do not exist yet;
  CAMS/CAMF/AVS0/IMM0/IMM1 stay deferred in this lane's scope.
- **dma**: BAM1 (verbatim _CRS proven), QGP0/QGP1 (window inside DT DMA range),
  LLC (adapt to 3 DT windows), BAME (debug, optional).

## Suspect verification (named in tasking)

- **Audio WCD/I2S/DMIC**: codecs present in DT (wcd937x_tx/rx, tas2562 speaker amp
  sm7150-samsung-a71.dts:1922, sound node :2134). Sister-common ACPI gap is
  ADSP/ARPC/AUDS/QSM/SEN2 (PRESENT-MISSING above) plus null-HID ADCM tree
  (DEFERRED containers; drivers bind ADSP child PDOs 1410/1424/142C per
  qcsubsys7150.inf ADSP_Children). No DMIC/I2S-specific ACPI device exists in
  either sister; DAI wiring is DT/firmware, not ACPI.
- **Camera CAM0/AVS0/CSID**: no CAM0 device in either sister (camera set is
  CAMP/CAMS/CAMF/VFE0/MPCS/JPGE). CSID = MPCS MIPI-CSI (stock csid0@acb3000).
  AVS0 deliberately deferred (GPU/DOD/SMMU audits). CAMP/CAMS/CAMF are
  _STA-Zero in the sisters themselves.
- **Fingerprint**: not in sister∩sister at all (no FP ACPI device in surya or
  a52q extract). A71 DT has etspi,et7xx (overlay:6562) + fingerprint@0
  (sm7150-samsung-a71.dts:1754); goodix/focaltech 0 hits everywhere searched.
  Out of the 79 scope; needs its own ACPI design, not a sister copy.
- **NFC**: surya-only NFCD (not in intersection; a52q has none). A71 hardware
  present (nq@28 overlay:2806, pn547@2b sm7150-samsung-a71.dts:1900) but no
  sister-common ACPI device to copy. Out of scope; separate NFC lane needed.
- **USB-C / DP**: URS0/USB0/UCS0 already in A71 DSDTs; UCS0 _CRS still stub
  (PERFECT-AUDIT.md UNRESOLVED #8, sister pin104 is A71 fuel_irq). DP phy is a
  disabled stub in DT (sm7150.dtsi:407, A71 high-speed only). Missing piece in
  scope is only UFN0/RHUB/PRT1 (UNKNOWN, no direct INF).
- **eSIM/UIM via AMSS**: CCID PRESENT-MISSING (modem UIM service). No eSIM DT
  node (esim/uim 0 hits in searched DTs); A71 has physical SIM. AMSS itself is
  present in merged2 (not a gap).
- **SLPI/sensors**: SLPI literal 0 hits in all searched DTs; SM7150 SSC runs on
  ADSP. SEN2 (CID QCOM146C → qcSensors7150.inf) is the gap, DT ssc_core overlay:5698.
- **Modem via AMSS**: AMSS/PILC/GLNK/IPC0 present in merged2. Gaps are the
  MPSS-service header devices (IPA/GSI/RMNT/…) plus GPS/MPTM, classified above.
  TFTP has no DT node either (AMSS-AUDIT.md:92) yet was adopted header-only in
  merged2; modem-service PRESENT rows here use the same standard (modem DT node
  + direct BSP INF), flagged per-row.

## A71-only sanity list (in A71 union, in neither sister)

<!-- a71only-start -->
| Path | Note |
|---|---|
| \_SB.CPU0 | flat CPU (sister form: SYSM.CLUS.CPU0) |
| \_SB.CPU1 | flat CPU |
| \_SB.CPU2 | flat CPU |
| \_SB.CPU3 | flat CPU |
| \_SB.CPU4 | flat CPU |
| \_SB.CPU5 | flat CPU |
| \_SB.CPU6 | flat CPU |
| \_SB.CPU7 | flat CPU |
| \_SB.SP07 | SE6 SPI 0xA80000 UID7 formula-derived (PERFECT-AUDIT.md:66) |
| \_SB.SPI2 | SE1 SPI 0x884000 UID2 formula-derived (PERFECT-AUDIT.md:64) |
<!-- a71only-end -->

Flat CPU0-7 mirror sister SYSM.CLUS.CPU0-7 (see DEFERRED rows). SPI2/SP07 are
GENI SE1/SE6 controllers formula-derived in PERFECT-AUDIT.md:64-66 (no sister
device at those MMIO bases). Harness asserts this list both ways against a
fresh re-parse of perfect2+merged2 and the fixture sister sets.

Out of scope (not sister∩sister): surya-only 9 (BAM6, BAM7, BAT1, I2C3, IRL1,
NFCD, SP12, SPI1, SPK1), a52q-only 13 (BAT, HWNS, I2C1, I2C5, I2C8, IC12, PM3P,
PMBM, PMGK, PML0, QCSK, QCSP, SPSS). Notable: SPK1 speaker (surya-only) vs A71
tas2562@4c (sm7150-samsung-a71.dts:1922) on existing I2C1 SE0; SPSS (a52q-only,
QCOM1499 in qcsubsys children) has no sister-common ACPI device, SEN2 covers
the SSC sensor path via ADSP on SM7150.

## Limitations

- Extractor takes first `_HID` in a device body; nested-device HIDs do not
  leak upward in these DSDTs (verified by counts vs manual audits), but
  conditional `_STA` (SOID/PLST/HWNL) logic is noted per-row, not evaluated.
- Stock sdmmagpie DTs are used only where mainline sm7150.dtsi has no node
  (camera/coresight/slim); flagged per row. Prior DROP verdicts based on
  mainline-only greps (JPGE) are explicitly revisited, not silently kept.
- Modem-firmware PRESENT rows cite the MPSS DT node; per-service DT nodes do
  not exist for firmware services. That is stated in each such row.

## Files

- `acpi/DEVICE-GAP-AUDIT.md` (this file)
- `acpi/devicegap-fixture.json` (sister sets @d95abf4 for standalone harness reruns)
- `scripts/test-device-gap.py` (stdlib harness; PASS/FAIL + exit code)
- `logs/phase-devgap-*.log` (clone, extract, harness PASS, seeded-FAIL)
