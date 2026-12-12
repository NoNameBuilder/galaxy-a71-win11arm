# SECTE1 audit — what grew SEC TE (orig Hakios FD vs FD2-bisect FD)

Lane SECTE1. LIGHT: no builds, no device/flash, no QEMU. Python stdlib
parse/strings only, `nice -n 10`. Scratch only `tmp/phase-secte1/`
(extracted SEC bytes there, deleted at end; see Cleanup). Logs:
`logs/phase-secte1-*.log`. Read-only on `out/` (img shas spot-checked).

## Verdict

`SECTE-GROWTH-ATTRIBUTED` — SEC TE file growth 360104->495272 B
(+135168) is 97% section-page rounding of 32 new tiny function
sections (+131072 raw) plus a 4096 B header-page spill (+4096); real
virtual code/data growth is only +1968 B. Content is the R01 relink
(FrameBufferSerialPortLib default pulls TimerLib+MemoryMapHelperLib),
proven by FD2-only TimerLib assert strings and by DxeCore gaining the
identical 32-section (name,virtual-size) multiset in the same step.

## Task 1 — extraction, size/sha MATCH vs FD2BIN1 tokens (no mismatch)

Method reused from FD2BIN1/MEMMAPFD2 (quoted there): Android boot
header v1, kernel size at img+8, kernel at offset 2048, gzip via
`zlib.decompressobj(31)` stopping at gzip EOF; plain = 464 B BootShim
+ 3145728 B FD; unused tail 388050 B both sides. Outer FV/FFS walk
per FD2BIN1: `PiFirmwareVolume.h:87-150` (`EFI_FIRMWARE_VOLUME_HEADER`:
FvLength@+0x20, Signature@+0x28=`_FVH`, HeaderLength@+0x30,
ExtHeaderOffset@+0x34) and `PiFirmwareFile.h:108-133`
(`EFI_FFS_FILE_HEADER` 24 B: GUID, Type@+0x12, Size[3]@+0x14; SEC=0x03,
DXE_CORE=0x05, FV_IMAGE=0x0B) plus section types (TE=0x12). SEC is the
first outer FFS at FD+0x48, GUID `9AFFB503-E643-4141-8B90-17E8588B1D35`,
type 0x03, sections [0x18 240 B payload, 0x12 TE]. Extracted to
`tmp/phase-secte1/sec-te-{orig,fd2}.bin` (+ `sec-ffs-*.bin`):
`logs/phase-secte1-extract.log`.

| side | FD sha256 (3145728 B) | SEC FFS size / sha256 | TE payload size / sha256 |
|---|---|---|---|
| orig `out/Mu-hakios-orig.img` | `b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721` | 360376 / `dabeb0ef1e09482cc06460ca2db4e451a59783de0805c0d004cc85c697d5e710` | 360104 / `1338b760ce238630626eeec5a069950c8a3d776842cdf18ceb3d648425124b42` |
| FD2 `out/Mu-a71-boot-bisect.img` | `0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f` | 495544 / `eeea3a8d9c28bc1e1091e8218d3708857aa13ee6e33a3cc5dd9a5d67c7d38be1` | 495272 / `451d762c609ccec8b4b2564012723c7025723c7ce4d047331d349f5853eea5f7` |

TE shas/sizes MATCH FD2BIN1-AUDIT exactly (orig `1338b760...`,
FD2 `451d762c...`); FD shas MATCH MEMMAPFD2 tokens; BootShim sha
`3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd`
both. The 0x18 section payload (240 B, sha
`7e9cd99f327c35acc2622af533b8e15fc0f99005e16fd3f2486983c9c73a71da`)
is byte-identical both sides. No mismatch headline.

## Task 2 — TE section diff (growth localized exactly)

Header structs (installed Mu_Basecore `MdePkg/Include/IndustryStandard/
PeImage.h`): `EFI_TE_IMAGE_HEADER` (:778-788) = Signature UINT16
`'VZ'`, Machine UINT16, NumberOfSections UINT8, Subsystem UINT8,
StrippedSize UINT16, AddressOfEntryPoint UINT32, BaseOfCode UINT32,
ImageBase UINT64, DataDirectory[2] (40 B packed `<HHBBHIIQIIII`);
`EFI_IMAGE_SECTION_HEADER` (:294-307, 40 B) at TE+0x28 per section:
Name[8], VirtualSize@+8, VirtualAddress@+12, SizeOfRawData@+16,
PointerToRawData@+20, ..., Characteristics@+36.

TE headers: both sig `0x5A56`, machine `0xAA64`, subsystem 11,
StrippedSize 384, ImageBase `0x9FC00000`; orig nsec=79, entry
`0x57000`, BaseOfCode `0x1000`, debug dir `0xA598/28`; FD2 nsec=111,
entry `0x78000`, BaseOfCode `0x2000`, debug dir `0xB888/28`.

