# GUIDE35 audit — r09rev PASS doc fold-in SPEC (report only, NO doc edits)

Lane GUIDE35. **NO EMULATION/QEMU, NO builds, NO doc edits** (report only; GUIDE34 order-fix lane sibling). Python reads only (`nice -n 10`, ≤60 s). Scratch only `tmp/phase-guide35/` (removed, verified absent). Logs: `logs/phase-guide35-*.log`. Harness: `scripts/test-guide35.py`.

## 0. Snapshot (snapshot time, GUIDE34 state, live tokens)

- Snapshot time (UTC): `2026-12-11T23:37:16Z`; HEAD `git rev-parse HEAD` = `61f97bdb203a8fbcf61cbb2268f463f811d12f4b` (read-only; snapshot keys to file contents/line counts below).
- GUIDE34-AUDIT.md: **PRESENT (LANDED)** at snapshot (mtime 2026-12-12 01:36:04 EET); edited files per GUIDE34 §0/§1: `BISECT-PROTOCOL.md`, `OUTCOME-AUDIT.md` only (D1 BISECT:24, D2 OUTCOME:96, D3 OUTCOME:95, D4 OUTCOME:103; D5 SPECX2 no-edit). Not IN-FLIGHT. GUIDE34 edits are already live in the quoted lines below and are preserved verbatim by every replacement in §2 (diagnostic-order label on OUTCOME:95-96, canonical swap on OUTCOME:103).
- Live line counts at snapshot (post-GUIDE34): `OUTCOME-AUDIT.md` 177 (mtime 2026-12-12 01:35:20 EET); `BISECT-PROTOCOL.md` 542 (mtime 2026-12-12 01:35:13 EET); `TEST-GUIDE.md` 651 (mtime 2026-12-12 01:15:58 EET); `PHOTO-INTAKE.md` 48 (mtime 2026-12-12 01:01:36 EET). `r09rev` census live: OUTCOME 8 occ/7 lines, BISECT 2/1, TEST-GUIDE 1/1, PHOTO 2/1, SPECX2 37/33 — TOTAL-OCC: 50, TOTAL-LINES: 43 (GUIDE33 census unchanged by GUIDE34).
- Source PASS record: `R09FD4-AUDIT.md` §headline/§Pack — BUILD PASS, FD 3145728 B, descriptor count 87 both methods, packed img below; `GUIDE33-AUDIT.md` §4 fold-in spec + §3 D1-D5 (D1-D4 fixed by GUIDE34, D5 no-edit).

## 1. Real tokens (verified live this lane)

- img `out/Mu-a71-boot-r09rev.img`: **1564672 B**, sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` (live re-hashed this lane, match=True; prefix token `10cd638f`).
- FD (embedded only, per R09FD4 record; scratch FD deleted there, byte-equal statement in its pack log): **3145728 B**, sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`.
- Descriptors: **87** both methods (87 desc; counts 87/87), Heap 2/1 (`DXE Heap` exact-name 1 at `0x97700000+0x03000000` + raw 2), WLAN present 1.
- Oversize: 1564672 B > 1533952 B boot10 token by +30720 B → ⚠ oversize-flag (fit NOT claimed) wherever the r08rev/r11rev sibling rows carry that note (OUTCOME R22/R25/§2 rows, TEST-GUIDE size cells). BISECT r08rev/r11rev rows and PHOTO r08rev/r11rev rows carry no oversize token, so none is added there — mirror-form only (see §2 per-file notes).
- Sequence preserved everywhere: **R08→R11→R09** (flash order). SPLITSPEC diagnostic-order quote on OUTCOME:95-96 (GUIDE34-labelled, distinct from flash sequence) is kept verbatim, not reordered.
- Pending-build wording is removed by every replacement in §2 (historical OUTCOME delta block L25-30 stays as snapshot history; superseded by the new delta in O1, mirroring R08DELTA/OUTCOME3 deletions pattern).

## 2. Fold-in spec per file (current verbatim → exact replacement; NO edits executed)

### O1 — OUTCOME-AUDIT.md:25-30 delta anchor (insert after L30, keep L25-30 unchanged)

Current anchor lines (L30 then L32 `DECISION-ROWS: 26` follows):
```text
> no r09rev-absent claim).
DECISION-ROWS: 26
```

Insert exact block after L30 (`> no r09rev-absent claim).`), before the blank line + `DECISION-ROWS: 26` (no new decision row; DECISION-ROWS stays 26):
```text

> **Delta 2026-12-12 (GUIDE35 fold-in / R09FD4):** §0 snapshot predates R09FD4 landing
> and is superseded for r09rev: `R09FD4-AUDIT.md` PRESENT PASS,
> `out/Mu-a71-boot-r09rev.img` PRESENT 1564672 B sha256
> `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`
> (live re-verified 2026-12-12, matches R09FD4 record; FD
> `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`
> / 3145728 B, counts 87/87, WLAN 1 Heap 2/1). R26 and §2 gate
> row updated accordingly; DECISION-ROWS stays 26; all other rows
> unchanged.
```

