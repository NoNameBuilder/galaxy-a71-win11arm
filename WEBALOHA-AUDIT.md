# WEBALOHA audit — Aloha PR#445 (surya/qrd7150) deep fetch

Lane WEBALOHA. Caps respected: webfetch only (5 fetches, no websearch
needed — see locate log), no emulation/QEMU, no builds, no git clone,
no binary downloads (fetched pages + one raw `.c` text page only).
Scratch only `tmp/phase-webaloha/` (harness seed, self-removed by
harness and verified absent at lane end). Harness
`scripts/test-webaloha.py`; logs `logs/phase-webaloha-*.log`.
Deliverables only: this audit, `scripts/test-webaloha.py`,
`logs/phase-webaloha-*.log`.

## Verdict (answer first)

**NO-NEW-LEAD** — token `WEBALOHA-VERDICT-NO-NEW-LEAD`.

1-line reason: fetched Aloha memmap matches only the already-local A71
pristine `DXE Heap` name+size; base, resource type, descriptor count
and all carve names differ or are absent, so no A71-transferable
Heap/GCD fix is present in the fetched pages.

## 1. Locate log (no websearch needed)

- `WEB730-AUDIT.md:52` already gives the full PR URL:
  "Add SM7150 support and POCO X3 support by remtrik · Pull Request #445 · Project-Aloha/mu_aloha_platforms · GitHub" — https://github.com/Project-Aloha/mu_aloha_platforms/pull/445
  (`WEB730-AUDIT.md:83-84`: Aloha README fetched there had no
  "DXE Heap", no "GCD", no memmap text — README-scoped absence only.)
- Because the full URL was present, `websearch` was not used.
- Fetches used (cap 5/5):
  1. `https://github.com/Project-Aloha/mu_aloha_platforms/pull/445` (PR page)
  2. `https://github.com/Project-Aloha/mu_aloha_platforms/pull/445/files` (files page; lazy-loaded, truncated in fetch)
  3. `https://github.com/Project-Aloha/mu_aloha_platforms/pull/445/commits/7d00ac52f77d2a7b504c88d92f339279895685a6` (silicon commit; full file tree)
  4. `https://github.com/Project-Aloha/mu_aloha_platforms/pull/445/commits/1e07ac127e38c9ed64bf02dcf04e7e6d14abe688` (moorea commit; full file tree)
  5. Raw text: `https://raw.githubusercontent.com/Project-Aloha/mu_aloha_platforms/1e07ac127e38c9ed64bf02dcf04e7e6d14abe688/Platforms/MooreaPkg/Device/xiaomi-surya/Library/PlatformMemoryMapLib/PlatformMemoryMapLib.c`

## 2. PR page quotes (verbatim, fetch 1)

URL: https://github.com/Project-Aloha/mu_aloha_platforms/pull/445

- Title/state: "# Add SM7150 support and POCO X3 support \- \#445" and "Merged"
- "gus33000 merged 2 commits into Project-Aloha:main from remtrik:main Jan 19, 2025"
- Commit 1: "`Silicon: Add Sm7150 support`", "`7d00ac5`"
- Commit 2: "`moorea: surya: add xiaomi poco x3`", "`1e07ac1`"
- Windows-status quote (conversation): "remtrik was porting drivers & uefi for 7150 for a long time and it has some drivers functional in windows."
- PEP quote: "1. It's for kona architecture, but we're using it on hana architecture"
- Absence (scoped to fetched PR conversation page): no memory-map
  descriptor lines and no `DXE Heap`/`GCD` fix discussion in the PR
  comments fetched; descriptor evidence comes from the raw source
  page in §4.

## 3. Changed files (names only)

### Silicon commit `7d00ac5` — complete file tree (fetch 3)

