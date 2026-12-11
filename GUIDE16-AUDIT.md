# GUIDE16-AUDIT — PHOTO-INTAKE pointer in TEST-GUIDE photo section

Lane caps honoured: no QEMU/emulation, no builds, no git ops. Python
harness only (`nice -n 10`, timeout 60). Scratch only
`tmp/phase-guide16/` (seed copy; removed by harness, verified absent —
`logs/phase-guide16-cleanup.log`: `SCRATCH_ABSENT_OK`).
Only edited doc: `TEST-GUIDE.md` (+1 line, §2). Old harnesses not
edited. Logs: `logs/phase-guide16-*.log`.

Inputs read: `TEST-GUIDE.md` photo/assert sections (grep
`PHOTO-INTAKE|fetch|photo`), `PHOTO-INTAKE.md` (47 lines),
`PHONE-READY.md` (49 lines, RUNBOOK4 pointer at step 4),
`RUNBOOK4-AUDIT.md`.

## 1. Census (pre-edit)

- `PHOTO-INTAKE` in `TEST-GUIDE.md`: **0 matches** — pointer absent.
- `fetch` in `TEST-GUIDE.md`: 0 matches.
- Photo-step wording (pre-edit, `TEST-GUIDE.md` §1 ASSERT photo step):
  > If the phone is still showing the assert screen, **photograph it now, before rebooting**.
  > Send that photo back with your report. The hex values on the `BaseAddress` line settle which candidate fired.

- Pointer source wording — `PHONE-READY.md` L35 (RUNBOOK4, step 4):
  ```
     Fill PHOTO-INTAKE.md (one form per flash + boot) and send it with the photo.
  ```
- Source truth: `PHOTO-INTAKE.md` L3 "Fill one form per flash + boot. Send the photo and this form."

## 2. Edit made — pointer only, 1 line, no other edits

One line added at the ASSERT photo step (after "Send that photo back…"
paragraph), new L430 of `TEST-GUIDE.md`, verbatim PHONE-READY pointer:

```
Fill PHOTO-INTAKE.md (one form per flash + boot) and send it with the photo.
```

Post-edit census: `PHOTO-INTAKE` 1 match (L430).

## 3. Harnesses

| Run | Result | Log |
|---|---|---|
| `scripts/test-guide12.py` (post-edit) | PASS rc0, 64/64 (imgs enumeration unaffected) | `logs/phase-guide16-test-guide12.log` |
| `scripts/test-guide13.py` (post-edit) | PASS rc0, 15/15 | `logs/phase-guide16-test-guide13.log` |
| `scripts/test-guide14.py` (post-edit) | PASS rc0, 15/15 | `logs/phase-guide16-test-guide14.log` |
| `scripts/test-guide16.py` (new) | PASS rc0, 5/5 — PHOTO-INTAKE token + pointer line, PHOTO-INTAKE.md source token | `logs/phase-guide16-harness.log` |
| `scripts/test-guide16.py --seed` | FAIL rc1 as required, 3/5 (token stripped in `tmp/phase-guide16/seed-TEST-GUIDE.md`, n=1; seed copy removed by harness) | `logs/phase-guide16-seed.log` |
| post-cleanup `scripts/test-guide16.py` | PASS rc0, 5/5 | `logs/phase-guide16-harness-postclean.log` |

## 4. Cleanup / deliverables

Scratch `tmp/phase-guide16/` removed, verified absent after
post-cleanup rerun (`logs/phase-guide16-cleanup.log`).
Deliverables only: `TEST-GUIDE.md` (edited, +1 line),
`GUIDE16-AUDIT.md` (this), `scripts/test-guide16.py`,
`logs/phase-guide16-*.log`.
