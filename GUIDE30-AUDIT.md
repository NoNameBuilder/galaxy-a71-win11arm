# GUIDE30-AUDIT — FLASHDRY G1–G3 lines added to BISECT-PROTOCOL.md

Lane GUIDE30. **NO EMULATION/QEMU, NO builds, NO heimdall execution.**
Python harness only (`nice -n 10`, ≤60s). Scratch only
`tmp/phase-guide30/` (seed copy, self-cleaned; removed, verified
absent). No git ops. Only edited file: `BISECT-PROTOCOL.md`.
Logs: `logs/phase-guide30-*.log`. Harness: `scripts/test-guide30.py`.

Sources read: `GUIDE29-AUDIT.md` (G1 L491 no-reboot/TBD-timeout, G2 L513
print-pit rc criteria, G3 L520 unit/conversion gloss — quoted texts),
`FLASHDRY-AUDIT.md` (G-definitions lines 60–62 + step positions),
`BISECT-PROTOCOL.md` current, `GUIDE27-AUDIT.md` (≤BOOT gate lines landed).

## Census (BISECT-PROTOCOL.md, pre-edit) — all G-topics absent

`logs/phase-guide30-census.log`: 539 lines. G1/G2/G3 tokens 0 hits each:
`run no reboot command`, `<TIMEOUT TBD by protocol owner>`,
`'no freeze/UI within timeout'`, `heimdall reboot` (0 hits — existing
word "reboot" at :176/:275 etc. is `adb reboot download`, not a boot
command after flash), `Require print-pit rc 0`, `non-empty`,
`Record BOOT size with its unit`, `conversion used to bytes`,
`eyeball the raw BOOT size line`.
GUIDE27 gate lines present already (e.g. :216 bisect gate, census 7,
`Gate for any --BOOT flash` ×2) — not G-topics, left untouched.
No G-topic was present, so all three inserted; no topic skipped.

## Edits — BISECT-PROTOCOL.md 539 → 542 lines (+3 physical)

Wording = GUIDE29 TEST-GUIDE wording verbatim (GUIDE29-AUDIT §G1–G3,
sourced from FLASHDRY GAP rows 60–62). No line refs to adapt (G texts
carry none). Indent matched to surrounding Stage 1 block (3 spaces).
G1 invents no reboot command — it forbids one; timeout kept literal
`<TIMEOUT TBD by protocol owner>`.

### G1 — FLASHDRY step 9 (boot), new L227, before step 10 photo (L228)

After step 5 flash block ("Do not retry blindly." L226), before
step 6 "Let the phone boot … Photograph the whole screen":

```text
After `BOOT upload successful`, run no reboot command: the phone reboots itself. Wait for freeze or UI; if neither appears within <TIMEOUT TBD by protocol owner>, stop, photograph whatever is on screen, report 'no freeze/UI within timeout' + exact flash output. Do not unplug/replug before the photo unless told.
```

### G2 — steps 5→6 (print-pit → pit-parse), new L196

Between "record the parser output line for the report:" (L195) and
the pit-parse fence (`python3 scripts/pit-parse.py …` L199);
print-pit command inline at L192:

```text
Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing `--- Entry #` lines before pit-parse. On rc≠0 or empty file: stop, report exact heimdall output, do not flash.
```

### G3 — steps 6→7 (pit-parse → ≤ gate), new L205

After parser-entry-aware notes (L202–204), before "Record its
output line … **Compare:** … img size must be ≤ BOOT size" (L207–215)
and GUIDE27 bisect gate (L218):

```text
Record BOOT size with its unit exactly as printed in the raw `tmp/phase-flash-pit.txt` BOOT entry; state the conversion used to bytes (if any) next to `parsed_int` before the ≤ compare. If unit is unclear, eyeball the raw BOOT size line and record both numbers; do not flash on an unstated conversion.
```

Post-edit census: `logs/phase-guide30-postcensus.log` (542 lines,
each G token ×1, `heimdall reboot` still 0).

## Harness / seed / old-harness rc / cleanup

`scripts/test-guide30.py` (stdlib): G1 tokens (5), G2 tokens (2),
G3 tokens (3), no `heimdall reboot`, step order
(G1 L227 < photo L228; print-pit L192 < G2 L196 < pit-parse L199;
parser L203 < G3 L205 < ≤ compare L215), flash census ==7 unchanged,
GUIDE27 bisect gate preserved. `--doc PATH` supported.

- Normal: PASS rc0, 16/16 (`logs/phase-guide30-test-guide30.log`).
- Seed `--seed`: strips the G2 added line in tmp copy
  `tmp/phase-guide30/seed-BISECT-PROTOCOL.md`: FAIL rc1 as required,
  14 passes / 3 fails (`logs/phase-guide30-test-guide30-seed.log`);
  production untouched (sha check in seed log), seed self-cleans.
- Old harnesses post-edit, all rc0: `test-bisectproto.py` 52/52
  (`logs/phase-guide30-test-bisectproto.log`), `test-guide9.py` 69/69,
  `test-guide10.py` 23/23, `test-guide17.py` 41/41,
  `test-guide18.py` 15/15, `test-guide22.py` 26/26,
  `test-guide25.py` 15/15, `test-guide27.py` 14/14
  (each `logs/phase-guide30-test-guideNN.log`).
- Post-cleanup rerun: PASS rc0 (`logs/phase-guide30-harness-postclean.log`),
  seed FAIL rc1 (`logs/phase-guide30-seed-postclean.log`), scratch
  absent verified (`logs/phase-guide30-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: edited `BISECT-PROTOCOL.md`, this audit,
`scripts/test-guide30.py`, `logs/phase-guide30-*.log`.