- `Silicon/QC/Sm7150/QcomPkg/Include/Configuration/XblHlosHob.h`
- `Silicon/QC/Sm7150/QcomPkg/Include/Library/PlatformHobLib.h`
- `Silicon/QC/Sm7150/QcomPkg/Include/Library/PlatformHobs.h`
- `Silicon/QC/Sm7150/QcomPkg/Include/Library/RFSProtectionLib.h`
- `Silicon/QC/Sm7150/QcomPkg/Library/AcpiPlatformUpdateLib/AcpiPlatformUpdateLib.c`
- `Silicon/QC/Sm7150/QcomPkg/Library/AcpiPlatformUpdateLib/AcpiPlatformUpdateLib.inf`
- `Silicon/QC/Sm7150/QcomPkg/Library/PlatformPrePiLib/PlatformPrePiLib.inf`
- `Silicon/QC/Sm7150/QcomPkg/Library/PlatformPrePiLib/PlatformUtils.c`
- `Silicon/QC/Sm7150/QcomPkg/Library/PlatformPrePiLib/PlatformUtils.h`
- `Silicon/QC/Sm7150/QcomPkg/Library/PlatformThemeLib/PlatformThemeLib.c`
- `Silicon/QC/Sm7150/QcomPkg/Library/PlatformThemeLib/PlatformThemeLib.inf`
- `Silicon/QC/Sm7150/QcomPkg/Library/RFSProtectionLib/RFSProtectionLib.c`
- `Silicon/QC/Sm7150/QcomPkg/Library/RFSProtectionLib/RFSProtectionLib.inf`
- `Silicon/QC/Sm7150/QcomPkg/PatchedBinaries/78EF0A56-1CF0-4535-B5DA-F6FD2F405A25.depex`
- `Silicon/QC/Sm7150/QcomPkg/PatchedBinaries/78EF0A56-1CF0-4535-B5DA-F6FD2F405A25.efi`
- `Silicon/QC/Sm7150/QcomPkg/PatchedBinaries/78EF0A56-1CF0-4535-B5DA-F6FD2F405A25.inf`
- `Silicon/QC/Sm7150/QcomPkg/PatchedBinaries/HALIOMMUDxe.depex`
- `Silicon/QC/Sm7150/QcomPkg/PatchedBinaries/HALIOMMUDxe.efi`
- `Silicon/QC/Sm7150/QcomPkg/PatchedBinaries/HALIOMMUDxe.inf`
- `Silicon/QC/Sm7150/QcomPkg/PatchedBinaries/Readme.md`
- `Silicon/QC/Sm7150/QcomPkg/PlatformPei/PlatformPeiLib.c`
- `Silicon/QC/Sm7150/QcomPkg/PlatformPei/PlatformPeiLib.inf`
- `Silicon/QC/Sm7150/QcomPkg/PlatformPei/PlatformPeiLibInternal.h`
- `Silicon/QC/Sm7150/QcomPkg/QcomPkg.dec`
- `Silicon/QC/Sm7150/QcomPkg/QcomPkg.dsc.inc`
- `build_cfg/sm7150.json`

Memmap-relevant lines in this commit's diff (fetch 3, verbatim):
- `#include <Library/PlatformMemoryMapLib.h>`
- `if (!EFI_ERROR(LocateMemoryMapAreaByName("MPSS_EFS", &MPSSEFSRegion))) {`
- `if (!EFI_ERROR(LocateMemoryMapAreaByName("ADSP_EFS", &ADSPEFSRegion))) {`
- `if (!EFI_ERROR(LocateMemoryMapAreaByName("TGCM", &TGCMRegion))) {`

No `MemoryMapLib.c` / `PlatformMemoryMapLib.c` in this commit's tree.

### Moorea commit `1e07ac1` — platform-relevant files (fetch 4 file tree)

