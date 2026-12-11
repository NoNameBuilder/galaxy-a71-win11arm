# SHAFIX44-AUDIT — fix scripts/test-status12.py stale FAIL (HEALTH22)

Lane SHAFIX44. Python harness only (`nice -n 10`, ≤60s). No emulation,
no builds. Scratch only `tmp/phase-shafix44/` (removed, verified absent
below); harness `--seed` scratch `tmp/phase-status12/` self-removed by
harness. Only edited: `scripts/test-status12.py` (1 line).
`scripts/test-safety1.py` untouched (SHAFIX43 lane; its pre-existing
modification was observed read-only, never edited here).
Logs: `logs/phase-shafix44-*.log`.

## Repro (pre-fix, verbatim sole fail)

HEALTH22-AUDIT.md:54: `FAIL missing source token
'RELEASE12-ABSENT-G3-CARRIED' in acpi/HANGSYNTH14-AUDIT.md`;
`RESULT FAIL (1 fails)`.

Reproduced live this lane (`logs/phase-shafix44-repro.log`, rc=1):

```
FAIL missing source token 'RELEASE12-ABSENT-G3-CARRIED' in acpi/HANGSYNTH14-AUDIT.md
RESULT FAIL (1 fails)
rc=1
```

All other checks passed in-log (SIZE lines, live feeds/GenFw/GenFds/imgs).

## Classification: other — live-doc source-token drift (not HEAD, not disk)

- Not HEAD-token drift (class b): harness HEAD tokens (`400e40c` + full,
  `960ecee` + full, `26d5306d` + full) are `AUDIT_TOKENS` checked
  against static `STATUS12-AUDIT.md` historical text, not live git
  (STATUS12-AUDIT §Harness: "HEAD/remote printed via inventory log, not
  re-asserted live"). Those tokens still pass. Live HEAD was
  `84870d99ac404bcda847639cff7d57cdd74061c6` at repro/post-fix.
- Not disk-token volatility: `DF_FREE` printed snapshot-only, not
  asserted (harness `live_checks`); live values varied across runs
  (repro 8933830656, post-fix 8901910528) with no df assert to fail.
- Actual cause: source file `acpi/HANGSYNTH14-AUDIT.md` superseded the
  snapshot token. At its 01:43:13 snapshot `RELEASE12-AUDIT.md` was
  ABSENT; at 01:44:57 recheck it was PRESENT (22431 B), and D14-02 new
  verdict is `RELEASE12-G3-STILL-BLOCKED-REFINED` (HANGSYNTH14 lines
  39, 58). Measured live: `RELEASE12-ABSENT-G3-CARRIED` count 0 in
  HANGSYNTH14; successor `RELEASE12-G3-STILL-BLOCKED-REFINED` count 2
  (`logs/phase-shafix44-measure1.log`).

## Fix (1 line, `scripts/test-status12.py:30` SOURCES only)

```diff
-    ("acpi/HANGSYNTH14-AUDIT.md", "RELEASE12-ABSENT-G3-CARRIED"),
+    ("acpi/HANGSYNTH14-AUDIT.md", "RELEASE12-G3-STILL-BLOCKED-REFINED"),
```

Preserved: `AUDIT_TOKENS` line 107 `RELEASE12-ABSENT-G3-CARRIED` stays —
it asserts `STATUS12-AUDIT.md` historical snapshot text (still present
there, lines 38/210), so the STATUS12 claim assert is unchanged. No
claim asserts removed; source check now verifies the successor D14-02
verdict token actually present in HANGSYNTH14.

## Verification

- Post-fix (`logs/phase-shafix44-postfix.log`): `RESULT PASS`, rc=0,
  at HEAD `84870d99ac404bcda847639cff7d57cdd74061c6`.
- Seed (`logs/phase-shafix44-seed.log`): `--seed` flips
  `PASS-BUILD`→`PASS-BUILX`, `RESULT FAIL (2 fails)`, rc=1 as required;
  production audit untouched; harness seed scratch self-removed.
- TRANSIENT-HEAD-MOVE: HEAD moved during cleanup
  `84870d99ac404bcda847639cff7d57cdd74061c6` →
  `0953a546e20ed4baebbedf989f2e6b5441884bfb` (concurrent push, read-only
  observation). Harness has no live-HEAD assert, so no sole-HEAD-token
  failure arose; re-measured and re-ran at the new HEAD.
- Post-cleanup (`logs/phase-shafix44-postcleanup.log`):
  `tmp/phase-shafix44 ABSENT verified` (`logs/phase-shafix44-cleanup.log`),
  then `RESULT PASS`, rc=0, at HEAD
  `0953a546e20ed4baebbedf989f2e6b5441884bfb`. Final re-measure run
  logged in `logs/phase-shafix44-final.log` with HEAD-at-run echoed in-log.

## Deliverables

`scripts/test-status12.py` (edited, untracked in git as received),
`SHAFIX44-AUDIT.md`, `logs/phase-shafix44-*.log`. Cleanup:
`tmp/phase-shafix44` absent verified; no other files edited.
