# ASSETS166 audit — disk + out/ assets snapshot #166 (report only)

Lane ASSETS166. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets166/` (removed at end, verified absent).
Logs: `logs/phase-assets166-*.log`. Harness: `scripts/test-assets166.py`.

Sources read: `ASSETS165-AUDIT.md` (DF 7800680448->7799042048, HEAD start 178e7745 end 178e7745 PUSH226 may land, HEAD full as found 178e77456dd6293acb52d7cb56d6aca2bd24464a),
`TMPIMAGE173-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE173-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00),
`STATUS136-AUDIT.md` sibling snapshot-or-absent (`STATUS136-AUDIT.md` PRESENT at start+end snapshots (48360 B), DF 7801589760 start / 7801315328 end there).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets166-snapshot.log`, rc0, scratch `tmp/phase-assets166/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets166-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets166-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T07:27:44.366270+02:00 start, 2026-12-12T07:27:46.869553+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS165: TMPIMAGE173-AUDIT.md ABSENT at start+end snapshots; STATUS136-AUDIT.md was ABSENT ASSETS165, now PRESENT at start+end snapshots (48360 B); ASSETS165-AUDIT.md was ABSENT ASSETS165, now PRESENT at start+end snapshots (17989 B); PUSH227-AUDIT.md ABSENT at start+end snapshots; PUSH226-AUDIT.md PRESENT at start+end snapshots (4420 B); RELEASE143-AUDIT.md PRESENT at start+end snapshots (27063 B); HEAD brief-expected token 178e7745 (full 178e77456dd6293acb52d7cb56d6aca2bd24464a) -> start snapshot actual full 9a483dfe1cec786fc26dc355e25907ff7e03d99b (token 9a483dfe), end snapshot actual same 9a483df unchanged (PUSH227 may land note; PUSH226 record commit landed before this lane, 178e7745 now parent). End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM hours/seconds rounding only; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS165/TMPIMAGE173/STATUS136; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets166-snapshot.log`):
DF_FREE 7790510080

Arithmetic: 7790510080-7441920000=348590080
Arithmetic: 7790473216-7790510080=-36864
Arithmetic: 7790473216-7441920000=348553216
Arithmetic: 7790510080-7800680448=-10170368
Arithmetic: 7790510080-7799042048=-8531968
Arithmetic: 7790510080-7801466880=-10956800
Arithmetic: 7790510080-7804329984=-13819904
Arithmetic: 7790510080-7810478080=-19968000
Arithmetic: 7790510080-7809806336=-19296256
Arithmetic: 7790510080-7805325312=-14815232
Arithmetic: 7790510080-7800160256=-9650176
Arithmetic: 7790510080-7801589760=-11079680
Arithmetic: 7790510080-7801315328=-10805248
Arithmetic: 7790510080-7773982720=16527360
Arithmetic: 7790510080-7805583360=-15073280
Arithmetic: 356787644-356787644=0

| ASSETS166 now (start snapshot) | 7790510080 | — |
| ASSETS166 end snapshot | 7790473216 | -36864 |
| ASSETS166 vs ASSETS165 start baseline | 7800680448 | -10170368 |
| ASSETS166 vs ASSETS165 end baseline | 7799042048 | -8531968 |
| ASSETS166 vs ASSETS164 start baseline | 7801466880 | -10956800 |
| ASSETS166 vs ASSETS164 end baseline | 7804329984 | -13819904 |
| ASSETS166 vs ASSETS163 start baseline | 7810478080 | -19968000 |
| ASSETS166 vs ASSETS163 end baseline | 7809806336 | -19296256 |
| ASSETS166 vs TMPIMAGE171 probe baseline | 7805325312 | -14815232 |
| ASSETS166 vs TMPIMAGE172 probe baseline | 7800160256 | -9650176 |
| ASSETS166 vs STATUS136 start baseline | 7801589760 | -11079680 |
| ASSETS166 vs STATUS136 end baseline | 7801315328 | -10805248 |
| ASSETS166 vs STATUS135 start baseline | 7773982720 | 16527360 |
| ASSETS166 vs STATUS135 end baseline | 7805583360 | -15073280 |
| Build gate | 7441920000 | 348590080 margin now |

Gate verdict: live free 7790510080 B ≥ 7441920000 B build gate — PASS, margin +348590080 B. Vs ASSETS165 start 7800680448: -10170368 B (margin +358760448); vs ASSETS165 end 7799042048: -8531968 B (margin +357122048); vs ASSETS164 start 7801466880: -10956800 B (margin +359546880); vs ASSETS164 end 7804329984: -13819904 B (margin +362409984); vs ASSETS163 start 7810478080: -19968000 B (margin +368558080); vs ASSETS163 end 7809806336: -19296256 B (margin +367886336); vs TMPIMAGE171 probe 7805325312: -14815232 B (margin +363405312); vs TMPIMAGE172 probe 7800160256: -9650176 B (margin +358240256); vs STATUS136 start 7801589760: -11079680 B (margin +359669760); vs STATUS136 end 7801315328: -10805248 B (margin +359395328); vs STATUS135 start 7773982720: 16527360 B (margin +332062720); vs STATUS135 end 7805583360: -15073280 B (margin +363663360). STATUS136 `STATUS136-AUDIT.md` PRESENT at start+end snapshots (48360 B); TMPIMAGE173 `TMPIMAGE173-AUDIT.md` ABSENT at start+end snapshots; ASSETS165 `ASSETS165-AUDIT.md` PRESENT at start+end snapshots (17989 B).

All baselines margins: ASSETS165 start baseline +358760448, ASSETS165 end baseline +357122048, ASSETS164 start baseline +359546880, ASSETS164 end baseline +362409984, ASSETS163 start baseline +368558080, ASSETS163 end baseline +367886336, TMPIMAGE171 probe baseline +363405312, TMPIMAGE172 probe baseline +358240256, STATUS136 start baseline +359669760, STATUS136 end baseline +359395328, STATUS135 start baseline +332062720, STATUS135 end baseline +363663360; this lane start +348590080; this lane end +348553216 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7790510080 -> 7790473216 -36864 B, still PASS margin +348553216 B end. DF volatile, re-measure live before any build.

Margin watch: ASSETS165 start +358760448 (~357MB) / end +357122048 (~357MB); ASSETS164 start +359546880 (~359MB) / end +362409984 (~362MB); margin ~357MB declining series — watch gate; this lane 7790510080 B start / 7790473216 B end, watch gate. Note start point 7790510080 comparisons: vs 165 start -10170368 B, vs 165 end -8531968 B, vs STATUS136 start -11079680 B; within-lane delta -36864 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets166-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS165 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE173/STATUS136/ASSETS165 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE172. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets166-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS165 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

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
at this lane start 12.981/14.485/12.985h remaining (46732/52147/46746s);
at this lane end 12.981/14.485/12.984h remaining (46730/52145/46744s);
carried seconds tokens 46829/52244/46843; carried seconds tokens 46899/52314/46913;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE173 sibling (this lane — `TMPIMAGE173-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE173-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS136-AUDIT.md` sibling `STATUS136-AUDIT.md` PRESENT at start+end snapshots (48360 B).
`ASSETS165-AUDIT.md` sibling `ASSETS165-AUDIT.md` PRESENT at start+end snapshots (17989 B).

`TMPIMAGE173-AUDIT.md` ABSENT at start+end snapshots
`STATUS136-AUDIT.md` PRESENT at start+end snapshots (48360 B)
`ASSETS165-AUDIT.md` PRESENT at start+end snapshots (17989 B)
`TMPIMAGE172-AUDIT.md` PRESENT at start+end snapshots (21644 B)
`PUSH227-AUDIT.md` ABSENT at start+end snapshots
`PUSH226-AUDIT.md` PRESENT at start+end snapshots (4420 B)
`TMPIMAGE171-AUDIT.md` PRESENT at start+end snapshots (20731 B)
`STATUS135-AUDIT.md` PRESENT at start+end snapshots (42122 B)
`PUSH225-AUDIT.md` PRESENT at start+end snapshots (4322 B)
`HEALTH163-AUDIT.md` PRESENT at start+end snapshots (21359 B)
`RELEASE142-AUDIT.md` PRESENT at start+end snapshots (27078 B)
`RELEASE143-AUDIT.md` PRESENT at start+end snapshots (27063 B)
`ASSETS166-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 178e77456dd6293acb52d7cb56d6aca2bd24464a per brief/ASSETS165 (`178e77456dd6293acb52d7cb56d6aca2bd24464a`, token form as found `178e7745`) (PUSH227 may land) — live HEAD at start snapshot 9a483dfe1cec786fc26dc355e25907ff7e03d99b (token 9a483dfe, short 9a483df), unchanged at end snapshot 9a483dfe:
  parent of start HEAD 178e77456dd6293acb52d7cb56d6aca2bd24464a token 178e7745, grandparent 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 token 74dc6b17.
  Briefed token 178e7745 is now parent at start and end HEAD; PUSH227 audit ABSENT at start+end snapshots; PUSH226 audit PRESENT at start+end snapshots; PUSH227 may land (record commit may land after push226 record commit).
  `PUSH227-AUDIT.md` `PUSH227-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH226-AUDIT.md` `PUSH226-AUDIT.md` PRESENT at start+end snapshots (4420 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets166-snapshot.log`): HEAD_SHORT 9a483df, token 9a483dfe, token 9a483df, token 178e7745, token 178e774, token 74dc6b17, token 74dc6b1, HEAD_FULL `9a483dfe1cec786fc26dc355e25907ff7e03d99b`, parent `178e77456dd6293acb52d7cb56d6aca2bd24464a` (token 178e7745, short 178e774), grandparent `74dc6b17baab25dfb168ef098eaaa00c2b8c5807` (token 74dc6b17, short 74dc6b1), subject `work: push226 record, status133, release127, health153, assets140, tmpimage128`.

- Recorded end snapshot (`logs/phase-assets166-snapshot-end.log`): HEAD_SHORT 9a483df, token 9a483dfe, token 9a483df, token 178e7745, token 178e774, token 74dc6b17, token 74dc6b1, HEAD_FULL `9a483dfe1cec786fc26dc355e25907ff7e03d99b`, parent `178e77456dd6293acb52d7cb56d6aca2bd24464a` (token 178e7745), grandparent `74dc6b17baab25dfb168ef098eaaa00c2b8c5807` (token 74dc6b17), subject `work: push226 record, status133, release127, health153, assets140, tmpimage128`. HEAD UNCHANGED between formal start and end snapshots (9a483dfe at start and end; PUSH227 may land):

ANC0 9a483dfe1cec786fc26dc355e25907ff7e03d99b 178e77456dd6293acb52d7cb56d6aca2bd24464a work: push226 record, status133, release127, health153, assets140, tmpimage128
ANC1 178e77456dd6293acb52d7cb56d6aca2bd24464a 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 work: push225 record, status132, release126, health152, assets139, tmpimage127
ANC2 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 work: push224 record, status131, release125, health151, assets138, tmpimage126

- HEAD actual: 9a483dfe at start snapshot and 9a483dfe at end snapshot — start full 9a483dfe1cec786fc26dc355e25907ff7e03d99b verified above; end full 9a483dfe1cec786fc26dc355e25907ff7e03d99b verified above; tokens 9a483dfe1cec786fc26dc355e25907ff7e03d99b, 9a483dfe, 9a483df, 178e77456dd6293acb52d7cb56d6aca2bd24464a, 178e7745, 178e774, 74dc6b17baab25dfb168ef098eaaa00c2b8c5807, 74dc6b17, 74dc6b1, ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8, ec580bf3, ec580bf, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a carried; briefed token 178e7745 carried.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH227 record bundle lands after end snapshot it will show there.

PUSH227 may land note: `PUSH227-AUDIT.md` ABSENT at start+end snapshots; `PUSH226-AUDIT.md` `PUSH226-AUDIT.md` PRESENT at start+end snapshots (4420 B); PUSH227 record commit not yet separate audit at end snapshot (HEAD now 9a483dfe1cec786fc26dc355e25907ff7e03d99b full as found, briefed 178e77456dd6293acb52d7cb56d6aca2bd24464a token 178e7745 is parent). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (178e7745 briefed HEAD/parent, 9a483dfe actual HEAD start/end, parent and ancestor chain + full forms).

PUSH227 may land note carried for continuity.
PUSH226 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets166.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7790510080`, gate 7441920000 + margin 348590080 + arithmetic 7790510080-7441920000=348590080 + PASS, end DF 7790473216 delta -36864 + arithmetic 7790473216-7790510080=-36864 + end margin 348553216, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 9a483dfe1cec786fc26dc355e25907ff7e03d99b full HEAD actual token + 9a483dfe token + 9a483df token + 178e77456dd6293acb52d7cb56d6aca2bd24464a briefed/parent token + 178e7745 token + 178e774 token + 74dc6b17 token + 74dc6b1 token + ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 token + ec580bf3 token + ec580bf token + 178e7745 token form as found, PUSH227 may land + PUSH226 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets166-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets166/seed-audit.md`, df token flipped DF_FREE 7790510080 to DF_FREE 7790510081, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets166-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets166-harness-postclean.log`), seed FAIL (`logs/phase-assets166-seed-postclean.log`), scratch absent verified (`logs/phase-assets166-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets166-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets166.py`, `logs/phase-assets166-*.log`.