- `.github/workflows/all_platforms.yml`
- `.github/workflows/sm7150.yml`
- `.github/workflows/sm7150_poco_x3.yml`
- `Platforms/MooreaPkg/Device/xiaomi-surya/ACPI/DSDT.aml`
- `Platforms/MooreaPkg/Device/xiaomi-surya/APRIORI.inc`
- `Platforms/MooreaPkg/Device/xiaomi-surya/Binaries/APRIORI.inc`
- `Platforms/MooreaPkg/Device/xiaomi-surya/Binaries/DXE.dsc.inc`
- `Platforms/MooreaPkg/Device/xiaomi-surya/Binaries/DXE.inc`
- `Platforms/MooreaPkg/Device/xiaomi-surya/DXE.dsc.inc`
- `Platforms/MooreaPkg/Device/xiaomi-surya/DXE.inc`
- `Platforms/MooreaPkg/Device/xiaomi-surya/Defines.dsc.inc`
- `Platforms/MooreaPkg/Device/xiaomi-surya/DeviceTreeBlob/Android/android-surya.dtb`
- `Platforms/MooreaPkg/Device/xiaomi-surya/DeviceTreeBlob/Linux/linux-surya.dtb`
- `Platforms/MooreaPkg/Device/xiaomi-surya/Library/PlatformConfigurationMapLib/PlatformConfigurationMapLib.c`
- `Platforms/MooreaPkg/Device/xiaomi-surya/Library/PlatformConfigurationMapLib/PlatformConfigurationMapLib.inf`
- `Platforms/MooreaPkg/Device/xiaomi-surya/Library/PlatformMemoryMapLib/PlatformMemoryMapLib.c`
- `Platforms/MooreaPkg/Device/xiaomi-surya/Library/PlatformMemoryMapLib/PlatformMemoryMapLib.inf`
- `Platforms/MooreaPkg/Device/xiaomi-surya/PatchedBinaries/DisplayDxe.depex`
- `Platforms/MooreaPkg/Device/xiaomi-surya/PatchedBinaries/DisplayDxe.efi`
- `Platforms/MooreaPkg/Device/xiaomi-surya/PatchedBinaries/DisplayDxe.inf`
- `Platforms/MooreaPkg/Device/xiaomi-surya/PatchedBinaries/UFSDxe.depex`
- `Platforms/MooreaPkg/Device/xiaomi-surya/PatchedBinaries/UFSDxe.efi`
- `Platforms/MooreaPkg/Device/xiaomi-surya/PatchedBinaries/UFSDxe.inf`
- `Platforms/MooreaPkg/Device/xiaomi-surya/PcdsFixedAtBuild.dsc.inc`
- `Platforms/MooreaPkg/Include/ACPI.inc`
- `Platforms/MooreaPkg/Include/FDT.inc`
- `Platforms/MooreaPkg/Moorea.dsc`
- `Platforms/MooreaPkg/Moorea.fdf`
- `Platforms/MooreaPkg/MooreaNoSb.dsc`
- `Platforms/MooreaPkg/MooreaPkg.dec`
- `Platforms/MooreaPkg/PlatformBuild.py`
- `Platforms/MooreaPkg/PlatformBuildNoSb.py`
- `Platforms/MooreaPkg/PythonLibs/PostBuild.py`
- `Platforms/MooreaPkg/PythonLibs/mkbootimg.py`
- `README.md`

Scoped note: this commit also adds a large `Binaries/` driver bundle
(`.efi`/`.depex`/`.inf` per driver, panel `.xml`, `.bmp` raw files)
visible in fetch 4's file tree; individual binary names are not
re-listed here (no binary downloads were made). No
`qcom-qrd7150`/`qrd7150` device path appears in the fetched file
trees (fetches 3–4); the only Moorea device dir shown is
`xiaomi-surya`. Absence scoped to fetched pages.

## 4. Aloha surya memmap quotes (verbatim, fetch 5 raw)

URL: https://raw.githubusercontent.com/Project-Aloha/mu_aloha_platforms/1e07ac127e38c9ed64bf02dcf04e7e6d14abe688/Platforms/MooreaPkg/Device/xiaomi-surya/Library/PlatformMemoryMapLib/PlatformMemoryMapLib.c

Header field order (verbatim comment):
`/* Name               Address     Length      HobOption        ResourceAttribute    ArmAttributes` /
`ResourceType          MemoryType */`

Descriptor lines (verbatim; active, uncommented):

