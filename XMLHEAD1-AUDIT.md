# XMLHEAD1 audit — `<?xml` run context @0x36ccc in stock DisplayDxe.efi

Lane XMLHEAD1 (slug xmlhead1, display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings/byte-scan only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-xmlhead1/` (seed copy, self-cleaned + verified absent every run). Binary read-only (hash spot). Read first: `WORDTABFWD1-AUDIT.md` (21 pairs `[0x36c20,0x36cc8)`, leftover `10@0x36cc8`, last pair `(10,1)@0x36cc0`), `WORD480_1-AUDIT.md` (run `<?xml version="1.0" encoding` @`0x36ccc`), `HDR12TIMING1-AUDIT.md` (hdr2 block `[224460,228737)`, nearest-`<?xml`-before-`PanelDescription` method), `PREOPEN3_1-AUDIT.md` (block start = its `<?xml` run, e.g. hdr3 @230033).

**VERDICT: XMLHEAD-RUN-NAMED** — live sha/size MATCH (§1); run @`0x36ccc` = decimal **224460** (exact; prompt-supplied 225484 is wrong, §1/§3), full printable run length **2098** (§1); window ±128B carries exactly 1 run ≥4B, the target run clipped at the window end, 0 runs ≥4B before it (§2); block assignment **INSIDE at hdr2 start**, distance 0 (§3).

Machine tokens (harness re-counts live):
`BIN_SIZE=323584 BIN_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6 RUN_OFF_HEX=0x36ccc RUN_OFF_DEC=224460 RUN_END_DEC=226558 RUN_LEN=2098 RUN_QUOTED_CAP=160 WIN_START_DEC=224332 WIN_END_DEC=224588 WIN_RUNS_GE4=1 WIN_RUN_AT_DEC=224460 WIN_RUN_CLIP_LEN=128 PRE_RUNS_GE4=0 LEFTOVER_OFF=0x36cc8 LEFTOVER_VAL=10 LEFTOVER_BYTES=0a000000 VERSION_AT_DEC=224466 ENCODING_AT_DEC=224480 PANEL_AT_DEC=224509 HDR2_START_DEC=224460 HDR2_END_DEC=228737 HDR2_LEN=4277 BLOCK_ASSIGN=INSIDE BLOCK_DIST_START=0 BLOCK_DIST_END=4277 XML_INTERVAL_COUNT=1 XML_INTERVAL_OTHER_EXCL_SELF=0 XML_INTERVAL_OFFS=224460 PROMPT_DEC_225484_HEX=0x370cc PROMPT_DEC_ERR=1024 VERDICT=XMLHEAD-RUN-NAMED`

## 1. Live binary + run @0x36ccc (actuals)

Binary `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`: size **323584 B**, sha256 `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` — **MATCH** to the pinned spot (`323584B sha d4c6d9b0…c1dde6`; no mismatch headline).

Offset decimal computed exact: `0x36ccc = 224460`. The 225484 figure in the lane brief is arithmetically wrong for this hex value: `225484 = 0x370cc`, off by `1024` (`0x400`). All decimal actuals below use the computed 224460; §3 states the consequence for the brief's interval.

Maximal printable run `[\x20-\x7e]+` starting at `0x36ccc` (byte before is `0x00`, last byte of the leftover word; byte at run end is LF `0x0a`): start **224460**, end exclusive **226558**, length **2098**. Quoted cap 160 chars stated; first 160 chars verbatim:

```
<?xml version="1.0" encoding="utf-8"?><PanelName>AMS622MR01</PanelName><PanelDescription>LSI Single DSI Vidoe Mode Panel (1080x1920 24bpp)</PanelDescription><Gr
```

## 2. Window ±128B around run start (actuals)

Window `[224332,224588)` = `[0x36c4c,0x36d4c)`, 256B. Runs `[\x20-\x7e]{4,}` inside the window slice (≤20; exactly **1**):

| # | Offset dec | Offset hex | Slice len | Run (slice-clipped at window end) |
|---|---|---|---|---|
| 1 | 224460 | `0x36ccc` | 128 | `<?xml version="1.0" encoding="utf-8"?><PanelName>AMS622MR01</PanelName><PanelDescription>LSI Single DSI Vidoe Mode Panel (1080x1` |

The slice length 128 is the window cut, not the run length (full run 2098, §1). Following tokens verbatim inside this run: `version="1.0"` @224466 (`0x36cd2`), `encoding="utf-8"` @224480 (`0x36ce0`), `<PanelName>` @224498, value `AMS622MR01` @224509.

Preceding bytes class: `[224332,224460)` = 32 uint32-LE pair-table words (WORDTABFWD1 extent tail), **0 runs ≥4B**. Immediate context before the run: last complete pair `(10,1)@0x36cc0`, leftover single word `10@0x36cc8` bytes `0a000000` (LF + 3 zero bytes, non-printable class — this is what terminates the preceding word region and abuts `<?xml`). At min-length 1 the only incidental printable bytes in the preceding 128B are single low bytes of larger words: `@` @224368, `p` @224376, ` ` @224384, `P` @224392 — no hidden ≥4B run.

## 3. Block assignment vs hdr2 `[224460,228737)` (actuals)

HDR12TIMING1 hdr2 span: start **224460**, end exclusive **228737**, length **4277**, by nearest-`<?xml` ≤ `PanelDescription` hit @224532 method (PREOPEN3_1 block-start method: a header block starts at its own `<?xml` run).

- Run decimal **224460** vs span: **INSIDE** — exactly at the hdr2 block start. Distance to hdr2 block start = `224460 − 224460 =` **0**; distance to block end = `228737 − 224460 =` **4277**.
- Other `<?xml` in the brief's interval `[224460,225484)`: occurrences in interval = **1**, offsets `[224460]` — i.e. the target run itself at the interval start; excluding self, **0** others in `(224460,225484)`. Whole-binary `<?xml` ×6 live @ `211892,224460,230033,235034,239958,244854` (matches HDR12TIMING1), so no earlier in-block candidate exists between hdr2 start and the run.
- True block-start candidate: **the target run itself @224460** — this is hdr2's start under the HDR12TIMING1/PREOPEN3_1 method, not an interior point 1024B into the block (that reading rested on the wrong decimal 225484, §1). Consistency check: the run's own contents name the block (`<PanelName>AMS622MR01` @224509, HDR12TIMING1 hdr2 panel) within its first 160 chars.
- Run end 226558 lies inside hdr2 (2179B before block end 228737); the run breaks at an LF inside the block, so run ≠ block span.

## 4. Gaps / residuals

- Strings/byte-scan scope only (caps): block assignment is offset arithmetic against the HDR12TIMING1 span/method; no claim code treats this run as a block delimiter at runtime.
- Run definition stated: maximal `[\x20-\x7e]+` at the pinned offset; window-run census uses the `[\x20-\x7e]{4,}` convention of PREOPEN3_1/WORD480_1, with min-1 incidentals in §2 named so the preceding class is fully accounted.
- Brief decimal discrepancy (225484 vs computed 224460) is corrected here, not propagated: interval/count actuals in §3 are stated both as total-in-interval and excluding-self so either reading of "other" is checkable.

**VERDICT: XMLHEAD-RUN-NAMED** — sha MATCH (§1), run @0x36ccc = 224460 len2098 (§1), 1 window run ≥4B + 0 preceding (§2), INSIDE hdr2 at distance 0 with 0 other `<?xml` in `(224460,225484)` (§3); gaps above.

## 5. Harness

`scripts/test-xmlhead1.py` (stdlib only, ≤30s, `nice -n 10`): live re-extract asserts binary size/sha MATCH, run offset decimal/length/end + first-160 verbatim, window ±128B run census (1 ≥4B run, 0 preceding, min-1 incidentals), leftover word bytes/value, version/encoding/panel token offsets, hdr2 INSIDE/distance-0 assignment, `<?xml` ×6 + interval counts (1 total / 0 excl-self), prompt-decimal correction (225484=`0x370cc`, err 1024), audit machine tokens + quoted run. `--seed` copies the audit into `tmp/phase-xmlhead1/`, flips `RUN_OFF_DEC=224460`→`224461` there → token check FAIL rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-xmlhead1-harness.log`, `logs/phase-xmlhead1-seed.log`, `logs/phase-xmlhead1-harness-postclean.log`.
