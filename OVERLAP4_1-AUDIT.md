# OVERLAP4_1 audit — all overlapping descriptor pairs in FD18 vs PcdSystemMemoryBase guard

Lane OVERLAP4_1 (slug overlap4, LIGHT, read-only). Host static parse,
Python stdlib only, `nice -n 10`, ≤30 s/run. No builds, no device/flash,
no QEMU. Scratch only `tmp/phase-overlap4/` (seed copy there during
seeded run, deleted at end, verified absent). Logs
`logs/phase-overlap4-*.log`. `out/*.img` read-only (hash spot
before/after: `logs/phase-overlap4-hash-before.log` /
`hash-after.log`, plus in-harness stability check; never written).
Boot priority: every live overlap pair named, guard-reachability explicit.

**VERDICT: `OVERLAP4-PAIRS-NAMED`** — FD18 has exactly 4 overlapping
pairs (table §2, both enumeration methods agree); QTIMER pair running-max
excess reproduces `0xf0000`; all 8 pair bases `< 0x80000000`, so
validation-reachable pairs = 0/4 (explicit, §3).

**Mismatch headline: none.** Live FD18 img sha MATCH pin
`981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41`
first (§1); mismatch would have been headline STOP before any pair
claim. Descriptor count 89 MATCH FD18DESC1.

## Sources read first (quoted)

- VALIDMAP1-AUDIT.md: live PCD `a71.dsc:68`
  `gArmTokenSpaceGuid.PcdSystemMemoryBase|0x80000000`; entry guard
  `MemoryInitPei.c:65`
  `if (CurrentRegion->Address < FixedPcdGet64 (PcdSystemMemoryBase)) {`
  → `continue` :66 skips overlap check :70; FD18 4 pair bases
  `0x05090000` / `0x0ae00000` / `0x14680000` / `0x17c00000` all
  `< 0x80000000` (VALIDMAP1 §3 basis quoted there; live re-checked in
  harness: `a71.dsc:68` literal + guard :65/:66 exact lines).
- FD18DESC1-AUDIT.md: `overlaps=4` — "same count and same 4 pairings
  as FD17 (GPU_CC/GPU_CPR `0x6000`, MDSS/DISP_CC `0x34000`,
  IMEM Base/IMEM Cookie Base `0x1000`), except the QTIMER pair shrinks
  ... QTIMER/APSS_WDT_TMR1 overlap `0x100000` in FD17 -> `0xf0000` in
  FD18 (QTIMER `0x17c00000+0x100000` vs APSS_WDT_TMR1 at
  `0x17c10000`)".
- QTNEIGH1-AUDIT.md pair#QTIMER row verbatim (line 66):
  | idx84 | `QTIMER` | `0xd810` | `0x17c00000` | `0x110000` | `0x100000` | `0x17d10000` / `0x17d00000` |
  and FD18 excess line: `0x17d00000-0x17c10000 = 0xf0000`, with
  QTNEIGH1's own clarification that this running-max excess differs
  from the interval-shared bytes (`0x1000`, WDT wholly inside). Both
  figures are reported separately in §2 (no conflation).

## Parser + overlap method (MEMMAP1/FD18DESC1, quoted)

Reused verbatim from `scripts/test-fd18desc1.py` (`embedded_fd` /
`parse_descs`, identical in `scripts/test-qtneigh1.py`): Android boot
header v1, kernel at offset 2048, gzip (`zlib.decompressobj(31)`)
stops at gzip EOF, plain = 464 B BootShim + 3145728 B FD; then find
`b"SEC DEBUG/LOG\x00"`, stride `0x48=72` B records: `name[32]`
NUL-terminated ASCII, `<QQ` Address/Length at +32/+40, stop on empty
name or zero length; five `<I` at +48 (HobOption, ResourceType,
ResourceAttribute, MemoryType, ArmAttributes) + 4 B zero pad at +68.
Canonical table bytes = the 72 B records concatenated in table order.
Overlap method per MEMMAP1: sorted-by-address running-max-end scan
(excess = running end − later base; this is the "overlap size" figure
quoted by FD18DESC1/QTNEIGH1). This lane additionally enumerates all
pairs by `[base, base+size)` interval intersect and reports the
interval-shared bytes exact, per pair.

