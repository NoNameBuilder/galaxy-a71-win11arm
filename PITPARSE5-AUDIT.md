# PITPARSE5-AUDIT — pit-parse.py exit-contract vs real junk + junk inputs (host-only)

## Verdict: 4/4 PASS — no bug, parser NOT edited

Current `scripts/pit-parse.py` (sha256
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
unchanged from PITPARSE3 post-fix / PITPARSE4) honored the exit-2
`BOOT-SIZE-NOT-FOUND` contract on the real failed-capture log and on
all three synthetic junk fixtures, so no proven contract violation
and no edit. Old harnesses not rerun: rerun is conditional on a
proven-fix edit, which never fired.

Contract sources: parser docstring (absent/unreadable →
`BOOT-SIZE-NOT-FOUND`, exit 2; exit 0 only when found),
`PITPARSE3-AUDIT.md` F5 (no BOOT → rc2), and `BISECT-PROTOCOL.md`
Stage-1 gate: `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`;
on `BOOT-SIZE-NOT-FOUND` (exit 2) fallback = record raw file and
eyeball BOOT size, no abort; img size must be ≤ BOOT size else STOP.

## 1. Runs — expected vs actual (verbatim rc/stdout)

Harness runs parser via `nice -n 10` subprocess
(`logs/phase-pitparse5-harness.log`, rc0, 26 checks, 0 failures):

| Run | Input | Expected | Actual |
|---|---|---|---|
| 1 real junk | `tmp/phase-flash-pit.txt` present: census only, no content dump — 389 B, 14 lines, ≤1 MB | rc2 `BOOT-SIZE-NOT-FOUND` | rc2, stdout+stderr `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, no traceback — PASS |
| 2 empty | tmp empty fixture | rc2 `BOOT-SIZE-NOT-FOUND` | rc2, stdout+stderr `BOOT-SIZE-NOT-FOUND`, no `parsed_int` — PASS |
| 3 truncated | `--- Entry #0 ---` + `Partition Name: BOOT`, no Block Count line, EOF | rc2, no invented size | rc2, stdout+stderr `BOOT-SIZE-NOT-FOUND`, no `parsed_int` — PASS |
| 4 leak | Entry #0 `Partition Name: BOOT` (no count), then `--- Entry #1 ---`, `Partition Block Count: 32768`, `Partition Name: MODEM` | rc2, NOT 32768-from-next-entry | rc2, `BOOT-SIZE-NOT-FOUND`, `32768` absent from stdout, no `parsed_int` — PASS |

Run 1 consequence per Stage-1 gate: this file yields no BOOT size,
so the ≤BOOT comparison cannot pass from parser output; operator
falls back to eyeballing the raw file per protocol (no abort). The
parser itself neither invented a size nor aborted.

## 2. Bug? No — parser unchanged

No run violated the contract: missing count (run 3) produced no
`parsed_int`, and the next entry's count (run 4) did not leak across
the `--- Entry #N ---` boundary (`ENTRY_RE` in forward/backward
scan). `scripts/pit-parse.py` sha256 before/after =
`d3ed18c8…271b572` above; harness asserts parser hash untouched
within every run.

## 3. Harness

- New: `scripts/test-pitparse5.py` (stdlib, subprocess `nice -n 10`
  per run; fixtures generated in `tmp/phase-pitparse5/fixtures/`,
  self-cleans every exit). Default PASS rc0, 26 checks
  (`logs/phase-pitparse5-harness.log`), plus post-cleanup rerun
  PASS rc0 (`logs/phase-pitparse5-harness-postclean.log`).
- Seed: `--seed` mutates fixture 3 to valid (adds in-entry
  `Partition Block Count: 32768` before `Partition Name: BOOT`) →
  parser rc0 `BOOT raw_token=32768 parsed_int=32768` → harness
  rc2 expectation FAIL → harness rc1 expected
  (`logs/phase-pitparse5-seed.log`,
  `logs/phase-pitparse5-seed-postclean.log`).
- Old: `scripts/test-pitparse.py` / `scripts/test-pitparse3.py` /
  `scripts/test-pitparse4.py` / `scripts/test-pitweb.py` not rerun
  (parser unedited; rerun conditional on a proven-fix edit, which
  did not occur).

## 4. Deliverables / cleanup

- Deliverables: this audit (`PITPARSE5-AUDIT.md`),
  `scripts/test-pitparse5.py`, `logs/phase-pitparse5-*.log`.
  `scripts/pit-parse.py` NOT edited (no proven bug) — not
  re-delivered.
- Scratch `tmp/phase-pitparse5/` deleted by harness, verified
  absent before post-clean reruns and at end
  (`logs/phase-pitparse5-cleanup.log`: exists=NO, parser sha
  unchanged, real-junk census 389 B / 14 lines). No
  emulation/QEMU, no builds, no heimdall execution (real file read
  only as parser input; content not dumped), no git ops.
