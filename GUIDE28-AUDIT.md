# GUIDE28-AUDIT — FLASHDRY user-gaps U1–U8 closed in PHONE-READY.md

Lane GUIDE28. Static text edit + python harnesses only: no emulation/QEMU,
no builds, no heimdall execution, no git ops. Only edited doc:
`PHONE-READY.md` (49 → 52 lines). New harness `scripts/test-guide28.py`;
log `logs/phase-guide28-harness.log`.

Sources read: `FLASHDRY-AUDIT.md` (11-step table, G1–G3, U1–U8 verbatim),
`PHONE-READY.md` (49 lines pre-edit), `TEST-GUIDE.md` pit/flash steps
(snapshot at edit time: gate/sha lines present, e.g. `:435,441-449,462,508-515`),
`BISECT-PROTOCOL.md` Stage 1 (`:60,168-222`).

## U-gaps closed (8/8), flow position = FLASHDRY table order

| Gap | Added PHONE-READY.md line | Wording source (verbatim form) |
|---|---|---|
| U6 | `:25` Alt entry (agent): from recovery `adb reboot download`, then blue SM-A715F screen | `BISECT-PROTOCOL.md:174-176` |
| U7+U1 | `:29` `adb --version` + `heimdall version` must answer, then `sha256sum out/Mu-a71-boot-bisect.img` = `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (1517568 B) else STOP | `BISECT-PROTOCOL.md:60,31,17,168`; `TEST-GUIDE.md:444-445` |
| U4 | `:31` print-pit bullet appended: same session, before flash; do not reuse old pit file | `BISECT-PROTOCOL.md:188-189`; `TEST-GUIDE.md:641` |
| U2+U3 | `:33` record `BOOT raw_token=... parsed_int=...`; `BOOT-SIZE-NOT-FOUND` exit 2 is not a stop — eyeball BOOT size in raw pit file, no abort | `BISECT-PROTOCOL.md:204-208` |
| U8 | `:34` Gate: img size must be ≤ BOOT size else STOP — do not flash (immediately before flash bullet `:35`; step-5 gate `:41` kept) | `BISECT-PROTOCOL.md:212`; `TEST-GUIDE.md:509,513` |
| U5 | `:39` appended to PHOTO-INTAKE line: transcribes all visible lines (hex verbatim, last line first), outcome class (A)/(B)/(C) | `BISECT-PROTOCOL.md:99,226-247`; `TEST-GUIDE.md:458-460` |

Net lines: +4 added (U6, U7/U1, U2/U3, U8), U4/U5 appended same-line,
−1 by joining stock-restore wrap (`:49`, text unchanged norm-wise) = 52.
Download-mode button lines (`:22-24`) and power-off recovery lines
(`:19-21`, `:45-46`) untouched verbatim. No new commands beyond
FLASHDRY-quoted doc commands.

## G-gaps (doc-wide, report only — no edits outside PHONE-READY)

- G1 explicit boot command + boot-wait timeout: absent in all flow docs
  (`FLASHDRY-AUDIT.md:60`). Not added here (needs protocol-owner timeout).
- G2 print-pit own rc/non-empty stop check: absent in all flow docs
  (`FLASHDRY-AUDIT.md:61`). Not added (would invent a stop rule).
- G3 BOOT-size unit gloss in ≤ compare: unit/conversion unstated in all
  flow docs (`FLASHDRY-AUDIT.md:62`). Not added (no source wording).

## Harness results (post-edit, `logs/phase-guide28-harness.log`)

- `test-runbook.py` rc0 PASS (42/0, lines ≤60 got 52)
- `test-runbook3.py` rc0 PASS (15/0, lines ≤55 got 52)
- `test-runbook4.py` rc0 PASS (8/0, lines ≤52 got 52)
- `test-runbook5.py` rc0 PASS (11/0, lines ≤52 got 52) — no conflict:
  U-fixes fit ≤52 truthfully, both kept.
- `test-guide28.py` rc0 PASS (32/0: U1–U8 tokens, ≤52, order sha<print-pit<parse<gate<flash)
- `test-guide28.py --seed` rc1 expected FAIL (27 pass / 6 fail: stripped
  U1/U7 line in `tmp/phase-guide28/` copy, production untouched, copy removed)

Scratch `tmp/phase-guide28/` cleaned and verified absent after runs.
