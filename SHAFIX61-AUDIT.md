# SHAFIX61-AUDIT — scripts/test-hangsynth64.py HEALTH92 `DEVSESS11 folded tokens live (D64-01)` FAIL already resolved, no edit

Lane SHAFIX61. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles, git read-only. Scratch only
`tmp/phase-shafix61/` (removed, verified absent below).
Edited: NOTHING — `scripts/test-hangsynth64.py` untouched and
`acpi/HANGSYNTH64-AUDIT.md` untouched (no audit-token append, no
harness live-guard edit; STOP-as-fix, race proven below).
Logs: `logs/phase-shafix61-*.log`.

HEAD: `e2f0f378e48cb02227fdeff5a667e41b9a825358` at diag (same as
HEALTH92 turn); `833de04f4028ba68b1c5e0a9177dd7489f63cb5b` at
prehash/cleanup (`logs/phase-shafix61-prehash.log`,
`logs/phase-shafix61-cleanup.log`) — HEAD moved during this lane,
harness pins only historical SHAs, unaffected.

## HEALTH92 repro claim (verbatim)

HEALTH92-AUDIT.md Results table + FAIL classification:

```text
| scripts/test-hangsynth64.py | 1 | FAIL  live: DEVSESS11 folded tokens live (D64-01) | logs/phase-health92-test-hangsynth64.log |
hangsynth64 `RESULT FAIL: 1`;
- FAIL-STATE: 1 — `scripts/test-hangsynth64.py` rc1 (1 fail above);
```

(`logs/phase-health92-test-hangsynth64.log` same sole FAIL, `rc=1`,
header `size=15917B`. HEALTH92 also recorded script `15919 B` at
prerun → `15917 B` at turn/end, `acpi/HANGSYNTH64-AUDIT.md`
PRESENT `40369 B` at prerun/end.)

## Repro now (verbatim; `logs/phase-shafix61-repro.log`)

| harness | rc | result |
|---|---|---|
| `scripts/test-hangsynth64.py` | 0 | `RESULT PASS` (all audit + live checks pass, incl. `ok live: DEVSESS11 folded tokens live (D64-01)`) |

Discrepancy is timing, not a live mismatch — see Diagnosis.

## Diagnosis: harness-tail race (not audit-tail), both sides quoted

- Harness side (live) — `scripts/test-hangsynth64.py:118`:
  `req(tok(ROOT/"DEVSESS11-AUDIT.md","SPEC-CURRENT",HEAD9C,HEAD9CS,"0 stale DEVSESS1 core tokens","No \`STALE\` DEVSESS1 token to list","BOOT-SIZE-NOT-FOUND",PITPARSE_SHA,"67108864","389B","measured-dump-governs"),"DEVSESS11 folded tokens live (D64-01)")`
- DEVSESS11 side (live, `18475 B`; `logs/phase-shafix61-diag.log`):
  all 10 tokens present — `SPEC-CURRENT` byte 584 line 13,
  `67108864` byte 450 line 9, `0 stale DEVSESS1 core tokens` byte
  1171 line 25, `9c3d5ffa410b84f2a90885fe2502bff4c666758b` byte 1217
  line 26, `BOOT-SIZE-NOT-FOUND` byte 1603 line 32, parser sha
  byte 1839 line 36, `measured-dump-governs` byte 8735 line 65,
  ``No `STALE` DEVSESS1 token to list`` byte 14514 line 85 (plain
  backtick-free form absent there), `389B` byte 687 line 14.
- HANGSYNTH64 audit side (live, `40369 B`): `D64-01` byte 1500
  line 24 (count 25), verdict token
  `DEVSESS11-FOLDED-SPEC-CURRENT-9C3D5FF-STALE0-FLASH-STOP-UNCHANGED`
  byte 8548 line 114. Token already present — no append warranted.

Timing (`logs/phase-shafix61-diag.log`, `HEALTH92-AUDIT.md:41-42,108`):

- `DEVSESS11-AUDIT.md` mtime `2026-12-12T04:38:43`, `18475 B`, and
  `acpi/HANGSYNTH64-AUDIT.md` mtime `04:42:04`, `40369 B` — both
  complete before HEALTH92 turn, sizes unchanged prerun → turn →
  now. Not an audit-tail race: neither audit was truncated at turn.
