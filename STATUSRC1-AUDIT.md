# STATUSRC1-AUDIT — STATUS41 re-validated post-SHAFIX53, no edit

Lane STATUSRC1. Static only: NO EMULATION/QEMU ever, NO builds.
Python harness runs only (`nice -n 10 timeout 60`, ≤60s each).
Scratch ONLY `tmp/phase-statusrc1/` (seed copy, removed, verified absent).
Git read-only (`rev-parse` / `log` only here). Edited: NOTHING existing.
Logs: `logs/phase-statusrc1-*.log`.
Deliverables only: `STATUSRC1-AUDIT.md`, `scripts/test-statusrc1.py`,
`logs/phase-statusrc1-*.log`.

HEADshort-as-found token `3e1bd6fa`, full
`3e1bd6fa3311565dfdea996cb86f5771c17e11ce` at prehash/status41 run
(`logs/phase-statusrc1-prehash.log`; HEAD moved again before cleanup
log — concurrent lane, not folded):
`3e1bd6fa3311565dfdea996cb86f5771c17e11ce work: guide45 BISECT AP fold, push123 record, health59 clean, assets37, status40`).

## Verdict

`STATUS41-CURRENT` — no stale list. STALE: none.

## HEALTH60 / SHAFIX53 race (read, quoted)

HEALTH60-AUDIT.md at its turn:
`FAIL missing audit token: '7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23'`,
`RESULT FAIL (1 fails)`, classified FAIL-STATE there.
SHAFIX53-AUDIT.md diagnosis: HEALTH60 recorded `STATUS41-AUDIT.md`
`52508 B → 52561 B`; mtime `2026-12-12T03:00:05` (3 s after HEALTH60
turn `2026-12-12T03:00:02+02:00`); delta `53` = truncated
`7091c6ea…` expanded to full 64-char sha; classification
ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH60 turn), no edit.

## Check 1: token in STATUS41-AUDIT.md live

- Full token present: `7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23`
  count 1 in `STATUS41-AUDIT.md` (`logs/phase-statusrc1-prehash.log`:
  `7091_count_STATUS41=1`).
- At `STATUS41-AUDIT.md:221`:
  `post-GUIDE44 (post-fix sha `7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23`), counted once at RELEASE31`
- Truncated descriptive form still at `:597` (`7091c6ea…` subforms) —
  not the assert site.
- Live source sha matches pin: `sha256sum scripts/test-phoneready2.py`
  = `7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23`
  (`logs/phase-statusrc1-prehash.log`). Token is phoneready2 post-fix
  sha, not STATUS41's own sha (`2ee1aeee07178023b729753997b478c8765c41a2833e1caa700a51a243ba2334`).
- `STATUS41-AUDIT.md` live: 52561 B, mtime `2026-12-12 03:00:05.511348304 +0200`.
- `scripts/test-status41.py` live sha unchanged vs SHAFIX53:
  `0387611a76d8da23ef4e9644b26e9ad5bc86256c2b1c31c906aa2379af6e0106`, 18573 B.

## Check 2: old harness run now (verbatim)

`nice -n 10 timeout 60 python3 scripts/test-status41.py`
(`logs/phase-statusrc1-status41.log`):

```text
RESULT PASS
rc=0
```

Exit rc0, `RESULT PASS` — HEALTH60 rc1 was the in-flight truncated
form only; harness correct, audit now complete. No edit warranted.

## Check 3: claims count vs STATUS42 sibling snapshot

STATUS41 own counts (`STATUS41-AUDIT.md:67-69`):

```text
CLAIMS: 13
CHANGED: 2
UNCHANGED: 11
```

STATUS42 sibling PRESENT (not absent): `STATUS42-AUDIT.md` 58610 B at
this lane. Its snapshot of STATUS41 (`STATUS42-AUDIT.md:35-37` and
`:361-363`, `logs/phase-statusrc1-prehash.log`):

```text
STATUS41-AUDIT.md` PRESENT at snapshot (52561 B — `CLAIMS: 13`,
`CHANGED: 2`, `UNCHANGED: 11`, disk `9059377152`, HEAD
`7e0be3d9ba2eb95cd1dd5998d82441c3dded0982`)
```

Matches STATUS41 live exactly: size 52561 B, `CLAIMS: 13`,
`CHANGED: 2`, `UNCHANGED: 11`, disk `9059377152`, HEADshort-as-found
token `7e0be3d9`, full `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982`.
STATUS42 own counts are `CLAIMS: 13` / `CHANGED: 3` / `UNCHANGED: 10`
(successor delta, not a STATUS41 correction): HEAD moved to
`3e1bd6fa` and remote-equality flipped there (STATUS42 C1+C3+C7).
That supersession does not stale STATUS41's frozen snapshot claims.
`tmp/phase-status41` absent, `tmp/phase-status42` absent at prehash.

## Harness / seed / cleanup

- `scripts/test-statusrc1.py` (stdlib): asserts tokens in this audit
  (`7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23`,
  HEADshort-as-found `7e0be3d9` + full
  `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982`, current HEADshort-as-found
  `3e1bd6fa` + full `3e1bd6fa3311565dfdea996cb86f5771c17e11ce`,
  `STATUS41-CURRENT`, `CLAIMS: 13`, `CHANGED: 2`, `UNCHANGED: 11`,
  `52561`, `9059377152`, `STATUS42-AUDIT.md` PRESENT,
  `tmp/phase-statusrc1`) and live-asserts the 7091 token present in
  `STATUS41-AUDIT.md`. Optional `--seed` path: copies this audit to
  `tmp/phase-statusrc1/seed-audit.md`, flips the 7091 token to
  `0000000000000000000000000000000000000000000000000000000000000000` in
  the copy only, must FAIL rc1 (`logs/phase-statusrc1-seed.log`).
- Post-cleanup rerun PASS rc0 (`logs/phase-statusrc1-postcleanup.log`).
- Scratch `tmp/phase-statusrc1/` removed, verified absent
  (`logs/phase-statusrc1-cleanup.log` `SCRATCH_ABSENT_OK`).
