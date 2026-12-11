# PHOTOFORM3-AUDIT — R11 pointer in PHOTO-INTAKE.md Stage-3 section

Scope: ONE added R11 pointer line in `PHOTO-INTAKE.md` §5 Stage-3
section only (1 line added, 46 → 47 lines total, ≤52). No other
existing wording changed. No QEMU/emulation, no builds, no git ops.
Scratch only `tmp/phase-photoform3/` (seed copy; removed, verified
absent). Logs `logs/phase-photoform3-*.log`. Python harness only
(`nice -n 10`, timeout 60).

Read: `PHOTO-INTAKE.md` (46 lines, §5 Stage-3 with R08 `r08rev`
pointer), `OUTCOME3-AUDIT.md` (R25 row added: B1-split R11-only,
`flash-gated-on-B1-photo-sequence`, DECISION-ROWS 25),
`OUTCOME-AUDIT.md` R25 row verbatim, `PHOTOFORM2-AUDIT.md`.

## Verbatim outcome mapping — added field → source

| Added field (§5, after R08 pointer) | Source doc | Verbatim source text |
|---|---|---|
| R11-split next-step (R25, B1-split R11-only, after R08) | `OUTCOME-AUDIT.md` R25 | class `(B1-split R11-only)`; "`out/Mu-a71-boot-r11rev.img` — present, 1564672 B, sha256 `cacbb7ad…0aab4b`; **flash-gated-on-B1-photo-sequence only**" |
| `r11rev` + `flash-gated-on-B1-photo-sequence` gate | `OUTCOME-AUDIT.md` §2 r11rev row / R25 | img name `out/Mu-a71-boot-r11rev.img` verbatim; `flash-gated-on-B1-photo-sequence` verbatim-short |

Added line (line 47):
`- R11-split next-step (R25, B1-split R11-only, after R08):`
`` `r11rev` flash-gated-on-B1-photo-sequence — ``
`` `out/Mu-a71-boot-r11rev.img`, flash-gated-on-B1-photo-sequence only; record: ____ ``

## Harness / seed / logs

- Legacy `scripts/test-photoform.py` (unmodified): pre rc0 PASS
  (`logs/phase-photoform3-pre-photoform.log`), post rc0 PASS
  (`logs/phase-photoform3-post-photoform.log`); lines 47 ≤ 50.
- Legacy `scripts/test-photoform2.py` (unmodified): pre rc0 PASS
  (`logs/phase-photoform3-pre-photoform2.log`), post rc0 PASS
  (`logs/phase-photoform3-post-photoform2.log`); lines 47 ≤ 55.
- New `scripts/test-photoform3.py` (stdlib only): tokens
  `r11rev`, `R25`, `B1-split R11-only`,
  `flash-gated-on-B1-photo-sequence`,
  `out/Mu-a71-boot-r11rev.img`, lines ≤52.
  Normal run rc0 PASS (`logs/phase-photoform3-new.log`).
- Seed `--seed`: copies intake to `tmp/phase-photoform3/`, strips
  every `r11rev` token in tmp copy, verify FAIL rc1, 2 checks failed
  (`logs/phase-photoform3-seed.log`); production intake untouched.
- Cleanup: `tmp/phase-photoform3/` removed, verified absent
  (`logs/phase-photoform3-cleanup.log`: `SCRATCH_ABSENT_OK`);
  post-cleanup rerun rc0 PASS
  (`logs/phase-photoform3-postclean.log`), scratch still absent.
  Deliverables only: `PHOTO-INTAKE.md` (edited),
  `PHOTOFORM3-AUDIT.md`, `scripts/test-photoform3.py`,
  `logs/phase-photoform3-*.log`.
