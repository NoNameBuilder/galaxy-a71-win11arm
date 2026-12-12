# RTCWIN1 audit — Windows ARM64 client driver for RTC ACPI000E (PRTC) on SM7150

Lane RTCWIN1. LIGHT host-only. NO EMULATION/QEMU, NO builds/compiles,
NO downloads >10MB (web pages/text only; no binary fetched), vendor/
never modified. Scratch only `tmp/phase-rtcwin1/` (seed copy, removed
at end, verified absent). Harness `scripts/test-rtcwin1.py` (stdlib,
`nice -n 10`); logs `logs/phase-rtcwin1-*.log`.

Sources read (read-only): `DRIVGAP1-AUDIT.md` (ACPI000E in
NO-INF-ANYWHERE 5, 112 INFs scanned), `acpi/PRTC2-AUDIT.md`,
`acpi/PMICRTC-AUDIT.md`, `acpi/RTCSURYA-AUDIT.md`,
`acpi/RTCFLASH-AUDIT.md`, `acpi/RTCUEFI-AUDIT.md` (UEFI RealTimeClock
FD10/FD11 present, Null lib
`B336F62D-4135-4A55-AE4E-4971BBF0885D`; Windows time source UNKNOWN),
`acpi/DEVSWEEP-AUDIT.md` (latest on disk). Live disk census this lane:
`logs/phase-rtcwin1-census.log`. Web evidence: §3 search log (fetched
page text quoted where fetched; search-snippet-only items marked).

## Verdicts (answers first)

- VERDICT INBOX-FALLBACK-PROVEN
- SM7150_SPECIFIC_DRIVER_COUNT 0
- ACPI000E_INF_HIT_COUNT 0
- PRTC_INF_HIT_COUNT 0
- REALTIMECLOCK_INF_HIT_COUNT 0
- INF_SCANNED_COUNT 112
- VENDOR_INF_COUNT 112
- PROJECT_NONVENDOR_INF_COUNT 0
- WEBSEARCH_QUERY_COUNT 14

Headline: **no SM7150/Snapdragon-specific Windows ARM64 RTC client
driver exists anywhere found** (0/112 on-disk INFs; web hits are x86
OEM packages, a Surface-SUBSYS extension, aggregator pages, DSDT docs,
or Linux drivers). **But the generic inbox fallback is real:**
`ACPI000E` is the standard ACPI Time and Alarm Device, and Windows'
inbox `acpitime.sys` ("ACPI Wake Alarm") binds `*ACPI000E` — with
ARM64 builds proven in Windows 11 (§4 quotes). Scope limit, stated
plainly: binding-level fallback is proven; **whether `acpitime.sys`
binds and runs against Qualcomm's PRTC subset (`_GCP`/`_GRT`/`_SRT`
only) on SM7150, and whether it supplies wall-clock time, is UNKNOWN**
— no fetched source shows an NTARM64 Models line or an SM7150 runtime
result. Prior lanes' "no named inbox class" (PRTC2, repo-only grep)
is superseded for the binding question by the web evidence in §4,
not for the SM7150-runtime question.

## 1. Disk re-check (live python scan this lane)

Method (stdlib, `nice -n 10`): every `*.inf` under project root
(excl. `.git/`, `tmp/`) and under `vendor/`, UTF-16-tolerant decode
(utf-16 → utf-8-sig → utf-8 → latin-1), case-insensitive substring
per token. Full log: `logs/phase-rtcwin1-census.log`.

- VENDOR_INF_COUNT 112 (all under `vendor/`: `drivers/` + `dwc3-host/`;
  matches DRIVGAP1 census 112 = 110 + 2).
- PROJECT_NONVENDOR_INF_COUNT 0 — project total is also 112; there is
  no `.inf` anywhere else in the tree (incl. `acpi/moorea-fixed/`).
- `ACPI000E`: **0 hit lines / 0 files** (vendor and project scopes).
- `PRTC`: **0 hit lines / 0 files**.
- `RealTimeClock`: **0 hit lines / 0 files**.

No hit line exists to quote — absence was searched over all lines of
all 112 INFs. This re-confirms DRIVGAP1/PRTC2 (0/110 drivers + 0/2
dwc3) with the wider project scope added. Positive-control sanity is
inherited from DRIVGAP1 §4 (`STFT556A` found in
`fingertips556a/FingerTipS556A.inf:40` by the same decode method);
this lane adds no new control INF.

## 2. Known Windows-on-Snapdragon packs on disk (searched paths)

Searched by name (`surya`/`a52sxq`/`a52q`/`moorea`, case-insensitive)
over the whole project tree excl. `.git/`, `tmp/`, `logs/`, `scripts/`:

- `vendor/` top level contains only `drivers/` and `dwc3-host/` — no
  surya or a52sxq directory exists on disk. The on-disk Mooréa BSP is
  `vendor/drivers/` itself (110 INFs, scanned §1, 0 hits).
- Named hits (9, none a driver pack): `MOOREA-AUDIT.md`,
  `patches/moorea-pil-pgm.patch`, `patches/moorea-amss-subsys.patch`,
  `patches/moorea-a71-subsys.patch`,
  `patches/moorea-pil-ext-subsys.patch`,
  `patches/a71pkg-moorea-fixed-acpi.patch`, `acpi/moorea-fixed/`
  (ACPI tables, 0 INFs), `acpi/RTCSURYA-AUDIT.md`,
  `acpi/SURYACLONE-AUDIT.md`.
- Prior-lane clone results restated (clones deleted then, not
  re-fetched here — download cap): RTCSURYA cloned
  `Project-Aloha/windows_oem_samsung_a52sxq` @da4c28f26ea, 23 INFs,
  `ACPI000E`/`PRTC`/word-RTC-on-Models all **0**; surya pack recorded
  only as shorthand `remtrik-stuff/windows_oem_xiaomi_surya`, no full
  URL, never cloned. SURYACLONE likewise 0 RTC INFs.

## 3. Web search log (per query; every candidate classified)

14 `websearch` queries run. Fetch = page text via webfetch (≤10MB);
`snippet` = search-result text only (fetch empty/429 noted).

### Q1 `"ACPI000E" Windows driver`

- `winraid.level1techs.com/t/request-acpi-wake-alarm-driver-for-win7-x64/105377`
  — forum thread (snippet). Poster offers `Acpitime.zip` (17.7 KB)
  for Win7 x64 / ASRock B360. **Driver binary, x86-era; not ARM64.**
- `h30434.www3.hp.com/.../Hp-15-d103tx-notebook-driver-for-ACPI-ACPI000E/td-p/3836870`
  — forum (snippet). Quotes an INF: `[AcpiTime.NTamd64]`
  `%\*ACPI000E.DeviceDesc% = AcpiTime_Inst,\*ACPI000E`, with
  `acpitime.inf.zip` attachment; follow-up reports signature error
  Code 52. **Driver INF, NTamd64 section only shown; not ARM64 proof.**
- `driverguide.com/driver/download/ACPI-wake-alarm-ACPI000E` —
  aggregator/SEO download page (snippet); utility upsell, no
  verifiable binary/INF text. **Not evidence of an SM7150 driver.**
- `outbyte.com/drivers/chipsets/umpass/intel-r-acpi-device-acpi000e`
  and `.../standard-system-devices/acpi-wake-alarm` — aggregator
  listings (snippet): HWIDs `*ACPI000E`, `ACPI\ACPI000E`, versions
  incl. `10.0.26020.1000`, file sizes 6–13 KB, arch unstated.
  **Download-broker pages, not a Qualcomm package.**
- `driveridentifier.com/scan/acpi-wake-alarm-acpi000e-driver/...`
  (ASUS Pro Q570M-C) — aggregator zip list (snippet), versions
  `10.0.18362.1` etc. **Broker page; x64/intel context.**
- `drvhub.net/devices/chipsets/acpi` — aggregator index (snippet).
  **Index only.**

### Q2 `PRTC ACPI000E Snapdragon`

- `deepwiki.com/aarch64-laptops/build/7-acpi-tables-reference`
  (snippet; full fetch 429) — docs: Qualcomm ACPI dump reference;
  mapping row "`ACPI000E` | PRTC | RTC driver | Real-time clock"
  (Linux-side table). **Docs, no Windows driver.**
- `deepwiki.com/aarch64-laptops/build/7.7-qualcomm-snapdragon-dev-kit-(sdm8380)`
  (snippet; fetch 429) — docs: Snapdragon Dev Kit (SDM8380/X Elite)
  DSDT has `\_SB.PRTC` `ACPI000E` with `_GRT`/`_SRT`/`_GWS`/`_CWS`/
  `_STP`/`_TIP`/`_TIV`. **Docs + stock DSDT dump; proves other
  Qualcomm Windows platforms ship the same device, names no driver.**
- `github.com/Project-Silicium/Guides/.../ACPI/README.md` — porting
  guide (snippet). **Docs.**
- `itu.int/rec/.../G.8272` — ITU telecom "primary reference time
  clock (PRTC)". **Acronym collision, unrelated.**

### Q3 `SM7150 surya Windows RTC driver`

- `github.com/Project-Aloha/mu_aloha_platforms/pull/445` — merged PR
  "Add SM7150 support and POCO X3 support" (snippet): UEFI/BSP port
  discussion ("remtrik was porting drivers & uefi for 7150");
  **no RTC driver/INF named in the fetched text.**
