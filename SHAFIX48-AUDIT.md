# SHAFIX48-AUDIT — fix scripts/test-status22.py + scripts/test-hangsynth20.py stale FAILs post GUIDE40 (HEALTH36)

Lane SHAFIX48. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles. Scratch only
`tmp/phase-shafix48/` (removed, verified absent below); harness `--seed`
scratch (`tmp/phase-status22/`, `tmp/phase-hangsynth20/`) self-removed by
harnesses. Edited ONLY: `scripts/test-status22.py`,
`scripts/test-hangsynth20.py`. SHAFIX47 files
(`scripts/test-safety1.py`, `scripts/test-guide39.py`, observed `M` in git
status concurrently) not touched. Logs: `logs/phase-shafix48-*.log`.

HEAD: HEALTH36 start/end `4957a0e296c01e4cf7a63f2428174331b262ce6c` →
`c33cb634b9b46a817c299c46d4bbd1c5ae936d6d` (HEALTH36-AUDIT.md §HEAD).
This lane repro/post-fix/post-cleanup HEAD
`a26d8dfe18f47f12c175bfd148b911990c722da1` (`logs/phase-shafix48-repro.log`,
`logs/phase-shafix48-postcleanup.log`); no HEAD-token assert in either
harness failed. GUIDE40 fold now at HEAD and worktree alike, measured
`TEST-GUIDE.md:527-530`:

```text
Web PIT (WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT `16384` blocks (wrong-device SM-A716 excluded).
`APPLICABLE-4096` (type8 UFS sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall libpit no block-size field.
BOOT_bytes=67108864 (16384×4096=67108864 B); rejected 512B candidate 8388608 B (16384×512) noted as rejected, not applicable.
Flash gate STOP pending same-session device print-pit: `heimdall print-pit > tmp/phase-flash-pit.txt` + pit-parse rc0 + stated F; web PIT is not a device dump.
```

(GUIDE40-AUDIT.md §Anchor "After", `TEST-GUIDE.md:527-530` APPLICABLE-4096;
line 530 unchanged.)

## Repro (pre-fix, verbatim; `logs/phase-shafix48-repro.log`)

| harness | rc | fails (verbatim) |
|---|---|---|
| `scripts/test-status22.py` | 1 | `FAIL missing source token '16384×512=8388608' in TEST-GUIDE.md`; `FAIL missing source token 'size-GO under BOTH factors' in TEST-GUIDE.md`; `FAIL live TEST-GUIDE gate token missing: '16384×512=8388608'`; `FAIL live TEST-GUIDE gate token missing: 'size-GO under BOTH factors'`; `RESULT FAIL (4 fails)` |
| `scripts/test-hangsynth20.py` | 1 | `FAIL  live: TEST-GUIDE.md:527 exact line`; `FAIL  live: TEST-GUIDE.md:528 exact line`; `FAIL  live: TEST-GUIDE.md:529 exact line`; `RESULT FAIL: 3 checks failed` (530 PASS; all audit-token checks PASS) |

Matches HEALTH36-AUDIT.md Results table verbatim. Root cause both:
GUIDE39 both-factor block at `TEST-GUIDE.md:527-530` replaced by GUIDE40
APPLICABLE-4096 fold (GUIDE40-AUDIT.md §Anchor; HEALTH36 §FAIL
classification: "All 4 FAIL-STATE share the GUIDE40 APPLICABLE-4096 fold").

## Classification: LIVE-GUARD (both) → FIXED; OBSOLETE-BY-DESIGN considered, rejected

Decision rule (TRIAGE2-AUDIT.md §Decision rule): "LIVE-GUARD (asserts
current living-doc state, no census-date/catalog/TOTAL pin): fix stale
tokens minimal to measured live values → FIXED. SNAPSHOT-CENSUS (asserts
then-state at its audit date): NO edit → OBSOLETE-BY-DESIGN". TRIAGE2
obsolete set carries explicit pins in docstring/audit (`Pre-fold-in spec
harness: … live docs still pending-build`; `Mode: EDIT case, pending-build`;
`vs ASSETS3-AUDIT sec.2 live catalog`; `TOTAL-OCC: 50 / TOTAL-LINES: 43`
census pin). Neither harness here carries such a pin for TEST-GUIDE.

