# ASSETS168 audit — disk + out/ assets snapshot #168 (report only)

Lane ASSETS168. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets168/` (removed at end, verified absent).
Logs: `logs/phase-assets168-*.log`. Harness: `scripts/test-assets168.py`.

Sources read: `ASSETS167-AUDIT.md` (DF 7784042496->7783985152, HEAD start 9a483dfe end 9a483dfe PUSH227 may land, HEAD full as found 9a483dfe1cec786fc26dc355e25907ff7e03d99b),
`TMPIMAGE175-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE175-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00),
`STATUS138-AUDIT.md` sibling snapshot-or-absent (`STATUS138-AUDIT.md` ABSENT at start+end snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets168-snapshot.log`, rc0, scratch `tmp/phase-assets168/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets168-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets168-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T07:31:02.803823+02:00 start, 2026-12-12T07:31:05.918335+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS167: TMPIMAGE175-AUDIT.md ABSENT at start+end snapshots; STATUS138-AUDIT.md ABSENT at start+end snapshots; ASSETS167-AUDIT.md was ABSENT ASSETS167, now PRESENT at start+end snapshots (19734 B); TMPIMAGE174-AUDIT.md was ABSENT ASSETS167, now PRESENT at start+end snapshots (21589 B); STATUS137-AUDIT.md was PRESENT ASSETS167 (49633 B), now PRESENT at start+end snapshots (49684 B); PUSH228-AUDIT.md was ABSENT ASSETS167, ABSENT at start snapshot, PRESENT at end snapshot (4451 B); PUSH227-AUDIT.md PRESENT at start+end snapshots (4487 B); HEAD brief-expected token 9a483dfe (full 9a483dfe1cec786fc26dc355e25907ff7e03d99b, token form as found 9a483df) -> start snapshot actual full 67187280a58b5349dda8b4e67b6e7c73b024ab10 (token 67187280), end snapshot actual same 6718728 unchanged (PUSH228 may land note; PUSH227 record commit landed before this lane, HEAD now 67187280, PUSH228 audit landed between start+end snapshots). End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; PUSH228-AUDIT.md ABSENT->PRESENT (4451 B); RECLAIM hours/seconds rounding only; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS167/TMPIMAGE175/STATUS138; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets168-snapshot.log`):
DF_FREE 7778562048

Arithmetic: 7778562048-7441920000=336642048
Arithmetic: 7778308096-7778562048=-253952
Arithmetic: 7778308096-7441920000=336388096
Arithmetic: 7778562048-7784042496=-5480448
Arithmetic: 7778562048-7783985152=-5423104
Arithmetic: 7778562048-7790510080=-11948032
Arithmetic: 7778562048-7790473216=-11911168
Arithmetic: 7778562048-7800680448=-22118400
Arithmetic: 7778562048-7799042048=-20480000
Arithmetic: 7778562048-7801466880=-22904832
Arithmetic: 7778562048-7804329984=-25767936
Arithmetic: 7778562048-7810478080=-31916032
Arithmetic: 7778562048-7809806336=-31244288
Arithmetic: 7778562048-7805325312=-26763264
Arithmetic: 7778562048-7800160256=-21598208
Arithmetic: 7778562048-7801589760=-23027712
Arithmetic: 7778562048-7801315328=-22753280
Arithmetic: 7778562048-7773982720=4579328
Arithmetic: 7778562048-7805583360=-27021312
Arithmetic: 356787644-356787644=0

| ASSETS168 now (start snapshot) | 7778562048 | — |
| ASSETS168 end snapshot | 7778308096 | -253952 |
| ASSETS168 vs ASSETS167 start baseline | 7784042496 | -5480448 |
| ASSETS168 vs ASSETS167 end baseline | 7783985152 | -5423104 |
| ASSETS168 vs ASSETS166 start baseline | 7790510080 | -11948032 |
| ASSETS168 vs ASSETS166 end baseline | 7790473216 | -11911168 |
| ASSETS168 vs ASSETS165 start baseline | 7800680448 | -22118400 |
| ASSETS168 vs ASSETS165 end baseline | 7799042048 | -20480000 |
| ASSETS168 vs ASSETS164 start baseline | 7801466880 | -22904832 |
| ASSETS168 vs ASSETS164 end baseline | 7804329984 | -25767936 |
| ASSETS168 vs ASSETS163 start baseline | 7810478080 | -31916032 |
| ASSETS168 vs ASSETS163 end baseline | 7809806336 | -31244288 |
| ASSETS168 vs TMPIMAGE171 probe baseline | 7805325312 | -26763264 |
| ASSETS168 vs TMPIMAGE172 probe baseline | 7800160256 | -21598208 |
| ASSETS168 vs STATUS136 start baseline | 7801589760 | -23027712 |
| ASSETS168 vs STATUS136 end baseline | 7801315328 | -22753280 |
| ASSETS168 vs STATUS135 start baseline | 7773982720 | 4579328 |
| ASSETS168 vs STATUS135 end baseline | 7805583360 | -27021312 |
| Build gate | 7441920000 | 336642048 margin now |

Gate verdict: live free 7778562048 B ≥ 7441920000 B build gate — PASS, margin +336642048 B. Vs ASSETS167 start 7784042496: -5480448 B (margin +342122496); vs ASSETS167 end 7783985152: -5423104 B (margin +342065152); vs ASSETS166 start 7790510080: -11948032 B (margin +348590080); vs ASSETS166 end 7790473216: -11911168 B (margin +348553216); vs ASSETS165 start 7800680448: -22118400 B (margin +358760448); vs ASSETS165 end 7799042048: -20480000 B (margin +357122048); vs ASSETS164 start 7801466880: -22904832 B (margin +359546880); vs ASSETS164 end 7804329984: -25767936 B (margin +362409984); vs ASSETS163 start 7810478080: -31916032 B (margin +368558080); vs ASSETS163 end 7809806336: -31244288 B (margin +367886336); vs TMPIMAGE171 probe 7805325312: -26763264 B (margin +363405312); vs TMPIMAGE172 probe 7800160256: -21598208 B (margin +358240256); vs STATUS136 start 7801589760: -23027712 B (margin +359669760); vs STATUS136 end 7801315328: -22753280 B (margin +359395328); vs STATUS135 start 7773982720: 4579328 B (margin +332062720); vs STATUS135 end 7805583360: -27021312 B (margin +363663360). STATUS138 `STATUS138-AUDIT.md` ABSENT at start+end snapshots; TMPIMAGE175 `TMPIMAGE175-AUDIT.md` ABSENT at start+end snapshots; ASSETS167 `ASSETS167-AUDIT.md` PRESENT at start+end snapshots (19734 B).

All baselines margins: ASSETS167 start baseline +342122496, ASSETS167 end baseline +342065152, ASSETS166 start baseline +348590080, ASSETS166 end baseline +348553216, ASSETS165 start baseline +358760448, ASSETS165 end baseline +357122048, ASSETS164 start baseline +359546880, ASSETS164 end baseline +362409984, ASSETS163 start baseline +368558080, ASSETS163 end baseline +367886336, TMPIMAGE171 probe baseline +363405312, TMPIMAGE172 probe baseline +358240256, STATUS136 start baseline +359669760, STATUS136 end baseline +359395328, STATUS135 start baseline +332062720, STATUS135 end baseline +363663360; this lane start +336642048; this lane end +336388096 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7778562048 -> 7778308096 -253952 B, still PASS margin +336388096 B end. DF volatile, re-measure live before any build.

Margin watch: ASSETS167 start +342122496 (~342MB) / end +342065152 (~342MB); ASSETS166 start +348590080 (~348MB) / end +348553216 (~348MB); ASSETS165 start +358760448 (~357MB) / end +357122048 (~357MB); margin ~342MB declining series — watch gate; this lane 7778562048 B start / 7778308096 B end, watch gate. Note start point 7778562048 comparisons: vs 167 start -5480448 B, vs 167 end -5423104 B, vs STATUS136 start -23027712 B; within-lane delta -253952 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets168-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS167 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE175/STATUS138/ASSETS167 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE172. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets168-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS167 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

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
at this lane start 12.926/14.430/12.930h remaining (46534/51949/46548s);
at this lane end 12.925/14.429/12.929h remaining (46531/51946/46545s);
carried seconds tokens 46829/52244/46843; carried seconds tokens 46899/52314/46913;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE175 sibling (this lane — `TMPIMAGE175-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE175-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS138-AUDIT.md` sibling `STATUS138-AUDIT.md` ABSENT at start+end snapshots.
`ASSETS167-AUDIT.md` sibling `ASSETS167-AUDIT.md` PRESENT at start+end snapshots (19734 B).

`TMPIMAGE175-AUDIT.md` ABSENT at start+end snapshots
`STATUS138-AUDIT.md` ABSENT at start+end snapshots
`ASSETS167-AUDIT.md` PRESENT at start+end snapshots (19734 B)
`TMPIMAGE174-AUDIT.md` PRESENT at start+end snapshots (21589 B)
`STATUS137-AUDIT.md` PRESENT at start+end snapshots (49684 B)
`PUSH228-AUDIT.md` ABSENT at start snapshot, PRESENT at end snapshot (4451 B)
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
`ASSETS168-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 9a483dfe1cec786fc26dc355e25907ff7e03d99b per brief/ASSETS167 (`9a483dfe1cec786fc26dc355e25907ff7e03d99b`, token form as found `9a483df`) (PUSH228 may land) — live HEAD at start snapshot 67187280a58b5349dda8b4e67b6e7c73b024ab10 (token 67187280, short 6718728), unchanged at end snapshot 6718728:
  briefed token 9a483dfe is now parent at start and end; parent 9a483dfe1cec786fc26dc355e25907ff7e03d99b token 9a483dfe, grandparent 178e77456dd6293acb52d7cb56d6aca2bd24464a token 178e7745.
  PUSH228 audit ABSENT at start snapshot, PRESENT at end snapshot; PUSH227 audit PRESENT at start+end snapshots; PUSH228 may land (record commit may land after push228 record audit).
  `PUSH228-AUDIT.md` `PUSH228-AUDIT.md` ABSENT at start snapshot, PRESENT at end snapshot (4451 B).
  `PUSH227-AUDIT.md` `PUSH227-AUDIT.md` PRESENT at start+end snapshots (4487 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets168-snapshot.log`): HEAD_SHORT 6718728, token 67187280, token 6718728, token 9a483dfe, token 9a483df, token 178e7745, token 178e774, token 74dc6b17, token 74dc6b1, HEAD_FULL `67187280a58b5349dda8b4e67b6e7c73b024ab10`, parent `9a483dfe1cec786fc26dc355e25907ff7e03d99b` (token 9a483dfe, short 9a483df), grandparent `178e77456dd6293acb52d7cb56d6aca2bd24464a` (token 178e7745, short 178e774), subject `work: push227 record, status134, release128, health154, assets141, tmpimage129`.

- Recorded end snapshot (`logs/phase-assets168-snapshot-end.log`): HEAD_SHORT 6718728, token 67187280, token 6718728, token 9a483dfe, token 9a483df, token 178e7745, token 178e774, token 74dc6b17, token 74dc6b1, HEAD_FULL `67187280a58b5349dda8b4e67b6e7c73b024ab10`, parent `9a483dfe1cec786fc26dc355e25907ff7e03d99b` (token 9a483dfe), grandparent `178e77456dd6293acb52d7cb56d6aca2bd24464a` (token 178e7745), subject `work: push227 record, status134, release128, health154, assets141, tmpimage129`. HEAD UNCHANGED between formal start and end snapshots (67187280 at start and end; PUSH228 may land):

ANC0 67187280a58b5349dda8b4e67b6e7c73b024ab10 9a483dfe1cec786fc26dc355e25907ff7e03d99b work: push227 record, status134, release128, health154, assets141, tmpimage129
ANC1 9a483dfe1cec786fc26dc355e25907ff7e03d99b 178e77456dd6293acb52d7cb56d6aca2bd24464a work: push226 record, status133, release127, health153, assets140, tmpimage128
ANC2 178e77456dd6293acb52d7cb56d6aca2bd24464a 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 work: push225 record, status132, release126, health152, assets139, tmpimage127

- HEAD actual: 67187280 at start snapshot and 67187280 at end snapshot — start full 67187280a58b5349dda8b4e67b6e7c73b024ab10 verified above; end full 67187280a58b5349dda8b4e67b6e7c73b024ab10 verified above; tokens 67187280a58b5349dda8b4e67b6e7c73b024ab10, 67187280, 6718728, 9a483dfe1cec786fc26dc355e25907ff7e03d99b, 9a483dfe, 9a483df, 178e77456dd6293acb52d7cb56d6aca2bd24464a, 178e7745, 178e774, 74dc6b17baab25dfb168ef098eaaa00c2b8c5807, 74dc6b17, 74dc6b1, ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8, ec580bf3, ec580bf, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a carried; briefed token 9a483dfe carried.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH228 record bundle lands after end snapshot it will show there.

PUSH228 may land note: `PUSH228-AUDIT.md` ABSENT at start snapshot, PRESENT at end snapshot (4451 B); `PUSH227-AUDIT.md` `PUSH227-AUDIT.md` PRESENT at start+end snapshots (4487 B); PUSH228 record commit not yet HEAD at end snapshot (HEAD now 67187280a58b5349dda8b4e67b6e7c73b024ab10 full as found, briefed 9a483dfe1cec786fc26dc355e25907ff7e03d99b token form as found 9a483df is parent). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (6718728 token form as found briefed HEAD successor, 67187280 actual HEAD start/end, 9a483dfe actual HEAD parent, parent and ancestor chain + full forms).

PUSH228 may land note carried for continuity.
PUSH227 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets168.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7778562048`, gate 7441920000 + margin 336642048 + arithmetic 7778562048-7441920000=336642048 + PASS, end DF 7778308096 delta -253952 + arithmetic 7778308096-7778562048=-253952 + end margin 336388096, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 67187280a58b5349dda8b4e67b6e7c73b024ab10 full HEAD actual token + 67187280 token + 6718728 token + 9a483dfe1cec786fc26dc355e25907ff7e03d99b briefed/parent token + 9a483dfe token + 9a483df token + 178e77456dd6293acb52d7cb56d6aca2bd24464a briefed/grandparent token + 178e7745 token + 178e774 token + 74dc6b17 token + 74dc6b1 token + ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 token + ec580bf3 token + ec580bf token + 9a483df token form as found, PUSH228 may land + PUSH227 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets168-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets168/seed-audit.md`, df token flipped DF_FREE 7778562048 to DF_FREE 7778562049, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets168-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets168-harness-postclean.log`), seed FAIL (`logs/phase-assets168-seed-postclean.log`), scratch absent verified (`logs/phase-assets168-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets168-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets168.py`, `logs/phase-assets168-*.log`.
