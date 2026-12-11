# RUNBOOK5-AUDIT — PHONE-READY r09rev/pending consistency vs OUTCOME R26

Lane caps honoured: no emulation/QEMU, no builds, no git ops. Python
harness only (`nice -n 10`, timeout 60). Scratch only
`tmp/phase-runbook5/` (seed copy; removed, verified absent —
`logs/phase-runbook5-cleanup.log`: `SCRATCH_ABSENT_OK`).
**No edit to `PHONE-READY.md`** — no mismatch proven (see §2). Logs:
`logs/phase-runbook5-*.log`.

Inputs read: `PHONE-READY.md` (49 lines, sha256
`482cb8f76f85186b07f15e2db20dbfe15f8ecb83d2da52524f148f14148e94f5`,
same as RUNBOOK4 post-edit record), `OUTCOME-AUDIT.md` R26 row L96
verbatim, `BISECT-PROTOCOL.md` `2-B1c` row L25 via `GUIDE22-AUDIT.md`,
`PHOTO-INTAKE.md` Stage-3 snapshot (48 lines at read and at final
`wc -l`; L48 R09 line present — sibling PHOTOFORM4 line, snapshot
only, not edited or asserted stable here), `RUNBOOK4-AUDIT.md`
(pointer line at step 4).

## 1. Census — `PHONE-READY.md` (`logs/phase-runbook5-census.log`)

49 lines. Token counts: `r09rev` 0, `r11rev` 0, `r08rev` 0,
`Mu-a71-boot-r09rev.img` 0, `Mu-a71-boot-r11rev.img` 0,
`Mu-a71-boot-r08rev.img` 0, `Mu-a71-boot-memmaprev.img` 0,
`memmaprev` 0, `pending-build` 0, `Mu-a71-boot-bisect.img` 1,
`boot11` 1 (L14, prohibitive rule only). Literal `B1` substring x2,
both inside the AP filename at L44 (`...XXSBDXB1...` twice) — B1-branch
mentions: 0.

Source wording checked against:

- OUTCOME R26 (L96): `` `out/Mu-a71-boot-r09rev.img` — pending-build
  (R09FD3 STOP NEGATIVE, no FD/img; no size/sha claimed; R09SPEC
  V-R09only expect 87 desc, Heap 2/1); flash-gated-on-B1-photo-sequence
  only (sequence R08→R11→R09; …) ``, oversize cell `pending-build
  (size/sha pending-build, fit NOT claimed)`.
- Protocol `2-B1c` (BISECT-PROTOCOL L25, GUIDE22): `2-B1c — r09rev
  B1-split R09-only (only on B1 photo sequence after r11rev split;
  **asset only, not a fix**; pending-build/feed-blocked — R09FD3 STOP
  NEGATIVE, no FD/img, no size/sha claimed; flash gated on B1 photo
  sequence only, flash-gated-on-B1-photo-sequence (R08→R11→R09),
  sequence-gated after r11rev, not immediate next flash)` |
  `out/Mu-a71-boot-r09rev.img` | pending-build | pending-build
  (no sha claimed).

## 2. Claim table — every asset / B-branch mention vs R26 / `2-B1c`

Mismatch definition (task): PHONE-READY states/implies r09rev asset
present/flashable, OR lists a B1 sequence omitting pending state
where present-tense expected.

| PHONE-READY mention | vs R26 / `2-B1c` | Verdict |
|---|---|---|
| L4 `FD2 first.`; L31 ``heimdall flash --BOOT out/Mu-a71-boot-bisect.img`` (only flash command named, L27–31 agent list) | Bisect is the FD2 first asset; R26/`2-B1c` r09rev is a later B1-sequence asset, pending-build, not immediate next flash. No r09rev named present/flashable. | No mismatch |
| L14 `do not reflash boot10/boot11 just to recreate Stage 0` | Prohibitive Stage-0 rule only; no boot11/memmaprev/B1 flash instruction given. | No mismatch |
| L32–35 step 4: phone boots after flash, photograph full screen, `Fill PHOTO-INTAKE.md (one form per flash + boot) and send it with the photo.` (RUNBOOK4 pointer, step 4) | Photo+form step routes intake to PHOTO-INTAKE Stage-3, where B1/R08/R11/R09 sub-branches live (snapshot L44–48, incl. L48 r09rev `pending-build`). PHONE-READY names no next flash after the photo. | No mismatch |
| L36–42 STOP rules, hung power-off | Size gate `img size must be ≤ BOOT size else STOP` present; no r09rev size/sha claimed anywhere. | No mismatch |
| L43–49 AP tarball `It is not present locally yet; until it arrives…` | Absent-asset pattern already stated correctly for AP; no analogous present-tense claim made for r09rev (it is not mentioned at all). | No mismatch |
| Absent: `r09rev`/`r11rev`/`r08rev`/`memmaprev`/`B1`-branch/`pending-build` x0 (census §1) | R26/`2-B1c` require pending-build + sequence-gating **where r09rev is presented as a flashable/next asset**. It is never presented in PHONE-READY. | No mismatch |

**Flow scope (absence = NOT mismatch):** L1 `# Phone ready — one page,
phone steps only`; L4 `FD2 first.`; the single agent flash is the
bisect img (L31); step 4 ends at boot-photo + PHOTO-INTAKE form
(L32–35); then STOP rules, power-off, stock-restore note (L36–49).
The runbook flow ends at the bisect (FD2) flash/photo stage — before
memmaprev and before any B1-split sequence — so there is no B1
sequence listed omitting pending state, and no present-tense r09rev
expectation outstanding. **Fix: none. `PHONE-READY.md` unedited**
(49 lines, sha256 unchanged above).

## 3. Harnesses

| Run | Result | Log |
|---|---|---|
| `scripts/test-runbook.py` | PASS rc0, 42/42 | `logs/phase-runbook5-old-runbook.log` |
| `scripts/test-runbook3.py` | PASS rc0, 15/15 | `logs/phase-runbook5-old-runbook3.log` |
| `scripts/test-runbook4.py` | PASS rc0, 8/8 | `logs/phase-runbook5-old-runbook4.log` |
| `scripts/test-runbook5.py` (new) | PASS rc0, 11/11 — Download buttons verbatim (`Volume Down + Power`, `~10 s`, `VolDn+Power`, `for 10 seconds`, blue Download screen), bisect flow-scope token, lines 49 ≤52, source tokens | `logs/phase-runbook5-harness.log` |
| `scripts/test-runbook5.py --seed` | FAIL rc1 as required, 10 pass / 2 fail (button tokens flipped to `Volume Up` in `tmp/phase-runbook5/seed-PHONE-READY.md`; production untouched; seed copy removed by harness) | `logs/phase-runbook5-seed.log` |
| post-cleanup `scripts/test-runbook5.py` | PASS rc0, 11/11 | `logs/phase-runbook5-harness-postclean.log` |

## 4. Cleanup / deliverables

Scratch `tmp/phase-runbook5/` removed, verified absent after
post-cleanup rerun (`logs/phase-runbook5-cleanup.log`).
Deliverables only: `RUNBOOK5-AUDIT.md` (this),
`scripts/test-runbook5.py`, `logs/phase-runbook5-*.log`.
`PHONE-READY.md` not edited (no proven mismatch).
