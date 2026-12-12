# MEMMAP1 audit — binary descriptor diff: original Hakios FD vs FD16 FD

Lane MEMMAP1 (data tables only; code audit is SILICIUMBUG1, not duplicated here).
Host-only static parse, Python stdlib, `nice -n 10`. No builds, no QEMU/emulation,
no device/flash. Scratch only `tmp/phase-memmap1/` (deleted at end, verified absent).
Logs: `logs/phase-memmap1-*.log`.

**VERDICT: `MEMMAP-DELTA-NAMED`** — tables differ (expected). 71 vs 89 descriptors;
68 entries byte-identical in both; 3 orig-only entries are superseded originals;
21 FD16-only entries, **all 21 attributed to a named patch/R-row, UNKNOWN=0**.
DXE Heap name/type fields identical, range changed (see Heap). Overlaps:
`OVERLAPS-4-PRISTINE-UNCHANGED` (exact 4 pairs, identical both sides, none new in FD16).

## FD identities

Extraction method (per HAKIOSORIG1-AUDIT.md embedded-verify): Android boot header
v1, kernel at offset 2048, gzip (`zlib.decompressobj(31)`) stops at gzip EOF,
plain = 464 B BootShim + 3145728 B FD. Orig gzip unused tail = 388050 B DTB.

| Side | Source (read-only) | Source size / sha256 | Embedded FD size / sha256 | Table array off (in FD) | Count |
|---|---|---|---|---|---|
| Orig | `out/Mu-hakios-orig.img` | 1488896 / `82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188` | 3145728 / `b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721` (pinned in HAKIOSORIG1) | `0xB070` | **71** |
| FD16 | `out/Mu-a71-boot16-fd16.img` | 1564672 / `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a` | 3145728 / `1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d` (pinned in FD16BUILD, prefix `1b12a6d2…36d` full match) | `0xC070` | **89** |

FD16 standalone `.fd` in `out/`: **none exists**. Candidates present are
`SILICIUM_UEFI-windows.fd`, `-windows2.fd` … `-windows11.fd` (10 files); none has
sha `1b12a6d2…36d` (hashes in `logs/phase-memmap1-parse.log` context run; canonical
windows11 `b6444567…a82` etc.). FD16BUILD packed its FD (scratch
`tmp/phase-fd16build/out-fd/SILICIUM_UEFI-fd16.fd`, deleted with that scratch) into
`out/Mu-a71-boot16-fd16.img`, so the pinned FD16 FD is recovered byte-exact from
that image (embedded sha verified above). BootShim 464 B is the prefix in both.

## Parser method

Reused descriptor-parse method from prior FD audits (`scripts/test-fd12build.py:75-87`,
identical in `scripts/test-fd16build.py:73-85`): find `b"SEC DEBUG/LOG\x00"`, then
stride `0x48=72` B records: `name[32]` NUL-terminated ASCII, `<QQ` Address/Length
at +32/+40, stop on empty name or zero length. Extended here (this lane) with the
remaining struct fields per `Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h`
(`EFI_MEMORY_REGION_DESCRIPTOR`: Name[32], Address, Length, HobOption,
ResourceType, ResourceAttribute, MemoryType, ArmAttributes): five `<I` at +48
(HobOption, ResourceType, ResourceAttribute, MemoryType, ArmAttributes) + 4 B zero
pad at +68 (pad==0 for all 160 records, verified). Type numeric maps quoted from
tree headers (read-only): HobOption enum in MemoryMapLib.h (0 NoHob, 1 AddMem,
2 AddDev); ResourceType `PiHob.h` (0 `EFI_RESOURCE_SYSTEM_MEMORY`=SYS_MEM,
1 MEMORY_MAPPED_IO=MMAP_IO, 5 MEMORY_RESERVED=MEM_RES); MemoryType
`UefiMultiPhase.h` enum order (0 Reserv, 4 BsData, 6 RtData, 7 Conv,
11 MmIO, …). MemoryMapLib.h aliases: `Conv=EfiConventionalMemory`,
`SYS_MEM=EFI_RESOURCE_SYSTEM_MEMORY`, `SYS_MEM_CAP=0x703C07` (observed attr word).

