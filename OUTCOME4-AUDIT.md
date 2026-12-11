# OUTCOME4 audit — missing r09rev flash row in OUTCOME-AUDIT.md fixed

Lane OUTCOME4. Host-only docs fix. CAPS honored: NO EMULATION/QEMU, NO
builds/compiles, Python stdlib harness only (`nice -n 10`, ≤60s runs; NO
img hashing — R09FD3 sibling asset treated read-only snapshot only).
Scratch only `tmp/phase-outcome4/` (deleted at end, verified absent).
No git ops. Only edited file: `OUTCOME-AUDIT.md`.
Logs: `logs/phase-outcome4-*.log`.

## Census — dedicated r09rev flash row MISSING (pre-edit)

- `r09rev` mentions in OUTCOME-AUDIT.md: **0**; `Mu-a71-boot-r09rev`: **0**;
  lowercase `r09`: **0** (`logs/phase-outcome4-census.log`).
- `V-R09only` ×2: §0 SPLITSPEC snapshot row (line 38 pre-edit) and R25
  next-asset gate column (line 87). Case-insensitive `R09` hits are
  unrelated: R09 decision row (SEC-era exception, line 71), §1 sequence
  note (line 94), AM4 (line 132).
- Verdict: no dedicated flash row, no §2 gate row, no snapshot row →
  edit case. Current max row id R25, `DECISION-ROWS: 25` → new row **R26**.

## R09FD3 sibling snapshot — PRESENT STOP NEGATIVE, img ABSENT

Read-only snapshot only, no img hash (`logs/phase-outcome4-r09fd3-snapshot.log`,
re-checked post-edit in `logs/phase-outcome4-amnf-postedit.log`):

- At first read `R09FD3-AUDIT.md` was absent; mid-lane it landed
  **PRESENT STOP NEGATIVE (no FD/img)** — headline: "STOP NEGATIVE —
  MODE-B consistent in-tree feed did NOT cure the ScmDxeLA failure; no
  FD/img produced"; "`out/Mu-a71-boot-r09rev.img` absent before … and
  after …; no overwrite occurred, no size/sha".
- `out/Mu-a71-boot-r09rev.img`: ABSENT at snapshot and post-edit.
- Verdict is NOT PASS → no size/sha quoted for r09rev anywhere;
  `pending-build` wording used. R09SPEC expect carried for V-R09only:
  87 desc, Heap 2/1 (source/FD expect, unproduced in FD).

## Edit mapping — `OUTCOME-AUDIT.md` ONLY (mirrors R25/OUTCOME3 for r11rev)

| Location | Was | Now |
|---|---|---|
| Dated delta note (new, top, after OUTCOME3 delta) | — | **Delta 2026-12-12 (OUTCOME4):** no r09rev row existed, R09FD3 STOP NEGATIVE, img ABSENT pending-build (no size/sha claimed); R26 + §2 row added, DECISION-ROWS 25→26 |
| `DECISION-ROWS` token | 25 | 26 (new R26 row; AM/NF counts unchanged 8/6) |
| §0 snapshot row (new sibling row) | — (no `R09FD3-AUDIT.md` row) | `R09FD3-AUDIT.md` PRESENT STOP NEGATIVE, no img — img ABSENT pending-build, no size/sha claimed; R09SPEC expect 87 desc, Heap 2/1, WLAN present |
| R26 decision row (new, after R25; mirrors R22/R25 format) | — | Img flashed `out/Mu-a71-boot-r11rev.img` (only after B1-outcome via R22, R11-split in B1 sequence; sequence-gated); class `(B1-split R09-only)`; next asset `out/Mu-a71-boot-r09rev.img` — pending-build (R09FD3 STOP NEGATIVE, no size/sha; R09SPEC expect 87 desc, Heap 2/1); **flash-gated-on-B1-photo-sequence only** (sequence R08→R11→R09; SPLITSPEC §4 quoted: "revert R08 first", only PRE-DxeCore-RED row of R08/R09/R11, a V-R08only FAIL "moves to V-R09only, then V-R11only"); gate ⚠ oversize-flag pending-build (size/sha pending-build, fit NOT claimed), pit-parse STOP gate |
| §1 sequence notes | "R11-only R25 sequence-gated after R08, then R09, then R11" | adds R09-only R26 sequence-gated after R11, sequence R08→R11→R09, pending-build |
| §2 asset-gate row `out/Mu-a71-boot-r09rev.img` (new) | — | pending-build \| pending-build (no sha claimed) \| ⚠ oversize-flag pending-build (fit NOT claimed); flash-gated-on-B1-photo-sequence; pit gate still required |
| §5 harness bullet | r11rev present R25 token | adds r09rev pending-build R26 (OUTCOME4 delta) |

AM/NF rows NOT edited (per lane rule: only if they cite r09rev absent —
they do not): AM1–AM8 / NF1–NF6 inspected; post-edit check
`logs/phase-outcome4-amnf-postedit.log`: 14 AM/NF rows, 0 r09rev
mentions (AM4 `R09` is the SEC-exception row id, unrelated). All other
rows untouched: R01–R25, §2 oversize paragraph. R26/§2 r09rev lines
carry no `1564672` size token (pending-build mode).

## Harness / seed / logs

- `scripts/test-outcome.py` (run unchanged, NOT edited): **rc0 PASS**
  (`logs/phase-outcome4-test-outcome.log`) — DECISION-ROWS 26 == R-row
  count, AM 8 / NF 6 intact, all tokens present.
- `scripts/test-outcome3.py` (run unchanged, NOT edited): **rc1**,
  solely its hardcoded `DECISION-ROWS: 25` token + `count == 25`
  checks (2 fails, `logs/phase-outcome4-test-outcome3.log`). Truthful
  count is now 26 with R26 added; harness not editable per caps, so
  the rc1 is recorded, not faked.
- `scripts/test-outcome4.py` (new, stdlib only): **EDIT pending-build
  mode** — r09rev tokens, single R26 row, `(B1-split R09-only)`,
  `flash-gated-on-B1-photo-sequence`, sequence R08→R11→R09 +
  SPLITSPEC quoted wording, R26/§2 pending-build oversize gates with
  no invented size, R09FD3 STOP snapshot, 87 desc / Heap 2/1 expect,
  `DECISION-ROWS: 26`. No live img stat/hash.
  - Normal: PASS rc0 (`logs/phase-outcome4-harness.log`).
  - Seed `--seed`: flips row-id token `| R26 |` → `| R96 |` in tmp
    audit copy `tmp/phase-outcome4/seed-OUTCOME-AUDIT.md` → FAIL rc1
    as required, 2 checks failed (`logs/phase-outcome4-seed.log`);
    production audit untouched.
  - Post-cleanup rerun: PASS rc0 (`logs/phase-outcome4-harness-postclean.log`).

## Cleanup

Scratch `tmp/phase-outcome4/` removed, verified absent
(`logs/phase-outcome4-cleanup.log`: `SCRATCH_ABSENT_OK`), still absent
after post-cleanup harness rerun. No other paths written besides
`OUTCOME-AUDIT.md` (edited), this audit, `scripts/test-outcome4.py`,
and `logs/phase-outcome4-*.log`.

Deliverables only: `OUTCOME-AUDIT.md`, `OUTCOME4-AUDIT.md`,
`scripts/test-outcome4.py`, `logs/phase-outcome4-*.log`.
