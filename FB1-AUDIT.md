# FB1 audit — "Display Reserved" framebuffer descriptor across orig/FD2/FD16/FD17

Lane FB1 (display priority). LIGHT: no builds, no device/flash, no QEMU.
Python stdlib only, `nice -n 10`, ≤30 s/run. Scratch only
`tmp/phase-fb1/` (seed tmp copy there, deleted + verified absent).
`out/*.img` read-only (sha pinned + in-run hash-stability in harness).
Read first: `GOP1-AUDIT.md`, `MEMMAP1-AUDIT.md`, `MEMMAPFD2-AUDIT.md`,
`FD17DESC1-AUDIT.md`, `MemoryMapLib.c` in tree (read-only quote §3).

**VERDICT: `FB-DESCRIPTOR-CONSISTENT`** — `Display Reserved` present x1 in
all 4 FDs, identical 72 B record (name/base/size/all type fields) and
identical neighbours; only table index / FD offset moved (idx 12 → idx 30
in FD16/FD17, from the 71→89 insertions before it). Source-vs-binary:
**MATCH** all fields (§3). GOP1 context pin unchanged, not re-litigated:
QueryMode `{4096,1080}` quirk (`a71.dsc:116-117`, GOP1 §3) — this lane
checks only the descriptor, not GOP mode production.

## 1. Parser method (MEMMAP1, quoted)

> Reused descriptor-parse method from prior FD audits
> (`scripts/test-fd12build.py:75-87`, identical in
> `scripts/test-fd16build.py:73-85`): find `b"SEC DEBUG/LOG\x00"`, then
> stride `0x48=72` B records: `name[32]` NUL-terminated ASCII, `<QQ`
> Address/Length at +32/+40, stop on empty name or zero length. Extended
> here (MEMMAP1) with the remaining struct fields per
> `Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h`
> (`EFI_MEMORY_REGION_DESCRIPTOR`: Name[32], Address, Length, HobOption,
> ResourceType, ResourceAttribute, MemoryType, ArmAttributes): five `<I`
> at +48 (HobOption, ResourceType, ResourceAttribute, MemoryType,
> ArmAttributes) + 4 B zero pad at +68 (pad==0 for all records, verified).

Extraction (per MEMMAP1/FD17DESC1): Android boot header v1, kernel size
img+8, kernel at img+2048, gzip `zlib.decompressobj(31)` to gzip EOF,
plain = 464 B BootShim + 3145728 B FD; gzip unused tail = 388050 B DTB
all 4 imgs (harness-checked).

## 2. Per-FD result (live parse, actuals govern)

| FD | img size / sha256 | FD sha256 | count | table arr off | Display Reserved |
|---|---|---|---|---|---|
| orig `out/Mu-hakios-orig.img` | 1488896 / `82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188` | `b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721` | count 71 | `0xB070` | **idx 12, off `0xB3D0`** |
| FD2 `out/Mu-a71-boot-bisect.img` | 1517568 / `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` | `0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f` | count 71 | `0xC070` | **idx 12, off `0xC3D0`** |
| FD16 `out/Mu-a71-boot16-fd16.img` | 1564672 / `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a` | `1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d` | count 89 | `0xC070` | **idx 30, off `0xC8E0`** |
| FD17 `out/Mu-hakios-fd17.img` | 1564672 / `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56` | `1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c` | count 89 | `0xC070` | **idx 30, off `0xC8E0`** |

Canonical table bytes sha256: orig/FD2
`7430425217f8eda604c704ff29e00adefea470ccc55f75e5cb61b0d2dafb9c1e`
(FD2 table = orig table, MEMMAPFD2); FD16/FD17
`71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb`
(FD17 table = FD16 table, FD17DESC1). Harness re-pins all above live.

Display Reserved parsed entry — **identical in all 4 FDs** (x1 each,
no ABSENT anywhere; raw 72 B record byte-identical all 4, harness-checked):

| Field | Value (all 4) |
|---|---|
| Name bytes (32 B field) | `b"Display Reserved\x00…"` (NUL-terminated, zero-padded to 32 B) |
| Address | `0x9C000000` |
| Length | `0x01800000` |
| HobOption | 1 = AddMem |
| ResourceType | 5 = MEM_RES (`EFI_RESOURCE_MEMORY_RESERVED`) |
| ResourceAttribute | `0x703C07` = SYS_MEM_CAP |
| MemoryType | 0 = Reserv (`EfiReservedMemoryType`) |
| ArmAttributes | 5 = WRITE_THROUGH_XN (§3 enum) |
| Pad (+68) | `00000000` |
| Raw tail (+48..+72) | `01000000 05000000 073c7000 00000000 05000000 00000000` |

Adjacent descriptors — **identical neighbours in all 4 FDs**
(immediately prev/next in table order, despite idx 12→30 shift):

