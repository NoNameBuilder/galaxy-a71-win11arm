# D3FD17CHECK1 audit — does FD17 descriptor table carry D3 duplicate-name defect?

Lane D3FD17CHECK1 (LIGHT, read-only). Host-only static parse, Python stdlib,
`nice -n 10`, ≤30 s/run. No builds, no QEMU/emulation, no device/flash.
Scratch only `tmp/phase-d3fd17check1/` (seed copy there during seeded run,
deleted at end, verified absent). Logs: `logs/phase-d3fd17check1-*.log`.
`out/*.img` read-only (sha spot before/after in harness; never written).

**VERDICT: `D3FD17-DUPLICATES-PRESENT`** — live FD17 table is byte-identical
to FD16 (FD17DESC1) and still carries both D3 duplicate names, unrenamed:
"DRAM Above Kernel" x5 and "DRAM Above Payload" x2, and none of the D3
new names. No other duplicate name exists in the 89-descriptor table.

**Mismatch headline: none.** Live FD17 img/FD size+sha, count=89, array off
`0xC070`, canonical table sha and heap entry match every FD17DESC1 pin
(see Identities). Actuals govern; all agreed.

## Identities (live re-parse, READ-ONLY out/ hash spot)

| Side | Source (read-only) | Source size / sha256 | Embedded FD size / sha256 | Table array off (in FD) | Count |
|---|---|---|---|---|---|
| FD17 | `out/Mu-hakios-fd17.img` | 1564672 / `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56` | 3145728 / `1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c` | `0xc070` | **89** |

- Canonical table sha256: `71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb`
  (= FD16 table sha pinned in FD17DESC1/MEMMAP1; FD17 = FD16, 89 desc).
- Heap entry exact (idx28, FD off `0xc850`): `DXE Heap` base `0x9a917000`
  len `0x12e9000` — parsed x1, matches FD17DESC1.
- `patches/a71pkg-memmap-reserved2.patch` sha256
  `9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67`
  (RESERVED2HUNT1 prefix `9a560660…` confirmed live).
- `patches/silicbug1-d3-dram-unique.patch` sha256
  `8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f`
  (read-only; D3 spec source below).

## Parser method (MEMMAP1/FD17DESC1, quoted)

Reused verbatim from `scripts/test-fd17desc1.py` (`embedded_fd`/`parse_descs`):
Android boot header v1, kernel at offset 2048, gzip
(`zlib.decompressobj(31)`) stops at gzip EOF, plain = 464 B BootShim +
3145728 B FD; then find `b"SEC DEBUG/LOG\x00"`, stride `0x48=72` B records:
`name[32]` NUL-terminated ASCII, `<QQ` Address/Length at +32/+40, stop on
empty name or zero length; five `<I` at +48 (HobOption, ResourceType,
ResourceAttribute, MemoryType, ArmAttributes) + 4 B zero pad at +68.
Extraction method per HAKIOSORIG1 / MEMMAP1 embedded-verify, quoted in
FD17DESC1-AUDIT.md. No in-memory-only shortcut: harness re-parses live.

## Task 1 — name-frequency census (live FD17, 89 descriptors)

distinct=84 names total (`distinct=84`); exactly 2 names occur >1×:

| Name | Count | Descriptor indices (idx) | Bases | Lengths |
|---|---|---|---|---|
| `DRAM Above Kernel` | **5** | 3, 5, 8, 10, 12 | `0xa2b00000`, `0xa4c00000`, `0xb0400000`, `0xc0000000`, `0xe7800000` | `0x1500000`, `0xb500000`, `0x9c00000`, `0x2000000`, `0x8800000` |
| `DRAM Above Payload` | **2** | 14, 16 | `0xf4000000`, `0x105900000` | `0xc000000`, `0xf7200000` |

Per-occurrence (idx / FD off / base / len, live):

| Name | Occurrences |
|---|---|
| `DRAM Above Kernel` | idx3 `0xc148` `0xa2b00000+0x1500000`; idx5 `0xc1d8` `0xa4c00000+0xb500000`; idx8 `0xc2b0` `0xb0400000+0x9c00000`; idx10 `0xc340` `0xc0000000+0x2000000`; idx12 `0xc3d0` `0xe7800000+0x8800000` |
| `DRAM Above Payload` | idx14 `0xc460` `0xf4000000+0xc000000`; idx16 `0xc4f0` `0x105900000+0xf7200000` |

All other 82 distinct names occur exactly 1× (89 = 84 distinct + 4 extra
Kernel + 1 extra Payload). Tokens: `"DRAM Above Kernel" x5`,
`"DRAM Above Payload" x2`, count=89, distinct=84.

## Task 2 — D3 mapping check (SILICBUG3 validated spec)

D3 = rename segments 2-5 / Payload 2 post-reserved2, order ascending
address; segment 1 / Payload 1 keep the bare name (first-match preserved).
Preimage names from `patches/silicbug1-d3-dram-unique.patch` `-` lines;
expected new names from its `+` lines. Live FD17 actual per segment:

| Segment | Base / len | D3 old (preimage, `-` line) | FD17 occurrences of old (count+idx) | FD17 actual name at base | D3 new (expected, `+` line) | FD17 occurrences of new |
|---|---|---|---|---|---|---|
| Kernel 1 | `0xa2b00000` / `0x1500000` | `DRAM Above Kernel` | 5 total, idx3 at this base | `DRAM Above Kernel` | `DRAM Above Kernel` (keep bare) | 5 (same bare name) |
| Kernel 2 | `0xa4c00000` / `0xb500000` | `DRAM Above Kernel` | 5 total, idx5 at this base | `DRAM Above Kernel` | `DRAM Above Kernel 2` | **0** |
| Kernel 3 | `0xb0400000` / `0x9c00000` | `DRAM Above Kernel` | 5 total, idx8 at this base | `DRAM Above Kernel` | `DRAM Above Kernel 3` | **0** |
| Kernel 4 | `0xc0000000` / `0x2000000` | `DRAM Above Kernel` | 5 total, idx10 at this base | `DRAM Above Kernel` | `DRAM Above Kernel 4` | **0** |
| Kernel 5 | `0xe7800000` / `0x8800000` | `DRAM Above Kernel` | 5 total, idx12 at this base | `DRAM Above Kernel` | `DRAM Above Kernel 5` | **0** |
| Payload 1 | `0xf4000000` / `0xc000000` | `DRAM Above Payload` | 2 total, idx14 at this base | `DRAM Above Payload` | `DRAM Above Payload` (keep bare) | 2 (same bare name) |
| Payload 2 | `0x105900000` / `0xf7200000` | `DRAM Above Payload` | 2 total, idx16 at this base | `DRAM Above Payload` | `DRAM Above Payload 2` | **0** |

Per segment: Kernel 2-5 still bare `DRAM Above Kernel` (D3 rename NOT
applied in FD17); Payload 2 still bare `DRAM Above Payload` (NOT applied);
Kernel 1 / Payload 1 bare as D3 intends (keep). Uniformly not-applied,
not mixed: every renamable segment (2-5, Payload 2) still carries its
old name and every D3 new name occurs 0×.

## Task 3 — reserved2 presence in FD17

Quoted expectation: `patches/a71pkg-memmap-reserved2.patch` `+` descriptor
lines (13: 5× Kernel split segments, 5 reserved carves interleaved,
2× Payload split segments, `SEC DEBUG RDX`) — Kernel/Payload split segment
names are `DRAM Above Kernel` (patch lines 18,20,23,25,27) and
`DRAM Above Payload` (lines 40,42). Actual (live FD17, Y/N per name):

| Reserved2-created name | Present in FD17? | Occurrences (idx @ base+len) |
|---|---|---|
| `DRAM Above Kernel` | **Y** | x5: idx3 `0xa2b00000+0x1500000`, idx5 `0xa4c00000+0xb500000`, idx8 `0xb0400000+0x9c00000`, idx10 `0xc0000000+0x2000000`, idx12 `0xe7800000+0x8800000` |
| `CDSP SEC` | **Y** | x1: idx4 `0xa4000000+0xc00000` |
| `TIMA Region` | **Y** | x1: idx6 `0xb0100000+0x100000` |
| `RKP Region` | **Y** | x1: idx7 `0xb0200000+0x200000` |
| `Modem Shared` | **Y** | x1: idx9 `0xba000000+0x6000000` |
| `Camera Mem` | **Y** | x1: idx11 `0xc2000000+0x25800000` |
| `DRAM Above Payload` | **Y** | x2: idx14 `0xf4000000+0xc000000`, idx16 `0x105900000+0xf7200000` |
| `SEC DEBUG RDX` | **Y** | x1: idx15 `0x100000000+0x5900000` |

All 8 distinct reserved2-created names present (Y), all 13 `+` lines match
name+base+len exactly. Note: `Payload` (idx13 `0xf0000000+0x4000000`) is
also present but is a pre-existing context line in the reserved2 patch,
not a `+` line it creates — not claimed as reserved2-created.

Conclusion for D3 sequencing: FD17 is post-reserved2 (split names above,
exact ranges) and pre-D3 (Task 2), i.e. exactly the table D3 exists to fix.
Applying D3 post-reserved2 (its stated apply order) targets live FD17
descriptors; no FD17-side rename has been done.

## Verdict

`D3FD17-DUPLICATES-PRESENT` — freq table Task 1 (Kernel x5 idx3,5,8,10,12;
Payload x2 idx14,16; no other duplicates, distinct=84 of count=89);
D3 old names still carried at every renamable segment, D3 new names x0;
reserved2 names all present Y. Not `D3FD17-ALREADY-UNIQUE`, not mixed.

## Harness

`scripts/test-d3fd17check1.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-parse of FD17 embedded FD read-only — pinned img/FD/table sha+size,
count=89 arr `0xC070`, pads zero, heap idx28 `0x9a917000+0x12e9000`,
name-frequency census exact (`distinct=84`, Kernel x5/Payload x2 only,
D3 new names x0), D3 per-segment old/new vs live actual at base, reserved2
13 `+` lines present name+base+len, patch-file line tokens (D3 `-`/`+`
lines, reserved2 `+` lines), audit tokens, in-run img hash stability.
Seed `--seed`: FD17 embedded FD copied to `tmp/phase-d3fd17check1/seed-fd17.fd`,
segment-2 Kernel name byte flipped (`DRAM Above Kernel`→`DRAM Above Kernem`
at idx5 base `0xa4c00000`), seeded verify must FAIL rc1 (Kernel count 5→4
+ FD/table sha differ); production img untouched, seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-d3fd17check1.py` | PASS rc0 (pre-cleanup) | `logs/phase-d3fd17check1-harness.log` |
| `python3 scripts/test-d3fd17check1.py --seed` | FAIL as required rc1 | `logs/phase-d3fd17check1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-d3fd17check1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-d3fd17check1-seed-postcleanup.log` |

Cleanup: `tmp/phase-d3fd17check1/` deleted entirely at end, verified absent
(`logs/phase-d3fd17check1-cleanup.log`, written after deletion; harness
post-cleanup runs above executed after deletion too). Deliverables ONLY:
this audit, `scripts/test-d3fd17check1.py`, `logs/phase-d3fd17check1-*.log`
(incl. parse/hash/cleanup logs). No other files changed; no flash/device
test performed (descriptor census evidence only, not hardware proof).