- `{"Kernel",            0x80000000, 0x00600000, AddMem, SYS_MEM, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},`
- `{"MPSS_EFS",          0x82A70000, 0x00200000, AddMem, SYS_MEM, SYS_MEM_CAP, Reserv, UNCACHED_UNBUFFERED_XN},`
- `{"PIL Reserved",      0x8AB00000, 0x0DA00000, AddMem, MEM_RES, UNCACHEABLE, Reserv, UNCACHED_UNBUFFERED_XN},`
- `{"Reserved",	        0x98500000, 0x03B00000, AddMem, SYS_MEM, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},`
- `{"Sched Heap",        0x9D800000, 0x00400000, AddMem, SYS_MEM, SYS_MEM_CAP, BsData, WRITE_BACK_XN},`
- `{"TGCM",              0x9E400000, 0x01400000, AddMem, MEM_RES, WRITE_COMBINEABLE, Reserv, UNCACHED_UNBUFFERED_XN},`
- `{"SEC Heap",          0x9FF00000, 0x0008C000, AddMem, SYS_MEM, SYS_MEM_CAP, BsData, WRITE_BACK_XN},`
- `{"RAM Partition",     0x0C0000000, 0x40000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},`
- `{"DXE Heap",          0x0C4000000, 0x04500000, AddMem, SYS_MEM, SYS_MEM_CAP, Reserv,   WRITE_BACK_XN},`
- `{"RAM Partition",     0x100000000, 0x80000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},`
- `{"Terminator", 0, 0, 0, 0, 0, 0, 0}};`

Counted from this fetched page: 84 active descriptors (commented-out
lines and the `Terminator` row excluded).

DXE Heap region: present, single unsplit descriptor above. No
`DXE Heap Upper`, `WLAN MSA`, `PIL CDSP Heap Tail`, `PIL ADSP`,
`PIL NPU`, `PIL IPA FW`, `PIL IPA GSI`, or `PIL GPU` line in the
fetched raw page (scoped to fetch 5). No `GCD` token in fetched
raw page (scoped to fetch 5).

## 5. Local A71 baseline (bounded read)

Source found at project root `HAKIOSDIFF-AUDIT.md` (task path
`acpi/HAKIOSDIFF-AUDIT.md` does not exist locally). Bounded rows
only (lines 51–54):

- R08 (FD3): pristine `MemoryMapLib.c:48` `DXE Heap 0x97700000+0x04500000`; output `DXE Heap 0x97700000+0x03000000` + `WLAN MSA 0x9A700000+0x00180000` Reserv + `DXE Heap Upper 0x9A880000+0x01380000` Conv (71→73)
- R09 (FD3): no descriptor named `DXE Heap`/`DXE_Heap` remains; `PIL CDSP Heap Tail 0x97700000+0x00800000`, `PIL ADSP 0x97F00000+0x02800000`, `WLAN MSA`, `PIL NPU 0x9A880000+0x00080000`, `DXE Heap Upper 0x9A900000+0x01300000` (73→75)
- R11 (FD5): `PIL IPA FW 0x9A900000+0x00010000`, `PIL IPA GSI 0x9A910000+0x00005000`, `PIL GPU 0x9A915000+0x00002000` Reserv + tail `DXE Heap Upper 0x9A917000+0x012E9000` (75→78)

FD10 descriptor count: 89 (lane-given; consistent with R10/R18
`89→89`/`89 unchanged` tokens in the same table — bounded summary
only, no further local files read for this lane).

## 6. Comparison table (Aloha surya vs A71)

