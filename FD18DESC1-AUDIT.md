# FD18DESC1 audit — FD18 vs FD17 descriptor-table diff

Lane FD18DESC1 (LIGHT, read-only). Host-only static parse, Python stdlib,
`nice -n 10`, ≤30 s/run. No builds, no QEMU/emulation, no device/flash.
Scratch only `tmp/phase-fd18desc1/` (seed copy there during seeded run,
deleted at end, verified absent). Logs: `logs/phase-fd18desc1-*.log`.
`out/*.img` read-only (sha spot before/after in
`logs/phase-fd18desc1-hash-before.log` / `hash-after.log` and in harness;
never written).

**VERDICT: `FD18DESC-DIFF-NAMED`** — FD18 table differs from FD17 in
exactly 6 positional entries: 5 D3 renames (same addr/len/fields) +
1 QTIMER changed range (D4). Duplicates gone (FD18 distinct=89, every
D3 name x1). DXE Heap unchanged. Overlaps still 4 (QTIMER pair shrinks).

**Mismatch headline: none.** Live FD18 img/FD size+sha match every
FD18BUILD1 pin first (1564672 / 3145728; table in Identities); mismatch
would have been headline STOP. Actuals govern; all agreed. FD17 pins
match FD17DESC1/D3FD17CHECK1 live too.

## Parser method (MEMMAP1/FD17DESC1, quoted)

Reused verbatim from `scripts/test-fd17desc1.py` (`embedded_fd`/`parse_descs`,
identical in `scripts/test-d3fd17check1.py`): Android boot header v1,
kernel at offset 2048, gzip (`zlib.decompressobj(31)`) stops at gzip EOF,
plain = 464 B BootShim + 3145728 B FD; then find `b"SEC DEBUG/LOG\x00"`,
stride `0x48=72` B records: `name[32]` NUL-terminated ASCII, `<QQ`
Address/Length at +32/+40, stop on empty name or zero length; five `<I`
at +48 (HobOption, ResourceType, ResourceAttribute, MemoryType,
ArmAttributes) + 4 B zero pad at +68. Canonical table bytes = the 72 B
records concatenated in table order. Overlap method per MEMMAP1:
sorted-by-address running-max-end scan.

## Identities (live re-parse, READ-ONLY out/ hash spot)

| Side | Source (read-only) | Source size / sha256 | Embedded FD size / sha256 | Kernel size | Table array off (in FD) | Count |
|---|---|---|---|---|---|---|
| FD18 | `out/Mu-hakios-fd18.img` | 1564672 / `981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41` | 3145728 / `e272a56637199fcdaab01320cd7f1da1f3d298661721479dcbcf9b95d83f97d4` | 1559353 | `0xc070` | **89** |
| FD17 | `out/Mu-hakios-fd17.img` | 1564672 / `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56` | 3145728 / `1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c` | 1559184 | `0xc070` | **89** |

- FD18 img pin from FD18BUILD1-AUDIT.md: `981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41`
  (1564672B), FD `e272a56637199fcdaab01320cd7f1da1f3d298661721479dcbcf9b95d83f97d4`
  (3145728B) — both MATCH live before any diff claim.
- FD18 descriptor count: **89** (`count=89`), array off `0xc070`, pads
  zero for all 89, gzip EOF + unused DTB 388050 both sides.
- Canonical table sha256 FD18:
  `b3c605269ad0fc2710bd5d1d5bfab9cfd66edf80153362e3450997922f31d460`
  vs FD17 `71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb`
  (FD17DESC1/MEMMAP1 pin) — tables differ, as named below.
- Full parsed rows + diff detail: `logs/phase-fd18desc1-parse.log`,
  `logs/phase-fd18desc1-harness.log`.

## Task 2 — diff vs FD17 (tuple multiset name,addr,len,hob,res,attr,memtype,arm)

| Class | Count |
|---|---|
| Common identical | **83** (`common=83`) |
| Only-FD18 | **6** (`only_fd18=6`) |
| Only-FD17 | **6** (`only_fd17=6`) |
| Changed-range (same name+addr, len/fields differ) | **1** (`changed-range=1`) |
| Renamed (same addr/len/fields, name differs) | **5** (`renamed=5`) |

Positional raw-record diff: idx [5, 8, 10, 12, 16, 84] only; the other
83 records are byte-identical in order (same idx/off/name/range/fields).

Only-FD18 (6) / only-FD17 (6) pairs, by position:

| idx | FD17 entry | FD18 entry | Class |
|---|---|---|---|
| 5 | `DRAM Above Kernel` `0xa4c00000+0xb500000` | `DRAM Above Kernel 2` `0xa4c00000+0xb500000` | renamed (D3) |
| 8 | `DRAM Above Kernel` `0xb0400000+0x9c00000` | `DRAM Above Kernel 3` `0xb0400000+0x9c00000` | renamed (D3) |
| 10 | `DRAM Above Kernel` `0xc0000000+0x2000000` | `DRAM Above Kernel 4` `0xc0000000+0x2000000` | renamed (D3) |
| 12 | `DRAM Above Kernel` `0xe7800000+0x8800000` | `DRAM Above Kernel 5` `0xe7800000+0x8800000` | renamed (D3) |
| 16 | `DRAM Above Payload` `0x105900000+0xf7200000` | `DRAM Above Payload 2` `0x105900000+0xf7200000` | renamed (D3) |
| 84 | `QTIMER` `0x17c00000+0x110000` | `QTIMER` `0x17c00000+0x100000` | changed-range (D4) |