Canonical table bytes = the 72 B records concatenated in table order;
sha256(orig table)=`7430425217f8eda604c704ff29e00adefea470ccc55f75e5cb61b0d2dafb9c1e`,
sha256(FD16 table)=`71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb`.
Full parsed lists (name/addr/len/all fields/offset): `logs/phase-memmap1-parse.log`.

## Diff table (tuple multiset on name,addr,len,hob,res,attr,memtype,arm)

Common identical entries: **68**. Only-in-orig: **3**. Only-in-FD16: **21**.
Total diff entries named: **24** (3+21). All FD16-only entries carry
`AddMem, SYS_MEM_CAP(0x703C07), WRITE_BACK_XN(arm=1)`; addrs/lengths below.

### Only-in-orig (3) — superseded originals, no FD16 counterpart tuple

| Entry | Orig range | Disposition / attribution |
|---|---|---|
| `DRAM Above Kernel` | `0xA2B00000+0x4D500000` | Split by R12 `a71pkg-memmap-reserved2` into 5 Conv segments + 5 Reserv carves (below); outer ends unchanged |
| `DRAM Above Payload` | `0xF4000000+0x108B00000` | Split by R12 into 2 Conv segments + `SEC DEBUG RDX` carve; outer ends unchanged |
| `DXE Heap` | `0x97700000+0x04500000` | Partitioned by R08/R09/R11 heap-range carves (below); final Conv tail renamed by R18 `memmap-heap-fix` → changed entry below |

### Only-in-FD16 (21) — attributed patch (R-row per HAKIOSDIFF-AUDIT.md)

Heap-adjacent first (DXE-boot relevance rank order):

| # | FD16-only entry | Range | Type | Attribution |
|---|---|---|---|---|
| 1 | `DXE Heap` (changed, same name) | `0x9A917000+0x012E9000` | Conv | **R18** `memmap-heap-fix` rename of R11 tail (range set by R11) |
| 2 | `PIL CDSP Heap Tail` | `0x97700000+0x00800000` | Reserv | **R09** `a71pkg-memmap-fwregions` |
| 3 | `PIL ADSP` | `0x97F00000+0x02800000` | Reserv | **R09** `a71pkg-memmap-fwregions` |
| 4 | `WLAN MSA` | `0x9A700000+0x00180000` | Reserv | **R08** `a71pkg-memmap-msa` (introduced; retained verbatim by R09) |
| 5 | `PIL NPU` | `0x9A880000+0x00080000` | Reserv | **R09** `a71pkg-memmap-fwregions` |
| 6 | `PIL IPA FW` | `0x9A900000+0x00010000` | Reserv | **R11** `a71pkg-memmap-reserved` |
| 7 | `PIL IPA GSI` | `0x9A910000+0x00005000` | Reserv | **R11** `a71pkg-memmap-reserved` |
| 8 | `PIL GPU` | `0x9A915000+0x00002000` | Reserv | **R11** `a71pkg-memmap-reserved` |
| 9 | `CDSP SEC` | `0xA4000000+0x00C00000` | Reserv | **R12** `a71pkg-memmap-reserved2` |
| 10 | `TIMA Region` | `0xB0100000+0x00100000` | Reserv | **R12** `a71pkg-memmap-reserved2` |
| 11 | `RKP Region` | `0xB0200000+0x00200000` | Reserv | **R12** `a71pkg-memmap-reserved2` |
| 12 | `Modem Shared` | `0xBA000000+0x06000000` | Reserv | **R12** `a71pkg-memmap-reserved2` |
| 13 | `Camera Mem` | `0xC2000000+0x25800000` | Reserv | **R12** `a71pkg-memmap-reserved2` |
| 14 | `SEC DEBUG RDX` | `0x100000000+0x05900000` | Reserv | **R12** `a71pkg-memmap-reserved2` |
| 15 | `DRAM Above Kernel` | `0xA2B00000+0x01500000` | Conv | **R12** segment 1/5 (same-name, shrunk) |
| 16 | `DRAM Above Kernel` | `0xA4C00000+0x0B500000` | Conv | **R12** segment 2/5 |
| 17 | `DRAM Above Kernel` | `0xB0400000+0x09C00000` | Conv | **R12** segment 3/5 |
| 18 | `DRAM Above Kernel` | `0xC0000000+0x02000000` | Conv | **R12** segment 4/5 |
| 19 | `DRAM Above Kernel` | `0xE7800000+0x08800000` | Conv | **R12** segment 5/5 |
| 20 | `DRAM Above Payload` | `0xF4000000+0x0C000000` | Conv | **R12** segment 1/2 (same-name, shrunk) |
| 21 | `DRAM Above Payload` | `0x105900000+0xF7200000` | Conv | **R12** segment 2/2 |

