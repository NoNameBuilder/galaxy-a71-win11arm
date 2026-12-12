# ALLPREFIX1 audit — all-body prefix compare vs body#3 in stock DisplayDxe.efi

Lane ALLPREFIX1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib parse only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-allprefix1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `BODY4REG1-AUDIT.md` (compare method exact: full-line identical — rows 1–8 full identical, divergence row 9 body3 `29/FC/2` vs body4 `29/B9/8`), `REGSET1-AUDIT.md` (body#3 23-row sequence), `ROWPARSE1-AUDIT.md` (segment method per body), `DSIXML1-AUDIT.md` (opens/panels/row claims).

**VERDICT: ALLPREFIX-TABLE-NAMED** — binary sha **MATCH** (§1). Row counts actual **1,3,23,18,17,12 = DSIXML1 claim, MATCH all bodies, no drift headline** (§1). Full-line prefix vs body#3 (§2): body#1 **0**, body#2 **0**, body#4 **8** (reproduces BODY4REG1 8, no drift), body#5 **8**, body#6 **5**.

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`ALLPREFIX_OPENS=213822,228737,234218,239219,244143,249037`
`ALLPREFIX_CLOSES=213856,228784,234517,239461,244379,249189`
`ALLPREFIX_XMLS=211892,224460,230033,235034,239958,244854`
`ALLPREFIX_PANELS=VirtioDSI,AMS622MR01,AMB667UM06,AMS667UK01,AMS646UJ01,AMS670TA01`
`ALLPREFIX_PANELNAME_OFFS=211934,224498,230071,235072,239996,244892`
`ALLPREFIX_INNERS=17,30,282,225,219,135`
`ALLPREFIX_ROWS_ACTUAL=1,3,23,18,17,12 ALLPREFIX_ROWS_CLAIM=1,3,23,18,17,12`
`ALLPREFIX_HEXBYTES=3,9,94,75,73,45`
`ALLPREFIX_PREFIX_B1=0 ALLPREFIX_PREFIX_B2=0 ALLPREFIX_PREFIX_B3_REF=23 ALLPREFIX_PREFIX_B4=8 ALLPREFIX_PREFIX_B5=8 ALLPREFIX_PREFIX_B6=5`
`ALLPREFIX_DIVERGENCE_B1=1 ALLPREFIX_DIVERGENCE_B2=1 ALLPREFIX_DIVERGENCE_B4=9 ALLPREFIX_DIVERGENCE_B5=9 ALLPREFIX_DIVERGENCE_B6=6`
`ALLPREFIX_B1_FIRST=32 ALLPREFIX_B2_FIRST=FF,FE,29`
`ALLPREFIX_B1_ROW1_TOKENS=32,00,00 ALLPREFIX_B2_ROW1_TOKENS=FF,a0 ALLPREFIX_B2_ROW2_TOKENS=FE,00,00,00 ALLPREFIX_B2_ROW3_TOKENS=29,29,00`

## 1. Live binary + per-body row counts (sha MATCH, counts MATCH, no drift headline)

Tree binary: `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` **MATCH** (323584B sha `d4c6d9b0…c1dde6` spot; no mismatch headline).

Opens (DSIXML1, re-verified live) `213822,228737,234218,239219,244143,249037`; closes `213856,228784,234517,239461,244379,249189`; `<?xml` `211892,224460,230033,235034,239958,244854`; `<PanelName>` values in file order `VirtioDSI,AMS622MR01,AMB667UM06,AMS667UK01,AMS646UJ01,AMS670TA01` @ `211934,224498,230071,235072,239996,244892`, each in its body's `<?xml`→open header.

Row method (ROWPARSE1 §1, per body): inner=`[open+17, close)` (17B open tag); rows=non-empty lines split `\n`; tokens=whitespace-split 2-hex strings; row offset=`(open+17)+Σ(len(line)+1)`. Body#1 inner ends with a spaces-only tail line — excluded by the non-empty rule, hence 1 row.

| body# | panel | open | close | inner B | rows actual | DSIXML1 claim | hex bytes |
|---|---|---|---|---|---|---|---|
| 1 | `VirtioDSI` | 213822 | 213856 | 17 | **1** | 1 MATCH | 3 |
| 2 | `AMS622MR01` | 228737 | 228784 | 30 | **3** | 3 MATCH | 9 |
| 3 | `AMB667UM06` | 234218 | 234517 | 282 | **23** | 23 MATCH | 94 |
| 4 | `AMS667UK01` | 239219 | 239461 | 225 | **18** | 18 MATCH | 75 |
| 5 | `AMS646UJ01` | 244143 | 244379 | 219 | **17** | 17 MATCH | 73 |
| 6 | `AMS670TA01` | 249037 | 249189 | 135 | **12** | 12 MATCH | 45 |

No drift headline on any body (actual = claim 1/3/23/18/17/12 throughout).

## 2. Prefix-identical vs body#3 (full-line definition, table bodies#1,2,4,5,6)

Compare definition (BODY4REG1 exact, applied to every body): **full-line identical** = verbatim line strings (`ln` from the split, no strip/case-folding) equal positionally from row 1. Prefix length = count of initial consecutive full-line matches vs body#3's same-index row; divergence row = prefix+1 (first mismatch), unless one body ends first. BODY4REG1's tuple definition (`first/reg/payload-len`) plus its stronger full-line equality on rows 1–8 is the precedent; here the full-line definition alone is used. Body#3 vs itself is 23 by definition (reference only).

Note on bodies#1/#2: their lines carry leading spaces verbatim (§3), so verbatim and stripped comparisons differ in form — but both give prefix 0, since row 1 tokens already differ (`32…` / `FF a0` vs `05 11 00`). Harness asserts the verbatim lines (§3) and the prefix lengths below.

| body# | panel | rows | full-line prefix vs body#3 | divergence row | divergence: this body vs body#3 row |
|---|---|---|---|---|---|
| 1 | `VirtioDSI` | 1 | **0** | 1 | `32 00 00` vs `05 11 00` |
| 2 | `AMS622MR01` | 3 | **0** | 1 | `FF a0` vs `05 11 00` |
| 3 | `AMB667UM06` | 23 | 23 (self, ref) | — | — |
| 4 | `AMS667UK01` | 18 | **8** | 9 | `29 B9 00 00 14 18 00 00 00 10` vs `29 FC 5A 5A` |
| 5 | `AMS646UJ01` | 17 | **8** | 9 | `29 D7 00 00 0D 0A 0C 01` vs `29 FC 5A 5A` |
| 6 | `AMS670TA01` | 12 | **5** | 6 | `29 F0 5A 5A` vs `29 2A 00 00 04 37` |

- Body#4 **8 reproduces BODY4REG1 8** (rows 1–8 full identical; row 9 body#3 `29/FC/2` vs body#4 `29/B9/8` per BODY4REG1 §4) — no drift headline.
- Body#5 diverges at the same row 9 as body#4, but with register `D7` (payload-len 6) against body#3 row 9 `29 FC 5A 5A`.
- Body#6 diverges earlier, at row 6: body#6 row 6 `29 F0 5A 5A` vs body#3 row 6 `29 2A 00 00 04 37` (register `F0`/payload-len 2 vs `2A`/4). Its rows 1–5 are full-line identical to body#3.
- Bodies#1/#2 share no initial row with body#3: prefix 0 each, divergence at row 1 (§3 lists their rows).

## 3. Bodies#1/#2 small-row special (4 rows total, quoted compact)

First-bytes lists: body#1 `32`; body#2 `FF,FE,29`. Full rows (tokens, whitespace-normalised for display; verbatim lines carry leading spaces — body#1: 4 spaces on its sole row, body#2: 1 space on each row — asserted verbatim in harness):

| body# | row# | offset | first | tokens |
|---|---|---|---|---|
| 1 | 1 | 213839 | `32` | `32 00 00` |
| 2 | 1 | 228754 | `FF` | `FF a0` |
| 2 | 2 | 228761 | `FE` | `FE 00 00 00` |
| 2 | 3 | 228774 | `29` | `29 29 00` |

Total quoted: 4 rows (≤6). Body#1 is a single 3-token row unlike bodies#3–6's `05 11 00` opener; body#2 is 3 short rows (no `05` opener, no `F0` rows).

## 4. Harness

`scripts/test-allprefix1.py` (stdlib only, `nice -n 10`, ≤30s): live re-parse asserts size/sha MATCH, opens/closes/xmls, panel list + preceding `<PanelName>` offsets, inner sizes, per-body row counts actual vs DSIXML1 claim (drift headline printed per body on mismatch), hex bytes per body, bodies#1/#2 rows verbatim + first-bytes lists, body#3 first-9 / body#4 first-9 / body#5 first-9 / body#6 first-6 lines (prefix + divergence rows live), full-line prefix lengths {b1:0, b2:0, b3-ref:23, b4:8, b5:8, b6:5} with body#4 reproduction of BODY4REG1 8, divergence row per body, audit machine tokens. `--seed` flips `ALLPREFIX-TABLE-NAMED`→`ALLPREFIX-SEEDFLIP` in tmp copy under scratch → FAIL rc1 (expected). Scratch `tmp/phase-allprefix1/` self-cleaned + verified absent every run. Logs: `logs/phase-allprefix1-harness.log`, `logs/phase-allprefix1-seed.log`, `logs/phase-allprefix1-harness-postclean.log`, `logs/phase-allprefix1-cleanup.log`.

**VERDICT: ALLPREFIX-TABLE-NAMED** — counts §1, prefix table §2, bodies#1/#2 §3. Gaps/residual: first-byte/register replay semantics (incl. body#5 `D7` row 9, body#6 row-6 `F0` placement) and panel-selection logic not decoded (quoted verbatim only; parse scope).
