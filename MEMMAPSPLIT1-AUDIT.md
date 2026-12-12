# MEMMAPSPLIT1 audit — descriptor-parse of three Step4 split images vs FD16 table

Lane MEMMAPSPLIT1 (descriptor parse only; BOOTIMG1 hash/embed lane and
FD2BIN1 bisect binary are parallel lanes, not duplicated here).
Host-only static parse, Python stdlib, `nice -n 10`. No builds, no QEMU,
no device/flash. Scratch only `tmp/phase-memmapsplits1/` (deleted at end,
verified absent). Logs: `logs/phase-memmapsplits1-*.log`.
Read-only on `out/` (hash spot before parse, pinned re-check in harness).

**VERDICT: `MEMMAPSPLIT-NAMED`** — per-revert removed-entry tables named
below. Counts (actuals): FD16 89, r08rev 88, r11rev 86, r09rev 87.
All three image sha256+size MATCH the BOOTSEQ1-AUDIT.md tokens exactly
(headline: no sha mismatch). Removed-outright entries attribute exactly
as expected by revert name: **R08=1** (WLAN MSA), **R11=3** (PIL IPA FW /
PIL IPA GSI / PIL GPU), **R09=3** (PIL CDSP Heap Tail / PIL ADSP /
PIL NPU), UNKNOWN=0. Companion changes are not pure deletions: each revert
also changes/expands/shifts neighbouring tuples (named per revert below;
actuals govern over the naive "pure removal" expectation). Heap:
r08rev heap tuple byte-identical to FD16; r11rev `DXE Heap` expanded to
the pre-R11 tail; r09rev SEC-resolved `DXE Heap` is the low R08-era
segment with a separate `DXE Heap Upper` (see Heap section).
Overlaps: `OVERLAPS-4-PRISTINE-UNCHANGED` — exact same 4 pristine pairs
in FD16 and in all three splits, none introduced.

## Image / FD identities (live, read-only)

| Side | Source (read-only) | Img size / sha256 vs BOOTSEQ1 | Embedded FD size / sha256 | Table array off (in FD) | Count | Table sha256 (72 B records concatenated) |
|---|---|---|---|---|---|---|
| FD16 ref | `out/Mu-a71-boot16-fd16.img` | 1564672 / `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a` MATCH | 3145728 / `1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d` | `0xC070` | **89** | `71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb` |
| r08rev | `out/Mu-a71-boot-r08rev.img` | 1564672 / `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb` MATCH | 3145728 / `676167cc503ae2de423cfbf50302fa9979af5c93dbee4821c0c2d0b3e680a1a3` | `0xC070` | **88** | `e8f64df9ff0c284a45a21db46cad601f71d2c5fdc09b45d3d1ec7bdd581796cf` |
| r11rev | `out/Mu-a71-boot-r11rev.img` | 1564672 / `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b` MATCH | 3145728 / `001cf95bd2ed1cbc4c4d69ad8ae94a3b0e1aa736720daad37a90a4346d25753e` | `0xC070` | **86** | `958ccc58f5f1e3deed4adb161071b244e76e799652f5d4cd3bbd8072f1b35636` |
| r09rev | `out/Mu-a71-boot-r09rev.img` | 1564672 / `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` MATCH | 3145728 / `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` | `0xC070` | **87** | `4d29ea46bf0941b4782baa29e1ff29429316b6d974b02735cf726d791d22497a` |

All three split images exist (none MISSING) and all three MATCH their
BOOTSEQ1 tokens `7518706f…8bb` (r08rev), `cacbb7ad…4b` (r11rev),
`10cd638f…9dd0d` (r09rev) on both sha256 and size 1564672 B. No sha
mismatch headline for BOOTSEQ1. Extraction per side: gzip EOF reached,
unused tail 388050 B DTB, plain = 464 B BootShim + 3145728 B FD (same
shape as FD16 reference in MEMMAP1). Cap margins vs
`MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128`: FD16 39, r08rev 40,
r11rev 42, r09rev 41 — no cap breach.

## Parser method (quoted from MEMMAP1-AUDIT.md)

