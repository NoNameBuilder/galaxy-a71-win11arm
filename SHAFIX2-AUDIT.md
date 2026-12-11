# SHAFIX2 audit — test-audint.py stage-drivers sha ground-truth fix (host-only)

Lane SHAFIX2. Host-only harness edit, ONLY `scripts/test-audint.py` edited;
no device ops, no script/vendor edits, no git ops. Scratch only
`tmp/phase-shafix2/`, removed at lane end. Sources: `HARNSWEEP-AUDIT.md`
(test-audint.py stage-drivers `db6c118e…` ≠ patched `269a2ea5…`; SEC 20≠19),
`AUDINT-AUDIT.md` (live result sha `269a2ea5…`, SEC 19), `MCFGINT-AUDIT.md`
(later integration, live `db6c118e…`, SEC 20).

## 1. Ground truth (snapshot timing, race-safe)

Live `scripts/stage-drivers.py` sha256 snapshotted at lane start
(`2026-12-11T23:20:58+02:00`, `logs/phase-shafix2-groundtruth.log`):

- actual: `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  ≠ expected `db6c118e…` — DSDTFIX sibling lane had **already landed** before
  this snapshot: merged8 token present
  (`acpi/merged8/a71-merged8.dsl` in `DSDT_CANDIDATES`, `logs/phase-shafix2-groundtruth2.log`).
- Rechecked unchanged at every subsequent run and at final check
  (`logs/phase-shafix2-final-sha.log`, `logs/phase-shafix2-final-check.log`:
  still `7b45ef9c…`, merged8 present). Per task §4, pin the actual
  snapshot sha (DSDTFIX already landed at final run), not pre-dsdtfix
  `db6c118e…`. Pinned style retained (no dynamic live-sha assert).
  If DSDTFIX edits stage-drivers again after this lane, harness FAILs
  until re-pinned — by design.

Live vendor (read-only decode count, `logs/phase-shafix2-groundtruth2.log`):
110 INFs on disk / 109 staged, `&SUBSYS_SEC07150` = **20** (19 AUDINT-era
+ 1 mcfg `mcfg_subsys_ext7150.inf`, per MCFGINT-AUDIT). Audio delta INFs
each still carry exactly 1 SEC line with their AUDINT tokens.

## 2. Repro (pre-fix, verbatim, `logs/phase-shafix2-repro.log`, rc=1)

```
FAIL stage-drivers sha 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39 != patched 269a2ea556143ff50493ba3e0ae6bbf390a45f3eb24b89d1bf7046b4a8ed157a
FAIL SEC07150 lines 20 != 19 (17+2 audio)
RESULT FAIL (2)
```

Only these 2 asserts failed; INF/staged counts, delta-INF tokens, trio+uke
shas, step-5 audio tokens all passed live. HARNSWEEP's then-live
`db6c118e…` differs from this lane's snapshot because DSDTFIX landed
in between (see §1).

## 3. Token fixes (minimal, harness-only)

1. `PATCHED_SHA` `269a2ea5…` → snapshot `7b45ef9c…` (+3-line comment citing
   SHAFIX2 snapshot timing / DSDTFIX merged8 landing).
2. SEC assert `19` → `20` + message/comment citing MCFGINT
   (`19 AUDINT + 1 mcfg = 20 live`). Live-vendor assert updated; AUDINT-era
   delta-INF token asserts (qcacsp / qcaudminiport) preserved verbatim —
   historical intent kept, only the live total moved.
3. Docstring lines 5-9 updated to state the pin + SEC 20 rationale.
4. `SCRATCH` `tmp/phase-audint/seed` → `tmp/phase-shafix2/seed` (lane
   scratch-only constraint; seed self-cleans file+parent dir as before).

No other tokens changed. Vendor/script files untouched.

## 4. Post-fix verification

- `python3 scripts/test-audint.py` rc0 PASS
  (`logs/phase-shafix2-harness.log`).
- `python3 scripts/test-audint.py --seed` rc1 FAIL expected
  (`logs/phase-shafix2-seed.log`): flipped copy count 0≠1.
- Cleanup: `tmp/phase-shafix2/` removed — also absent after seed runs,
  which rmdir it (`logs/phase-shafix2-cleanup.log`); `tmp/phase-audint/`
  never created.
- Post-cleanup reruns (`logs/phase-shafix2-harness-postcleanup.log` rc0,
  `logs/phase-shafix2-seed-postcleanup.log` rc1) PASS/FAIL as expected;
  final sha recheck `7b45ef9c…` unchanged
  (`logs/phase-shafix2-final-check.log`).

Logs: `logs/phase-shafix2-groundtruth.log`, `…-groundtruth2.log`,
`…-repro.log`, `…-harness.log`, `…-seed.log`, `…-final-sha.log`,
`…-cleanup.log`, `…-harness-postcleanup.log`, `…-seed-postcleanup.log`,
`…-final-check.log`.
