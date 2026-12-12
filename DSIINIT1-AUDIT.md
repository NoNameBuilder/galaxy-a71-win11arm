# DSIINIT1 audit — DSI/panel init-sequence census in stock DisplayDxe.efi

Lane DSIINIT1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers. Python stdlib strings only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-dsiinit1/` (harness-created, deleted + verified absent every run). Read-only binary hash spot. Read first: `SIMPLEFB1-AUDIT.md` (§3 tree `.efi` path/size/sha), `GOP1-AUDIT.md` (§2 `DSIInitSequence`/`samsung_panel_*` tokens + counts method).

**VERDICT: DSIINIT-SEQUENCE-EVIDENCED** — tree `DisplayDxe.efi` embeds 6 paired XML `<DSIInitSequence>…</DSIInitSequence>` bodies (hex byte rows, 17–282B) under panel XMLs (§3), not names only. First-hit windows alone are names/code strings (§2) — tables sit downstream at 213822–249037. Residual: strings-only evidence; hex-row semantics / replay path not decoded (no disasm, caps).

Machine tokens (harness re-counts live):
`DISPLAYDXE_EFI_SIZE=323584 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`DSIInitSequence ascii=14 utf16le=0 samsung_panel ascii=3 utf16le=0 mdp ascii=3 utf16le=0 dsi ascii=34 utf16le=0 panel_ ascii=34 utf16le=0 init_sequence ascii=0 utf16le=0 S6E3FA9 ascii=14 utf16le=0`
`DSIINIT_XML_OPEN=6 DSIINIT_XML_CLOSE=6 DSITERM_XML_OPEN=4`

## 1. Live binary + token census (ASCII + UTF-16LE, case-sensitive)

Tree binary (SIMPLEFB1 §3 feed path): `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`
Live: size **323584**, sha256 **MATCH** SIMPLEFB1 token `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` (no mismatch headline).

Method: `bytes.count(token)` ASCII; `bytes.count(token.encode('utf-16le'))` UTF-16LE; case-sensitive, no folding (lowercase `mdp`/`dsi` ≠ uppercase `MDP`/`DSI`).

| token | ASCII | UTF-16LE | offsets (first/last or all) |
|---|---|---|---|
| `DSIInitSequence` | 14 | 0 | all: 183020, 213823, 213858, 228738, 228786, 234219, 234519, 239220, 239463, 244144, 244381, 249038, 249191, 259652 |
| `samsung_panel` | 3 | 0 | all: 195554, 196089, 196532 |
| `mdp` | 3 | 0 | all: 191765, 192101, 192437 (336B apart, same clock-name substring pattern) |
| `dsi` | 34 | 0 | first 188748, last 211303 |
| `panel_` | 34 | 0 | first 195562, last 244829 |
| `init_sequence` | 0 | 0 | none (snake_case absent; camelCase `InitSequence` is the form present) |
| `S6E3FA9` | 14 | 0 | first 210112, last 235015 — re-verifies GOP1 inner/`.efi` count **14** |

## 2. ±128B windows at first hits (14 runs quoted total, ≤25)

Method: window `[hit-128, hit+128)`; quoted runs = full printable runs (≥4, `[\x20-\x7e]`) overlapping the window, at true file offsets.

First `DSIInitSequence` hit @ **183020**, window `[182892, 183148)` — 5 runs, param-name list only (16B spacing), no command rows:
```
183020 DSIInitSequence
183036 DSITermSequence
183052 I2CInitSequence
183068 I2CTermSequence
183084 MDPLib: MDPPlatformConfigure(MDPPLATFORM_CONFIG_GETPANELCONFIG) failed!
```

First `samsung_panel` hit @ **195554**, window `[195426, 195682)` — 9 runs, code/log strings, `samsung_panel_reset` is a function-name string amid log format strings:
```
195421 [%04x] : %08x %08x %08x %08x
195451 =============[END] DSI Reg DUMP==============
195498 %a print_out_cnt : %d ERROR
195527 dump_dsi
195536 %a enable : %d++
195554 samsung_panel_reset
195574  %a : No reset gpio..
195597 DisplayDxe: Locate TLMM protocol failed!
195639 DisplayDxe: Locate PMIC_GPIO protocol failed!
```
(195421 run starts 5B before window, overlaps it.)

## 3. Sequence structure — clustered XML tables downstream, names scattered upstream

Decomposition of `DSIInitSequence` ×14 = **2 standalone** param names (183020 §2 + 259652) + **6 open-tag** hits + **6 close-tag** hits. `<DSIInitSequence>` ×6, `</DSIInitSequence>` ×6.

XML init bodies (tag offset = token offset −1 open / −2 close; body = bytes between tags; lines = non-empty lines):

| open tag @ | panel (`<PanelName>` preceding) | bodyB | lines | body head |
|---|---|---|---|---|
| 213822 | VirtioDSI | 17 | 1 | `32 00 00` |
| 228737 | AMS622MR01 | 30 | 3 | `FF a0` … |
| 234218 | AMB667UM06 | 282 | 23 | `05 11 00` / `FF 0A` / `29 F0 5A 5A` … |
| 239219 | AMS667UK01 | 225 | 18 | `05 11 00` / `FF 0A` / `29 F0 5A 5A` … |
| 244143 | AMS646UJ01 | 219 | 17 | `05 11 00` / `FF 0A` / `29 F0 5A 5A` … |
| 249037 | AMS670TA01 | 135 | 12 | `05 11 00` / `FF 0A` / `29 F0 5A 5A` … |

Cluster from run offsets: open-tag gaps **14915, 5481, 5001, 4924, 4894** — four opens (234218–249037) spaced ~4.9–5.5kB inside consecutive panel XML runs (~1838–2040B runs), preceded by two earlier isolated panels (213822, 228737). Last four bodies share the identical 3-row head above, then diverge (23/18/17/12 lines) — repeated command-table-like hex rows per panel, not one name list. Supporting: `<DSITermSequence>` ×4 opens @ 234535, 239479, 244397, 249207 (gaps 4944, 4918, 4810), each body byte-identical (harness-asserted).

Contrast (names-only zones): `samsung_panel` hits @ 195554, 196089, 196532 (gaps 535, 443) sit in the code-string area ~150kB before the first XML body — scattered function names (`samsung_panel_reset` §2, `_power_up`, `_select_xml_data`), consistent with code selecting among the downstream XML tables, not tables themselves.

**VERDICT: DSIINIT-SEQUENCE-EVIDENCED** — sequence bodies exist as embedded XML hex-row tables (§3), even though both first-hit windows (§2) are names/code strings only. Tables are XML text rows in long panel runs, not a decoded binary DCS struct; row semantics/replay code path out of strings-only scope.

## 4. Harness

`scripts/test-dsiinit1.py` (stdlib only, ≤30s): live re-extract asserts §1–§3 actuals — size/sha vs SIMPLEFB1 token, ASCII+UTF-16LE counts for all 7 tokens, all/first/last offsets named in §1, ±128B window run lists exact (14 runs), XML open/close offsets + body sizes/line counts + gaps + preceding panel names, term-body identity, S6E3FA9×14, audit machine tokens. `--seed` flips `DSIINIT-SEQUENCE-EVIDENCED`→`DSIINIT-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-dsiinit1/` self-cleaned + verified absent every run. Logs: `logs/phase-dsiinit1-harness.log`, `logs/phase-dsiinit1-seed.log`, `logs/phase-dsiinit1-harness-postclean.log`, `logs/phase-dsiinit1-cleanup.log`.