## Task 1 — identities (live re-parse, READ-ONLY out/ hash spot)

| Side | Source (read-only) | Source size / sha256 | Embedded FD size / sha256 | Kernel size | Table array off (in FD) | Count |
|---|---|---|---|---|---|---|
| FD18 | `out/Mu-hakios-fd18.img` | 1564672 / `981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41` | 3145728 / `e272a56637199fcdaab01320cd7f1da1f3d298661721479dcbcf9b95d83f97d4` | 1559353 | `0xc070` | **89** |

Counts: `count=89` — MATCH FD18DESC1 (89). Canonical table sha256
FD18 `b3c605269ad0fc2710bd5d1d5bfab9cfd66edf80153362e3450997922f31d460`;
pads zero all 89; gzip EOF + unused DTB 388050.

## Task 2 — overlap pairs enumeration (exact, live)

Enumeration completeness: running-max scan finds 4 pairs
(`overlaps=4`); exhaustive `[base,base+size)` interval intersect over
all 89 descriptors finds the same 4 unordered pairs and no others.
Pair order = address order of the later member. A = address-earlier
member, B = address-later member. "Excess" = A_end − B_base (MEMMAP1
running-max figure, the FD18DESC1/QTNEIGH1 "overlap" size);
"Interval" = `[base,base+size)` intersect shared bytes
(`min(endA,endB) − max(baseA,baseB)`).

| Pair | A: idx / name / base / size / end | B: idx / name / base / size / end | Excess (running-max) | Interval intersect |
|---|---|---|---|---|
| 1 | idx56 `GPU_CC` `0x05090000` / `0x10000` / `0x050a0000` | idx57 `GPU_CPR` `0x0509a000` / `0x4000` / `0x0509e000` | `0x6000` | `0x4000` |
| 2 | idx87 `MDSS` `0x0ae00000` / `0x134000` / `0x0af34000` | idx77 `DISP_CC` `0x0af00000` / `0x20000` / `0x0af20000` | `0x34000` | `0x20000` |
| 3 | idx42 `IMEM Base` `0x14680000` / `0x2b000` / `0x146ab000` | idx43 `IMEM Cookie Base` `0x146aa000` / `0x1000` / `0x146ab000` | `0x1000` | `0x1000` |
| 4 | idx84 `QTIMER` `0x17c00000` / `0x100000` / `0x17d00000` | idx85 `APSS_WDT_TMR1` `0x17c10000` / `0x1000` / `0x17c11000` | `0xf0000` | `0x1000` |

Arithmetic per pair (excess = A_end − B_base; interval range):

- Pair 1: `0x050a0000-0x0509a000 = 0x6000`; interval
  `[0x0509a000,0x0509e000)` = `0x4000` (B wholly inside A).
- Pair 2: `0x0af34000-0x0af00000 = 0x34000`; interval
  `[0x0af00000,0x0af20000)` = `0x20000` (B wholly inside A).
  Note idx87 precedes idx77 in address order although table idx is
  higher — A/B here are by address, not table position.
- Pair 3: `0x146ab000-0x146aa000 = 0x1000`; interval
  `[0x146aa000,0x146ab000)` = `0x1000` (excess == interval).
- Pair 4: `0x17d00000-0x17c10000 = 0xf0000`; interval
  `[0x17c10000,0x17c11000)` = `0x1000` (B wholly inside A).
  Reproduces QTNEIGH1 FD18 excess `0xf0000` exactly (cross-check row
  quoted above); no headline drift.

Every involved name occurs x1 in FD18 at the idx shown (harness
name-anchored, not assumed from index alone).

## Task 3 — PcdSystemMemoryBase guard compare per pair

