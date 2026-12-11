# WEB730 audit — other SM7150 / Snapdragon 730 Windows-11-ARM boot status (web sweep)

Lane WEB730. Caps respected: websearch + webfetch of project READMEs only
(4 fetches); no emulation/QEMU, no builds, no binary/image downloads,
no git ops. Scratch only `tmp/phase-web730/` (harness seed, removed and
verified absent at lane end). Harness `scripts/test-web730.py`;
logs `logs/phase-web730-*.log`.

## Verdicts (answers first)

| # | Question | Verdict |
|---|---|---|
| 1 | Any NEW actionable lead for A71 hang (DXE Heap/GCD/memmap)? | **NO** — verdict token `WEB730-VERDICT-NO-NEW-LEAD` |
| 2 | Any web Windows-boot claim for Galaxy A71 (SM7150-AA)? | **NO** hit in queries 1–4 |
| 3 | surya Windows-✅ sibling corroborated on web? | YES, already local baseline: Aloha SM7150 target list + PR #445 merged (see §3) |
| 4 | Other SM7150 Windows-✅ devices found? | No new device beyond surya/qrd7150 target rows (generic claim, see §3 caveat) |

## 1. Local baseline (read, not re-derived)

Given baseline for this lane: surya Poco X3 NFC SM7150-AC Windows-✅
sister recorded; A71 SM7150-AA no drop-in boot (local record).

Local files checked (bounded `surya` grep over top-level `*.md`, plus
SURYA audits):

- `acpi/SURYACLONE-AUDIT.md` — exists; surya WoA pack clone/RTC only,
  no boot-status change.
- `acpi/RTCSURYA-AUDIT.md:34-38` quoting `RESEARCH.md:52-55`:
  "- **surya** (Poco X3 NFC, SM7125): Active, Windows Boot ✅."
  (Note: local `RESEARCH.md` labels surya SM7125; §3 web evidence
  labels surya SM7150-AC. Discrepancy recorded in §4, not resolved
  beyond the quotes.)
- `RESEARCH.md:59-61`: phoenix (Poco X2, SM7150): Windows Boot ❌.
- `RESEARCH.md:85-87`: edk2-porting issue #430 SM7150/Galaxy A71 WoA
  "is an unimplemented request. No Windows boot claim for SM7150-A71
  was found anywhere in this pass."

## 2. Query log (verbatim queries; hits title / URL / snippet)

### Q1 `Snapdragon 730 Windows 11 ARM boot Poco X3`

- "Windows 11 for Arm can run natively on specific Android smartphones — the test device heats up very fast, and battery life substantially decreases | Tom's Hardware" — https://www.tomshardware.com/software/windows/windows-11-for-arm-can-run-natively-on-specific-android-smartphones-the-test-device-heats-up-very-fast-and-battery-life-substantially-decreases — "running on his personal Xiaomi Poco X3 smartphone… even has a functioning UEFI" (body later clarifies X3 Pro / Snapdragon 860).
- "Finally, a New Windows Phone: Windows 11 on Arm Successfully Installed on Android | Extremetech" — https://www.extremetech.com/mobile/finally-a-new-windows-phone-windows-11-on-arm-successfully-installed-on — "has reported successfully installing Windows 11 on Arm on his Xiaomi Poco X3" / "The Xiaomi Poco X3 Pro, with its Snapdragon 860, makes it work."
- "Xiaomi POCO X3 NFC (xiaomi-surya) - Nura Wiki" — https://wiki.nura.eco/wiki/Xiaomi_POCO_X3_NFC_(xiaomi-surya) — "|Chipset |Qualcomm Snapdragon 732G (SM7150-AC)|" (exact suffix evidence for surya; Linux/U-Boot page, no Windows claim).
- "Renegade Project turns your Arm-powered smartphone into a Windows 11 PC - TechSpot" — https://www.techspot.com/news/105878-renegade-project-turns-arm-powered-smartphone-windows-11.html — Renegade UEFI on Snapdragon; install on "Xiaomi POCO X3 Pro" (vayu, not surya).

Device-confusion warning: most Q1 "Poco X3 Windows 11" hits are
Poco X3 **Pro** (vayu, Snapdragon 860), not surya/Poco X3 NFC.

### Q2 `SM7150 Windows ARM UEFI boot`

