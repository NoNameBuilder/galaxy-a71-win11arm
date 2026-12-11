# GUIDE29-AUDIT — FLASHDRY G1–G3 gaps closed in TEST-GUIDE.md

Lane GUIDE29. **NO EMULATION/QEMU, NO builds, NO heimdall execution.**
Python harness only (`nice -n 10`, ≤60s). Scratch only
`tmp/phase-guide29/` (seed copy, self-cleaned; removed, verified
absent). No git ops. Only edited file: `TEST-GUIDE.md`.
Logs: `logs/phase-guide29-*.log`. Harness: `scripts/test-guide29.py`.

Sources read: `FLASHDRY-AUDIT.md` (11-step table + GAP rows G1–G3
verbatim, lines 60–62), `TEST-GUIDE.md` current (643 lines pre-edit),
`SAFETY1-AUDIT.md` (A-11 dd shorthand, lines 428–441),
`GUIDE26-AUDIT.md` (sibling, landed), `GUIDE27-AUDIT.md` /
`GUIDE28-AUDIT.md` (sibling snapshots).

## Census (TEST-GUIDE.md, pre-edit) — GUIDE26 did not close G1–G3

`logs/phase-guide29-census.log`: 643 lines. Flash census 5 lines,
all GUIDE26-gated (`:435` generic negated-block gate, `:462` bisect,
`:471` pristine, `:480` boot12 — verbatim in GUIDE26-AUDIT §1–4).
GUIDE26 gates cite "(same-session print-pit/pit-parse)" only. G-gap
tokens absent (0 hits each): `heimdall reboot`,
`run no reboot command`, `BOOT upload successful`,
`no freeze/UI within timeout`, `TIMEOUT TBD`, `--- Entry #`,
`non-empty`, `parsed_int`, `conversion used to bytes`,
`eyeball the raw BOOT size line`. So no G-gap was already closed by
GUIDE26; no GUIDE26 line duplicated.

SAFETY1 dd shorthand (TEST-GUIDE:284): not part of G1–G3, and already
closed by GUIDE26 (A-11). SAFETY1 proposal verbatim:
"host-extract ESP slice `dd if=out/a71-winpe.img of=<host_esp_slice>
bs=512 skip=34 count=1638400`, then (only after `print` identifies
the ESP device) device-write that slice to the ESP partition only —
never the whole image". Census: expanded form 1 hit, shorthand
`dd ... bs=512 skip=34 count=1638400` 0 hits. No dd edit this lane.

## GAP definitions (FLASHDRY-AUDIT.md:60-62, verbatim essence)

- G1: "Explicit boot command + boot-wait timeout after flash" —
  boot descriptive only; `heimdall reboot`: 0 hits in all flow docs;
  no wait duration quoted anywhere.
- G2: "print-pit own rc/non-empty stop check before parse" — no flow
  doc states a print-pit rc, file-non-empty, or `--- Entry #` check.
- G3: "Unit gloss for BOOT size in the ≤ compare" — no unit/conversion
  gloss for `parsed_int` in any flow doc.

Attribution: each G-gap is missing from ALL flow docs, so each is
attributable to TEST-GUIDE.md as well. PROTOCOL/PHONE-READY copies
remain GUIDE27/GUIDE28 scope (GUIDE28-AUDIT lines 32–37 report
G1–G3 unadded in PHONE-READY; GUIDE27-AUDIT covers PROTOCOL ≤BOOT
gates only) — this lane edits TEST-GUIDE.md only and does not claim
those docs closed.

## Edits — TEST-GUIDE.md 643 → 651 lines (+8 physical: 3 content lines)

Wording = FLASHDRY proposed spec wording verbatim (GAP rows, lines
60–62). No commands added beyond the FLASHDRY-table commands already
in TEST-GUIDE (`heimdall print-pit > tmp/phase-flash-pit.txt`,
`python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`); G1 invents
no reboot command — it forbids one. Timeout kept literal
`<TIMEOUT TBD by protocol owner>` (not invented).

### G1 — step 9 (boot), new L491, before step 10 photo (L493)

After the Stage 1/1.5/2 flash blocks + equivalence note, before
"Photograph the screen as soon as it freezes":

```text
After `BOOT upload successful`, run no reboot command: the phone reboots itself. Wait for freeze or UI; if neither appears within <TIMEOUT TBD by protocol owner>, stop, photograph whatever is on screen, report 'no freeze/UI within timeout' + exact flash output. Do not unplug/replug before the photo unless told.
```

### G2 — steps 5→6 (print-pit → pit-parse), new L513

§2 PIT block split between the two commands (close/open fence):

```text
heimdall print-pit > tmp/phase-flash-pit.txt
```

Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing `--- Entry #` lines before pit-parse. On rc≠0 or empty file: stop, report exact heimdall output, do not flash.

```bash
python3 scripts/pit-parse.py tmp/phase-flash-pit.txt
```

### G3 — steps 6→7 (pit-parse → ≤ gate), new L520

Between "Parser is entry-aware…" (L519) and the §2 gate (L521):

```text
Record BOOT size with its unit exactly as printed in the raw `tmp/phase-flash-pit.txt` BOOT entry; state the conversion used to bytes (if any) next to `parsed_int` before the ≤ compare. If unit is unclear, eyeball the raw BOOT size line and record both numbers; do not flash on an unstated conversion.
```

Post-edit census: `logs/phase-guide29-postcensus.log` (651 lines).

## Harness / seed / old-harness rc / cleanup

`scripts/test-guide29.py` (stdlib): G1 tokens (5), G2 tokens (2),
G3 tokens (3), no `heimdall reboot`, step order
(G1 L491 < photo L493; print-pit L510 < G2 L513 < pit-parse L516;
parser L519 < G3 L520 < gate L521), flash census ==5 unchanged,
GUIDE26 dd expanded present / shorthand absent. `--doc PATH` supported.

- Normal: PASS rc0, 17/17 (`logs/phase-guide29-harness.log`).
- Seed `--seed`: strips the G2 added line in tmp copy
  `tmp/phase-guide29/seed-TEST-GUIDE.md`: FAIL rc1 as required,
  15 passes / 3 fails (`logs/phase-guide29-seed.log`); production
  untouched (sha check in seed log), seed self-cleans.
- Old harnesses post-edit, all rc0: `test-guide12.py` 64/64
  (`logs/phase-guide29-old-guide12.log`), `test-guide13.py` 15/15,
  `test-guide14.py` 15/15, `test-guide16.py` 5/5,
  `test-guide19.py` 14/14, `test-guide20.py` 10/10,
  `test-guide23.py` 35 passes, `test-guide26.py` 13/13
  (each `logs/phase-guide29-old-guideNN.log`).
- Post-cleanup rerun: PASS rc0 (`logs/phase-guide29-harness-postclean.log`),
  seed FAIL rc1 (`logs/phase-guide29-seed-postclean.log`), scratch
  absent verified (`logs/phase-guide29-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: edited `TEST-GUIDE.md`, this audit,
`scripts/test-guide29.py`, `logs/phase-guide29-*.log`.
