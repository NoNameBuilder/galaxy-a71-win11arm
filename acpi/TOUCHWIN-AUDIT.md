# Windows touch-driver ecosystem audit — SM7150-class (phase-touchwin)

Deliverables: `acpi/extra-touchwin.dsl` (**POSITIVE subset: TSC1 STFT556A
for the ST FTS @0x49 population only**), `scripts/test-touchwin.py`,
`logs/phase-touchwin-*.log`. Clones lived in `tmp/phase-touchwin/corpus/`
(shallow, cleaned at end); harness LIVE mode recomputes from them,
RECORDED mode (post-cleanup) falls back to the tables below, stated.

**Headline:** touch drivers DO exist in the WoA ecosystem — but Qualcomm
BSPs ship none of them. Every searched sister binds a **vendor `_HID` +
vendor HIDClass KMDF driver** (never inbox HID-over-I2C). For A71: the ST
population maps 1:1 onto the a52q/a52sxq sister construct and its
FingerTipS556A driver (**DRIVER-FOUND + EMIT** below). The SEC Y771 driver
also exists publicly (**DRIVER-FOUND**, S6SY761Touch → `SCSY0761`) but is
**NO-EMIT**: a second TSC device would double-claim GpioInt pin 9 with no
traced probe-all/arbitration precedent (TOUCH-AUDIT blocker stands), and
its traced construct is Exynos9810-form, not SM7150-class sister form.
Synaptics DSX is **NEGATIVE**: no Windows INF for any DSX part exists in
the searched corpus.

DT truth (TOUCH-AUDIT.md, unchanged): all populations on SE7 I2C8
(QCOM1411 @0xA84000 IRQ386, already correct in perfect3/merged5) —
SEC `sec,sec_ts` @0x48 IRQ TLMM9 no reset / ST `st,fts` @0x49 IRQ TLMM9
reset TLMM8 / Synaptics `synaptics,dsx-i2c` @0x20 IRQ TLMM9 reset TLMM8.
Bootloader board-ID selects per unit (`touch=` cmdline); unknowable
host-side. QCOM1411 itself binds only the I2C **bus** driver
(`qci2c7150.inf` → `ACPI\QCOM1411`, Moorea) — no touch child binds the
parent HID; children bind their own HIDs below.

## 1. Search log (source + commit + query → result)

GitHub code search (`gh api search/code`, authenticated):

| # | Query | Result |
|---|---|---|
| 1 | `STFT556A` | total 1 — `arminask/WoA-Docs` `Touchscreen-controller-configuration.md` (bring-up guide, §2) |
| 2 | `NTTS36672C`, `NTTS36672` | total 0 / 0 (UTF-16 INFs not indexed; clone grep authoritative) |
| 3 | `s6sy761` | total 44096 — Linux config noise; refined by #4 |
| 4 | `s6sy761 extension:inf` | total 3 — `ntdevlabs/exynos9810-woa`, `Safiyah-Aqilah/exynos9810-woa` (fork), `DominikKleszcz/S6SY761TouchPad-final-test-signing1` |
| 5 | `sec_ts extension:inf` | total 2 — Star2LtePkg `AcpiTables.inf` in exynos9810-woa (+fork) |
| 6 | `SEC07150` | total 0 |
| 7 | `synaptics_dsx extension:inf` | total 0 |
| 8 | `SNPTSTCM` | total 1 — Linux mh2lm patch (`shenli99/ios-mh2lm`), no INF |
| 9 | `SNPTSTCM extension:inf` | total 0 |

GitHub repo search (`search/repositories`): `a52sxq drivers` → 1
(`Project-Aloha/windows_oem_samsung_a52sxq`); `a52q drivers windows` → 0;
`surya windows drivers` → 0; `surya drivers` → 2 (noise); `sec_ts windows`
→ 1 (noise); `SNPTSTCM` → 0; `windows_oem_samsung` → 8;
`org:Project-Aloha windows_oem` → 8; `windows_oem_xiaomi` → 16 (incl.
`remtrik-stuff/windows_oem_xiaomi_surya` + `_vayu`); `org:Project-Silicium`
→ Mu-Silicium, Device-Binaries, Guides, Silicium-ACPI, Carbon-Hypervisor.

Clones (shallow, `tmp/phase-touchwin/corpus/`, decoded-INF grep):

