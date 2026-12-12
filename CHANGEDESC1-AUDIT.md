# CHANGEDESC1 audit — the 1 changed-range descriptor FD18 vs FD17

Lane CHANGEDESC1 (LIGHT, read-only). Host-only static parse, Python stdlib,
`nice -n 10`, ≤30 s/run. No builds, no QEMU/emulation, no device/flash.
Scratch only `tmp/phase-changedesc1/` (seed copy there during seeded run,
deleted at end, verified absent). Logs: `logs/phase-changedesc1-*.log`.
`out/*.img` read-only (sha spot before/after in
`logs/phase-changedesc1-hash-before.log` / `hash-after.log` and in harness;
never written). Descriptor-diff evidence only, not hardware proof.

**VERDICT: `CHANGEDESC-NAMED`** — the single changed-range entry is idx84
`QTIMER`: FD17 `0x17c00000+0x110000` -> FD18 `0x17c00000+0x100000`
(delta `-0x10000`, base unchanged). D4 class (see Attribution). The other
5 differing positional entries are D3 renames, not new/removed ranges
(reconciliation below). Heap identical idx28 `0x9a917000+0x12e9000`;
overlaps=4 both sides (QTIMER pair shrinks `0x100000` -> `0xf0000`).

**Mismatch headline: none.** Live img sha MATCH both audit pins (below);
mismatch would have been headline STOP before any diff claim. Actuals
govern; all agreed at harness run.

## Parser method (MEMMAP1/FD18DESC1, quoted)

Reused verbatim from `scripts/test-fd18desc1.py` (`embedded_fd`/`parse_descs`,
identical in `scripts/test-fd17desc1.py`): Android boot header v1,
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

Counts: desc 89=89 (`count=89` both). Diff vs FD18DESC1 pins:
`common=83`, `only_fd18=6`, `only_fd17=6`, `changed-range=1`,
`renamed=5` — re-parse MATCH FD18DESC1 or headline (none). Positional
raw-record diff idx [5, 8, 10, 12, 16, 84] only; other 83 byte-identical
in order. Canonical table sha256 FD18
`b3c605269ad0fc2710bd5d1d5bfab9cfd66edf80153362e3450997922f31d460` vs
FD17 `71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb`.

Heap (both, identical): idx28 `DXE Heap` `0x9a917000+0x12e9000`, FD off
`0xc850`, fields `(1, 0, 0x703c07, 7, 1)`, pad zero.

## Task 2 — changed-range entry (single row, exact)

| idx | name | FD off | FD17 base+size | FD18 base+size | delta (FD18-FD17) | fields (both) |
|---|---|---|---|---|---|---|
| 84 | `QTIMER` | `0xd810` | `0x17c00000+0x110000` | `0x17c00000+0x100000` | len `-0x10000` (size delta `-0x10000`), base delta 0 | `(2, 1, 0x400, 11, 6)` |

Same name+addr+fields `(HobOption=2 AddDev, ResourceType=1 MMAP_IO,
ResourceAttribute=0x400 UNCACHEABLE, MemoryType=11 MmIO, ArmAttributes=6
NS_DEVICE)`; only Length changes `0x110000` -> `0x100000`. This is the sole
`changed-range=1` member (same name+addr, len/fields differ); harness
derives it positionally, not from a pinned idx alone.

### Attribution class (name-based, patch-header cross-ref)

Class: **D4 qtimer** — not D2 framebuffer-zero. Name `QTIMER` is the D4
patch target verbatim. Cross-ref from `patches/silicbug1-d4-qtimer-skipdebug.patch`
(header lines 1-4, quoted):

> `# SILICBUG3 / SILICIUMBUG1 D4 -- skipped-overlap DEBUG + QTIMER coarse-entry shrink (exportable patch, NOT-APPLIED)`
> `QTIMER length 0x00110000 -> 0x00100000 (= 0x17C10000-0x17C00000 from :104/:105); both entries AddDev/MMIO/UNCACHEABLE/MmIO/NS_DEVICE so mapped union unchanged` (header line 4)
> `-  {"QTIMER", 0x17C00000, 0x00110000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},`
> `+  {"QTIMER", 0x17C00000, 0x00100000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},`

Negative (D2): `patches/silicbug1-d2-framebuffer-zero.patch` line 1 is
`# SILICBUG2 / SILICIUMBUG1 D2 -- Sec.c ClearFrameBuffer uninitialised-descriptor fix` —
it patches `Sec.c ClearFrameBuffer` zero-init, touches no MemoryMapLib
descriptor row, and names no `QTIMER` (harness asserts `QTIMER` absent
from that patch and `ClearFrameBuffer` present). No `Display Reserved`
row (`0x9c000000+0x1800000`) is in the diff lists below, so D2 cannot be
the class for idx84. Residual overlap effect: QTIMER/APSS_WDT_TMR1
(`0x17c10000`) overlap `0x100000` (FD17) -> `0xf0000` (FD18); overlaps=4
count unchanged.

## Task 3 — only-names classification (6 + 6, exact lists)

Tuple-multiset diff (name,addr,len,fields), positional idx order:

