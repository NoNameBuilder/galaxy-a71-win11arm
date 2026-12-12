# ASSETS169 audit — disk + out/ assets snapshot #169 (report only)

Lane ASSETS169. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets169/` (removed at end, verified absent).
Logs: `logs/phase-assets169-*.log`. Harness: `scripts/test-assets169.py`.

Sources read: `ASSETS168-AUDIT.md` (DF 7778562048->7778308096, HEAD 67187280 PUSH228),
`TMPIMAGE176-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE176-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00),
`STATUS138-AUDIT.md` sibling snapshot-or-absent (`STATUS138-AUDIT.md` ABSENT at start+end snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets169-snapshot.log`, rc0, scratch `tmp/phase-assets169/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets169-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets169-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T07:32:05.036335+02:00 start, 2026-12-12T07:32:07.316546+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS168: TMPIMAGE176-AUDIT.md ABSENT at start+end snapshots; STATUS138-AUDIT.md ABSENT at start+end snapshots; ASSETS168-AUDIT.md was ABSENT ASSETS168, now PRESENT at start+end snapshots (20983 B); TMPIMAGE175-AUDIT.md was ABSENT ASSETS168, now PRESENT at start+end snapshots (21650 B); STATUS137-AUDIT.md was PRESENT ASSETS168 (49684 B), now PRESENT at start+end snapshots (49684 B); PUSH229-AUDIT.md ABSENT at start+end snapshots; PUSH228-AUDIT.md was ABSENT at ASSETS168 start / PRESENT at ASSETS168 end (4451 B), now PRESENT at start+end snapshots (4451 B); PUSH227-AUDIT.md PRESENT at start+end snapshots (4487 B); HEAD brief-expected token 67187280 (full 67187280a58b5349dda8b4e67b6e7c73b024ab10, token form as found 6718728) -> start snapshot actual full 67187280a58b5349dda8b4e67b6e7c73b024ab10 (token 67187280), end snapshot actual same 6718728 unchanged (PUSH229 may land note; PUSH228 record commit landed before this lane, HEAD still 67187280). End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM hours/seconds rounding only; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS168/TMPIMAGE176/STATUS138; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets169-snapshot.log`):
DF_FREE 7774556160

Arithmetic: 7774556160-7441920000=332636160
Arithmetic: 7778258944-7774556160=3702784
Arithmetic: 7778258944-7441920000=336338944
Arithmetic: 7774556160-7778562048=-4005888
Arithmetic: 7774556160-7778308096=-3751936
Arithmetic: 7774556160-7784042496=-9486336
Arithmetic: 7774556160-7783985152=-9428992
Arithmetic: 7774556160-7790510080=-15953920
Arithmetic: 7774556160-7790473216=-15917056
Arithmetic: 7774556160-7800680448=-26124288
Arithmetic: 7774556160-7799042048=-24485888
Arithmetic: 7774556160-7801466880=-26910720
Arithmetic: 7774556160-7804329984=-29773824
Arithmetic: 7774556160-7810478080=-35921920
Arithmetic: 7774556160-7809806336=-35250176
Arithmetic: 7774556160-7805325312=-30769152
Arithmetic: 7774556160-7800160256=-25604096
Arithmetic: 7774556160-7801589760=-27033600
Arithmetic: 7774556160-7801315328=-26759168
Arithmetic: 7774556160-7773982720=573440
Arithmetic: 7774556160-7805583360=-31027200
Arithmetic: 356787644-356787644=0

| ASSETS169 now (start snapshot) | 7774556160 | — |
| ASSETS169 end snapshot | 7778258944 | 3702784 |
| ASSETS169 vs ASSETS168 start baseline | 7778562048 | -4005888 |
| ASSETS169 vs ASSETS168 end baseline | 7778308096 | -3751936 |
| ASSETS169 vs ASSETS167 start baseline | 7784042496 | -9486336 |
| ASSETS169 vs ASSETS167 end baseline | 7783985152 | -9428992 |
| ASSETS169 vs ASSETS166 start baseline | 7790510080 | -15953920 |
| ASSETS169 vs ASSETS166 end baseline | 7790473216 | -15917056 |
| ASSETS169 vs ASSETS165 start baseline | 7800680448 | -26124288 |
| ASSETS169 vs ASSETS165 end baseline | 7799042048 | -24485888 |
| ASSETS169 vs ASSETS164 start baseline | 7801466880 | -26910720 |
| ASSETS169 vs ASSETS164 end baseline | 7804329984 | -29773824 |
| ASSETS169 vs ASSETS163 start baseline | 7810478080 | -35921920 |
| ASSETS169 vs ASSETS163 end baseline | 7809806336 | -35250176 |
| ASSETS169 vs TMPIMAGE171 probe baseline | 7805325312 | -30769152 |
| ASSETS169 vs TMPIMAGE172 probe baseline | 7800160256 | -25604096 |
| ASSETS169 vs STATUS136 start baseline | 7801589760 | -27033600 |
| ASSETS169 vs STATUS136 end baseline | 7801315328 | -26759168 |
| ASSETS169 vs STATUS135 start baseline | 7773982720 | 573440 |
| ASSETS169 vs STATUS135 end baseline | 7805583360 | -31027200 |
| Build gate | 7441920000 | 332636160 margin now |

Gate verdict: live free 7774556160 B ≥ 7441920000 B build gate — PASS, margin +332636160 B. Vs ASSETS168 start 7778562048: -4005888 B (margin +336642048); vs ASSETS168 end 7778308096: -3751936 B (margin +336388096); vs ASSETS167 start 7784042496: -9486336 B (margin +342122496); vs ASSETS167 end 7783985152: -9428992 B (margin +342065152); vs ASSETS166 start 7790510080: -15953920 B (margin +348590080); vs ASSETS166 end 7790473216: -15917056 B (margin +348553216); vs ASSETS165 start 7800680448: -26124288 B (margin +358760448); vs ASSETS165 end 7799042048: -24485888 B (margin +357122048); vs ASSETS164 start 7801466880: -26910720 B (margin +359546880); vs ASSETS164 end 7804329984: -29773824 B (margin +362409984); vs ASSETS163 start 7810478080: -35921920 B (margin +368558080); vs ASSETS163 end 7809806336: -35250176 B (margin +367886336); vs TMPIMAGE171 probe 7805325312: -30769152 B (margin +363405312); vs TMPIMAGE172 probe 7800160256: -25604096 B (margin +358240256); vs STATUS136 start 7801589760: -27033600 B (margin +359669760); vs STATUS136 end 7801315328: -26759168 B (margin +359395328); vs STATUS135 start 7773982720: 573440 B (margin +332062720); vs STATUS135 end 7805583360: -31027200 B (margin +363663360). STATUS138 `STATUS138-AUDIT.md` ABSENT at start+end snapshots; TMPIMAGE176 `TMPIMAGE176-AUDIT.md` ABSENT at start+end snapshots; ASSETS168 `ASSETS168-AUDIT.md` PRESENT at start+end snapshots (20983 B).

All baselines margins: ASSETS168 start baseline +336642048, ASSETS168 end baseline +336388096, ASSETS167 start baseline +342122496, ASSETS167 end baseline +342065152, ASSETS166 start baseline +348590080, ASSETS166 end baseline +348553216, ASSETS165 start baseline +358760448, ASSETS165 end baseline +357122048, ASSETS164 start baseline +359546880, ASSETS164 end baseline +362409984, ASSETS163 start baseline +368558080, ASSETS163 end baseline +367886336, TMPIMAGE171 probe baseline +363405312, TMPIMAGE172 probe baseline +358240256, STATUS136 start baseline +359669760, STATUS136 end baseline +359395328, STATUS135 start baseline +332062720, STATUS135 end baseline +363663360; this lane start +332636160; this lane end +336338944 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7774556160 -> 7778258944 3702784 B, still PASS margin +336338944 B end. DF volatile, re-measure live before any build.

Margin watch: ASSETS168 start +336642048 (~336MB) / end +336388096 (~336MB); ASSETS167 start +342122496 (~342MB) / end +342065152 (~342MB); ASSETS166 start +348590080 (~348MB) / end +348553216 (~348MB); margin ~336MB declining series — watch gate; this lane 7774556160 B start / 7778258944 B end, watch gate. Note start point 7774556160 comparisons: vs 168 start -4005888 B, vs 168 end -3751936 B, vs STATUS136 start -27033600 B; within-lane delta 3702784 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets169-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS168 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE176/STATUS138/ASSETS168 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE172. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets169-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS168 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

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
at ASSETS167 start 12.948/14.452/12.952h remaining (46612/52027/46626s);
at ASSETS167 end 12.947/14.451/12.951h remaining (46608/52023/46622s);
at ASSETS168 start 12.926/14.430/12.930h remaining (46534/51949/46548s);
at ASSETS168 end 12.925/14.429/12.929h remaining (46531/51946/46545s);
at this lane start 12.909/14.413/12.912h remaining (46471/51886/46485s);
at this lane end 12.908/14.412/12.912h remaining (46469/51884/46483s);
carried seconds tokens 46829/52244/46843; carried seconds tokens 46899/52314/46913;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE176 sibling (this lane — `TMPIMAGE176-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE176-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS138-AUDIT.md` sibling `STATUS138-AUDIT.md` ABSENT at start+end snapshots.
`ASSETS168-AUDIT.md` sibling `ASSETS168-AUDIT.md` PRESENT at start+end snapshots (20983 B).

`TMPIMAGE176-AUDIT.md` ABSENT at start+end snapshots
`STATUS138-AUDIT.md` ABSENT at start+end snapshots
`ASSETS168-AUDIT.md` PRESENT at start+end snapshots (20983 B)
`TMPIMAGE175-AUDIT.md` PRESENT at start+end snapshots (21650 B)
`PUSH229-AUDIT.md` ABSENT at start+end snapshots
`PUSH228-AUDIT.md` PRESENT at start+end snapshots (4451 B)
`ASSETS169-AUDIT.md` ABSENT at start+end snapshots
`TMPIMAGE174-AUDIT.md` PRESENT at start+end snapshots (21589 B)
`STATUS137-AUDIT.md` PRESENT at start+end snapshots (49684 B)
`PUSH227-AUDIT.md` PRESENT at start+end snapshots (4487 B)
`PUSH226-AUDIT.md` PRESENT at start+end snapshots (4420 B)
`TMPIMAGE173-AUDIT.md` PRESENT at start+end snapshots (21467 B)
`STATUS136-AUDIT.md` PRESENT at start+end snapshots (48360 B)
`TMPIMAGE172-AUDIT.md` PRESENT at start+end snapshots (21644 B)
`STATUS135-AUDIT.md` PRESENT at start+end snapshots (42122 B)
`PUSH225-AUDIT.md` PRESENT at start+end snapshots (4322 B)
`HEALTH163-AUDIT.md` PRESENT at start+end snapshots (21359 B)
`RELEASE142-AUDIT.md` PRESENT at start+end snapshots (27078 B)
`RELEASE143-AUDIT.md` PRESENT at start+end snapshots (27063 B)

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 67187280a58b5349dda8b4e67b6e7c73b024ab10 per brief/ASSETS168 (`67187280a58b5349dda8b4e67b6e7c73b024ab10`, token form as found `6718728`) (PUSH229 may land) — live HEAD at start snapshot 67187280a58b5349dda8b4e67b6e7c73b024ab10 (token 67187280, short 6718728), unchanged at end snapshot 6718728:
  briefed token 67187280 is HEAD at start and end; parent 9a483dfe1cec786fc26dc355e25907ff7e03d99b token 9a483dfe, grandparent 178e77456dd6293acb52d7cb56d6aca2bd24464a token 178e7745.
  PUSH229 audit ABSENT at start+end snapshots; PUSH228 audit PRESENT at start+end snapshots; PUSH229 may land (record commit may land after push229 record audit).
  `PUSH229-AUDIT.md` `PUSH229-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH228-AUDIT.md` `PUSH228-AUDIT.md` PRESENT at start+end snapshots (4451 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets169-snapshot.log`): HEAD_SHORT 6718728, token 67187280, token 6718728, token 9a483dfe, token 9a483df, token 178e7745, token 178e774, token 74dc6b17, token 74dc6b1, HEAD_FULL `67187280a58b5349dda8b4e67b6e7c73b024ab10`, parent `9a483dfe1cec786fc26dc355e25907ff7e03d99b` (token 9a483dfe, short 9a483df), grandparent `178e77456dd6293acb52d7cb56d6aca2bd24464a` (token 178e7745, short 178e774), subject `work: push227 record, status134, release128, health154, assets141, tmpimage129`.

