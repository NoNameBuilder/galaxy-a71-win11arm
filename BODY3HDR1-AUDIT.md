# BODY3HDR1 audit — body#3 window [open, open+600B) timing tokens in stock DisplayDxe.efi

Lane BODY3HDR1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings/parse only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-body3hdr1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `DSIXML1-AUDIT.md` (body opens, header method `[<?xml, open)`, `Active`×5 timing-only claim, `DisplayPrimaryFlags` only #1/#2, body3 `AMB667UM06` slice 5001B), `PANELID1-AUDIT.md` (header names ±64B method, `PanelId`=0 all headers). BODY3ROWS1 scratch not read (parallel lane); row parse not used here.

**VERDICT: BODY3HDR-PARTIAL** — the task window extract is complete (§2: 30 printable runs ≤30, §3: 60 bounded pure-number tokens with exact offsets), but the window `[open3, open3+600B)` = `[234218, 234818)` contains **zero** named timing tokens: case-insensitive `Active`/`Timing`/`Width`/`Height`/`Clock` = 0 each (§2), and `1080`/`2400` are absent (§3, also `4096` absent). The only named tags/attrs in the window are the init/term sequence tags and a Backlight group (§2). Named panel timing for body3 sits upstream of the open in the preceding header per DSIXML1 quotes (§4) — outside this lane's window.

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`BODY3HDR_OPENS=213822,228737,234218,239219,244143,249037 BODY3HDR_OPEN3=234218 BODY3HDR_GAP3=5001 BODY3HDR_CLOSE3=234517`
`BODY3HDR_WIN=234218..234818 BODY3HDR_RUNS=30 BODY3HDR_NUMTOK=60 BODY3HDR_TIMINGNAME=0`
`BODY3HDR_1080=N BODY3HDR_2400=N BODY3HDR_4096=N BODY3HDR_PANELID=0 BODY3HDR_DPF=0`

## 1. Live binary + body#3 re-location

Tree binary (DSIXML1 §1 / PANELID1 §1 feed path): `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** token `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (no mismatch headline).

Open marker `<DSIInitSequence>` ×6 @ 213822, 228737, **234218**, 239219, 244143, 249037 — body#3 open actual **234218**, expected 234218, MATCH. Body#3 gap (next open − open3) = 239219 − 234218 = **5001B** (DSIXML1 §1/§2 slice). Body#3 close `</DSIInitSequence>` @ **234517** (open+299). Task window `[234218, 234818)` therefore spans: init hex rows (runs #1–#23), close + term hex rows (#24–#27), Backlight group (#28–#30), then non-printable bytes to the window end (§2 note).

Terminology note (load-bearing): DSIXML1 §1 defines *header* as `[<?xmlstart, open)` (upstream of the open). This lane follows the task-literal window `[open, open+600B)` despite the task calling it "header" — the consequence is §4: no named timing fields live in this post-open window.

## 2. Window extract — printable runs (file order, 30 ≤30)

Method: maximal printable runs `[\x20-\x7e]{4,}` in `[234218, 234818)`, at true file offsets, quoted verbatim. Timing-name column: case-insensitive `Active|Timing|Width|Height|Clock` hits in that run. Numeric column: §3 bounded pure-number tokens in that run (`value@offset`).

| # | run (offset `verbatim`) | Active/Timing/Width/Height/Clock (ci) | pure-number tokens |
|---|---|---|---|
| 1 | 234218 `<DSIInitSequence>05 11 00` | none | 05@234235, 11@234238, 00@234241 |
| 2 | 234244 `FF 0A` | none | — |
| 3 | 234250 `29 F0 5A 5A` | none | 29@234250 |
| 4 | 234262 `29 35 00` | none | 29@234262, 35@234265, 00@234268 |
| 5 | 234271 `29 F0 A5 A5` | none | 29@234271 |
| 6 | 234283 `29 2A 00 00 04 37` | none | 29@234283, 00@234289, 00@234292, 04@234295, 37@234298 |
| 7 | 234301 `29 2B 00 00 09 5F` | none | 29@234301, 00@234307, 00@234310, 09@234313 |
| 8 | 234319 `29 F0 5A 5A` | none | 29@234319 |
| 9 | 234331 `29 FC 5A 5A` | none | 29@234331 |
| 10 | 234343 `29 E5 13` | none | 29@234343, 13@234349 |
| 11 | 234352 `29 ED 00 4C` | none | 29@234352, 00@234358 |
| 12 | 234364 `29 F0 A5 A5` | none | 29@234364 |
| 13 | 234376 `29 FC A5 A5` | none | 29@234376 |
| 14 | 234388 `29 F0 5A 5A` | none | 29@234388 |
| 15 | 234400 `29 53 20` | none | 29@234400, 53@234403, 20@234406 |
| 16 | 234409 `29 51 03 FF` | none | 29@234409, 51@234412, 03@234415 |
| 17 | 234421 `29 F0 A5 A5` | none | 29@234421 |
| 18 | 234433 `29 F0 5A 5A` | none | 29@234433 |
| 19 | 234445 `29 B9 00 80 E8 09 00 00 00 11 03` | none | 29@234445, 00@234451, 80@234454, 09@234460, 00@234463, 00@234466, 00@234469, 11@234472, 03@234475 |
| 20 | 234478 `29 F0 A5 A5` | none | 29@234478 |
| 21 | 234490 `FF 6E` | none | — |
| 22 | 234496 `FE 00 00 00` | none | 00@234499, 00@234502, 00@234505 |
| 23 | 234508 `29 29 00` | none | 29@234508, 29@234511, 00@234514 |
| 24 | 234517 `</DSIInitSequence><DSITermSequence> 05 28 00` | none | 05@234553, 28@234556, 00@234559 |
| 25 | 234562 ` FF 14` | none | 14@234566 |
| 26 | 234569 ` 05 10 00` | none | 05@234570, 10@234573, 00@234576 |
| 27 | 234579 ` FF 78` | none | 78@234583 |
| 28 | 234586 `</DSITermSequence><Group id='Backlight Configuration'> <BacklightType units='MDP_Panel_BacklightType'>0</BacklightType>` | none | 0@234688 |
| 29 | 234706 ` <BacklightPmicControlType units='MDP_PmicBacklightControlType'>0</BacklightPmicControlType>` | none | 0@234770 |
| 30 | 234799 `</Group>` | none | — |

Run count **30** (≤30 cap exact). Timing-name hits: `Active`=0, `Timing`=0, `Width`=0, `height`=0 (ci), `Clock`=0 in every run and in the whole window. Tag/attribute tokens with values (name=value, verbatim, runs #28–#29 only):

```
234611 id='Backlight Configuration'
234656 units='MDP_Panel_BacklightType'
234733 units='MDP_PmicBacklightControlType'
```

Element text values in those runs: `<BacklightType …>0</BacklightType>` (`0` @234688), `<BacklightPmicControlType …>0</…>` (`0` @234770) — both Backlight, not timing. `PanelId` = 0 and `DisplayPrimaryFlags` = 0 in the window (live count). Run #30 ends @234807; window tail `[234807, 234818)` is non-printable (separates runs, no run ≥4 there).

## 3. Numeric-as-strings — pure-number tokens + 1080/2400 presence

Method: within the §2 runs only, a pure-number token = maximal digit sequence bounded by non-alphanumeric (or run edge): regex `(?<![A-Za-z0-9])\d+(?![A-Za-z0-9])`. Digits attached to letters are hex bytes, not pure numbers, and are excluded (e.g. `F0`, `0A`, `2A`, `5F`, `B9`, `E8`, `6E` contribute no token). Value+offset for every token, file order (**60** total):

```
05@234235,11@234238,00@234241,29@234250,29@234262,35@234265,00@234268,29@234271,29@234283,00@234289,00@234292,04@234295,37@234298,29@234301,00@234307,00@234310,09@234313,29@234319,29@234331,29@234343,13@234349,29@234352,00@234358,29@234364,29@234376,29@234388,29@234400,53@234403,20@234406,29@234409,51@234412,03@234415,29@234421,29@234433,29@234445,00@234451,80@234454,09@234460,00@234463,00@234466,00@234469,11@234472,03@234475,29@234478,00@234499,00@234502,00@234505,29@234508,29@234511,00@234514,05@234553,28@234556,00@234559,14@234566,05@234570,10@234573,00@234576,78@234583,0@234688,0@234770
```

These values are init/term hex-row bytes (runs #1–#27, e.g. `05 11 00`, `29 2A 00 00 04 37`, `29 B9 00 80 E8 09…`) plus the two Backlight `0` values — none is a named timing field (no `Active`/`Width`/`Height`/clock name attaches to any of them in-window).

`1080` presence in window: **N** (0 hits, no positions). `2400` presence: **N** (0 hits, no positions). `4096` presence: **N** (0 hits). No `1080x2400` (or `4096x1080`) pair exists in `[234218, 234818)`.

## 4. Interpretation — why PARTIAL, not TIMING-NAMED

NAMED timing tokens (name+value pairs such as `HorizontalActive`/`VerticalActive`/clock fields) do not occur in `[open, open+600B)`: §2 timing-name column is `none` for all 30 runs. The window is post-open content: DSI init hex rows, term hex rows, Backlight group.

DSIXML1-quoted context only (not re-parsed as this lane's evidence): DSIXML1 §2 body3 `<PanelDescription>` = `LSI Single DSI Command Mode Panel (1080x2400 24bpp)` in the preceding header `[230033, 234218)`; DSIXML1 §5: `Active`×5 in all 6 headers, timing fields only (e.g. `<Group id="Active Timing">`, `<HorizontalActive>`, `<VerticalActive>`), `DisplayPrimaryFlags` only bodies #1/#2, absent #3–#6; PANELID1 §3: `PanelId` = 0 in all 6 headers. So body3's named timing (incl. the `1080x2400` text) is upstream of the open, consistent with §3's in-window absence. PAIRTABLE1 context (task premise, not re-checked here): no `1080x2400`/`4096x1080` pair in its pair table — likewise §3 in-window.

**VERDICT: BODY3HDR-PARTIAL** — run+value table complete for the literal `[open, open+600B)` window (§2/§3), but no named timing tokens in-window; named timing is upstream per DSIXML1 quotes (§4). Residual: upstream header timing values were not re-extracted in this lane (window scope + DSIXML1-quotes basis); hex-row semantics (BODY3ROWS1 lane) not decoded here.

## 5. Harness

`scripts/test-body3hdr1.py` (stdlib only, ≤30s): live re-extract asserts §1–§3 actuals — size/sha, all 6 opens, body3 open/gap/close, window bounds, 30 runs exact (offset+verbatim, and each run line present in this audit), timing-name ci counts =0, attr tokens exact, 60 pure-number tokens exact (offset+value) + compact list present in this audit, `1080`/`2400`/`4096`/`PanelId`/`DisplayPrimaryFlags` =0 in window, audit machine tokens. `--seed` flips `BODY3HDR-PARTIAL`→`BODY3HDR-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-body3hdr1/` self-cleaned + verified absent every run. Logs: `logs/phase-body3hdr1-harness.log`, `logs/phase-body3hdr1-seed.log`, `logs/phase-body3hdr1-harness-postclean.log`, `logs/phase-body3hdr1-cleanup.log`.