| Clone @commit | INFs | Touch result |
|---|---|---|
| `Project-Aloha/windows_silicon_qcom_moorea@3a2f39bc612f` | 109 | all touch tokens 0; `QCOM1411` only in `qci2c7150.inf`; sole HIDClass INF is LED (`qchwnled7150`) |
| `WOA-Project/windows_silicon_qcom_lahaina@b15ff64d04a` | 160 | all touch tokens 0; HIDClass = LED only |
| `WOA-Project/windows_silicon_qcom_kona@22221a09e02` | 136 | tokens STFT556A/NTTS36672C/SEC/SNPT = 0; `qcImproveTouch8250.inf` binds `ACPI\QCOM257B` (DSP trusted-touch autologger INF, Kona-only device, absent on A71); HIDClass other = LED |
| `edk2-porting/WOA-Drivers@524346372da` (Renegade) | 143 `.inf_` | touch binds: `STFT0521` (FingerTipS Mi8/Mix3), `FTTS8719` (FocalTech), `MSHW1003`/`NOKIA_TOUCH` (SynapticsTouch OP5/6, Polaris), `NTTS3667` (nt36xxx) — no STFT556A, no NTTS36672C, no SEC/DSX |
| `Project-Silicium/Silicium-ACPI@d95abf48088` | 27 DSDTs | TSC1 census §2 (11 TSC1s, all single-device, _CID 0) |
| `arminask/windows_oem_samsung_a52q@f4c7f131984` | OEM pack | `Drivers/Touch/SamsungA52sxq_FingerTipS556A.inf` → `ACPI\STFT556A` HIDClass (fetched+decoded; clone in corpus) |

Fetched INFs (decoded bind lines; repos w/ actual touch code only):

| Repo@commit | INF | Bind |
|---|---|---|
| `Project-Aloha/windows_oem_samsung_a52sxq@da4c28f26ea` | `Drivers/Touch/FingerTipS556A.inf` | `ACPI\STFT556A`, HIDClass, KMDF, `LowerFilters=FingerTipS556A` |
| `remtrik-stuff/windows_oem_xiaomi_surya@6ea85c2f243` | `Drivers/Touch/nt36xxx.inf` | `ACPI\NTTS36672C`, HIDClass ("Renegade Project") |
| `remtrik-stuff/windows_oem_xiaomi_vayu@90194f92f1d` | `Drivers/Touch/nt36xxx.inf` | `ACPI\NTTS36672C`, HIDClass (NovaTek NT36672C SPI) |
| `ntdevlabs/exynos9810-woa@6e2cacf15f6` | `drivers/S6SY761Touch/S6SY761Touch.inf` | `ACPI\SCSY0761`, HIDClass (GPL source in repo; origin `TheMorc/S6SY761Touch@3b63cab3d30`) |
| `Project-Aloha/windows_oem_samsung_gts7fewifi` | `FocalTechTouch.inf` | `ACPI\FT8203` |
| `Ost268/windows_oem_samsung_q2q` | `fts9cu80f.inf` | `ACPI\STFT180F` |
| `halal-beef/windows_oem_samsung_gta3xllte` | `FTS1BA90ATouch.inf` | `ACPI\FTSA90A` |
| `Project-Aloha/windows_oem_xiaomi_raphael` | `vhidmini.inf` | `ACPI\GDGT9889` |
| `Project-Aloha/windows_oem_xiaomi_haydn` | `FocalTechTouch.inf` | `ACPI\FTTS3658` |
| `Project-Aloha/windows_oem_lge_sm8150_alpha` | `sw42000.inf` | `ACPI\LGSW4200` (mh2 DSDT says SNPTSTCM — different board/HID; no SNPTSTCM INF found) |
| `Project-Aloha/windows_oem_xiaomi_cepheus` | — | repo empty (HTTP 409) |
| Samsung OEM trees `gtaxllte` (AistopGit) | — | no touch INF path |

Web/doc: Microsoft Learn "Plug and Play Support for I2C" + "Troubleshooting
Common Errors" (HID) — §3. `arminask/WoA-Docs@dbb600beaf4` touch bring-up
guide (SM7325/a52sxq; STFT556A construct + PEP0 LPXC example). Local Mu
tree copy `/home/signalss/a71/uefi@6f7443ae` `Status.md` read-only (§2);
its `Silicium-ACPI@84da366` subdir TSC1 lines byte-match the upstream
clone cited above.

## 2. Sister Windows-touch status — who binds surya/a52q TSC1?