### O2 — OUTCOME-AUDIT.md:48 (§0 sibling row, mirrors L46 r08rev / L47 r11rev form)

Current:
```text
| `R09FD3-AUDIT.md` (sibling) | PRESENT STOP NEGATIVE, no img (2026-12-12 OUTCOME4 snapshot) — `out/Mu-a71-boot-r09rev.img` ABSENT pending-build, no size/sha claimed; R09SPEC expect for V-R09only: 87 desc, Heap 2/1, WLAN present (R09FD3 record; snapshot re-checked OUTCOME4, no img hash) |
```

Replacement:
```text
| `R09FD4-AUDIT.md` (sibling) | PRESENT PASS (2026-12-12 GUIDE35 fold-in, supersedes OUTCOME4 snapshot) — img `out/Mu-a71-boot-r09rev.img` 1564672 B sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, FD `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` / 3145728 B, counts 87/87, WLAN 1 Heap 2/1 (R09FD4 record; live re-verified GUIDE35) |
```

### O3 — OUTCOME-AUDIT.md:95 (R25) — NO CHANGE (GUIDE34-fastened)

R25 next-asset is r11rev; its cell carries no r09rev pending-build token. GUIDE34 D3 diagnostic label already live at snapshot; leave L95 byte-identical. (Quoted here only as anchor context for O4.)

### O4 — OUTCOME-AUDIT.md:96 (R26 row — next-asset + gate cells only; rest byte-identical)

Current:
```text
| R26 | `out/Mu-a71-boot-r11rev.img` (only after B1-outcome via R22, and R11-split in B1 sequence; sequence-gated, not immediate next flash) | first: SEC banner · last: post-DxeCore text, not a Length ASSERT (R11-split FAIL pattern) · ASSERT Length: no · `MemoryBaseAddress=`: yes verbatim · `Exception at`: no · frozen: yes (V-R11only fails DxeCore, no pass) | (B1-split R09-only) | `out/Mu-a71-boot-r09rev.img` — pending-build (R09FD3 STOP NEGATIVE, no FD/img; no size/sha claimed; R09SPEC V-R09only expect 87 desc, Heap 2/1); flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09; SPLITSPEC §4 quoted diagnostic order, distinct from flash sequence: "revert R08 first" (only PRE-DxeCore-RED row of R08/R09/R11), a V-R08only FAIL "moves to V-R09only, then V-R11only") | ⚠ oversize-flag pending-build `out/Mu-a71-boot-r09rev.img` pending-build (size/sha pending-build, fit NOT claimed); size-gate: img size must be ≤ BOOT size else STOP (pit-parse) | Next photo (only after that img is flashed on B1-sequence): whole screen at freeze/UI, last-first, `MemoryBaseAddress=` yes/no verbatim §2 fields. |
```

Replacement (GUIDE34 diagnostic-order label preserved verbatim; oversize gate mirrors R22/R25 gate cells):
```text
| R26 | `out/Mu-a71-boot-r11rev.img` (only after B1-outcome via R22, and R11-split in B1 sequence; sequence-gated, not immediate next flash) | first: SEC banner · last: post-DxeCore text, not a Length ASSERT (R11-split FAIL pattern) · ASSERT Length: no · `MemoryBaseAddress=`: yes verbatim · `Exception at`: no · frozen: yes (V-R11only fails DxeCore, no pass) | (B1-split R09-only) | `out/Mu-a71-boot-r09rev.img` — present, 1564672 B, sha256 `10cd638f…99dd0d`; flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09; SPLITSPEC §4 quoted diagnostic order, distinct from flash sequence: "revert R08 first" (only PRE-DxeCore-RED row of R08/R09/R11), a V-R08only FAIL "moves to V-R09only, then V-R11only") | ⚠ oversize-flag `out/Mu-a71-boot-r09rev.img` 1564672 B (>1533952 B, fit NOT claimed); size-gate: img size must be ≤ BOOT size else STOP (pit-parse) | Next photo (only after that img is flashed on B1-sequence): whole screen at freeze/UI, last-first, `MemoryBaseAddress=` yes/no verbatim §2 fields. |
```

### O5 — OUTCOME-AUDIT.md:104-105 (sequence notes tail; L103 already GUIDE34-fixed)

Current (L102-105 context):
```text
single-revert splits only on B1, **R08 first** per `SPLITSPEC-AUDIT.md`
§4 (R22; R11-only R25 sequence-gated after R08, then R11, then R09;
R09-only R26 sequence-gated after R11, sequence R08→R11→R09,
pending-build).
```

