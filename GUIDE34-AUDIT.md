# GUIDE34 audit — GUIDE33 drift D1–D5 fix in living docs only

Lane GUIDE34. **NO EMULATION/QEMU, NO builds.** Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-guide34/` (removed, verified
absent). Logs: `logs/phase-guide34-*.log`. Harness: `scripts/test-guide34.py`.
Source: `GUIDE33-AUDIT.md` §3 D1–D5 + §4 fix spec; `BISECT-PROTOCOL.md`
sequence authority (`R08→R11→R09`); `SPLITSPEC-AUDIT.md` §4 quoted tail
verified at its L234.

Snapshot notes (stated, no new claim in edited docs):

- GUIDE33 census (its snapshot): `R09FD4-AUDIT.md` ABSENT,
  `out/Mu-a71-boot-r09rev.img` ABSENT, TOTAL-OCC 50 / TOTAL-LINES 43 over
  OUTCOME/BISECT/TEST-GUIDE/PHOTO/SPECX2. Pending-build wording preserved
  in this lane per caps — no sha/size invented, no pending token replaced.
- Mid-lane sibling landing: `R09FD4-AUDIT.md` and the r09rev img appeared
  during this lane. Fold-in of any PASS record is out of scope here
  (GUIDE33 §4 post-PASS lane); living docs keep pending-build wording.
  This landing is why `test-guide22.py` / `test-guide23.py` now fail their
  single live-asset-absent check (see §3) — not an edited-token failure.

Edited files (only where a drift line was present): `BISECT-PROTOCOL.md`,
`OUTCOME-AUDIT.md`. Not edited: `TEST-GUIDE.md`, `PHOTO-INTAKE.md`
(GUIDE33 §2b: r09rev rows already canonical; TEST-GUIDE:643
`gated-on-photo` variance explicitly not drift, GUIDE33 L102),
`SPECX2-AUDIT.md` (historical audit, see D5).

## 1. D-items — before lines (verbatim fragments) and fixes

### D1 — BISECT-PROTOCOL.md:24 (2-B1b) — FIXED

Before (fragment): `sequence-gated after r08rev/V-R09only, not immediate next flash`
(implies V-R09only precedes r11rev; contradicts L25 `(R08→R11→R09)`).

After: `sequence-gated after r08rev split, before R09 (sequence R08→R11→R09), not immediate next flash`

GUIDE33 §4 spec wording used, with `R09` uppercase instead of a new
lowercase token so the 50-occurrence `r09rev` census is unchanged
(re-counted live: 50). Canonical token now on L24 and L25.

### D2 — OUTCOME-AUDIT.md:96 (R26 cell) — FIXED by relabel (GUIDE33 §4 option a)

Before (fragment): `(sequence R08→R11→R09; SPLITSPEC §4 quoted: "revert R08 first" (only PRE-DxeCore-RED row of R08/R09/R11), a V-R08only FAIL "moves to V-R09only, then V-R11only")`

After (fragment): `(sequence R08→R11→R09; SPLITSPEC §4 quoted diagnostic order, distinct from flash sequence: "revert R08 first" (only PRE-DxeCore-RED row of R08/R09/R11), a V-R08only FAIL "moves to V-R09only, then V-R11only")`

Quoted SPLITSPEC tail kept verbatim (true quote, `SPLITSPEC-AUDIT.md` §4:
`moves to V-R09only, then V-R11only`); relabelled as diagnostic order
distinct from the flash sequence, per GUIDE33 §4 (a). Reordering inside
the quote would misquote SPLITSPEC and break `test-outcome3/4` tokens.

### D3 — OUTCOME-AUDIT.md:95 (R25 cell) — FIXED by relabel (GUIDE33 §4 option a)

Before (fragment): `a V-R08only FAIL exonerates R08, moves to V-R09only, then V-R11only`

After (fragment): `SPLITSPEC diagnostic order, distinct from flash sequence R08→R11→R09: a V-R08only FAIL exonerates R08, moves to V-R09only, then V-R11only`

Same rationale as D2; tokens `revert R08 first, then R11/R09` and
`moves to V-R09only, then V-R11only` preserved for existing harnesses.

### D4 — OUTCOME-AUDIT.md:103 (sequence notes) — FIXED

Before: `§4 (R22; R11-only R25 sequence-gated after R08, then R09, then R11;`
After: `§4 (R22; R11-only R25 sequence-gated after R08, then R11, then R09;`
(matches L104 `sequence R08→R11→R09`). Exact GUIDE33 §4 swap.

### D5 — SPECX2-AUDIT.md:99-105 stale line ref — NO EDIT (correction note only)

Before (SPECX2-AUDIT.md:99): `- **TEST-GUIDE L632 (sibling GUIDE23, landed mid-lane):**`
Correction: the quoted TEST-GUIDE r09rev row is at `TEST-GUIDE.md:644`
(file 651 lines at GUIDE33 census; GUIDE33 L100), not L632. Quoted text
still matches current L644; only the line number is stale.
`SPECX2-AUDIT.md` is a historical audit and was NOT edited in this lane
(per caps); this note supersedes its L632 ref.

Skipped with reason: TEST-GUIDE.md and PHOTO-INTAKE.md — no D-item line
present (sequences already `R08→R11→R09` at TEST-GUIDE:644 / PHOTO:48,
Stage-3 order L46→L47→L48 agrees). No edit made there.

## 2. New harness

`scripts/test-guide34.py` (stdlib only): canonical `R08→R11→R09` token in
each edited file (`BISECT-PROTOCOL.md` 2-B1b line, `OUTCOME-AUDIT.md`
R25/R26/d4 lines); stale strings absent (`after r08rev/V-R09only`,
`then R09, then R11`); D2/D3 diagnostic-order labels present; pending-build
preserved on BISECT 2-B1c / OUTCOME R26; audit tokens D1–D5 +
`TEST-GUIDE.md:644` correction. Seed `--seed`: flips the sequence token
(`R08→R11→R09` → `R08→R09→R11`) in tmp copies under `tmp/phase-guide34/`
only, seeded verify must FAIL rc1, production untouched, scratch
self-cleans. Results in `logs/phase-guide34-harness*.log` /
`logs/phase-guide34-seed*.log`. Measured: normal rc0 (21 pass / 0 fail),
seed rc1 (15 pass / 6 fail, `SEED-RESULT fails=6 scratch_absent=True`).

## 3. Existing harnesses run post-edit (≤6, rc verbatim)

Selected (edited-file relevance): test-outcome, test-outcome3 (R25/D3),
test-outcome4 (R26/D2), test-guide22 (BISECT/D1), test-guide23
(TEST-GUIDE cross-check), test-guide33 (census). PHOTO-INTAKE not edited,
so photoform harnesses omitted under the ≤6 cap.

| Harness | rc | Note |
|---|---|---|
| `scripts/test-outcome.py` | 0 | RESULT PASS |
| `scripts/test-outcome3.py` | 0 | RESULT PASS |
| `scripts/test-outcome4.py` | 0 | RESULT PASS |
| `scripts/test-guide22.py` | 1 | 25 pass / 1 fail: `FAIL r09rev asset absent pending-build (no img hash)` — live img now exists (mid-lane R09FD4 landing, §0); edited-token checks pass |
| `scripts/test-guide23.py` | 1 | 34 pass / 1 fail: same single live-asset-absent check |
| `scripts/test-guide33.py` | 0 | census still 50 occ / 43 lines, RESULT PASS-equivalent (36 pass / 0 fail) |

Logs: `logs/phase-guide34-old-*.log`. The two rc1s are pre-existing
live-state drift (asset-existence assertion vs mid-lane build landing),
not caused by the token edits above; no pending wording was changed to
chase them (out of scope, GUIDE33 §4 fold-in lane).

## 4. Cleanup

`tmp/phase-guide34/` removed after seed runs; absence verified in
`logs/phase-guide34-cleanup.log` (`SCRATCH_ABSENT_OK`). Final harness
PASS re-run after cleanup: `logs/phase-guide34-harness-final.log`.

Deliverables only: edited `BISECT-PROTOCOL.md`, `OUTCOME-AUDIT.md`, this
audit, `scripts/test-guide34.py`, `logs/phase-guide34-*.log`.
