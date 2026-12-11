# RUNBOOK4-AUDIT — PHOTO-INTAKE pointer in PHONE-READY photo step

Lane caps honoured: no QEMU/emulation, no builds, no git ops. Python
harness only (`nice -n 10`, timeout 60). Scratch only
`tmp/phase-runbook4/` (seed copy; removed, verified absent —
`logs/phase-runbook4-cleanup.log`: `SCRATCH_ABSENT_OK`).
Only edited doc: `PHONE-READY.md` (+1 line, §2). Old harnesses not
edited. Logs: `logs/phase-runbook4-*.log`.

Inputs read: `RUNBOOK3-AUDIT.md` (§1: 26 claim tokens `in_phone=True`,
all match; §2 PHOTOFORM2 row = pointer **report-only spec**, exact
candidate line quoted in §1), `PHONE-READY.md` pre-edit (48 lines,
sha256 `d25c2439f9407a16b1d4d6a6b2a142938839cd1bff9a68f86434b40b33b94325`
— matches RUNBOOK3 record), `PHOTO-INTAKE.md` (snapshot 47 lines at
read and at final `wc -l`; RUNBOOK3 recorded 46 — L47 R11-split
`r11rev` line present at snapshot, sibling PHOTOFORM3 line; snapshot
for line count only, not edited or asserted stable here).

## 1. RUNBOOK3 report-only spec (exact wording)

RUNBOOK3-AUDIT §2, PHOTOFORM2 row (L55):

> missing pointer is **report-only spec**: candidate line
> `Fill PHOTO-INTAKE.md (one form per flash + boot) and send it with the photo.` — not added

Source truth for the pointer: `PHOTO-INTAKE.md` L3 "Fill one form per
flash + boot. Send the photo and this form." (harness source token).

## 2. Edit made — pointer only, ≤2 lines, no new instructions

One line added at step 4 (flash + boot photo step, the "one form per
flash + boot" step), new L35 of `PHONE-READY.md`, verbatim RUNBOOK3
candidate:

```
   Fill PHOTO-INTAKE.md (one form per flash + boot) and send it with the photo.
```

No other edits. Total 49 lines (≤52), sha256
`482cb8f76f85186b07f15e2db20dbfe15f8ecb83d2da52524f148f14148e94f5`.

## 3. Harnesses

| Run | Result | Log |
|---|---|---|
| `scripts/test-runbook.py` (post-edit) | PASS rc0, 42/42, lines 49 ≤60 | `logs/phase-runbook4-old-runbook.log` |
| `scripts/test-runbook3.py` (post-edit) | PASS rc0, 15/15, lines 49 ≤55 | `logs/phase-runbook4-old-runbook3.log` |
| `scripts/test-runbook4.py` (new) | PASS rc0, 8/8 — pointer token, Download buttons verbatim (`Volume Down + Power`, `~10 s`, `VolDn+Power`, `for 10 seconds`, blue Download screen), lines 49 ≤52, PHOTO-INTAKE source token | `logs/phase-runbook4-harness.log` |
| `scripts/test-runbook4.py --seed` | FAIL rc1 as required, 8 pass / 1 fail (stripped pointer token in `tmp/phase-runbook4/seed-PHONE-READY.md`; failing: pointer-present token only; production untouched PASS; seed copy removed by harness) | `logs/phase-runbook4-seed.log` |
| post-cleanup `scripts/test-runbook4.py` | PASS rc0, 8/8 | `logs/phase-runbook4-harness-postclean.log` |

## 4. Cleanup / deliverables

Scratch `tmp/phase-runbook4/` removed, verified absent after
post-cleanup rerun (`logs/phase-runbook4-cleanup.log`).
Deliverables only: `PHONE-READY.md` (edited, +1 line),
`RUNBOOK4-AUDIT.md` (this), `scripts/test-runbook4.py`,
`logs/phase-runbook4-*.log`.
