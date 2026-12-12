# BODY3TAIL1 audit — body#3 tail region in stock DisplayDxe.efi

Lane BODY3TAIL1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings/parse only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-body3tail1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `BODY3ROWS1-AUDIT.md` (segment accounting `17+282+18+499+4185=5001`, bounds exact), `BODY3HDR1-AUDIT.md` (first 600B post-open: init/term rows + Backlight attrs, no timing names), `DSIXML1-AUDIT.md` (slice bounds, next open 239219, body4 header naming).

**VERDICT: BODY3TAIL-CLASSIFIED** — tail `[235034, 239219)` (4185B) is structured XML text: 4 printable runs, 4182 printable / 0 zero / 3 binary (all LF) bytes (§2–§3). Re-attribution load-bearing: recomputed start lands exactly on body4's `<?xml` header (`AMS667UK01`, §1), matching BODY3ROWS1 §3 label "next panel header" — this 4185B is the *next* panel's preceding header folded into body#3's slice, not body#3 post-close content (that is the preceding 499B segment, §1 note).

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`BODY3TAIL_OPEN3=234218 BODY3TAIL_TAILSTART=235034 BODY3TAIL_END=239219 BODY3TAIL_LEN=4185`
`BODY3TAIL_RUNS=4 BODY3TAIL_PRINT=4182 BODY3TAIL_ZERO=0 BODY3TAIL_BINARY=3`
`BODY3TAIL_ELEMTAGS=136 BODY3TAIL_DSI=86 BODY3TAIL_TIMING=36 BODY3TAIL_PANEL=4 BODY3TAIL_OTHER=10`
`BODY3TAIL_MDP=0 BODY3TAIL_BACKLIGHT=0 BODY3TAIL_REGISTER=0 BODY3TAIL_PANELNAME=AMS667UK01 BODY3TAIL_NEXTOPEN=239219`

## 1. Live binary + tail bounds (recomputed from BODY3ROWS1 segments)