- `renegade-project.tech/en/devices/xiaomi/surya` — device page
  (snippet): EDK2 status Windows Y, but "This device does not
  currently support Windows." **Docs/status, no RTC driver.**
- Remaining hits: Linux/postmarketOS SM7150 pages. **Wrong OS.**

### Q4 `"ACPI\QCOM" RTC Windows 11 ARM`

- `learn.microsoft.com/en-us/windows-hardware/drivers/bringup/hardware-requirements-for-soc-based-platforms`
  — **fetched full text** (§5 quote). Microsoft docs.
- `community.nxp.com/t5/i-MX-Processors/RTC-support-on-Windows-On-Arm`
  — forum Q&A (snippet): i.MX8M SNVS BSP RTC, external I2C RTC
  question. **NXP, not Qualcomm; no ACPI000E driver.**
- `review.coreboot.org/q/516f426e...` (AMD) — "Windows 11 RTC driver
  doesn't like when IRQ8 is shared" (snippet). **x86 CMOS/PNP0B00
  path, not ACPI000E.**
- `lore-kernel...sc8280xp-blackrock: switch to uefi rtc offset`
  (snippet): Linux patches; notes Windows on X Elite uses a UEFI
  variable for RTC offset. **Linux patch/docs, no Windows binary.**

### Extra queries (inbox-fallback hunt, 10)

- `"acpitime.sys" ARM64 Windows` + `"acpitime.sys" "26100" ARM64` →
  `m417z.com/winbindex-data-insider?file=acpitime.sys` (snippet;
  webfetch returned empty — JS page; `winbindex-data` variant 404):
  rows quoted in §4. **Binary index proving ARM64 builds exist;
  binaries not downloaded (text-only cap).**
- `"ACPI000E" "acpitime" Windows ARM64` / `"AcpiTime_Inst" "*ACPI000E" inf` →
  HP snippet above (NTamd64), `batcmd.com/windows/11/services/acpitime/`
  (**fetched**, §4), Linux `acpi_tad.c` (`{"ACPI000E", 0}` table) and
  `sysfs-devices-platform-ACPI-TAD` (caps bits; snippet). **Linux
  drivers/docs corroborate generic-ID binding pattern only.**
- `"ACPI Wake Alarm" inbox driver Windows 11 ARM64 acpitime.sys` →
  batcmd (fetched), file.net/SystemLookup service pages (snippet),
  `learn.microsoft.com/.../kernel/acpi-driver` (snippet: Acpi.sys is
  inbox; no ACPI000E mention).
- `"ACPI Wake Alarm" ARM64 Snapdragon Windows 11 device` →
  `treexy.com/products/driver-fusion/database/extensions/microsoft/surface-acpi-wake-alarm`
  (**fetched full text**, §4) and
  `driveridentifier.com/.../samsung-galaxy-book4-edge.../%2AACPI000E`
  (**fetched**, §4: Galaxy Book4 Edge = Snapdragon X Elite ARM64
  laptop; page lists `*ACPI000E`, version `10.0.26100.1` — aggregator
  quality, corroboration only). Acer-A14 Snapdragon-X repo docs
  appeared; no ACPI000E/PRTC failure or driver named in fetched text.
- `site:github.com "ACPI000E"` Snapdragon / `site:winbindex-data...`
  → repo READMEs (Mooréa/Hana/Kailua BSPs, WOA-Drivers) and adapter
  INF example; **no RTC INF in any.** One query returned no results.

Candidate classification summary: **driver binaries found web-side =
x86 `acpitime` packages only (Win7/Intel era) + Surface SUBSYS
extension packages (arm64 builds listed, not fetched)**. No
SM7150/Snapdragon Windows RTC driver binary, INF, or package spec
exists in any hit. Docs/dead/broker pages: everything else above.

## 4. Fallback determination (evidence quoted)

Windows ARM64 inbox handling of `ACPI000E`:

1. **Generic bind exists (x64 text):** HP forum quotes the inbox INF
   models line `[AcpiTime.NTamd64]` →
   `%\*ACPI000E.DeviceDesc% = AcpiTime_Inst,\*ACPI000E`.
2. **ARM64 binary exists in Windows 11:** Winbindex rows (snippet):
   `acpitime.sys | Windows 11 Insider | ARM64 | 10.0.29716.1001 |
   23.5 KB` and `| ARM64 | 10.0.26100.10032 | 24.5 KB` (26100 = Win11
   24H2). The binary ships for ARM64.
