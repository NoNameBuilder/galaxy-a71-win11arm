# PHOTOFORM4-AUDIT — R09 pending-build pointer in PHOTO-INTAKE.md Stage-3 section

Scope: ONE added R09 pointer line in `PHOTO-INTAKE.md` §5 Stage-3
section only (1 line added, 47 → 48 lines total, ≤52). No other
existing wording changed. No QEMU/emulation, no builds, no git ops.
Scratch only `tmp/phase-photoform4/` (seed copy; removed, verified
absent). Logs `logs/phase-photoform4-*.log`. Python harness only
(`nice -n 10`, timeout 60).

Read: `PHOTO-INTAKE.md` (47 lines, §5 Stage-3 with R08 `r08rev`
and R11 `r11rev` pointers verbatim), `OUTCOME-AUDIT.md` R26 row
verbatim (pending-build wording), `GUIDE22-AUDIT.md` (protocol
`2-B1c` pending row wording for consistency), `PHOTOFORM3-AUDIT.md`
(method/tokens).

## Verbatim outcome mapping — added field → source

| Added field (§5, after R11 pointer) | Source doc | Verbatim source text |
|---|---|---|
| R09-split next-step (R26, B1-split R09-only, after R11) | `OUTCOME-AUDIT.md` R26 | class `(B1-split R09-only)`; sequence-gated after R11 (sequence R08→R11→R09) |
| `r09rev` + `out/Mu-a71-boot-r09rev.img` pending-build | `OUTCOME-AUDIT.md` R26 | "`out/Mu-a71-boot-r09rev.img` — pending-build (R09FD3 STOP NEGATIVE, no FD/img; no size/sha claimed; …)" |
| pending-build short wording | `OUTCOME-AUDIT.md` R26 (short form) | `pending-build (R09FD3 STOP NEGATIVE, no FD/img; no size/sha claimed)` |
| `flash-gated-on-B1-photo-sequence only` gate | `OUTCOME-AUDIT.md` R26 | "flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09; …)" |

Consistency: `GUIDE22-AUDIT.md` `2-B1c` row carries same R26
wording: pending-build/feed-blocked, no size/sha claimed,
`flash-gated-on-B1-photo-sequence (R08→R11→R09)`.

Added line (line 48):
`- R09-split next-step (R26, B1-split R09-only, after R11):`
`` `r09rev` pending-build — ``
`` `out/Mu-a71-boot-r09rev.img` pending-build (R09FD3 STOP NEGATIVE, no FD/img; no size/sha claimed), flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09); record: ____ ``

## Harness / seed / logs

- Legacy `scripts/test-photoform.py` (unmodified): post rc0 PASS
  (`logs/phase-photoform4-post-photoform.log`); lines 48 ≤ 50.
- Legacy `scripts/test-photoform2.py` (unmodified): post rc0 PASS
  (`logs/phase-photoform4-post-photoform2.log`); lines 48 ≤ 55.
- Legacy `scripts/test-photoform3.py` (unmodified): post rc0 PASS
  (`logs/phase-photoform4-post-photoform3.log`); lines 48 ≤ 52.
- New `scripts/test-photoform4.py` (stdlib only): tokens
  `r09rev`, `R26`, `B1-split R09-only`, `pending-build`,
  `R09FD3 STOP NEGATIVE, no FD/img; no size/sha claimed`,
  `flash-gated-on-B1-photo-sequence`,
  `out/Mu-a71-boot-r09rev.img`, `R08→R11→R09`, lines ≤52.
  Normal run rc0 PASS (`logs/phase-photoform4-new.log`).
- Seed `--seed`: copies intake to `tmp/phase-photoform4/`, strips
  every `r09rev` token in tmp copy, verify FAIL rc1, 2 checks failed
  (`logs/phase-photoform4-seed.log`); production intake untouched.
- Cleanup: `tmp/phase-photoform4/` removed, verified absent
  (`logs/phase-photoform4-cleanup.log`: `SCRATCH_ABSENT_OK`);
  post-cleanup rerun rc0 PASS
  (`logs/phase-photoform4-postclean.log`), scratch still absent.
  Deliverables only: `PHOTO-INTAKE.md` (edited),
  `PHOTOFORM4-AUDIT.md`, `scripts/test-photoform4.py`,
  `logs/phase-photoform4-*.log`.