Extraction method (per HAKIOSORIG1-AUDIT.md embedded-verify): Android boot
header v1, kernel at offset 2048, gzip (`zlib.decompressobj(31)`) stops at
gzip EOF, plain = 464 B BootShim + 3145728 B FD. Orig gzip unused tail =
388050 B DTB. (MEMMAP1-AUDIT.md, FD identities)

Reused descriptor-parse method from prior FD audits
(`scripts/test-fd12build.py:75-87`, identical in
`scripts/test-fd16build.py:73-85`): find `b"SEC DEBUG/LOG\x00"`, then
stride `0x48=72` B records: `name[32]` NUL-terminated ASCII, `<QQ`
Address/Length at +32/+40, stop on empty name or zero length. Extended
here (this lane) with the remaining struct fields per
`Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h`
(`EFI_MEMORY_REGION_DESCRIPTOR`: Name[32], Address, Length, HobOption,
ResourceType, ResourceAttribute, MemoryType, ArmAttributes): five `<I`
at +48 (HobOption, ResourceType, ResourceAttribute, MemoryType,
ArmAttributes) + 4 B zero pad at +68 (pad==0 for all 160 records,
verified). (MEMMAP1-AUDIT.md, Parser method; pad==0 re-verified this lane
for all 89+88+86+87 records.)

Canonical table bytes = the 72 B records concatenated in table order;
sha256 over that concatenation is the "Table sha256" column above.
Diff method: tuple multiset on (name, addr, len, hob, res, attr, memtype,
arm) per MEMMAP1 (Counter difference, both directions). "Removed
outright" below = FD16-only tuple whose name has no split-only tuple;
"changed" = same name present in split with a different tuple.
Full parsed lists/diffs: `logs/phase-memmapsplits1-parse.log`.

Field shorthand for heap-cluster rows (all rows below):
Reserv rows carry `1 AddMem / 5 MEM_RESERVED / 0x703C07 SYS_MEM_CAP /
0 Reserv / 1 WRITE_BACK_XN`; Conv rows carry
`1 AddMem / 0 SYS_MEM / 0x703C07 SYS_MEM_CAP / 7 Conv / 1 WRITE_BACK_XN`;
pad `00000000` both (72 B record). FD16 heap-cluster indices 21–28
(off `0xC658`–`0xC850`, array `0xC070`): PIL CDSP Heap Tail (21),
PIL ADSP (22), WLAN MSA (23), PIL NPU (24), PIL IPA FW (25),
PIL IPA GSI (26), PIL GPU (27), DXE Heap (28).

## Diff vs FD16 (per revert)

### r08rev (88 desc): common 87, FD16-only 2, split-only 1

| Disposition | Entry | Range (FD16 → r08rev) | Attribution |
|---|---|---|---|
| Removed outright (1) | `WLAN MSA` | `0x9A700000+0x00180000` Reserv (gone) | **R08** `a71pkg-memmap-msa` — R08=1 ✓ |
| Changed/expanded (1) | `PIL ADSP` | `0x97F00000+0x02800000` → `0x97F00000+0x02980000` Reserv (len +`0x00180000`, end `0x9A880000` = PIL NPU start; absorbs the ex-WLAN gap) | companion of R08 removal (same name, tuple changed, not removed) |

No other added/changed entries. Heap tuple unchanged (see Heap).

### r11rev (86 desc): common 85, FD16-only 4, split-only 1

| Disposition | Entry | Range (FD16 → r11rev) | Attribution |
|---|---|---|---|
| Removed outright (3) | `PIL IPA FW` | `0x9A900000+0x00010000` Reserv (gone) | **R11** `a71pkg-memmap-reserved` |
| Removed outright | `PIL IPA GSI` | `0x9A910000+0x00005000` Reserv (gone) | **R11** |
| Removed outright | `PIL GPU` | `0x9A915000+0x00002000` Reserv (gone) | **R11** — R11=3 ✓ |
| Changed/expanded (1) | `DXE Heap` | `0x9A917000+0x012E9000` → `0x9A900000+0x01300000` Conv (start −`0x17000`, len +`0x17000`, end `0x9BC00000` unchanged; = pre-R11 tail range of HAKIOSDIFF R11 row, final-named `DXE Heap` per R18) | companion of R11 removal (same name, tuple changed) |

