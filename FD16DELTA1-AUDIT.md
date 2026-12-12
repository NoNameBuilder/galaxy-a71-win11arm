# FD16DELTA1-AUDIT — FD15→FD16 byte delta proof

Verdict: **DELTA-NAMED** — unexplained_regions=5, unexplained_bytes=13.
All other differing bytes classified (a) trace removal/code effects,
(b) RSDS/PDB GUID cascade, (c) LZMA compressed-region cascade.
Evidence log: `logs/phase-fd16delta-analysis.log` (plus probe1–8 logs).

## Extraction proof (live, FD12BUILD method)

- boot15 img `out/Mu-a71-boot15-fd15.img`: 1564672 B, sha256
  `d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed`
  (matches FD15BUILD-AUDIT). boot16 img `out/Mu-a71-boot16-fd16.img`:
  1564672 B, sha256
  `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a`
  (matches FD16BUILD-AUDIT). Header `ANDROID!` v1 both; gzip kernel
  at 2048, size field @8, EOF true both.
- Plain = BootShim 464 B + FD 3145728 B. Shim sha256
  `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd`,
  byte-identical both. Extracted FD sha256: FD15
  `9d5cf2e455a7e1f07b32208293245c763fde8f988ebe49b7329324d558815013`,
  FD16 `1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d`
  — both equal audit FD shas. No mismatch STOP.
- Outer FV `_FVH` @raw+0x28, FvLength 0x300000. FFS file @0x48 size
  0x79fb8 (identical both; Sec TE image) + compressed file @0x7a000.
- Inner FVMAIN: LZMA FORMAT_ALONE @raw `0x7a030` both; consumed
  FD15 0x115ac8 (end 0x18faf8), FD16 0x115aa5 (end 0x18fad5), Δ−0x23.
  Decompressed 9232392 B both; inner sha256 FD15
  `18bb2d4c3aa36ef713602bc685ba5e5c5ab6600cc292585c27f5fee438cb6055`,
  FD16 `a6a29c24b164fa028cc16e9bc598d7b296e624acda6e93ffc7ac6842f12bc270`.
  Inner FV `_FVH` @inner+0x30 (FV starts inner+8), FvLength 0x8ce000.
  Inner FV is **uncompressed** (45 PE images, MZ offsets identical
  both), so DxeCore module bytes diff directly.

## Diff totals (gap≤64 B merge)

- Raw FD: 1162705 differing bytes, 28 regions.
- Inner (decompressed FVMAIN): 118851 differing bytes, 70 regions.

## Trace T01–T07 (class a)

FD15-only, absent FD16 raw+inner (byte-search both):

| Tok | FD15 raw | FD15 inner | FD16 |
|-----|----------|------------|------|
| T01 SEC heap-found | 0xb328 | — | absent |
| T02 SEC DxeCore-load start | 0xb1f0 | — | absent |
| T03 SEC DxeCore-load end | 0xb340 | — | absent |
| T04 DxeCore entry | — | 0x1f26c | absent |
| T05 GCD init start | — | 0x1feb4 | absent |
| T06 GCD add-loop end | — | 0x1fa6c | absent |
| T07 pre-MemoryBaseAddress | — | 0x1fedc | absent |

## Raw region classification (28)

| Region | Bytes | Class | Evidence |
|--------|-------|-------|----------|
| 0x178–0x1b1 | 4 | a | TE header (TE@0x158): .text vsize 0x7bdc→0x7ba8 (Δ−0x34), .rdata vsize 0x1d58→0x1cf8 (Δ−0x60) |
| 0x2094–0x21b8 | 13 | a | Sec .text code realign after T01–T03 removal |
| 0x2214–0x2224 | 2 | a | Sec .text BL-offset shifts |
| 0x2294–0x9bdb | 28291 | a | Sec .text bulk realign (trace code deleted, imagebase-shifted) |
| 0xa72e–0xa733 | 6 | **d U1** | see below |
| 0xab60–0xabb4 | 62 | a+**d U2** | `__TIME__` string + string-table shift from T-removal |
| 0xb1f0–0xbd57 | 2657 | a+b | T01/T02/T03 literals deleted; Sec.pdb RSDS @0xb904→0xb8a4 (shift −0x60), GUID 8B + path digit |
| 0xc008–0xc068 | 13 | a | .data pointer table, Δ−0x34 entries |
| 0xe350–0xe358 | 2 | a | .data pointer, Δ−0x34 |
| 0xf004–0xf22d | 165 | a | .pdata/.data tables, size/offset shrinks |
| 0x76028 … 0x767a8 | 19 (16 regs) | a | BL thunk stubs: target 0x49d0→0x499c (Δ−0x34) after Sec .text shrink; words `97fe3a6a`→`97fe3a5d` etc., stride 0x80 |
| 0x7a010–0x7a018 | 3 | c | Compressed-FV FFS header @0x7a000: size24 0x115af8→0x115ad5 (Δ−0x23=35) |
| 0x7a597–0x18faf7 | 1131469 | c | LZMA cascade bounded: stream @0x7a030, consumed 0x115ac8/0x115aa5; first diff 0x567 B into stream |

## Inner region classification (70)

