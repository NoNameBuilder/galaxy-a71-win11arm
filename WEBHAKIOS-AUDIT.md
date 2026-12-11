# WEBHAKIOS-AUDIT — upstream hakios a71 issues/commits web sweep (host-only)

Scope: web sweep only. No emulation/QEMU, no builds, no binary downloads,
no git ops. Websearch + webfetch of GitHub pages only
(`NoNameBuilder/hakios` + related Mu-Silicium repos as found).
Scratch only `tmp/phase-webhakios/` (seed copy, deleted at end).
Logs `logs/phase-webhakios-*.log`. Sweep date: 2026-12-12.
Absence below means absent-in-fetched-pages only, not global nonexistence.

## 0. Local baseline (bounded grep)

`7f8ded7` tokens — top-level `*.md` 6 hits in 4 files; `acpi/` 0 hits:

| File:line | Hit (verbatim token context) |
|---|---|
| `HAKIOSDIFF-AUDIT.md:15` | `Recorded commit in project records: 7f8ded7158576897706146550454d9d08b5d2837` |
| `HAKIOSDIFF-AUDIT.md:18` | `recorded commit, so clone HEAD = 7f8ded7158576897706146550454d9d08b5d2837` |
| `PRISTINEBUILD-AUDIT.md:24` | `git fetch --depth 1 origin 7f8ded7158576897706146550454d9d08b5d2837` + checkout |
| `PRISTINEBUILD-AUDIT.md:25` | `7f8ded7158576897706146550454d9d08b5d2837 ("a71: ramdisk builder optionally carries DARWIN_JOBS + xpc plists")` |
| `RESEARCH.md:10` | `NoNameBuilder/hakios \| 7f8ded7158576897706146550454d9d08b5d2837 \| 2026-12-10 \| branch devices; a71/ Darwin/XNU port + a71Pkg Mu-Silicium platform` |
| `SECLOG-AUDIT.md:17` | `7f8ded7158576897706146550454d9d08b5d2837 (per HAKIOSDIFF-AUDIT.md:15;` |

FD10 hang summary (1 line, `acpi/HANGSYNTH5-AUDIT.md` §2 residuals):
`LIVE-RESIDUALS-V5: 4` ranked unmodelled photo text > EL3 CNTVCR freeze >
corruption > joint memmap; DT-10 (same Length text/location as FD10) routes
to the memmap-revert sequence, DT-04 lists `Failed to Locate "DXE Heap"…` as
an SEC leaf. Hunt phrase supplied for §4 H4: post-DXE-Heap assert.

## 1. Query log (verbatim queries)

- Q1: "NoNameBuilder hakios a71"
- Q2: "Mu Silicium a71 Galaxy A71 Windows ARM"
- Q3: "hakios DxeCore GCD heap a71"
- Q4 (variant, Q3-family/commits hunt): "\"NoNameBuilder/hakios\" galaxy-a71 commits devices"

## 2. Fetched pages (4, cap ≤4)

| ID | Title | URL | Date shown | Quote |
|---|---|---|---|---|
| F1 | `NoNameBuilder/hakios` repo (default branch `devices`) | https://github.com/NoNameBuilder/hakios | none shown for latest commit in fetch | About: `Apple XNU/Darwin 26-27 on Qualcomm phones (Galaxy A71 SM-A715F): loader, UEFI port, drivers, APFS. No Apple firmware included.`; `3,004 Commits`; README: `Apple's XNU kernel (xnu-12377.121.6, the kernel of Darwin 26 and 27) with what it takes to start Darwin on Qualcomm phones` |
| F2 | Issues · NoNameBuilder/hakios | https://github.com/NoNameBuilder/hakios/issues | none shown | `Open (0)`; `No results matched your search` |
| F3 | Comparing `7f8ded7...HEAD` · NoNameBuilder/hakios | https://github.com/NoNameBuilder/hakios/compare/7f8ded7158576897706146550454d9d08b5d2837...HEAD | none shown | Permalink `NoNameBuilder:7f8ded7...NoNameBuilder:e16149a`; `Commits 98`; `Files changed 171`; `1 contributor`; commit list rendered only as `Loading` |
| F4 | `Status.md` · Project-Silicium/Mu-Silicium | https://github.com/Project-Silicium/Mu-Silicium/blob/main/Status.md | none shown | `5941 lines (4719 loc) · 232 KB`; blob body not rendered in fetch (no A71 section quote obtainable from fetched rendering) |

## 3. Search hits (title / URL / date-if-shown / quote)

### Q1 "NoNameBuilder hakios a71"

