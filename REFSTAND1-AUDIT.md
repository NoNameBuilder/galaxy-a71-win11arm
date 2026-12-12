# REFSTAND1 audit — standalone `DSIRefreshRate` @255788 context in stock DisplayDxe.efi

Lane REFSTAND1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-refstand1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot (323584B sha d4c6d9b0…c1dde6). Read first: `REFRESHTAGS1-AUDIT.md` (hits ×13, 6 pairs + standalone @255788 no value; bodies3–6 value `0x3C0000` int 3932160; ±32B window method), `DSIXML1-AUDIT.md` (body#6 open @249037, bounds/opens).

**VERDICT: REFSTAND-CONTEXT-NAMED** (table) — binary sha **MATCH** (§1), standalone re-located @255788 **drift 0** inside a fixed-46B-stride bare tag-name table (§1, window runs verbatim), tag-name-only census ×1 per token for `DSIBitClockFrequency`/`HorizontalActive` in the same table (§2), EOF distance 67796B with table slots following (§3). Gaps (§4): slot binary fields after the NUL pad not decoded, formal table bounds by run-chain only.

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`REFSTAND_SHA=MATCH REFSTAND_STANDALONE_AT=255788 REFSTAND_STANDALONE_DRIFT=0`
`REFSTAND_WINDOW_LO=255596 REFSTAND_WINDOW_HI=255980 REFSTAND_WINDOW_RUNS=9`
`REFSTAND_TABLE_STRIDE=46 REFSTAND_TABLE_RUNS=142 REFSTAND_TABLE_FIRST=254776 REFSTAND_TABLE_LAST=261262`
`REFSTAND_EOF_DIST=67796 REFSTAND_AFTER_NAME_DIST=67782 REFSTAND_AFTER_BODY6_OPEN=6751`
`REFSTAND_DSIBITCLOCK_TOTAL=9 REFSTAND_DSIBITCLOCK_TAGONLY=255880`
`REFSTAND_HORIZONTAL_TOTAL=13 REFSTAND_HORIZONTAL_TAGONLY=255098 REFSTAND_HORIZONTAL_EQFREE=212071,212093,255098`

## 1. Live binary + standalone re-location — window ±192B runs, region class

Binary: `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (spot prefix/suffix `d4c6d9b0…c1dde6` matches; no mismatch headline).

Re-location: whole-binary ASCII `DSIRefreshRate` ×13, last hit **255788 actual = quoted 255788, drift 0** (no drift headline). The 12 earlier hits are the 6 XML pairs of REFRESHTAGS1 §2; @255788 is the standalone.

Window method: `d[255788-192 : 255788+192]` = **[255596, 255980)**, printable runs `[\x20-\x7e]{4,}` extracted on the window bytes, offsets absolute (×9 runs, ≤25 quoted; last run window-truncated at hi):

```
255604 `InvertDataPolarity`
255650 `InvertVsyncPolairty`
255696 `InvertHsyncPolarity`
255742 `PanelId`
255788 `DSIRefreshRate`
255834 `DSIDynamicRefreshRates`
255880 `DSIBitClockFrequency`
255926 `DSILanes`
255972 `DSICPhyM`
```

(last run is the window cut of full run `DSICPhyMode` @255972; all other runs lie whole inside the window.)

Region class — **parser tag-name string table (fixed-stride slot table)**, from the runs:

- Every run start gaps exactly **46B** from the previous (`255604, 255650, …, 255926`; harness-asserted), each run a bare XML element name, NUL-padded to its slot: standalone slot bytes `DSIRefreshRate\x00…` (`d[255802]==0`, byte before name `d[255787]==0`), then non-printable slot tail bytes to the next slot. No `<`, `>`, `=` or value text in any window run.
- The 46B chain extends whole-table: first run `InterfaceType` @254776 … last run `EDPMaxAuxRetry ` @261262 (trailing space in run), **142 runs, every consecutive gap 46B**, names in panel-tag order (`HorizontalActive`, `VerticalActive`, …, `PanelId`, `DSIRefreshRate`, `DSIDynamicRefreshRates`, `DSIBitClockFrequency`, `DSILanes`, …).
- Not XML remnant: no markup characters in the runs and non-printable bytes between every name. Not free code strings: code strings elsewhere in this binary (e.g. DSIXML1 §3 clusters) sit at irregular gaps, not a uniform 46B stride over 142 consecutive tag names.

## 2. Tag-name-only census — `DSIBitClockFrequency` + `HorizontalActive`

Method (stated): ASCII hits over the whole binary per token. Window **W = [hit-24, hit+len(token)+24)**. *Eq-free* = no `=` byte (0x3D) anywhere in W. *XML member* = byte before the hit is `<` (open tag, attrs allowed) or `</` (close tag) — i.e. a value run sits inside W between `>` and `</Token>`. **Tag-name-only = eq-free AND not XML member** (value-run check ±24B span).

Eq-free hits (complete list, 4 rows ≤15) and class:

| token | hit @ | `=` in W? | XML member? | class |
|---|---|---|---|---|
| `DSIBitClockFrequency` | 255880 | no | no | tag-name-only (table slot, §1 chain) |
| `HorizontalActive` | 212071 | no | yes — open `<HorizontalActive>640</…>` hdr1 | XML pair, value `640` |
| `HorizontalActive` | 212093 | no | yes — close `</HorizontalActive>` hdr1 | XML pair, value `640` |
| `HorizontalActive` | 255098 | no | no | tag-name-only (table slot, §1 chain) |

Counts per token: `DSIBitClockFrequency` total ×9 → eq-free ×1 → **tag-only ×1 @255880** (the other ×8 are hdr3–hdr6 XML pairs: opens carry `units=` in W-after, closes carry it in W-before). `HorizontalActive` total ×13 → eq-free ×3 → **tag-only ×1 @255098** (the other ×10 are XML pairs with `units=` in W; the hdr1 pair @212071/212093 is eq-free only because it carries no `units` attribute — its value run `640` makes it XML, excluded by the value-run check, not the `=` check alone).

Cross-check, same rule on `DSIRefreshRate`: eq-free ×13 (this tag never carries `units=`), tag-only **×1 @255788** (12 XML pairs excluded as members). Basis for the parser-string-table hypothesis: each of the three tokens has exactly one tag-only hit, and all three sit in the same 46B-stride table chain (§1) with no value run attached — one bare name entry per tag, alongside the XML instances that carry the values.

## 3. EOF distance + following runs

Arithmetic (file size 323584): hit start→EOF **323584 − 255788 = 67796** (`REFSTAND_EOF_DIST`), name end (255788+14=255802)→EOF **67782** (`REFSTAND_AFTER_NAME_DIST`), hit−body6-open **255788 − 249037 = 6751** (DSIXML1 body#6 open @249037). So the hit is past the last XML body but **not** near EOF in bytes — 67796B (≈21% of the file) follow it, and the §1 table chain itself continues 6474B past the hit to its last run @261262.

Following-run class (next 3 whole-file runs after the hit, quoted): table slots continue immediately —

```
255834 `DSIDynamicRefreshRates`
255880 `DSIBitClockFrequency`
255926 `DSILanes`
```

All three are bare tag names at the next 46B slot starts, same class as §1 (no markup, no values). The `DSIBitClockFrequency` slot @255880 is the same hit counted tag-only in §2.

## 4. Gaps

(a) Slot tail bytes after each name's NUL pad (e.g. standalone slot `…0e 00 02 00 00 00 90 87 04 00 00 00 00 00 04 00 00 00`) are **not decoded** — strings-only caps; no tag-id/order semantics claimed beyond name + stride + position in chain. (b) Formal table bounds are by run-chain only: chain defined as consecutive 46-gap runs @254776…261262; preceding bytes are non-table garbage runs (@254301 `ir;"[N`, @254317) and the next run after the chain is a code string (@261352 `disp_cc_mdss_esc0_clk`, 90B gap) — no proved struct extent. (c) §2 classification depends on the stated ±24B-span value-run method; a literal `=`-only filter would report `HorizontalActive` tag-only ×3 (hdr1 pair included) — the method, not the bytes, excludes them, stated so the count is reproducible.

**VERDICT: REFSTAND-CONTEXT-NAMED** (table) — sha MATCH (§1), standalone @255788 drift 0 in 46B-stride bare tag-name table (§1), tag-only ×1 per token @255880/@255098 (§2), EOF dist 67796 + following table slots (§3); gaps (a)–(c).

## 5. Harness

`scripts/test-refstand1.py` (stdlib only, ≤30s): live re-extract asserts §1–§3 actuals — size/sha MATCH, `DSIRefreshRate` census ×13 with standalone @255788 drift 0, ±192B window runs ×9 exact + 46B stride + NUL pad both sides, 46-chain ×142 first/last, per-token census (totals, eq-free lists, tag-only lists; `DSIRefreshRate` cross-check ×1 @255788; hdr1 `640` XML-pair trap), EOF arithmetic 67796/67782/6751, following-3 runs exact, audit tokens/verdict present. `--seed` flips `REFSTAND-CONTEXT-NAMED`→`REFSTAND-SEEDFLIP` in a tmp copy of this audit under scratch → FAIL rc1 (expected). Scratch `tmp/phase-refstand1/` self-cleaned + verified absent every run. Logs: `logs/phase-refstand1-harness.log`, `logs/phase-refstand1-seed.log`, `logs/phase-refstand1-harness-postclean.log`, `logs/phase-refstand1-cleanup.log`.