Threshold: `PcdSystemMemoryBase = 0x80000000` (`a71.dsc:68`).
VALIDMAP1 guard semantics (quoted): pair reaches overlap check :70
only when `CurrentRegion->Address >= PcdSystemMemoryBase`; guard
tests the current region only. Token per descriptor base below
(`<` = skipped by guard :65 `continue` :66; `>=` = validation-reachable).

| Pair | A base vs `0x80000000` | B base vs `0x80000000` | Current (A, address-earlier) reachable? |
|---|---|---|---|
| 1 GPU_CC/GPU_CPR | `0x05090000` < 0x80000000 | `0x0509a000` < 0x80000000 | no |
| 2 MDSS/DISP_CC | `0x0ae00000` < 0x80000000 | `0x0af00000` < 0x80000000 | no |
| 3 IMEM Base/IMEM Cookie Base | `0x14680000` < 0x80000000 | `0x146aa000` < 0x80000000 | no |
| 4 QTIMER/APSS_WDT_TMR1 | `0x17c00000` < 0x80000000 | `0x17c10000` < 0x80000000 | no |

Validation-reachable pairs count (current/lower member `>=` base):
**0/4** explicit. Counts agree under every reading: descriptor rows
`>= 0x80000000` = 0/8; pairs with any member `>=` = 0/4. So all 4
pairs take the :65 `continue` :66 skip of :70 (static read; VALIDMAP1
assumes pair current = lower member after sort :53). No pair named
here can set `IsInvalid` :74 / `CpuDeadLoop` :80 via ValidateMemoryMap.

## Harness

`scripts/test-overlap4.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-parse of FD18 embedded FD read-only — img sha MATCH pin first
(1564672, mismatch headline STOP), FD/table sha pinned (3145728),
count=89 arr `0xc070`, pads zero, hash stability before/after,
live `a71.dsc:68` + guard :65/:66 lines, VALIDMAP1/FD18DESC1/
QTNEIGH1 tokens (QTIMER row verbatim), running-max `overlaps=4` +
interval-intersect pair set identical, per-pair exact records
(idx/name/base/size both members) + excess/interval arithmetic
(QTIMER `0xf0000` reproduced), guard tokens per row +
validation-reachable 0/4, audit tokens.
Seed `--seed`: FD18 embedded FD copied to `tmp/phase-overlap4/seed-fd18.fd`,
idx85 name byte flipped (`APSS_WDT_TMR1`->`APSS_WDT_TMRx`), seeded
verify must FAIL rc1 (QTIMER pair absent in both enumerations +
FD/table sha differ); production img untouched, seed copy removed.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-overlap4.py` | PASS rc0 (pre-cleanup) | `logs/phase-overlap4-harness.log` |
| `nice -n 10 python3 scripts/test-overlap4.py --seed` | FAIL as required rc1 | `logs/phase-overlap4-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-overlap4-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-overlap4-seed-postcleanup.log` |

Cleanup: `tmp/phase-overlap4/` deleted entirely at end, verified
absent (`logs/phase-overlap4-cleanup.log`, written after deletion;
harness post-cleanup runs executed after deletion too). Deliverables
ONLY: this audit, `scripts/test-overlap4.py`,
`logs/phase-overlap4-*.log`. No other files changed; no
flash/device test performed (static descriptor evidence only).

## Verdict

`OVERLAP4-PAIRS-NAMED` — count=89; pairs=4: idx56 GPU_CC
`0x05090000+0x10000` / idx57 GPU_CPR `0x0509a000+0x4000` excess
`0x6000`; idx87 MDSS `0x0ae00000+0x134000` / idx77 DISP_CC
`0x0af00000+0x20000` excess `0x34000`; idx42 IMEM Base
`0x14680000+0x2b000` / idx43 IMEM Cookie Base `0x146aa000+0x1000`
excess `0x1000`; idx84 QTIMER `0x17c00000+0x100000` / idx85
APSS_WDT_TMR1 `0x17c10000+0x1000` excess `0xf0000`. All bases
`< 0x80000000`; validation-reachable 0/4. No drift headline.
