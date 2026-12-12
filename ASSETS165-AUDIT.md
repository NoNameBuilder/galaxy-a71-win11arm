# ASSETS165 audit — disk + out/ assets snapshot #165 (report only)

Lane ASSETS165. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets165/` (removed at end, verified absent).
Logs: `logs/phase-assets165-*.log`. Harness: `scripts/test-assets165.py`.

Sources read: `ASSETS164-AUDIT.md` (DF 7801466880->7804329984, HEAD start 74dc6b17 end 178e77456dd6293acb52d7cb56d6aca2bd24464a PUSH226 may land),
`TMPIMAGE172-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE172-AUDIT.md` ABSENT at start snapshot, PRESENT at end snapshot (21644 B); probe DF 7800160256 at 2026-12-12T07:25:21+02:00 probe window, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00),
`STATUS136-AUDIT.md` sibling snapshot-or-absent (`STATUS136-AUDIT.md` ABSENT at start+end snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets165-snapshot.log`, rc0, scratch `tmp/phase-assets165/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets165-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets165-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T07:26:07.165753+02:00 start, 2026-12-12T07:26:10.724562+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS164: TMPIMAGE172-AUDIT.md ABSENT at start snapshot, now PRESENT at end snapshot (21644 B, landed mid-lane); STATUS136-AUDIT.md ABSENT at start+end snapshots; ASSETS164-AUDIT.md was ABSENT ASSETS164, now PRESENT at start+end snapshots (17351 B); PUSH226-AUDIT.md was ABSENT ASSETS164, now PRESENT at start+end snapshots (4420 B); PUSH227-AUDIT.md ABSENT at start+end snapshots; HEAD brief-expected 178e77456dd6293acb52d7cb56d6aca2bd24464a (full as found, token 178e7745) -> start snapshot actual 178e7745, end snapshot actual 178e7745 unchanged (PUSH227 may land note). End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; TMPIMAGE172-AUDIT.md ABSENT->PRESENT (21644 B, landed between snapshots); RECLAIM hours/seconds rounding only; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS164/TMPIMAGE172/STATUS136; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets165-snapshot.log`):
DF_FREE 7800680448

Arithmetic: 7800680448-7441920000=358760448
Arithmetic: 7799042048-7800680448=-1638400
Arithmetic: 7799042048-7441920000=357122048
Arithmetic: 7800680448-7801466880=-786432
Arithmetic: 7800680448-7804329984=-3649536
Arithmetic: 7800680448-7810478080=-9797632
Arithmetic: 7800680448-7809806336=-9125888
Arithmetic: 7800680448-7805325312=-4644864
Arithmetic: 7800680448-7800160256=520192
Arithmetic: 7800680448-7773982720=26697728
Arithmetic: 7800680448-7805583360=-4902912
Arithmetic: 7800680448-7810498560=-9818112
Arithmetic: 7800680448-7816433664=-15753216
Arithmetic: 7800680448-7822098432=-21417984
Arithmetic: 356787644-356787644=0

| ASSETS165 now (start snapshot) | 7800680448 | — |
| ASSETS165 end snapshot | 7799042048 | -1638400 |
| ASSETS165 vs ASSETS164 start baseline | 7801466880 | -786432 |
| ASSETS165 vs ASSETS164 end baseline | 7804329984 | -3649536 |
| ASSETS165 vs ASSETS163 start baseline | 7810478080 | -9797632 |
| ASSETS165 vs ASSETS163 end baseline | 7809806336 | -9125888 |
| ASSETS165 vs TMPIMAGE171 probe baseline | 7805325312 | -4644864 |
| ASSETS165 vs TMPIMAGE172 probe baseline | 7800160256 | 520192 |
| ASSETS165 vs STATUS135 start baseline | 7773982720 | 26697728 |
| ASSETS165 vs STATUS135 end baseline | 7805583360 | -4902912 |
| ASSETS165 vs TMPIMAGE170 probe baseline | 7810498560 | -9818112 |
| ASSETS165 vs ASSETS162 start baseline | 7816433664 | -15753216 |
| ASSETS165 vs ASSETS162 end baseline | 7822098432 | -21417984 |
| Build gate | 7441920000 | 358760448 margin now |

