# GUIDE33 audit — r09rev pending-build row consistency census (report only)

Lane GUIDE33. **NO EMULATION/QEMU, NO builds, no doc edits** (report only). Python harness only (`nice -n 10`, ≤60 s). Scratch only `tmp/phase-guide33/` (removed at end, verified absent). Logs: `logs/phase-guide33-*.log`. Harness: `scripts/test-guide33.py`.

## 0. Snapshot (snapshot-or-absent, stated each)

- Census time (UTC): `2026-12-11T23:33:52Z`; HEAD `git rev-parse HEAD` = `d3881cfd61eace21e6a2bb939c3215f6222a7639` (read-only; sibling lanes may move HEAD mid-lane — census keys to file contents/line counts below).
- `R09FD4-AUDIT.md` (sibling, build in flight): **ABSENT** at census. `out/Mu-a71-boot-r09rev.img`: **ABSENT** at census. Live tokens above are snapshot-or-absent only, not a PASS/FAIL claim.
- Line counts: `OUTCOME-AUDIT.md` 177; `BISECT-PROTOCOL.md` 542; `TEST-GUIDE.md` 651; `PHOTO-INTAKE.md` 48; `SPECX2-AUDIT.md` 180.
- Method: literal substring `r09rev` (case-sensitive), one table row per matching line. Columns: sha-like token on line = `[0-9a-f]{40,}` or `[0-9a-f]{8}…`; size digits = `\d{6,}` contiguous; pending-build = literal `pending-build` on that same line.
- **TOTAL-OCC: 50** occurrences on **TOTAL-LINES: 43** lines (OUTCOME 8 occ/7 lines, BISECT-PROTOCOL 2/1, TEST-GUIDE 1/1, PHOTO-INTAKE 2/1, SPECX2 37/33).

**Invented digits: NO — zero invented size/sha digits on any r09rev line.** No line in §1 carries a 40+-hex token attributed to r09rev and none carries a ≥6-digit size token. The only sha-like token on any r09rev line is `SPECX2-AUDIT.md:18` `9edb9098…`, the `ASSETS3-AUDIT.md` file-hash prefix on that line, not an r09rev img sha. Small numerals on r09rev-img lines are identifiers/dates only (`R26`, `R09FD3`, `2-B1c`, `2026-12-12`) plus OUTCOME's labelled expect-counts `87 desc, Heap 2/1` (R09SPEC expect for V-R09only, not img bytes/sha). This matches `SPECX2-AUDIT.md` §2 ("zero invented size/sha digits on any r09rev line").

## 1. Census — every `r09rev` line (file:line + verbatim line)

