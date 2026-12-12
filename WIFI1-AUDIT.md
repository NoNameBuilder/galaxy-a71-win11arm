# WIFI1 audit — A71 WiFi (WCN3990) bring-up gap chain (phase-wifi1)

Lane WIFI1. Read-only analysis + patch SPEC only. No builds, no device,
no network. Evidence: `acpi/merged9/a71-merged9.dsl` (sha256
`c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b`),
`vendor/drivers/` INF pack (UTF-16 INFs), stock DTS
`/home/signalss/a71-mainline/stock-a71.dts`, mainline DTSI/DTS under
`/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/`,
Mu-Silicium tree `/home/signalss/a71/uefi`. Prior lanes quoted:
`acpi/WLANWIN-AUDIT.md`, `acpi/PILWIN-AUDIT.md`, `acpi/PILFW-AUDIT.md`,
`INVENTORY.md:70-81`, `FD16BUILD-AUDIT.md`. Harness:
`scripts/test-wifi1.py`. Logs: `logs/phase-wifi1-*.log`. Scratch only
`tmp/phase-wifi1/` (seed copy, self-cleaned).

## Verdict (answer first)

**WIFI-BLOCKED-PIL.** The bind path is complete on paper — ACPI parent
present by design, vendor INF binds plain + `SEC07150`, firmware staged —
but the PIL firmware-load execution has never been proven on A71 under
Windows. WiFi is unusable until that chain closes on device. Exact
missing link: proof that qcsubsys → qcpil PIL-TZ → MPSS actually loads
the `wlanmdsp.mbn` WLAN PD into the MSA reservation on A71 APPS
(PILFW: "chain traced; load unproven on A71").

## 1. Hardware path (chip / bus / firmware)

Chip: **WCN3990** combo (WiFi + BT). Bus: **SNOC** (icnss wrapper at
`0x18800000`), not PCIe, not SDIO-direct, not generic AHB.

Stock evidence (`stock-a71.dts:4977-4997`):

```
icnss: qcom,icnss@18800000 {
    compatible = "qcom,icnss";
    reg = <0x18800000 0x800000 0xa0000000 0x10000000 0xb0000000 0x10000>;
    iommus = <0x30 0x240 0x01>;
    interrupts = <0x00 0x19e ... 0x1a9>;   /* SPI 414-425 */
    qcom,wlan-msa-memory = <0x100000>;
    qcom,wlan-msa-fixed-region = <0xaf>;
    vdd-cx-mx-supply / vdd-1.8-xo / vdd-1.3-rfa / vdd-3.3-ch0
```

Stock reserved MSA (`stock-a71.dts:17804-17809`):
`wlan_msa_region@97500000`, `removed-dma-pool`, `no-map`,
`reg = <0x97500000 0x180000>`, phandle `0xaf` (matches
`qcom,wlan-msa-fixed-region`). BT half is separate nodes:
`bt_wcn3990` `qca,wcn3990` (:856) + `wcn3990` btfmslim codec (:917).

Mainline evidence (`sm7150.dtsi:2750-2770`, `sm7150-samsung-a71.dts:2159-2166`):

```
wifi: wifi@18800000 {
    compatible = "qcom,wcn3990-wifi";        /* ath10k_snoc drives it */
    reg = <0 0x18800000 0 0x800000>;
    iommus = <&apps_smmu 0x240 0x1>;
    interrupts = <GIC_SPI 414 ... GIC_SPI 425>;
    memory-region = <&wlan_msa_mem>;          /* @0x9a700000 */
    qcom,msa-fixed-perm;
    status = "disabled";                      /* board DTS sets okay */
}
&wifi { status = "okay"; vdd-0.8-cx-mx = <&pm6150_l9>;
        vdd-1.8-xo = <&pm6150l_l1>; vdd-1.3-rfa = <&pm6150l_l2>;
        vdd-3.3-ch0/ch1 = <&pm6150l_l10>; };
```

Note the two MSA addresses, both quoted: stock Android reservation at
`0x97500000+0x180000`; Mu/Windows carve at `0x9A700000+0x180000`
(mainline `wlan_msa_mem @9a700000` agrees with the Windows side).

