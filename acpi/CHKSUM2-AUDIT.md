# CHKSUM2-AUDIT — `CheckSum.c(118)` reachability adjudication (FD10/FD11)

Host-only binary+source. No device ops, no git. Sources: audits
`acpi/CHKSUM-AUDIT.md`, `acpi/ASSERTSCAN-AUDIT.md` (read full),
`acpi/SECPHIT-AUDIT.md`, `acpi/HOBSRC-AUDIT.md`; basecore feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`;
a71 tree `/home/signalss/a71/uefi` (PlatformPei/Sec/fdf);
`out/SILICIUM_UEFI-windows10.fd` + `-windows11.fd`.
Logs: `logs/phase-chksum2-scan.log`, `-src.log`, `-test.log`,
`-seed.log`, `-cleanup.log`. Scratch `tmp/phase-chksum2/` deleted (§5).

## Verdict

**NO — `CheckSum.c(118)` unreachable on FD10 (and FD11) inputs.
CHKSUM-AUDIT upheld; ASSERTSCAN round-2 promotion to #1 rejected.**
The assert path executes every boot (pre-dispatch), but its sole
input `EFI_FIRMWARE_VOLUME_HEADER.HeaderLength` is `0x48` in every
FV present (2 per FD, §1 — nested census empty), is a multiple of 8
by GenFv construction (§3), travels verbatim from sha-pinned FD
bytes through SEC decompression with no writer (§2–3), and no
non-FD FV source exists at early-dispatch stage (§2). ASSERTSCAN's
fact is correct (no runtime parity check in `GetFwVolHeader`); its
inference is not: construction + shipped-bytes integrity is the
guard, and it is stronger than a runtime check. Final ranking §4:
`:529` (pending MEMPROT2) > `Gcd` > `CheckSum118` (last).

## 1. Every FV header in windows10.fd / windows11.fd

Method: `_FVH` signature scan on both layers (raw fd; LZMA-decompressed
FV_IMAGE blob), candidate = sig at base+0x28, validated as FV header
(FS GUID = FFS2 `8C8CE578-…`, Revision 2 @+0x37, `HeaderLength` =
56+8k ending exactly at BlockMap terminator, UINT16 sum over
`HeaderLength` bytes == 0). Nested hunt: walk all inner FFS +
section census; decompress outer GUIDED section (the inner FV
itself). Full dump `logs/phase-chksum2-scan.log`.

| FD | Layer (name) | FV base | Sig | HeaderLength | %8 | FvLength | BlockMap (NumBlocks×Length) | ExtOff | Sum16 |
|---|---|---|---|---|---|---|---|---|---|
| win10 | raw fd (FVMAIN_COMPACT) | fd 0x0 | `_FVH` @0x28 ✓ | **0x48** (72) | 0 | 0x300000 | (0x300×0x1000), (0,0) | 0x0 | 0x0000 |
| win10 | decompressed blob (FVMAIN) | blob 0x8 | `_FVH` @blob 0x30 ✓ | **0x48** (72) | 0 | 0x8ac000 | (0x8ac×0x1000), (0,0) | 0x60 | 0x0000 |
| win11 | raw fd (FVMAIN_COMPACT) | fd 0x0 | `_FVH` @0x28 ✓ | **0x48** (72) | 0 | 0x300000 | (0x300×0x1000), (0,0) | 0x0 | 0x0000 |
| win11 | decompressed blob (FVMAIN) | blob 0x8 | `_FVH` @blob 0x30 ✓ | **0x48** (72) | 0 | 0x8ce000 | (0x8ce×0x1000), (0,0) | 0x60 | 0x0000 |

Counts (harness §5): valid FVs **2 per FD, odd HeaderLengths 0/2**
(both FDs); raw `_FVH` ×1 @0x28, blob `_FVH` ×1 @0x30; no rejected
candidates. FV headers: FS GUID `8C8CE578-8A3D-4F1C-9935-896185C32DD3`
(FFS2) both, Revision 2 both. Outer holds 2 FFS (SEC
`9AFFB503-…` @fd 0x48 type SECURITY_CORE; FV_IMAGE `9E21FD93-…`
@fd 0x7a000 type 0x0B, GUIDED LZMA `EE4E5898-…` → inner blob).
Inner: win10 95 FFS (1 DXE_CORE + 80 DRIVER + 8 FREEFORM + 6
APPLICATION), win11 97 (+`XhciDxe`, `XhciPciEmulation`).

Nested FVs: **none.** Inner FFS type census has zero
FV_IMAGE-type (0x0B) files; inner section census is only
PE32 0x10 / UI 0x15 / DXE_DEPEX 0x13 / RAW 0x19 / VERSION 0x14 —
zero FV_IMAGE (0x17), GUIDED (0x02), COMPRESSION (0x01) sections.
The blob raw scan (which covers every uncompressed byte) finds
only the inner header; the only compressed container is the
outer FV_IMAGE file, whose decompression is that same header.

FD11 diff vs FD10: outer header byte-identical values; inner
`FvLength` 0x8ac000→0x8ce000, checksum field 0x1d3a→0xfd16, blob
9093128→9232392 B, FFS 95→97. `HeaderLength` 0x48 everywhere.

## 2. Call-site enumeration: who can feed `Length`?

Sole firmware caller of `CalculateSum16` (harness/source grep,
`logs/phase-chksum2-src.log`): `FwVol/Ffs.c:98`
`CalculateSum16 ((UINT16 *)FvHeader, FvHeader->HeaderLength)` in
`VerifyFvHeaderChecksum` (`Ffs.c:92-105`), reached only via
`GetFwVolHeader` (`FwVol.c:175-242`: signature `:201`, FS-GUID
`:209`, `AllocatePool(HeaderLength)` `:218` — **no parity/size
guard**, ASSERTSCAN fact confirmed). Callers of that pair:

| # | Path (file:line) | FV source | FD10 instantiation | Early? | Feeds :118? |
|---|---|---|---|---|---|
| A | `DxeMain.c:530` `FwVolBlockDriverInit` → `FwVolBlock.c:626-647` iterates `EFI_HOB_TYPE_FV`, `ProduceFVBProtocolOnBuffer(:646)`; `:533` registers `NotifyFwVolBlock` (`FwVol.c:717-723`) → `GetFwVolHeader:629` → `Verify:636` | **FV HOBs** (below) | Both FVs (§1) | Yes — pre-`CoreDispatcher:550` | Input = 0x48 ×2 |
| B | `CoreInitializeDispatcher` (`Dispatcher.c:1458`, reg `:1464-1470`) → `CoreFwVolEventProtocolNotify:1213` → `FvIsBeingProcessed:694` → `GetFwVolHeader:723` → `Verify:726` | Same FV2 handles | Both FVs (inner ExtOff≠0 → name read) | Yes — dispatcher init | Input = 0x48 ×2 |
| C | `CoreProcessFvImageFile` (`Dispatcher.c:1018`; callers scheduled `:510`, discovery `:1384`): `ReadSection` FV_IMAGE `:1049` → `ProduceFVBProtocolOnBuffer:1157` → path A | Loaded FV_IMAGE file buffer | **Dead**: inner FV has 0 FV_IMAGE files/sections (§1); outer file already SEC-extracted, deduped via FV2 HOB (`FvFoundInExtractedFvHob:916`, check `:1339`). Content would be inner FV bytes anyway | Dispatcher stage | No (unreachable; else 0x48) |
| D | `gBS->ProcessFirmwareVolume` table slot (`DxeMain.c:119`) → `CoreProcessFirmwareVolume` (`FwVolBlock.c:676`) → `Produce:686` (capsule path, comment `:654-660`) | Caller-supplied buffer (capsule) | **No in-tree .c caller** (grep: only def/table/proto); no capsule FV in FD10 FFS set; `CapsuleRuntimeDxe` is runtime-only | No — BDS/capsule time | No |
| E | Variable store: `VariableNonVolatile.c:214-226` reads `FvHeader->HeaderLength` as store offset | NV-storage region via `GetVariableFlashNvStorageInfo` (PCD) | Present as driver, but never calls Verify/Sum16, installs no FVB (`FvbInstance=NULL :155`); FTW driver absent from 95 FFS; APRIORI dispatch well after CpuDxe | No | **No — different path, no Sum16 call** |
| F | SEC/PEI side: PrePiLib `FfsGetVolumeInfo:787` (sig-only, header copied out `:804`), `FfsProcessFvFile:881` | FD FV_IMAGE file | Runs pre-DxeCore; module `[Sec]`, contains no `CalculateSum16` call | Pre-DXE | No (no Sum16 call exists there) |

FV HOBs on FD10 (HOBSRC/SECPHIT basis, corrected — **MemoryInitPei
builds no FV HOB**; it emits descriptor resource/alloc HOBs only):

| HOB | Producer | Points at |
|---|---|---|
| FV (outer) | `PlatformPeiLib/PlatformPei.c:133` `BuildFvHob(PcdFvBaseAddress, PcdFvSize)` ← `a71.fdf:46-48` FD region `FVMAIN_COMPACT`, `$(FD_BASE)/$(FD_SIZE)` = 0x9FC00000/0x300000 (BootShim `br x5`, HOBSRC §1; "UEFI FD" descriptor) | Outer FV (§1 row 1) — FD bytes copied verbatim by BootShim |
| FV+FV2+FV3 (inner) | SEC `Sec.c:145` `DecompressFirstFv()` → PrePiLib `PrePiLib.c:224` → `FfsProcessFvFile` (`FwVol.c:881`; decompress into `AllocatePages` dst `:454`, verbatim `:473-477`) → `BuildFvHob:961`, `BuildFv2Hob:970`, `BuildFv3Hob:977` | Inner FV (§1 row 2) — freshly decompressed blob in DXE Heap segment |

Notes: `FwVolBlockDriverInit` consumes only `EFI_HOB_TYPE_FV`
(FV2/FV3 supply auth status `:632-641`). Before `CoreDispatcher`
dispatches anything, the only FVB handles in existence are these
two HOB-derived ones: no EEPROM driver, no FVB-producer driver
(no `*Fvb*`/`*SpiFlash*`/`*Eeprom*` module among 95; APRIORI early
set is core Silicon drivers only), no loaded-file FV. Any later
third-party FVB would fire `NotifyFwVolBlock` post-dispatch —
outside the hang window regardless.

## 3. Construction guard: GenFv guarantees %8

`EFI_FIRMWARE_VOLUME_HEADER` (`PiFirmwareVolume.h:101-150`):
16 ZeroVector + 16 GUID + 8 FvLength + 4 Sig + 4 Attr + 2
HeaderLength + 2 Checksum + 2 ExtOff + 1 Reserved + 1 Revision =
**56 B fixed part**, then `EFI_FV_BLOCK_MAP_ENTRY` {UINT32,UINT32}
= **8 B** each (`:87-96`), array terminated by {0,0}. Well-formed
`HeaderLength` = 56+8k — always a multiple of 8, hence even.

GenFv constructs it exactly so (`GenFvInternalLib.c:2716-2732`:
copy block entries, append {0,0} terminator, then
`HeaderLength = &(BlockMap[Index+1]) - FvImage` `:2730`, checksum
over `HeaderLength/sizeof(UINT16)` `:2732`; same in `FvLib.c:546`).
FD10/FD11: k=1 (one entry + terminator, `a71.fdf` BlockSize
0x1000, FvAlignment 8 both FVs `:65,111`) → 56+16 = **0x48** —
matches every §1 measurement. ExtHeader is *not* counted:
`ExtHeaderOffset` points into a following pad file
(`GenFvInternalLib.c:680`); inner ExtOff 0x60 > 0x48 consistent.

Corruption excluded per lane premise, verified here: FDs are
sha256-pinned host files (win10 `11e99730…dd`, win11 `5989059b…da1`,
harness-asserted); shipped headers sum to 0 over 0x48 B in both
layers of both FDs; SEC copies/decompresses verbatim (no write to
any header field between decompression and DxeCore `Verify`;
`FfsGetVolumeInfo` only copies the header out). A flipped
`HeaderLength` byte would break Sum16==0 *and* `%8` (seed §5) —
reachable only under a corruption hypothesis the sha/boot
integrity premise excludes. So: runtime guard absent (true),
construction+integrity guard present (decisive).

## 4. Verdict + final 3-candidate ranking

| Rank | Exact screen text | Input | Status |
|---|---|---|---|
| 1 | `ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0` | Runtime GCD-map gap diffs | **Pending MEMPROT2** (not yet delivered). MEMPROT-AUDIT: path live, policy OFF, all modelled diffs page-aligned; residual = envelope caveat only. Retained #1 by prior-lane exact-paraphrase primacy |
| 2 | `ASSERT [DxeCore] Gcd.c(2518): Length >= MinimalMemorySizeNeeded` (binary immediate; preceded by `CoreInitializeMemoryServices:` + `BaseAddress - 0x… Length - 0x… MinimalMemorySizeNeeded - 0x…` DEBUG lines) | Live PHIT free-range length vs `0x1D2000` | Modelled `0x966000` (margin `0x794000`, GCD/ASSERTSCAN), but length is runtime-computed with a symbolic MMU-table term (SECPHIT §4c `M_mmu` uncounted) — genuine residual unknown |
| 3 | `ASSERT [DxeCore] CheckSum.c(118): (Length & 0x1) == 0` | Static FV `HeaderLength` | **Unreachable**: 2/2 FVs `0x48`, %8 by GenFv construction, sha-pinned verbatim path, zero runtime writers, no non-FD early source (§1–3) |

Why CheckSum last despite earliest timing (conceded: `Verify`
runs at `DxeMain:530-550`, before CpuDxe dispatch): its input has
**zero degrees of freedom** — two measured constants in pinned
bytes, with a construction proof. Gcd's input moves with live
SEC allocations (one term modelled symbolically); `:529`'s
envelope is at least a runtime-state question. ASSERTSCAN's
(a)–(d) criterion scored "no runtime guard" as reachability;
here the guard sits in GenFv + FD integrity, upstream of runtime.
If MEMPROT2 closes the `:529` envelope, Gcd inherits #1;
CheckSum118 stays #3 either way. A photo showing the `:118` line
would falsify the static-FD premise (corrupt FV header in
memory / wrong FV presented), not revive a descriptor patch —
conditional fix spec remains CHKSUM-AUDIT §5 (spec only).

## 5. Harness / seed / logs

- `scripts/test-chksum2.py` — stdlib. Source: `CheckSum.c:118`,
  `Ffs.c:98`, `GetFwVolHeader` guard-absence, firmware-wide
  `CalculateSum16` caller set (3 hits), GenFv `:2730/:2732`,
  struct tokens. Binary (win10+win11): size/sha256 pins, every
  `_FVH` candidate validated (sig/GUID/rev/%8/BlockMap-end/Sum16),
  valid count 2, odd count 0, outer/inner values, inner FFS
  counts 95/97, nested census (0 FV_IMAGE files; no
  0x17/0x02/0x01 sections). **PASS** post-cleanup
  (`logs/phase-chksum2-test.log`, rc=0).
- Seed `--seed`: flips outer `HeaderLength` byte fd@0x30
  0x48→0x49 in `tmp/phase-chksum2/seed.fd` → sha + valid-count +
  **odd-detect** (`odd=[('fd','0x49')]`) FAIL, rc=1
  (`logs/phase-chksum2-seed.log`).
- `logs/phase-chksum2-scan.log` — full FV/FFS/section census both FDs.
- `logs/phase-chksum2-src.log` — caller/enumeration grep dump.
- Cleanup: `logs/phase-chksum2-cleanup.log` (scratch removed,
  harness re-run PASS). No other files delivered.