| File:Line | occ | sha-like token on line | size digits ≥6 | pending-build on line | Verbatim line |
|---|---|---|---|---|---|
| OUTCOME-AUDIT.md:25 | 1 | — | — | no | > **Delta 2026-12-12 (OUTCOME4):** no r09rev flash row existed and |
| OUTCOME-AUDIT.md:26 | 1 | — | — | no | > `R09FD3-AUDIT.md` is STOP NEGATIVE (no FD/img; `out/Mu-a71-boot-r09rev.img` |
| OUTCOME-AUDIT.md:30 | 1 | — | — | no | > no r09rev-absent claim). |
| OUTCOME-AUDIT.md:48 | 1 | — | — | YES | \| `R09FD3-AUDIT.md` (sibling) \| PRESENT STOP NEGATIVE, no img (2026-12-12 OUTCOME4 snapshot) — `out/Mu-a71-boot-r09rev.img` ABSENT pending-build, no size/sha claimed; R09SPEC expect for V-R09only: 87 desc, Heap 2/1, WLAN present (R09FD3 record; snapshot re-checked OUTCOME4, no img hash) \| |
| OUTCOME-AUDIT.md:96 | 2 | — | — | YES | \| R26 \| `out/Mu-a71-boot-r11rev.img` (only after B1-outcome via R22, and R11-split in B1 sequence; sequence-gated, not immediate next flash) \| first: SEC banner · last: post-DxeCore text, not a Length ASSERT (R11-split FAIL pattern) · ASSERT Length: no · `MemoryBaseAddress=`: yes verbatim · `Exception at`: no · frozen: yes (V-R11only fails DxeCore, no pass) \| (B1-split R09-only) \| `out/Mu-a71-boot-r09rev.img` — pending-build (R09FD3 STOP NEGATIVE, no FD/img; no size/sha claimed; R09SPEC V-R09only expect 87 desc, Heap 2/1); flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09; SPLITSPEC §4 quoted: "revert R08 first" (only PRE-DxeCore-RED row of R08/R09/R11), a V-R08only FAIL "moves to V-R09only, then V-R11only") \| ⚠ oversize-flag pending-build `out/Mu-a71-boot-r09rev.img` pending-build (size/sha pending-build, fit NOT claimed); size-gate: img size must be ≤ BOOT size else STOP (pit-parse) \| Next photo (only after that img is flashed on B1-sequence): whole screen at freeze/UI, last-first, `MemoryBaseAddress=` yes/no verbatim §2 fields. \| |
| OUTCOME-AUDIT.md:130 | 1 | — | — | YES | \| `out/Mu-a71-boot-r09rev.img` \| pending-build \| pending-build (no sha claimed) \| ⚠ oversize-flag pending-build (fit NOT claimed); flash-gated-on-B1-photo-sequence; pit gate still required \| |
| OUTCOME-AUDIT.md:169 | 1 | — | — | YES |   + r09rev pending-build R26 (2026-12-12 OUTCOME4 delta), |
| BISECT-PROTOCOL.md:25 | 2 | — | — | YES | \| 2-B1c — r09rev B1-split R09-only (only on B1 photo sequence after r11rev split; **asset only, not a fix**; pending-build/feed-blocked — R09FD3 STOP NEGATIVE, no FD/img, no size/sha claimed; flash gated on B1 photo sequence only, flash-gated-on-B1-photo-sequence (R08→R11→R09), sequence-gated after r11rev, not immediate next flash) \| `out/Mu-a71-boot-r09rev.img` \| pending-build \| pending-build (no sha claimed) \| |
| TEST-GUIDE.md:644 | 1 | — | — | YES | \| `out/Mu-a71-boot-r09rev.img` \| pending-build \| pending-build (no sha claimed) \| pending-build (no FD claimed) \| B1-split R09-only gated-on-B1-photo-sequence (R08→R11→R09) (V-R09only, NOT a fix); pending-build/feed-blocked — R09FD3 STOP NEGATIVE, no FD/img, no size/sha claimed; flash-gated-on-B1-photo-sequence only \| |
| PHOTO-INTAKE.md:48 | 2 | — | — | YES | - R09-split next-step (R26, B1-split R09-only, after R11): `r09rev` pending-build — `out/Mu-a71-boot-r09rev.img` pending-build (R09FD3 STOP NEGATIVE, no FD/img; no size/sha claimed), flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09); record: ____ |
| SPECX2-AUDIT.md:15 | 1 | — | — | no | (snapshot-or-absent — r09rev row ABSENT at lane start, landed |
| SPECX2-AUDIT.md:18 | 1 | 9edb9098… | — | no | `ASSETS3-AUDIT.md` `9edb9098…` (13/13 live match, r09rev ABSENT, |
| SPECX2-AUDIT.md:22 | 1 | — | — | no | invented size/sha digits on any r09rev line. Only absences |
| SPECX2-AUDIT.md:24 | 1 | — | — | no | r09rev omit-by-design), reported as spec in §3 — no edits.** |
| SPECX2-AUDIT.md:30 | 1 | — | — | no | † pending `Mu-a71-boot-r09rev.img` (absent asset, §2). Presence = |
| SPECX2-AUDIT.md:51 | 1 | — | — | no | \| † `Mu-a71-boot-r09rev.img` (pending) \| ✓ \| ✓ \| ✓ \| ✓ \| — \| |
| SPECX2-AUDIT.md:58 | 2 | — | — | no | PHOTO r09rev line present, TEST-GUIDE r09rev row present (mid-lane). |
| SPECX2-AUDIT.md:60 | 1 | — | — | no | ## 2. r09rev token audit (asset ABSENT — invented digits = wrong) |
| SPECX2-AUDIT.md:62 | 1 | — | — | no | Every line naming r09rev in each doc, verbatim (harness checked |
| SPECX2-AUDIT.md:66 | 1 | — | — | no | - **BISECT-PROTOCOL L25:** `\| 2-B1c — r09rev B1-split R09-only (only |
| SPECX2-AUDIT.md:71 | 1 | — | — | no |   after r11rev, not immediate next flash) \| \`out/Mu-a71-boot-r09rev.img\` |
| SPECX2-AUDIT.md:73 | 1 | — | — | no | - **OUTCOME L25–30 (delta):** `no r09rev flash row existed and` |
| SPECX2-AUDIT.md:75 | 1 | — | — | no |   \`out/Mu-a71-boot-r09rev.img\`` … `ABSENT at snapshot, no size/sha |
| SPECX2-AUDIT.md:77 | 1 | — | — | no |   gate row added accordingly;` … `no r09rev-absent claim).` |
| SPECX2-AUDIT.md:78 | 1 | — | — | no | - **OUTCOME L48:** `` `out/Mu-a71-boot-r09rev.img` ABSENT |
| SPECX2-AUDIT.md:81 | 2 | — | — | no | - **OUTCOME L96 (R26, r09rev cells):** `` `out/Mu-a71-boot-r09rev.img` |
| SPECX2-AUDIT.md:86 | 1 | — | — | YES |   \`out/Mu-a71-boot-r09rev.img\` pending-build (size/sha |
| SPECX2-AUDIT.md:88 | 1 | — | — | YES | - **OUTCOME L130:** `\| \`out/Mu-a71-boot-r09rev.img\` \| pending-build \| |
| SPECX2-AUDIT.md:91 | 1 | — | — | YES | - **OUTCOME L169:** `+ r09rev pending-build R26 (2026-12-12 |
| SPECX2-AUDIT.md:94 | 1 | — | — | YES |   R09-only, after R11): \`r09rev\` pending-build — |
| SPECX2-AUDIT.md:95 | 1 | — | — | YES |   \`out/Mu-a71-boot-r09rev.img\` pending-build (R09FD3 STOP |
| SPECX2-AUDIT.md:100 | 1 | — | — | YES |   `\| \`out/Mu-a71-boot-r09rev.img\` \| pending-build \| pending-build |
| SPECX2-AUDIT.md:106 | 1 | — | — | no | - **README:** no r09rev line (omit-by-design per README9-AUDIT: |
| SPECX2-AUDIT.md:110 | 1 | — | — | no | r09rev are identifiers/order/expect-counts, explicitly not size/sha |
| SPECX2-AUDIT.md:115 | 1 | — | — | no | r09rev line (harness guard, §4). |
| SPECX2-AUDIT.md:144 | 1 | — | — | no | (iii) README r09rev omit — correct per README9, do not add a |
| SPECX2-AUDIT.md:146 | 1 | — | — | no | absence is a token error: PHOTO naming only r08rev/r11rev/r09rev |
| SPECX2-AUDIT.md:154 | 1 | — | — | YES | in ≥1 doc incl. ASSETS3 source; r09rev pending-build line in |
| SPECX2-AUDIT.md:155 | 1 | — | — | no | protocol+OUTCOME+intake); r09rev invented-digit guard (no 64hex / |
| SPECX2-AUDIT.md:156 | 1 | — | — | no | no ≥6-digit token on any r09rev-img line in any doc — TEST-GUIDE |
| SPECX2-AUDIT.md:162 | 1 | — | — | no | - Seed `--seed`: flips r09rev token |
| SPECX2-AUDIT.md:163 | 2 | — | — | no |   (`Mu-a71-boot-r09rev.img`→`…r09revX.img`, first occurrence) in a |
| SPECX2-AUDIT.md:166 | 2 | — | — | no |   (r09rev pending line, r09rev token, unknown-.img consequence) |

Per-line pending-build = no on delta/quote wrapper lines does not mean block-level absence: `OUTCOME-AUDIT.md:25-30` carries `pending-build` at L28 (L25/L26/L30 individually no), and `SPECX2-AUDIT.md` §2 quote lines inherit pending-build from the quoted source lines (e.g. its L86/L88/L94/L95/L100 quote the pending cells).

## 2. Consistency — pending-build core, sequence position, omission wording

### 2a. Pending-build core — CONSISTENT across the five files

- `OUTCOME-AUDIT.md`: L48 `ABSENT pending-build, no size/sha claimed`; R26 L96 next-asset + gate cells `pending-build` (×4 on line: next-asset, oversize-flag, img, size/sha); §2 gate row L130 `pending-build | pending-build (no sha claimed)`; harness note L169 `r09rev pending-build R26`. Delta L25–L30: pending-build at L28. R26 token present (`| R26 |`, `(B1-split R09-only)`).
- `BISECT-PROTOCOL.md:25` (2-B1c): `pending-build/feed-blocked — R09FD3 STOP NEGATIVE, no FD/img, no size/sha claimed`, size cell `pending-build`, sha cell `pending-build (no sha claimed)`.
- `TEST-GUIDE.md:644`: size/sha/FD cells all `pending-build` (`pending-build (no sha claimed)`, `pending-build (no FD claimed)`), status cell repeats `pending-build/feed-blocked — R09FD3 STOP NEGATIVE, no FD/img, no size/sha claimed`. GUIDE23 row, current line 644.
- `PHOTO-INTAKE.md:48` (Stage-3, PHOTOFORM4 line): `` `r09rev` pending-build — `out/Mu-a71-boot-r09rev.img` pending-build (R09FD3 STOP NEGATIVE, no FD/img; no size/sha claimed) ``.
- `SPECX2-AUDIT.md`: §2 token audit + §3 "zero proven-wrong" verdict; pending-build wording per doc listed at its L117–L121 (protocol ✓, OUTCOME ✓, PHOTO ✓, TEST-GUIDE ✓ at its close).

No file claims an r09rev size, sha, or FD; no file claims r09rev present/flashable. Flash gating is uniform: `flash-gated-on-B1-photo-sequence only` (OUTCOME L96/L130, BISECT L25, TEST-GUIDE L644, PHOTO L48).

### 2b. Sequence position (R08→R11→R09) on r09rev rows — CONSISTENT

- `OUTCOME-AUDIT.md:96` R26: r09rev is next asset only after `r11rev` flashed (R25 context), class `(B1-split R09-only)`, cell states `(sequence R08→R11→R09; …)` (but see D2/D3 on the quoted tail of the same cell).
- `BISECT-PROTOCOL.md:25` 2-B1c: `only on B1 photo sequence after r11rev split`, `(R08→R11→R09)`, `sequence-gated after r11rev, not immediate next flash`; table order 2-B1a r08rev → 2-B1b r11rev → 2-B1c r09rev agrees.
- `TEST-GUIDE.md:644`: `gated-on-B1-photo-sequence (R08→R11→R09)`, row placed after r11rev row L643.
- `PHOTO-INTAKE.md:48`: `(R26, B1-split R09-only, after R11)`, `(sequence R08→R11→R09)`, Stage-3 order L46 r08rev → L47 r11rev → L48 r09rev agrees.
- `SPECX2-AUDIT.md:112`: canonical `sequence R08→R11→R09`.

Every r09rev row places R09 third/last, after R11. No between-file contradiction on the r09rev rows themselves. Adjacent-row wording drift is §3.

### 2c. Omission step wording — CONSISTENT (different axis from flash sequence)

- `BISECT-PROTOCOL.md` is the only one of the five stating memmaprev omission steps: L22 `82 descriptors, R08+R09+R11 omitted`, L36–L37 `R08+R09+R11 omitted, steps 206–208`, L524 same, plus L380/L411/L483/L484/L496 `R08+R09+R11` joint-omission wording. Order there is FD-build step order (steps 206–208), not B1 flash order; it does not contradict `R08→R11→R09` flash sequence.
- No other file among the five states r09rev omission steps. `SPECX2-AUDIT.md` "omit" uses (L24/L106/L144/L147) are README omit-by-design and OUTCOME §2 table-design senses, not FD step omission. No cross-file omission contradiction.

## 3. Verdict — DRIFT-list (adjacent sequence wording + stale line ref; pending core consistent)

**Verdict: DRIFT-list.** The r09rev pending-build rows are mutually consistent (§2, zero invented digits), but adjacent sequence sentences in two files state the opposite R09/R11 order, and SPECX2's TEST-GUIDE line ref is stale. Exact drift items (no edits made; fixes spec'd in §4):

- **D1 — `BISECT-PROTOCOL.md:24` vs `:25`:** r11rev row (2-B1b) says `sequence-gated after r08rev/V-R09only`, implying V-R09only precedes r11rev; the next row L25 says r09rev is `after r11rev split … (R08→R11→R09), sequence-gated after r11rev`. Adjacent-row contradiction inside BISECT-PROTOCOL (and vs PHOTO L47 `after R08` / OUTCOME R25→R26 order).
- **D2 — `OUTCOME-AUDIT.md:96` (R26 cell, internal):** cell states `(sequence R08→R11→R09; SPLITSPEC §4 quoted: "revert R08 first" …, a V-R08only FAIL "moves to V-R09only, then V-R11only")`. The quoted move order (R09 then R11) contradicts the parenthetical sequence (R11 then R09) in the same cell.
- **D3 — `OUTCOME-AUDIT.md:95` (R25 cell):** same quoted tail `moves to V-R09only, then V-R11only` sits in the r11rev next-asset cell whose own lead says `then R11/R09 sequence-gated`. Same tension as D2, one row earlier.
- **D4 — `OUTCOME-AUDIT.md:102-105` (sequence notes):** L103 `R11-only R25 sequence-gated after R08, then R09, then R11` vs L104 `R09-only R26 sequence-gated after R11, sequence R08→R11→R09`. Two consecutive lines, opposite R09/R11 order.
- **D5 — `SPECX2-AUDIT.md:99-105` (stale line ref, content OK):** quotes TEST-GUIDE r09rev row as `L632`; current row is `TEST-GUIDE.md:644` (file now 651 lines vs SPECX2 snapshot 639 at its L14). Verbatim quote text still matches current L644; only the line number is stale. Historical audit — supersede, do not silently rewrite (see §4).

Minor wording variance, not counted as drift: `TEST-GUIDE.md:643` r11rev status says `gated-on-photo` where BISECT/PHOTO/OUTCOME say `gated-on-B1-photo-sequence` for r11rev; the r09rev row L644 itself uses the full sequence wording in all files.

## 4. Post-R09-PASS fold-in spec — exact line changes for a later lane (NO edits now)

When/if R09FD4 reports PASS with a present img, a later lane replaces every pending token below with the R09FD4 record values only (`<SIZE>`, `<SHA64>`, `<FD-SHA64>`, `<FD-SIZE>`, actual counts — do not reuse OUTCOME's R09SPEC expect `87 desc, Heap 2/1`). Until then all rows stay pending-build.

| File:Line | Current (pending) tokens to replace | Post-PASS replacement spec |
|---|---|---|
| `OUTCOME-AUDIT.md:25-30` | delta `R09FD3 STOP NEGATIVE (no FD/img; … ABSENT … pending-build)`, `no size/sha claimed` | Add superseding delta: R09FD4 PRESENT PASS, img present `<SIZE> B` sha `<SHA64>`; keep `DECISION-ROWS: 26` (no new row) |
| `OUTCOME-AUDIT.md:48` | `R09FD3-AUDIT.md PRESENT STOP NEGATIVE, no img … ABSENT pending-build, no size/sha claimed; R09SPEC expect … 87 desc, Heap 2/1` | Sibling row → `R09FD4-AUDIT.md PRESENT PASS` with img/FD size+sha and actual counts vs expect |
| `OUTCOME-AUDIT.md:96` (R26) | `pending-build (R09FD3 STOP NEGATIVE, no FD/img; no size/sha claimed; … expect 87 desc, Heap 2/1)`; gate `oversize-flag pending-build … pending-build (size/sha pending-build, fit NOT claimed)` | Next-asset → `present, <SIZE> B, sha256 <SHA64>`; gate → actual size class vs 1533952 B (oversize-flag only if `<SIZE>` > 1533952), pit gate unchanged. Also fix D2 tail (below) |
| `OUTCOME-AUDIT.md:130` (§2 row) | `pending-build | pending-build (no sha claimed) | ⚠ oversize-flag pending-build (fit NOT claimed)` | `| <SIZE> | <SHA64> |` + gate class per actual size; keep `flash-gated-on-B1-photo-sequence; pit gate still required` |
| `OUTCOME-AUDIT.md:169` | `+ r09rev pending-build R26 (2026-12-12 OUTCOME4 delta)` | `+ r09rev present <SHA-prefix> R26 (R09FD4 delta)` (harness note in §5) |
| `BISECT-PROTOCOL.md:25` (2-B1c) | `pending-build/feed-blocked — R09FD3 STOP NEGATIVE, no FD/img, no size/sha claimed`; size `pending-build`; sha `pending-build (no sha claimed)` | `R09FD4 PASS` wording; size `<SIZE> B`; sha `<SHA64>`; keep `asset only, not a fix`, flash-gated sequence wording |
| `TEST-GUIDE.md:644` | size/sha/FD `pending-build` ×3; `pending-build/feed-blocked — R09FD3 STOP NEGATIVE, no FD/img, no size/sha claimed` | size `<SIZE> B ⚠ oversize` iff applicable; sha `<SHA64>`; FD `r09rev <FD-SHA64> (embedded only)`; status → R09FD4 PASS, keep `(R08→R11→R09)` + `NOT a fix` |
| `PHOTO-INTAKE.md:48` | `` `r09rev` pending-build — `…r09rev.img` pending-build (R09FD3 STOP NEGATIVE, no FD/img; no size/sha claimed) `` | `` `r09rev` present — `…r09rev.img` `` (sha/size live in §1 intake fields at flash time; no new columns); keep `flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09); record: ____` |
| `SPECX2-AUDIT.md` (whole) | pending-build snapshot statements (§2/§3) | **No edit** — historical snapshot-true at its lane; superseded by this audit + future SPECX lane. Optional only if a SPECX lane revisits: L99 `TEST-GUIDE L632` → `L644` at GUIDE33 time (D5) |

Independent of PASS (sequence-wording fixes, fold into the same later lane):

- D1: `BISECT-PROTOCOL.md:24` replace `sequence-gated after r08rev/V-R09only` → `sequence-gated after r08rev split, before r09rev (sequence R08→R11→R09)`.
- D2/D3: `OUTCOME-AUDIT.md:95-96` — either (a) relabel the SPLITSPEC quote explicitly as diagnostic order distinct from decision-table flash order, or (b) align quoted tail to flash order so no cell states both `R08→R11→R09` and `moves to V-R09only, then V-R11only` as the same sequence. Do not leave both unlabelled.
- D4: `OUTCOME-AUDIT.md:103` replace `then R09, then R11` → `then R11, then R09` to match L104 `sequence R08→R11→R09`.

Out of census scope: `README.md` has no r09rev row (SPECX2 §3 omit-by-design) — any post-PASS README row is a README-lane decision, not a GUIDE33 fold-in.

## 5. Harness / seed / logs / cleanup

`scripts/test-guide33.py` (stdlib only): source checks on the five files (R26 token `| R26 |` + `(B1-split R09-only)` on OUTCOME R26 line; pending-build token on OUTCOME R26 / BISECT 2-B1c / TEST-GUIDE r09rev / PHOTO R09-split lines; `(R08→R11→R09)` sequence token per r09rev row); invented-digit guard (no 64hex, no ≥6-digit token on any `r09rev` line); census recount vs this audit's `TOTAL-OCC`/`TOTAL-LINES` tokens; audit-token checks (file:line refs, `DRIFT-list`, R09FD4 snapshot token).

- Normal: PASS rc0 (`logs/phase-guide33-harness.log`).
- Seed `--seed`: copies this audit to `tmp/phase-guide33/audit-seed.md`, flips every `pending-build` → `pendingbuild` in the tmp copy only (production audit untouched), seeded verify must FAIL rc1 (`logs/phase-guide33-seed.log`). Seed copy self-cleans.
- Post-cleanup reruns + final PASS: `logs/phase-guide33-harness-postclean.log`, `logs/phase-guide33-seed-postclean.log`, `logs/phase-guide33-harness-final.log`; scratch absent verified in `logs/phase-guide33-cleanup.log` (`SCRATCH_ABSENT_OK`).

Deliverables only: this audit (`GUIDE33-AUDIT.md`), `scripts/test-guide33.py`, `logs/phase-guide33-*.log`. No source doc edited.
