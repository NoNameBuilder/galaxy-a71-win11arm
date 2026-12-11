# NFC controller ACPI audit — Galaxy A71 (SM7150)

Verdict: **NEGATIVE, zero-scope.** `acpi/extra-nfc.dsl` is
comment-only (no `Device`/`Scope`/`_CRS`). Sister surya traces
`NFCD`/`NXP1001` with pins matching one A71 population, but
the BSP-INF gate, controller gate, `NFCS` pin, and per-unit
population all fail. Shipping `NFCD` now would enumerate a
device no Moorea driver binds, on (verbatim) the wrong GENI SE.

Host-only lane; no DSLs edited. Clones used in
`tmp/phase-nfc/` only and cleaned at lane end:
Silicium-ACPI `@d95abf48088db3ee186d9c218d924fdfecd0673d`,
Moorea `windows_silicon_qcom_moorea`
`@3a2f39bc612f648c1e12c6dfa38821229b0e95c7`.

## Chip evidence per source

| Source | Chip / node | Addr | IRQ / VEN / FIRM | Extra GPIOs |
|---|---|---|---|---|
| `INVENTORY.md:102-105` | conflict preserved: `qcom,nq-nci`/`nq@28` plus `pn547@2B`, plus `p61` ESE on SE1 SPI | 0x28 / 0x2B | 0x25 / 0xC / 0x24 | clkreq 0x1F |
| Mainline `sm7150-samsung-a71.dts` (`pn547: pn547@2b`, ~L1902) | `nxp,pn547`, `nxp,nxp-nci-i2c` (NXP PN547-class). Comment ~L1877-1884: PN547 variant modelled; NQ210 units carry `nq@28` instead, same pins/bus | 0x2B | TLMM37 edge / 12 / 36 | — (pinctrl `nfc_default` 12/36/37; SE2 ctl SPI603, GPIO34/35, 1 MHz) |
| Stock r07 overlay `fragment@31` (`nq@28`, L2806) | `qcom,nq-nci` (NQ210 family; stock `nq-nci.h NFCC_NQ_210`) | 0x28 | 0x25=37 / 0xC=12 / 0x24=36 | clkreq 0x1F=31, esepwr 0x5E=94 |
| Stock r07 overlay `fragment@127` (`pn547@2B`, L6643) | `pn547` (stock string) | 0x2B | 0x25=37 / 0xC=12 / 0x24=36 | clk_req 0x1F=31, pwr_req 0x5E=94, pvdd 0x41=65 |
| Moorea BSP `docs/DTs/sdmmagpie-qrd.dts.filled.txt:28160` (and IDP overlay) | `qcom,nq-nci` generic QRD/IDP node | 0x28 | 37 / 12 / 36 | clkreq 31, esepwr 94 |
| Sister surya `NFCD` (Silicium `@d95abf4` L40995-41198) | `_HID "NXP1001"`, `_CID "ACPINXP1001"`; `_CRS` I2C + `GpioInt` pin 0x25; `NFCP` 0xC, `NFCF` 0x24, `NFCS` 0x16; `_DSM` power/fw + EEPROM buffer, PEP0-episode `_PS0/_PS3` | 0x28 on `\_SB.IC10` | 37 / 12 / 36 | `NFCS` 22 (no A71 DT trace) |
| Sister a52q DSDT | **no `NFCD`, no `NXP1001` (0/0 hits)** | — | — | — |
| A71 `merged5` (`acpi/merged5/a71-merged5.dsl`) | no NFC device: comment-stripped `NFCD`=0, `NFC`=0, `pn547`=0. SE2 bus controller only: `I2C3` `_HID QCOM1411` 0x888000 IRQ635 (L638-656, comment "stock NFC pn547 bus; controller only") | — | — | `IC10` 0xA8C000 also present (L721) |

No `sdmmagpie-nfc.dtsi` exists in the local stock tree
(`find *nfc*.dtsi` = 0); stock evidence above is the r07
overlay fragments (the board-enable path) + Moorea docs DTs.
There is no `nxp,pn557` node anywhere in the A71 DTs searched
(mainline modelled chip is PN547; task hypothesis `pn557`
not present).

## Alignment matrix (gate: all must align to ship)

