# ASSETS164 audit — disk + out/ assets snapshot #164 (report only)

Lane ASSETS164. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets164/` (removed at end, verified absent).
Logs: `logs/phase-assets164-*.log`. Harness: `scripts/test-assets164.py`.

Sources read: `ASSETS163-AUDIT.md` (DF 7810478080->7809806336, HEAD 74dc6b17 PUSH225 may land),
`TMPIMAGE171-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE171-AUDIT.md` PRESENT at start+end snapshots (20731 B); probe DF 7805325312 at 2026-12-12T07:24:05+02:00 probe window, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00),
`STATUS135-AUDIT.md` sibling snapshot-or-absent (`STATUS135-AUDIT.md` PRESENT at start+end snapshots (42122 B); STATUS135 disk start 7773982720 end 7805583360 there).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets164-snapshot.log`, rc0, scratch `tmp/phase-assets164/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets164-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets164-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T07:24:57.638178+02:00 start, 2026-12-12T07:25:07.711479+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS163: TMPIMAGE171-AUDIT.md was ABSENT ASSETS163, now PRESENT at start+end snapshots (20731 B); STATUS135-AUDIT.md was ABSENT ASSETS163, now PRESENT at start+end snapshots (42122 B); ASSETS163-AUDIT.md was ABSENT ASSETS163, now PRESENT at start+end snapshots (47104 B); PUSH225-AUDIT.md was ABSENT ASSETS163, now PRESENT at start+end snapshots (4322 B); PUSH226-AUDIT.md was ABSENT ASSETS163, now ABSENT at start+end snapshots; HEAD brief-expected 74dc6b17 (PUSH225 in ASSETS163) -> start snapshot actual 74dc6b17, end snapshot actual 178e7745 (PUSH225 record landed mid-lane; PUSH226 may land note). End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; HEAD_FULL/HEAD_SHORT/SUBJECT (+PUSH225 record commit landed between snapshots, parent = start HEAD); RECLAIM hours/seconds rounding only; all other sibling presence/sizes identical start vs end.

## 1. Disk free — now vs ASSETS163/TMPIMAGE171/STATUS135; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets164-snapshot.log`):
DF_FREE 7801466880

Arithmetic: 7801466880-7441920000=359546880
Arithmetic: 7804329984-7801466880=2863104
Arithmetic: 7804329984-7441920000=362409984
Arithmetic: 7801466880-7810478080=-9011200
Arithmetic: 7801466880-7809806336=-8339456
Arithmetic: 7801466880-7805325312=-3858432
Arithmetic: 7801466880-7773982720=27484160
Arithmetic: 7801466880-7805583360=-4116480
Arithmetic: 7801466880-7810498560=-9031680
Arithmetic: 7801466880-7816433664=-14966784
Arithmetic: 7801466880-7822098432=-20631552
Arithmetic: 356787644-356787644=0

| ASSETS164 now (start snapshot) | 7801466880 | — |
| ASSETS164 end snapshot | 7804329984 | 2863104 |
| ASSETS164 vs ASSETS163 start baseline | 7810478080 | -9011200 |
| ASSETS164 vs ASSETS163 end baseline | 7809806336 | -8339456 |
| ASSETS164 vs TMPIMAGE171 probe baseline | 7805325312 | -3858432 |
| ASSETS164 vs STATUS135 start baseline | 7773982720 | 27484160 |
| ASSETS164 vs STATUS135 end baseline | 7805583360 | -4116480 |
| ASSETS164 vs TMPIMAGE170 probe baseline | 7810498560 | -9031680 |
| ASSETS164 vs ASSETS162 start baseline | 7816433664 | -14966784 |
| ASSETS164 vs ASSETS162 end baseline | 7822098432 | -20631552 |
| Build gate | 7441920000 | 359546880 margin now |

