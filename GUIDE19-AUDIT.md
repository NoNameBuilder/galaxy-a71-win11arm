# GUIDE19-AUDIT — TEST-GUIDE print-pit/parser step vs protocol Stage 1 + upstream format

## Verdict: no mismatch, TEST-GUIDE.md NOT edited (report-only absence)

TEST-GUIDE states no print-pit output shape/order at all. Per task rule,
absence of format detail is NOT a mismatch (user need not parse output
by eye — host runs parser). No line in TEST-GUIDE contradicts GUIDE18:
`--- Entry #N ---` boundary, `Partition Block Count:` before
`Partition Name:`, entry-aware parser, BOOT 32768 synthetic example.
Caps honoured: no emulation/QEMU, no builds, no heimdall device
commands, no git ops. Scratch only `tmp/phase-guide19/` (seed copy,
self-cleaned, verified absent — `logs/phase-guide19-cleanup.log`).

## 1. Claim table — TEST-GUIDE pit-step vs protocol/GUIDE18/upstream

Sources read: `TEST-GUIDE.md` (§2 PIT capture L492-507, artifacts
footnote/gate L630-634; grep `print-pit|pit-parse|BOOT|32768`),
`BISECT-PROTOCOL.md` Stage 1 step 4 (L185-210, GUIDE18 note),
`PITPARSE3-AUDIT.md` (F1-F5, 5/5 PASS upstream-template),
`PHONE-READY.md` L29-37, `GUIDE18-AUDIT.md`.

| # | TEST-GUIDE claim (verbatim) | Protocol / GUIDE18 / upstream | Verdict |
|---|---|---|---|
| 1 | L503-504: `heimdall detect` / `heimdall print-pit > tmp/phase-flash-pit.txt` | Protocol L190: `` `heimdall print-pit > tmp/phase-flash-pit.txt` ``; PHONE-READY L29 identical | MATCH verbatim |
| 2 | L497-500: "Run the detect first and **stop if it does not detect the phone** — only continue on a positive detect" | Protocol L186-187: "Continue only on a positive detect — stop if it does not detect the phone (GUIDE2 §2 detect-first rule)" | MATCH (same rule, reworded) |
| 3 | L507: "Send that file back. It is read-only: it changes nothing on the phone." | Protocol L188-192: "capture the read-only PIT dump" / "it changes nothing on the phone. Send that file back with the report." | MATCH |
| 4 | L630-632: "BOOT partition size UNKNOWN (no real print-pit sample), margin uncomputable — fit not claimed. Same-session print-pit at flash time decides." | Protocol L187-190 same-session capture before flash; no device BOOT value claimed anywhere (32768 is PITWEB synthetic only, PITPARSE3 F1-F5 invented counts) | MATCH — no device value asserted, no shape claim |
| 5 | L634: "Gate: image size must be ≤ BOOT size else STOP — do not flash (`BISECT-PROTOCOL.md` Stage 1 pit-parse compare)." | Protocol L210: "img size must be ≤ BOOT size else STOP — do not flash."; PHONE-READY L37 same | MATCH (only noun image/img differs; operator, ≤, STOP, do-not-flash identical) |
| 6 | Parser command: TEST-GUIDE has **no** `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` line; only reference token `pit-parse` in L634 above | Protocol L196 / PHONE-READY L30: `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` | ABSENCE — report-only per task rule 2, NOT mismatch. User sends dump back / host parses; TEST-GUIDE gives no parser expectation to be stale |
| 7 | Output shape/order: TEST-GUIDE grep for `Partition Block Count\|Partition Name\|Entry #\|raw_token\|entry-aware\|32768\|pit-parse.py` = **0 matches** | Protocol L199-200 (GUIDE18): "each entry starts `--- Entry #N ---` boundary, `Partition Block Count:` before `Partition Name:`; BOOT one entry among many. Parser now entry-aware (fixed per PITWEB). Example only — PITWEB synthetic, not device value: `BOOT raw_token=32768 parsed_int=32768`." PITPARSE3 F1-F5 all Block-Count-before-Name, 5/5 PASS incl. BOOT 32768/mid/first/last/CRLF/no-BOOT rc2 | ABSENCE — no Name-before-Count or single-entry claim exists to contradict; NOT mismatch, no edit |

No TEST-GUIDE line states (or implies) Name-before-Count, a
single-entry assumption, or any pre-fix parser expectation. Mismatch
condition (task 2) never fires, so `TEST-GUIDE.md` is not edited and
not re-delivered. Adding the GUIDE18 format note to TEST-GUIDE would
be YAGNI: the guide's step is capture-and-send, parsing is host-side
per protocol/PHONE-READY.

## 2. Harnesses (`nice -n 10`, timeout 60, post-check state = unedited TEST-GUIDE)

| Run | Result | Log |
|---|---|---|
| `scripts/test-guide12.py` | PASS rc0, 64/64 | `logs/phase-guide19-test-guide12.log` |
| `scripts/test-guide13.py` | PASS rc0, 15/15 | `logs/phase-guide19-test-guide13.log` |
| `scripts/test-guide14.py` | PASS rc0, 15/15 | `logs/phase-guide19-test-guide14.log` |
| `scripts/test-guide16.py` | PASS rc0, 5/5 | `logs/phase-guide19-test-guide16.log` |
| `scripts/test-pitparse.py` | PASS rc0, 37 checks, 0 failures | `logs/phase-guide19-test-pitparse.log` |
| `scripts/test-guide19.py` (new) | PASS rc0, 14/14 — TEST-GUIDE tokens: print-pit command, `pit-parse` ref, `≤ BOOT size else STOP — do not flash` gate, BOOT-size-UNKNOWN; sources: protocol parser cmd, Block-Count-before-Name order, `--- Entry #N ---`, entry-aware, PHONE-READY cmds, PITPARSE3 5/5 | `logs/phase-guide19-harness.log` |
| `scripts/test-guide19.py --seed` | FAIL rc1 expected, 13/14 — gate token flipped (`≤...STOP` → `>...GO`) in `tmp/phase-guide19/` copy only, production TEST-GUIDE untouched, copy self-removed | `logs/phase-guide19-seed.log` |

New harness `scripts/test-guide19.py` (stdlib only) asserts only
tokens actually present in TEST-GUIDE plus source tokens in
protocol/PHONE-READY/PITPARSE3 — it does not require the full parser
command or GUIDE18 shape wording in TEST-GUIDE (absence ≠ mismatch).

## 3. Deliverables / cleanup

- Deliverables only: `GUIDE19-AUDIT.md` (this),
  `scripts/test-guide19.py`, `logs/phase-guide19-*.log`.
  `TEST-GUIDE.md` NOT edited (no proven mismatch) — not re-delivered.
- Scratch `tmp/phase-guide19/` absent after seed run and at end
  (`logs/phase-guide19-cleanup.log`: `SCRATCH_ABSENT_OK`).