- "Add SM7150 support and POCO X3 support by remtrik · Pull Request #445 · Project-Aloha/mu_aloha_platforms · GitHub" — https://github.com/Project-Aloha/mu_aloha_platforms/pull/445 — "State: merged"; commits "Silicon: Add Sm7150 support 7d00ac5 moorea: surya: add xiaomi poco x3 1e07ac1"; "@sunflower2333 … remtrik was porting drivers & uefi for 7150 for a long time and it has some drivers functional in windows."
- "GitHub - qaz6750/edk2-sm7150: EDK2 UEFI firmware for Qualcomm platforms 730 platforms · GitHub" — https://github.com/qaz6750/edk2-sm7150 — "EDK2 for SM7150. Based on zhuowei's commits for Pixel3XL" (README fetched, §3).
- "GitHub - hiratazx-playground/mu-silicium-davinci-sm7150: Forked from Project Mu-Silicium for Xiaomi Mi 9T/Redmi K20 · GitHub" — https://github.com/hiratazx-playground/mu-silicium-davinci-sm7150 — "Forked from Project Mu-Silicium for Xiaomi Mi 9T/Redmi K20" (README fetched, §3).
- "A new product（sm7150） · Issue #426 · edk2-porting/edk2-msm · GitHub" — https://github.com/edk2-porting/edk2-msm/issues/426 — "I make a UEFI for a new product， Android11，sm7150. It failed to boot windows pe." / "Try disable SimpleInit" / device "EEBBK S6 … soc is sm7150"; a commenter: "I want to port this on the SM-A715F but i dont know how." (search snippet only, not fetched).
- "Qualcomm SM7150 (qcom-sm7150) - Nura Wiki" — https://wiki.nura.eco/wiki/Qualcomm_SM7150_(qcom-sm7150) — "|Name |Snapdragon 730 730G 732G|" (generic Linux/U-Boot, no Windows).

### Q3 `Galaxy A71 Snapdragon 730 Windows 11 ARM`

No Windows/UEFI-boot project hit. Top hits were spec/review pages only:

- "Samsung Galaxy A71 - Full phone specifications" — https://www.gsmarena.com/samsung_galaxy_a71-9995.php — "|[Chipset](https://gsmarena.com/glossary.php3?term=chipset) |Qualcomm SDM730 Snapdragon 730 (8 nm) - Global Qualcomm SDM730 Snapdragon 730G (8 nm) - Philippines|" (no AA/AC suffix, no Windows).
- "Samsung Galaxy A71 Smartphone Review: An XXL display and quad cameras" — https://www.notebookcheck.net/Samsung-Galaxy-A71-Smartphone-Review-An-XXL-display-and-quad-cameras.454023.0.html — Snapdragon 730 review, no Windows boot claim.

### Q4 `github projects surya windows uefi status`

No new surya/SM7150 repo beyond Q2 hits. Top hits were off-SoC projects, e.g.:

- "GitHub - slwyts/Project-SunUEFI … SM8750 … （WoA暂未实现）" — https://github.com/slwyts/Project-SunUEFI — Piano tablet, Windows/WinPE ❌ target. Not SM7150.
- "GitHub - WOA-Project/mu_andromeda_platforms: Project Mu UEFI Firmware for Surface Duo Devices · GitHub" — https://github.com/WOA-Project/mu_andromeda_platforms — Surface Duo only. Not SM7150.
- "GitHub - devdoingsomethingidkfr/exynos990-windows · GitHub" — https://github.com/devdoingsomethingidkfr/exynos990-windows — Exynos 990 Galaxy S20 FE, "Mu-Silicium lists r8s … Inactive". Not SM7150 (snippet only, not fetched).

## 3. Per-project table (fetched READMEs: 4 fetches, cap respected)

Fetches used: Project-Silicium/Mu-Silicium, Project-Aloha/mu_aloha_platforms,
qaz6750/edk2-sm7150, hiratazx-playground/mu-silicium-davinci-sm7150.
Mu-Silicium `Status.md` was **not** fetched (fetch cap); surya ✅ row for
Mu-Silicium rests on local `RESEARCH.md:52-55` + Aloha evidence below.

