# GUIDE10 audit — BISECT-PROTOCOL.md Stage 1 pit-parse wiring

Lane GUIDE10. Host-only docs edit: only `BISECT-PROTOCOL.md` edited,
plus this audit, `scripts/test-guide10.py`, `logs/phase-guide10-*.log`.
No device ops, no git ops. Scratch only `tmp/phase-guide10/` (seed
copy, self-removed; absent at end, verified below).

Inputs (snapshot-or-absent, stated each):

| Input | State |
|---|---|
| `PITPARSE-AUDIT.md` | PRESENT — exact `Name: BOOT` token rule (BOOT_0/BOOTLOADER excluded), `BOOT-SIZE-NOT-FOUND` exit 2, tolerant line-scan, real print-pit format UNKNOWN |
| `scripts/pit-parse.py` | PRESENT — usage `pit-parse.py <print-pit.txt>` (one txt path arg, verbatim); absent/unreadable → `BOOT-SIZE-NOT-FOUND` exit 2; does not decide bytes-vs-sectors, prints raw token + parsed int + verbatim line |
| `BISECT-PROTOCOL.md` Stage 1 | PRESENT pre-edit — step 4 captured `heimdall print-pit > tmp/phase-flash-pit.txt` and recorded BOOT size line; no `pit-parse.py` cmd, no `img size must be ≤ BOOT size else STOP` gate (grep: absent) |
| Artifacts table (same doc) | PRESENT — bisect 1517568 B, pristine 1488896 B, seclog 1542144 B, boot11/memmaprev 1564672 B (values reused in compare step, not re-derived) |

## Edit mapping (BISECT-PROTOCOL.md only, Stage 1 step 4 only)

| Brief edit | Protocol location | Content |
|---|---|---|
| 1. Parse step after print-pit capture | Stage 1 step 4, after capture sentence | Code block `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` (exact cmd per `pit-parse.py` one-arg usage); record parser output line (`BOOT raw_token=... parsed_int=...` on success). If `BOOT-SIZE-NOT-FOUND` (exit 2): fallback = record raw `tmp/phase-flash-pit.txt` + eyeball BOOT size line (parser format-tolerant, real format UNKNOWN — no abort) |
| 2. Compare BOOT size vs chosen img size | Stage 1 step 4, end of same paragraph | Record chosen img size from Artifacts table (Stage 1 bisect 1517568 B; pristine 1488896 B, seclog 1542144 B, boot11/memmaprev 1564672 B) against BOOT size from parse/eyeballed fallback; gate line added (was absent): `img size must be ≤ BOOT size else STOP` — do not flash |
| 3. No other sections | — | No other sections touched |

## Harness

`scripts/test-guide10.py` (stdlib): doc tokens (exact
`python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` cmd,
print-pit capture cmd, record-output-line, `BOOT-SIZE-NOT-FOUND`,
exit 2, fallback record-raw + eyeball + format-tolerant/UNKNOWN/
no-abort wording, chosen-img sizes 1517568/1488896/1542144/1564672,
`img size must be ≤ BOOT size else STOP` gate), source tokens vs
`PITPARSE-AUDIT.md` + `scripts/pit-parse.py` usage. Seed strips the
exact parse cmd → STRIPPED in a `tmp/phase-guide10/` copy → FAIL rc1
expected, production untouched, seed copy removed (scratch
self-cleaned).

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-bisectproto.py` (existing) | PASS rc0, 52/52 | `logs/phase-guide10-old-bisect.log` |
| `python3 scripts/test-guide9.py` (existing) | PASS rc0, 69/69 | `logs/phase-guide10-old-guide9.log` |
| `python3 scripts/test-guide10.py` | PASS rc0, 23/23 | `logs/phase-guide10-harness.log` |
| `python3 scripts/test-guide10.py --seed` | FAIL rc1 as required (1 fail: exact-cmd token) | `logs/phase-guide10-seed.log` |
| post-cleanup `python3 scripts/test-guide10.py` | PASS rc0, 23/23 | `logs/phase-guide10-harness-postclean.log` |

## Cleanup

Scratch only `tmp/phase-guide10/`; seed copy removed by harness
self-clean, directory absent verified (`logs/phase-guide10-cleanup.log`),
harness re-run PASS post-cleanup. No other paths written besides
`BISECT-PROTOCOL.md`, this audit, `scripts/test-guide10.py`, and
`logs/phase-guide10-*.log`.