3. **ARM64 DEV_000E device in the wild:** Treexy page (fetched):
   Hardware IDs `ACPI\VEN_ACPI&DEV_000E&SUBSYS_MSHW0214`,
   `ACPI\VEN_ACPI&DEV_000E&SUBSYS_MSHW0217`; INF
   `surfacetimealarmacpifilter.inf`; arm64 package versions listed
   (1.44.10.0, 1.42.137.0, 1.40.137.0, 1.24.137.0). An ARM64 extension
   package attaching to a `DEV_000E` device presupposes the base
   inbox driver on ARM64.
4. **Service presence:** batcmd (fetched): "Display name: ACPI Wake
   Alarm Driver | Service name: acpitime | Path:
   %WinDir%\System32\drivers\acpitime.sys | Group: Extended Base" for
   Windows 11 21H2–26H2.

What is **not** proven (UNKNOWN, evidence-only rule):

- No fetched source shows an `NTARM64` acpitime INF Models section
  binding plain `*ACPI000E` (the quoted Models text is NTamd64).
- No source shows `acpitime.sys` accepting Qualcomm PRTC's method
  subset (`_GCP` caps `0x04`, `_GRT`, `_SRT` only — PRTC2 §1; stock
  SDM8380 PRTC additionally has `_GWS`/`_CWS`/`_STP`/`_TIP`/`_TIV`
  per DeepWiki snippet) on SM7150 or any Snapdragon phone SoC.
- `acpitime.sys` is the **wake-alarm** driver, not the `PNP0B00`
  CMOS RTC class driver; whether it feeds Windows wall-clock time
  on this platform is unproven. A71 wall-clock source remains
  **UNKNOWN** (RTCUEFI: EFI dummy Null lib; survival into Windows
  unproven).

Fallback verdict: **INBOX-FALLBACK-PROVEN at binding level**
(generic `*ACPI000E` → inbox `acpitime.sys`, ARM64 binary +
ARM64 DEV_000E extension in the wild); **SM7150/PRTC runtime and
wall-clock use UNKNOWN**. No vendor/SM7150 driver needs staging for
the bind to be attempted by Windows PnP; if `acpitime` rejects the
PRTC subset at runtime, alarm/time stay dead exactly as in
PMICRTC/PRTC2 (alarm additionally dead at DSL+config level:
`RtcAlarmSupport`=0, `_SRT` zeroes `ACT1`/`ACW1`).

## 5. Boot impact (evidence-based)

**Absent RTC vendor driver does not block boot; impact is
clock/alarm only.** Evidence:

- Microsoft Learn (fetched): on hardware-reduced/SoC platforms
  "Windows does not require hardware platforms to implement ... Real
  Time Clock (RTC) wake alarm" among ACPI fixed-hardware features.
- batcmd (fetched): if `acpitime` fails to start, "Windows 11
  startup proceeds, but a message box is displayed" — non-fatal.
  The service is Manual-start, not boot-start.
- Repo residue (PRTC2 §4 / PMICRTC §4): boot-critical was UNKNOWN
  from repo evidence alone (no device test; sister-parity LOW
  assertion only). Web evidence above upgrades the *generic* claim
  (alarm driver absence/failure is non-boot-blocking by Microsoft's
  own docs) but A71-specific runtime remains untested — no boot
  claim beyond "not boot-blocking per MS SoC requirements" is made.
- Consequence if fallback fails at runtime on SM7150: no wake
  alarm and no proven wall-clock source (Windows Time network sync
  only — RTCFLASH/PRTC2 LOW assertion, unchanged).

## 6. Harness / seed / cleanup

`scripts/test-rtcwin1.py` (stdlib, `nice -n 10`): asserts audit
verdict/count tokens (regex-guarded: verdict, all counts in
Verdicts, HID tokens, quoted URLs/INF lines, GUID
`B336F62D-4135-4A55-AE4E-4971BBF0885D`) and live re-scans every
`*.inf` under the project (excl. `.git/`, `tmp/`, UTF-16 tolerant,
case-insensitive): scanned count must equal INF_SCANNED_COUNT 112
and `ACPI000E` hit files must equal ACPI000E_INF_HIT_COUNT 0.

- Normal: PASS rc0 (`logs/phase-rtcwin1-harness.log`).
- Seed `--seed`: audit copy in `tmp/phase-rtcwin1/seed-audit.md`
  with `ACPI000E_INF_HIT_COUNT 0` flipped to `…999`: FAIL rc1
  expected (`logs/phase-rtcwin1-seed.log`); seed copy and scratch
  dir self-clean.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-rtcwin1-harness-postclean.log`), seed FAIL rc1
  (`logs/phase-rtcwin1-seed-postclean.log`), scratch absent verified
  (`logs/phase-rtcwin1-final-check.log`).

Deliverables only: this audit, `scripts/test-rtcwin1.py`,
`logs/phase-rtcwin1-*.log`. No `vendor/` file modified.
