# GUIDE38-AUDIT — PITGATE1 GO/STOP decision table folded into TEST-GUIDE.md

Lane GUIDE38. Static fold only: NO emulation/QEMU, NO builds, NO
heimdall execution. Python harness only (`nice -n 10`, ≤60 s).
Only edited doc: `TEST-GUIDE.md`. `BISECT-PROTOCOL.md` unchanged.

## Anchor (exact-match python insert, `logs/phase-guide38-insert.log`)

Before (`TEST-GUIDE.md:520-521`, FLASHDRY G3 + gate; G1 :491, G2 :513):

> Record BOOT size with its unit exactly as printed in the raw
> `tmp/phase-flash-pit.txt` BOOT entry; state the conversion used to
> bytes (if any) next to `parsed_int` before the ≤ compare. If unit
> is unclear, eyeball the raw BOOT size line and record both numbers;
> do not flash on an unstated conversion.
> Gate: image size must be ≤ BOOT size else STOP — do not flash.

After (anchor + 5 inserted lines at `TEST-GUIDE.md:522-526`):

```text
BOOT_bytes = parsed_int × F (F = stated unit→bytes factor; parser does no multiplication/conversion).
Decision: `BOOT_bytes` unknown → STOP all — do not flash.
`BOOT_bytes < 1564672` → STOP oversize class (`PIT-BOOT-OVERSIZE`) for 1564672 B images; smaller candidates GO* only iff `BOOT_bytes ≥ <img size>` (bisect 1517568 B, smallest Stage-1 candidate; pristine 1488896 B class-A only; boot10 1533952 B proven-fit class).
`BOOT_bytes ≥ 1564672` → size-GO only (GO*).
GO* alone never unlocks a branch; branch/photo gate still required — one flash, then stop and report.
```

Source: `PITGATE1-AUDIT.md` §1.1 (parser `parsed_int`, no
multiplication/conversion; `BOOT_bytes = parsed_int × F`,
unit-sourced) + §2 decision table (unknown→STOP all;
`< 1564672`→STOP oversize class; `≥ 1564672`→size-GO only).
No new size literals beyond audit tokens 1517568, 1488896,
1533952, 1564672. Lines added: 5 (≤8 cap).

## Duplication check (BISECT-PROTOCOL Stage-1)

`BISECT-PROTOCOL.md:197,200,206,216` carry the same G2/G3/gate
lines as TEST-GUIDE, but grep finds no `BOOT_bytes`, `STOP all`,
`PIT-BOOT-OVERSIZE`, `size-GO`, or `GO*` there — the decision
table is new. Per lane instruction: TEST-GUIDE copy only,
protocol unchanged (verified by `scripts/test-guide38.py`
protocol-token check + `git diff` showing only TEST-GUIDE.md).

## Harness results (post-edit, verbatim rc)

- `scripts/test-safety1.py` → **rc1 FAIL (stale census, expected)**:
  `total=202` vs 200, TEST-GUIDE.md 84 vs 82 token lines
  (2 inserted lines contain `flash`), 7 failures / 43 checks.
  `logs/phase-guide38-safety1.log`. NOT edited here — SHAFIX
  follow-up needed to refresh SHAFIX43 census (202 / TEST-GUIDE 84).
- `scripts/test-guide29.py` → rc0 PASS, 17/0
  (`logs/phase-guide38-guide29.log`; G1<G2<G3 order and flash
  census ==5 unchanged).
- `scripts/test-pitgate1.py` → rc0 PASS, 22 checks
  (`logs/phase-guide38-pitgate1.log`).
- `scripts/test-guide38.py` (new) → rc0 PASS, 18 checks
  (`logs/phase-guide38-harness.log`): tokens 1564672, STOP all,
  `BOOT_bytes = parsed_int × F`, band lines, order G3(520) <
  gate(521) < decision(522), protocol copy absent.
- `scripts/test-guide38.py --seed` → rc1 FAIL expected
  (`logs/phase-guide38-seed.log`): tmp copy flips
  `` `BOOT_bytes < 1564672` `` → `< 1564673`, 1 token failure,
  production doc untouched.

## Cleanup

Scratch only `tmp/phase-guide38/`, self-cleaned by harness every
exit; verified absent in `logs/phase-guide38-cleanup.log`.
Deliverables only: `TEST-GUIDE.md` (edited), this audit,
`scripts/test-guide38.py`, `logs/phase-guide38-*.log`.