Attribution counts (FD16-only, 21): R08=1 (WLAN MSA), R09=3, R11=3, R12=13
(6 Reserv carves + 7 Conv segments incl. same-name shrunk), R18=1 (DXE Heap rename).
**UNKNOWN=0.** R10 (`memmap-modem`) and R19 (`memmap-heap2-fix`) are comment-only
negatives — zero descriptor bytes, correctly absent from this diff (patch bodies
verified read-only in `patches/`). FD-build step order corroborating:
`scripts/fd-build-windows11.sh:233-256` memmap-msa → memmap-fwregions →
memmap-reserved → memmap-reserved2 → (modem nonfatal) → memmap-heap-fix → heap2.
Net count check: 71 −3 superseded +21 = 89 ✓. Intermediate counts per HAKIOSDIFF
(71→73→75→78→89) match the patch sequence.

## Heap deep-check

Parsed DXE Heap entry, exact fields both sides (name field bytes `"DXE Heap\0…"`):

| Field | Orig (idx 10, FD off `0xB340`) | FD16 (idx 28, FD off `0xC850`) |
|---|---|---|
| Address / Length | `0x97700000` / `0x04500000` | `0x9A917000` / `0x012E9000` |
| HobOption / ResourceType | 1 AddMem / 0 SYS_MEM | 1 AddMem / 0 SYS_MEM |
| ResourceAttribute | `0x703C07` (SYS_MEM_CAP) | `0x703C07` (SYS_MEM_CAP) |
| MemoryType / ArmAttr | 7 Conv / 1 WRITE_BACK_XN | 7 Conv / 1 WRITE_BACK_XN |
| Pad (+68) | `00000000` | `00000000` |

Raw tail bytes identical both sides: `01000000 00000000 073c7000 07000000 01000000`
(+00000000 pad in 72 B record). Only Address/Length differ.

`b"DXE Heap"` token occurrences in each full FD binary (count 3 both sides,
contexts in `logs/phase-memmap1-context.log`):

| Occurrence | Orig offset | FD16 offset | Identity |
|---|---|---|---|
| SEC lookup pair member (`DXE_Heap\0` at −0x10, `DXE Heap\0`) | `0x9510` | `0xA810` | LocateMemoryRegionByName constants (SEC) |
| Failure log string `Failed to Locate "DXE Heap" Memory Region!` | `0xA10A` | `0xB432` | SEC DEBUG string (contains token, not NUL-terminated there) |
| Descriptor name field | `0xB340` | `0xC850` | parsed table entry above |

`b"DXE Heap\x00"` count = 2 both sides (SEC constant + descriptor);
`b"DXE Heap Upper"` count = **0 both sides**; `b"DXE_Heap"` count = 1 both sides
(SEC fallback constant). Heap verdict: SEC name lookup finds exactly one parsed
`DXE Heap` Conv descriptor in each FD — name/type contract unchanged; the FD16
segment is the carved tail (see rank 1), i.e. lookup succeeds but the contiguous
Conv heap region is `0x012E9000` at `0x9A917000` vs pristine `0x04500000` at
`0x97700000` (−`0x3217000`, 28.8% of pristine size remains as the named segment).

## Margins (recomputed from parsed tables)

Cap: `MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128` (MemoryMapLib.h).
Orig 71/128 (margin 57), FD16 89/128 (margin 39). No cap breach either side.

Totals by MemoryType (MemoryMapLib.h alias map; bytes are descriptor Length sums):

