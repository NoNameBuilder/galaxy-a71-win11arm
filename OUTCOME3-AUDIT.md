# OUTCOME3 audit — stale/missing r11rev rows in OUTCOME-AUDIT.md fixed

Lane OUTCOME3. Host-only docs fix. CAPS honored: NO EMULATION/QEMU, NO
builds/compiles, Python stdlib harness only (`nice -n 10`, ≤60s runs; one
`nice sha256sum` of r11rev img). Scratch only `tmp/phase-outcome3/`
(deleted at end, verified absent). No git ops.
Only edited file: `OUTCOME-AUDIT.md`.
Logs: `logs/phase-outcome3-*.log`.

## Census — dedicated r11rev flash row MISSING (pre-edit)

- `r11rev` mentions in OUTCOME-AUDIT.md: **0** (`logs/phase-outcome3-census.log`).
- Only generic B-branch mention: `V-R11only` ×1 at §0 SPLITSPEC row
  (line 30 pre-edit: "B1-gated single-reverts V-R08only/V-R09only/V-R11only;
  §4 order: revert R08 first"). `R11` row-id hits (R11 decision row, AM5)
  are unrelated to the r11rev img. `R11FD2` mentions: 0.
- Verdict: no dedicated flash row, no §2 gate row, no snapshot row → edit case.

## Live verify — PASS, matches R11FD2 record (`logs/phase-outcome3-live.log`)

One `nice -n 10 sha256sum out/Mu-a71-boot-r11rev.img` (rc0):

| Item | R11FD2 record | Live this lane | Verdict |
|---|---|---|---|
| img sha256 | `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b` | `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b` | match |
| img size | 1564672 B | 1564672 B (`stat`) | match |

Carried from `R11FD2-AUDIT.md` record (not re-derived this lane): FD sha
`001cf95bd2ed1cbc4c4d69ad8ae94a3b0e1aa736720daad37a90a4346d25753e` /
3145728 B, counts 86/86, WLAN 1 Heap 2/0. No mismatch → edits proceeded.

## Edit mapping — `OUTCOME-AUDIT.md` ONLY (mirrors R08DELTA for r08rev/R22)

| Location | Was | Now |
|---|---|---|
| Dated delta note (new, top, after R08DELTA delta) | — | **Delta 2026-12-12 (OUTCOME3):** §0 snapshot predates R11FD2 landing, superseded for r11rev; img PRESENT 1564672 B sha `cacbb7ad…0aab4b`, live re-verified; R25 + §2 row added, DECISION-ROWS 25 |
| `DECISION-ROWS` token | 24 | 25 (new R25 row; AM/NF counts unchanged 8/6) |
| §0 snapshot rows (new sibling row) | — (no `R11FD2-AUDIT.md` row) | `R11FD2-AUDIT.md` PRESENT (2026-12-12 delta) — img 1564672 B sha `cacbb7ad…0aab4b`, FD `001cf95b…53e` / 3145728 B, counts 86/86, WLAN 1 Heap 2/0 |
| R25 decision row (new, after R24; mirrors R22 format) | — | Img flashed `out/Mu-a71-boot-r08rev.img` (only after B1-outcome via R22, R08-split in B1 sequence; sequence-gated); class `(B1-split R11-only)`; next asset `out/Mu-a71-boot-r11rev.img` present 1564672 B sha `cacbb7ad…0aab4b`; **flash-gated-on-B1-photo-sequence only** (SPLITSPEC §4: revert R08 first, then R11/R09 sequence-gated — R08 only PRE-DxeCore-RED row of R08/R09/R11; a V-R08only FAIL exonerates R08, moves to V-R09only, then V-R11only); gate ⚠ oversize-flag 1564672 B (>1533952 B, fit NOT claimed), pit-parse STOP gate |
| §1 sequence notes | "R08 first … §4 (R22)" | adds R25 sequence-gated after R08, then R09, then R11 |
| §2 asset-gate row `out/Mu-a71-boot-r11rev.img` (new) | — | 1564672 \| `cacbb7ad…0aab4b` \| ⚠ oversize-flag (>1533952 B, fit NOT claimed); flash-gated-on-B1-photo-sequence; pit gate still required |
| §5 harness bullet | r08rev present token only | adds r11rev present `cacbb7ad…` R25 (OUTCOME3 delta) |

AM/NF rows NOT edited (per lane rule: only if they reference r11rev
absent — they do not): AM1–AM8 / NF1–NF6 inspected; post-edit check
`logs/phase-outcome3-amnf.log`: 14 AM/NF rows, 0 r11rev mentions
(AM1/AM7 B1 mentions are generic, NF4 names r08rev not r11rev).
All other rows untouched: R01–R24, §2 oversize paragraph (verbatim
ASSETS list; r11rev not in ASSETS, same treatment as r08rev in R08DELTA).

## Harness / seed / logs

- `scripts/test-outcome.py` (OUTCOME2-fixed version, run unchanged, NOT
  edited): **rc0 PASS** (`logs/phase-outcome3-test-outcome.log`) — all
  tokens pass, DECISION-ROWS 25 == R-row count, AM 8 / NF 6 intact.
- `scripts/test-outcome3.py` (new, stdlib only): **EDIT-case mode** —
  r11rev token asserts in OUTCOME (`cacbb7ad` prefix + full sha, R25
  row id single, `flash-gated-on-B1-photo-sequence`, SPLITSPEC order
  wording, R25-line oversize gate, `DECISION-ROWS: 25` count, live img
  size 1564672 via stat — no second img hash this lane).
  - Normal: PASS rc0 (`logs/phase-outcome3-harness.log`).
  - Seed `--seed`: flips sha prefix `cacbb7ad→0acbb7ad` in tmp audit
    copy `tmp/phase-outcome3/seed-OUTCOME-AUDIT.md` → FAIL rc1 as
    required, 4 checks failed (`logs/phase-outcome3-seed.log`);
    production audit untouched.
  - Post-cleanup rerun: PASS rc0 (`logs/phase-outcome3-harness-postclean.log`).

## Cleanup

Scratch `tmp/phase-outcome3/` removed, verified absent
(`logs/phase-outcome3-cleanup.log`: `SCRATCH_ABSENT_OK`), still absent
after post-cleanup harness rerun. No other paths written besides
`OUTCOME-AUDIT.md` (edited), this audit, `scripts/test-outcome3.py`,
and `logs/phase-outcome3-*.log`.

Deliverables only: `OUTCOME-AUDIT.md`, `OUTCOME3-AUDIT.md`,
`scripts/test-outcome3.py`, `logs/phase-outcome3-*.log`.
