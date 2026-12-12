# A715FDTS1-AUDIT — `a715f` content-token hunt in found sm7150 DTS files

Lane A715FDTS1. LIGHT: no builds, no device, no network, no QEMU. Python stdlib read/grep only, `nice -n 10`, ≤45s wall hard cap (per-file ≤5s, skip >2MB counted). Scratch only `tmp/phase-a715fdts1/`, removed and verified absent (§5). Read-only trees.

Verdict: A715FDTS-CONTENT-FOUND. `sm7150-samsung-a715f.dts` filename absent (DTSMAP1 3/4, DTSHUNT1 filename search absent), but its device content is present under other filenames — chiefly `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` (59218): line 3 ` * Samsung Galaxy A71 (SM-A715F)` and line 26 `model = "Samsung Galaxy A71 (SM-A715F)";`.

## 1. Scope + token counts (live re-grep)

Scope = DTSHUNT1 genuine-sm7150 files, 18 paths verbatim from `DTSHUNT1-AUDIT.md` §2 rows 4–8, 10–22 (22 hits / 18 genuine). Dirs: rows 4–8 under `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/`; rows 10–22 under `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/`. Live existence spot: 18/18 present, sizes match DTSHUNT1 table, 0 skipped (>2MB: 0; largest 498026).

Method: case-insensitive raw substring count per token (`low.count(token)`, tokens `a715f`, `a71`, `galaxy`, `samsung`) over full file text. `a71` counts in overlays include hex `0x…a71…` substrings in lut-data lines — raw-count artefact, not device evidence; device evidence is §2 model lines.

| # (DTSHUNT1 row) | basename | size | a715f | a71 | galaxy | samsung |
|---|---|---|---|---|---|---|
| 4 | `.sm7150-samsung-a71-uk01.dtb.dts.tmp` | 133892 | 1 | 32 | 2 | 37 |
| 5 | `.sm7150-samsung-a71.dtb.dts.tmp` | 133460 | 1 | 29 | 2 | 33 |
| 6 | `sm7150-samsung-a71-uk01.dts` | 911 | 1 | 4 | 1 | 4 |
| 7 | `sm7150-samsung-a71.dts` | 59218 | 2 | 15 | 3 | 16 |
| 8 | `sm7150.dtsi` | 96217 | 0 | 5 | 0 | 2 |
| 10 | `sm7150-sec-a71-eur-overlay-r00.dts` | 422743 | 0 | 10 | 0 | 53 |
| 11 | `sm7150-sec-a71-eur-overlay-r01.dts` | 425114 | 0 | 10 | 0 | 67 |
| 12 | `sm7150-sec-a71-eur-overlay-r02.dts` | 433240 | 0 | 10 | 0 | 77 |
| 13 | `sm7150-sec-a71-eur-overlay-r03.dts` | 434062 | 0 | 10 | 0 | 77 |
| 14 | `sm7150-sec-a71-eur-overlay-r04.dts` | 449892 | 0 | 10 | 0 | 137 |
| 15 | `sm7150-sec-a71-eur-overlay-r05.dts` | 450080 | 0 | 10 | 0 | 137 |
| 16 | `sm7150-sec-a71-eur-overlay-r06.dts` | 454575 | 0 | 10 | 0 | 139 |
| 17 | `sm7150-sec-a71-eur-overlay-r07.dts` | 454763 | 0 | 10 | 0 | 139 |
| 18 | `sm7150-sec-m51-eur-overlay-r00.dts` | 458653 | 0 | 3 | 0 | 122 |
| 19 | `sm7150-sec-m51-eur-overlay-r01.dts` | 458935 | 0 | 3 | 0 | 122 |
| 20 | `sm7150-sec-m51-eur-overlay-r02.dts` | 497734 | 0 | 3 | 0 | 215 |
| 21 | `sm7150-sec-m51-eur-overlay-r04.dts` | 497976 | 0 | 3 | 0 | 215 |
| 22 | `sm7150-sec-m51-eur-overlay-r05.dts` | 498026 | 0 | 3 | 0 | 207 |
| **total (18 files)** | | | **5** | **180** | **8** | **1799** |

Hit lines (all 5 `a715f` occurrences, path+line ≤15 quoted):

- `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts:3`: ` * Samsung Galaxy A71 (SM-A715F)`
- `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts:26`: `	model = "Samsung Galaxy A71 (SM-A715F)";`
- `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71-uk01.dts:3`: ` * Samsung Galaxy A71 (SM-A715F), board revisions r02/r03.`
- `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/.sm7150-samsung-a71-uk01.dtb.dts.tmp:4114`: ` model = "Samsung Galaxy A71 (SM-A715F)";`
- `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/.sm7150-samsung-a71.dtb.dts.tmp:4112`: ` model = "Samsung Galaxy A71 (SM-A715F)";`

`a715f` appears in 4/18 files (rows 4, 5, 6, 7), 0 in all 13 overlays and `sm7150.dtsi`. Expected path `sm7150.dtsi` rows: `a71` 5 (comments, e.g. line 6–7 `Samsung/LineageOS downstream device trees … A71 board overlay`), `galaxy` 0, `a715f` 0.

