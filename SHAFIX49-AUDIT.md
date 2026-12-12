# SHAFIX49-AUDIT — fix scripts/test-hangsynth25.py stale GUIDE41-L40 token post GUIDE42 (HEALTH45)

Lane SHAFIX49. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles. Scratch only
`tmp/phase-shafix49/` (removed, verified absent below).
Edited ONLY: `scripts/test-hangsynth25.py`.
Logs: `logs/phase-shafix49-*.log`.

HEAD: `d70cea05a5043b663fe39578218da6fc434b43ac` at repro, post-fix and
post-cleanup (each log line 1). GUIDE42 fold at HEAD and worktree alike,
measured live `STOCK-READY.md:40`:

```text
Odin fact (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1): load each file to slot matching its filename prefix — BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot — exact-variant files only, then use Odin's flash control. CSC erases the phone, HOME_CSC keeps your data. On disk now: BL-PRESENT: YES, AP-PRESENT: YES, CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO, slot readiness 2/4 — need same-package CP+CSC files for 4-slot load. No temporal slot order asserted.
```

(GUIDE42-AUDIT.md §Before/after "After", L40 replaced in place 1 line →
1 line, 42 lines post-edit; `CP-PRESENT: NO` / `CSC-PRESENT: NO` /
slot readiness 2/4 entries are the only addition vs GUIDE41 L40.)

## Repro (pre-fix, verbatim; `logs/phase-shafix49-repro.log`)

| harness | rc | fails (verbatim) |
|---|---|---|
| `scripts/test-hangsynth25.py` | 1 | `FAIL  live: STOCK-READY.md:40 GUIDE41 L40 verbatim live`; `RESULT FAIL: 1 checks failed` (all audit-token checks PASS) |

Matches HEALTH45-AUDIT.md Results table verbatim (hangsynth25 rc1,
`FAIL  live: STOCK-READY.md:40 GUIDE41 L40 verbatim live`) and its
root-cause note: GUIDE42 L40 edit superseded GUIDE41 L40 verbatim,
deterministic FAIL-STATE not a race.

## Classification: LIVE-GUARD → FIXED; OBSOLETE-BY-DESIGN considered, rejected

Decision rule (TRIAGE2-AUDIT.md, via SHAFIX48-AUDIT.md §Classification):
"LIVE-GUARD (asserts current living-doc state, no census-date/catalog/
TOTAL pin): fix stale tokens minimal to measured live values → FIXED.
SNAPSHOT-CENSUS (asserts then-state at its audit date): NO edit →
OBSOLETE-BY-DESIGN".

- `scripts/test-hangsynth25.py` — LIVE-GUARD for the STOCK-READY L40
  fail. Docstring pre-fix: "Live: TEST-GUIDE :527-530 exact (working +
  git show HEAD:), GUIDE41 / STOCK-READY L40 + 42 lines, …" — an
  explicit live section naming the living doc, with no
  census-date/catalog/TOTAL/pending-build pin for L40. Only
  `live_check()` `L40` pins the living `STOCK-READY.md` line (pre-fix
  `req(len(sl) >= 40 and sl[39] == L40, "STOCK-READY.md:40 GUIDE41 L40
  verbatim live")`, plus the 42-line cap and ≤BOOT-gate live tokens,
  which PASS unchanged). Snapshot language in the v25 registry history
  (D25-01 GUIDE41 row, `EXPECTED`, `TOKENS` vs
  `acpi/HANGSYNTH25-AUDIT.md`) is asserted by `check()` against the
  static audit file — all PASS in repro and preserved unchanged below.
  Hence updating the live `L40` pin does not rewrite v25 audit
  assertions. Same live-guard pattern as SHAFIX48 precedent for
  `scripts/test-hangsynth20.py` (`TG_LINES` updated to measured
  GUIDE40 lines, audit `TOKENS` preserved, FIXED not
  OBSOLETE-BY-DESIGN).

## Fix (minimal, measured-live GUIDE42 L40 only)

`scripts/test-hangsynth25.py` (4 insertions / 4 deletions):

- `L40` constant → GUIDE42 line verbatim above (measured
  `STOCK-READY.md:40`; GUIDE41 prefix retained, `On disk now:
  BL-PRESENT: YES, … slot readiness 2/4 — need same-package CP+CSC
  files for 4-slot load.` inserted before `No temporal slot order
  asserted.`).
- Docstring live-lines wording `GUIDE41 /` → `GUIDE42 /` (audit-row
  description `D25-01 GUIDE41 …` preserved).
- `live_check()` comment `# GUIDE41 fold live:` → `# GUIDE42 fold
  live:`; FAIL message `STOCK-READY.md:40 GUIDE41 L40 verbatim live`
  → `STOCK-READY.md:40 GUIDE42 L40 verbatim live`.

Preserved unchanged: `EXPECTED`, `TOKENS`, `GATE_TOKENS`, `check()`
audit-token asserts vs `acpi/HANGSYNTH25-AUDIT.md` (incl.
`GUIDE41-STOCKREADY-L40-SLOTORDERPROVEN-42LINES`), the separate
`GUIDE41-AUDIT.md` landed-token live check, 42-line cap check,
≤BOOT-gate live tokens, and harness `--seed` path.

## Verification

| run | result | log |
|---|---|---|
| hangsynth25 repro (pre-fix) | `FAIL  live: STOCK-READY.md:40 GUIDE41 L40 verbatim live`, `RESULT FAIL: 1 checks failed`, rc1 | `logs/phase-shafix49-repro.log` |
| hangsynth25 post-fix | `RESULT PASS`, rc0 | `logs/phase-shafix49-postfix.log` |
| L40 seed (tmp copy of STOCK-READY.md in `tmp/phase-shafix49/`, `CP-PRESENT: NO`→`CP-PRESENT: YES`, `live_check()` redirected at copy) | `FAIL  live: STOCK-READY.md:40 GUIDE42 L40 verbatim live`, `RESULT FAIL (seed expected): 1 checks failed`, rc1, production sha unchanged | `logs/phase-shafix49-seed.log` |
| post-cleanup hangsynth25 | `RESULT PASS`, rc0 | `logs/phase-shafix49-postcleanup.log` |

## Cleanup

Scratch `tmp/phase-shafix49/` removed, verified absent
(`logs/phase-shafix49-cleanup.log` `SCRATCH_ABSENT_OK`, re-verified in
post-cleanup log); `tmp/phase-hangsynth25/` absent.
Deliverables only: edited `scripts/test-hangsynth25.py`,
`SHAFIX49-AUDIT.md`, `logs/phase-shafix49-*.log`.
