# GUIDE6 audit — BISECT-PROTOCOL pristine-control branch

Lane GUIDE6. HOST-ONLY docs edit, no device ops, no git ops. Only
project file edited: `BISECT-PROTOCOL.md`. Scratch only
`tmp/phase-guide6/` (deleted at end). Sources: `PRISTINEBUILD-AUDIT.md`
(pristine FD `ad1800f0…b5e` 3145728 B, 71 descriptors; image
`out/Mu-a71-boot-pristine.img` 1488896 B sha `d6fb941a…23be7`),
`BISECT-PROTOCOL.md` current (stages 0–3, classes A/B/C/D),
`acpi/ROWSTRIAGE-AUDIT.md` outcome-A order (R01 first, then
outside-stack), `FLASHREADY-AUDIT.md` (heimdall cmd pattern from
project root). Logs: `logs/phase-guide6-*.log`.

## Edit mapping (BISECT-PROTOCOL.md)

| # | Location | Edit |
|---|---|---|
| 1 | Artifacts table + `sha256sum` cmd | Added Stage 1.5 row: `out/Mu-a71-boot-pristine.img`, 1488896 B, sha256 `d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7` (**not a fix**); added image to verify cmd |
| 2 | Safety | Added 1 line: pristine control flash (Stage 1.5) overwrites BOOT same as others; recovery path unchanged (recovery untouched, Download Mode entry unchanged) |
| 3 | Stage 1 step 8 | Routing exception: on outcome (A) continue to Stage 1.5 before reporting; Stage 2 gate note added (does not unlock Stage 2) |
| 4 | New `## Stage 1.5` section (between Stage 1 and Stage 2) | Gate: only if FD2 class A (same hang). IDs recorded (pristine FD sha `ad1800f0a052f72f994a5410308a1f13b42e3b608007ad4b4750f5b367ad8b5e`, 3145728 B, 71 descriptors; image sha prefix `d6fb941a`, 1488896 B). Steps mirror Stage 1: verify sha/size → power off VolDn+Power 10 s → Download Mode as Stage 1 step 3 → `heimdall detect` → exact flash cmd from project root `heimdall flash --BOOT out/Mu-a71-boot-pristine.img` (rc0/`BOOT upload successful` required, no blind retry) → boot, photograph whole screen, transcribe all lines → record (A1)/(A2) (other text → Stage 3 as (C), not forced) → power off, stop/report (A1/A2); do not flash boot11 under this branch |
| 5 | Stage 3 decision table | (A)-any row: notes Stage 1.5 `(A1)`/`(A2)` discrimination + `PRISTINEBUILD-AUDIT.md` pointer, suspect order unchanged. New `(A1)` row: passes DxeCore lines (MemoryBaseAddress) ⇒ cause in FD2-era stack, `windows-acpi` patch / R01 seclog-drop first per ROWSTRIAGE outcome-A order. New `(A2)` row: same hang text ⇒ outside-stack, pristine hakios itself hangs there, photo text = new prime evidence, all FD10-modelled-dead audits apply to pristine too (`acpi/GAP529-AUDIT.md` residuals prime) |
| 6 | After-protocol | Final-state line: last flashed image may be bisect/pristine/boot11. Report class list gains `(A1)`/`(A2)` |
| 7 | Sources footer | Added `PRISTINEBUILD-AUDIT.md`, `acpi/ROWSTRIAGE-AUDIT.md` outcome-A order, `acpi/GAP529-AUDIT.md` pointers |

## Stage 2 gate — verified unchanged

No conflict found, no Stage 2 wording changed. Heading still
`## Stage 2 — boot11 image (ONLY if Stage 1 outcome is (B))`; gate
still "flash boot11 **only if FD2 passes DxeCore** (Stage 1 class
(B) with the MemoryBaseAddress line)". Only clarifying notes added
elsewhere ("Stage 2 gate unchanged" in Stage 1 step 8 and Stage 1.5
intro).

## Outcome classes (pristine)

- (A1) pristine passes DxeCore lines (MemoryBaseAddress) → cause
  in FD2-era stack (`windows-acpi` patch / R01 seclog-drop first
  per ROWSTRIAGE order A); pristine base exonerated.
- (A2) pristine same hang text → outside-stack: pristine hakios
  itself hangs there; photo text = new prime evidence; all
  FD10-modelled-dead audits apply to pristine too (GAP529).

## Harness (`scripts/test-guide6.py`, stdlib)

Tokens: `d6fb941a` prefix + full pristine sha/size, pristine FD
sha/size/71 descriptors, exact cmd
`heimdall flash --BOOT out/Mu-a71-boot-pristine.img`, `(A1)`/`(A2)`
+ cause phrases, Stage 1.5 gate, BOOT-overwrite safety line,
unchanged Stage 2 gate, cross-source tokens in
`PRISTINEBUILD-AUDIT.md` / `FLASHREADY-AUDIT.md` /
`acpi/ROWSTRIAGE-AUDIT.md` / `acpi/GAP529-AUDIT.md`, live
`out/Mu-a71-boot-pristine.img` sha/size.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-guide6.py` | PASS rc0 40/40 | `logs/phase-guide6-test.log` |
| `python3 scripts/test-guide6.py --seed` (strip `(A1)`→`(Z1)` in tmp copy) | FAIL rc1 expected (A1 tokens), production untouched | `logs/phase-guide6-test-seed.log` |
| `python3 scripts/test-bisectproto.py` (existing) | PASS rc0 52/52 | `logs/phase-guide6-bisectproto.log` |
| post-cleanup `python3 scripts/test-guide6.py` | PASS rc0 (see cleanup log) | `logs/phase-guide6-test-postclean.log` |
| post-cleanup `python3 scripts/test-bisectproto.py` | PASS rc0 (see cleanup log) | `logs/phase-guide6-bisectproto-postclean.log` |

Existing harness also PASS rc0 52/52 pre-edit in this lane.

## Cleanup

- `tmp/phase-guide6/` (seed copy only; harness self-removed seed
  file/dir empty) deleted/verified absent before finish
  (`logs/phase-guide6-cleanup.log`); post-cleanup harnesses PASS.
- Deliverables only: `BISECT-PROTOCOL.md` (edited),
  `GUIDE6-AUDIT.md` (this file), `scripts/test-guide6.py`,
  `logs/phase-guide6-*.log`.
