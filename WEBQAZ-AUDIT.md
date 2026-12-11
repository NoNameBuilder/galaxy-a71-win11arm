# WEBQAZ audit — qaz6750/edk2-sm7150 main + README + memmap-like tree (web only)

Lane WEBQAZ. Caps respected: webfetch only (5 fetches, cap reached);
no emulation/QEMU, no builds, no git clone/ops, no binary downloads.
Scratch only `tmp/phase-webqaz/` (harness seed, self-removed and
verified absent at lane end). Harness `scripts/test-webqaz.py`;
logs `logs/phase-webqaz-*.log`.
Deliverables only: this audit, `scripts/test-webqaz.py`,
`logs/phase-webqaz-*.log`.

## Verdict (answer first)

**NO-NEW-LEAD** — token `WEBQAZ-VERDICT-NO-NEW-LEAD`.

1-line reason: fetched qaz6750 pages show generic SM7150 EDK2 with no
Windows-boot claim and no device named, and no `DeviceMemoryMapLib` /
`MemoryMapLib` entry is listed in its `Library` tree (only
`MemoryInitPeiLib/MemoryInitPeiLib.c` listed, unfetched at cap), so no
`DXE Heap` descriptor was fetched to compare against the A71 pristine
`0x97700000+0x04500000` Conv token — scoped to fetches 1–5.

## 0. Prior-record context (read, not re-derived)

- `WEB730-AUDIT.md:53,84` (exact repo recorded there):
  `"GitHub - qaz6750/edk2-sm7150: EDK2 UEFI firmware for Qualcomm platforms 730 platforms"`
  — https://github.com/qaz6750/edk2-sm7150 — and table row: SM7150
  generic, no device named, no Windows claim, "EDK2 for SM7150.",
  edk2-pixel3 base, and "Absent: no "DXE Heap", no "GCD", no memmap
  text in fetched README" | **No**. This lane re-fetches the repo main
  page/README and goes one tree level deeper toward a memmap file.
- `acpi/HANGSYNTH6-AUDIT.md` sibling (context only): PRESENT when read
  this lane (its §0 snapshot 2026-12-12T00:51:43+02:00 had marked
  `WEBDAVINCI2-AUDIT.md` ABSENT at that snapshot time; §2 records
  davinci `DXE Heap 0x97700000+0x04500000` Conv unsplit
  pristine-identical, 65 active). No verdict input taken from it
  beyond A71 pristine heap context.
- A71 pristine heap token (per `WEBDAVINCI2-AUDIT.md` §4–§5 /
  HANGSYNTH6 §2): `DXE Heap` `0x97700000+0x04500000`, 7th field `Conv`,
  single unsplit descriptor.

## 1. Fetch log (5/5, cap reached)

| # | URL | Status/result |
|---|---|---|
| 1 | https://github.com/qaz6750/edk2-sm7150 | 200; main page rendered. Branch `main`, `71 Commits`. Root entries include `Common`, `sm7150Pkg`, `README.md`, `qcom-sdmmagpie.dtb` (see §3) |
| 2 | https://raw.githubusercontent.com/qaz6750/edk2-sm7150/main/README.md | 200; complete short README (see §2 verbatim). README filename = listed root entry `README.md` (fetch 1) |
| 3 | https://github.com/qaz6750/edk2-sm7150/tree/main/sm7150Pkg | 200; 13 entries (see §3). `sm7150Pkg` entry taken verbatim from fetch 1 |
| 4 | https://github.com/qaz6750/edk2-sm7150/tree/main/sm7150Pkg/Library | 200; 9 entries (see §3). `Library` entry taken verbatim from fetch 3. **No `DeviceMemoryMapLib`, no `MemoryMapLib`, no `PlatformMemoryMapLib` entry listed** |
| 5 | https://github.com/qaz6750/edk2-sm7150/tree/main/sm7150Pkg/Library/MemoryInitPeiLib | 200; 2 entries (see §3). `MemoryInitPeiLib` entry taken verbatim from fetch 4 — sole memory-named lib listed. `MemoryInitPeiLib.c` listed but **not fetched (cap exhausted)** |