Gate verdict: live free 7801466880 B ≥ 7441920000 B build gate — PASS, margin +359546880 B. Vs ASSETS163 start 7810478080: -9011200 B (margin +368558080); vs ASSETS163 end 7809806336: -8339456 B (margin +367886336); vs TMPIMAGE171 probe 7805325312: -3858432 B (margin +363405312); vs STATUS135 start 7773982720: 27484160 B (margin +332062720); vs STATUS135 end 7805583360: -4116480 B (margin +363663360). STATUS135 `STATUS135-AUDIT.md` PRESENT at start+end snapshots (42122 B); TMPIMAGE171 `TMPIMAGE171-AUDIT.md` PRESENT at start+end snapshots (20731 B); ASSETS163 `ASSETS163-AUDIT.md` PRESENT at start+end snapshots (47104 B).

All baselines margins: ASSETS163 start baseline +368558080, ASSETS163 end baseline +367886336, TMPIMAGE171 probe baseline +363405312, STATUS135 start baseline +332062720, STATUS135 end baseline +363663360, TMPIMAGE170 probe baseline +368578560, ASSETS162 start baseline +374513664, ASSETS162 end baseline +380178432; this lane start +359546880; this lane end +362409984 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7801466880 -> 7804329984 2863104 B, still PASS margin +362409984 B end. DF volatile, re-measure live before any build.

Margin watch: ASSETS163 start +368558080 (~368MB) / end +367886336 (~368MB); margin ~368MB declining series — watch gate; this lane 7801466880 B start / 7804329984 B end, watch gate. Note start point 7801466880 comparisons: vs 163 start -9011200 B, vs 163 end -8339456 B, vs TMPIMAGE171 probe -3858432 B; within-lane delta 2863104 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets164-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS163 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE171/STATUS135/ASSETS163 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE171. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets164-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS163 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except hours rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): TMPIMAGE171 probe 13.042/14.546/13.046; ASSETS163 start 13.064/14.568/13.068; ASSETS163 end 13.062/14.566/13.065; TMPIMAGE170 probe 13.072/14.576/13.076;

at TMPIMAGE171 probe 13.042/14.546/13.046h remaining;
at ASSETS163 start 13.064/14.568/13.068h remaining;
at ASSETS163 end 13.062/14.566/13.065h remaining;
at this lane start 13.028/14.532/13.031h remaining (46899/52314/46913s);
at this lane end 13.025/14.529/13.029h remaining (46889/52304/46903s);
carried seconds tokens 47260/52675/47274;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE171 sibling (this lane — `TMPIMAGE171-AUDIT.md` PRESENT at start+end snapshots (20731 B), probe DF 7805325312):
`TMPIMAGE171-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS135-AUDIT.md` sibling `STATUS135-AUDIT.md` PRESENT at start+end snapshots (42122 B).
`ASSETS163-AUDIT.md` sibling `ASSETS163-AUDIT.md` PRESENT at start+end snapshots (47104 B).