| Title | URL | Date | Quote |
|---|---|---|---|
| The Galaxy S25 (SM-S931B) port … docs/s25.md | https://raw.githubusercontent.com/NoNameBuilder/OneiOS/main/docs/s25.md | 2026-11-21 (in text) | `hakios-arm64e-dada boots XNU on bare metal on the Xiaomi 15` |
| GitHub - NoNameBuilder/OneiOS | https://github.com/NoNameBuilder/OneiOS | none | `iOS 27 next to One UI on a rooted Samsung Galaxy S25 (SM-S931B, SM8750)` |
| What is HackiOS? Run iOS on Android | https://hackios.net/en | updated 2026-11; checked 2026-11-05 | `The officially supported phone is the POCO X5 Pro 5G (redwood)`; `main repository oosexgang/hakios-xnu-kernel` |
| architecture.md · oosexgang/hakios-xnu-kernel | https://github.com/oosexgang/hakios-xnu-kernel/blob/main/docs/concepts/architecture.md | none | `a UEFI application that loads the kernel, the kernel (Apple's XNU with this port)` |
| HakiOS - Booting a real iOS on an Android smartphone - Korben | https://korben.info/en/hakios-boot-real-ios-android-smartphone.html | 2026-12-03 | `project's GitHub repository doesn't contain any Apple firmware` (oosexgang tree) |
| repositories.md · Scion-Project/scion-kernel | https://github.com/Scion-Project/scion-kernel/blob/main/docs/porting/repositories.md | none | `uefi/ HakiOS's UEFI (Mu-Silicium with HakiOS's changes)` |
| architecture.md · Scion-Project/scion-kernel | https://github.com/Scion-Project/scion-kernel/blob/main/docs/concepts/architecture.md | none | `configs/common_defconfig (common)` … XNU config chain (no a71 ask) |
| What is HackiOS? (zh) | https://hackios.net/ | 2026-11 update | `officially supported: POCO X5 Pro 5G and QEMU` (status-file check date 2026-11-05) |
| GitHub - kiwiiiii-eth/hakios-fajita | https://github.com/kiwiiiii-eth/hakios-fajita | created 2026-11-13 | `Darwin (XNU) + iOS 16.5 user space on the OnePlus 6T (SDM845)` |
| HakiOS: the Darwin kernel on Android phones | https://hackios-web.vercel.app/en | none | `Apple's open-source Darwin kernel on Android phones with a Qualcomm chip` |

Disambiguation: Q1 hits centre on `oosexgang/hakios-xnu-kernel` (POCO X5 Pro
5G), not `NoNameBuilder/hakios` (Galaxy A71 SM-A715F, F1). No Q1 hit snippet
named `NoNameBuilder/hakios` directly.

### Q2 "Mu Silicium a71 Galaxy A71 Windows ARM"

| Title | URL | Date | Quote |
|---|---|---|---|
| Status.md · Project-Silicium/Mu-Silicium | https://github.com/Project-Silicium/Mu-Silicium/blob/main/Status.md | none | (snippet rows for other devices, e.g. `Only Windows Builds 26090 or higher Work.` — no A71/A715 snippet) |
| GitHub - Project-Silicium/Mu-Silicium | https://github.com/Project-Silicium/Mu-Silicium | created 2022-12-24; commits 4,994 | `Making ARM-Based Devices Boot Operating Systems like Windows or Linux using Custom UEFI Firmware.` |
| raw Status.md | https://raw.githubusercontent.com/Project-Silicium/Mu-Silicium/main/Status.md | none | `Only Windows PE boots.` (other-device row) |
| raw Status.md (refs/heads) | https://raw.githubusercontent.com/Project-Silicium/Mu-Silicium/refs/heads/main/Status.md | none | `Needs Windows Drivers.` (other-device row) |
| GitHub - devdoingsomethingidkfr/exynos990-windows | https://github.com/devdoingsomethingidkfr/exynos990-windows | status 28 Nov 2026 (in text) | `Windows 11 boots to the desktop from the phone's UFS` (Galaxy S20 FE r8s, not A71) |
| GitHub - Project-Aloha/mu_aloha_platforms | https://github.com/Project-Aloha/mu_aloha_platforms | none | `able to boot Windows 10 ARM64 as well as Windows 11 ARM64` |
| Status.md · exynos850-mainline/Mu-Silicium | https://github.com/exynos850-mainline/Mu-Silicium/blob/main/Status.md | none | `| Windows Boot | ✅ |` (other-device row) |
| Project Silicium - UEFI on Mobile Devices | https://creepreee.github.io/project-silicium/ | none | `Running Windows 10/11 ARM and Linux on smartphones and tablets` |
| Releases · Project-Silicium/Mu-Silicium | https://github.com/Project-Silicium/Mu-Silicium/releases | v4.1 01 Nov (in text) | `Fixed KEP Crashes` (no A71 ask) |
| NOTICE · ntdevlabs/exynos9810-woa | https://github.com/ntdevlabs/exynos9810-woa/blob/main/NOTICE | none | `Windows boot: the CNTFRQ_EL0 workaround Windows needs to boot on this SoC` (Exynos 9810, not A71) |