| Item | Sister surya | A71 DT | Aligned? |
|---|---|---|---|
| I2C addr | 0x28 | 0x28 (`nq`) **and** 0x2B (`pn547`) | one population only |
| IRQ/VEN/FIRM pins | 37/12/36 | 37/12/36 both | yes |
| Extra pins | `NFCS` 22 only | clkreq31 + (esepwr94 \| pvdd65+pwr_req94) | **no** (22 untraced; extras diverge by population) |
| Controller | `\_SB.IC10` (0xA8C000) | SE2 = `\_SB.I2C3` (0x888000) | **no** — verbatim copy = wrong SE |
| HID binds a Windows driver | `NXP1001`/`ACPINXP1001` | Moorea INFs: **0 hits** (below) | **no** |

## Moorea BSP INF evidence (decisive)

Live scan of the `@3a2f39b` clone (UTF-16-decoded INFs):
109 `.inf` files, 120 normalized ACPI HIDs (`ACPI\QCOMxxxx`
+ `VEN_QCOM&DEV_xxxx`). Keyword counts in INFs:
`NXP1001` 0, `ACPINXP` 0, `NFC` 0, `pn547` 0, `qcnfc` 0,
`nq-nci` 0, `NearField` 0, word-`\bNCI\b` 0. The 8 files
containing substring `NCI` match only `Dependencies`
(`SpbCx`/`GPIOClx` contexts). No `*nfc*`/`*nxp*` filenames.
BSP `README.md:34` lists NFC under "Currently non functional
chipset features". **No NFC/NCI INF exists in the BSP**;
`qcnfc`/`nxp` driver traces = 0. (Windows WoA NFC evidence
here is BSP-only, per lane scope; no inbox-driver claim made.)

## Verdict and consequence

**Do not add `NFCD` to merged6.** With no BSP INF binding
`NXP1001`, an ACPI NFC device would enumerate driverless:
NFC is expected **dead in Windows** unless an INF binding
the chosen HID is found outside this BSP and staged. The
surya `_DSM` EEPROM buffer, GPIO `Field`s (`NFPO`/`NFFO`)
and PEP0-episode `_PS0/_PS3` are additionally sister-private
(device paths `\_SB.NFCD.*`, IC10 bus) and unvalidated for A71.

Merged6 note: keep `I2C3` (SE2 controller) exactly as in
merged5; add no NFCD. Revisit only when **all** hold:
(1) an INF binding the HID is located and staged;
(2) target-unit population resolved (`nq@28` 0x28 vs
`pn547@2B` 0x2B, with matching clkreq/esepwr/pvdd extras);
(3) controller retarget IC10→I2C3 and `NFCS` pin 22
traced to the actual NFC driver's GPIO semantics;
(4) `_DSM`/power methods re-derived from that driver.

## Verification

- `scripts/test-nfc-acpi.py` → `logs/phase-nfc-pyharness.log`:
  **PASS exit 0** (live clones): DT ground truth (mainline +
  r07 both populations), sister surya/a52q, INF live scan,
  merged5 stripped counts, fragment zero-scope lock,
  temp merged (merged5+fragment) iasl 0 errors/0 warnings,
  AML produced, 0 duplicate paths (608 objects).
  Positive guard (addr∈DT, pins⊆DT, controller=`\_SB.I2C3`,
  HID∈INF) passes vacuously (0 devices) and is enforced on
  any future device.
- `logs/phase-nfc-fallback.log`: same harness with clones
  pointed at absent paths → **PASS exit 0** in stated
  fallback mode (sister constants `@d95abf4` L40995-41070;
  INF fallback = 109 files/120 HIDs, NFC HID set empty).
- Seed: invented HID `NXP9999` NFCD injected in tmp copy →
  guard rejects (HID ∉ INF) in-process and CLI exits 1,
  asserted inside the harness itself.
- `logs/phase-nfc-iasl.log`: clone commits + merged iasl
  (0 Errors, 0 Warnings).

Deliverables (only files created by this lane):
`acpi/extra-nfc.dsl`, `acpi/NFC-AUDIT.md`,
`scripts/test-nfc-acpi.py`, `logs/phase-nfc-*.log`.
