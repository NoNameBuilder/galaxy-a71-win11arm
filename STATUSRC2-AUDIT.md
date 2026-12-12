# STATUSRC2-AUDIT — STATUS45 re-validated post-SHAFIX54, no edit

Lane STATUSRC2. Static only: NO EMULATION/QEMU ever, NO builds.
Python harness runs only (`nice -n 10 timeout 60`, ≤60s each).
Scratch ONLY `tmp/phase-statusrc2/` (seed copy, removed, verified absent).
Git read-only (`rev-parse` / `log` only here). Edited: NOTHING existing.
Logs: `logs/phase-statusrc2-*.log`.
Deliverables only: `STATUSRC2-AUDIT.md`, `scripts/test-statusrc2.py`,
`logs/phase-statusrc2-*.log`.

HEADshort-as-found token `67ce7cf`, full
`67ce7cfc66987afd50232f12793205ddcb69a432` at prehash/status45 run
(`logs/phase-statusrc2-prehash.log`; same HEAD at status46 check
`logs/phase-statusrc2-status46.log`):
`67ce7cfc66987afd50232f12793205ddcb69a432 work: push132 record, status45, release35, health64 status45fail noted, photorec3 current, assets45`.
STATUS45 HEADshort-as-found token `db1a2cbd`, full
`db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` (STATUS45 snapshot HEAD,
now ancestor; successor-lane HEAD move, not a STATUS45 stale item).

## Verdict

`STATUS45-CURRENT` — no stale list. STALE: none.

## HEALTH64 / SHAFIX54 race (read, quoted)

HEALTH64-AUDIT.md at its turn:
`FAIL missing audit token: 'STATUS43-AUDIT.md` PRESENT'`,
`RESULT FAIL (1 fails)`, rc1, classified FAIL-STATE there
(HEALTH64 turn `2026-12-12T03:18:08+02:00`; STATUS45 audit then
`39467 B`, script `16542 B` → `16823 B` at HEALTH64 end capture).
SHAFIX54-AUDIT.md diagnosis: delta `39727-39467 = 260` = exactly the
4-line block at `STATUS45-AUDIT.md:295-298` (260 B) containing the token;
STATUS45 mtime `2026-12-12T03:18:56`, size `39727 B`; classification
ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH64 turn), no edit, harness
sha256 `08ca9109004871975420a1e5ae0a4bdff80c1a7b0c61a12361ef82127246a87c`
unchanged pre/post SHAFIX54.

## Check 1: token in STATUS45-AUDIT.md live

- Token present: `STATUS43-AUDIT.md` PRESENT` count 1 in
  `STATUS45-AUDIT.md` (`logs/phase-statusrc2-prehash.log`:
  `token='STATUS43-AUDIT.md` PRESENT' count=1 in_text=True`).
- At `STATUS45-AUDIT.md:295`:
  `` `STATUS43-AUDIT.md` PRESENT committed in parent chain (40773 B; ``
  Block `:295-298` is the 260 B block SHAFIX54 measured.
- `STATUS45-AUDIT.md` live: 39727 B, mtime `2026-12-12 03:18:56.783512024 +0200`,
  sha256 `f14a7459d1049aa6986b4a4393896c0bc9de9bf1202877f40520f1259de0bc3f`.
- `STATUS43-AUDIT.md` live: 40773 B (matches `:295` parenthetical).
- `scripts/test-status45.py` live sha unchanged vs SHAFIX54:
  `08ca9109004871975420a1e5ae0a4bdff80c1a7b0c61a12361ef82127246a87c`, 16823 B.

## Check 2: old harness run now (verbatim)

`nice -n 10 timeout 60 python3 scripts/test-status45.py`
(`logs/phase-statusrc2-status45.log`):

```text
RESULT PASS
rc=0
```

Exit rc0, `RESULT PASS` — HEALTH64 rc1 was the in-flight truncated
form only; harness correct, audit now complete. No edit warranted.

## Check 3: claims count vs STATUS46 sibling snapshot

STATUS45 own counts (`STATUS45-AUDIT.md:67-69`):

```text
CLAIMS: 13
CHANGED: 2
UNCHANGED: 11
```

STATUS46 sibling: ABSENT at prehash (`logs/phase-statusrc2-prehash.log`
`2026-12-12T03:22:11+02:00`, `tmp/phase-status46` present = lane in
flight), PRESENT at status46 check (`logs/phase-statusrc2-status46.log`:
`STATUS46-AUDIT.md` 40355 B, mtime `2026-12-12 03:22:21.299208329 +0200`;
`scripts/test-status46.py` ABSENT at that check, `tmp/phase-status46`
present — sibling still in flight, snapshot-or-absent audit usable).
Its snapshot of STATUS45 (`STATUS46-AUDIT.md:31-35` and `:266-270`):

```text
STATUS45-AUDIT.md` PRESENT at snapshot (39727 B, 516 lines —
`CLAIMS: 13`, `CHANGED: 2`, `UNCHANGED: 11`, disk `9012002816`, HEAD
`db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe`)
```

Matches STATUS45 live exactly: size 39727 B, `CLAIMS: 13`,
`CHANGED: 2`, `UNCHANGED: 11`, disk `9012002816`, HEADshort-as-found
token `db1a2cbd`, full `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe`.
STATUS46 own counts are also `CLAIMS: 13` / `CHANGED: 2` /
`UNCHANGED: 11` (`STATUS46-AUDIT.md:72-74`, successor delta, not a
STATUS45 correction): HEAD moved to `79b8ffe5` there (STATUS46 C1+C7:
HEAD + disk). That supersession does not stale STATUS45's frozen
snapshot claims. `tmp/phase-status45` absent at prehash/check;
`tmp/phase-status46` present (sibling lane, not touched).

## Harness / seed / cleanup

- `scripts/test-statusrc2.py` (stdlib): asserts tokens in this audit
  (`STATUS43-AUDIT.md` PRESENT`, HEADshort-as-found `db1a2cbd` + full
  `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` (STATUS45 snapshot), current
  HEADshort-as-found `67ce7cf` + full
  `67ce7cfc66987afd50232f12793205ddcb69a432`, `STATUS45-CURRENT`,
  `CLAIMS: 13`, `CHANGED: 2`, `UNCHANGED: 11`, `39727`, `9012002816`,
  `40355`, `08ca9109004871975420a1e5ae0a4bdff80c1a7b0c61a12361ef82127246a87c`,
  `STATUS46-AUDIT.md`, `tmp/phase-statusrc2`, `RESULT PASS`) and
  live-asserts the `STATUS43-AUDIT.md` PRESENT` token present in
  `STATUS45-AUDIT.md` at line 295. Optional `--seed` path: copies this
  audit to `tmp/phase-statusrc2/seed-audit.md`, flips the
  `STATUS43-AUDIT.md` PRESENT` token to `STATUS43-AUDIT.md` ABSENT` in
  the copy only, must FAIL rc1 (`logs/phase-statusrc2-seed.log`).
- Post-cleanup rerun PASS rc0 (`logs/phase-statusrc2-postcleanup.log`).
- Scratch `tmp/phase-statusrc2/` removed, verified absent
  (`logs/phase-statusrc2-cleanup.log` `SCRATCH_ABSENT_OK`).
