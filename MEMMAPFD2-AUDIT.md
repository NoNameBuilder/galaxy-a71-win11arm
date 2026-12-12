# MEMMAPFD2 audit — FD2-bisect FD descriptors vs original Hakios 71-desc table

Lane MEMMAPFD2 (bisect FD only; distinct from MEMMAP1 orig-vs-FD16 and
BOOTIMG1 hash/embedding lane, not duplicated here). Host-only static parse,
Python stdlib, `nice -n 10`. No builds, no QEMU/emulation, no device/flash.
Scratch only `tmp/phase-memmapfd2/` (deleted at end, verified absent).
Logs: `logs/phase-memmapfd2-*.log`.

**VERDICT: `MEMMAPFD2-DELTA-NAMED`** — bisect descriptor table is
**byte-identical** to the original Hakios table: 71 identical, 0 orig-only,
0 bisect-only, 0 changed; **UNKNOWN=0** (no bisect-only/changed entry exists
to attribute). `FD2ERA-PRESENT-IN-BISECT` memmap list is **empty** — none of
the 21 FD16-only entries (R08/R09/R11/R12/R18) is present in bisect; all are
later-era (see era table). DXE Heap is the pristine entry, unchanged.
Overlaps: `OVERLAPS-4-PRISTINE-UNCHANGED` (exact 4 pairs, identical all sides).
Prior "~88 descriptors" expectation for this image is refuted by live parse:
actual count is **71** (actual governs).

## FD identities

Extraction method (per HAKIOSORIG1-AUDIT.md embedded-verify, via MEMMAP1):
Android boot header v1, kernel at offset 2048, gzip (`zlib.decompressobj(31)`)
stops at gzip EOF, plain = 464 B BootShim + 3145728 B FD. Gzip unused tail
= 388050 B DTB on all three images this lane.

| Side | Source (read-only) | Source size / sha256 | Embedded FD size / sha256 | Table array off (in FD) | Count |
|---|---|---|---|---|---|
| Orig | `out/Mu-hakios-orig.img` | 1488896 / `82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188` | 3145728 / `b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721` | `0xB070` | **71** |
| Bisect (FD2) | `out/Mu-a71-boot-bisect.img` | **1517568** / `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` | 3145728 / `0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f` | `0xC070` | **71** |
| FD16 (era ref only) | `out/Mu-a71-boot16-fd16.img` | 1564672 / `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a` | 3145728 / `1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d` | `0xC070` | **89** |

Live img sha/size check vs BOOTSEQ1 token (`BOOTSEQ1-STEP2-BISECT=
c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82`, 1517568 B):
**MATCH** — no mismatch headline. FD sha differs orig-vs-bisect
(`b908c665…` vs `0c30ac8a…`) while the descriptor table bytes are identical:
the FD2-era delta lives outside the descriptor table (R01–R07 rows, below).
Array offset shifted +`0x1000` (`0xB070`→`0xC070`, same shift as FD16);
entry order/names unchanged (sequence-equal, verified).

Canonical table bytes = the 72 B records concatenated in table order;
sha256(orig table)=`7430425217f8eda604c704ff29e00adefea470ccc55f75e5cb61b0d2dafb9c1e`,
sha256(bisect table)=`7430425217f8eda604c704ff29e00adefea470ccc55f75e5cb61b0d2dafb9c1e`
(identical), sha256(FD16 table)=`71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb`.
Full parsed bisect list (name/addr/len/all fields/offset):
`logs/phase-memmapfd2-parse.log`.

## Parser method (quoted from MEMMAP1-AUDIT.md)

> Reused descriptor-parse method from prior FD audits (`scripts/test-fd12build.py:75-87`,
> identical in `scripts/test-fd16build.py:73-85`): find `b"SEC DEBUG/LOG\x00"`, then
> stride `0x48=72` B records: `name[32]` NUL-terminated ASCII, `<QQ` Address/Length
> at +32/+40, stop on empty name or zero length. Extended here (this lane) with the
> remaining struct fields per `Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h`
> (`EFI_MEMORY_REGION_DESCRIPTOR`: Name[32], Address, Length, HobOption,
> ResourceType, ResourceAttribute, MemoryType, ArmAttributes): five `<I` at +48
> (HobOption, ResourceType, ResourceAttribute, MemoryType, ArmAttributes) + 4 B zero
> pad at +68 (pad==0 for all 160 records, verified).

Same extension reused verbatim in `scripts/test-memmapfd2.py` (pad==0 verified
for all 71 bisect records; type maps per MEMMAP1: HobOption 1=AddMem;
ResourceType 0=SYS_MEM, 5=MEM_RES; MemoryType 0=Reserv, 4=BsData, 6=RtData,
7=Conv; SYS_MEM_CAP attr `0x703C07`).

## Diff table (tuple multiset on name,addr,len,hob,res,attr,memtype,arm)