No other added/changed entries. PIL NPU now ends exactly at the heap
start (`0x9A880000+0x00080000` → `0x9A900000`).

### r09rev (87 desc): common 82, FD16-only 7, split-only 5

| Disposition | Entry | Range (FD16 → r09rev) | Attribution |
|---|---|---|---|
| Removed outright (3) | `PIL CDSP Heap Tail` | `0x97700000+0x00800000` Reserv (gone) | **R09** `a71pkg-memmap-fwregions` |
| Removed outright | `PIL ADSP` | `0x97F00000+0x02800000` Reserv (gone) | **R09** |
| Removed outright | `PIL NPU` | `0x9A880000+0x00080000` Reserv (gone) | **R09** — R09=3 ✓ |
| Shifted (same len) | `PIL IPA FW` | `0x9A900000+0x00010000` → `0x9A880000+0x00010000` Reserv (addr −`0x20000`, into ex-PIL NPU slot start) | R11 entry re-based without R09 carves (tuple changed, not removed) |
| Shifted | `PIL IPA GSI` | `0x9A910000+0x00005000` → `0x9A890000+0x00005000` Reserv (addr −`0x80000`) | R11 entry re-based (tuple changed) |
| Shifted | `PIL GPU` | `0x9A915000+0x00002000` → `0x9A895000+0x00002000` Reserv (addr −`0x80000`) | R11 entry re-based (tuple changed) |
| Changed (1 name → 2) | `DXE Heap` (FD16) | `0x9A917000+0x012E9000` Conv gone; replaced by `DXE Heap` `0x97700000+0x03000000` Conv (idx 21, R08-era low heap range per HAKIOSDIFF R08 row) **and** `DXE Heap Upper` `0x9A897000+0x012F9000` Conv (idx 26, pre-R18 name retained; end `0x9BC00000` = FD16 heap end) | post-R08 partition restored, R11 carves re-based, R18 rename present only on the low segment |

Unchanged in r09rev: `WLAN MSA` `0x9A700000+0x00180000` Reserv (retained
verbatim, now immediately after the low `DXE Heap`, ends `0x9A880000` =
shifted PIL IPA FW start). The r09rev heap-region partition
`0x97700000..0x9BC00000` is contiguous with no gaps: DXE Heap
(`0x97700000+0x03000000`) → WLAN MSA → PIL IPA FW → PIL IPA GSI →
PIL GPU → DXE Heap Upper (`0x9A897000+0x012F9000`); the ex-R09 ranges
(PIL CDSP Heap Tail / PIL ADSP) are absorbed into the low DXE Heap.
No other added/changed entries.

Attribution summary (removed outright, per MEMMAP1 R-row counts
R08=1/R09=3/R11=3/R12=13/R18=1): r08rev removes exactly the R08 entry,
r11rev exactly the three R11 entries, r09rev exactly the three R09
entries — each verified against the live tuple diff. UNKNOWN=0.
Net counts check: 89−1=88 (r08rev), 89−3=86 (r11rev),
89−3+1=87 (r09rev: −3 R09 outright, DXE Heap split 1→2 (+1), three
shifted R11 tuples replaced 1:1 (0 net) — tuple arithmetic 89−7+5=87).

## Heap deep-check (exact parsed DXE Heap entries)

SEC lookup tokens in each full FD binary (`DXE Heap` substring /
`DXE Heap\0` / `DXE Heap Upper` / `DXE_Heap` counts):

| Side | Tokens (Heap / Heap0 / Upper / DXE_Heap) | `DXE Heap` parsed entry(ies): addr+len, idx, FD off | Fields |
|---|---|---|---|
| FD16 ref | 3 / 2 / 0 / 1 | `0x9A917000+0x012E9000`, idx 28, off `0xC850` | AddMem/SYS_MEM/`0x703C07`/Conv/WRITE_BACK_XN (1,0,`0x703C07`,7,1), pad 0 |
| r08rev | 3 / 2 / 0 / 1 | `0x9A917000+0x012E9000`, idx 27, off `0xC808` — **byte-identical tuple to FD16** | same fields, pad 0 |
| r11rev | 3 / 2 / 0 / 1 | `0x9A900000+0x01300000`, idx 25, off `0xC778` (pre-R11 tail, len +`0x17000` vs FD16) | same fields, pad 0 |
| r09rev | 4 / 2 / 1 / 1 | `DXE Heap` `0x97700000+0x03000000`, idx 21, off `0xC658` (SEC-resolved segment); plus `DXE Heap Upper` `0x9A897000+0x012F9000`, idx 26, off `0xC7C0` (not SEC-resolved by name) | both same Conv fields, pad 0 |