### Q3 "hakios DxeCore GCD heap a71"

| Title | URL | Date | Quote |
|---|---|---|---|
| Heap Management in EDKII | https://edk2-docs.gitbook.io/a-tour-beyond-bios-mitigate-buffer-overflow-in-ue/additional_overflow_detection/heap_management_in_edkii | none | `The DxeCore needs to find one region to serve as the initial memory in CoreInitializeMemoryServices()` |
| Heap Management in EDK II (GitBook) | https://tianocore-docs.github.io/ATBB-Mitigate_Buffer_Overflow_in_UEFI/draft/additional_overflow_detection/heap_management_in_edkii.html | none | `the DxeCore maintains the heap usage` |
| DxeMain.h · tianocore/edk2 | https://github.com/tianocore/edk2/blob/master/MdeModulePkg/Core/Dxe/DxeMain.h | none | `CoreInitializeGcdServices` … `priming the GCD map and the memory map` |
| DxeMain.h · VirtualBox/virtualbox | https://github.com/VirtualBox/virtualbox/blob/main/src/VBox/Devices/EFI/Firmware/MdeModulePkg/Core/Dxe/DxeMain.h | none | `CoreInitializeMemoryServices` (generic EDK2 header) |
| Enable ASLR for UEFI in EDK II | https://edk2-docs.gitbook.io/a-tour-beyond-bios-mitigate-buffer-overflow-in-ue/address_space_layout_randomization/enable_aslr_for_uefi_in_edkii | none | `The heap for DxeCore is reported by PEI and discovered by DxeCore in … Gcd.c` |
| DxeMain.c · tianocore/edk | https://github.com/tianocore/edk/blob/master/Foundation/Core/Dxe/DxeMain/DxeMain.c | none | `Status = CoreInitializeGcdServices (&HobStart, MemoryBaseAddress, MemoryLength);` |
| DeepWiki: MdeModulePkg Core Services | https://deepwiki.com/tianocore/edk2/3.2-mdemodulepkg:-core-services-and-implementations | published 2026-12-03 | `GCD services manage memory and I/O regions accessible to the CPU` |
| DxeMain.inf · tianocore/edk2 | https://github.com/tianocore/edk2/blob/master/MdeModulePkg/Core/Dxe/DxeMain.inf?plain=1 | none | `ENTRY_POINT = DxeMain` |
| PR #5919 DxeCore Use-After-Free guard · tianocore/edk2 | https://github.com/tianocore/edk2/pull/5919 | created 2024-07-16 | `This change adds a null pointer check` (generic upstream, QEMU-tested) |
| DxeLoad.c · tianocore/edk2 OvmfPkg | https://github.com/tianocore/edk2/blob/master/OvmfPkg/Library/PeilessStartupLib/DxeLoad.c?plain=1 | none | `HandOffToDxeCore` (generic) |

No Q3 hit was hakios/a71-specific; all hits are generic tianocore/EDK2.

### Q4 "\"NoNameBuilder/hakios\" galaxy-a71 commits devices"

