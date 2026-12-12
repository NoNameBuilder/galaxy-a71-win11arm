# TEXT1080_1 audit — per-body-slice text `1080`/`2400`/`4096` counts in stock DisplayDxe.efi

Lane TEXT1080_1 (slug text1080, display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-text1080/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `DSIXML1-AUDIT.md` (body opens/slice method exact), `GOPMODE1-AUDIT.md` (whole-binary counts method), `BODY3TAIL1-AUDIT.md` (boundary correction caution: slice ends = next open).

**VERDICT: TEXT1080-PERBODY-NAMED** — whole-binary ASCII counts re-verify MATCH GOPMODE1 (`1080`×12, `2400`×16, `4096`×0, §1). Per-slice counts (`[open_i, open_{i+1})`, last `[open6, EOF)`, §2) are `1080`=2,2,2,2,2,0 / `2400`=0,4,4,4,4,0 / `4096`=0,0,0,0,0,0. **Slice#3 (A71 open) hits are NOT A71's own timing text**: they sit in body4's preceding header (`AMS667UK01`, `<?xml`@235034 inside slice#3) — first `1080` hit is plain PanelDescription context, second is `<HorizontalActive>` timing (§3). A71's own header hits land in slice#2 (§2 ownership column). Inner bodies hold 0 of every token (§2).

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`BIN_1080=12 BIN_2400=16 BIN_4096_TEXT=0`
`TEXT1080_OPENS=213822,228737,234218,239219,244143,249037`
`TEXT1080_SLICE_1080=2,2,2,2,2,0 TEXT1080_SLICE_2400=0,4,4,4,4,0 TEXT1080_SLICE_4096=0,0,0,0,0,0`
`TEXT1080_PREOPEN=2,0,0 TEXT1080_SLICE_SUM=10,16,0`
`TEXT1080_SLICE6_EOF_LEN=74547 TEXT1080_SLICE6_CAP=2048 TEXT1080_SLICE6_CAP_COUNTS=0,0,0`
`TEXT1080_SLICE3_1080_AT=235158,235257 TEXT1080_SLICE3_2400_AT=235163,235712,237234,237279`
`TEXT1080_A71_OWN_HDR_1080_AT=230157,230256 TEXT1080_A71_OWN_HDR_2400_AT=230162,230711,232233,232278`
`TEXT1080_OWN_HDR_1080=0,2,2,2,2,2 TEXT1080_OWN_HDR_2400=0,0,4,4,4,4 TEXT1080_OWN_HDR_4096=0,0,0,0,0,0`

## 1. Live binary + whole-binary re-verify

Tree binary (DSIXML1 §1 / GOPMODE1 §2 feed path): `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** token `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (no mismatch headline).

Whole-binary ASCII byte counts (GOPMODE1 §2 method, `bytes.count`): `1080`=**12**, `2400`=**16**, `4096`=**0** — re-verify **MATCH** GOPMODE1 (`BIN_1080=12 BIN_2400=16 BIN_4096_TEXT=0`, no drift headline). Opens re-verified `213822,228737,234218,239219,244143,249037`; `<?xml` ×6 @ `211892,224460,230033,235034,239958,244854` (DSIXML1 §1).

Reconciliation: slices §2 sum to `1080`=10, `2400`=16, `4096`=0. The 2 missing `1080` hits are pre-open1 (`[0,213822)` = 2,0,0): filename strings `Panel_secondary_truly_1080p_cmd.xml` @203898 and `Panel_secondary_truly_1080p_vid.xml` @203934 (GOPMODE1 strings scope). 10+2=12 ✓, 16+0=16 ✓, 0+0=0 ✓.

## 2. Per-slice table — `[open_i, open_{i+1})`, last `[open6, EOF)`

Method: slice_i = `[open_i, open_{i+1})` for i=1..5 (DSIXML1 §1); slice6 = `[249037, 323584)` EOF (74547B, stated), cross-checked against DSIXML1's +2048B cap `[249037,251085)` — counts identical 0,0,0 both windows (§4). Counts = ASCII `bytes.count` per token in slice; offsets = absolute file offsets of hits in slice. Ownership: which body header `[<?xml_i, open_i)` contains the slice's hits (BODY3TAIL1 caution — slice ends at next open, so slice_i folds in body_{i+1}'s full preceding header; DSIXML1 §4 shifted-by-one warning).

| # | slice label (open_i panel) | range / len B | 1080 | 2400 | 4096 | hit offsets in slice (1080 / 2400) | hits owned by |
|---|---|---|---|---|---|---|---|
| 1 | `VirtioDSI` @213822 | [213822,228737) 14915 | 2 | 0 | 0 | 224582,224681 / — | hdr2 `AMS622MR01` [224460,228737) |
| 2 | `AMS622MR01` @228737 | [228737,234218) 5481 | 2 | 4 | 0 | 230157,230256 / 230162,230711,232233,232278 | hdr3 `AMB667UM06` (A71 own) [230033,234218) |
| **3** | **`AMB667UM06` (A71) @234218** | **[234218,239219) 5001** | **2** | **4** | **0** | **235158,235257 / 235163,235712,237234,237279** | **hdr4 `AMS667UK01` [235034,239219)** |
| 4 | `AMS667UK01` @239219 | [239219,244143) 4924 | 2 | 4 | 0 | 240082,240181 / 240087,240636,242158,242203 | hdr5 `AMS646UJ01` [239958,244143) |
| 5 | `AMS646UJ01` @244143 | [244143,249037) 4894 | 2 | 4 | 0 | 244978,245077 / 244983,245532,247052,247097 | hdr6 `AMS670TA01` [244854,249037) |
| 6 | `AMS670TA01` @249037 | [249037,323584) 74547 (cap2048: 0,0,0) | 0 | 0 | 0 | — / — | none (hdr6 already in slice5) |

Per-body own-header counts (same tokens in `[<?xml_i, open_i)`, for ownership cross-check): `1080`=0,2,2,2,2,2 / `2400`=0,0,4,4,4,4 / `4096`=0,0,0,0,0,0 (hdr1 `VirtioDSI` 640x480 holds no `1080`/`2400` text; hdr2 holds `1080` only via `(1080x1920 24bpp)` + `HorizontalActive`, no `2400`). Inner bodies `(open_i+17 .. close_i)` hold **0** of `1080`/`2400`/`4096` in all 6 bodies — every hit is header XML text, none in hex-row init bodies.

## 3. Context — ±32B around `1080` hits in slice#3 (both hits, ≤10 quoted)

Method: `d[off-32 : off+4+32]` (68B) decoded ASCII, file order. Slice#3 = [234218,239219).

```
235158 ` Single DSI Command Mode Panel (1080x2400 24bpp)</PanelDescription><`
235257 `zontalActive units="Dot Clocks">1080</HorizontalActive> <HorizontalF`
```

Classification: **first hit @235158 = plain-number context** — no timing attribute name attached; `1080` is the width half of `(1080x2400 24bpp)` in `<PanelDescription>` text (immediately followed by `2400` @235163, also in slice#3). **Second hit @235257 = timing attribute attached** — value of `<HorizontalActive units="Dot Clocks">1080</HorizontalActive>`. Both hits sit in hdr4 (`AMS667UK01`, `<PanelName>`@235072), i.e. the BODY3TAIL1 4185B tail `[235034,239219)` — not A71 (`AMB667UM06`) own text. A71's own equivalent pair is in slice#2/hdr3: description `(1080x2400 24bpp)` @230157 and `<HorizontalActive …>1080</HorizontalActive>` @230256 (plus `VerticalActive 2400` @230711, `DSITEvSyncStartPos/InitVal 2400` @232233/@232278; slice#3's `2400` hits @235712/@237234/@237279 are the hdr4 twins of these).

So slice#3 hits ×2/×4 are present (not ABSENT), but ownership is body4's header. Token `1080` lives in every 1080x2400/1080x1920 panel header (hdr2–hdr6), in no inner body, and twice pre-open1 in `_1080p_` filename strings; `4096` text lives nowhere in the binary.

## 4. Slice6 cap statement

Slice6 has no next open. Counted two ways, identical: EOF window `[249037,323584)` 74547B → 0,0,0; DSIXML1-style cap +2048 `[249037,251085)` → `TEXT1080_SLICE6_CAP_COUNTS=0,0,0`. No `1080`/`2400`/`4096` text exists after open6 at all (hdr6's hits are in slice5, §2), so the cap choice cannot move any count. Residual gap list is empty for counts; ownership shift (§2) is the only interpretive caveat, and it is named, not hidden.

**VERDICT: TEXT1080-PERBODY-NAMED** — per-slice table §2 (A71 slice#3 = 2,4,0 owned by body4 header; A71 own header = slice#2), whole-binary MATCH §1, contexts §3. `4096` text absent everywhere (GOPMODE1 §2: stride value is comment-sourced, not text).

## 5. Harness

`scripts/test-text1080.py` (stdlib only, ≤30s): live re-scan asserts §1–§4 actuals — size/sha MATCH, opens/xmls, whole counts 12/16/0 (MATCH GOPMODE1 tokens), per-slice counts + hit offsets (EOF slice6 + cap2048 cross-check), pre-open1 reconciliation, own-header counts + inner-body zeros, slice#3 ±32B contexts exact (both `1080` hits), audit machine tokens. `--seed` flips `TEXT1080-PERBODY-NAMED`→`TEXT1080-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-text1080/` self-cleaned + verified absent every run. Logs: `logs/phase-text1080-harness.log`, `logs/phase-text1080-seed.log`, `logs/phase-text1080-harness-postclean.log`, `logs/phase-text1080-cleanup.log`.
