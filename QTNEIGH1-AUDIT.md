# QTNEIGH1 audit — QTIMER neighbour descriptors idx82-86 FD18+FD17

Lane QTNEIGH1 (LIGHT, read-only). Host static parse, Python stdlib only,
`nice -n 10`, ≤30 s/run. No builds, no device/flash, no QEMU.
Scratch only `tmp/phase-qtneigh1/` (seed copy there during seeded run,
deleted at end, verified absent). Logs `logs/phase-qtneigh1-*.log`.
`out/*.img` read-only (hash spot before/after; never written).
Boot priority: neighbour identity around the D4 QTIMER shrink.

**VERDICT: `QTNEIGH-ROWS-NAMED`** — idx82-86 live-named both FDs
(table below); only idx84 changes. idx83 `APSS_GIC500_GICR`,
idx85 `APSS_WDT_TMR1` in both. QTIMER-end excess vs name-verified
APSS_WDT_TMR1 base: `0x100000` (FD17) -> `0xf0000` (FD18).
Overlap pairs 4/4 both (`overlaps=4`).

**Mismatch headline: none.** Live img sha MATCH audits (below);
mismatch would have been headline STOP before any row claim.

## Sources read first (quoted)

QTIMERUSE1-AUDIT.md definition (lines 48-51, 98-99):
`{"QTIMER", 0x17C00000, 0x00110000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE}`
at `MemoryMapLib.c:104`; next line :105
`{"APSS_WDT_TMR1", 0x17C10000, 0x00001000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE}`.
CHANGEDESC1-AUDIT.md:57 idx84: `QTIMER` FD off `0xd810`,
FD17 `0x17c00000+0x110000` -> FD18 `0x17c00000+0x100000`, fields
`(2, 1, 0x400, 11, 6)` unchanged. FD18DESC1-AUDIT.md:126 gap noted
by QTIMERUSE1: no idx83/idx85 rows listed there — supplied live here.

## Parser method (MEMMAP1/FD18DESC1, quoted)

Reused verbatim from `scripts/test-fd18desc1.py` (`embedded_fd`/`parse_descs`,
identical in `scripts/test-changedesc1.py`): Android boot header v1,
kernel at offset 2048, gzip (`zlib.decompressobj(31)`) stops at gzip EOF,
plain = 464 B BootShim + 3145728 B FD; then find `b"SEC DEBUG/LOG\x00"`,
stride `0x48=72` B records: `name[32]` NUL-terminated ASCII, `<QQ`
Address/Length at +32/+40, stop on empty name or zero length; five `<I`
at +48 (HobOption, ResourceType, ResourceAttribute, MemoryType,
ArmAttributes) + 4 B zero pad at +68. Canonical table bytes = the 72 B
records concatenated in table order. Overlap method per MEMMAP1:
sorted-by-address running-max-end scan.

## Task 1 — identities (live re-parse, READ-ONLY out/ hash spot)

| Side | Source (read-only) | Source size / sha256 | Embedded FD size / sha256 | Kernel size | Table array off (in FD) | Count |
|---|---|---|---|---|---|---|
| FD18 | `out/Mu-hakios-fd18.img` | 1564672 / `981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41` | 3145728 / `e272a56637199fcdaab01320cd7f1da1f3d298661721479dcbcf9b95d83f97d4` | 1559353 | `0xc070` | **89** |
| FD17 | `out/Mu-hakios-fd17.img` | 1564672 / `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56` | 3145728 / `1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c` | 1559184 | `0xc070` | **89** |

Counts: `count=89` both — MATCH FD18DESC1 89/89. Canonical table
sha256 FD18 `b3c605269ad0fc2710bd5d1d5bfab9cfd66edf80153362e3450997922f31d460`
vs FD17 `71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb`;
pads zero all 89 both; gzip EOF + unused DTB 388050 both.

## Task 2 — neighbour rows idx82-86 per FD (exact)

Fields for every row below, both FDs: `(2, 1, 0x400, 11, 6)`
(HobOption=2 AddDev, ResourceType=1 MMAP_IO, ResourceAttribute=0x400
UNCACHEABLE, MemoryType=11 MmIO, ArmAttributes=6 NS_DEVICE); pad zero.
Only idx84 Length differs FD17->FD18; all other rows byte-identical.

| idx | name | FD off | base | FD17 size | FD18 size | end FD17 / FD18 |
|---|---|---|---|---|---|---|
| idx82 | `APSS_GIC500_GICD` | `0xd780` | `0x17a00000` | `0x10000` | `0x10000` | `0x17a10000` / `0x17a10000` |
| idx83 | `APSS_GIC500_GICR` | `0xd7c8` | `0x17a60000` | `0x100000` | `0x100000` | `0x17b60000` / `0x17b60000` |
| idx84 | `QTIMER` | `0xd810` | `0x17c00000` | `0x110000` | `0x100000` | `0x17d10000` / `0x17d00000` |
| idx85 | `APSS_WDT_TMR1` | `0xd858` | `0x17c10000` | `0x1000` | `0x1000` | `0x17c11000` / `0x17c11000` |
| idx86 | `APSS_ACTPM_WRAP` | `0xd8a0` | `0x18300000` | `0xb0000` | `0xb0000` | `0x183b0000` / `0x183b0000` |

