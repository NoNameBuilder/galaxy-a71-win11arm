# BAM1/BAME/QGP0/QGP1/LLC audit (phase-bam)

Scope: five sister-only ACPI devices — `_SB.BAM1`, `_SB.BAME`,
`_SB.QGP0`, `_SB.QGP1`, `_SB.LLC`. Host-only; no DSL edited
(fragment is a new file, not yet merged into any DSDT).

## Verdicts

| Device | Verdict | HID (surya SM7150) | Moorea INF | DT trace | Fragment |
|---|---|---|---|---|---|
| BAM1 | ADD-FRAGMENT | QCOM140A _UID 1 | qckmbam7150.inf | stock qcrypto bam-base exact; mainline base/IRQ exact | yes |
| BAME | ADD-FRAGMENT | QCOM140A _UID 0x0E | qckmbam7150.inf | stock tmc_etr bam-base exact; IRQ untraced in DT | yes (debug) |
| QGP0 | ADD-FRAGMENT | QCOM1493 _UID 0 | qcgpi7150.inf | gpi_dma0 window contains _CRS; IRQs subset | yes |
| QGP1 | ADD-FRAGMENT | QCOM1493 _UID 1 | qcgpi7150.inf | gpi_dma1 window contains _CRS; surya IRQs subset | yes |
| LLC | ADD-FRAGMENT | QCOM148C | qcsyscache7150.inf | llcc broadcast window in both DTs; IRQ untraced in DT | yes |

No PROXY-COVERED case: merged3 (`acpi/merged3/a71-merged3.dsl`,
53 devices parsed) contains none of the five names and none of
the HIDs QCOM140A/QCOM1493/QCOM148C, and no device claims any of
the five MMIO windows (harness NEGATIVE asserts). No NO-DRIVER
case: all three HIDs are in the Moorea INF Models set. No
DT-ABSENT case: all five hardware blocks exist in SM7150 DT.
Since every device is ADD, `acpi/extra-bam.dsl` contains no
zero-scope negatives.

## Evidence

### Sisters (Silicium-ACPI @d95abf48088db3ee186d9c218d924fdfecd0673d)

Clone: `https://github.com/Project-Silicium/Silicium-ACPI` →
scratch `tmp/phase-bam/Silicium-ACPI` (removed at lane end);
extraction log `logs/phase-bam-sisters.log`.

| Device | surya | a52q | _CRS (surya) | _DEP / _STA |
|---|---|---|---|---|
| BAM1 | :26984 | :38265 | 0x1DC4000/0x24000, IRQ 0x130 Edge | none / none |
| BAME | :27076 | :38311 | 0x6064000/0x15000, IRQ 0xC7 Edge | none / none |
| QGP0 | :40903 | :51937 | 0x804000/0x50000, IRQs 0x114/116/118 Level | none / none |
| QGP1 | :40934 | :51964 | 0xA04000/0x50000, IRQs 0x138/13A/13C Level | none / none |
| LLC | :29675 | :41236 | 0x9600000/0x50000, IRQ 0x266 Edge | _DEP {PEP0} / none |

All five carry `Alias (\_SB.PSUB, _SUB)` and (except LLC)
`Name (_CCA, Zero)`. Sister divergences, resolved in favour of
surya (SM7150) + DT: BAM1 trigger surya Edge vs a52q Level — DT
says LEVEL_HIGH, fragment uses Level. QGP0 a52q lists only
0x114/0x118; surya's three IRQs are all in the SM7150 DT list.
QGP1 a52q IRQs (0x2A5/2A8/2A9 = SPI645+) are SM7125 values and
are not copied. a52q HIDs (QCOM08xx) are not used anywhere.

### DT (mainline sm7150.dtsi + stock sdmmagpie*.dtsi)

Full extraction: `logs/phase-bam-dt.log`. ACPI IRQ = GIC SPI + 32.

