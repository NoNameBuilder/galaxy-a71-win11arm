# GUIDE5 audit — BISECT-PROTOCOL.md surgical update (lane GUIDE5)

Host-only docs edit. No device ops, no git ops. Only project file
edited: `BISECT-PROTOCOL.md`. Scratch only `tmp/phase-guide5/`
(deleted at end, verified absent). Sources read: `BISECT-PROTOCOL.md`,
`READBACK-AUDIT.md`, `acpi/ROWSTRIAGE-AUDIT.md`,
`acpi/R01TRACE-AUDIT.md`, `SECLOG-AUDIT.md` (sibling present, used),
`FLASHREADY-AUDIT.md`, `scripts/test-bisectproto.py` (existing harness).

## Edit mapping (task item -> change)

| # | Location | Change |
|---|---|---|
| 1 | Stage 1 step 4 | Optional PIT capture promoted to mandatory same-session step BEFORE flash: `heimdall print-pit > tmp/phase-flash-pit.txt` (exact token from `READBACK-AUDIT.md` §4), record the BOOT partition size line for the report. `heimdall detect` gate and flash command unchanged. |
| 2 | New `### Readback note` under Safety | 2-sentence pointer only: heimdall cannot read BOOT content (full action list quoted, no partition-content read); corruption check = prefix-compare alternative per `READBACK-AUDIT.md` §2 rank 1 (`fastboot fetch` UNPROVEN) / §3. Audit not duplicated. |
| 3 | Stage 3 decision table | (B) suspect cell replaced with ROWSTRIAGE outcome-B order (R08+R09+R11 joint #1, R12 #2, R14 #3, R17+R16 #4, exonerated list) + pointers (`acpi/ROWSTRIAGE-AUDIT.md`, `acpi/R0911TRACE-AUDIT.md`); new (A) suspect-order row with outcome-A order (1 R01-first, 2 outside the patch stack, 3 R05+R07+R06 FV-placement, 4 R02/R03/R04 exonerated) + pointers (`acpi/ROWSTRIAGE-AUDIT.md`, `acpi/R01TRACE-AUDIT.md`); (D) row suspect now points back to the outcome-B order. |
| 4 | Photo rule, line-meanings list | Warning added: GCD DEBUG lines visible because SecLog override dropped (R01 -> FrameBufferSerialPortLib, FB routing; `acpi/R01TRACE-AUDIT.md`); if a future build restores the SecLog serial log, lines vanish ≠ not reached (`SECLOG-AUDIT.md`). |

## Existing harness — token conflict check

`python3 scripts/test-bisectproto.py` run pre-edit and post-edit:
**identical output, 51 PASS / 1 FAIL, rc1 both times**
(`logs/phase-guide5-existing-pre.log`,
`logs/phase-guide5-existing-post.log`). The single FAIL is
pre-existing and unrelated to GUIDE5 edits: source token
`ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded`
expected in `acpi/ASSERTSCAN-AUDIT.md`, which now carries the
`:2518` binary numbering. No GUIDE5 edit introduced a new failure
and no doc token required by that harness was removed (detect/flash
commands, outcome classes, candidate assert texts intact) — so no
edit was stopped on token-conflict grounds. Fixing that harness/
audit token is outside GUIDE5 scope (only `BISECT-PROTOCOL.md`
editable in this lane).

## New harness

`scripts/test-guide5.py` (stdlib only): print-pit cmd + BOOT-size
token, print-pit-before-flash ordering inside Stage 1, readback-
impossible line + action list + prefix-compare pointer,
R01-first / outside-stack / R08+R09+R11 / R12 / R14 tokens in
Stage 3, SecLog photo-warning tokens, unchanged detect/flash cmds,
cross-source tokens in READBACK/ROWSTRIAGE/R01TRACE/SECLOG audits.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-guide5.py` | PASS rc0, 28/28 | `logs/phase-guide5-test.log` |
| `python3 scripts/test-guide5.py --seed` | FAIL rc1 as required (print-pit token stripped in `tmp/phase-guide5/` copy; production untouched asserted) | `logs/phase-guide5-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-guide5-test-postclean.log` |

Existing harness post-cleanup rerun: same 51/1 pre-existing result
(`logs/phase-guide5-existing-postclean.log`).

## Cleanup

`tmp/phase-guide5/` removed after all runs, verified absent
(`logs/phase-guide5-cleanup.log`); harnesses re-run post-cleanup.
Deliverables: edited `BISECT-PROTOCOL.md`, this audit,
`scripts/test-guide5.py`, `logs/phase-guide5-*.log`. No device ops.