All 5 renames keep addr/len and fields `(1, 0, 0x703c07, 7, 1)`
(HobOption AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN).
QTIMER keeps name/addr/fields `(2, 1, 0x400, 11, 6)`; only Length
`0x110000` -> `0x100000` (FD18BUILD1 G6/G9 `0x00100000` QTIMER token).
No heap/range entry added or removed; no other range changed.

### Duplicate-name freq in FD18 (D3FD17CHECK1 names)

FD17 (D3FD17CHECK1): `DRAM Above Kernel` x5 (idx3,5,8,10,12),
`DRAM Above Payload` x2 (idx14,16), distinct=84 of 89.

FD18 live census: distinct=89 (`distinct=89`), **no name >1 — duplicates
gone**. Per D3 name: `DRAM Above Kernel` x1 (idx3, bare kept),
`DRAM Above Kernel 2` x1 (idx5), `DRAM Above Kernel 3` x1 (idx8),
`DRAM Above Kernel 4` x1 (idx10), `DRAM Above Kernel 5` x1 (idx12),
`DRAM Above Payload` x1 (idx14, bare kept), `DRAM Above Payload 2` x1
(idx16). Exactly the D3 mapping (segment 1 / Payload 1 keep bare,
segments 2-5 / Payload 2 renamed), applied post-reserved2 as sequenced.

### DXE Heap entry FD18 vs FD17 (exact)

Both sides identical: idx28 (`idx28`), FD off `0xc850`, name
`DXE Heap`, Address `0x9a917000`, Length `0x12e9000`, fields
`(HobOption=1, ResourceType=0, ResourceAttribute=0x703c07, MemoryType=7,
ArmAttributes=1)`, pad zero. Parsed `DXE Heap` x1 each side; no
`DXE Heap Upper` in either parsed table. Heap/range boot contract
unchanged by FD18 (D1-D5+gpu-v2 touch no heap descriptor).

## Task 3 — overlaps FD18 (MEMMAP1 running-max-end method)

Overlapping descriptor pairs in FD18: **4** (`overlaps=4`) — same count
and same 4 pairings as FD17 (GPU_CC/GPU_CPR `0x6000`, MDSS/DISP_CC
`0x34000`, IMEM Base/IMEM Cookie Base `0x1000`), except the QTIMER pair
shrinks with the D4 length cut: QTIMER/APSS_WDT_TMR1 overlap
`0x100000` in FD17 -> `0xf0000` in FD18 (QTIMER `0x17c00000+0x100000`
vs APSS_WDT_TMR1 at `0x17c10000`). No pair added; none removed; count
only is the verdict-relevant figure, sizes asserted live in harness.

## G5 FAIL relation (FD18BUILD1, verbatim)

FD18BUILD1 G5 detail (verbatim): `G5 checker 77/0/42 rc0: FAIL counts
(actual 16/0/255 patched, 16/0/247 baseline, both rc0/fail=0; checker
drift, see above).` The two descriptor changes found here do not
explain or affect G5: G5 is the ACPI/DSL checker count drift (baseline
repo DSL reruns to the same drifted counts with no FD descriptor
involved), and neither the D3 name renames nor the QTIMER length cut
touch DSL/checker inputs. Descriptor findings are orthogonal to G5;
G5 remains a checker-drift FAIL on counts with fail=0/rc0 preserved,
exactly as FD18BUILD1 recorded. No descriptor evidence contradicts it.

## Verdict

`FD18DESC-DIFF-NAMED` — count=89 both, `common=83`, `only_fd18=6`,
`only_fd17=6`, `changed-range=1` (QTIMER), `renamed=5` (D3 Kernel
2-5 + Payload 2); duplicates gone (FD18 distinct=89, bare/D3 names x1);
DXE Heap identical idx28 `0x9a917000+0x12e9000`; overlaps=4. Not
`FD18DESC-IDENTICAL`.

## Harness

`scripts/test-fd18desc1.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-parse of FD18+FD17 embedded FDs read-only — pinned img/FD/table
sha+size (1564672 / 3145728), FD18BUILD1 match-first, counts 89/89
arr `0xc070`, pads zero, heap exact both, FD18 dup census
(`distinct=89`, D3 names x1) + FD17 census (Kernel x5/Payload x2),
diff (`common=83` / `only_fd18=6` / `only_fd17=6` / `changed-range=1` /
`renamed=5`, positional idx [5,8,10,12,16,84]), QTIMER
`0x110000`->`0x100000`, overlaps=4 with FD18 sizes, G5/audit tokens,
in-run img hash stability. Seed `--seed`: FD18 embedded FD copied to
`tmp/phase-fd18desc1/seed-fd18.fd`, Kernel 2 name byte flipped
(`DRAM Above Kernel 2`->`DRAM Above Kernel x` at idx5), seeded verify
must FAIL rc1 (name absent + FD/table sha differ); production img
untouched, seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-fd18desc1.py` | PASS rc0 (pre-cleanup) | `logs/phase-fd18desc1-harness.log` |
| `python3 scripts/test-fd18desc1.py --seed` | FAIL as required rc1 | `logs/phase-fd18desc1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-fd18desc1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-fd18desc1-seed-postcleanup.log` |

Cleanup: `tmp/phase-fd18desc1/` deleted entirely at end, verified
absent (`logs/phase-fd18desc1-cleanup.log`, written after deletion;
harness post-cleanup runs executed after deletion too). Deliverables
ONLY: this audit, `scripts/test-fd18desc1.py`,
`logs/phase-fd18desc1-*.log`. No other files changed; no flash/device
test performed (descriptor-diff evidence only, not hardware proof).