Mu `Status.md` OS Status (Windows column): **surya Touchscreen ✅**
(:4532) and **a52q Touchscreen ✅** (:4782, despite its "drivers not
published yet" note — the packs above are the publication).

Silicium-ACPI@d95abf4 TSC1 census (27 DSDTs, 11 TSC1, brace-aware parse):
mh2 `SNPTSTCM` I2C@0x20 · a52q/a52sxq `STFT556A` I2C@0x49 · cepheus
`STFT0521` I2C@0x49 · alioth `FTTS3658` SPI · lisa/renoir `GDGT9897` SPI ·
nabu `NTTS3652` SPI · surya/vayu `NTTS36672C` SPI · miatoll TSC1 with
`_ADR 0`, no `_HID`. All single-device, `_CID` count 0, IRQ GpioInt pin
(board-specific), `_DEP {GIO0, <bus>, PEP0}`.

Answers: **surya's TSC1 HID is `NTTS36672C`** (SPI1, GpioInt pin 9) —
bound in Windows by **`nt36xxx.inf` → `ACPI\NTTS36672C`** (HIDClass KMDF,
`remtrik-stuff/windows_oem_xiaomi_surya`, fw bins alongside). The lane
brief's "surya TSC1 STFT556A" conflates sisters: `STFT556A` is
a52q/a52sxq's HID (I2C@0x49), bound by **FingerTipS556A.inf**. Ecosystem
pattern (11/11): vendor `_HID` (no `_CID`) + per-board vendor HIDClass
driver INF. No sister uses inbox HID-over-I2C/SPI transport binding.

## 3. Microsoft inbox HID-over-I2C — does it cover SEC Y771? No.

Per Microsoft Learn (found docs): HID-over-I2C v1.0 requires
`_CID = PNP0C50` always; inbox `hidi2c.inf` binds `ACPI\PNP0C50`; the
device must speak the HID-over-I2C protocol (HID descriptor at the `_DSM`
address, Exclusive/Level/ActiveLow GPIO interrupt). SEC Y771 speaks the
Samsung sec_ts register protocol (Linux `sec_ts`/`s6sy761` driver; the
Windows S6SY761Touch `Device.c` is a port of it) and DSX likewise speaks
Synaptics' vendor protocol — neither is HID-I2C protocol, and no sister
emits the PNP0C50 form. **A vendor-protocol driver INF per HID is
required**; that is exactly what FingerTipS556A.inf / nt36xxx.inf /
S6SY761Touch.inf are. (Renegade's SynapticsTouch binds `MSHW1003` — the
Lumia Synaptics HID-I2C part — a third, different protocol/part; not DSX.)

## 4. Per-population verdicts (A71 DT populations)

| Population | Windows driver | Sister construct | Verdict |
|---|---|---|---|
| **ST FTS** `st,fts` @0x49, IRQ9, reset8 | **DRIVER-FOUND**: `FingerTipS556A.inf` → `ACPI\STFT556A` (a52q pack `arminask@f4c7f13` + Aloha a52sxq pack `da4c28f`, both HIDClass) | a52q TSC1 verbatim: `_DEP {GIO0,I2C8,PEP0}`, `I2cSerialBusV2 0x0049` 400 kHz on `\_SB.I2C8`, GpioInt Level/ActiveLow pin 9, `_S1D/_S2D/_S3D=3` — addr/controller/IRQ DT-exact for A71. Reset GpioIo pin 8 added per DT (form traced in mh2 TSC1; sisters omit reset, PullDown = deasserted idle for ACTIVE_HIGH) | **DRIVER-FOUND + EMIT** (`extra-touchwin.dsl` TSC1) |
| **SEC Y771** `samsung,s6sy761` @0x48, IRQ9, no reset | **DRIVER-FOUND**: `S6SY761Touch.inf` → `ACPI\SCSY0761`, HIDClass, public GPL source (ntdevlabs exynos9810-woa port of TheMorc driver ← Linux sec_ts). Caveat: repo README calls its candidate update "not deployed or hardware-qualified" (retained v24 baseline; unsigned catalog) | Traced construct is Exynos9810-form (Star2Lte DSDT TSP0: `I2cSerialBusV2 0x0048` on Samsung I2C0, GIC `Interrupt` 76 Level/ActiveLow + MMIO window) — not SM7150-class sister form; GpioInt/I2C8 adaptation is synthesizable but the **pin-9 double-claim** (two Exclusive GpioInt 9 devices) has no traced arbitration/probe-all precedent in any searched DSDT | **DRIVER-FOUND + NO-EMIT** (deferred; exact unblock in §5) |
| **Synaptics DSX** @0x20, IRQ9, reset8 | **NEGATIVE**: no DSX INF anywhere searched (code `synaptics_dsx extension:inf` = 0; BSP/WOA/OEM corpora above). mh2 `SNPTSTCM` @0x20 INF not found (searches = 0); MSHW1003 driver is a different part/protocol | mh2 construct exists (SNPTSTCM, pin 0x7A + reset GpioIo 0x36) but part identity vs A71 DSX ("s3908", still untraced) and protocol equivalence unproven | **NEGATIVE** |

ST part-identity caveat (honest): A71 DT names no ST firmware/part
string (r07 `st_fts@49` has no `firmware_name`); a52sxq DT (WoA-Docs
guide) names fw `fts5cu56a_a52sxq.bin` for its @0x49 ST node. The map
rests on exact addr+IRQ+controller+compatible-family (`st,fts`/
`stmfts`/`stm,stm_ts`) equality. If an A71 ST unit carries a different
FTS variant, FingerTipS556A.sys probe-fails on I2C reads (the Linux
absent-IC behavior) — dead touch on that unit, no hang risk claimed.

Deliberate omissions in the fragment: `_PS0/_PS3` PEP0 episode writer
(sister PGID/DBUF/FLD0 stores) — merged5 PEP0 has FLD0 (Phase-abd) but
no LPXC TSC1 entry; A71 rail-vote strings for ST supplies
(pm6150_l10/pm6150l_l7) are untraced (ABD-lane precedent: no invented
writer). Device therefore has no suspend power episode (stays D0);
basic function does not depend on it in any traced evidence.

## 5. Consequence + exact missing artifacts

Severity: **HIGH for usability, not for boot.** Without any TSC device
(today's perfect3/merged5), Windows input on A71 is physical keys only
(BTNS PM01 incl. pon-win power/vol−) plus any USB HID keyboard/mouse —
OOBE/install without USB input is impaired. With `extra-touchwin.dsl`
merged: ST-populated units get touchscreen input (subject to the
part-identity caveat above); SEC- and Synaptics-populated units still
have **no** touch (the ST TSC1 probe NACKs @0x49 and fails clean; the
populated IC is never enumerated). Per-unit population is board-ID
selected and host-unknowable, so coverage is genuinely partial.

Exact missing artifacts, per population:
- **SEC emit**: (1) a traced pin-9 sharing/probe-all precedent (dual
  Exclusive/Shared GpioInt devices, or `_STA` population gating) in a
  shipping WoA DSDT or Microsoft doc applied to this shape; (2) a
  hardware-qualified deployment decision for S6SY761Touch (signed
  catalog, on-device proof on an SEC-variant A71). The HID (`SCSY0761`),
  driver source, addr (0x48) and IRQ type (Level/Low pin 9) are traced
  and recorded in the harness constants.
- **Synaptics**: any Windows INF binding a DSX-part HID + A71 part
  identity for `synaptics_dsx@20` (the "s3908" string remains untraced
  in every scoped source, incl. this lane).
- **ST power management** (non-blocking): traced A71 PEP0 LPXC TSC1
  entry (rail-vote resource IDs for pm6150_l10/pm6150l_l7) to re-add
  sister `_PS0/_PS3` writers.
- **Ecosystem**: a published FingerTipS556A-class driver *inside* a
  Qualcomm SM7150 BSP (Moorea/Lahaina/Kona all ship none — drivers live
  in OEM packs), and any public INF binding `SNPTSTCM` (mh2).

## 6. Harness

`python3 scripts/test-touchwin.py` (stdlib): DT constants + local DT
parse when present; perfect3/merged5 pristine parse (I2C8 QCOM1411,
0 TSC); LIVE corpus recompute (BSP decoded-INF counts/tokens/binds incl.
negative 0-hit records, Silicium 27/11 census, a52q-oem FingerTip bind)
with RECORDED fallback stated post-cleanup; fragment HID ∈ found-INF
binds + addr/IRQ/reset ∈ DT truth (st 0x49/9/8) + SEC/Synaptics
zero-device records; temp merge into perfect3 **and** merged5 (Device
inserted before IC10) iasl 0 errors, TSC1/STFT556A dup0. `--seed`
appends invented `QCOM9999` TSC9 → `frag-hid-bind` FAIL, exit 1
(`logs/phase-touchwin-seed.log`).