| Position | Name | Address | Length | Hob/Res/Attr/Mem/Arm |
|---|---|---|---|---|
| prev (idx 11 orig/FD2, idx 29 FD16/FD17) | `Sched Heap` | `0x9BC00000` | `0x00400000` | 1 AddMem / 0 SYS_MEM / `0x703C07` / 4 BsData / 1 WRITE_BACK_XN |
| next (idx 13 orig/FD2, idx 31 FD16/FD17) | `FV Region` | `0x9F800000` | `0x00200000` | 1 AddMem / 0 SYS_MEM / `0x703C07` / 4 BsData / 1 WRITE_BACK_XN |

Present/moved/absent per FD: orig **present** idx 12; FD2 **present**
idx 12 (same table, array shifted `0xB070`→`0xC070`); FD16 **present,
moved** idx 30; FD17 **present, moved** idx 30 (= FD16). Absent: never.

FD16-only ×21 question (MEMMAP1): **No** — `Display Reserved` is not
among the 21 FD16-only entries (R08 WLAN MSA; R09 PIL CDSP Heap
Tail/PIL ADSP/PIL NPU; R11 PIL IPA FW/PIL IPA GSI/PIL GPU; R12 CDSP
SEC/TIMA/RKP/Modem Shared/Camera Mem/SEC DEBUG RDX + shrunk
DRAM segments; R18 DXE Heap rename). It is one of the 68 common
identical entries (orig+FD16 both, same tuple) — hence present
unchanged in FD2 (=orig) and FD17 (=FD16) too. The other
`Display`-named descriptor `PDC_DISPLAY` (`0x0B2A0000+0x10000`) is a
distinct MMIO entry, not the framebuffer region.

## 3. Source-vs-binary (MemoryMapLib.c, read-only quote)

Feed tree `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`:

```
49:   {"Sched Heap", 0x9BC00000, 0x00400000, AddMem, SYS_MEM, SYS_MEM_CAP, BsData, WRITE_BACK_XN},
50:   {"Display Reserved", 0x9C000000, 0x01800000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_THROUGH_XN},
51:   {"FV Region", 0x9F800000, 0x00200000, AddMem, SYS_MEM, SYS_MEM_CAP, BsData, WRITE_BACK_XN},
```

Enum/alias quotes: `MemoryMapLib.h:30-37` HobOption (0 NoHob, 1 AddMem,
2 AddDev); `:59` `MEM_RES EFI_RESOURCE_MEMORY_RESERVED` (=5 per PiHob,
MEMMAP1); `:71` `SYS_MEM_CAP` = `SYSTEM_MEMORY_RESOURCE_ATTR_CAPABILITIES`
(observed attr word `0x703C07`, MEMMAP1); `:92` `Reserv
EfiReservedMemoryType` (=0); `:110` `WRITE_THROUGH_XN
ARM_MEMORY_REGION_ATTRIBUTE_WRITE_THROUGH`; `ArmLib.h:20-38` enum order
UNCACHED_UNBUFFERED=0, WRITE_BACK=1, WRITE_BACK_NONSHAREABLE=2,
WRITE_BACK_RO=3, WRITE_BACK_XP=4, WRITE_THROUGH=5, DEVICE=6.

Match: **yes, all fields** — source `:50` name/addr `0x9C000000`/
len `0x01800000`/AddMem/MEM_RES/SYS_MEM_CAP/Reserv/WRITE_THROUGH_XN =
binary tuple (1, 5, `0x703C07`, 0, 5) in all 4 FDs; source neighbours
`:49`/`:51` = binary prev/next exactly. No source-vs-binary drift,
no FD-vs-FD drift in the record; drift is position-only (idx/off).

## 4. Harness

`scripts/test-fb1.py` (stdlib only, `nice -n 10`, ≤30 s): live re-parse
4 `out/` imgs read-only — pinned img/FD/table sha+size, counts
71/71/89/89, arr offs `0xB070`/`0xC070`, Display Reserved x1 exact
tuple + idx/off + name bytes + pad per FD, neighbours exact, cross-FD
tuple + raw-record identity, not-in-FD16-only-×21 proof, source `:49-51`
exact lines, audit tokens, in-run img hash stability. Seed `--seed`:
FD17 embedded FD copied to `tmp/phase-fb1/seed-fd17.fd`, name byte
flipped (`Display Reserved`→`Display Reserveq` at descriptor off),
seeded verify must FAIL rc1 (parsed absent + FD sha differs);
production img untouched, seed copy removed.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-fb1.py` | PASS rc0 | `logs/phase-fb1-harness.log` |
| `nice -n 10 python3 scripts/test-fb1.py --seed` | FAIL as required rc1 | `logs/phase-fb1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-fb1-harness-postclean.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-fb1-seed-postclean.log` |

Cleanup: `tmp/phase-fb1/` deleted entirely at end, verified absent
(`logs/phase-fb1-cleanup.log`). Deliverables ONLY: this audit,
`scripts/test-fb1.py`, `logs/phase-fb1-*.log`. No other files changed;
hash spot read-only (img shas re-checked live vs MEMMAP1/MEMMAPFD2/
FD17DESC1 pins above, all matched).
