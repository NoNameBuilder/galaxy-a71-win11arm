# WEBDAVINCI2 audit — davinci fork tree + Status.md + actual memmap path

Lane WEBDAVINCI2. Caps respected: webfetch only (5 fetches, cap reached);
no emulation/QEMU, no builds, no git clone/ops, no binary downloads.
Scratch only `tmp/phase-webdavinci2/` (harness seed, self-removed and
verified absent at lane end). Harness `scripts/test-webdavinci2.py`;
logs `logs/phase-webdavinci2-*.log`.
Deliverables only: this audit, `scripts/test-webdavinci2.py`,
`logs/phase-webdavinci2-*.log`.

Prior lane (`WEBDAVINCI-AUDIT.md`): repo
`hiratazx-playground/mu-silicium-davinci-sm7150` branch `sm7150-davinci`;
`davinciPkg`/`davinci.dec`/`davinci.dsc` confirmed at
`Platforms/Xiaomi/davinciPkg`; guessed `MemoryMapLib.c` raw path 404;
`Status.md` and `Library/` unfetched (cap). This lane closes those two gaps.

Local A71 baseline (bounded recap only, `WEBALOHA-AUDIT.md` §5–§6):
pristine `DXE Heap 0x97700000+0x04500000`, pristine count 71 at R08 input;
FD10 count 89, FD10 tail `DXE Heap Upper 0x9A917000+0x012E9000` with no
descriptor named `DXE Heap` remaining; R08 split upper was `Conv`.

## Verdict (answer first)

**NO-NEW-LEAD** — token `WEBDAVINCI2-VERDICT-NO-NEW-LEAD`.

1-line reason: fetched davinci memmap reproduces only the already-local
A71 pristine heap token exactly (single unsplit `DXE Heap`), davinci is
absent from `Status.md` (no davinci Windows-✅ line), and no
`DXE Heap Upper`/PIL-carve/GCD mechanism transferable to FD10 is present.

## 1. Fetch log (5/5, cap reached)

| # | URL | Status/result |
|---|---|---|
| 1 | https://raw.githubusercontent.com/hiratazx-playground/mu-silicium-davinci-sm7150/sm7150-davinci/Status.md | 200; full fetched text 4696 lines (tool preview truncated, full saved output searched locally for davinci/K20) |
| 2 | https://github.com/hiratazx-playground/mu-silicium-davinci-sm7150/tree/sm7150-davinci/davinciPkg | 404 — `StatusCode: non 2xx status code (404 GET https://github.com/hiratazx-playground/mu-silicium-davinci-sm7150/tree/sm7150-davinci/davinciPkg)`; 0 entries |
| 3 | https://github.com/hiratazx-playground/mu-silicium-davinci-sm7150/tree/sm7150-davinci/Platforms/Xiaomi/davinciPkg | 200; 6 entries (see §3). Exactly one alternate after fetch-2 404: the actual path previously confirmed in `WEBDAVINCI-AUDIT.md` |
| 4 | https://github.com/hiratazx-playground/mu-silicium-davinci-sm7150/tree/sm7150-davinci/Platforms/Xiaomi/davinciPkg/Library | 200; 3 entries (see §3); entry `Library` taken verbatim from fetch 3 |
| 5 | https://raw.githubusercontent.com/hiratazx-playground/mu-silicium-davinci-sm7150/sm7150-davinci/Platforms/Xiaomi/davinciPkg/Library/DeviceMemoryMapLib/DeviceMemoryMapLib.c | 200; complete file (ends `Terminator` + `GetDeviceMemoryMap` return). Raw filename = listed directory entry name (fetch 4) as same-stem `.c`; confirmed by 200 response. No other memmap file fetched (cap) |

## 2. Status.md (fetch 1, verbatim)

Full-text search of fetched `Status.md` for `davinci` (case-insensitive)
and `K20`: **zero hits**. No davinci / Mi 9T / Redmi K20 device section,
hence no davinci Windows-✅ line exists in the fetched file. The only
`9T` hit is a different device, verbatim:

- `## Xiaomi Redmi 9T`

The Snapdragon 730 section of the fetched file contains only these
devices (verbatim lines):