Replacement (only L105 changes):
```text
single-revert splits only on B1, **R08 first** per `SPLITSPEC-AUDIT.md`
§4 (R22; R11-only R25 sequence-gated after R08, then R11, then R09;
R09-only R26 sequence-gated after R11, sequence R08→R11→R09,
present 1564672 B ⚠ oversize (>1533952 B, fit NOT claimed); pit gate still required).
```

### O6 — OUTCOME-AUDIT.md:130 (§2 asset-gate row, mirrors L128 r08rev / L129 r11rev oversize form)

Current:
```text
| `out/Mu-a71-boot-r09rev.img` | pending-build | pending-build (no sha claimed) | ⚠ oversize-flag pending-build (fit NOT claimed); flash-gated-on-B1-photo-sequence; pit gate still required |
```

Replacement:
```text
| `out/Mu-a71-boot-r09rev.img` | 1564672 | `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` | ⚠ oversize-flag (>1533952 B, fit NOT claimed); flash-gated-on-B1-photo-sequence; pit gate still required |
```

### O7 — OUTCOME-AUDIT.md:169 (§5 harness note, mirrors L167-168 present-note form)

Current:
```text
  + r09rev pending-build R26 (2026-12-12 OUTCOME4 delta),
```

Replacement:
```text
  + r09rev present `10cd638f…` R26 (2026-12-12 GUIDE35 fold-in, R09FD4 PASS),
```

### B1 — BISECT-PROTOCOL.md:25 (2-B1c row; size/sha cells mirror L23 r08rev / L24 r11rev — those rows carry no oversize token, so none added)

Current:
```text
| 2-B1c — r09rev B1-split R09-only (only on B1 photo sequence after r11rev split; **asset only, not a fix**; pending-build/feed-blocked — R09FD3 STOP NEGATIVE, no FD/img, no size/sha claimed; flash gated on B1 photo sequence only, flash-gated-on-B1-photo-sequence (R08→R11→R09), sequence-gated after r11rev, not immediate next flash) | `out/Mu-a71-boot-r09rev.img` | pending-build | pending-build (no sha claimed) |
```

Replacement:
```text
| 2-B1c — r09rev B1-split R09-only (only on B1 photo sequence after r11rev split; **asset only, not a fix**; R09FD4 PASS — present, 87 desc, Heap 2/1, WLAN present; flash gated on B1 photo sequence only, flash-gated-on-B1-photo-sequence (R08→R11→R09), sequence-gated after r11rev, not immediate next flash) | `out/Mu-a71-boot-r09rev.img` | 1564672 B | `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` |
```

### T1 — TEST-GUIDE.md:644 (assets row, mirrors L642 r08rev / L643 r11rev `⚠ oversize` + embedded-FD form)

Current:
```text
| `out/Mu-a71-boot-r09rev.img` | pending-build | pending-build (no sha claimed) | pending-build (no FD claimed) | B1-split R09-only gated-on-B1-photo-sequence (R08→R11→R09) (V-R09only, NOT a fix); pending-build/feed-blocked — R09FD3 STOP NEGATIVE, no FD/img, no size/sha claimed; flash-gated-on-B1-photo-sequence only |
```

Replacement:
```text
| `out/Mu-a71-boot-r09rev.img` | 1564672 B ⚠ oversize | `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` | r09rev `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` (embedded only) | B1-split R09-only gated-on-B1-photo-sequence (R08→R11→R09) (V-R09only, NOT a fix); R09FD4 PASS, 87 desc, Heap 2/1, WLAN present; flash-gated-on-B1-photo-sequence only |
```

### P1 — PHOTO-INTAKE.md:48 (Stage-3 R09-split line; mirrors L46/L47 form — PHOTO sibling rows carry no size/sha/oversize columns, tokens stated inline once here per GUIDE35 brief)

Current:
```text
- R09-split next-step (R26, B1-split R09-only, after R11): `r09rev` pending-build — `out/Mu-a71-boot-r09rev.img` pending-build (R09FD3 STOP NEGATIVE, no FD/img; no size/sha claimed), flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09); record: ____
```

Replacement:
```text
- R09-split next-step (R26, B1-split R09-only, after R11): `r09rev` present — `out/Mu-a71-boot-r09rev.img` present 1564672 B sha256 `10cd638f…99dd0d` (87 desc, Heap 2/1, WLAN present), flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09); record: ____
```

### NO-EDIT — SPECX2-AUDIT.md (whole file) + README.md