No websearch used (repo URL was present in `WEB730-AUDIT.md`).
Fetches 3–5 are the ≤3 memmap-hunt fetches, all paths as actually
listed on the prior fetched page; no path was guessed.

## 2. README quotes (verbatim, fetch 2 raw; corroborated fetch 1 rendered)

Device / SoC tokens (verbatim):

- `EDK2 for SM7150.`
- About line (fetch 1): `EDK2 UEFI firmware for Qualcomm platforms 730 platforms`
- Root/platform file tokens as listed (fetch 1/3): `qcom-sdmmagpie.dtb`, `qcom-sdmmagpie.dsc`
- No device (phone) name appears in fetch 1 or 2; no `SM7150-AA` /
  `SM7150-AB` / `SM7150-AC` suffix appears in fetches 1–5.

Windows-✅ claim lines:

- **Absent.** No `Windows` boot claim, no `✅` line, and no per-device
  Windows status table appears in fetch 1 or fetch 2. The only
  OS-adjacent tokens in the README are build hosts, verbatim:
  `Ubuntu 20.04 (WSL2)` and `Ubuntu 18.04 arm64 (android chroot)`.

UEFI-base lines (verbatim):

- `Based on zhuowei's commits for Pixel3XL - https://github.com/Pixel3Dev/edk2-pixel3`
- `SimpleFbDxe screen driver is from imbushuo's [Lumia950XLPkg](https://github.com/WOA-Project/Lumia950XLPkg).`
- `` `fxsheep` for his original `edk2-sagit` ``
- `` `strongtz` for maintaining Renegade Project ``

Other verbatim README lines:

- `**DO NOT EVER TRY TO PORT IT TO *SONY* and *GOOGLE* DEVICES**`
- `**YOUR UFS WILL BE WIPED CLEAN!!!**`
- `git clone https://github.com/qaz6750/edk2-sm7150`

Scoped absences (fetches 1–2): no `DXE Heap` token, no `GCD` token,
no memmap/memory-map text, no Windows-✅ claim.

## 3. Tree entries (verbatim names only)

Fetch 1, repo root (file/folder entries shown, parent excluded):

- `Common`
- `sm7150Pkg`
- `.gitignore`
- `.gitmodules`
- `README.md`
- `build.sh`
- `build_common.sh`
- `build_debug.sh`
- `clean.sh`
- `firstrun.sh`
- `qcom-sdmmagpie.dtb`

Fetch 3, `sm7150Pkg` — 13 entries (parent `..` excluded):

- `AcpiTables`
- `Binary`
- `Drivers`
- `Include`
- `Library`
- `SimpleFbDxe`
- `sm7150PkgDxe`
- `CommonDsc.dsc.inc`
- `CommonFdf.fdf.inc`
- `qcom-sdmmagpie.dsc`
- `sm7150Pkg.dec`
- `sm7150Pkg.dsc`
- `sm7150Pkg.fdf`

Fetch 4, `sm7150Pkg/Library` — 9 entries (parent `..` excluded):

- `AcpiPlatformUpdateLib`
- `ArmMmuLib`
- `DxeAslUpdateLib`
- `FrameBufferSerialPortLib`
- `InMemorySerialPortLib`
- `MemoryInitPeiLib`
- `PlatformBootManagerLib`
- `PlatformPeiLib`
- `sm7150PkgLib`

No memmap-named library (`DeviceMemoryMapLib` / `MemoryMapLib` /
`PlatformMemoryMapLib`) appears in fetch 4. The only memory-named
entry is `MemoryInitPeiLib`.

Fetch 5, `sm7150Pkg/Library/MemoryInitPeiLib` — 2 entries (parent
`..` excluded):

- `MemoryInitPeiLib.c`
- `PeiMemoryAllocationLib.inf`