Per-section-name table (virtual/raw sums; names are 8-char truncated
in TE headers, so identity is by truncated name + virtual size):

| section name | count orig->FD2 | virt orig->FD2 (delta) | raw orig->FD2 (delta) |
|---|---|---|---|
| `.text` (main) | 1->1 | 31084->31656 (+572) | 32768->32768 (0) |
| `.rdata` | 1->1 | 6628->7408 (+780) | 8192->8192 (0) |
| `.data` | 1->1 | 7792->7792 (0) | 8192->8192 (0) |
| `.pdata` | 1->1 | 544->560 (+16) | 4096->4096 (0) |
| `.text.Ar*` | 69->99 (+30) | 2636->3212 (+576) | 282624->405504 (+122880) |
| `.text.Re*` | 0->2 (+2) | 0->24 (+24) | 0->8192 (+8192) |
| `.text.Pl*` | 1->1 | 4->4 (0) | 4096->4096 (0) |
| `.text.Se*` | 3->3 | 2100->2100 (0) | 12288->12288 (0) |
| `.text._M*` | 1->1 | 168->168 (0) | 4096->4096 (0) |
| `.reloc` | 1->1 | 0->0 (0) | 0->0 (0) |
| **total** | **79->111 (+32)** | **50956->52924 (+1968)** | **356352->487424 (+131072)** |

Exact accounting (all pinned in harness):

- Virtual delta +1968 = .text +572 + .rdata +780 + .pdata +16 +
  new `.text.Ar*` +576 + new `.text.Re*` +24.
- New-section virtual-size multiset (FD2-only, orig-only empty apart
  from the three main-section size changes above): `.text.Ar*`
  8x8 B, 12x9 B, 20x1 B, 32x12 B (30 sections, +576 virt);
  `.text.Re*` 16x1 B, 8x1 B (2 sections, +24 virt). Tiny getter-style
  functions, each costing a full 4096 B raw page.
- File delta +135168 = raw-sum delta +131072 (32 new sections x
  4096) + first-section PointerToRawData shift +4096
  (`0x1000->0x2000`): TE header+section table is 40+79x40=3200 B
  orig (fits first page) vs 40+111x40=4480 B FD2 (spills to the
  second page), shifting every section VA/ptr by +0x1000; last
  section end `0x58000->0x79000` (+135168). `.data` (descriptor
  table home) is unchanged in size — consistent with MEMMAPFD2
  descriptor table byte-identical (71 records).

## Task 3 — strings census (ASCII+UTF16 >=8, whole TE payload)

ASCII: orig 272, FD2 276, common 267, only-orig 5, only-FD2 9.
UTF16-le >=8: 0 both sides. Offsets are TE-file offsets.

FD2-only (9 quoted, grouped):