Identical entries: **71**. Only-in-orig: **0**. Only-in-bisect: **0**.
Changed (same name, different tuple): **0**. Total diff entries named: **0**.

| Entry | Disposition |
|---|---|
| (none) | No orig-only, bisect-only, or changed descriptor exists. Raw 72 B×71 table bytes equal both sides (table sha above). Attribution of bisect-only/changed entries: vacuous — **UNKNOWN=0**. |

Consistency with HAKIOSDIFF-AUDIT.md: FD2 rows R01–R07 are non-descriptor
rows (SerialPortLib/DeviceBootManagerLib overrides dropped, HakiShim dropped,
ACPI components/payloads swapped); the first descriptor-changing patch is
R08 `a71pkg-memmap-msa` at FD3. A zero descriptor delta at FD2 is exactly the
predicted outcome. BOOTSEQ1 Step2 SAME-HANG therefore cannot be attributed
to any memmap descriptor change in this image — suspects remain R01–R07
(R01 SerialPortLib the only early-capable row) or outside-stack residuals,
per HAKIOSDIFF bisect mapping. Step2 board outcome itself is device evidence,
not claimed here.

## FD16-era presence in bisect (FD2ERA-PRESENT-IN-BISECT)

Each of the 21 FD16-only entries from MEMMAP1 (attribution R-row per
HAKIOSDIFF-AUDIT.md R01–R20) checked as an exact tuple against the bisect
table. Flags: inFD2 = present in bisect FD; inOrig / inFD16 for reference.

| # | FD16-only entry | Range | R-row (first FD) | inFD2 | inOrig | inFD16 |
|---|---|---|---|---|---|---|
| 1 | `DXE Heap` (R18 rename tail) | `0x9A917000+0x012E9000` | R18 (FD10) | NO | NO | YES |
| 2 | `PIL CDSP Heap Tail` | `0x97700000+0x00800000` | R09 (FD3) | NO | NO | YES |
| 3 | `PIL ADSP` | `0x97F00000+0x02800000` | R09 (FD3) | NO | NO | YES |
| 4 | `WLAN MSA` | `0x9A700000+0x00180000` | R08 (FD3) | NO | NO | YES |
| 5 | `PIL NPU` | `0x9A880000+0x00080000` | R09 (FD3) | NO | NO | YES |
| 6 | `PIL IPA FW` | `0x9A900000+0x00010000` | R11 (FD5) | NO | NO | YES |
| 7 | `PIL IPA GSI` | `0x9A910000+0x00005000` | R11 (FD5) | NO | NO | YES |
| 8 | `PIL GPU` | `0x9A915000+0x00002000` | R11 (FD5) | NO | NO | YES |
| 9 | `CDSP SEC` | `0xA4000000+0x00C00000` | R12 (FD5) | NO | NO | YES |
| 10 | `TIMA Region` | `0xB0100000+0x00100000` | R12 (FD5) | NO | NO | YES |
| 11 | `RKP Region` | `0xB0200000+0x00200000` | R12 (FD5) | NO | NO | YES |
| 12 | `Modem Shared` | `0xBA000000+0x06000000` | R12 (FD5) | NO | NO | YES |
| 13 | `Camera Mem` | `0xC2000000+0x25800000` | R12 (FD5) | NO | NO | YES |
| 14 | `SEC DEBUG RDX` | `0x100000000+0x05900000` | R12 (FD5) | NO | NO | YES |
| 15 | `DRAM Above Kernel` seg 1/5 | `0xA2B00000+0x01500000` | R12 (FD5) | NO | NO | YES |
| 16 | `DRAM Above Kernel` seg 2/5 | `0xA4C00000+0x0B500000` | R12 (FD5) | NO | NO | YES |
| 17 | `DRAM Above Kernel` seg 3/5 | `0xB0400000+0x09C00000` | R12 (FD5) | NO | NO | YES |
| 18 | `DRAM Above Kernel` seg 4/5 | `0xC0000000+0x02000000` | R12 (FD5) | NO | NO | YES |
| 19 | `DRAM Above Kernel` seg 5/5 | `0xE7800000+0x08800000` | R12 (FD5) | NO | NO | YES |
| 20 | `DRAM Above Payload` seg 1/2 | `0xF4000000+0x0C000000` | R12 (FD5) | NO | NO | YES |
| 21 | `DRAM Above Payload` seg 2/2 | `0x105900000+0xF7200000` | R12 (FD5) | NO | NO | YES |

Era summary: R08 present-in-FD2 = 0/1, R09 = 0/3, R11 = 0/3, R12 = 0/13,
R18 = 0/1. `FD2ERA-PRESENT-IN-BISECT` = **none** (empty list). Intermediate
forms also absent: no `DXE Heap Upper` name or token in bisect (count 0),
no `PIL CDSP Heap Tail` carve inside the pristine heap extent, unsplit
`DRAM Above Kernel 0xA2B00000+0x4D500000` / `DRAM Above Payload
0xF4000000+0x108B00000` retained verbatim. All 21 arrive FD3-or-later.