| Project (URL) | Device / SoC exact | Windows-✅ claim evidence (quote) | UEFI base | Memmap relevance to A71 hang (DXE Heap/GCD) | NEW lead for A71 hang? |
|---|---|---|---|---|---|
| Project-Silicium/Mu-Silicium — https://github.com/Project-Silicium/Mu-Silicium | surya per local Status.md record (web README names no device); SoC suffix absent in fetched README | README only generic: "This Project focuses on Making ARM-Based Devices Boot Operating Systems like Windows or Linux using Custom UEFI Firmware." No per-device ✅ in fetched text | Mu: "[Microsoft](https://github.com/microsoft/) for their [Project Mu](https://microsoft.github.io/mu/) which Powers this Project" + WOA-Project mu_andromeda_platforms base | Absent: no "DXE Heap", no "GCD", no memmap/memory-map text in fetched README | **No** — already local baseline |
| Project-Aloha/mu_aloha_platforms — https://github.com/Project-Aloha/mu_aloha_platforms | SM7150 section: "Xiaomi POCO X3 \| xiaomi-surya", "Qualcomm Technologies, Inc. QRD 7150 \| qcom-qrd7150"; suffix AA/AC/AB/G absent in README (surya = SM7150-AC per Nura Q1 hit) | Generic: "Currently it is able to boot Windows 10 ARM64 as well as Windows 11 ARM64." SM7150 table ✅ is under column "DSDT Support" (surya ✅, qrd7150 ✅, eebbk-h130 ❌) — not a per-device Windows Boot ✅ column. PR #445 (search snippet): "has some drivers functional in windows" | "Port of mu_andromeda_platforms for other qualcomm based devices" (Mu lineage, not Mu-Silicium) | Absent: no "DXE Heap", no "GCD", no memmap text in fetched README or PR snippet | **No** for Heap/GCD hang. PR snippet PEP note ("It's for kona architecture, but we're using it on hana architecture") is the only new-adjacent detail; not a memmap fix |
| qaz6750/edk2-sm7150 — https://github.com/qaz6750/edk2-sm7150 | SM7150 generic; no device named in README; suffix absent | Absent: no Windows claim in fetched README. Only: "EDK2 for SM7150." | "Based on zhuowei's commits for Pixel3XL - https://github.com/Pixel3Dev/edk2-pixel3" (edk2-msm/Renegade lineage). Warning verbatim: "**DO NOT EVER TRY TO PORT IT TO *SONY* and *GOOGLE* DEVICES**" "**YOUR UFS WILL BE WIPED CLEAN!!!**" | Absent: no "DXE Heap", no "GCD", no memmap text in fetched README | **No** — different UEFI lineage, no Windows claim |
| hiratazx-playground/mu-silicium-davinci-sm7150 — https://github.com/hiratazx-playground/mu-silicium-davinci-sm7150 | Xiaomi Mi 9T/Redmi K20 (davinci); SM7150 implied by branch/repo name, suffix absent in fetched README | Absent per-device: README repeats generic Mu-Silicium text "Making ARM-Based Devices Boot Operating Systems like Windows or Linux"; Status.md exists in repo listing but was not fetched (cap) | "Forked from Project Mu-Silicium for Xiaomi Mi 9T/Redmi K20" (Mu-Silicium fork) | Absent: no "DXE Heap", no "GCD", no memmap text in fetched README | **No** — no status/memmap evidence fetched |
| edk2-porting/edk2-msm issue #426 (snippet only) — https://github.com/edk2-porting/edk2-msm/issues/426 | EEBBK S6, "its soc is sm7150"; suffix absent. Not A71 | Negative: "It failed to boot windows pe." Advice: "Try disable SimpleInit" | edk2-msm (Renegade lineage) | Absent: no Heap/GCD/memmap quote in snippet | **No** — edk2-msm SimpleInit toggle does not transfer to Mu-based A71 hang as stated |
| Nura Wiki surya (snippet only) — https://wiki.nura.eco/wiki/Xiaomi_POCO_X3_NFC_(xiaomi-surya) | Poco X3 NFC, "|Chipset \|Qualcomm Snapdragon 732G (SM7150-AC)\|" | Absent: "FOSS bootloader \|partial\|", U-Boot/Linux page | U-Boot (not Mu) | Absent: no Heap/GCD/memmap quote | **No** — only corroborates surya SM7150-AC suffix vs A71 SM7150-AA baseline |

## 4. Delta vs local baseline

- surya ✅: corroborated, unchanged. Aloha merged PR #445
  (`mu_aloha_platforms/pull/445`) + SM7150 target row `xiaomi-surya`
  match the recorded sister. No upgrade/downgrade evidence.
- surya SoC label: local `RESEARCH.md:52` says SM7125; web evidence
  (Nura SM7150-AC quote; Aloha places surya under the SM7150 heading,
  separate from its SM7125 section) matches the lane baseline
  SM7150-AC. Delta = local label conflict flagged, web side consistent
  with baseline. A71 remains SM7150-AA per baseline; no web source
  gave an A71 suffix.
- A71 Windows boot: still no claim found (Q3 spec pages only).
  Baseline "no drop-in boot" unchanged.
- Poco X3 Pro (vayu, Snapdragon 860) Windows 11 hits in Q1 are a
  different device/SoC — explicitly not surya/SM7150 evidence.
- Memmap/DXE Heap/GCD: absent in every fetched README. Nothing here
  explains or fixes the A71 hang.

## 5. Harness

`scripts/test-web730.py` (stdlib): asserts audit contains each of the
4 query strings verbatim, verdict token `WEB730-VERDICT-NO-NEW-LEAD`,
project URLs, `SM7150-AC`, and `DXE Heap`/`GCD` absence statements.
Seed: copy of this audit under `tmp/phase-web730/seed/` with first
verdict token flipped to `WEB730-VERDICT-NO-NEW-LEAK` must FAIL the
verdict-token count (normal run asserts this discriminator;
`--seed-only` exits 1, expected). Scratch self-removed; verified
absent post-cleanup. Logs: `logs/phase-web730-harness.log`,
`logs/phase-web730-seed.log`,
`logs/phase-web730-harness-postcleanup.log`,
`logs/phase-web730-seed-postcleanup.log`.