| idx | Only-FD18 | Only-FD17 | Class |
|---|---|---|---|
| 5 | `DRAM Above Kernel 2` `0xa4c00000+0xb500000` | `DRAM Above Kernel` `0xa4c00000+0xb500000` | renamed (D3) |
| 8 | `DRAM Above Kernel 3` `0xb0400000+0x9c00000` | `DRAM Above Kernel` `0xb0400000+0x9c00000` | renamed (D3) |
| 10 | `DRAM Above Kernel 4` `0xc0000000+0x2000000` | `DRAM Above Kernel` `0xc0000000+0x2000000` | renamed (D3) |
| 12 | `DRAM Above Kernel 5` `0xe7800000+0x8800000` | `DRAM Above Kernel` `0xe7800000+0x8800000` | renamed (D3) |
| 16 | `DRAM Above Payload 2` `0x105900000+0xf7200000` | `DRAM Above Payload` `0x105900000+0xf7200000` | renamed (D3) |
| 84 | `QTIMER` `0x17c00000+0x100000` | `QTIMER` `0x17c00000+0x110000` | changed-range (D4) |

Reconciliation arithmetic (renamed=5):

- Positional: 89 = 83 common-identical + 5 renamed pairs + 1 changed pair.
- `only_fd18=6` = 5 renamed-new-name tuples (Kernel 2,3,4,5 + Payload 2)
  + 1 QTIMER-new-length tuple. `only_fd17=6` = 4 bare `DRAM Above Kernel`
  tuples (idx5,8,10,12) + 1 bare `DRAM Above Payload` tuple (idx16) +
  1 QTIMER-old-length tuple.
- Genuinely new/removed ranges: **0**. Every only-tuple is paired at the
  same idx/addr (renames keep addr/len/fields `(1, 0, 0x703c07, 7, 1)`;
  QTIMER keeps name/addr/fields). No entry added or removed.
- Distinct-name method (set of names, occurrence-blind): only-FD18
  distinct names = 6 (`DRAM Above Kernel 2`, `DRAM Above Kernel 3`,
  `DRAM Above Kernel 4`, `DRAM Above Kernel 5`, `DRAM Above Payload 2`,
  `QTIMER`, each x1); only-FD17 distinct names = **3** (`DRAM Above Kernel`
  x4 tuples collapse to 1 distinct name, `DRAM Above Payload` x1, `QTIMER`
  x1). Distinct-count therefore understates FD17-only occurrences (3 vs
  tuple count 6) — tuple-occurrence counting is the correct method and
  gives the FD18DESC1 `only_fd17=6`.
- Census (D3FD17CHECK1 baselines): FD17 `DRAM Above Kernel` x5
  (idx3 kept-common + idx5,8,10,12 renamed), `DRAM Above Payload` x2
  (idx14 kept + idx16 renamed), distinct=84; FD18 distinct=89, bare
  Kernel x1 (idx3), bare Payload x1 (idx14), each D3 new name x1.
  D3 `+` lines confirmed in `patches/silicbug1-d3-dram-unique.patch`
  (e.g. `{"DRAM Above Kernel 2", 0xA4C00000, 0x0B500000`).

## Verdict

`CHANGEDESC-NAMED` — changed-range idx84 `QTIMER` `0x17c00000`,
FD17 len `0x110000` -> FD18 len `0x100000` (delta `-0x10000`), D4 class;
only_fd18=6 (5 D3 renames + QTIMER new len), only_fd17=6 (4 bare Kernel +
1 bare Payload + QTIMER old len), renamed=5, genuinely new/removed=0;
desc 89=89, common=83, heap idx28 `0x9a917000+0x12e9000` identical,
distinct=89 (FD18) / distinct=84 (FD17), overlaps=4.

## Harness

`scripts/test-changedesc1.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-parse of FD18+FD17 embedded FDs read-only — img sha MATCH pins
(1564672 / 3145728, mismatch headline STOP), counts 89/89 arr `0xc070`,
heap exact both, changed row derived positionally (exactly idx84 QTIMER,
bases/lens/delta/fields `(2, 1, 0x400, 11, 6)`), D4 patch header/-/+ tokens
+ D2 negative (`ClearFrameBuffer`, no QTIMER) + D3 `+` lines, diff
`common=83` / `only_fd18=6` / `only_fd17=6` / `changed-range=1` /
`renamed=5`, only-lists exact vs tuple-multiset, reconciliation
83+5+1=89 and 5+1 / 4+1+1, distinct-name counts (6 vs 3), censuses,
positional idx [5,8,10,12,16,84], overlaps=4 (QTIMER pair `0xf0000`),
audit tokens, in-run img hash stability. Seed `--seed`: FD18 embedded FD
copied to `tmp/phase-changedesc1/seed-fd18.fd`, QTIMER name byte flipped
(`QTIMER`->`QTIMEx` at idx84), seeded verify must FAIL rc1 (QTIMER absent
+ FD/table sha differ); production img untouched, seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-changedesc1.py` | PASS rc0 (pre-cleanup) | `logs/phase-changedesc1-harness.log` |
| `python3 scripts/test-changedesc1.py --seed` | FAIL as required rc1 | `logs/phase-changedesc1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-changedesc1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-changedesc1-seed-postcleanup.log` |

Cleanup: `tmp/phase-changedesc1/` deleted entirely at end, verified
absent (`logs/phase-changedesc1-cleanup.log`; harness post-cleanup runs
executed after deletion too, seed removes its own scratch dir).
Deliverables ONLY: this audit, `scripts/test-changedesc1.py`,
`logs/phase-changedesc1-*.log`. No other files changed; no flash/device
test performed.
