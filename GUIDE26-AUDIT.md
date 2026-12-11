# GUIDE26 audit — ≤BOOT-size gate lines before flash commands in TEST-GUIDE

Lane GUIDE26. **NO EMULATION/QEMU, NO builds, NO heimdall execution.**
Python harness only (`nice -n 10`, ≤60s runs). Scratch only
`tmp/phase-guide26/` (seed copy, self-cleaned; removed, verified
absent). No git ops. Only edited file: `TEST-GUIDE.md`.
Logs: `logs/phase-guide26-*.log`. Harness: `scripts/test-guide26.py`.

Sources read: `SAFETY1-AUDIT.md` (11 ambiguity blocks A-1..A-11 /
18 lines, wording proposals quoted below), `TEST-GUIDE.md` current
(639 lines pre-edit; GUIDE23 r09rev row at pre-edit line 632 sits
*after* every flash line, so SAFETY1 flash refs had not drifted —
re-censused independently, `logs/phase-guide26-census.log`),
`GUIDE23-AUDIT.md` (row at line 632, drift source checked).

## Census + edits (TEST-GUIDE.md only)

Pre-edit `heimdall flash --BOOT` census: **5 lines**, none with a
`≤ BOOT` gate within ±3 lines (`logs/phase-guide26-census.log`):
436 (boot10, negated), 437 (boot11, negated), 462 (bisect, A-1),
470 (pristine, A-2), 478 (boot12, A-3). Existing gates at 509/639
were >±3 from every flash line. **4 gate lines inserted** covering
all 5 flash lines; post-edit total 643 lines
(`logs/phase-guide26-postcensus.log`).

Gate wording: normalized short form of the SAFETY1 proposals
(A-1/A-2/A-3, per-image size + same-session print-pit/pit-parse)
using the GUIDE20 gate token `≤ BOOT size else STOP — do not flash`.

### 1. Negated boot10/boot11 lines (pre 436/437 → post 437/438)

SAFETY1 classed these SAFE-CONSISTENT (negated "Do not run"), not
in A-1..A-11; gated anyway under this lane's every-flash-line rule.
Gate sits directly above the "Do not run" sentence (post L435,
distance 2 to L437, 3 to L438); the prohibition is unchanged and
the gate does not authorize the negated flash.

Before:
```text
do not reflash boot10/boot11 just to recreate Stage 0
(`BISECT-PROTOCOL.md` Stage 0). Do not run
`heimdall flash --BOOT out/Mu-a71-boot10.img` or
`heimdall flash --BOOT out/Mu-a71-boot11.img` to reproduce the frozen
```
After:
```text
do not reflash boot10/boot11 just to recreate Stage 0
Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash.
(`BISECT-PROTOCOL.md` Stage 0). Do not run
`heimdall flash --BOOT out/Mu-a71-boot10.img` or
`heimdall flash --BOOT out/Mu-a71-boot11.img` to reproduce the frozen
```

### 2. A-1 bisect (pre 462 → post 464, gate 462)

Before:
```text
   outcome (A)/(B)/(C) per `BISECT-PROTOCOL.md` Stage 1:

   ```bash
   heimdall flash --BOOT out/Mu-a71-boot-bisect.img
```
After:
```text
   outcome (A)/(B)/(C) per `BISECT-PROTOCOL.md` Stage 1:

   Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).
   ```bash
   heimdall flash --BOOT out/Mu-a71-boot-bisect.img
```
SAFETY1 A-1 proposal: "record the BOOT size — bisect img 1517568 B
must be ≤ BOOT size else STOP, do not flash" (inserted before the
code block, as here).

### 3. A-2 pristine (pre 470 → post 473, gate 471)

Before:
```text
   it is discrimination only, **NOT a fix**:

   ```bash
   heimdall flash --BOOT out/Mu-a71-boot-pristine.img
```
After:
```text
   it is discrimination only, **NOT a fix**:

   Gate: pristine img 1488896 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).
   ```bash
   heimdall flash --BOOT out/Mu-a71-boot-pristine.img
```
SAFETY1 A-2 proposal: "pristine img 1488896 B must be ≤ BOOT size
else STOP, do not flash" (before the L470 code block).

### 4. A-3 boot12 (pre 478 → post 482, gate 480)

Before:
```text
   present); it is **NOT a hang-fix**, **NOT a fix**:

   ```bash
   heimdall flash --BOOT out/Mu-a71-boot12.img
```
After:
```text
   present); it is **NOT a hang-fix**, **NOT a fix**:

   Gate: boot12 img 1564672 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).
   ```bash
   heimdall flash --BOOT out/Mu-a71-boot12.img
```
SAFETY1 A-3 proposal: "boot12 img 1564672 B must be ≤ BOOT size else
STOP, do not flash" (before the L478 code block).

