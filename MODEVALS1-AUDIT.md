# MODEVALS1 audit — numeric mode-value scan in stock DisplayDxe.efi: uint32 LE 1080/2400/4096/800/600, clustering, top-cluster words

Lane MODEVALS1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib byte-scan only, `nice -n 10`, ≤30s harness. Scratch only `tmp/phase-modevals1/` (seed copy, self-cleaned + verified absent every run). Binary read-only (hash spot). Read first: `GOPMODE1-AUDIT.md` (§1 fields/pin, §2 string counts `1080`×12/`2400`×16/`4096`-text×0/`QueryMode`×0, §5 residual: mode-list unprovable via strings), `GCONSOLE1-AUDIT.md` (§2 fallback chain exact `4096/1080` → `800x600` → adopt current GOP), `PANELMODE1-AUDIT.md` (§1 panel `1080x2400`), `DSCPCD1-AUDIT.md` (§1 PCD values `4096/1080` live, `1080/2400` dead).

**VERDICT: MODEVALS-TABLE-EVIDENCED** — live sha/size MATCH (§1); exactly one cluster with ≥2 distinct mode-values within 64B (§2), at `0x2a6c0`: `4096` then `1080`. Its 64B word window (§3) is a 12-word resolution-pair table `4096x2160, 3840x2160, 2560x1440, 1920x1280, 1920x1080, 1280x720` — pair-shape (H,V stride 8) evidence only, **not** a `MODE_INFORMATION` record and **not** a `4096x1080` entry (the two hits belong to different pairs, §3).

Machine tokens (harness re-counts live):
`BIN_SIZE=323584 BIN_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6 V1080=1 V2400=0 V4096=66 V800=1 V600=19 CLUSTERS=1 C0_OFF=0x2a6c0 C0_VALS=4096,1080 C0_HITS=4096@0x2a6c0,1080@0x2a6e4 TOP_OFF=0x2a6b0 TOP_WORDS=9312,0,9432,0,4096,2160,3840,2160,2560,1440,1920,1280,1920,1080,1280,720 VERDICT=MODEVALS-TABLE-EVIDENCED`

## Method (stated)

- Values: `{1080, 2400, 4096, 800, 600}` as 4-byte little-endian patterns (`struct.pack('<I', v)`), searched at **every byte offset** (overlapping allowed, advance +1) — a byte-scan, no alignment filter, no disassembly.
- Counts (§1): total occurrences per value over the whole 323584 B file.
- Clustering (§2): collect all hits `(offset, value)`, sort by offset, chain transitively while the gap to the previous hit is ≤64B; a chain is a cluster. List clusters with ≥2 **distinct** mode-values (only the first 15 if more existed). Top cluster (§3): most distinct values, then most hits, then lowest offset.
- Top-cluster words (§3): 64B window `base = align4(midpoint(first_hit,last_hit)) - 32`, 16 uint32-LE words from `base`.

## 1. Binary pin + uint32 totals (actuals)

Binary `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`: size **323584 B**, sha256 `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` — **MATCH** to the pinned spot (`323584B sha d4c6d9b0…c1dde6`, GOPMODE1 §2; no mismatch headline).

| Value (uint32 LE) | Pattern bytes | Total count | Note |
|---|---|---|---|
| 1080 | `38 04 00 00` | 1 | single hit `0x2a6e4` (in top cluster, §2/§3) |
| 2400 | `60 09 00 00` | 0 | no uint32 hit anywhere (panel `2400` exists only as ASCII text ×16, GOPMODE1 §2) |
| 4096 | `00 10 00 00` | 66 | scattered: PE-section/alignment constants (`0xe80…`), code/data artefacts, + the table hit `0x2a6c0` |
| 800 | `20 03 00 00` | 1 | single hit `0x36c20`, isolated (words there: `…,18,0,6,800,6,896,6,…`) — no `800x600` pair hit |
| 600 | `58 02 00 00` | 19 | mostly unaligned artefacts (run at `0x36901 +8k`, inside 64-bit values); only `0x35bfc` is 4-aligned — no `600` within 64B chain of the `800` hit |

So as **counts**: scattered (66× `4096`, 19× `600` are artefact-dominated; `2400` absent as int). Table evidence rests on §2 clustering, not on totals.

## 2. Clustering (gap ≤64B, transitive chain)

Method in §Method. Result: **1 cluster** with ≥2 distinct mode-values (≤15 cap not reached):

