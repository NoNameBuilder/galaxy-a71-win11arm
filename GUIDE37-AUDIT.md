# GUIDE37 audit — FD12BUILD PASS tokens folded into living docs

Lane GUIDE37. **NO EMULATION/QEMU, NO builds, NO flashing.** Python harness
only (`nice -n 10`, ≤60 s each). Scratch only `tmp/phase-guide37/` (removed,
verified absent). Logs: `logs/phase-guide37-*.log`. Harness:
`scripts/test-guide37.py`.
Sources: `FD12BUILD-AUDIT.md` (img `out/Mu-a71-boot12-fd12.img` 1564672 B
sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`;
FD 3145728 B sha256
`853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`;
desc 89; DXE Heap `0x9A917000+0x012E9000`; OVERSIZE vs 1533952 B;
embedded byte-equal), `GUIDE36-AUDIT.md` (r09rev fold-in forms O/B/T/P —
mirrored), `FD12SPEC4-AUDIT.md` (pack name + flash-gate branch wording:
explicit go-ahead + pit-parse BOOT size ≥ img).

Edited (only): `TEST-GUIDE.md`, `BISECT-PROTOCOL.md`, `OUTCOME-AUDIT.md`.
No other wording changes; flash-gated PIT-size wording preserved verbatim
in the new R27 gate cell.

## 1. Pre-edit ANCHOR lines (verbatim, count=1 each)

`tmp/phase-guide37/precheck.py` (scratch, deleted at cleanup) required each
anchor below in its living doc before editing:
`logs/phase-guide37-precheck.log` — PASS, `RESULT fails=0`, rc0.
DRIFT-SKIP: none — every anchor matched verbatim, no improvisation.

ANCHOR TEST-GUIDE r09rev row:
| `out/Mu-a71-boot-r09rev.img` | 1564672 B ⚠ oversize | `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` | r09rev `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` (embedded only) | B1-split R09-only gated-on-B1-photo-sequence (R08→R11→R09) (V-R09only, NOT a fix); R09FD4 PASS, 87 desc, Heap 2/1, WLAN present; flash-gated-on-B1-photo-sequence only |

ANCHOR BISECT 2-B1c row:
| 2-B1c — r09rev B1-split R09-only (only on B1 photo sequence after r11rev split; **asset only, not a fix**; R09FD4 PASS — present, 87 desc, Heap 2/1, WLAN present; flash gated on B1 photo sequence only, flash-gated-on-B1-photo-sequence (R08→R11→R09), sequence-gated after r11rev, not immediate next flash) | `out/Mu-a71-boot-r09rev.img` | 1564672 B | `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` |

ANCHOR OUTCOME DECISION token: `DECISION-ROWS: 26`

ANCHOR OUTCOME R26 row:
| R26 | `out/Mu-a71-boot-r11rev.img` (only after B1-outcome via R22, and R11-split in B1 sequence; sequence-gated, not immediate next flash) | first: SEC banner · last: post-DxeCore text, not a Length ASSERT (R11-split FAIL pattern) · ASSERT Length: no · `MemoryBaseAddress=`: yes verbatim · `Exception at`: no · frozen: yes (V-R11only fails DxeCore, no pass) | (B1-split R09-only) | `out/Mu-a71-boot-r09rev.img` — present, 1564672 B, sha256 `10cd638f…99dd0d`; flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09; SPLITSPEC §4 quoted diagnostic order, distinct from flash sequence: "revert R08 first" (only PRE-DxeCore-RED row of R08/R09/R11), a V-R08only FAIL "moves to V-R09only, then V-R11only") | ⚠ oversize-flag `out/Mu-a71-boot-r09rev.img` 1564672 B (>1533952 B, fit NOT claimed); size-gate: img size must be ≤ BOOT size else STOP (pit-parse) | Next photo (only after that img is flashed on B1-sequence): whole screen at freeze/UI, last-first, `MemoryBaseAddress=` yes/no verbatim §2 fields. |

Post-edit `logs/phase-guide37-postcheck.log`: TEST-GUIDE fd12 row count=1,
BISECT `3-FD12` count=1, OUTCOME `| R27 |` count=1, R26 kept,
`DECISION-ROWS: 27`, PIT wording kept — `RESULT fails=0`, rc0.
Final lines vs pre-edit snapshot (precheck log): TEST-GUIDE 651→652
(`TEST-GUIDE.md:645` row), BISECT 542→543 (`BISECT-PROTOCOL.md:26` row),
OUTCOME 187→188 (`OUTCOME-AUDIT.md:107` R27 row, `:42` token 26→27).

## 2. Rows added (mirror r09rev forms)

| Item | File | Result |
|---|---|---|
| T | TEST-GUIDE.md:645 | APPLIED — asset row after r09rev: `Mu-a71-boot12-fd12.img`, 1564672 B ⚠ oversize, full `5b82dc20…` img sha, fd12 `853c87ce…` (embedded only), 89 desc, DXE Heap `0x9A917000+0x012E9000`, embedded byte-equal, oversize vs 1533952 B + pit-parse gate note |
| B | BISECT-PROTOCOL.md:26 | APPLIED — artifact row `3-FD12` after 2-B1c (2-B1c form): canonical FD12 asset, Stage 3 late flash candidate, FD12BUILD PASS, 89 desc, heap token, embedded byte-equal, explicit go-ahead + pit-parse BOOT ≥ img, not immediate next flash |
| O | OUTCOME-AUDIT.md:107 R27 | APPLIED — appended after R26 (R22/R25/R26 form): boot12-fd12 present `5b82dc20…ae5db15`, device-gated Stage 3 late candidate; outcome branches words-only (pass / same-ASSERT / different→(C)), NO-FLASH next asset; PIT oversize gate wording preserved verbatim; `DECISION-ROWS: 26→27` at :42 (numbering maintenance only) |

853c87ce placement: TEST-GUIDE FD column (BISECT row carries img sha only,
per 2-B1c form). Skipped with reason: none. DRIFT-SKIP: none.

## 3. Old harnesses re-run post-edit (rc verbatim)

Run post-edit with `timeout 60 nice -n 10 python3 scripts/<h>.py`;
full logs `logs/phase-guide37-rerun-<h>.log` (each ends `RC=<rc>`).
None of these scripts edited this lane.

| Harness | rc | RESULT (verbatim tail) |
|---|---|---|
| test-outcome | 0 | RESULT PASS |
| test-outcome3 | 1 | RESULT FAIL: 2 checks failed (`DECISION-ROWS: 26` token + `==26` count — by design, superseded by R27 / DECISION-ROWS 27; `test-guide37.py` owns the 27 token) |
| test-guide22 | 0 | RESULT passes=38 fails=0 |
| test-guide23 | 0 | RESULT passes=47 fails=0 |
| test-guide36 | 1 | RESULT passes=27 fails=1 (`outcome-o1-decision26` — same by-design 26-token flip as test-outcome3) |
| test-r09fd4 | 0 | RESULT PASS |

test-guide22/test-guide23 rc0 at this snapshot: no SHAFIX40 race observed
(their r09rev present-row checks unaffected — fd12 rows sit after r09rev
rows, r09rev-immediately-after-r11rev preserved). Classified, not edited.

## 4. New harness

`scripts/test-guide37.py` (stdlib only): `5b82dc20` prefix + full img sha in
TEST-GUIDE fd12 row; `853c87ce` prefix in BISECT-or-TESTGUIDE (placed in
TEST-GUIDE, checked both ways); R27 token (`| R27 |`, boot12-fd12,
`5b82dc20…ae5db15`, device-gated, words-only branches, PIT gate verbatim,
DECISION-ROWS 27 == 27 R-rows) in OUTCOME; BISECT `3-FD12` row tokens;
audit tokens (full shas, R27, 3-FD12, ANCHOR, DRIFT-SKIP).
Seed `--seed`: flips `5b82dc20` → `5b82dc21` in tmp copies of the 3 docs
under `tmp/phase-guide37/` only, seeded verify must FAIL rc1, production
untouched, seed scratch self-cleans.
Results: normal PASS rc0, 24 pass / 0 fail (`logs/phase-guide37-harness.log`);
seed FAIL as required rc1, 20 pass / 4 fail,
`SEED-RESULT fails=4 scratch_absent=True` (`logs/phase-guide37-seed.log`).

## 5. Cleanup

`tmp/phase-guide37/` (precheck script, seed copies) removed; absence
verified in `logs/phase-guide37-cleanup.log`. Post-cleanup harness re-runs
logged (see §4 logs named `phase-guide37-harness*postclean*`).

Deliverables only: edited `TEST-GUIDE.md`, `BISECT-PROTOCOL.md`,
`OUTCOME-AUDIT.md`, this audit, `scripts/test-guide37.py`,
`logs/phase-guide37-*.log`.
