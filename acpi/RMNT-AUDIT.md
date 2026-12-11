# RMNT/RVRM/CCID/GPS/MBRG/RMAT audit (phase-rmnt)

Host-only. No DSL edited except new `acpi/extra-rmnt.dsl`. Sister
evidence: Silicium-ACPI `d95abf4` (surya SM7150 + a52q SM7125),
cloned to `tmp/phase-rmnt/` (removed at lane end). Moorea BSP:
`3a2f39b` clone, 109 INFs decoded (cross-checked vs
`out/driver-manifest.json`). DT: mainline `sm7150.dtsi` /
`sm7150-samsung-a71.dts`, stock overlay
`sm7150-sec-a71-eur-overlay-r07.dts`, stock `sdmmagpie.dtsi`
corroboration. Reproduce: `python3 scripts/test-rmnt-acpi.py`
(`--seed` = negative mode).

## Classification table

<!-- classification-table-start -->
| Path | Verdict | Sister (surya) | DT evidence | Moorea INF | Rationale |
|---|---|---|---|---|---|
| \_SB.RMNT | ADD-FRAGMENT | QCOM14A1 surya:41256 header-only; Scope `_STA Return (0x0F)` surya:41286-41292 | Common MPSS: `sm7150.dtsi:2601-2635` remoteproc_mpss + glink-edge `label = "modem"` :2632, enabled `sm7150-samsung-a71.dts:2005`; extra: ipa_fw_mem `sm7150.dtsi:319`, r07 `rmnet_ipa0` :4313, stock `qcom,rmnet-ipa3` sdmmagpie.dtsi:2753 | qcrmnetbridge7150.inf:35 plain `ACPI\QCOM14A1` | Real header device in both sisters (not zero-stub). RmNetBridge data path; needs IPA/GSI lane for actual data. |
| \_SB.RVRM | ADD-FRAGMENT | QCOM14A8 surya:43660 header-only; Scope `_STA 0x0F` surya:43690-43696 | Common MPSS (above); rmnet-ipa stock node sdmmagpie.dtsi:2752-2753 | qcrevrmnet7150.inf:43 plain `ACPI\QCOM14A8` | Reverse RmNet channel. Same evidence shape as RMNT. |
| \_SB.CCID | ADD-FRAGMENT | QCOM14A7 surya:41280 header-only; Scope `_STA 0x0F` surya:41318-41324 | Common MPSS (above). No AP uim/ccid node: 0 `uim` hits in sm7150.dtsi/a71.dts/r07 (service lives in MPSS firmware) | qcccidbridge7150.inf:33 plain `ACPI\QCOM14A7` | CCIDBridge to MPSS UIM/SIM service. Physical SIM on A71; no eSIM DT evidence — no eSIM claim made. |
| \_SB.GPS | ADD-FRAGMENT | QCOM1472 surya:40873; `_DEP {\_SB.GLNK}` :40875-40878, `_UID Zero` :40881; conditional `_STA` :40886-40901 | Common MPSS (above). No AP gnss node: 0 `gnss` hits in sm7150.dtsi/a71.dts/r07 (GNSS service in MPSS firmware) | qcgnss7150.inf:46,49 plain `ACPI\QCOM1472` (UMDF qcgnss.dll) | Location service over MPSS/GLNK. Sister conditional `_STA` collapsed to `0x0F` (see below). |
| \_SB.MBRG | ADD-FRAGMENT | QCOM1407 surya:41262 header-only; Scope `_STA 0x0F` surya:41294-41300 | Common MPSS (above); no per-service AP node (firmware bridge) | qcmbrg7150.inf:35 plain `ACPI\QCOM1407` | ModemBridge. Header-only, binds service driver. |
| \_SB.RMAT | ADD-FRAGMENT | QCOM1408 surya:41268 header-only; Scope `_STA 0x0F` surya:41302-41308 | Common MPSS (above); no per-service AP node (AT channel in MPSS) | qcremoteat7150.inf:36 plain `ACPI\QCOM1408` | RemoteAT command channel. Header-only. |
<!-- classification-table-end -->

