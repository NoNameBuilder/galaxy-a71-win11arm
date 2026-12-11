# GUIDE32-AUDIT — FLASHDRY G1–G3 copies checked in PHONE-READY.md

Lane GUIDE32. **NO EMULATION/QEMU, NO builds, NO heimdall execution.**
Python harness only (`nice -n 10`, ≤60s). Scratch only
`tmp/phase-guide32/` (seed copy, self-cleaned; removed, verified
absent). No git ops. Only edited doc: `PHONE-READY.md`.
New harness: `scripts/test-guide32.py`.
Logs: `logs/phase-guide32-*.log`.

Sources read: `GUIDE29-AUDIT.md` (G1 new L491 no-reboot/TBD-timeout,
G2 L513 print-pit rc criteria, G3 L520 unit gloss — verbatim texts),
`GUIDE30-AUDIT.md` (same G1–G3 lines added to BISECT-PROTOCOL),
`GUIDE28-AUDIT.md` (U1–U8 closed; G1–G3 report-only, not added for
lack of source wording/timeout), `PHONE-READY.md` current (52 lines),
`FLASHDRY-AUDIT.md` (11-step table; GAP rows G1–G3 lines 60–62).

## Census (PHONE-READY.md, pre-edit) — G tokens absent, partial equivalents only

`logs/phase-guide32-census.log`: 52 lines. G-topic tokens 0 hits each:
`run no reboot command`, `<TIMEOUT TBD by protocol owner>`,
`'no freeze/UI within timeout'`, `heimdall reboot`, `Wait for freeze
or UI`, `Do not unplug/replug before the photo`,
`Require print-pit rc 0`, `non-empty`, `--- Entry #`,
`Record BOOT size with its unit`, `conversion used to bytes`,
`eyeball the raw BOOT size line`.

Partial equivalents present pre-edit (not the G criteria):

- G1 partial: `:36` "Phone boots itself after flash", `:36-37`
  "As soon as it freezes, photograph the FULL screen…", `:38`
  "Do not power off yet unless told."; "Do not unplug/replug" at
  `:13` is Stage-0 (first check) context, not step 4. No
  no-reboot-command, timeout, no-freeze report, or step-4
  unplug-before-photo clause.
- G2 partial: `:31` print-pit "same session, before flash; do not
  reuse old pit file"; step-5 STOP `:42-44` covers any heimdall
  error/non-zero generically. No print-pit rc 0 / non-empty /
  `--- Entry #` check before pit-parse.
- G3 partial: `:33` records `BOOT raw_token=... parsed_int=...`
  and eyeball-on-`BOOT-SIZE-NOT-FOUND` fallback; `:34` ≤ gate.
  No unit-as-printed, conversion-to-bytes, record-both-numbers,
  or do-not-flash-on-unstated-conversion gloss.

Disposition as found: all three G-topics **absent** in
PHONE-READY (no waiver used — all three assessed flow-relevant
for the phone sheet, below).

## Flow-relevance per G (PHONE-READY phone steps)

- G1 — relevant at step 4 (phone step): user waits for the phone to
  boot itself, photographs freeze/UI, must not unplug/replug before
  the photo unless told, and reports if neither freeze nor UI
  appears. The no-reboot-command clause also tells the user no
  agent reboot command is coming. Timeout kept literal
  `<TIMEOUT TBD by protocol owner>` (GUIDE29/30 wording, not
  invented); limitation: the actual wait duration remains
  protocol-owner TBD, so the report clause is actionable but the
  duration is not yet fillable by the user alone.
- G2 — relevant at step 3 agent list (same pattern as GUIDE28
  U1/U4/U8 agent lines in this sheet): while the phone waits in
  Download Mode, an rc≠0/empty print-pit must stop the agent before
  pit-parse/flash, protecting the ungated flash. Agent-run,
  user-visible stop criterion only; user runs no command (`:4`).
- G3 — relevant at step 3→4 boundary, immediately before the ≤
  gate (`:34`): unstated BOOT-size unit/conversion must not flash.
  Agent recording next to `parsed_int`, consistent with the
  existing `:32` record/eyeball line.

GUIDE28 left G1–G3 unadded (needs timeout / would invent a stop
rule / no source wording). GUIDE29/30 now supply verbatim source
wording for all three, superseding that report-only blocker except
the still-TBD timeout duration, retained literally.

## Cap conflict and truthful merges — 52 → 52 lines (runbook5 ≤52 kept)

Current pre-edit was already at cap (52; `test-runbook5.py` asserts
≤52). Three verbatim G lines cannot simply be appended. Edit made
only because three wrap joins elsewhere are text-unchanged
(norm-wise; newline → space), freeing exactly 3 physical lines:

Join J1, before (old L9–10):

```text
- If the phone still shows the old FD10 assert screen, photograph it
  now, before rebooting. Do not power-cycle yet.
```

after (new L9):

```text
- If the phone still shows the old FD10 assert screen, photograph it now, before rebooting. Do not power-cycle yet.
```

Join J2, before (old L11–12):

```text
- Photograph the **whole screen, top to bottom**, in focus, all lines,
  no crop. Bottom lines matter most. Send the photo to the agent.
```

after (new L10):

```text
- Photograph the **whole screen, top to bottom**, in focus, all lines, no crop. Bottom lines matter most. Send the photo to the agent.
```

Join J3, before (old L50–51, stock restore):

```text
   remain reachable. CSC/OJM-only or BL-only files cannot restore
   the boot partition.
```

after (new L51):

```text
   remain reachable. CSC/OJM-only or BL-only files cannot restore the boot partition.
```

Net: 52 − 3 joins + 3 G insertions = **52 lines**
(`logs/phase-guide32-postcensus.log`). No words deleted or altered
in joins; all harness tokens preserved norm-wise.

## Edits — G lines verbatim (GUIDE29 wording, GUIDE30 copies)

Indent (3 spaces) matched to surrounding steps 3–4. No commands
added beyond FLASHDRY-table commands already in the sheet; G1
invents no reboot command — it forbids one ("run no reboot
command"); timeout kept literal `<TIMEOUT TBD by protocol owner>`.

### G2 — FLASHDRY steps 5→6, new L30 (print-pit L29 < G2 L30 < pit-parse L31)

```text
Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing `--- Entry #` lines before pit-parse. On rc≠0 or empty file: stop, report exact heimdall output, do not flash.
```

### G3 — FLASHDRY steps 6→7, new L33 (record L32 < G3 L33 < gate L34)

```text
Record BOOT size with its unit exactly as printed in the raw `tmp/phase-flash-pit.txt` BOOT entry; state the conversion used to bytes (if any) next to `parsed_int` before the ≤ compare. If unit is unclear, eyeball the raw BOOT size line and record both numbers; do not flash on an unstated conversion.
```

### G1 — FLASHDRY step 9, new L39 (flash L35 < G1 L39 < PHOTO-INTAKE L40)

PHONE-READY step 4 merges FLASHDRY steps 9 (boot) and 10 (photo)
in `:36-38`; G1 inserted inside step 4 after those merged
boot/photo sentences, before `Fill PHOTO-INTAKE.md`, so the
`:36-37` sentence is not split. Its timeout-photo clause is the
no-freeze alternative path.

```text
After `BOOT upload successful`, run no reboot command: the phone reboots itself. Wait for freeze or UI; if neither appears within <TIMEOUT TBD by protocol owner>, stop, photograph whatever is on screen, report 'no freeze/UI within timeout' + exact flash output. Do not unplug/replug before the photo unless told.
```

Post-edit census: `logs/phase-guide32-postcensus.log` (52 lines,
each G token ×1, `heimdall reboot` 0).

## Harness / seed / old-harness rc / cleanup

`scripts/test-guide32.py` (stdlib): G1 tokens (5), G2 tokens (2),
G3 tokens (3) — present disposition as found, no waived G;
preserved button tokens; lines ≤52; no `heimdall reboot`; step
order (print-pit L29 < G2 L30 < pit-parse L31; record L32 < G3 L33
< gate L34; flash L35 < G1 L39 < intake L40). `--doc PATH` supported.

- Normal: PASS rc0, 19/19 (`logs/phase-guide32-harness.log`).
- Seed `--seed`: flips button token `Volume Down` → `Volume Up`
  (all occurrences) in tmp copy
  `tmp/phase-guide32/seed-PHONE-READY.md`: FAIL rc1 as required,
  18 passes / 2 fails (`logs/phase-guide32-seed.log`); production
  untouched (sha check in seed log), seed self-cleans.
- Old harnesses post-edit, all rc0: `test-runbook.py` 42/0
  (`logs/phase-guide32-old-runbook.log`), `test-runbook3.py` 15/0,
  `test-runbook4.py` 8/0, `test-runbook5.py` 11/0 (lines ≤52 got
  52), `test-guide28.py` 32/0.
- Post-cleanup rerun: PASS rc0 (`logs/phase-guide32-harness-postclean.log`),
  seed FAIL rc1 (`logs/phase-guide32-seed-postclean.log`), scratch
  absent verified (`logs/phase-guide32-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: edited `PHONE-READY.md`, this audit,
`scripts/test-guide32.py`, `logs/phase-guide32-*.log`.