Gate verdict: live free 7800680448 B ≥ 7441920000 B build gate — PASS, margin +358760448 B. Vs ASSETS164 start 7801466880: -786432 B (margin +359546880); vs ASSETS164 end 7804329984: -3649536 B (margin +362409984); vs ASSETS163 start 7810478080: -9797632 B (margin +368558080); vs ASSETS163 end 7809806336: -9125888 B (margin +367886336); vs TMPIMAGE171 probe 7805325312: -4644864 B (margin +363405312); vs TMPIMAGE172 probe 7800160256: 520192 B (margin +358240256); vs STATUS135 start 7773982720: 26697728 B (margin +332062720); vs STATUS135 end 7805583360: -4902912 B (margin +363663360). STATUS136 `STATUS136-AUDIT.md` ABSENT at start+end snapshots; TMPIMAGE172 `TMPIMAGE172-AUDIT.md` ABSENT at start snapshot, PRESENT at end snapshot (21644 B); ASSETS164 `ASSETS164-AUDIT.md` PRESENT at start+end snapshots (17351 B).

All baselines margins: ASSETS164 start baseline +359546880, ASSETS164 end baseline +362409984, ASSETS163 start baseline +368558080, ASSETS163 end baseline +367886336, TMPIMAGE171 probe baseline +363405312, TMPIMAGE172 probe baseline +358240256, STATUS135 start baseline +332062720, STATUS135 end baseline +363663360, TMPIMAGE170 probe baseline +368578560, ASSETS162 start baseline +374513664, ASSETS162 end baseline +380178432; this lane start +358760448; this lane end +357122048 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7800680448 -> 7799042048 -1638400 B, still PASS margin +357122048 B end. DF volatile, re-measure live before any build.

Margin watch: ASSETS164 start +359546880 (~359MB) / end +362409984 (~362MB); margin ~362MB declining series — watch gate; this lane 7800680448 B start / 7799042048 B end, watch gate. Note start point 7800680448 comparisons: vs 164 start -786432 B, vs 164 end -3649536 B, vs TMPIMAGE172 probe 520192 B; within-lane delta -1638400 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets165-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS164 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE172/STATUS136/ASSETS164 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE172. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets165-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS164 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except hours rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): TMPIMAGE171 probe 13.042/14.546/13.046; ASSETS164 start 13.028/14.532/13.031; ASSETS164 end 13.025/14.529/13.029; TMPIMAGE172 probe 13.008/14.512/13.012 (at probe window);

at ASSETS164 start 13.028/14.532/13.031h remaining;
at ASSETS164 end 13.025/14.529/13.029h remaining;
at this lane start 13.008/14.512/13.012h remaining (46829/52244/46843s);
at this lane end 13.007/14.511/13.011h remaining (46826/52241/46840s);
carried seconds tokens 46899/52314/46913;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE172 sibling (this lane — `TMPIMAGE172-AUDIT.md` ABSENT at start snapshot, PRESENT at end snapshot (21644 B), probe DF 7800160256):
`TMPIMAGE172-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS136-AUDIT.md` sibling `STATUS136-AUDIT.md` ABSENT at start+end snapshots.
`ASSETS164-AUDIT.md` sibling `ASSETS164-AUDIT.md` PRESENT at start+end snapshots (17351 B).