- DxeCore PE0 block 0x67c–0x27c29 (24 regions, 118462 B incl. rec0):
  class (a)+(b). PE @inner 0x54c MZ / 0x5c4 PE; .text vsize
  0x1aba0→0x1ab5c (Δ−0x44), .rdata vsize 0x7f2c→0x7eac (Δ−0x80).
  Contains T04–T07 literals at 0x1f26c/0x1fa6c/0x1feb4/0x1fedc
  (FD15 only) and region 0x1f26c–0x24477 (19688 B) string/code realign.
  Module file bounds unchanged ([0x194c..0x2454c] sections); MZ offsets
  of all 45 PEs identical both — pure in-module shrink, no resize.
- RSDS records (class b): 45 records both inner. 44 differ exactly at
  record offsets 4–11 (GUID first 8 B) + offset 72 (PDB path scratch
  digit `phase-fd15build`→`phase-fd16build`); path otherwise identical,
  lengths identical. rec43 `ufpdevicefw.pdb` @0x7f0d94 identical.
  rec27 `A71KeysDxe.pdb` differs in 8 B (one GUID byte coincidentally
  equal). Later RSDS regions: 43 × len-69 gap64 regions (42×9 B + 1×8 B
  = 386 B), first @0x3c708. rec0 DxeCore RSDS @0x23420→0x233a0
  (shift −0x80 = .rdata shrink).
- Singles class (d): U3–U5 below (3×1 B).
- 24 + 43 + 3 = 70 regions ✔; 118462 + 386 + 3 = 118851 ✔.

## Unexplained regions (d) — named findings

unexplained_regions=5, unexplained_bytes=13 (6+4+3).

| ID | Where | FD15→FD16 | Heads |
|----|-------|-----------|-------|
| U1 | raw 0xa72e–0xa733 (Sec .rdata, TE-relative 0x72e) | `f2f2f2f2f2f2`→`eeeeeeeeeeee` (6 B) | 15:`f2f2f2f2f2f2 1775` 16:`eeeeeeeeeeee 1775` — byte table consumed by loop @raw 0x3658 (ADRP 0xa000 + ADD 0x72a); caller shifted −0x24 in FD16, table semantics unidentified |
| U2 | raw 0xab60 (`__TIME__`, date `Dec 12 2026` @0xab40 both) | `13:09:04`@0xab60 → `13:12:30`@0xaba8 (4 chars differ) | 15:`31333a30393a3034` 16:`4c6576656c203c3d` (shifted string) — build clock, not trace/GUID/LZMA |
| U3 | inner 0x607504 (PE31 BdsDxe `__FILE__` path) | 0x35 `5`→0x36 `6` | ctx `…/tmp/phase-fd15build/uefi/Common/Mu/MsGraphi…` |
| U4 | inner 0x77f264 (PE41 MsBootPolicy `__FILE__` path) | 0x35→0x36 | same ctx |
| U5 | inner 0x854bf0 (PE44 MassStorage `__FILE__` path) | 0x35→0x36 | same ctx |

U3–U5 digit is the build-scratch-dir rename (`phase-fd15build`→
`phase-fd16build`, 47 occurrences inner each FD) — explained as build
provenance but outside spec classes (a)/(b)/(c), hence named (d).
Same digit inside RSDS paths (offset 72) counted under (b) record
pattern, not double-counted.

## descriptor table + heap (both raw FDs)

Array at raw 0xc070 both (`SEC DEBUG/LOG` anchor), stride 0x48:
count **89** name/addr/size triples — **identical both**
(0 differing triples). Heap: `DXE Heap` 0x9A917000 + 0x012E9000 ×1
in each FD, addr/size identical.

## CNT tokens (from FD15BUILD/FD16BUILD audits + el3-cnt-enable.patch)

ASCII `cnthctl_el2` / `cntfrq_el0` / `19200000`: absent raw+inner both
(compiled to opcodes, expected — not a finding). Binary u32 literal
19200000 (`00f82401` LE): raw exactly once each @**0x73030**, window
0x73000–0x73040 byte-identical both (words `d5384240 f100201f 54000081
d53ce101 b2400421 d51ce101 d53be000 b5000060 58000080 d51be000 d65f03c0
00000000 0124f800`). Inner has 113 coincidental `00f82401` in each,
same first hit 0x93f94 (not CNT evidence alone; raw hit is the
discriminator).

## merged9 AML

`acpi/merged9/a71-merged9.aml`: 16327 B, sha256
`801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc`,
sig `DSDT`. Absent raw both (compressed). Located inner both @
**0x6c8850**, full 16327 B slice byte-equal to file, length field
16327; inside PE37 AcpiPlatform (MZ @0x6b6bcc) — FV evidence, not faked.

## Verdict

**DELTA-NAMED**: raw 1162705 B / 28 regions and inner 118851 B / 70
regions fully accounted by (a) T01–T07 trace removal + code realign,
(b) 44 RSDS GUID-8B (+path-scratch-digit) records, (c) one bounded
LZMA cascade 0x7a597-0x18faf7 (1131469 B, Δ35 B consumed), except
unexplained_regions=5 / unexplained_bytes=13 above (U1 0xa72e blob,
U2 `13:09:04`→`13:12:30` build time, U3–U5 scratch-path `__FILE__`
single bytes). Descriptor 89 triples identical, heap ×1 both, CNT
u32 @0x73030 both, AML inner @0x6c8850 both — no other delta.
Harness: `scripts/test-fd16delta1.py`.