- HEALTH92 prerun `04:42:52` script `15919 B`; HEALTH92 turn log
  mtime `04:42:53` script `15917 B`, `FAIL live: DEVSESS11 folded
  tokens live (D64-01)`, rc1.
- `scripts/test-hangsynth64.py` final mtime `04:43:04` (11 s after
  HEALTH92 turn log), size `15827 B` — edited after the turn by the
  in-flight HANGSYNTH64 lane. Its own logs then PASS:
  `logs/phase-hangsynth64-harness.log` (mtime `04:43:07`)
  `RESULT PASS`; `logs/phase-hangsynth64-harness-postclean.log`
  (mtime `04:43:11`) `RESULT PASS`, `postclean_rc=0`.
- Old `15917 B` harness content is not recoverable (file untracked,
  no git copy), so the exact superseded live-guard token cannot be
  quoted; size/mtime + immediate own-lane PASS prove the race.
  Plain backtick-free `No STALE DEVSESS1 token to list` is absent
  in DEVSESS11 (backticked form present, above) — consistent with a
  guard-token fix in that edit, but not asserted for the old file.

So at HEALTH92's turn the harness was still the in-flight form and
the live assert correctly failed against the complete DEVSESS11;
the HANGSYNTH64 lane itself completed the harness seconds later.
Audits not corrupt/missing tokens now (above), harness guard not
stale now.

## Classification: ALREADY-RESOLVED (harness-tail race at HEALTH92 turn) → STOP, NO EDIT

Per SHAFIX54/55/56/57/58/59/60 precedent (audit/harness completed
after health turn, harness correct rc0, STOP no-edit): audit-token
and live-guard asserts are the live contract and they PASS
unchanged; D64-01 present in audit (byte 1500/8548) and all live
tokens present in DEVSESS11 (above); hence no edit. Neither an
audit-token append (token present) nor a harness live-guard update
(pinned wording already equals live wording at `:118`) applies —
docstring (`scripts/test-hangsynth64.py:2-4`) is
`"""test-hangsynth64.py — stdlib harness for acpi/HANGSYNTH64-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth64.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""`
with no snapshot-frozen statement, and the live audits now satisfy it.

Preserved unchanged: all of `scripts/test-hangsynth64.py` (sha256
`7ca40d23535c3de98195604bddb658de4945011e0a4988a2b5811399d7f1170b`
pre- and post-lane, incl. live() `:118`) and
`acpi/HANGSYNTH64-AUDIT.md` (sha256
`066747849627d2a094cd408cf6bf6bfe0020e0c00448aab81c4da598a9032984`
pre- and post-lane).

## Verification

| run | result | log |
|---|---|---|
| hangsynth64 repro (unchanged harness, live audits) | `RESULT PASS`, rc0 | `logs/phase-shafix61-repro.log` |
| seed flip (tmp copy in `tmp/phase-shafix61/seed-HANGSYNTH64-AUDIT.md`, `PASS-L5`→`PASS-L9` ×14, harness `check()` on copy) | `RESULT FAIL (seed expected): 5`, `seed_fails_rc=1` | `logs/phase-shafix61-seed.log` |
| hangsynth64 post-fix (unchanged) | `RESULT PASS`, rc0 | `logs/phase-shafix61-postfix.log` |
| post-cleanup hangsynth64 | `RESULT PASS`, rc0 | `logs/phase-shafix61-postcleanup.log` |

## Cleanup

Scratch `tmp/phase-shafix61/` removed, verified absent
(`logs/phase-shafix61-cleanup.log` `SCRATCH_ABSENT_OK` +
`ABSENT_AFTER_POSTCLEAN_OK`); `tmp/phase-hangsynth64/` absent
(manual seed stayed in lane scratch; harness `--seed` path not
invoked this lane).
Deliverables only: untouched `scripts/test-hangsynth64.py`,
untouched `acpi/HANGSYNTH64-AUDIT.md`, `SHAFIX61-AUDIT.md`,
`logs/phase-shafix61-*.log`.