| MemoryType | Orig count / bytes | FD16 count / bytes |
|---|---|---|
| Conv (7) | 6 / `0x15A62C000` | 11 / `0x125415000` |
| Reserv (0) | 10 / `0x17F1F000` | 23 / `0x4D136000` |
| BsData (4) | 7 / `0x9D0000` | 7 / `0x9D0000` |
| RtData (6) | 3 / `0x30000` | 3 / `0x30000` |
| MmIO (11) | 45 / `0x3F99000` | 45 / `0x3F99000` |

GCD-relevant Conv (SYS_MEM ResourceType=0 + Conv): orig 3 entries
`0x15A500000` → FD16 8 entries `0x1252E9000`, delta −`0x35117000`
(= heap-range carves `0x3217000` + R12 carves `0x3300000`… precisely
`0xC00000+0x100000+0x200000+0x6000000+0x25800000+0x5900000=0x2F300000`;
`0x3217000+0x2F300000=0x35117000` ✓). The 3 MmIO-Conv entries (`0x12C000` total,
AOP_SS_MSG_RAM/IMEM Base/IMEM Cookie Base) are identical both sides.

Largest contiguous hole (merged-range scan over sorted descriptors): identical
both sides — `0x183B0000..0x62600000`, size `0x4A250000` (next:
`0x626D0000..0x85F20000` size `0x23850000`). Hole count 44 both sides; FD16
carves fill previously-Conv ranges, creating no new holes in merged coverage
(outer ends of split ranges unchanged).

Overlaps — sorted-by-address running-max-end scan (`logs/phase-memmap1-parse.log`):
exact pairs, **identical in both FDs** (all pre-existing pristine device-region
pairs, none introduced/removed by FD16 patches):

| Pair (earlier, later) | Overlap size | Both sides |
|---|---|---|
| `GPU_CC` / `GPU_CPR` | `0x6000` | orig+FD16 |
| `MDSS` / `DISP_CC` | `0x34000` | orig+FD16 |
| `IMEM Base` / `IMEM Cookie Base` | `0x1000` | orig+FD16 |
| `QTIMER` / `APSS_WDT_TMR1` | `0x100000` | orig+FD16 |

No other overlaps (proof: sort-check in parser/harness fires on any
`next.addr < running_max_end`; the 4 pairs above are the complete output).
No overlap involves a SYS_MEM/AddMem descriptor — all 4 are MMAP_IO device
entries (AddDev/NoHob), unchanged tuples. Token: `OVERLAPS-4-PRISTINE-UNCHANGED`.

## Harness

`scripts/test-memmap1.py` (stdlib): live re-parse of both `out/` images
(read-only, ≤30 s) — pinned img/FD sha+size, counts 71/89, table-raw sha256 both,
DXE Heap entries exact (both ranges/fields), token counts (Heap0=2, Upper=0,
`DXE Heap`=3), diff counts (68 common / 3 orig-only / 21 FD16-only / UNKNOWN=0
attribution tokens), margins (Conv totals, largest hole, 128-cap margins),
overlap proof (exact 4-pair set, no SYS_MEM/AddMem overlap), audit tokens.
Seed `--seed`: FD16 embedded FD copied to `tmp/phase-memmap1/`, heap name byte
flipped (`DXE Heap`→`DXE Heaq`), seeded verify must FAIL rc1; production
untouched, seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-memmap1.py` | PASS rc0 (pre-seed, scratch present) | `logs/phase-memmap1-harness.log` |
| `python3 scripts/test-memmap1.py --seed` | FAIL as required rc1 | `logs/phase-memmap1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-memmap1-harness-postclean.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-memmap1-seed-postclean.log` |

Read-only discipline: sha256 of both `out/*.img` taken before parsing and
re-verified after (`logs/phase-memmap1-hash.log` / harness pins); `out/` files
never written. Cleanup: `tmp/phase-memmap1/` deleted entirely at end, verified
absent (`logs/phase-memmap1-cleanup.log`). Deliverables ONLY: this audit,
`scripts/test-memmap1.py`, `logs/phase-memmap1-*.log`.