- `<summary><b><strong>Snapdragon 730/730G/732G Devices</strong></b></summary>`
- `## Lenovo Tab P11 Pro`
- `**Codename: j706f** <br>`
- `| Windows Boot       |             | ✅    |`
- `## Xiaomi Poco X3 NFC`
- `**Codename: surya** <br>`
- `| Windows Boot       |                   | ✅    |`
- `## Xiaomi Redmi Note 12 Pro 4G`
- `**Codename: sweet_k6a** <br>`
- `| Windows Boot       |             | ❌    |`

Scoped note: the two ✅ Windows lines above belong to `j706f` and
`surya`, **not** davinci. Absence scoped to the fetched `Status.md`
(fetch 1) only.

## 3. Tree entries (verbatim names only)

Fetch 2 (instructed root path `…/tree/sm7150-davinci/davinciPkg`): 404,
0 entries.

Fetch 3, `Platforms/Xiaomi/davinciPkg` — 6 entries (parent `..` excluded):

- `Include`
- `Library`
- `DeviceBuild.py`
- `davinci.dec`
- `davinci.dsc`
- `davinci.fdf`

Fetch 4, `Platforms/Xiaomi/davinciPkg/Library` — 3 entries (parent `..` excluded):

- `DeviceConfigurationMapLib`
- `DeviceGuidLib`
- `DeviceMemoryMapLib`

Actual memmap directory is therefore `DeviceMemoryMapLib` — neither
`MemoryMapLib` (prior-lane guess, 404) nor `PlatformMemoryMapLib`
(Aloha name). No memmap-named file appears at `davinciPkg` level
(fetch 3 scoped).

## 4. Davinci memmap quotes (verbatim, fetch 5 raw)

URL: https://raw.githubusercontent.com/hiratazx-playground/mu-silicium-davinci-sm7150/sm7150-davinci/Platforms/Xiaomi/davinciPkg/Library/DeviceMemoryMapLib/DeviceMemoryMapLib.c

Header (verbatim):

- `#include <Library/DeviceMemoryMapLib.h>`
- `// Name, Address, Length, HobOption, ResourceType, ResourceAttribute, MemoryType, ArmAttribute`

DDR descriptor block (verbatim):

- `{"Kernel",             0x80000000, 0x05600000, AddMem, SYS_MEM, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},`
- `{"AOP CMD DB",         0x85F20000, 0x00020000, AddMem, MEM_RES, UNCACHEABLE, Reserv, UNCACHED_UNBUFFERED_XN},`
- `{"SMEM",               0x86000000, 0x00200000, AddMem, MEM_RES, UNCACHEABLE, Reserv, UNCACHED_UNBUFFERED_XN},`
- `{"PIL Reserved",       0x8AB00000, 0x0CB00000, AddMem, MEM_RES, UNCACHEABLE, Reserv, UNCACHED_UNBUFFERED_XN},`
- `{"DXE Heap",           0x97700000, 0x04500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv,   WRITE_BACK_XN},`
- `{"Sched Heap",         0x9BC00000, 0x00400000, AddMem, SYS_MEM, SYS_MEM_CAP, BsData, WRITE_BACK_XN},`
- `{"Display Reserved",   0x9C000000, 0x01800000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_THROUGH_XN},`
- `{"FV Region",          0x9F800000, 0x00200000, AddMem, SYS_MEM, SYS_MEM_CAP, BsData, WRITE_BACK_XN},`
- `{"ABOOT FV",           0x9FA00000, 0x00200000, AddMem, SYS_MEM, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},`
- `{"UEFI FD",            0x9FC00000, 0x00300000, AddMem, SYS_MEM, SYS_MEM_CAP, BsData, WRITE_BACK},`
- `{"SEC Heap",           0x9FF00000, 0x0008C000, AddMem, SYS_MEM, SYS_MEM_CAP, BsData, WRITE_BACK_XN},`

DXE Heap region: present, single unsplit descriptor (line above):
name `DXE Heap`, base `0x97700000`, size `0x04500000`, 7th field `Conv`
(per header order: MemoryType position; Aloha recap calls this the
7th-field token). Terminator (verbatim):
`{"Terminator", 0, 0, 0, 0, 0, 0, 0}`