- idx83 FD18 name: `APSS_GIC500_GICR` (also FD17, identical row).
  Its end `0x17b60000` < QTIMER base `0x17c00000`: no overlap.
- idx85 FD18 name: `APSS_WDT_TMR1` (also FD17, identical row),
  name-verified x1 per FD at idx85 — not assumed from index.
- QTIMER re-verify idx84 both: name `QTIMER` x1 each, base
  `0x17c00000`, FD17 len `0x110000` -> FD18 len `0x100000`
  (delta `-0x10000`), fields `(2, 1, 0x400, 11, 6)` unchanged,
  FD off `0xd810` both. Matches CHANGEDESC1 idx84 row exactly.

Source-order cross-check (QTIMERUSE1 live :102-106): GICD, GICR,
QTIMER, APSS_WDT_TMR1, APSS_ACTPM_WRAP — same order as idx82-86.

## Task 3 — overlap arithmetic per FD (running-max method)

Name-verified partner: `APSS_WDT_TMR1` base `0x17c10000`, len
`0x1000`, end `0x17c11000`, both FDs (row above, not assumed idx85).

| FD | QTIMER range | QTIMER end | WDT base | Excess = QTIMER end − WDT base | Interval overlap |
|---|---|---|---|---|---|
| FD17 | `0x17c00000+0x110000` | `0x17d10000` | `0x17c10000` | `0x17d10000-0x17c10000 = 0x100000` | `0x1000` (WDT wholly inside) |
| FD18 | `0x17c00000+0x100000` | `0x17d00000` | `0x17c10000` | `0x17d00000-0x17c10000 = 0xf0000` | `0x1000` (WDT wholly inside) |

Excess delta: `0xf0000 - 0x100000 = -0x10000` (the D4 len cut).
The `0x100000`/`0xf0000` figures are the MEMMAP1/FD18DESC1
running-max excess (running end minus overlapping descriptor base),
matching FD18DESC1:110-112 quoted there: "QTIMER/APSS_WDT_TMR1
overlap `0x100000` in FD17 -> `0xf0000` in FD18". Interval-wise the
actual shared bytes are `0x1000` in both (whole WDT region).

Overlap-pair count total per FD (FD18DESC1 method, re-verified):
`overlaps=4` / `overlaps=4` — same 4 pairings both sides:
GPU_CC/GPU_CPR `0x6000`, MDSS/DISP_CC `0x34000`,
IMEM Base/IMEM Cookie Base `0x1000`, QTIMER/APSS_WDT_TMR1
`0x100000` (FD17) -> `0xf0000` (FD18). No pair added/removed.

## Harness

`scripts/test-qtneigh1.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-parse of FD18+FD17 embedded FDs read-only — img sha MATCH pins
(1564672 / 3145728, mismatch headline STOP), counts 89/89 arr
`0xc070`, tbl/fd sha pinned, idx82-86 rows exact both FDs
(name/base/size/fields `(2, 1, 0x400, 11, 6)`/off/pad), QTIMER
idx84 re-verify both, name-verified `APSS_WDT_TMR1` x1 at idx85,
excess arithmetic `0x100000`->`0xf0000` + ends `0x17d10000`/`0x17d00000`,
overlaps=4 exact sizes, audit tokens, in-run img hash stability.
Seed `--seed`: FD18 embedded FD copied to
`tmp/phase-qtneigh1/seed-fd18.fd`, idx85 name byte flipped
(`APSS_WDT_TMR1`->`APSS_WDT_TMRx`), seeded verify must FAIL rc1
(name-verified lookup absent + FD/table sha differ); production
img untouched, seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-qtneigh1.py` | PASS rc0 (pre-cleanup) | `logs/phase-qtneigh1-harness.log` |
| `python3 scripts/test-qtneigh1.py --seed` | FAIL as required rc1 | `logs/phase-qtneigh1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-qtneigh1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-qtneigh1-seed-postcleanup.log` |

Cleanup: `tmp/phase-qtneigh1/` deleted entirely at end, verified
absent (`logs/phase-qtneigh1-cleanup.log`). Deliverables ONLY:
this audit, `scripts/test-qtneigh1.py`, `logs/phase-qtneigh1-*.log`.
No other files changed; no flash/device test performed.

## Verdict

`QTNEIGH-ROWS-NAMED` — idx82 `APSS_GIC500_GICD`, idx83
`APSS_GIC500_GICR`, idx84 `QTIMER`, idx85 `APSS_WDT_TMR1`,
idx86 `APSS_ACTPM_WRAP`, identical in FD17/FD18 except idx84 len
`0x110000`->`0x100000`; excess `0x100000`->`0xf0000`; pairs 4/4.
No gaps.
