# GUIDE39-AUDIT — WEBPIT2 factor-conflict arithmetic folded into TEST-GUIDE.md

Lane GUIDE39. Static fold only: NO emulation/QEMU, NO builds, NO
heimdall execution. Python harness only (`nice -n 10`, ≤60 s).
Only edited doc: `TEST-GUIDE.md`.

## Anchor (exact-match python insert, `logs/phase-guide39-insert.log`)

Before (`TEST-GUIDE.md:522-526`, GUIDE38 gate-table lines):

> BOOT_bytes = parsed_int × F (F = stated unit→bytes factor; parser does no multiplication/conversion).
> Decision: `BOOT_bytes` unknown → STOP all — do not flash.
> `BOOT_bytes < 1564672` → STOP oversize class (`PIT-BOOT-OVERSIZE`) for 1564672 B images; smaller candidates GO* only iff `BOOT_bytes ≥ <img size>` (bisect 1517568 B, smallest Stage-1 candidate; pristine 1488896 B class-A only; boot10 1533952 B proven-fit class).
> `BOOT_bytes ≥ 1564672` → size-GO only (GO*).
> GO* alone never unlocks a branch; branch/photo gate still required — one flash, then stop and report.

After (anchor + 4 inserted lines at `TEST-GUIDE.md:527-530`):

```text
Web PIT (WEBPIT1/WEBPIT2): exact-device SM-A715F BOOT `16384` blocks (wrong-device SM-A716 excluded).
`FACTOR-CONFLICT` (no pick): 16384×512=8388608 B vs 16384×4096=67108864 B — 512 B Samsung S-LK pit_format.h vs 4096 B DeviceType8 samloader-rs; heimdall/samsung docs state no factor.
All listed thresholds (1488896/1517568/1533952/1542144/1564672) size-GO under BOTH factors — size-GO only, not flash-GO.
Flash gate STOP pending same-session device print-pit: `heimdall print-pit > tmp/phase-flash-pit.txt` + pit-parse rc0 + stated F; web PIT is not a device dump.
```

Source: `WEBPIT2-AUDIT.md` (FACTOR-CONFLICT 512 B Samsung S-LK
`pit_format.h` vs 4096 B DeviceType8 samloader-rs; heimdall/samsung
docs no factor, NO pick; 16384×512=8388608 B, 16384×4096=67108864 B;
all thresholds 1488896/1517568/1533952/1542144/1564672 size-GO under
BOTH; flash gate STOP pending same-session device print-pit),
`WEBPIT1-AUDIT.md` (exact SM-A715F BOOT 16384 blocks, wrong-device
SM-A716 excluded), `PITGATE1-AUDIT.md` (GO/STOP spec).
No new thresholds: only the already-listed threshold values restated.
Lines added: 4 (≤6 cap). `git diff -- TEST-GUIDE.md`: 4 insertions.

## Harness results (post-edit, verbatim rc)

- `scripts/test-guide38.py` → rc0 PASS, 18 checks
  (`logs/phase-guide39-guide38.log`).
- `scripts/test-pitgate1.py` → rc0 PASS, 22 checks
  (`logs/phase-guide39-pitgate1.log`).
- `scripts/test-webpit2.py` → rc0 PASS, 25 checks
  (`logs/phase-guide39-webpit2.log`).
- `scripts/test-safety1.py` → **rc1 FAIL (stale census, expected)**:
  `total=205` vs expected 202, TEST-GUIDE.md 87 vs 84 token lines,
  7 failures / 43 checks (`logs/phase-guide39-safety1.log`).
  NOT edited here — SHAFIX follow-up needed to refresh census
  (205 / TEST-GUIDE 87).
- `scripts/test-guide39.py` (new) → rc0 PASS, 16 checks
  (`logs/phase-guide39-harness.log`): tokens 8388608, 67108864,
  16384, SM-A715F, FACTOR-CONFLICT, both-factor products,
  `size-GO under BOTH factors`, flash-STOP print-pit token,
  order anchor(526) < web-pit(527) < flash-stop(530).
- `scripts/test-guide39.py --seed` → rc1 FAIL expected
  (`logs/phase-guide39-seed.log`): tmp copy flips
  `16384×512=8388608` → `16384×512=8388609`, 2 token failures,
  production doc untouched.
- Post-cleanup reruns: `logs/phase-guide39-harness-postclean.log`
  (rc0), `logs/phase-guide39-seed-postclean.log` (rc1 expected).

## Cleanup

Scratch only `tmp/phase-guide39/`, self-cleaned by harness every
exit; verified absent in `logs/phase-guide39-cleanup.log`.
Deliverables only: `TEST-GUIDE.md` (edited), this audit,
`scripts/test-guide39.py`, `logs/phase-guide39-*.log`.