Count: **65 active descriptors** (DDR 17 + other 3 + register regions 45;
`Terminator` row excluded), counted from the fully fetched file.
Completeness: fetch 5 returned the closing `GetDeviceMemoryMap`
return — file complete, not truncated.

Scoped absences (fetch 5 only): no `DXE Heap Upper`, no `WLAN MSA`, no
`PIL ADSP`/`PIL NPU`/`PIL IPA FW`/`PIL IPA GSI`/`PIL GPU` lines (generic
`PIL Reserved` present instead), no `GCD` token.

## 5. Comparison table (davinci fetch 5 vs A71 pristine/FD10)

| Token | davinci (fetch 5) | A71 pristine (bounded recap) | A71 FD10-tail (bounded recap) | Match/differ/absent |
|---|---|---|---|---|
| Descriptor name `DXE Heap` | present, active, unsplit | present | absent by that exact name | match pristine; differ FD10 |
| Heap base | `0x97700000` | `0x97700000` | `0x9A917000` (tail base) | exact match pristine |
| Heap size | `0x04500000` | `0x04500000` | `0x012E9000` (tail) | exact match pristine |
| Heap 7th field / ResourceType-area token | `Conv` | not stated in bounded pristine token; R08 split upper `Conv` | tail type unstated in bounded row | consistent with pristine/R08 `Conv` |
| Heap priority tokens | `AddMem, SYS_MEM, SYS_MEM_CAP, WRITE_BACK_XN` | not stated in bounded rows | not stated in bounded rows | no new token |
| `DXE Heap Upper` | absent (fetch 5) | absent at pristine source | present (`0x9A917000+0x012E9000`) | absent davinci |
| `WLAN MSA` / named PIL carves (`PIL ADSP`, `PIL NPU`, `PIL IPA FW`, `PIL IPA GSI`, `PIL GPU`) | absent (fetch 5); generic `PIL Reserved 0x8AB00000+0x0CB00000` present | absent at pristine source (bounded rows) | present (R08/R09/R11) | absent davinci |
| Active descriptor count | 65 (complete file, excl. `Terminator`) | 71 at R08 input | 89 FD10 | differ (65 ≠ 71 ≠ 89) |
| Windows per-device ✅ (davinci) | absent — no davinci section in fetched `Status.md` | no A71 Windows claim (local baseline) | — | absent davinci scoped |
| Memmap lib path | `DeviceMemoryMapLib/DeviceMemoryMapLib.c` under `Platforms/Xiaomi/davinciPkg/Library` | A71 `MemoryMapLib.c` (bounded recap) | n/a | differ (actual name found) |

## 6. Verdict

**NO-NEW-LEAD** — token `WEBDAVINCI2-VERDICT-NO-NEW-LEAD`.

Reason (1 line): davinci heap name/base/size/7th-field exactly reproduce
the already-local A71 pristine token as a single unsplit descriptor,
davinci has no `Status.md` Windows-✅ section, and no `DXE Heap Upper`,
PIL/WLAN carve, or GCD mechanism transferable to the FD10 heap/GCD hang
appears in the fetched files — scoped to fetches 1–5.

## 7. Harness

`scripts/test-webdavinci2.py` (stdlib): asserts audit contains verdict
token `WEBDAVINCI2-VERDICT-NO-NEW-LEAD`, flipped-token description
`WEBDAVINCI2-VERDICT-NO-NEW-LEAK`, tree entry name as found
`DeviceMemoryMapLib`, raw memmap URL, `davinci.dec`, `davinci.dsc`,
`Snapdragon 730/730G/732G Devices`, heap tokens `0x97700000` /
`0x04500000`, `DXE Heap`, and `tmp/phase-webdavinci2/`. Seed: copy of
this audit under `tmp/phase-webdavinci2/seed/` with first verdict token
flipped to `WEBDAVINCI2-VERDICT-NO-NEW-LEAK` must FAIL the verdict-token
count (normal run asserts this discriminator; `--seed-only` exits 1,
expected). Scratch self-removed; verified absent post-cleanup.
Logs: `logs/phase-webdavinci2-harness.log`,
`logs/phase-webdavinci2-seed.log`,
`logs/phase-webdavinci2-harness-postcleanup.log`,
`logs/phase-webdavinci2-seed-postcleanup.log`.
