# ASSETS167 audit — disk + out/ assets snapshot #167 (report only)

Lane ASSETS167. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets167/` (removed at end, verified absent).
Logs: `logs/phase-assets167-*.log`. Harness: `scripts/test-assets167.py`.

Sources read: `ASSETS166-AUDIT.md` (DF 7790510080->7790473216, HEAD start 9a483dfe end 9a483dfe PUSH227 may land, HEAD full as found 9a483dfe1cec786fc26dc355e25907ff7e03d99b),
`TMPIMAGE174-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE174-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00),
`STATUS137-AUDIT.md` sibling snapshot-or-absent (`STATUS137-AUDIT.md` PRESENT at start+end snapshots (49633 B)).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets167-snapshot.log`, rc0, scratch `tmp/phase-assets167/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets167-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets167-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T07:29:44.445519+02:00 start, 2026-12-12T07:29:48.635154+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS166: TMPIMAGE174-AUDIT.md ABSENT at start+end snapshots; STATUS137-AUDIT.md was ABSENT ASSETS166, now PRESENT at start+end snapshots (49633 B); ASSETS166-AUDIT.md was ABSENT ASSETS166, now PRESENT at start+end snapshots (19013 B); PUSH228-AUDIT.md ABSENT at start+end snapshots; PUSH227-AUDIT.md was ABSENT ASSETS166, now PRESENT at start+end snapshots (4487 B); TMPIMAGE173-AUDIT.md was ABSENT ASSETS166, now PRESENT at start+end snapshots (21467 B); HEAD brief-expected token 9a483dfe (full 9a483dfe1cec786fc26dc355e25907ff7e03d99b, token form as found 9a483df) -> start snapshot actual full 9a483dfe1cec786fc26dc355e25907ff7e03d99b (token 9a483dfe), end snapshot actual same 9a483df unchanged (PUSH228 may land note; PUSH227 record commit landed before this lane, HEAD still 9a483dfe). End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM hours/seconds rounding only; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS166/TMPIMAGE174/STATUS137; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets167-snapshot.log`):
DF_FREE 7784042496

Arithmetic: 7784042496-7441920000=342122496
Arithmetic: 7783985152-7784042496=-57344
Arithmetic: 7783985152-7441920000=342065152
Arithmetic: 7784042496-7790510080=-6467584
Arithmetic: 7784042496-7790473216=-6430720
Arithmetic: 7784042496-7800680448=-16637952
Arithmetic: 7784042496-7799042048=-14999552
Arithmetic: 7784042496-7801466880=-17424384
Arithmetic: 7784042496-7804329984=-20287488
Arithmetic: 7784042496-7810478080=-26435584
Arithmetic: 7784042496-7809806336=-25763840
Arithmetic: 7784042496-7805325312=-21282816
Arithmetic: 7784042496-7800160256=-16117760
Arithmetic: 7784042496-7801589760=-17547264
Arithmetic: 7784042496-7801315328=-17272832
Arithmetic: 7784042496-7773982720=10059776
Arithmetic: 7784042496-7805583360=-21540864
Arithmetic: 356787644-356787644=0

| ASSETS167 now (start snapshot) | 7784042496 | — |
| ASSETS167 end snapshot | 7783985152 | -57344 |
| ASSETS167 vs ASSETS166 start baseline | 7790510080 | -6467584 |
| ASSETS167 vs ASSETS166 end baseline | 7790473216 | -6430720 |
| ASSETS167 vs ASSETS165 start baseline | 7800680448 | -16637952 |
| ASSETS167 vs ASSETS165 end baseline | 7799042048 | -14999552 |
| ASSETS167 vs ASSETS164 start baseline | 7801466880 | -17424384 |
| ASSETS167 vs ASSETS164 end baseline | 7804329984 | -20287488 |
| ASSETS167 vs ASSETS163 start baseline | 7810478080 | -26435584 |
| ASSETS167 vs ASSETS163 end baseline | 7809806336 | -25763840 |
| ASSETS167 vs TMPIMAGE171 probe baseline | 7805325312 | -21282816 |
| ASSETS167 vs TMPIMAGE172 probe baseline | 7800160256 | -16117760 |
| ASSETS167 vs STATUS136 start baseline | 7801589760 | -17547264 |
| ASSETS167 vs STATUS136 end baseline | 7801315328 | -17272832 |
| ASSETS167 vs STATUS135 start baseline | 7773982720 | 10059776 |
| ASSETS167 vs STATUS135 end baseline | 7805583360 | -21540864 |
| Build gate | 7441920000 | 342122496 margin now |

Gate verdict: live free 7784042496 B ≥ 7441920000 B build gate — PASS, margin +342122496 B. Vs ASSETS166 start 7790510080: -6467584 B (margin +348590080); vs ASSETS166 end 7790473216: -6430720 B (margin +348553216); vs ASSETS165 start 7800680448: -16637952 B (margin +358760448); vs ASSETS165 end 7799042048: -14999552 B (margin +357122048); vs ASSETS164 start 7801466880: -17424384 B (margin +359546880); vs ASSETS164 end 7804329984: -20287488 B (margin +362409984); vs ASSETS163 start 7810478080: -26435584 B (margin +368558080); vs ASSETS163 end 7809806336: -25763840 B (margin +367886336); vs TMPIMAGE171 probe 7805325312: -21282816 B (margin +363405312); vs TMPIMAGE172 probe 7800160256: -16117760 B (margin +358240256); vs STATUS136 start 7801589760: -17547264 B (margin +359669760); vs STATUS136 end 7801315328: -17272832 B (margin +359395328); vs STATUS135 start 7773982720: 10059776 B (margin +332062720); vs STATUS135 end 7805583360: -21540864 B (margin +363663360). STATUS137 `STATUS137-AUDIT.md` PRESENT at start+end snapshots (49633 B); TMPIMAGE174 `TMPIMAGE174-AUDIT.md` ABSENT at start+end snapshots; ASSETS166 `ASSETS166-AUDIT.md` PRESENT at start+end snapshots (19013 B).

All baselines margins: ASSETS166 start baseline +348590080, ASSETS166 end baseline +348553216, ASSETS165 start baseline +358760448, ASSETS165 end baseline +357122048, ASSETS164 start baseline +359546880, ASSETS164 end baseline +362409984, ASSETS163 start baseline +368558080, ASSETS163 end baseline +367886336, TMPIMAGE171 probe baseline +363405312, TMPIMAGE172 probe baseline +358240256, STATUS136 start baseline +359669760, STATUS136 end baseline +359395328, STATUS135 start baseline +332062720, STATUS135 end baseline +363663360; this lane start +342122496; this lane end +342065152 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7784042496 -> 7783985152 -57344 B, still PASS margin +342065152 B end. DF volatile, re-measure live before any build.

Margin watch: ASSETS166 start +348590080 (~348MB) / end +348553216 (~348MB); ASSETS165 start +358760448 (~357MB) / end +357122048 (~357MB); margin ~348MB declining series — watch gate; this lane 7784042496 B start / 7783985152 B end, watch gate. Note start point 7784042496 comparisons: vs 166 start -6467584 B, vs 166 end -6430720 B, vs STATUS136 start -17547264 B; within-lane delta -57344 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets167-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS166 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE174/STATUS137/ASSETS166 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE172. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets167-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS166 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except hours rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): TMPIMAGE171 probe 13.042/14.546/13.046; ASSETS164 start 13.028/14.532/13.031; ASSETS164 end 13.025/14.529/13.029; TMPIMAGE172 probe 13.008/14.512/13.012 (at probe window);

at ASSETS165 start 13.008/14.512/13.012h remaining;
at ASSETS165 end 13.007/14.511/13.011h remaining;
at ASSETS166 start 12.981/14.485/12.985h remaining (46732/52147/46746s);
at ASSETS166 end 12.981/14.485/12.984h remaining (46730/52145/46744s);
at this lane start 12.948/14.452/12.952h remaining (46612/52027/46626s);
at this lane end 12.947/14.451/12.951h remaining (46608/52023/46622s);
carried seconds tokens 46829/52244/46843; carried seconds tokens 46899/52314/46913;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE174 sibling (this lane — `TMPIMAGE174-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE174-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS137-AUDIT.md` sibling `STATUS137-AUDIT.md` PRESENT at start+end snapshots (49633 B).
`ASSETS166-AUDIT.md` sibling `ASSETS166-AUDIT.md` PRESENT at start+end snapshots (19013 B).

`TMPIMAGE174-AUDIT.md` ABSENT at start+end snapshots
`STATUS137-AUDIT.md` PRESENT at start+end snapshots (49633 B)
`ASSETS166-AUDIT.md` PRESENT at start+end snapshots (19013 B)
`TMPIMAGE173-AUDIT.md` PRESENT at start+end snapshots (21467 B)
`STATUS136-AUDIT.md` PRESENT at start+end snapshots (48360 B)
`PUSH228-AUDIT.md` ABSENT at start+end snapshots
`PUSH227-AUDIT.md` PRESENT at start+end snapshots (4487 B)
`PUSH226-AUDIT.md` PRESENT at start+end snapshots (4420 B)
`TMPIMAGE172-AUDIT.md` PRESENT at start+end snapshots (21644 B)
`STATUS135-AUDIT.md` PRESENT at start+end snapshots (42122 B)
`PUSH225-AUDIT.md` PRESENT at start+end snapshots (4322 B)
`HEALTH163-AUDIT.md` PRESENT at start+end snapshots (21359 B)
`RELEASE142-AUDIT.md` PRESENT at start+end snapshots (27078 B)
`RELEASE143-AUDIT.md` PRESENT at start+end snapshots (27063 B)
`ASSETS167-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 9a483dfe1cec786fc26dc355e25907ff7e03d99b per brief/ASSETS166 (`9a483dfe1cec786fc26dc355e25907ff7e03d99b`, token form as found `9a483df`) (PUSH228 may land) — live HEAD at start snapshot 9a483dfe1cec786fc26dc355e25907ff7e03d99b (token 9a483dfe, short 9a483df), unchanged at end snapshot 9a483df:
  briefed token 9a483dfe is still HEAD at start and end; parent 178e77456dd6293acb52d7cb56d6aca2bd24464a token 178e7745, grandparent 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 token 74dc6b17.
  PUSH228 audit ABSENT at start+end snapshots; PUSH227 audit PRESENT at start+end snapshots; PUSH228 may land (record commit may land after push227 record commit).
  `PUSH228-AUDIT.md` `PUSH228-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH227-AUDIT.md` `PUSH227-AUDIT.md` PRESENT at start+end snapshots (4487 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets167-snapshot.log`): HEAD_SHORT 9a483df, token 9a483dfe, token 9a483df, token 178e7745, token 178e774, token 74dc6b17, token 74dc6b1, HEAD_FULL `9a483dfe1cec786fc26dc355e25907ff7e03d99b`, parent `178e77456dd6293acb52d7cb56d6aca2bd24464a` (token 178e7745, short 178e774), grandparent `74dc6b17baab25dfb168ef098eaaa00c2b8c5807` (token 74dc6b17, short 74dc6b1), subject `work: push226 record, status133, release127, health153, assets140, tmpimage128`.

- Recorded end snapshot (`logs/phase-assets167-snapshot-end.log`): HEAD_SHORT 9a483df, token 9a483dfe, token 9a483df, token 178e7745, token 178e774, token 74dc6b17, token 74dc6b1, HEAD_FULL `9a483dfe1cec786fc26dc355e25907ff7e03d99b`, parent `178e77456dd6293acb52d7cb56d6aca2bd24464a` (token 178e7745), grandparent `74dc6b17baab25dfb168ef098eaaa00c2b8c5807` (token 74dc6b17), subject `work: push226 record, status133, release127, health153, assets140, tmpimage128`. HEAD UNCHANGED between formal start and end snapshots (9a483dfe at start and end; PUSH228 may land):

ANC0 9a483dfe1cec786fc26dc355e25907ff7e03d99b 178e77456dd6293acb52d7cb56d6aca2bd24464a work: push226 record, status133, release127, health153, assets140, tmpimage128
ANC1 178e77456dd6293acb52d7cb56d6aca2bd24464a 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 work: push225 record, status132, release126, health152, assets139, tmpimage127
ANC2 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 work: push224 record, status131, release125, health151, assets138, tmpimage126

- HEAD actual: 9a483dfe at start snapshot and 9a483dfe at end snapshot — start full 9a483dfe1cec786fc26dc355e25907ff7e03d99b verified above; end full 9a483dfe1cec786fc26dc355e25907ff7e03d99b verified above; tokens 9a483dfe1cec786fc26dc355e25907ff7e03d99b, 9a483dfe, 9a483df, 178e77456dd6293acb52d7cb56d6aca2bd24464a, 178e7745, 178e774, 74dc6b17baab25dfb168ef098eaaa00c2b8c5807, 74dc6b17, 74dc6b1, ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8, ec580bf3, ec580bf, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a carried; briefed token 9a483dfe carried.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH228 record bundle lands after end snapshot it will show there.

PUSH228 may land note: `PUSH228-AUDIT.md` ABSENT at start+end snapshots; `PUSH227-AUDIT.md` `PUSH227-AUDIT.md` PRESENT at start+end snapshots (4487 B); PUSH228 record commit not yet separate audit at end snapshot (HEAD now 9a483dfe1cec786fc26dc355e25907ff7e03d99b full as found, briefed 9a483dfe1cec786fc26dc355e25907ff7e03d99b token form as found 9a483df is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (9a483df token form as found briefed HEAD, 9a483dfe actual HEAD start/end, parent and ancestor chain + full forms).

PUSH228 may land note carried for continuity.
PUSH227 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets167.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7784042496`, gate 7441920000 + margin 342122496 + arithmetic 7784042496-7441920000=342122496 + PASS, end DF 7783985152 delta -57344 + arithmetic 7783985152-7784042496=-57344 + end margin 342065152, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 9a483dfe1cec786fc26dc355e25907ff7e03d99b full HEAD actual token + 9a483dfe token + 9a483df token + 178e77456dd6293acb52d7cb56d6aca2bd24464a briefed/parent token + 178e7745 token + 178e774 token + 74dc6b17 token + 74dc6b1 token + ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 token + ec580bf3 token + ec580bf token + 9a483df token form as found, PUSH228 may land + PUSH227 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets167-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets167/seed-audit.md`, df token flipped DF_FREE 7784042496 to DF_FREE 7784042497, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets167-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets167-harness-postclean.log`), seed FAIL (`logs/phase-assets167-seed-postclean.log`), scratch absent verified (`logs/phase-assets167-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets167-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets167.py`, `logs/phase-assets167-*.log`.