`TMPIMAGE171-AUDIT.md` PRESENT at start+end snapshots (20731 B)
`STATUS135-AUDIT.md` PRESENT at start+end snapshots (42122 B)
`ASSETS163-AUDIT.md` PRESENT at start+end snapshots (47104 B)
`PUSH225-AUDIT.md` PRESENT at start+end snapshots (4322 B)
`PUSH226-AUDIT.md` ABSENT at start+end snapshots
`TMPIMAGE170-AUDIT.md` PRESENT at start+end snapshots (20721 B)
`STATUS134-AUDIT.md` PRESENT at start+end snapshots (47933 B)
`HEALTH163-AUDIT.md` PRESENT at start+end snapshots (21359 B)
`RELEASE142-AUDIT.md` PRESENT at start+end snapshots (27078 B)
`ASSETS164-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 74dc6b17 per brief/ASSETS163 (`74dc6b17baab25dfb168ef098eaaa00c2b8c5807`, token form as found `74dc6b17`) (PUSH226 may land) — live HEAD at start snapshot 74dc6b17, changed at end snapshot 178e7745 (PUSH225 record landed mid-lane):
  parent of start HEAD ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 token ec580bf3, grandparent b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f token b0ba53a8.
  Briefed token 74dc6b17 is start HEAD and parent at end snapshot; PUSH226 audit ABSENT at start+end snapshots; PUSH225 audit PRESENT at start+end snapshots; PUSH226 may land (record commit may land after push225 record commit now HEAD).
  `PUSH226-AUDIT.md` `PUSH226-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH225-AUDIT.md` `PUSH225-AUDIT.md` PRESENT at start+end snapshots (4322 B).
  Actual HEAD full stated (start and end, differ — see below).

- Recorded start snapshot (`logs/phase-assets164-snapshot.log`): HEAD_SHORT 74dc6b1, token 74dc6b17, token 74dc6b1, token ec580bf3, token ec580bf, HEAD_FULL `74dc6b17baab25dfb168ef098eaaa00c2b8c5807`, parent `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` (token ec580bf3, short ec580bf), grandparent `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f` (token b0ba53a8, short b0ba53a), subject `work: push224 record, status131, release125, health151, assets138, tmpimage126`.

- Recorded end snapshot (`logs/phase-assets164-snapshot-end.log`): HEAD_SHORT 178e774, token 178e7745, token 178e774, token 74dc6b17, token 74dc6b1, HEAD_FULL `178e77456dd6293acb52d7cb56d6aca2bd24464a`, parent `74dc6b17baab25dfb168ef098eaaa00c2b8c5807` (token 74dc6b17), grandparent `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` (token ec580bf3), subject `work: push225 record, status132, release126, health152, assets139, tmpimage127`. HEAD CHANGED between formal start and end snapshots (74dc6b17 at start, 178e7745 at end; PUSH226 may land):

ANC0 178e77456dd6293acb52d7cb56d6aca2bd24464a 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 work: push225 record, status132, release126, health152, assets139, tmpimage127
ANC1 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 work: push224 record, status131, release125, health151, assets138, tmpimage126
ANC2 ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f work: push223 record, status130, release124, health150, assets137, tmpimage125

- HEAD actual: 74dc6b17 at start snapshot and 178e7745 at end snapshot — start full 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 verified above; end full 178e77456dd6293acb52d7cb56d6aca2bd24464a verified above; tokens 74dc6b17baab25dfb168ef098eaaa00c2b8c5807, 74dc6b17, 74dc6b1, 178e77456dd6293acb52d7cb56d6aca2bd24464a, 178e7745, 178e774, ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8, ec580bf3, ec580bf, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a carried; briefed token 74dc6b17 carried.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH226 record bundle lands after end snapshot it will show there.

PUSH226 may land note: `PUSH226-AUDIT.md` ABSENT at start+end snapshots; `PUSH225-AUDIT.md` `PUSH225-AUDIT.md` PRESENT at start+end snapshots (4322 B); PUSH226 record commit not yet separate audit at end snapshot (HEAD now 178e7745, briefed 74dc6b17 parent). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (74dc6b17 briefed HEAD/start HEAD, 178e7745 actual end HEAD, parent and ancestor chain + full forms).

PUSH226 may land note carried for continuity.
PUSH225 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets164.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7801466880`, gate 7441920000 + margin 359546880 + arithmetic 7801466880-7441920000=359546880 + PASS, end DF 7804329984 delta 2863104 + arithmetic 7804329984-7801466880=2863104 + end margin 362409984, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 full start HEAD token + 74dc6b17 token + 74dc6b1 token + 178e77456dd6293acb52d7cb56d6aca2bd24464a full end HEAD token + 178e7745 token + 178e774 token + ec580bf3 token + ec580bf token + 74dc6b17 token form as found, PUSH226 may land + PUSH225 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets164-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets164/seed-audit.md`, df token flipped DF_FREE 7801466880 to DF_FREE 7801466881, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets164-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets164-harness-postclean.log`), seed FAIL (`logs/phase-assets164-seed-postclean.log`), scratch absent verified (`logs/phase-assets164-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets164-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets164.py`, `logs/phase-assets164-*.log`.
