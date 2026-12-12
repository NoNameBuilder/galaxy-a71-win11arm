# FD17DESC1 audit — FD17 FD descriptors vs FD16 89-desc table (Step3 presort)

Lane FD17DESC1 (LIGHT, read-only). Host-only static parse, Python stdlib,
`nice -n 10`, ≤30 s/run. No builds, no QEMU/emulation, no device/flash.
Scratch only `tmp/phase-fd17desc1/` (extracted FD17 FD there during parse,
deleted at end, verified absent). Logs: `logs/phase-fd17desc1-*.log`.
`out/*.img` read-only (sha spot before/after in `logs/phase-fd17desc1-hash.log`
and inside harness; never written).

**VERDICT: `FD17DESC-IDENTICAL-FD16`** — hakios-based FD17 reproduces the
FD16 memory map descriptor-for-descriptor. Boot priority note: FD17PREP1
already wired `out/Mu-hakios-fd17.img` as flash-gate entry 17
(`scripts/flash-a71-boot.sh` sha `f94d20ee2c32472d3728c81a8bff916562c42c96bf29914bf8eecb3166ef4b3d`;
context only, not re-edited here), so this identical memmap removes the
descriptor-delta objection to Step3 substitution of FD17 for FD16.

**Mismatch headline: none.** Live FD17 img/FD size+sha match every pinned
token in FD17HAKIOS1-AUDIT.md (see table below; actuals govern, all agreed).

## FD identities + extraction

Extraction method (per HAKIOSORIG1 / MEMMAP1 embedded-verify, quoted):
Android boot header v1, kernel at offset 2048, gzip
(`zlib.decompressobj(31)`) stops at gzip EOF, plain = 464 B BootShim +
3145728 B FD. Orig/FD17/FD16 gzip unused tail = 388050 B DTB.

| Side | Source (read-only) | Source size / sha256 | Embedded FD size / sha256 | Kernel size | Table array off (in FD) | Count |
|---|---|---|---|---|---|---|
| FD17 | `out/Mu-hakios-fd17.img` | 1564672 / `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56` | 3145728 / `1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c` | 1559184 | `0xC070` | **89** |
| FD16 | `out/Mu-a71-boot16-fd16.img` | 1564672 / `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a` | 3145728 / `1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d` | 1559078 | `0xC070` | **89** |
| Orig (context) | `out/Mu-hakios-orig.img` | 1488896 / `82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188` | 3145728 / `b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721` | 1483259 | `0xB070` | 71 |

FD17 img 1564672B sha `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56`
verified live (equals FD17HAKIOS1 pin). FD17 FD extracted to scratch
`tmp/phase-fd17desc1/fd17-embedded.fd` (3145728 B, sha
`1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c`, byte-equal
to pinned FD17 FD; BootShim 464 B sha
`3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd` both sides).
Full parsed FD17 list (89 rows: idx/off/name/addr/len/all fields) +
FD17/FD16/orig identity lines: `logs/phase-fd17desc1-parse.log`.

## Parser method (MEMMAP1, quoted)

Reused descriptor-parse method from prior FD audits
(`scripts/test-fd12build.py:75-87`, identical in `scripts/test-fd16build.py:73-85`):
find `b"SEC DEBUG/LOG\x00"`, then stride `0x48=72` B records: `name[32]`
NUL-terminated ASCII, `<QQ` Address/Length at +32/+40, stop on empty name
or zero length. Extended here (MEMMAP1) with the remaining struct fields
per `Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h`
(`EFI_MEMORY_REGION_DESCRIPTOR`: Name[32], Address, Length, HobOption,
ResourceType, ResourceAttribute, MemoryType, ArmAttributes): five `<I` at
+48 (HobOption, ResourceType, ResourceAttribute, MemoryType, ArmAttributes)
+ 4 B zero pad at +68 (pad==0 for all records, verified FD17+FD16+orig).
Canonical table bytes = the 72 B records concatenated in table order.

## Parse results (FD17)

- Descriptor count: **89** (`count 89`), array off `0xC070` in FD.
- Canonical table sha256:
  sha256(FD17 table)=`71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb`
  — byte-identical to the FD16 table sha pinned in MEMMAP1
  (sha256(FD16 table)=same `71271130…e7eb`; orig context table
  `7430425217f8eda604c704ff29e00adefea470ccc55f75e5cb61b0d2dafb9c1e`).