| Device | DT node | reg | interrupts |
|---|---|---|---|
| BAM1 | `cryptobam: dma-controller@1dc4000` sm7150.dtsi:1213-1216; stock `qcom_crypto: qcrypto@1de0000` sdmmagpie.dtsi:2517-2522 | mainline 0x1DC4000/0x1C000; stock crypto-bam-base 0x1DC4000/0x24000 | SPI272 both (mainline LEVEL_HIGH :1216; stock `<0 272 0>` :2522) |
| BAME | `tmc_etr: tmc@6048000` sdmmagpie-coresight.dtsi:105-111 (reg-names tmc-base, **bam-base**) | bam-base 0x6064000/0x15000 | tmc byte-cntr SPI270 Edge :125 — a different IRQ; BAM-pipe SPI167 (ACPI 0xC7) has no DT owner in any searched DT |
| QGP0 | `gpi_dma0: dma-controller@800000` sm7150.dtsi:1859-1873 (stock twin sdmmagpie.dtsi:1095-1108) | 0x800000/0x60000 | SPI244-251 Level :1862-1869 |
| QGP1 | `gpi_dma1: dma-controller@a00000` sm7150.dtsi:1876-1890 (stock twin sdmmagpie.dtsi:1111-1124) | 0xA00000/0x60000 | SPI279-284, 293, 294 Level :1879-1886 |
| LLC | `system-cache-controller@9200000` sm7150.dtsi:2058-2064; stock `qcom,llcc@9200000` sdmmagpie.dtsi:1507-1519 | mainline 3 windows 0x9200000/0x9280000/0x9600000 each 0x50000; stock single 0x9200000/0x450000 | **none** — neither LLCC node declares interrupts; sister SPI582 (ACPI 0x266) untraced in DT |

Notes: mainline cryptobam reg length 0x1C000 conflicts with its
own comment (sm7150.dtsi:1208-1212, "size 0x24000, IRQ 272")
and with stock 0x24000; the fragment follows stock/sister
0x24000 (`ponytail:` mainline reg is the outlier; if the qckmbam
driver maps past the last mainline-claimed byte on real A71
hardware, re-derive from a device register dump). QCE itself is
`crypto: crypto@1de0000` sm7150.dtsi:1226-1235
(`qcom,sm7150-qce`, `dmas = <&cryptobam 4>, <&cryptobam 5>`) —
no ACPI device for QCE exists in sisters either; BAM1 is the
pipe engine only. LLCC exists as an ACPI device in **both**
sisters (not DT-only infra), with identical _CRS/_IRQ — the
EDK2 reference value, hence trusted-as-sister-pattern but
flagged DT-untraced. LLC _CRS covers only the broadcast window,
as in both sisters; the llcc0/llcc1 bases stay unclaimed
(DEVICE-GAP-AUDIT's "adapt to 3 windows" is not adopted: no
evidence the Windows syscache driver expects more than the
sister-proven single window, and leading extra windows could
shift a positional mapping).

### Moorea BSP INFs (109 UTF-16, @3a2f39bc612f648c1e12c6dfa38821229b0e95c7)

Clone: `https://github.com/Project-Aloha/windows_silicon_qcom_moorea`
→ scratch `tmp/phase-bam/moorea` (removed at lane end); decode
log `logs/phase-bam-infs.log`. 120 distinct `ACPI\QCOMxxxx` /
`ACPI\VEN_QCOM&DEV_xxxx` HIDs across the 109 INFs; all three
target HIDs present:

| INF | Models line | Binds |
|---|---|---|
| Drivers/SOC/System/BusAccessModule/qckmbam7150.inf:38 | `ACPI\QCOM140A` | BAM1 (_UID 1), BAME (_UID 0x0E) — single plain entry, driver distinguishes by _UID |
| Drivers/SOC/Buses/GPI/qcgpi7150.inf:38 | `ACPI\QCOM1493` | QGP0 (_UID 0), QGP1 (_UID 1) |
| Drivers/SOC/System/CacheController/qcsyscache7150.inf:41 | `ACPI\QCOM148C` | LLC |

None of the three INFs carries SUBSYS/SEC07150 constraint lines;
the `_SUB` alias is copied for sister fidelity and SEC-pattern
completeness, not because matching needs it. No crypto/QCE INF
exists anywhere in the 109 (name/content search; only
qcscm7150.inf matched the word "crypto").

### A71 merged3 baseline

