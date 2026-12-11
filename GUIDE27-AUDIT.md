# GUIDE27-AUDIT — BISECT-PROTOCOL ≤BOOT gate lines before flash commands

## Verdict: 7 gate lines added (census: 7 flash lines, 0 gated within ±3 pre-edit), all harnesses PASS (seed FAIL expected)

Lane GUIDE27. Static text only: no emulation/QEMU, no builds, no heimdall execution, no git ops. Only edited file: `BISECT-PROTOCOL.md`. Scratch only `tmp/phase-guide27/` (seed copy, self-cleaned).

## Census — `BISECT-PROTOCOL.md` pre-edit (532 lines; GUIDE25 L202 HEIMBIN line counted, drift accounted)

Flash census = lines containing `heimdall flash --BOOT` (GUIDE26 census logic, token-based, incl. descriptive lines — GUIDE26 likewise censused negated lines in TEST-GUIDE.md):

| Pre-edit line | Line (stripped) | Gate `≤ BOOT` within ±3 |
|---|---|---|
| 62 | `` `heimdall flash --BOOT ...`: it overwrites the phone's BOOT `` (Safety, descriptive) | none |
| 216 | `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` | none (Stage-1 block gate at L212, distance 4 — outside ±3) |
| 280 | `heimdall flash --BOOT out/Mu-a71-boot-pristine.img` | none (SAFETY1 A-4) |
| 327 | `heimdall flash --BOOT out/Mu-a71-boot11.img` | none (SAFETY1 A-5) |
| 392 | `heimdall flash --BOOT out/Mu-a71-boot-memmaprev.img` | none (SAFETY1 A-6) |
| 442 | `heimdall flash --BOOT out/Mu-a71-boot-seclog.img` | none (SAFETY1 A-7) |
| 531 | `` (`adb reboot download` → `heimdall flash --BOOT ...` pattern, `` (Sources, descriptive) | none |

Pre-edit total 532 lines, 7 flash lines, 0 gated within ±3 (`logs/phase-guide27-census.log`).

## SAFETY1 ambiguity blocks for this file (verbatim proposals, `SAFETY1-AUDIT.md` A-4..A-7)

- A-4 (pristine, L280): "Wording proposal (not applied): Insert as new step 3b (or extend step 3): "`heimdall detect` — continue only on a positive detect. Reuse the Stage 1 step-4 same-session PIT compare (or repeat it): pristine img 1488896 B ≤ BOOT size else STOP, do not flash.""
- A-5 (boot11, L327): "Insert before "4. Flash boot11:": "Confirm Stage 1 step-4 compare for this img: boot11 1564672 B ≤ BOOT size else STOP, do not flash.""
- A-6 (memmaprev, L392): "Insert before "4. Flash memmaprev": "Confirm Stage 1 step-4 compare for this img: memmaprev 1564672 B ≤ BOOT size else STOP, do not flash.""
- A-7 (seclog, L442): "Insert before "4. Flash seclog": "Confirm Stage 1 step-4 compare for this img: seclog 1542144 B ≤ BOOT size else STOP, do not flash.""

Sizes/shapes cross-checked against the Artifacts table in `BISECT-PROTOCOL.md` (bisect 1517568 B, pristine 1488896 B, seclog 1542144 B, boot11/memmaprev 1564672 B).

## GUIDE26 sibling snapshot — LANDED (wording source: guide26)

At edit time: `scripts/test-guide26.py` and `logs/phase-guide26-{census,postcensus}.log` present; `GUIDE26-AUDIT.md` absent; TEST-GUIDE.md gates adopted. Exact TEST-GUIDE.md gate wording mirrored verbatim:

- `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).` (TEST-GUIDE.md:462)
- `Gate: pristine img 1488896 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).` (TEST-GUIDE.md:471)
- `Gate: boot12 img 1564672 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).` (TEST-GUIDE.md:480)
- `Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash.` (TEST-GUIDE.md:435, negated-block generic gate)

Per EDIT RULE, GUIDE26 wording used verbatim (per-image form for executable commands, generic form for the two descriptive lines); SAFETY1 proposals supplied the per-image sizes/names, GUIDE26 the exact gate phrasing.

## Edit — `BISECT-PROTOCOL.md`: 7 lines inserted, one above each ungated flash line (post-edit total 539)

| Inserted gate (post-edit line) | Above flash (post-edit) | Pre-edit flash |
|---|---|---|
| 62 generic | 63 descriptive | 62 |
| 216 bisect | 218 | 216 |
| 281 pristine | 283 | 280 |
| 329 boot11 | 331 | 327 |
| 395 memmaprev | 397 | 392 |
| 446 seclog | 448 | 442 |
| 537 generic | 538 descriptive | 531 |

Executable gates inserted immediately above each ` ```bash ` fence (GUIDE26 placement), indent matched to fence (3 spaces); generic gates inserted directly above their flash lines. No other sections/text changed; no flash line was already gated within ±3, so none left untouched under the ±3 rule (L216's Stage-1 compare at old L212 remains, distance 4→5; the new same-session gate now sits within ±3).

## Harnesses (post-edit, `nice -n 10`, ≤60s each)

- `scripts/test-bisectproto.py` rc0 PASS (`logs/phase-guide27-test-bisectproto.log`)
- `scripts/test-guide9.py` rc0 PASS (`logs/phase-guide27-test-guide9.log`)
- `scripts/test-guide10.py` rc0 PASS (`logs/phase-guide27-test-guide10.log`)
- `scripts/test-guide17.py` rc0 PASS (`logs/phase-guide27-test-guide17.log`)
- `scripts/test-guide18.py` rc0 PASS (`logs/phase-guide27-test-guide18.log`)
- `scripts/test-guide22.py` rc0 PASS (`logs/phase-guide27-test-guide22.log`)
- `scripts/test-guide25.py` rc0 PASS (`logs/phase-guide27-test-guide25.log`)
- `scripts/test-guide27.py` rc0 PASS (`logs/phase-guide27-test-guide27.log`)
- `scripts/test-guide27.py --seed` rc1 expected FAIL (`logs/phase-guide27-test-guide27-seed.log`)

## New harness (`scripts/test-guide27.py`, stdlib only)

Mirrors `test-guide26.py` logic: flash census ==7 (every `heimdall flash --BOOT` line), each flash line has gate token `≤ BOOT` within ±3 lines (`lines[n-4:n+3]` slice), per-image gate tokens (bisect/pristine/boot11/memmaprev/seclog with SAFETY1 sizes), generic GUIDE26 gate present ×2. Default PASS rc0 (14 passes). Seed strips the bisect gate line in a `tmp/phase-guide27/` copy → FAIL rc1 expected (2 fails: bisect ±3 gate + bisect gate token), production doc untouched (sha256 check PASS in seed log), copy + scratch self-cleaned.

## Cleanup

Scratch `tmp/phase-guide27/` absent, verified in `logs/phase-guide27-cleanup.log`. Deliverables only: `BISECT-PROTOCOL.md` (edited), `GUIDE27-AUDIT.md`, `scripts/test-guide27.py`, `logs/phase-guide27-*.log`. No emulation/QEMU, no builds, no heimdall execution, no git ops.