- Recorded end snapshot (`logs/phase-assets169-snapshot-end.log`): HEAD_SHORT 6718728, token 67187280, token 6718728, token 9a483dfe, token 9a483df, token 178e7745, token 178e774, token 74dc6b17, token 74dc6b1, HEAD_FULL `67187280a58b5349dda8b4e67b6e7c73b024ab10`, parent `9a483dfe1cec786fc26dc355e25907ff7e03d99b` (token 9a483dfe), grandparent `178e77456dd6293acb52d7cb56d6aca2bd24464a` (token 178e7745), subject `work: push227 record, status134, release128, health154, assets141, tmpimage129`. HEAD UNCHANGED between formal start and end snapshots (67187280 at start and end; PUSH229 may land):

ANC0 67187280a58b5349dda8b4e67b6e7c73b024ab10 9a483dfe1cec786fc26dc355e25907ff7e03d99b work: push227 record, status134, release128, health154, assets141, tmpimage129
ANC1 9a483dfe1cec786fc26dc355e25907ff7e03d99b 178e77456dd6293acb52d7cb56d6aca2bd24464a work: push226 record, status133, release127, health153, assets140, tmpimage128
ANC2 178e77456dd6293acb52d7cb56d6aca2bd24464a 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 work: push225 record, status132, release126, health152, assets139, tmpimage127