- `scripts/test-status22.py` — LIVE-GUARD for TEST-GUIDE fail tokens.
  Docstring/code: `SOURCES` asserts named-source tokens including
  `("TEST-GUIDE.md", "16384×512=8388608")`,
  `("TEST-GUIDE.md", "size-GO under BOTH factors")` (pre-fix lines 53-54),
  and `live_checks()` asserts the same tokens against live
  `TEST-GUIDE.md` (pre-fix lines 303-307) alongside live feeds/GenFw/
  GenFds/imgs. Snapshot language in STATUS22-AUDIT.md ("frozen; values are
  that snapshot, not a live claim after it", lines 11-13; "HEAD/remote/
  TEST-GUIDE@HEAD printed via inventory log, not re-asserted live",
  lines 391-392) covers the HEAD/blob tokens, which are `AUDIT_TOKENS`
  checked against static `STATUS22-AUDIT.md` text — class-b HEAD-token
  drift per SHAFIX44-AUDIT.md §Classification ("harness HEAD tokens …
  are `AUDIT_TOKENS` checked against static `STATUS12-AUDIT.md` historical
  text, not live git"). Those tokens PASS in repro (sole fails are the 4
  live/source TEST-GUIDE tokens) and are preserved unchanged below,
  exactly as SHAFIX44 preserved `RELEASE12-ABSENT-G3-CARRIED` in
  `AUDIT_TOKENS` while fixing the one `SOURCES` line (SHAFIX44 §Fix).
  Successor `scripts/test-status23.py` likewise tracks current guide in
  live tokens (`67108864`, lines 258-260), not GUIDE39 phrases.
- `scripts/test-hangsynth20.py` — LIVE-GUARD for TEST-GUIDE lines.
  Docstring: "Live: TEST-GUIDE :527-530 exact, GUIDE39/WEBPIT2/WEBPIT3/
  FD12BUILD tokens" (line 14 pre-fix); audit §7 (acpi/HANGSYNTH20-AUDIT.md
  lines 305-306): "live bounded checks (TEST-GUIDE :527-530 exact lines,
  …)". Snapshot language considered: v20 delta file ("This file is a
  delta vs v19, not a full registry reprint", lines 15-16; "a sibling
  landing after 02:05:58 is a successor-lane recheck, not folded here",
  lines 40-41; D20-01 quotes GUIDE39 `:527-530` lines verbatim). That
  registry history is asserted by `check()`/`TOKENS` against
  `acpi/HANGSYNTH20-AUDIT.md` itself (`FACTOR-CONFLICT`,
  `size-GO under BOTH factors`, D20-01 row tokens) — all PASS in repro
  and preserved unchanged. Only `live_check()` `TG_LINES` pins the living
  guide, so updating `TG_LINES` to measured GUIDE40 lines (identical to
  successor `scripts/test-hangsynth21.py` `TG_LINES`) does not rewrite the
  v20 audit assertions. No census/TOTAL/pending-build pin distinguishes
  this from TRIAGE2 obsolete set. Hence FIXED, not OBSOLETE-BY-DESIGN.
  Same live-guard pattern as concurrent SHAFIX47 `test-guide39.py`
  rewrite (observed read-only: "Live guard on TEST-GUIDE.md (reads live
  doc, not GUIDE39-AUDIT.md)").

## Fixes (minimal, measured-live GUIDE40 tokens only)

- `scripts/test-status22.py` (3 insertions / 3 deletions):
  `SOURCES` and `live_checks()` tokens
  `"16384×512=8388608"` → `"16384×4096=67108864"` and
  `"size-GO under BOTH factors"` → `"APPLICABLE-4096"`
  (both present verbatim at `TEST-GUIDE.md:528-529` above).
  `AUDIT_TOKENS` (incl. `FACTOR-CONFLICT`, `8388608`, blob
  `2bf5778dcc46ec8e69f4026833d7bc45abff89d5`) and all other `SOURCES`
  (immutable named audits) unchanged.
- `scripts/test-hangsynth20.py` (6 insertions / 6 deletions):
  `TG_LINES[527]`, `[528]`, `[529]` → GUIDE40 lines verbatim above
  (530 unchanged); docstring live-lines wording updated to match
  (audit-row description preserved). `TOKENS`/`EXPECTED`/`check()`
  audit assertions unchanged.

## Verification

| run | result | log |
|---|---|---|
| status22 post-fix | `RESULT PASS`, rc0 | `logs/phase-shafix48-postfix.log` |
| hangsynth20 post-fix | `RESULT PASS`, rc0 | `logs/phase-shafix48-postfix.log` |
| status22 `--seed` (8388608→8388609 audit copy) | `RESULT FAIL (1 fails)`, rc1 | `logs/phase-shafix48-seed.log` |
| hangsynth20 `--seed` (8388608→8388609 audit copy) | `RESULT FAIL (seed expected): 4 checks failed`, rc1, production sha unchanged | `logs/phase-shafix48-seed.log` |
| post-cleanup status22 + hangsynth20 | `RESULT PASS` each, rc0 | `logs/phase-shafix48-postcleanup.log` |

## Cleanup

Scratch `tmp/phase-shafix48/` removed, verified absent
(`logs/phase-shafix48-cleanup.log`, re-verified in post-cleanup log);
harness seed scratch `tmp/phase-status22/` and
`tmp/phase-hangsynth20/` absent. Deliverables only: fixed scripts
(`scripts/test-status22.py`, `scripts/test-hangsynth20.py`),
`SHAFIX48-AUDIT.md`, `logs/phase-shafix48-*.log`.