Firmware names (tree-staged): `WLANMDSP.MBN` (3983056 B,
`vendor/drivers/Drivers/WLAN/`) — local `%13%` copy of the MPSS remote
PD image `\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn`;
`bdwlan.bin` (26328 B, same dir) — board data. `INVENTORY.md:72-73`
names `vendor/firmware/wlan/qca_cld/{bdwlan.bin,regdb.bin}` (QCA CLD3),
but `vendor/firmware/` is absent live and no `regdb.bin` is staged in
`Drivers/WLAN` (gap #6).

## 2. ACPI scope in merged9 (covering wifi function?)

**By design, there is no ACPI WLAN device scope.** The WLAN function is
covered indirectly: AMSS (modem parent) creates a driver bus child
`QCMS\VEN_QCOM&DEV_142B`; QWLN inside AMSS carries the MMIO/IRQs/MSA as
a resource holder with no `_HID`.

merged9 evidence (`a71-merged9.dsl`):

- Fragment header :1390-1400: "There is NO ACPI QCOM142B device on
  surya/a52q either. The DSDT part is AMSS (QCOM141E) + its QWLN child
  carrying the WLAN MMIO/IRQs."
- `\_SB.AMSS` :1466-1471: `_HID "QCOM141E"`, `_SUB` alias to
  `\_SB.PSUB` (`Name (PSUB, "SEC07150")` :35), `_DEP {PEP0, GLNK, PILC,
  RFS0, RPEN, SSDD}`.
- `\_SB.AMSS.QWLN` :1485-1532: no `_HID`, `_ADR Zero`,
  `Memory32Fixed (0x18800000, 0x00800000)`,
  `Memory32Fixed (0x9A700000, 0x00180000)`, Interrupts
  `0x01BE`–`0x01C9`, `WRST` PowerResource with empty
  `_ON/_OFF/_RST` bodies.
- `\_SB.PILC` :1616-1618: `_HID "QCOM14DF"` (PIL loader parent present).

Token census (merged9 DSL, `grep -c -i`): `WLAN` 15, `QWLN` 6,
`QCOM142B` 5 (comments only), `QCOM141E` 3, `WIFI` 1 (comment text).
ABSENT proof: `WCN` 0, `WCNSS` 0, `qca639` 0, `6391` 0, `3990` 0,
`PCIe` 0. No `Device (WLAN)`, no `Device (WIFI)`, no
`Name (_HID, "QCOM142B")` statement. Spec consequence: **do not add a
QCOM142B ACPI scope** — the Moorea design creates the child from
qcsubsys registry (see §3).

## 3. Windows INF bind

Vendor pack scan (method): all 110 `*.inf` under `vendor/drivers/`
decoded (UTF-16LE), Models/HardwareID + path tokens matched
(WLANWIN census rule, reproduced by harness). Staged INF bind table:

| INF | Models lines (verbatim tokens) | Verdict |
|---|---|---|
| `Drivers/WLAN/qcwlan7150.inf` (28484 B) | `QCMS\VEN_QCOM&DEV_142B` (plain, :30) + `&SUBSYS_IDP07150/SEC07150/QRD07150` (ndi :31-33) + NMODEM `&SUBSYS_IDPA7150/SEC07150/QRDA7150` (:34-36) | **BIND plain + SEC-ready** (SEC07150 ×2) |
| `Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf` | `ACPI\QCOM141E` plain (AMSS) + `ACPI\VEN_QCOM&DEV_141E&SUBSYS_SEC07150` (:56,:75); registry `Desktop\0`/`Mobile\0` `_HID = "QCOM142B"` (:196,:224,:253,:273,:294) | **BIND plain**; creates QCMS child |
| `Extensions/HexagonLoader/qcpilEXT7150.inf` | `SubsystemLoad\WCNSS, MemoryReservation, 0x00180000` (:51) | reservation token present |

`qcwlan7150.inf` also: `Class = Net`, `CopyFiles = QcWlan.CopyFiles,
bdwlanFiles, WlanFWFiles` → `wlanmdsp.mbn` + `bdwlan.bin` to `%13%`,
`AddService = qcwlan`, `ServiceBinary = %13%\qcwlan7150.sys`
(2604808 B); `Needs = VWiFiBus.CopyFiles` (:40). `qcsubsys7150.inf`
carries `WlanPathMapping, Remote,
\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn` (:466).

WLANWIN verdict quoted (`acpi/WLANWIN-AUDIT.md:20-21,30-36`): "Bound
plain: 2 ACPI (UAR4 via `ACPI\QCOM1418`, AMSS via `ACPI\QCOM141E`) +
WLAN child plain (`QCMS\VEN_QCOM&DEV_142B`)" and "Patch verdict:
NEGATIVE — no `patches/wlanwin-subsys-fix.patch` created… Every
SEC07150 line this stack needs (BT base+ext 1471, WLAN 142B ×2)
already exists in the vendor copy".

Inbox possibility: Windows inbox supplies only the virtual WiFi bus
(`netvwifibus` / `VWiFiBus`, referenced above) — **no inbox QCOM WLAN
miniport** exists; the Moorea vendor driver is required. Disk scope of
this scan: the project `vendor/` pack (110 INFs) is the only staged
Windows driver pack in the tree; `vendor/firmware/` path named by
INVENTORY is absent live, staged FW actually lives in
`vendor/drivers/Drivers/WLAN/`. Driver source route: **FOUND**, no
downloads needed.

## 4. PIL / firmware loading dependency chain

Loader chain (PILFW traced): qcsubsys (binds AMSS `QCOM141E`) resolves
`WlanPathMapping` and drives the load through qcpil's PIL-TZ interface
(PILC `QCOM14DF` publishes PIL-TZ; GUID `E2EB84C1…`, qcsubsys INF);
the in-driver TFTP server (`QcTftpKmdf`, binds TFTP `QCOM148B`) serves
RFS-path files — the WLAN remote image
`\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn` — from host
mappings (`Local %13%\WLANMDSP.MBN`); the modem loads the WLAN PD via
that RFS remote path; qcwlan (QCMS child DEV_142B) reads `bdwlan.bin`
board data over SNOC. The MSA carve `0x9A700000+0x180000` backs the
WCNSS load (qcpilEXT `SubsystemLoad\WCNSS` reservation `0x180000`,
exact size match) and is separate from PIL relocatable image memory.

PILWIN verdict quoted (`acpi/PILWIN-AUDIT.md:14-20`): "Core PIL
devices: 8 bound, 0 SUBSYS-gated-unresolved, 0 unbound. PILC, AMSS
(modem), ADSP, CDSP, PDSR, TFTP, SSDD, RFS0 each have a plain-HID
Models match in `vendor/drivers`… and every PIL *extension* section
that matches only via `&SUBSYS_SEC07150` already carries that line in
the vendor copy".

Proven on APPS? **No.** PILFW table (:63,:66): MODEM "chain traced;
load unproven on A71", WLAN "traced; `bdwlan.bin` vs sys-hardcoded
`bdwlan30.bin` variant UNKNOWN". PILFW PE consequence (:196-208):
without drivers *installed* (DISM: CopyFiles + registry `*ImagePath`,
`Local`/`Remote` mappings, writable TFTP RFS root, PILC/AMSS
`_SUB=SEC07150`), "modem/WLAN/ADSP/CDSP/BT dead in PE". Static trace
is complete end-to-end; execution proof is the missing link. The PGCM
allocation algorithm remains UNKNOWN-proof (PILFW §PGCM) — possibly
relevant to relocatable loads, but WCNSS uses the fixed MSA region.

## 5. Mu-Silicium wifi DXE / pre-OS init

**Absent — expected, proven.** Filename + token search over
`/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg` and
`Silicon/Qualcomm/MooreaPkg` (`*.inf/*.dec/*.dsc/*.c/*.h`): zero hits
for `wifi|wlan|wcn` tokens, zero matching filenames. The only pre-OS
WiFi-related piece is the memmap carve: live
`a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:48` has
`{"DXE Heap", 0x97700000, 0x04500000, …}` containing the
`0x9A700000+0x180000` window; the `WLAN MSA` descriptor split is
applied by build patch (`patches/a71pkg-memmap-msa.patch`) to scratch
build trees only — hence no live-tree token. Firmware loading is
OS-driver-side only (PILFW: "loader is OS-driver side only"), so no
DXE wifi driver is needed. (The XNU/hakios tree at
`/home/signalss/a71/hakios` has `wifi3990.c` etc. — a different OS
lane, not the Mu/Windows boot path.)

FD16 stack note: FD16BUILD ships the merged9 AML byte-equal with the
msa/fwregions memmap patches in its stack and "WLAN/IPA segment
addresses" unchanged (:82) — pre-OS reservation present, no DXE load.

## 6. Ranked gap list

1. **PIL load execution unproven on A71 (top blocker).** Chain traced
   statically (§4), never executed under Windows on device. Missing
   link: completed qcsubsys→PIL-TZ→MPSS load of `wlanmdsp.mbn` PD into
   MSA `0x9A700000+0x180000`.
2. **`bdwlan` variant UNKNOWN.** INF stages `bdwlan.bin`; qcwlan7150.sys
   hardcodes `\DRIVERS\bdwlan30.bin` + `%sbdwlan.b%s` pattern (PILFW
   UNKNOWN #3). Board-data selection unproven.
3. **Driver installation gap (deployment).** Files must land by PnP
   install (DISM offline servicing: CopyFiles to `%13%` + registry
   state), not by copy; PE needs PILFW (a)–(d) all satisfied.
4. **QWLN WRST stub.** PowerResource `_ON/_OFF/_RST` empty — no power
   sequencing for the WLAN block; may matter if rail sequencing is
   required beyond `_DEP {PEP0, MMU0}`.
5. **QWLN IRQ numbering offset to verify.** merged9 QWLN Interrupts
   `0x01BE`–`0x01C9` (446–457) vs stock/mainline SPI 414–425
   (`0x19E`–`0x1A9`): +32. Likely GSB-base difference, unverified —
   could misroute WLAN interrupts if plain SPI numbering was intended.
6. **`regdb.bin` not staged.** INVENTORY names it under
   `vendor/firmware/wlan/qca_cld/`; that tree is absent live and
   `Drivers/WLAN/` has no `regdb.bin`. Regulatory DB source unlocated
   on disk (may be sys-embedded or optional).
7. **No Mu DXE wifi init** — by design (§5), no action.

## 7. Minimal SPEC (no downloads, no invented ACPI)

- **ACPI scope spec: NONE needed.** Do not add a `QCOM142B` Device —
  merged9 AMSS+QWLN is the correct Moorea shape (§2). Only permitted
  future ACPI edits, each needing its own traced evidence: (a) verify/
  correct QWLN Interrupt numbering base (gap #5); (b) implement WRST
  `_ON/_OFF` only from a traced hardware power sequence — do not
  invent. No other scope lines.
- **Driver source route: FOUND.** Vendor Moorea 7150 pack in
  `vendor/drivers/`: `Drivers/WLAN/qcwlan7150.inf` (+`.sys/.cat`,
  `WLANMDSP.MBN`, `bdwlan.bin`), `Drivers/Subsystems/CombinedSubsystem/
  qcsubsys7150.inf`, `Drivers/SOC/HexagonLoader/qcpil7150.inf` +
  `Extensions/HexagonLoader/qcpilEXT7150.inf`, TFTP/glink/scm packages.
  Route: DISM offline servicing into the serviced Windows image so
  CopyFiles (`%13%` = `Windows\System32\drivers`) and INF registry
  values land (PILFW DC-builder note). Inbox `netvwifibus` alone is
  NOT a substitute.
- **Proof step (future device lane, not this lane):** boot serviced
  Windows with the stack installed; confirm QCMS `DEV_142B` child
  enumeration, PIL-TZ load result for WCNSS, `bdwlan` selection, then
  WLAN function. Until then verdict stays WIFI-BLOCKED-PIL.

## 8. Harness

`scripts/test-wifi1.py` (stdlib only, nice -n 10): merged9 DSL/AML sha
pins; live checker `scripts/check-acpi.py` on merged9 DSL must return
rc0 with `SUMMARY pass=74 fail=0 warn=38`; merged9 wifi tokens (PSUB
`SEC07150`, AMSS `QCOM141E`, QWLN ranges `0x18800000`/`0x9A700000`,
PILC `QCOM14DF`) and absent-scope asserts (no `_HID QCOM142B`, no
`Device (WLAN/WIFI)`); UTF-16 INF asserts (qcwlan plain + SEC07150×2 +
FW tokens, qcsubsys registry `_HID QCOM142B` + `WlanPathMapping`,
qcpilEXT `SubsystemLoad\WCNSS` `0x00180000`); staged FW sizes
(`WLANMDSP.MBN` 3983056, `bdwlan.bin` 26328, `regdb.bin` absent);
stock/mainline dtsi tokens (`qcom,icnss@18800000`,
`qcom,wcn3990-wifi`, `ath10k_snoc` comment, board `&wifi`); a71Pkg
no-wifi-filename assert + DXE Heap token; this audit's tokens.
`--seed` flips `QCOM141E`→`QCOM9999` in a tmp copy under
`tmp/phase-wifi1/` → token check must FAIL rc1 (expected). Scratch
removed on exit in all modes. Logs: `logs/phase-wifi1-harness.log`
(PASS rc0), `logs/phase-wifi1-seed.log` (FAIL rc1, expected),
`logs/phase-wifi1-harness-postcleanup.log` (PASS rc0 after cleanup).