`TMPIMAGE172-AUDIT.md` ABSENT at start snapshot
`TMPIMAGE172-AUDIT.md` PRESENT at end snapshot (21644 B)
`STATUS136-AUDIT.md` ABSENT at start+end snapshots
`ASSETS164-AUDIT.md` PRESENT at start+end snapshots (17351 B)
`PUSH226-AUDIT.md` PRESENT at start+end snapshots (4420 B)
`PUSH227-AUDIT.md` ABSENT at start+end snapshots
`TMPIMAGE171-AUDIT.md` PRESENT at start+end snapshots (20731 B)
`STATUS135-AUDIT.md` PRESENT at start+end snapshots (42122 B)
`PUSH225-AUDIT.md` PRESENT at start+end snapshots (4322 B)
`HEALTH163-AUDIT.md` PRESENT at start+end snapshots (21359 B)
`RELEASE142-AUDIT.md` PRESENT at start+end snapshots (27078 B)
`ASSETS165-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 178e77456dd6293acb52d7cb56d6aca2bd24464a per brief/ASSETS164 (`178e77456dd6293acb52d7cb56d6aca2bd24464a`, token form as found `178e7745`) (PUSH227 may land) — live HEAD at start snapshot 178e7745, unchanged at end snapshot 178e7745:
  parent of start HEAD 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 token 74dc6b17, grandparent ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 token ec580bf3.
  Briefed token 178e7745 is start HEAD and end HEAD; PUSH227 audit ABSENT at start+end snapshots; PUSH226 audit PRESENT at start+end snapshots; PUSH227 may land (record commit may land after push226 record commit).
  `PUSH227-AUDIT.md` `PUSH227-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH226-AUDIT.md` `PUSH226-AUDIT.md` PRESENT at start+end snapshots (4420 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets165-snapshot.log`): HEAD_SHORT 178e774, token 178e7745, token 178e774, token 74dc6b17, token 74dc6b1, HEAD_FULL `178e77456dd6293acb52d7cb56d6aca2bd24464a`, parent `74dc6b17baab25dfb168ef098eaaa00c2b8c5807` (token 74dc6b17, short 74dc6b1), grandparent `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` (token ec580bf3, short ec580bf), subject `work: push225 record, status132, release126, health152, assets139, tmpimage127`.

- Recorded end snapshot (`logs/phase-assets165-snapshot-end.log`): HEAD_SHORT 178e774, token 178e7745, token 178e774, token 74dc6b17, token 74dc6b1, HEAD_FULL `178e77456dd6293acb52d7cb56d6aca2bd24464a`, parent `74dc6b17baab25dfb168ef098eaaa00c2b8c5807` (token 74dc6b17), grandparent `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` (token ec580bf3), subject `work: push225 record, status132, release126, health152, assets139, tmpimage127`. HEAD UNCHANGED between formal start and end snapshots (178e7745 at start and end; PUSH227 may land):

ANC0 178e77456dd6293acb52d7cb56d6aca2bd24464a 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 work: push225 record, status132, release126, health152, assets139, tmpimage127
ANC1 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 work: push224 record, status131, release125, health151, assets138, tmpimage126
ANC2 ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f work: push223 record, status130, release124, health150, assets137, tmpimage125

- HEAD actual: 178e7745 at start snapshot and 178e7745 at end snapshot — start full 178e77456dd6293acb52d7cb56d6aca2bd24464a verified above; end full 178e77456dd6293acb52d7cb56d6aca2bd24464a verified above; tokens 178e77456dd6293acb52d7cb56d6aca2bd24464a, 178e7745, 178e774, 74dc6b17baab25dfb168ef098eaaa00c2b8c5807, 74dc6b17, 74dc6b1, ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8, ec580bf3, ec580bf, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a carried; briefed token 178e7745 carried.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH227 record bundle lands after end snapshot it will show there.

PUSH227 may land note: `PUSH227-AUDIT.md` ABSENT at start+end snapshots; `PUSH226-AUDIT.md` `PUSH226-AUDIT.md` PRESENT at start+end snapshots (4420 B); PUSH227 record commit not yet separate audit at end snapshot (HEAD now 178e7745, briefed 178e77456dd6293acb52d7cb56d6aca2bd24464a full as found). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (178e7745 briefed HEAD/start HEAD/end HEAD, parent and ancestor chain + full forms).

PUSH227 may land note carried for continuity.
PUSH226 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets165.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7800680448`, gate 7441920000 + margin 358760448 + arithmetic 7800680448-7441920000=358760448 + PASS, end DF 7799042048 delta -1638400 + arithmetic 7799042048-7800680448=-1638400 + end margin 357122048, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 178e77456dd6293acb52d7cb56d6aca2bd24464a full HEAD token + 178e7745 token + 178e774 token + 74dc6b17 token + 74dc6b1 token + ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 token + ec580bf3 token + ec580bf token + 178e7745 token form as found, PUSH227 may land + PUSH226 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets165-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets165/seed-audit.md`, df token flipped DF_FREE 7800680448 to DF_FREE 7800680449, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets165-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets165-harness-postclean.log`), seed FAIL (`logs/phase-assets165-seed-postclean.log`), scratch absent verified (`logs/phase-assets165-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets165-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets165.py`, `logs/phase-assets165-*.log`.