| Token | Aloha surya (fetch 5) | A71 pristine (R08 source) | A71 FD10-tail (R09+R11) | Match/differ/absent |
|---|---|---|---|---|
| Descriptor name `DXE Heap` | present, active | present | absent by that exact name (R09: no `DXE Heap` remains; tail is `DXE Heap Upper`) | match pristine; differ FD10 |
| Heap base | `0x0C4000000` | `0x97700000` | `0x9A917000` | differ |
| Heap size | `0x04500000` | `0x04500000` | `0x012E9000` (tail) | match pristine; differ FD10 |
| Heap ResourceType (7th field) | `Reserv` | not stated in bounded R08 source token | `DXE Heap Upper` split output was `Conv` (R08); R11 carves are `Reserv`, tail type unstated in bounded row | differ vs R08 Conv upper |
| `DXE Heap Upper` | absent (fetch 5) | absent at pristine source | present (`0x9A917000+0x012E9000`) | absent Aloha |
| `WLAN MSA 0x9A700000+0x00180000 Reserv` | absent (fetch 5) | absent at pristine source | present (R08) | absent Aloha |
| `PIL CDSP Heap Tail 0x97700000+0x00800000` | absent (fetch 5) | absent at pristine source | present (R09) | absent Aloha |
| `PIL ADSP 0x97F00000+0x02800000` | absent; nearest is `ADSP RPC 0x9DC00000+0x00800000` | absent at pristine source | present (R09) | differ/absent Aloha |
| `PIL NPU 0x9A880000+0x00080000` | absent; `NPU_CC 0x09910000+0x00010000` is a register region | absent at pristine source | present (R09) | absent Aloha (as PIL carve) |
| `PIL IPA FW` / `PIL IPA GSI` / `PIL GPU` Reserv carves | absent (nearest: `GPU PRR 0x85F40000+0x00010000`) | absent at pristine source | present (R11) | absent Aloha |
| Generic `PIL Reserved` single block | present `0x8AB00000+0x0DA00000 Reserv` | not in bounded R08/R09/R11 rows as standalone token | superseded by named PIL carves (R09) | differ |
| Heap priority/HobOption tokens (`AddMem`, `SYS_MEM`, `SYS_MEM_CAP`, `WRITE_BACK_XN`) | `AddMem, SYS_MEM, SYS_MEM_CAP, Reserv, WRITE_BACK_XN` | not in bounded rows except R08 `Conv` upper | tail HobOption not in bounded row | partial match only (`AddMem`/`SYS_MEM` family); ResourceType differs |
| Active descriptor count | 84 (counted fetch 5, excl. commented/`Terminator`) | 71 at R08 input (71→73) | 89 FD10 | differ |
| `SEC Heap` | present `0x9FF00000+0x0008C000 BsData` | absent from bounded rows | absent from bounded rows | absent A71 bounded |
| `qrd7150` device memmap | absent in fetched PR file trees (fetches 3–4); only `xiaomi-surya` device dir | n/a (A71 is `a71`, not in Aloha PR) | n/a | absent scoped to fetched pages |

## 7. Verdict

**NO-NEW-LEAD** — token `WEBALOHA-VERDICT-NO-NEW-LEAD`.

Reason (1 line): Aloha surya heap name+size (`DXE Heap`, `0x04500000`)
only reproduce the already-local A71 pristine token, while base
(`0x0C4000000` vs `0x97700000`), ResourceType (`Reserv` vs R08 `Conv`
upper), count (84 vs 89) and every PIL/WLAN carve differ or are
absent, and no `qrd7150` memmap appears in the fetched PR trees —
nothing transferable to the A71 FD10 heap/GCD hang.

## 8. Harness

`scripts/test-webaloha.py` (stdlib): asserts audit contains PR URL
`https://github.com/Project-Aloha/mu_aloha_platforms/pull/445`,
verdict token `WEBALOHA-VERDICT-NO-NEW-LEAD`, PR title
`Add SM7150 support and POCO X3 support`, raw memmap URL/path,
`PlatformMemoryMapLib.c`, `DXE Heap` line tokens (`0x0C4000000`,
`0x04500000`), `tmp/phase-webaloha/`, and flipped-token description
`WEBALOHA-VERDICT-NO-NEW-LEAK`. Seed: copy of this audit under
`tmp/phase-webaloha/seed/` with first verdict token flipped to
`WEBALOHA-VERDICT-NO-NEW-LEAK` must FAIL the verdict-token count
(normal run asserts this discriminator; `--seed-only` exits 1,
expected). Scratch self-removed; verified absent post-cleanup.
Logs: `logs/phase-webaloha-harness.log`,
`logs/phase-webaloha-seed.log`,
`logs/phase-webaloha-postcleanup.log`.