- Heap entry exact (idx 28, FD off `0xC850`, pad `00000000`):
  `{"DXE Heap", 0x9A917000, 0x012E9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN}`
  i.e. Address/Length `0x9A917000`/`0x012E9000`, HobOption 1 AddMem,
  ResourceType 0 SYS_MEM, ResourceAttribute `0x703C07` (SYS_MEM_CAP),
  MemoryType 7 Conv, ArmAttributes 1 WRITE_BACK_XN. Matches expected
  `0x9A917000+0x012E9000` and FD16 exactly (actual governs; agreed).
  Parsed `DXE Heap` x1, `DXE Heap Upper` x0 (raw tokens in FD17 FD:
  `DXE Heap`=3, `DXE Heap\x00`=2, `DXE Heap Upper`=0, `WLAN MSA`=1).
- Pads zero for all 89 records; cap margin 128−89 = 39 (both sides);
  Conv (memtype 7) length total `0x125415000` (both sides).

## Diff vs FD16 (tuple multiset on name,addr,len,hob,res,attr,memtype,arm)

| Class | Count |
|---|---|
| Identical (common) | **89** (`common=89`) |
| FD17-only | **0** (`only_fd17=0`) |
| FD16-only | **0** (`only_fd16=0`) |
| Changed entries (same name, different base/size/fields) | **0** |
| UNKNOWN attribution | **0** (`UNKNOWN=0`) |

Order and raw 72 B records are also identical in sequence
(`raw_order_same=True`): the FD17 table array bytes equal the FD16 table
array bytes, not merely the same multiset. Diff detail (incl. empty
only-lists): `logs/phase-fd17desc1-parse.log`.

Attribution via MEMMAP1 R-rows: with zero diff entries there is nothing
unattributed (`UNKNOWN=0`). Inherited attribution verified live by
re-diffing FD17 vs orig: common=68, only_fd17=21, only_orig=3 — exactly
the MEMMAP1 FD16-vs-orig delta, so the 21 FD17 entries absent from orig
carry the MEMMAP1 attribution unchanged: **R08=1** (`WLAN MSA`),
**R09=3** (PIL CDSP Heap Tail / PIL ADSP / PIL NPU), **R11=3**
(PIL IPA FW / PIL IPA GSI / PIL GPU), **R12=13** (6 Reserv carves +
7 Conv segments incl. same-name shrunk DRAM Above Kernel/Payload),
**R18=1** (`DXE Heap` rename, range `0x9A917000+0x012E9000`).
R10/R19 comment-only negatives remain correctly absent (MEMMAP1).

## Overlaps (sorted-by-address running-max-end scan)

Exact pairs in FD17: **4**, identical set+sizes in FD16
(`OVERLAPS-4-PRISTINE-UNCHANGED`, pristine-4 confirmed live):

| Pair (earlier, later) | Overlap size | FD17 / FD16 |
|---|---|---|
| `GPU_CC` / `GPU_CPR` | `0x6000` | both |
| `MDSS` / `DISP_CC` | `0x34000` | both |
| `IMEM Base` / `IMEM Cookie Base` | `0x1000` | both |
| `QTIMER` / `APSS_WDT_TMR1` | `0x100000` | both |

No other overlaps; none introduced or removed by FD17 vs FD16; none
involves a SYS_MEM/AddMem descriptor (all 4 are pristine device pairs).

## Harness

`scripts/test-fd17desc1.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-parse of FD17+FD16 (+orig context) embedded FDs read-only — pinned
img/FD sha+size (1564672 / 3145728), counts 89/89/71, array offs,
canonical table shas, DXE Heap exact fields idx28/off `0xC850`, token
counts, diff counts (`common=89` / `only_fd17=0` / `only_fd16=0` /
`UNKNOWN=0`; fd17-vs-orig 68/21/3 with R08=1 R09=3 R11=3 R12=13 R18=1),
order/raw identity, Conv total, 128-cap margin, exact overlap set+sizes,
audit tokens, in-run img hash stability. Seed `--seed`: FD17 embedded FD
copied to `tmp/phase-fd17desc1/seed-fd17.fd`, heap name byte flipped
(`DXE Heap`→`DXE Heaq` at descriptor off), seeded verify must FAIL rc1
(heap parsed absent + FD/table sha differ); production img untouched,
seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-fd17desc1.py` | PASS rc0 (pre-cleanup, scratch FD present) | `logs/phase-fd17desc1-harness.log` |
| `python3 scripts/test-fd17desc1.py --seed` | FAIL as required rc1 | `logs/phase-fd17desc1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-fd17desc1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-fd17desc1-seed-postcleanup.log` |

Cleanup: `tmp/phase-fd17desc1/` deleted entirely at end, verified absent
(`logs/phase-fd17desc1-cleanup.log`, written after deletion; harness
post-cleanup runs above executed after deletion too). Deliverables ONLY:
this audit, `scripts/test-fd17desc1.py`, `logs/phase-fd17desc1-*.log`.
No other files changed; no flash/device test performed (memmap presort
evidence only, not hardware proof).