`acpi/merged3/a71-merged3.dsl`: PSUB = "SEC07150" (once);
SVMJ = 0xFFFF sentinel; MMU0/MMU1 use direct
`Name (_HRV, 0x0001)`. The fragment follows that convention for
LLC `_HRV` instead of the sister `Alias (\_SB.SVMJ, _HRV)`
(which would yield the 0xFFFF sentinel). LLC `_DEP {PEP0}`
verbatim from sisters; PEP0 present in merged3. BAM/QGP have
no sister `_DEP`; none invented.

## Consequence

- **BAM1**: enables qckmbam7150.inf enumeration of the crypto
  BAM. It does **not** by itself enable hardware crypto:
  Moorea ships no QCE/crypto driver, and storage encryption on
  SM7150 Windows runs through the UFS miniport's inline-crypto
  engine (ICE, DT `crypto@1d90000` sm7150.dtsi:1198), not
  through QCE/BAM1. TLS/crypto offload likewise has no consumer
  in the BSP. Expect software crypto to remain the path; BAM1
  is inventory-complete and ready if a QCE driver is ported.
  Caveat (SMMU lane owns this, not redone here): cryptobam/
  crypto SIDs 0x504/0x514 are DT-only in IORT and stock splits
  qcedev 0x506/0x516 vs qcrypto 0x504/0x514
  (SMMU-AUDIT.md UNRESOLVED-6) — a BAM driver that DMAs before
  an IORT mapping exists may fault; resolve in IORT lane.
- **BAME**: debug-only (CoreSight TMC-ETR BAM). No QDSS
  consumer exists in A71 DSDTs; qckmbam may bind _UID 0x0E and
  sit idle. IRQ SPI167 is sister-EDK2 evidence only.
- **QGP0/QGP1**: enable qcgpi7150.inf (GPI DMA engines behind
  the GENI SEs). SE controllers in merged3 already enumerate
  without them; this adds the DMA path the GPI driver expects.
- **LLC**: qcsyscache7150.inf binds a real driver, so LLC is
  not driver-less infra — but the cache itself is
  firmware/TZ-managed and always-on; merged3 boots without
  this device. Adding it completes inventory and lets the
  syscache driver do its management role; _DEP on PEP0 orders
  it after power management. IRQ SPI582 is sister-EDK2 only.

## Fragment

`acpi/extra-bam.dsl` — `Scope (\_SB)` with the five devices,
sister-shaped, DT-traced _CRS, `_SUB` alias on each, LLC
`_DEP {PEP0}` + `_HRV 0x0001`. Insert inside `\_SB` (after
`extra-amss-deps.dsl`). All five proved ADD, so no negative
zero-scope statements are emitted.

## Harness

`scripts/test-bam-acpi.py` (stdlib). Parses the merged3
snapshot, the fragment, the three DT files, and the Moorea INF
HID set (live UTF-16 decode of `tmp/phase-bam/moorea` when
present; otherwise the stated fallback constants
{140A, 1493, 148C} cross-checked against
`out/driver-manifest.json`). Asserts: negative coverage (no
name/HID in merged3), fragment == exactly 5 names, HID ∈ INF,
UIDs, _SUB aliases, _CRS windows ⊆ DT windows, BAM1/QGP IRQs
⊆ DT SPI lists (+32, Level), BAME/LLC IRQs == both-sisters
values with DT-absence verified, _DEP targets exist, temp
merged3+fragment iasl 0 errors/0 warnings with each device
exactly once.

```sh
python3 scripts/test-bam-acpi.py                      # live INF set if clone present
python3 scripts/test-bam-acpi.py --moorea nonexistent # fixture fallback
python3 scripts/test-bam-acpi.py --seed-invented-hid  # must FAIL, exit 1
```

Logs: `logs/phase-bam-sisters.log`, `logs/phase-bam-dt.log`,
`logs/phase-bam-infs.log`, `logs/phase-bam-harness.log`
(PASS, exit 0), `logs/phase-bam-seed.log` (invented
QCOM1FFF/1FFE/1FFD → 10 FAILs, exit 1),
`logs/phase-bam-fixture.log` (PASS, exit 0). Scratch
`tmp/phase-bam/` (both clones, harness workdir) removed at
lane end; harness needs no scratch on rerun except its
self-cleaning temp merge.

## Files

- `acpi/extra-bam.dsl`
- `acpi/BAM-AUDIT.md` (this file)
- `scripts/test-bam-acpi.py`
- `logs/phase-bam-*.log`