## 2. Model/compatible lines (≤10 quoted verbatim)

Lines containing `model`/`compatible` with `samsung`/`galaxy`/`a71` tokens, short lines only:

1. `sm7150-samsung-a71.dts:26`: `	model = "Samsung Galaxy A71 (SM-A715F)";`
2. `sm7150-samsung-a71.dts:27`: `	compatible = "samsung,a71", "qcom,sm7150";`
3. `sm7150-samsung-a71.dts:2320`: `	model = "Samsung Galaxy A71";`
4. `.sm7150-samsung-a71-uk01.dtb.dts.tmp:4114`: ` model = "Samsung Galaxy A71 (SM-A715F)";`
5. `.sm7150-samsung-a71-uk01.dtb.dts.tmp:4115`: ` compatible = "samsung,a71", "qcom,sm7150";`
6. `.sm7150-samsung-a71.dtb.dts.tmp:4112`: ` model = "Samsung Galaxy A71 (SM-A715F)";`
7. `.sm7150-samsung-a71.dtb.dts.tmp:4113`: ` compatible = "samsung,a71", "qcom,sm7150";`
8. `sm7150-sec-a71-eur-overlay-r07.dts:4`: `	model = "Samsung A71 PROJECT Rev0.7 (board-id,07)";`
9. `sm7150-sec-a71-eur-overlay-r00.dts:4`: `	model = "Samsung A71 PROJECT Rev0.0 (board-id,00)";`
10. `sm7150-sec-m51-eur-overlay-r00.dts:4`: `	model = "Samsung M51 PROJECT Rev0.0 (board-id,00)";` (sibling, not A71)

Any A71-device DTS under other filename: **Y**. `sm7150-samsung-a71.dts` (row 7) is itself the SM-A715F device DTS (lines 3, 26–27 above); `sm7150-samsung-a71-uk01.dts` (row 6, 911) is its r02/r03 variant (`#include "sm7150-samsung-a71.dts"` line 12, header line 3); rows 4–5 are build `.tmp` expansions of rows 6–7 carrying the same root model/compatible. The 8 `sec-a71` overlays (rows 10–17) name `Samsung A71 PROJECT Rev…` but contain no `a715f` token. Note `sm7150.dtsi:49` `* node is modelled (disabled, no alt-mode on A71)` is a comment false-positive for `model`, not a root model line.

## 3. Board-variant spot — `sm7150-samsung-*` filenames

Verbatim `sm7150-samsung-*` names in found list (4):

- `.sm7150-samsung-a71-uk01.dtb.dts.tmp` (133892, build tmp)
- `.sm7150-samsung-a71.dtb.dts.tmp` (133460, build tmp)
- `sm7150-samsung-a71-uk01.dts` (911, variant)
- `sm7150-samsung-a71.dts` (59218, root device DTS)

Nearest sibling boards: `sm7150-samsung-a71.dts` ↔ `sm7150-samsung-a71-uk01.dts` (uk01 = A71 board revisions r02/r03 per its line 3; root file covers r06/r07 unit per uk01 line 5 comment). No `sm7150-samsung-a715f*` filename in list. Other found families for contrast: `sm7150.dtsi` (SoC include, row 8) and `sm7150-sec-{a71,m51}-eur-overlay-r*` (13 overlays, rows 10–22) — different prefix (`sec-`, not `samsung-`).

## 4. Harness

`scripts/test-a715fdts1.py` (stdlib only, ≤45s): live re-grep of the same 18 files asserting existence/sizes, per-token per-file counts and totals (a715f 5, a71 180, galaxy 8, samsung 1799), the 5 `a715f` lines and §2 model/compatible lines verbatim, and this audit's tokens. `--seed` flips `A715FDTS-CONTENT-FOUND` → `A715FDTS-CONTENT-FOUNX` in a scratch copy under `tmp/phase-a715fdts1/seed/`, token check FAILs rc1, scratch copy removed by the seed run itself. Results: normal PASS rc0 (`logs/phase-a715fdts1-harness.log`), seed FAIL rc1 (`logs/phase-a715fdts1-seed.log`), post-cleanup PASS rc0 (`logs/phase-a715fdts1-harness-postclean.log`).

## 5. Cleanup / scope

Scratch `tmp/phase-a715fdts1/` created only by seed run, removed by it, verified absent after seed and after post-cleanup PASS (§4 logs). Read-only trees untouched; no modifications outside deliverables (`A715FDTS1-AUDIT.md`, `scripts/test-a715fdts1.py`, `logs/phase-a715fdts1-*.log`).

## Verdict

A715FDTS-CONTENT-FOUND — 18/18 files scanned, 0 skipped >2MB, totals a715f 5 / a71 180 / galaxy 8 / samsung 1799. `a715f` content lives in `sm7150-samsung-a71.dts` lines 3 + 26 (`model = "Samsung Galaxy A71 (SM-A715F)";`, line 27 `compatible = "samsung,a71", "qcom,sm7150";`), its uk01 variant and their `.tmp` expansions — no file named `sm7150-samsung-a715f.dts` exists in scope.