`SPECX2-AUDIT.md` pending-build snapshot stays historical-true at its lane (GUIDE33 §4, GUIDE34 D5); superseded by this audit. `README.md` has no r09rev omission row by design (README9) — any README row is a README-lane decision, out of GUIDE35 scope. `OUTCOME-AUDIT.md:132-135` oversize summary list likewise unchanged (r08rev/r11rev are not listed there either).

## 3. Apply order (future edit lane)

Order preserves sequence R08→R11→R09 reading at every intermediate state; files are independent (no cross-file line dependency), so any step may be re-run idempotently by its unique anchor fragment:

1. OUTCOME-AUDIT.md O1 delta insert (after `> no r09rev-absent claim).`), then O2 (`R09FD3-AUDIT.md` (sibling) anchor), O4 (`| R26 |` row), O5 (`pending-build).` tail anchor — must follow O4 same-file pass), O6 (r09rev §2 row), O7 (`+ r09rev pending-build R26` anchor).
2. BISECT-PROTOCOL.md B1 (unique `2-B1c` row).
3. TEST-GUIDE.md T1 (unique `Mu-a71-boot-r09rev.img` assets row).
4. PHOTO-INTAKE.md P1 (unique `R09-split next-step` line).
5. Re-run §4 harness list, then update the owning harnesses whose pending-build/absent assertions the fold-in intentionally falsifies (see §4 note) in the same edit lane — do not leave red harnesses unexplained.

## 4. Harness re-run list (future edit lane)

- `scripts/test-guide35.py` — this spec harness; its live-pending checks (§5) fail BY DESIGN once §2 is applied. Edit lane updates it to assert present tokens (1564672 / `10cd638f` full+prefix / FD / 87 / oversize) in the four docs instead, or supersedes it with a GUIDE36 harness. Until updated, treat its pending FAILs as the fold-in checklist, not regressions.
- `scripts/test-outcome.py`, `scripts/test-outcome3.py`, `scripts/test-outcome4.py` — OUTCOME token harnesses (R25/R26/§2/§5 notes); expect token updates for O2/O4/O6/O7 in same lane.
- `scripts/test-guide34.py` — GUIDE34 D1-D4 checks (canonical sequence, diagnostic labels, pending-preserved on BISECT 2-B1c / OUTCOME R26). Its two pending-preserved checks flip by design post-fold-in; update with lane.
- `scripts/test-guide22.py`, `scripts/test-guide23.py` — already rc1 pre-fold-in on the single live-asset-absent check (GUIDE34 §3, img landed mid-lane); fold-in lane resolves by updating that check to present tokens, not by reverting docs.
- `scripts/test-guide33.py` — census harness; post-fold-in the invented-digit guard it enforces (no 64hex / no ≥6-digit on r09rev lines) is intentionally superseded for the four edited rows, and its pending-build census tokens flip. Update or supersede in same lane; census recount (50 occ) itself is unchanged by token swaps.
- `scripts/test-r09fd4.py` — PASS-record harness (img/FD/descriptor pins); must stay rc0, untouched by fold-in.
- `scripts/test-photoform4.py` (if present for PHOTO Stage-3) / `scripts/test-photoform.py` — PHOTO-INTAKE line check for P1.
- `scripts/test-specx2.py` — SPECX2 untouched (historical); must stay rc0.

## 5. Harness / seed / logs / cleanup (this lane)

`scripts/test-guide35.py` (stdlib only): audit-token checks (1564672 token, `10cd638f` prefix + full img/FD sha tokens, 3145728, 87 desc / 87/87, Heap 2/1, 1533952 oversize, R08→R11→R09, GUIDE34 LANDED snapshot, per-file refs OUTCOME-AUDIT.md:48/:96/:130/:169, BISECT-PROTOCOL.md:25, TEST-GUIDE.md:644, PHOTO-INTAKE.md:48, apply-order + harness re-run headings); live pre-fold-in pending-build state on OUTCOME R26 / BISECT 2-B1c / TEST-GUIDE r09rev row / PHOTO R09-split line; live img sha256+size re-hash vs pinned tokens.

- Normal: PASS rc0 (`logs/phase-guide35-harness.log`).
- Seed `--seed`: copies this audit to `tmp/phase-guide35/audit-seed.md`, flips 1564672 → 1564673 in the tmp copy only (production untouched), seeded verify must FAIL rc1 (`logs/phase-guide35-seed.log`). Seed copy self-cleans.
- Post-cleanup reruns: `logs/phase-guide35-harness-postclean.log`, `logs/phase-guide35-seed-postclean.log`; scratch absent verified in `logs/phase-guide35-cleanup.log` (SCRATCH_ABSENT_OK); final PASS `logs/phase-guide35-harness-final.log`.

Deliverables only: this audit (`GUIDE35-AUDIT.md`), `scripts/test-guide35.py`, `logs/phase-guide35-*.log`. No source doc edited in this lane.
