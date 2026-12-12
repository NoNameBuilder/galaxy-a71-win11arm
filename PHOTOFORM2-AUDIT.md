# PHOTOFORM2-AUDIT — Stage-3 sub-branch fields in PHOTO-INTAKE.md

Scope: ONE appended section in `PHOTO-INTAKE.md` only (9 lines added,
37 → 46 lines total; section incl. blank separator = 9 lines, ≤15).
No QEMU/emulation, no builds, no git ops. Scratch only
`tmp/phase-photoform2/` (seed copy; removed, verified absent).
Logs `logs/phase-photoform2-*.log`. Python harness only
(`nice -n 10`, timeout 60).

Read: `PHOTO-INTAKE.md` (37 lines, classes A–D, sub-classes omitted per
`PHOTOFORM-AUDIT.md` scope-limit note), `BISECT-PROTOCOL.md` Stage 3
(A1a/A1b seclog, B1/B2 memmaprev), `OUTCOME-AUDIT.md` (24 decision
rows incl. A1/A2/B1/B2 + AM/NF; R22 r08rev), `PHOTOFORM-AUDIT.md`
(scope limit: "branch-stage sub-classes (A1/A2 pristine, B1/B2
memmaprev, D-later/D-different, A1a/A1b seclog)" omitted from form).

## Verbatim outcome mapping — each added field → source

| Added field (§5) | Source doc | Verbatim source text |
|---|---|---|
| A2 pristine same-hang yes/no | `BISECT-PROTOCOL.md` Stage 1.5 step 6 | "**(A2) Pristine same hang text** — last line is either candidate ASSERT verbatim (record which, plus the BaseAddress/Length hex values if shown)" |
| A1a seclog pass + sec_log | `BISECT-PROTOCOL.md` Stage 3 outcome-A/(A1) step 6 | "**(A1a) seclog passes DxeCore** — no candidate ASSERT on screen and boot proceeds past DxeCore init (confirm via sec_log: `DxeMain: MemoryBaseAddress=…` present)" |
| A1b seclog same-hang + sec_log | `BISECT-PROTOCOL.md` Stage 3 outcome-A/(A1) step 6 | "**(A1b) seclog same hang text** — either candidate ASSERT verbatim on screen (record which, plus sec_log lines)" |
| B1 memmaprev pass | `BISECT-PROTOCOL.md` Stage 3 outcome-B step 6 | "**(B1) memmaprev passes DxeCore lines** — the photo shows `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` transcribed" |
| B2 memmaprev same-hang | `BISECT-PROTOCOL.md` Stage 3 outcome-B step 6 | "**(B2) memmaprev same hang text** — last line is either candidate ASSERT verbatim (record which, plus BaseAddress/Length hex values if shown)" |
| R08-split next-step (B1 only) | `OUTCOME-AUDIT.md` R22 | "`out/Mu-a71-boot-r08rev.img` — present, 1564672 B, sha256 `7518706f…1868bb`; flash-gated-on-B1-photo only (SPLITSPEC first revert: R08, V-R08only)" |

No existing §1–§4 wording changed. New fields are fill-in lines
(`yes/no — … : ____`), not new `- [ ] (A)`-style checkboxes, so the
legacy harness checkbox list stays exactly A–D.

## Harness / seed / logs

- Legacy `scripts/test-photoform.py` (unmodified): rc 0 PASS
  (`logs/phase-photoform2-old.log`); asserts `lines 46 <= 50` and
  checkboxes exactly A–D, so added section kept total ≤50 (and ≤55 cap).
- New `scripts/test-photoform2.py` (stdlib only): tokens
  `A1a`, `A1b`, `B2`, `r08rev` (+ A2/B1, pristine/seclog/memmaprev
  pass/same wording, `flash-gated-on-B1-photo`,
  `out/Mu-a71-boot-r08rev.img`, section title verbatim), lines ≤55.
  Normal run rc 0 PASS (`logs/phase-photoform2-new.log`).
- Seed `--seed`: copies intake to `tmp/phase-photoform2/`, strips
  every `B1` token in tmp copy, verify FAIL rc 1
  (`logs/phase-photoform2-seed.log`); production intake untouched.
- Cleanup: `tmp/phase-photoform2/` removed, verified absent.
  Deliverables only: `PHOTO-INTAKE.md` (edited),
  `PHOTOFORM2-AUDIT.md`, `scripts/test-photoform2.py`,
  `logs/phase-photoform2-*.log`.