Verdicts use only ADD-FRAGMENT / PROXY-COVERED / STUB-SISTER-ONLY /
NO-DRIVER / DT-ABSENT. All six = ADD-FRAGMENT: sister pattern (real
device, `_STA 0x0F`) + INF plain-HID service + MPSS DT trace all
present. Not PROXY-COVERED: `qcsubsys7150.inf` AMSS_Children create
only the QCOM142B QCMS child (:191-194 and MQBI/APQ_A twins); none
of the six HIDs is created by the AMSS driver, and merged3 has no
SAM0-style proxy. Not STUB-SISTER-ONLY: no `_STA Return (Zero)`
anywhere in the six sister bodies (quoted in fragment header;
GPS Zero branches are SOID-gated to non-A71 platforms, below).
Not NO-DRIVER: every HID has a Moorea 7150 INF with a real
`.sys`/UMDF service (below). Not DT-ABSENT: the hardware/service
lives in MPSS firmware, which DT does model (remoteproc_mpss
enabled on A71); per-service AP-linux nodes never existed for
firmware services — same standard already applied to TFTP/RPEN
(header-only in merged3, TFTP comment: "no TFTP node exists in A71
DT (Windows-side transport)") and to ARPC in the AUDS lane
("No AP DT node of its own: firmware GLINK channel").

## Sister bodies (quoted shape)

Five of six are 5-line header devices with a separate Scope `_STA`,
e.g. surya RMNT `Device (RMNT) { Name (_HID, "QCOM14A1") Alias
(\_SB.PSUB, _SUB) }` (surya:41256-41260) + `Scope (\_SB.RMNT) {
Method (_STA...) { Return (0x0F) } }` (surya:41286-41292). MBRG
(surya:41262, `_STA` :41294-41300), RMAT (surya:41268, :41302-41308),
CCID (surya:41280, :41318-41324) and RVRM (surya:43660, :43690-43696)
are identical in shape. No `_CRS` on any of the six; `_DEP` only on
GPS. a52q bodies are shape-identical with SM7125 HIDs
(QCOM08A1/08A8/08A7/0872/0807/0808) — not used, they match no
Moorea 7150 INF.

GPS (surya:40873-40901) is the only non-trivial body: `_DEP
{\_SB.GLNK}`, `_UID Zero`, and a conditional `_STA` returning Zero
only when `(\_SB.SOID == 0x0194 || 0x0154)` with `\__SB.PLST`
conditions (:40888-40895), else `0x0F` (:40896-40899). merged3
defines neither `\_SB.SOID` nor `\_SB.PLST` (SOID never assigned,
stays 0xFFFFFFFF, merged3:1329-1330), so both Zero branches are
dead on A71; the fragment emits the Else value `0x0F` directly
(same adaptation as RFS0/PILC in merged3). `_DEP` target `\_SB.GLNK`
is present in merged3.

## DT parse (reserved-memory + nodes)

Common MPSS trace, file:line each: `pil_modem_mem: modem_mem:
modem@8d000000` reserved (`sm7150.dtsi:376-379`); ABL stub
`pil_modem: mss@4080000` (`sm7150.dtsi:484-486`); real node
`remoteproc@4080000` `compatible = "qcom,sm7150-mpss-pas"`
(`sm7150.dtsi:2601-2603`) with `memory-region = <&pil_modem_mem>`
(:2621) and `glink-edge { label = "modem"; qcom,remote-pid = <1> }`
(:2630-2635); enabled on A71 (`sm7150-samsung-a71.dts:2005-2007`
`&remoteproc_mpss { status = "okay"; }`, node itself
`status = "disabled"` in the dtsi :2628 until board enables it).
Stock corroboration: `pil_modem: qcom,mss@4080000` compatible
`qcom,pil-tz-generic`, firmware-name "modem"
(sdmmagpie.dtsi:2619-2634). Overlay r07: `modem_shared_mem_region@
BA000000` compatible `modem-removed-dma-pool` (:4102-4106),
memshare modem client (:4250-4261), glinkpkt edge "mpss" (:4235-4242).

Per-device extras: RMNT/RVRM — `pil_ipa_fw_mem: ipa-fw@9a900000`
+ `ipa-gsi@9a910000` reserved windows (`sm7150.dtsi:319-327`),
r07 args `net_boost,node = "rmnet_ipa0"` (:4313), stock
`qcom,rmnet-ipa { compatible = "qcom,rmnet-ipa3"; }`
(sdmmagpie.dtsi:2752-2754). GPS — no gnss/gps node in any of the
three A71 DTs (0 hits; harness asserts the absence fact): GNSS
runs inside MPSS, reached over GLNK/IPC. CCID — no uim/esim/ccid
node (0 hits): UIM service inside MPSS; A71 population is a
physical SIM (DEVICE-GAP-AUDIT.md:193-195). MBRG/RMAT — no AP
node; bridge/AT channels to MPSS over GLNK. `rmtfs` remote
filesystem regions: none named rmtfs in the searched DTs (RFS0 is
already in merged3 via IPC0; nothing here depends on it).

## Acronym semantics (as evidenced, not guessed)

- RMNT = RmNet bridge. INF string: "Qualcomm(R) Data RmNetBridge
  Device" (qcrmnetbridge7150.inf:66-67), service `RMNBRG`
  (:46), binary `qcrmnetbridge7150.sys` (:54). DT stock node name
  is `qcom,rmnet-ipa3` (sdmmagpie.dtsi:2753).
- RVRM = reverse RmNet. INF: "Qualcomm(R) Data RevRmNet Device"
  (qcrevrmnet7150.inf:118-119), service `QCrevrmnet` (:68),
  registry `EnableModemPingSupport` (:80,111-114) plus a WiFi
  notifier exe service (:69) — modem-to-host reverse channel.
- CCID = CCID bridge. INF: "Qualcomm(R) CCID Device"
  (qcccidbridge7150.inf:65-66), service `CCIDBridge` (:43),
  directory `Drivers/Cellular/CCID`, binary
  `qcccidbridge7150.sys`. There is no USB `_CRS`, no USB class
  evidence in sister or INF: evidenced role is a bridge to the
  MPSS UIM (SIM) service, not a USB smartcard reader. Do not
  claim smartcard-reader function from the acronym.
- GPS = qcgnss location. INF: "Qualcomm(R) Location"
  (qcgnss7150.inf:295), UMDF driver `qcgnss.dll` loaded via
  `WUDFRd` (:76, :271-287), IZat/GNSS registry block (:96-250).
  GNSS processing is in MPSS firmware; AP sees only the GLNK
  service device.
- MBRG = modem bridge. INF: "Qualcomm(R) Data Modembridge Device"
  (qcmbrg7150.inf:66-67), service `MBRG` (:46), in
  `Drivers/Cellular/ModemBridge`.
- RMAT = remote AT. INF: "Qualcomm(R) Data RemoteAt Device"
  (qcremoteat7150.inf:80-81), driver service `RemoteAt` (:49)
  plus user service `RemoteAtSrvc` exe (:50,67) — AT-command
  channel to MPSS.

## Consequence

With these six devices present, the six Moorea services bind by
plain HID and can open their GLINK/IPC channels once AMSS/GLNK/
IPC0 are up (all present in merged3). That is enumeration +
channel access only: RMNT/RVRM data traffic additionally needs
the IPA/GSI lane (separate lane; IPA DT node is disabled pending
cmd-db BCM verification, DEVICE-GAP-AUDIT.md:81,161-162), GPS
needs the MPSS location service live, CCID needs the MPSS UIM
service + physical SIM. None of the six is boot-critical
(DEVICE-GAP-AUDIT.md:41-49 boot chain does not include them).
Risk is low: header-only devices, no `_CRS` windows to conflict,
one `_DEP` (GPS→GLNK, present).

## Files

- `acpi/extra-rmnt.dsl` — 6 devices, Scope(\_SB).
- `scripts/test-rmnt-acpi.py` — stdlib harness; merged3 snapshot,
  DT parse, INF set (tmp-clone / manifest / fallback modes stated
  in output); `--seed` injects invented HID QCOM9999 → FAIL.
- `logs/phase-rmnt-*.log` — clone, harness PASS, seeded FAIL, iasl.