`MemoryInitPeiLib.c` is therefore a listed-but-unfetched candidate
for a future lane; its contents (any heap descriptor or descriptor
count) are **not** evidenced in this lane's fetches. No other
memmap-like file was listed on fetches 1–5 (`PlatformPeiLib` at
fetch 4 was not descended into — cap spent on the memory-named lib).

## 4. Memmap / DXE Heap quotes

None fetched. Scoped statement: no `DXE Heap` descriptor line was
obtained in fetches 1–5, because (a) no memmap library is listed in
fetch 4, and (b) the sole listed memory file `MemoryInitPeiLib.c`
(fetch 5) was not fetched (cap exhausted). Active descriptor count:
not countable from fetched pages (no complete memmap file fetched).
This is an **absent-scoped** result, not a repo-wide absence claim.

## 5. Comparison vs A71 pristine heap `0x97700000+0x04500000` Conv

| Token | qaz6750 (fetches 1–5) | A71 pristine (bounded recap) | Match/differ/absent |
|---|---|---|---|
| Repo URL | https://github.com/qaz6750/edk2-sm7150 | — (recorded in `WEB730-AUDIT.md`) | exact same repo as WEB730 hit |
| Device named | none in fetches 1–2; generic `SM7150` + `qcom-sdmmagpie` tokens only | Galaxy A71 SM7150-AA baseline | absent (no device) |
| Windows-✅ claim | absent in fetches 1–2 | no A71 Windows claim (local baseline) | absent qaz6750 scoped |
| UEFI base | `Based on zhuowei's commits for Pixel3XL - https://github.com/Pixel3Dev/edk2-pixel3` (fetch 2) | Mu-based A71 (bounded recap) | differ lineage (edk2-msm/Renegade-lineage base, not Mu) |
| `DXE Heap` descriptor name/base/size/7th field | absent — no memmap file fetched (fetches 1–5) | `DXE Heap` `0x97700000` `0x04500000` `Conv` unsplit | **absent scoped** (cannot match/differ) |
| Heap tokens `0x97700000` / `0x04500000` | absent in fetches 1–5 | `0x97700000+0x04500000` Conv | absent scoped |
| Active descriptor count | not countable (no complete memmap fetched) | 71 at R08 input (bounded recap) | absent scoped |
| Memmap lib path | none listed; `MemoryInitPeiLib/MemoryInitPeiLib.c` listed unfetched (fetch 5) | A71 `MemoryMapLib.c` (bounded recap) | differ/absent scoped |

## 6. Verdict

**NO-NEW-LEAD** — token `WEBQAZ-VERDICT-NO-NEW-LEAD`.

Reason (1 line): fetched pages show a generic SM7150 EDK2 fork on an
edk2-pixel3/Renegade base with no Windows-✅ claim and no named
device, and its `Library` tree lists no memmap library and no fetched
`DXE Heap` descriptor to compare against the A71 pristine token —
the only listed memory file (`MemoryInitPeiLib.c`) remains unfetched
at cap, so no transferable heap/GCD lead exists in fetches 1–5.

## 7. Harness

`scripts/test-webqaz.py` (stdlib): asserts audit contains verdict
token `WEBQAZ-VERDICT-NO-NEW-LEAD`, flipped-token description
`WEBQAZ-VERDICT-NO-NEW-LEAK`, repo URL token
`https://github.com/qaz6750/edk2-sm7150`, heap tokens `0x97700000` /
`0x04500000`, `EDK2 for SM7150.`, UEFI-base token
`Pixel3Dev/edk2-pixel3`, tree entry `MemoryInitPeiLib`, and
`tmp/phase-webqaz/`. Seed: copy of this audit under
`tmp/phase-webqaz/seed/` with first verdict token flipped to
`WEBQAZ-VERDICT-NO-NEW-LEAK` must FAIL the verdict-token count
(normal run asserts this discriminator; `--seed-only` exits 1,
expected). Scratch self-removed; verified absent post-cleanup.
Logs: `logs/phase-webqaz-harness.log`,
`logs/phase-webqaz-seed.log`,
`logs/phase-webqaz-harness-postcleanup.log`,
`logs/phase-webqaz-seed-postcleanup.log`.