Tree binary (DSIXML1 §1 / BODY3ROWS1 §1 feed path): `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** token `d4c6d9b0…c1dde6` (full token above; no mismatch headline).

Opens re-verified `213822,228737,234218,239219,244143,249037`; `<?xml` ×6 @ `211892,224460,230033,235034,239958,244854`.
Tail start recomputed from BODY3ROWS1 §3 segment lengths: `234218+17+282+18+499=235034` (actual offset **235034**); tail = `[235034, 239219)` = **4185B** (next open − start). Segments before it: open tag 17 `[234218,234235)`, inner rows+LF 282 `[234235,234517)`, close tag 18 `[234517,234535)`, post-close 499 `[234535,235034)`.

Tail start coincides with `<?xml` @235034 (body4 header start, DSIXML1 §1); `<PanelName>` tag @235072, value `AMS667UK01` @235083 (DSIXML1 §2 body4). So the 4185B segment is body4's full preceding header `[<?xml, open4)` per DSIXML1 §1 method — BODY3ROWS1 §3 already labelled it "next panel header [235034,239219)". Note: BODY3HDR1's Backlight attrs (`234611`/`234656`/`234733`) sit in the preceding 499B post-close segment `[234535,235034)`, outside this tail (§2: Backlight=0 in tail).

## 2. Runs census — 4 runs (≤40), file order, token classes

Method: maximal printable runs `[\x20-\x7e]{4,}` in `[235034,239219)` at true file offsets (BODY3HDR1 §2 method). Runs #1/#4 quoted first120/last120 verbatim (full text is one contiguous XML stream); #2/#3 quoted whole. Run class is non-exclusive keyword presence; exclusive element-name census follows.

```
1 235034 len2341 first120=`<?xml version="1.0" encoding="utf-8"?><PanelName>AMS667UK01</PanelName><PanelDescription>LSI Single DSI Command Mode Pan` last120=`Pos> <DSITEvSyncInitVal>2400</DSITEvSyncInitVal> <DSILP11AtInit units="Bool">True</DSILP11AtInit> <DSIControllerMapping>` class=panel+dsi+timing-field
2 237376 len4 `  00` class=other (DSIControllerMapping value fragment between LFs)
3 237381 len24 ` </DSIControllerMapping>` class=dsi (close-tag fragment)
4 237406 len1813 first120=` <DSITimingCLKZeroOverride units="Bool">True</DSITimingCLKZeroOverride> <DSITimingCLKPrepareOverride units="Bool">True</` last120=` units="integer">0x3B</DSITimingCLKPreValue> <DSITimingCLKPostValue units="integer">0x10</DSITimingCLKPostValue></Group>` class=dsi+timing (DSITiming* elements)
```

Runs #1–#4 tile the tail except 3 LF bytes (§3). Run #4 ends exactly at 239219 with `</Group>` (last 8B).

Element-name census (exclusive, method stated): element tag names via `</?(name)` in tail — **136 occurrences, 66 distinct** (+1 `?xml` declaration = 137 `<...>` tags total). Exclusive class by priority: panel (`Panel` in name) > dsi (name starts `DSI`) > mdp (`mdp` ci) > backlight (`backlight` ci) > timing (name contains `Timing|Active|Porch|Sync|Border|Polarity|Polairty`) > register-name (`register` ci) > other.

| class | tag occurrences | distinct examples |
|---|---|---|
| dsi | **86** | `DSIChannelId`, `DSILanes`, `DSIBitClockFrequency`, `DSIControllerMapping`, `DSITimingCLKZeroOverride`… (DSI-prefix wins over embedded `Timing`) |
| timing | **36** | `HorizontalActive`, `VerticalFrontPorch`, `VerticalSyncPulse`, `InvertVsyncPolairty` [sic], `BorderColor`… |
| panel | **4** | `PanelName`×2 tags, `PanelDescription`×2 tags |
| other | **10** | `Group`×6 tags, `InterfaceType`×2, `InterfaceColorFormat`×2 |
| mdp / backlight / register-name | **0 / 0 / 0** | no element matches |

Top classes: **dsi 86 > timing 36 > other 10 > panel 4** (sum 136). Non-exclusive substring counts (ci, whole tail) cross-check overlaps: `DSI`=92 (86 element tags + `DSI` in PanelDescription text + `id="DSI Interface"` + 4 `units="DSI_…"` attrs), `Timing`=53 (52 `DSITiming*` tags + `id="Active Timing"`), `Panel`=5 (4 tags + description text), `MDP`=0, `Backlight`=0, `Register`=0. Groups present: `Active Timing`, `Display Interface`, `DSI Interface`. Spot values: `HorizontalActive`=`1080` @235257, `VerticalActive`=`2400` @235712.

## 3. Byte-class profile + next-body boundary

| class | bytes | detail |
|---|---|---|
| printable `0x20–0x7E` | **4182** | 99.93% of 4185 |
| zero `0x00` | **0** | — |
| binary (non-printable, non-zero) | **3** | all LF `0x0A` @237375, 237380, 237405; tab=0, CR=0 |

`4182+0+3=4185` ✓. Verdict from counts: **structured-text** (near-total printable XML, zero NULs, only LF separators) — not a binary blob.

Boundary confirm: next-body header at 239219 — first run there is `239219 `<DSIInitSequence>05 11 00`` (body4 open + first hex row), exactly at tail end; tail itself ends `</Group>` before it. No gap/overlap.

## 4. Interpretation

**VERDICT: BODY3TAIL-CLASSIFIED** — 4185B tail is body4 (`AMS667UK01`) panel XML header text (DSI/timing-dominated element census §2, structured-text byte profile §3), re-attributed from the task's "body#3 tail" framing (§1). Gaps/residual: (a) exclusive classes use stated prefix/lexical priority — `DSITiming*` elements are dsi-classed exclusive counts while also carrying the Timing substring (53 non-exclusive, §2), so top-class order is method-dependent, both counts quoted; (b) element values beyond §2 spot values not individually tabulated (strings scope) and replay semantics not decoded (caps: no disassembler).

## 5. Harness

`scripts/test-body3tail1.py` (stdlib only, ≤30s): live re-extract asserts §1–§3 actuals — size/sha MATCH, opens/xmls, tail bounds recomputed `open3+17+282+18+499`, 4 runs exact (offset/len/first120/last120, each quoted in this audit), element census 136/66 + exclusive class counts + substring ci counts, groups, byte profile 4182/0/3 + LF offsets, PanelName/HorizontalActive/VerticalActive value+offset, next-body first run @239219, tail ends `</Group>`, audit machine tokens. `--seed` flips `BODY3TAIL-CLASSIFIED`→`BODY3TAIL-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-body3tail1/` self-cleaned + verified absent every run. Logs: `logs/phase-body3tail1-harness.log`, `logs/phase-body3tail1-seed.log`, `logs/phase-body3tail1-harness-postclean.log`, `logs/phase-body3tail1-cleanup.log`.