- HEAD actual: 67187280 at start snapshot and 67187280 at end snapshot — start full 67187280a58b5349dda8b4e67b6e7c73b024ab10 verified above; end full 67187280a58b5349dda8b4e67b6e7c73b024ab10 verified above; tokens 67187280a58b5349dda8b4e67b6e7c73b024ab10, 67187280, 6718728, 9a483dfe1cec786fc26dc355e25907ff7e03d99b, 9a483dfe, 9a483df, 178e77456dd6293acb52d7cb56d6aca2bd24464a, 178e7745, 178e774, 74dc6b17baab25dfb168ef098eaaa00c2b8c5807, 74dc6b17, 74dc6b1, ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8, ec580bf3, ec580bf, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a carried; briefed token 67187280 carried.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH229 record bundle lands after end snapshot it will show there.

PUSH229 may land note: `PUSH229-AUDIT.md` ABSENT at start+end snapshots; `PUSH228-AUDIT.md` `PUSH228-AUDIT.md` PRESENT at start+end snapshots (4451 B); PUSH229 record commit not yet HEAD at end snapshot (HEAD now 67187280a58b5349dda8b4e67b6e7c73b024ab10 full as found, briefed 67187280a58b5349dda8b4e67b6e7c73b024ab10 token form as found 6718728 is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (6718728 token form as found briefed HEAD, 67187280 actual HEAD start/end, 9a483dfe actual HEAD parent, parent and ancestor chain + full forms).

PUSH229 may land note carried for continuity.
PUSH228 may land note carried for continuity.
PUSH227 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets169.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7774556160`, gate 7441920000 + margin 332636160 + arithmetic 7774556160-7441920000=332636160 + PASS, end DF 7778258944 delta 3702784 + arithmetic 7778258944-7774556160=3702784 + end margin 336338944, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 67187280a58b5349dda8b4e67b6e7c73b024ab10 full HEAD actual token + 67187280 token + 6718728 token + 9a483dfe1cec786fc26dc355e25907ff7e03d99b briefed/parent token + 9a483dfe token + 9a483df token + 178e77456dd6293acb52d7cb56d6aca2bd24464a briefed/grandparent token + 178e7745 token + 178e774 token + 74dc6b17 token + 74dc6b1 token + ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 token + ec580bf3 token + ec580bf token + 9a483df token form as found, PUSH229 may land + PUSH228 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets169-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets169/seed-audit.md`, df token flipped DF_FREE 7774556160 to DF_FREE 7774556161, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets169-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets169-harness-postclean.log`), seed FAIL (`logs/phase-assets169-seed-postclean.log`), scratch absent verified (`logs/phase-assets169-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets169-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets169.py`, `logs/phase-assets169-*.log`.