| # | Cluster offset | Hits in order (offset:value) | Distinct values |
|---|---|---|---|
| 0 | `0x2a6c0` | `0x2a6c0:4096`, `0x2a6e4:1080` (gap 36B) | 4096, 1080 |

No other chain mixes distinct values: the remaining chains are single-value (`4096`-only runs, the `600` run at `0x36901…0x36989`) or singletons (`800` at `0x36c20`, >64B from any neighbour). Mode-table candidate = cluster 0.

## 3. Top cluster context — words + field-order pattern-match (pattern-match only)

Top = cluster 0 (sole multi-distinct cluster; selection rule §Method). Window `base 0x2a6b0` (= align4(midpoint `0x2a6d2`→`0x2a6d0`) −32), 16 uint32-LE words verbatim:

```
0x2a6b0: 9312, 0, 9432, 0, 4096, 2160, 3840, 2160, 2560, 1440, 1920, 1280, 1920, 1080, 1280, 720
```

The table proper is words 4–15 (`0x2a6c0–0x2a6ef`), 12 words = 6 (H,V) pairs, stride 8B:

```
4096x2160, 3840x2160, 2560x1440, 1920x1280, 1920x1080, 1280x720
```

(words 0–3 at `0x2a6b0–0x2a6bf` precede the table; `720` is the last pair's V. Pair 0 `4096x2160` matches the `table[0] 4096*2160` named in the `a71.dsc:101-114` comment quoted in GOPMODE1 §1/DSCPCD1 §1.)

Field-order pattern vs `EFI_GRAPHICS_OUTPUT_MODE_INFORMATION` (GOPMODE1 §1: `Version, HorizontalResolution, VerticalResolution, PixelFormat, PixelInformation×4 (bitmasks), PixelsPerScanLine` — 8 words):

- **Pair-shape only:** reading from `0x2a6c0`, words 0–1 fit `(H=4096, V=2160)`, then the rows repeat as (H,V) pairs — H,V adjacency with stride 8 is the only structural match.
- **Full-record match: NO.** Forced into the 8-word record, `PixelFormat` would be `3840` (outside enum 0–3, GOPMODE1 §1), bitmasks `2160,2560,1440,1920`, `PixelsPerScanLine=1280`, then the next record would start `1920,1080,…` — i.e. the bytes are a (H,V) pair list, not `MODE_INFORMATION` records. Stated as pattern-match only; no field assignment beyond the pair reading is claimed.
- **Not a `4096x1080` entry:** the cluster's `4096` is pair 0's H (`4096x2160`); its `1080` is pair 4's V (`1920x1080`), 36B later. So this cluster evidences the static resolution-pair table the driver picks from — it does **not** by itself prove a `4096x1080` mode entry or a `1080x2400` pair (no `2400` int exists, §1). The runtime `{4096,1080}` QueryMode(0) reading remains the `a71.dsc` comment-sourced +1-slot memcpy shift (GOPMODE1 §1/§5); this scan corroborates the table it references (`table[0] 4096x2160`) from raw bytes.

## 4. Gaps / residuals

- Any-offset byte-scan counts include unaligned artefacts (`4096`×66, `600`×19 dominated by non-table hits, §1); totals alone prove nothing — only the §2 cluster + §3 words carry the table claim.
- Pair `1920x1280` (pair 3) is quoted as-is; no claim it is a typo for `1920x1080` (pair 4 exists separately).
- Scan covers the tree `.efi` only (pinned sha == FD17 embedded PE per GOPMODE1 §2, not re-extracted here). No disassembly, so which code reads the `0x2a6c0` table is not shown.
- `800x600` (GCONSOLE1 fallback) has no pair evidence in this binary: `800`×1 isolated, nearest `600` chain >64B away (§1/§2).

## 5. Harness

`scripts/test-modevals1.py` (stdlib only, ≤30s): live re-scan asserts binary size/sha, per-value totals (§1), transitive ≤64B clusters + multi-distinct list (§2), top-cluster selection + 16-word window (§3), and audit machine tokens (parsed counts/cluster/top/verdict vs live scan). `--seed` copies the audit into `tmp/phase-modevals1/`, flips one audited count there (`V4096` 66→67), re-runs the same token-vs-live check against the copy → FAIL rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-modevals1-harness.log`, `logs/phase-modevals1-seed.log`, `logs/phase-modevals1-harness-postclean.log`.