### 5. A-11 dd shorthand (TEST-GUIDE:284) — fixed

SAFETY1 proposal gives exact replacement text, quoted verbatim:
"host-extract ESP slice `dd if=out/a71-winpe.img of=<host_esp_slice>
bs=512 skip=34 count=1638400`, then (only after `print` identifies
the ESP device) device-write that slice to the ESP partition only —
never the whole image". Applied in place of the shorthand
(same physical line 284; following-line context unchanged).

Before (L284):
```text
   (`dd ... bs=512 skip=34 count=1638400`), `pe [U0e-1638331, U0e]`
```
After (L284):
```text
   host-extract ESP slice `dd if=out/a71-winpe.img of=<host_esp_slice> bs=512 skip=34 count=1638400`, then (only after `print` identifies the ESP device) device-write that slice to the ESP partition only — never the whole image, `pe [U0e-1638331, U0e]`
```

Flash lines already gated: none pre-edit, so none left untouched
on that ground. Existing gates at pre-edit 509/639 (post 513/643)
untouched.

## BISECT-PROTOCOL ambiguities — OUT OF SCOPE (report only)

Untouched by this lane. SAFETY1 list (refs as in SAFETY1-AUDIT):

- A-4 `BISECT-PROTOCOL.md:276-280` — Stage 1.5 pristine flash, no local size gate.
- A-5 `BISECT-PROTOCOL.md:324-327` — Stage 2 boot11 flash, no local size gate.
- A-6 `BISECT-PROTOCOL.md:389-392` — Stage 3 memmaprev flash, no local size gate.
- A-7 `BISECT-PROTOCOL.md:439-442` — Stage 3 seclog flash, no local size gate.

(PHONE-READY A-8 and STOCK-READY A-9/A-10 likewise untouched:
only `TEST-GUIDE.md` edited.)

## Harness / seed / old-harness rc / cleanup

`scripts/test-guide26.py` (stdlib): census ==5; every
`heimdall flash --BOOT` line has `≤ BOOT` gate token within ±3
lines (per-image gates cite bisect 1517568 B / pristine 1488896 B /
boot12 1564672 B + same-session print-pit/pit-parse); negated-block
gate token; A-11 expanded dd present, shorthand absent.
`--doc PATH` supported (default `TEST-GUIDE.md`).

- Normal: PASS rc0, 13/13 (`logs/phase-guide26-harness.log`).
- Seed `--seed`: strips the bisect gate line in tmp copy
  `tmp/phase-guide26/seed-TEST-GUIDE.md`: FAIL rc1 as required,
  12 passes / 2 fails (`logs/phase-guide26-seed.log`); production
  untouched, seed self-cleans.
- Old harnesses post-edit: `test-guide12.py` rc0 (64/64,
  `logs/phase-guide26-old-guide12.log`), `test-guide13.py` rc0
  (15/15, `logs/phase-guide26-old-guide13.log`), `test-guide14.py`
  rc0 (15/15, `logs/phase-guide26-old-guide14.log`),
  `test-guide16.py` rc0 (5/5, `logs/phase-guide26-old-guide16.log`),
  `test-guide19.py` rc0 (14/14, `logs/phase-guide26-old-guide19.log`),
  `test-guide20.py` rc0 (10/10, `logs/phase-guide26-old-guide20.log`),
  `test-guide23.py` rc0 (35 passes, `logs/phase-guide26-old-guide23.log`).
- `test-safety1.py` rc1 (`logs/phase-guide26-old-safety1.log`),
  6 fails / 53 checks, verbatim:
  `FAIL audit token 'Census total: 184 lines'`,
  `FAIL audit token 'SAFE-CONSISTENT: 176'`,
  `FAIL audit token 'AMBIGUOUS: 8'`,
  `FAIL audit token 'TEST-GUIDE.md: 78 token lines'`,
  `FAIL audit token 'BISECT-PROTOCOL.md: 80 token lines'`,
  `FAIL expected verdict split 155/18/0 :: safe=176 amb=8`.
  All six are census/ambiguity-count tokens only — no prohibition,
  `--BOOT`-flag, or `.lz4` failure. TEST-GUIDE token count moved
  74→78 from this lane's 4 gate lines (each carries `flash`);
  BISECT-PROTOCOL count drifted 73→80 between this lane's two
  safety1 runs (file not edited by this lane). Per lane rule the
  SAFETY1 harness/audit were NOT edited; its census is now stale.
- Post-cleanup rerun: PASS rc0 (`logs/phase-guide26-harness-postclean.log`),
  seed FAIL rc1 (`logs/phase-guide26-seed-postclean.log`), scratch
  absent verified (`logs/phase-guide26-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: edited `TEST-GUIDE.md`, this audit,
`scripts/test-guide26.py`, `logs/phase-guide26-*.log`.
