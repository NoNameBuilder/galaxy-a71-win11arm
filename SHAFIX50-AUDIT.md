# SHAFIX50-AUDIT — fix scripts/test-hangsynth30.py stale GUIDE42-L40 token post GUIDE43 (HEALTH52)

Lane SHAFIX50. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles. Scratch only
`tmp/phase-shafix50/` (removed, verified absent below).
Edited ONLY: `scripts/test-hangsynth30.py`.
Logs: `logs/phase-shafix50-*.log`.

HEAD: `77aab12020539101096e68872dcdd302ceebc2d6` at repro, post-fix,
seed, post-cleanup and cleanup (each log line 1). GUIDE43 fold measured
live in worktree `STOCK-READY.md:40` (`scripts/test-hangsynth30.py`
untracked, `STOCK-READY.md` modified at HEAD):

```text
Odin fact (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1): load each file to slot matching its filename prefix — BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot — exact-variant files only, then use Odin's flash control. CSC erases the phone, HOME_CSC keeps your data. On disk now: BL-PRESENT: YES, AP-PRESENT: YES, CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO, slot readiness 2/4 — need same-package CP+CSC files for 4-slot load. Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates): same-package `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` named at source — user download same-package needed. No temporal slot order asserted.
```

(GUIDE43-AUDIT.md §Before/after "After", L40 replaced in place 1 line →
1 line, 42 lines post-edit; GUIDE42 substring `need same-package
CP+CSC files for 4-slot load` retained, GUIDE43 supply-source clause
inserted before `No temporal slot order asserted.` — hence exact-line
pin stales even though substring survives.)

## Repro (pre-fix, verbatim; `logs/phase-shafix50-repro.log`)

| harness | rc | fails (verbatim) |
|---|---|---|
| `scripts/test-hangsynth30.py` | 1 | `FAIL  live: STOCK-READY.md:40 GUIDE42 L40 verbatim live`; `RESULT FAIL: 1 checks failed` (all audit-token checks PASS) |

Matches HEALTH52-AUDIT.md Results table verbatim (hangsynth30 rc1,
`FAIL  live: STOCK-READY.md:40 GUIDE42 L40 verbatim live`,
TRANSIENT-RACE) and its root-cause note: GUIDE43 in-place L40 edit
(WEBSTOCK2 supply sentence folded in) superseded GUIDE42 L40 verbatim
pin (`sl[39] == L40`). Pre-fix sha256
`2b0b0c3ecd7d8e6c1209af123472451fbfdec8a0c5378a7fedf9d7184be4a168`
(`logs/phase-shafix50-prehash.log`), matching HEALTH52 prerun/end.

## Classification: LIVE-GUARD → FIXED

Decision rule (TRIAGE2, via SHAFIX49-AUDIT.md §Classification, same
pattern as SHAFIX49 for `scripts/test-hangsynth25.py` GUIDE41→GUIDE42):
"LIVE-GUARD (asserts current living-doc state, no census-date/catalog/
TOTAL pin): fix stale tokens minimal to measured live values → FIXED.
SNAPSHOT-CENSUS: NO edit → OBSOLETE-BY-DESIGN".

- `scripts/test-hangsynth30.py` — LIVE-GUARD for the STOCK-READY L40
  fail. Docstring pre-fix: "Live: TEST-GUIDE :527-530 exact (working
  file only, no git), GUIDE42/STOCK-READY L40 + 42 lines, …" — an
  explicit live section naming the living doc, with no
  census-date/catalog/TOTAL/pending-build pin for L40. Only
  `live_check()` `L40` pins the living `STOCK-READY.md` line (pre-fix
  `req(len(sl) >= 40 and sl[39] == L40, "STOCK-READY.md:40 GUIDE42 L40
  verbatim live"`, plus the 42-line cap and ≤BOOT-gate live tokens,
  which PASS unchanged). Snapshot language in the v30 registry history
  (D30-01 row incl. `GUIDE42 L40 census`, `EXPECTED`, `TOKENS` vs
  `acpi/HANGSYNTH30-AUDIT.md`) is asserted by `check()` against the
  static audit file — all PASS in repro and preserved unchanged below.
  Hence updating the live `L40` pin does not rewrite v30 audit
  assertions.

## Fix (minimal, measured-live GUIDE43 L40 only)

`scripts/test-hangsynth30.py` (3 lines changed):

- `L40` constant → GUIDE43 line verbatim above (measured
  `STOCK-READY.md:40`; GUIDE42 prefix retained, `Supply source found
  (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw
  corroborates): same-package … named at source — user download
  same-package needed.` inserted before `No temporal slot order
  asserted.`).
- Docstring live-lines wording `GUIDE42/STOCK-READY` →
  `GUIDE43/STOCK-READY` (audit-row description `D30-01 … GUIDE42 L40
  census …` preserved).
- `live_check()` FAIL message `STOCK-READY.md:40 GUIDE42 L40 verbatim
  live` → `STOCK-READY.md:40 GUIDE43 L40 verbatim live`.

Preserved unchanged: `EXPECTED`, `TOKENS`, `GATE_TOKENS`, `check()`
audit-token asserts vs `acpi/HANGSYNTH30-AUDIT.md` (incl. `need
same-package CP+CSC files for 4-slot load`, `SLOT-ORDER-PROVEN`,
`slot readiness 2/4`), the separate `GUIDE42-AUDIT.md` landed-token
live check, 42-line cap check, ≤BOOT-gate live tokens, and harness
`--seed` path.

## Verification

| run | result | log |
|---|---|---|
| hangsynth30 repro (pre-fix) | `FAIL  live: STOCK-READY.md:40 GUIDE42 L40 verbatim live`, `RESULT FAIL: 1 checks failed`, rc1 | `logs/phase-shafix50-repro.log` |
| hangsynth30 post-fix | `RESULT PASS`, rc0 | `logs/phase-shafix50-postfix.log` |
| L40 seed (tmp copy of STOCK-READY.md in `tmp/phase-shafix50/`, `CP-PRESENT: NO`→`CP-PRESENT: YES`, `live_check()` redirected at copy) | `FAIL  live: STOCK-READY.md:40 GUIDE43 L40 verbatim live`, `RESULT FAIL (seed expected): 1 checks failed`, rc1, production sha unchanged | `logs/phase-shafix50-seed.log` |
| post-cleanup hangsynth30 | `RESULT PASS`, rc0 | `logs/phase-shafix50-postcleanup.log` |

## Cleanup

Scratch `tmp/phase-shafix50/` removed, verified absent
(`logs/phase-shafix50-cleanup.log` `SCRATCH_ABSENT_OK`, re-verified in
post-cleanup log); `tmp/phase-hangsynth30/` absent.
Deliverables only: edited `scripts/test-hangsynth30.py`,
`SHAFIX50-AUDIT.md`, `logs/phase-shafix50-*.log`.