| Title | URL | Date | Quote |
|---|---|---|---|
| GitHub - NoNameBuilder/OneiOS | https://github.com/NoNameBuilder/OneiOS | created 2026-11-22 | `Galaxy A-series run in forks; portable work lands here.` |
| forks.md · akshaynexus/OneiOS | https://github.com/akshaynexus/OneiOS/blob/main/docs/forks.md | 2026-12-02 (in text) | `Devices and forks (2026-12-02)` (OneiOS forks, no hakios-A71 commit list) |
| GitHub - NoNameBuilder/recovery_device_samsung_a24 | https://github.com/NoNameBuilder/recovery_device_samsung_a24 | created 2024-06-30 | `Recovery Device Tree for Samsung Galaxy A24 4G (a24)` (not A71/hakios) |
| 8 custom ROMs for Samsung Galaxy A71 (a71) | https://customdroid.info/device/samsung-galaxy-a71 | checked 2026-12-07 | `also sold as Galaxy A71 · SM-A715F` (Android ROMs, not hakios) |
| forks.md @661b574 · akshaynexus/OneiOS | https://github.com/akshaynexus/OneiOS/blob/661b5746690bb4a0aba6a290deb7f9e8f87e0e10/docs/forks.md | 2026-11-27 (in text) | `status as of 2026-11-27` |
| Commits · oosexgang/hakios-xnu-kernel | https://github.com/oosexgang/hakios-xnu-kernel/commits/main?after=c84b4634277a70beac71921029b1fb6afc2530af+40 | Oct 24 / Oct 20, 2026 (in text) | modem/README commit titles (different hakios tree) |
| GitHub - LineageOS/android_device_samsung_a71 | https://github.com/LineageOS/android_device_samsung_a71 | published 2024-08-07 | `Samsung Galaxy A71 4G Device Tree` |
| GitHub - a71-devs/android_device_samsung_a71 | https://github.com/a71-devs/android_device_samsung_a71 | published 2024-10-28 | `Samsung Galaxy A71 4G Device Tree` |
| GitHub - geekmaster21/android_device_samsung_a71-1 | https://github.com/geekmaster21/android_device_samsung_a71-1 | none | `For building TWRP for Samsung Galaxy A71 (Snapdragon) only` |
| forks.md raw · NoNameBuilder/OneiOS | https://raw.githubusercontent.com/NoNameBuilder/OneiOS/main/docs/forks.md | 2026-11-23 (in text) | `Devices and forks (2026-11-23)` |

No Q4 hit gave post-`7f8ded7` `NoNameBuilder/hakios` commit titles.

## 4. Verdict per hunt-item

Scope rule (every verdict): absent = ABSENT-IN-FETCHED-PAGES (F1–F4 plus
search snippets in §3 only). Never a global claim.

- H1 post-`7f8ded7` a71 commits —
  `VERDICT-H1: FOUND-COUNT-98 TITLES-ABSENT-IN-FETCHED-PAGE`.
  Quote (F3): `Commits 98`, `Files changed 171`, permalink head `e16149a`.
  New lead token: count/head only (`98` commits, head `e16149a`); individual
  titles rendered `Loading`, so title-level/a71-vs-other split is
  ABSENT-IN-FETCHED-PAGES. Next lane (out of scope here): fetch commit list
  for `7f8ded7...e16149a` when a ≤4-page budget allows.
- H2 DxeCore/GCD/MemoryMap fixes —
  `VERDICT-H2: ABSENT-IN-FETCHED-PAGES`.
  Quote basis: Q3 hits are generic EDK2 only (e.g. `CoreInitializeMemoryServices()`
  priming GCD/memory map, tianocore/edk2); F1–F4 renderings show no
  DxeCore/GCD/MemoryMap fix title. Scoped absence only.
- H3 Windows (vs Darwin/XNU) support status —
  `VERDICT-H3: FOUND-DARWIN-XNU-HAKIOS ABSENT-A71-WINDOWS-IN-FETCHED-PAGES`.
  Quotes: F1 About `Apple XNU/Darwin 26-27 on Qualcomm phones (Galaxy A71
  SM-A715F)`; Mu-Silicium general scope (Q2):
  `Making ARM-Based Devices Boot Operating Systems like Windows or Linux
  using Custom UEFI Firmware.` A71-specific Windows status: no quote in
  F1–F4 renderings or Q2 snippets (F4 body unrendered) —
  ABSENT-IN-FETCHED-PAGES.
- H4 known-issue thread matching our hang (post-DXE-Heap assert) —
  `VERDICT-H4: ABSENT-IN-FETCHED-PAGES`.
  Quote (F2): `Open (0)`, `No results matched your search`. No matching
  thread in the fetched issues list; scoped absence only, per scope rule.

New lead?, one line: YES-COUNT-ONLY — upstream `devices` advanced 98 commits
past `7f8ded7` to `e16149a` (F3); no DxeCore/GCD/Windows-A71/issue lead found
in fetched pages (`VERDICT-H2`/`H3`/`H4` above).

## 5. Harness / seed / logs

- `scripts/test-webhakios.py` (stdlib only): asserts each §1 query verbatim
  in this audit, the §4 verdict tokens (`VERDICT-H1`..`VERDICT-H4`), fetched
  URLs F1–F4, baseline sha + `acpi/` 0-hits token, FD10 residual tokens,
  and the scoped-absence rule sentence.
- Seed `--seed`: copies this audit to `tmp/phase-webhakios/`, flips first
  verdict token `FOUND-COUNT-98` → `ABSENT-IN-FETCHED-PAGES`, seeded verify
  must FAIL rc1; production audit untouched.
- Cleanup: `tmp/phase-webhakios/` removed and verified absent; harness
  re-run PASS post-cleanup. Logs: `logs/phase-webhakios-*.log`.