| group | token (TE off) | attribution |
|---|---|---|
| assert/trace | `ArmArchTimerLib.c` (0xA920) | **R01** TimerLib source-file assert string |
| assert/trace | `TimerFreq != 0` (0xAAE8) | **R01** TimerLib assert condition |
| section-header artifact | `` `.text.Ar  `` (0x897) | **R01** prev-header Characteristics byte 0x60 '`' + `.text.Ar` + VirtualSize byte 0x20 ' ' of a new 32 B Ar section (header idx54) |
| section-header artifact | `` `.text.Re `` (0x1067) | **R01** same artifact for new `.text.Re` header idx104 |
| path | `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/MdePkg/Library/BaseLib/SafeString.c` (0xB388) | UNKNOWN build-env (orig counterpart, shorter prefix) |
| path | `/home/signalss/galaxy-a71-win11arm/tmp/phase-fd2/uefi/Build/a71Pkg/DEBUG_CLANGPDB/AARCH64/SiliciumPkg/Sec/Sec/DEBUG/Sec.pdb` (0xB764) | UNKNOWN build-env (orig counterpart phase-hakiosorig1) |
| format/timestamp | `Jan  1 1970` (0xAA40) | UNKNOWN build-env `__DATE__` (orig `Dec 10 2026`) |
| format/timestamp | `00:00:00` (0xAA50) | UNKNOWN build-env `__TIME__` (orig `21:24:31`) |
| debug artifact | `uHLLD PDB.` (0xB756) | UNKNOWN RSDS GUID bytes `uH` + `LLD PDB.` (orig `tLLD PDB.`) |

Only-orig (5, all build-env counterparts): the two paths above with
`tmp/phase-hakiosorig1/...` prefix (0xA068, 0xA474), `21:24:31`
(0x9720), `Dec 10 2026` (0x96D0), `tLLD PDB.` (0xA467).

Attribution counts: FD2-only = 9 tokens -> R01-attributed 4
(2 assert + 2 section artifacts), UNKNOWN 5 tokens in 3 build-env
groups (path x2, timestamp x2, RSDS GUID byte artifact x1), each
with an orig counterpart of the same role — non-functional, same
UNKNOWN class as FD2BIN1 (PDB/feed paths + SEC timestamps).
Orig-only 5 = the same 3 build-env groups. No FD2-only log/trace
format strings beyond the TimerLib asserts; no Seclog-specific
string appears either side (`SecLog` count 0/0 in TE).

R01 step content (HAKIOSDIFF-AUDIT.md R01 row, quoted):
"`a71.dsc:133` `SerialPortLib|a71Pkg/Library/SecLogSerialPortLib/...` |
override removed; SiliciumPkg default applies (patch comment)".
Mechanism per FD2BIN1-AUDIT R01: `FrameBufferSerialPortLib.inf`
LibraryClasses = ArmLib, BaseMemoryLib, CacheMaintenanceLib,
**MemoryMapHelperLib, TimerLib**; `MemoryMapHelperLib.inf` requires
**MemoryMapLib**. The 30 new `.text.Ar*` + 2 `.text.Re*` sections,
main `.text` +572 (replacement SerialPort implementation linked in
main text) and `.rdata` +780 (assert strings/data, incl.
`ArmArchTimerLib.c`/`TimerFreq != 0`) are exactly that library
pull-in. Limitation: full function names are not recoverable from
TE (8-char section-name truncation); grouping is by truncated
prefix + virtual size + assert strings, which is sufficient for
the growth attribution but not per-function naming.

## Task 4 — DxeCore cross-check (own parse, same step)

Own parse (inner FV LZMA walk as FD2BIN1; PE32+ header peoff@0x3C,
nsec@peoff+6, SizeOfOptionalHeader@peoff+20, 40 B section headers;
DxeCore GUID `D6A2CB7F-6A18-4E2F-B43B-9920A733700A`, type 0x05):

| item | orig | FD2 | delta |
|---|---|---|---|
| DxeCore FFS size | 189488 | 214576 | +25088 |
| PE total length | 189440 | 214528 | +25088 |
| PE section count | 75 | 107 | +32 |
| `.text` virt/raw | 108368/108544 | 109396/109568 | +1028/+1024 |
| `.rdata` virt/raw | 31444/31744 | 32424/32768 | +980/+1024 |
| `.data` virt/raw | 18480/5120 | 23600/10240 | +5120/+5120 |
| `.pdata` virt/raw | 2232/2560 | 2272/2560 | +40/0 |

DxeCore's new-section (name,virtual-size) multiset is **identical**
to SEC's 32 new sections: `.text.Ar*` 8x8, 12x9, 20x1, 32x12 +
`.text.Re*` 16, 8 (raw 512 B/section in PE vs 4096 B in TE).
DxeCore PE also gains `ArmArchTimerLib.c` (0->1) and a `DXE Heap\0`
descriptor-table record in `.data` (0->1, the +5120 ≈ 71x72 copy
FD2BIN1 row 2). Relation: same R01 build step — one SerialPortLib
default change relinked every source-built module; SEC and
DxeCore received the same 32 TimerLib/MemoryMapHelper/ArmLib
functions. SEC `.data` did not grow because the descriptor table
was already linked into SEC in orig (identical table, Task 2);
DxeCore's +5120 is its first copy. Different file deltas for the
same virtual additions are page-rounding (TE 4096 B vs PE 512 B
section alignment) plus SEC's header-page spill.

## Harness

`scripts/test-secte1.py` (stdlib): live re-extract/re-hash both FDs
read-only from `out/`; asserts pinned img/FD/shim/SEC-FFS/SEC-TE
shas+sizes, TE header fields, section counts 79->111, per-name
virt/raw table, +1968/+131072/+135168 decompositions, new-section
multiset, ASCII census 272/276/267/5/9 with exact only-side sets,
UTF16 0/0, TimerLib tokens, DxeCore 189488->214576 (+25088),
PE 75->107 with identical new-section multiset, audit tokens.
`--seed`: flips the `ArmArchTimerLib.c` byte in a tmp copy of FD2
SEC TE (`tmp/phase-secte1/seed-sec-te.bin`, deleted by harness),
sha check must FAIL rc1; production img re-hashed untouched.
Exit 0/1/2. Runs: `logs/phase-secte1-harness.log` (PASS rc0),
`logs/phase-secte1-seed.log` (FAIL rc1), post-cleanup reruns below.

## Cleanup

Scratch `tmp/phase-secte1/` (extracted SEC TE/FFS bins, probes)
deleted after runs and verified absent
(`logs/phase-secte1-cleanup.log`); harness re-run post-cleanup PASS
(`logs/phase-secte1-harness-postclean.log`), seed post-cleanup FAIL
rc1 (`logs/phase-secte1-seed-postclean.log`); `out/` img shas
unchanged throughout (see extract + harness logs).