Heap verdict: SEC `LocateMemoryRegionByName("DXE Heap")` finds exactly
one parsed `DXE Heap` Conv descriptor in every split (name/type contract
unchanged; `DXE Heap\0` count = 2, `DXE_Heap` = 1, on all four sides).
The resolved ranges differ per revert: r08rev resolves the FD16 tail
`0x9A917000+0x012E9000` unchanged; r11rev resolves the merged pre-R11
tail `0x9A900000+0x01300000`; r09rev resolves the low R08-era segment
`0x97700000+0x03000000`, with the upper remainder present only under
the non-matching name `DXE Heap Upper` (substr count 4 = SEC constant +
log string + low descriptor + Upper descriptor). For BOOTSEQ Step4
branch reading: r08rev isolates the WLAN MSA removal with heap held
fixed; r11rev isolates the three R11 Reserv carves with the heap tail
re-merged; r09rev is not heap-fixed — it restores the two-segment
post-R08 heap shape (low resolved `DXE Heap`, upper `DXE Heap Upper`).

## Overlaps

Sorted-by-address running-max-end scan (MEMMAP1 method), exact pairs —
**identical in FD16 and in all three splits** (all pre-existing pristine
device-region pairs, none introduced/removed by any revert):

| Pair (earlier, later) | Overlap size | Sides |
|---|---|---|
| `GPU_CC` / `GPU_CPR` | `0x6000` | FD16 + r08rev + r11rev + r09rev |
| `MDSS` / `DISP_CC` | `0x34000` | FD16 + r08rev + r11rev + r09rev |
| `IMEM Base` / `IMEM Cookie Base` | `0x1000` | FD16 + r08rev + r11rev + r09rev |
| `QTIMER` / `APSS_WDT_TMR1` | `0x100000` | FD16 + r08rev + r11rev + r09rev |

Token: `OVERLAPS-4-PRISTINE-UNCHANGED` (4 pairs per split, actuals).

## Harness

`scripts/test-memmapsplits1.py` (stdlib): live re-parse of all three
split images + FD16 reference (read-only, ≤30 s) — pinned img/FD/table
sha+size vs BOOTSEQ1/MEMMAP1 tokens, counts 88/86/87 (FD16 89),
array off `0xC070`, pads zero, token counts per side (r09rev Upper=1),
`DXE Heap`(+Upper) entries exact (addr/len/fields/idx/off), tuple diffs
vs FD16 (common 87/85/82, exact FD16-only and split-only tuple sets),
removed-outright attribution R08=1/R11=3/R09=3, cap-128 margins,
exact 4-pair overlap set per side, audit tokens. Seed `--seed`: r09rev
embedded FD copied to `tmp/phase-memmapsplits1/`, heap name byte flipped
(`DXE Heap`→`DXE Heaq` at the low descriptor), seeded verify must FAIL
rc1; production untouched, seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-memmapsplits1.py` | PASS rc0 (pre-seed, scratch present) | `logs/phase-memmapsplits1-harness.log` |
| `python3 scripts/test-memmapsplits1.py --seed` | FAIL as required rc1 | `logs/phase-memmapsplits1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-memmapsplits1-harness-postclean.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-memmapsplits1-seed-postclean.log` |

Read-only discipline: sha256 of all four `out/*.img` taken as a hash spot
before parsing (`logs/phase-memmapsplits1-hash.log`) and re-verified by
the harness pins after; `out/` files never written. Cleanup:
`tmp/phase-memmapsplits1/` deleted entirely at end, verified absent
(`logs/phase-memmapsplits1-cleanup.log`). Deliverables ONLY: this audit,
`scripts/test-memmapsplits1.py`, `logs/phase-memmapsplits1-*.log`.