## Heap deep-check

Parsed bisect DXE Heap entry, exact fields (name field bytes `"DXE Heap\0…"`):

| Field | Orig (idx 10, FD off `0xB340`) | Bisect (idx 10, FD off `0xC340`) | FD16 (idx 28, FD off `0xC850`) |
|---|---|---|---|
| Address / Length | `0x97700000` / `0x04500000` | `0x97700000` / `0x04500000` | `0x9A917000` / `0x012E9000` |
| HobOption / ResourceType | 1 AddMem / 0 SYS_MEM | 1 AddMem / 0 SYS_MEM | 1 AddMem / 0 SYS_MEM |
| ResourceAttribute | `0x703C07` (SYS_MEM_CAP) | `0x703C07` (SYS_MEM_CAP) | `0x703C07` (SYS_MEM_CAP) |
| MemoryType / ArmAttr | 7 Conv / 1 WRITE_BACK_XN | 7 Conv / 1 WRITE_BACK_XN | 7 Conv / 1 WRITE_BACK_XN |
| Pad (+68) | `00000000` | `00000000` | `00000000` |

Raw 72 B heap record byte-identical orig-vs-bisect. Token counts in bisect
full FD (`logs/phase-memmapfd2-parse.log`): `b"DXE Heap"` = 3 (SEC constant
`0xA810`, failure-log string `0xB432`, descriptor `0xC340`);
`b"DXE Heap\x00"` = 2; `b"DXE Heap Upper"` = 0; `b"DXE_Heap"` = 1 (`0xA800`).
SEC name lookup finds the single pristine Conv segment in bisect — the
R09-mode lookup failure (no `DXE Heap` descriptor) has **not** occurred at
FD2; it would require the FD3 R08+R09 sequence.

## Margins (recomputed from parsed bisect table; identical to orig)

Cap: `MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128` (MemoryMapLib.h).
Bisect 71/128 (margin 57). Conv total `0x15A62C000`; SYS_MEM+Conv
`0x15A500000`; by-type counts Reserv 10 / Conv 6 / BsData 7 / RtData 3 /
MmIO 45 — all equal to orig (MEMMAP1). Largest contiguous hole identical:
`0x183B0000..0x62600000`, size `0x4A250000`.

Overlaps — same sorted-by-address running-max-end scan as MEMMAP1
(`logs/phase-memmapfd2-parse.log`): exact 4 pairs, identical in orig,
bisect, and FD16 (all pre-existing pristine device-region pairs):

| Pair (earlier, later) | Overlap size |
|---|---|
| `GPU_CC` / `GPU_CPR` | `0x6000` |
| `MDSS` / `DISP_CC` | `0x34000` |
| `IMEM Base` / `IMEM Cookie Base` | `0x1000` |
| `QTIMER` / `APSS_WDT_TMR1` | `0x100000` |

No other overlaps; none involves a SYS_MEM/AddMem descriptor.
Token: `OVERLAPS-4-PRISTINE-UNCHANGED`.

## Harness

`scripts/test-memmapfd2.py` (stdlib): live re-parse of orig/bisect (and FD16
for era reference) `out/` images (read-only, ≤30 s) — pinned img/FD sha+size
(bisect 1517568 / `c4ff708b…`), counts 71/71/89, table-raw sha256 all sides,
bisect DXE Heap exact (idx 10, off `0xC340`, fields), token counts
(Heap=3, Heap0=2, Upper=0, `DXE_Heap`=1), diff counts (71 common / 0 / 0 /
UNKNOWN=0), raw-table equality, margins (Conv totals, largest hole, cap 57),
overlap proof (exact 4-pair set all sides), era proof (21 FD16-only tuples
absent in bisect; R08/R09/R11/R12 carve names absent), audit tokens.
Seed `--seed`: bisect embedded FD copied to `tmp/phase-memmapfd2/`, heap
name byte flipped (`DXE Heap`→`DXE Heaq`; token count 3→2, parsed heap
absent), seeded verify must FAIL rc1; production untouched, seed removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-memmapfd2.py` | PASS rc0 (pre-seed, scratch present) | `logs/phase-memmapfd2-harness.log` |
| `python3 scripts/test-memmapfd2.py --seed` | FAIL as required rc1 | `logs/phase-memmapfd2-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-memmapfd2-harness-postclean.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-memmapfd2-seed-postclean.log` |

Read-only discipline: sha256 of orig/bisect/FD16 `out/*.img` taken before
parsing (`logs/phase-memmapfd2-hash.log` BEFORE section) and re-verified
after all runs (AFTER section, same file); `out/` files never written.
Cleanup: `tmp/phase-memmapfd2/` deleted entirely at end, verified absent
(`logs/phase-memmapfd2-cleanup.log`). Deliverables ONLY: this audit,
`scripts/test-memmapfd2.py`, `logs/phase-memmapfd2-*.log`.
