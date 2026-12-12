# ASSETS171 audit — disk + out/ assets snapshot #171 (report only)

Lane ASSETS171. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets171/` (removed at end, verified absent).
Logs: `logs/phase-assets171-*.log`. Harness: `scripts/test-assets171.py`.

Sources read: `ASSETS170-AUDIT.md` (DF 7775461376->7774425088, HEAD fb043f04 PUSH230),
`TMPIMAGE178-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE178-AUDIT.md` PRESENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00),
`STATUS140-AUDIT.md` sibling snapshot-or-absent (`STATUS140-AUDIT.md` ABSENT at start+end snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets171-snapshot.log`, rc0, scratch `tmp/phase-assets171/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets171-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets171-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T07:36:21.856129+02:00 start, 2026-12-12T07:36:32.739578+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS170: TMPIMAGE178-AUDIT.md ABSENT at ASSETS170 start+end snapshots, now PRESENT at start+end snapshots (22436 B); STATUS140-AUDIT.md ABSENT at start+end snapshots; STATUS139-AUDIT.md ABSENT at ASSETS170 start+end snapshots, now PRESENT at start+end snapshots (45260 B); TMPIMAGE177-AUDIT.md ABSENT at ASSETS170 start+end snapshots, now PRESENT at start+end snapshots (22352 B); ASSETS170-AUDIT.md ABSENT at ASSETS170 start+end snapshots, now PRESENT at start+end snapshots (22714 B); PUSH231-AUDIT.md ABSENT at start+end snapshots; PUSH230-AUDIT.md ABSENT at ASSETS170 start / PRESENT at ASSETS170 end, now PRESENT at start+end snapshots (4405 B); PUSH229-AUDIT.md PRESENT at start+end snapshots (4354 B); HEAD brief-expected token fb043f04 (full fb043f043a1b461c2142c02deaaffe4ab57be320, token form as found fb043f04) -> start snapshot actual full 0c07af97866a1133a8acaa23a5c8ae37c56579ac (token 0c07af97, parent fb043f04), end snapshot actual same 0c07af9 unchanged (PUSH231 may land note; PUSH230 record commit landed before this lane, HEAD 0c07af97). End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM hours/seconds rounding only; all sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS170/TMPIMAGE178/STATUS140; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets171-snapshot.log`):
DF_FREE 7766900736

Arithmetic: 7766900736-7441920000=324980736
Arithmetic: 7764795392-7766900736=-2105344
Arithmetic: 7764795392-7441920000=322875392
Arithmetic: 7766900736-7775461376=-8560640
Arithmetic: 7766900736-7774425088=-7524352
Arithmetic: 7766900736-7774556160=-7655424
Arithmetic: 7766900736-7778258944=-11358208
Arithmetic: 7766900736-7778562048=-11661312
Arithmetic: 7766900736-7778308096=-11407360
Arithmetic: 7766900736-7784042496=-17141760
Arithmetic: 7766900736-7783985152=-17084416
Arithmetic: 7766900736-7790510080=-23609344
Arithmetic: 7766900736-7790473216=-23572480
Arithmetic: 7766900736-7800680448=-33779712
Arithmetic: 7766900736-7799042048=-32141312
Arithmetic: 7766900736-7801466880=-34566144
Arithmetic: 7766900736-7804329984=-37429248
Arithmetic: 7766900736-7810478080=-43577344
Arithmetic: 7766900736-7809806336=-42905600
Arithmetic: 7766900736-7805325312=-38424576
Arithmetic: 7766900736-7800160256=-33259520
Arithmetic: 7766900736-7801589760=-34689024
Arithmetic: 7766900736-7801315328=-34414592
Arithmetic: 7766900736-7773982720=-7081984
Arithmetic: 7766900736-7805583360=-38682624
Arithmetic: 7766900736-7765405696=1495040
Arithmetic: 7766900736-7772409856=-5509120
Arithmetic: 356787644-356787644=0

| ASSETS171 now (start snapshot) | 7766900736 | — |
| ASSETS171 end snapshot | 7764795392 | -2105344 |
| ASSETS171 vs ASSETS170 start baseline | 7775461376 | -8560640 |
| ASSETS171 vs ASSETS170 end baseline | 7774425088 | -7524352 |
| ASSETS171 vs ASSETS169 start baseline | 7774556160 | -7655424 |
| ASSETS171 vs ASSETS169 end baseline | 7778258944 | -11358208 |
| ASSETS171 vs ASSETS168 start baseline | 7778562048 | -11661312 |
| ASSETS171 vs ASSETS168 end baseline | 7778308096 | -11407360 |
| ASSETS171 vs ASSETS167 start baseline | 7784042496 | -17141760 |
| ASSETS171 vs ASSETS167 end baseline | 7783985152 | -17084416 |
| ASSETS171 vs ASSETS166 start baseline | 7790510080 | -23609344 |
| ASSETS171 vs ASSETS166 end baseline | 7790473216 | -23572480 |
| ASSETS171 vs ASSETS165 start baseline | 7800680448 | -33779712 |
| ASSETS171 vs ASSETS165 end baseline | 7799042048 | -32141312 |
| ASSETS171 vs ASSETS164 start baseline | 7801466880 | -34566144 |
| ASSETS171 vs ASSETS164 end baseline | 7804329984 | -37429248 |
| ASSETS171 vs ASSETS163 start baseline | 7810478080 | -43577344 |
| ASSETS171 vs ASSETS163 end baseline | 7809806336 | -42905600 |
| ASSETS171 vs TMPIMAGE171 probe baseline | 7805325312 | -38424576 |
| ASSETS171 vs TMPIMAGE172 probe baseline | 7800160256 | -33259520 |
| ASSETS171 vs STATUS136 start baseline | 7801589760 | -34689024 |
| ASSETS171 vs STATUS136 end baseline | 7801315328 | -34414592 |
| ASSETS171 vs STATUS135 start baseline | 7773982720 | -7081984 |
| ASSETS171 vs STATUS135 end baseline | 7805583360 | -38682624 |
| ASSETS171 vs TMPIMAGE178 probe baseline | 7765405696 | 1495040 |
| ASSETS171 vs TMPIMAGE177 probe baseline | 7772409856 | -5509120 |
| Build gate | 7441920000 | 324980736 margin now |

Gate verdict: live free 7766900736 B ≥ 7441920000 B build gate — PASS, margin +324980736 B. Vs ASSETS170 start 7775461376: -8560640 B (margin +333541376); vs ASSETS170 end 7774425088: -7524352 B (margin +332505088); vs ASSETS169 start 7774556160: -7655424 B (margin +332636160); vs ASSETS169 end 7778258944: -11358208 B (margin +336338944); vs ASSETS168 start 7778562048: -11661312 B (margin +336642048); vs ASSETS168 end 7778308096: -11407360 B (margin +336388096); vs ASSETS167 start 7784042496: -17141760 B (margin +342122496); vs ASSETS167 end 7783985152: -17084416 B (margin +342065152); vs ASSETS166 start 7790510080: -23609344 B (margin +348590080); vs ASSETS166 end 7790473216: -23572480 B (margin +348553216); vs ASSETS165 start 7800680448: -33779712 B (margin +358760448); vs ASSETS165 end 7799042048: -32141312 B (margin +357122048); vs ASSETS164 start 7801466880: -34566144 B (margin +359546880); vs ASSETS164 end 7804329984: -37429248 B (margin +362409984); vs ASSETS163 start 7810478080: -43577344 B (margin +368558080); vs ASSETS163 end 7809806336: -42905600 B (margin +367886336); vs TMPIMAGE171 probe 7805325312: -38424576 B (margin +363405312); vs TMPIMAGE172 probe 7800160256: -33259520 B (margin +358240256); vs STATUS136 start 7801589760: -34689024 B (margin +359669760); vs STATUS136 end 7801315328: -34414592 B (margin +359395328); vs STATUS135 start 7773982720: -7081984 B (margin +332062720); vs STATUS135 end 7805583360: -38682624 B (margin +363663360); vs TMPIMAGE178 probe 7765405696: 1495040 B (margin +323485696); vs TMPIMAGE177 probe 7772409856: -5509120 B (margin +330489856). STATUS140 `STATUS140-AUDIT.md` ABSENT at start+end snapshots; TMPIMAGE178 `TMPIMAGE178-AUDIT.md` PRESENT at start+end snapshots (22436 B); ASSETS170 `ASSETS170-AUDIT.md` PRESENT at start+end snapshots (22714 B).

All baselines margins: ASSETS170 start baseline +333541376, ASSETS170 end baseline +332505088, ASSETS169 start baseline +332636160, ASSETS169 end baseline +336338944, ASSETS168 start baseline +336642048, ASSETS168 end baseline +336388096, ASSETS167 start baseline +342122496, ASSETS167 end baseline +342065152, ASSETS166 start baseline +348590080, ASSETS166 end baseline +348553216, ASSETS165 start baseline +358760448, ASSETS165 end baseline +357122048, ASSETS164 start baseline +359546880, ASSETS164 end baseline +362409984, ASSETS163 start baseline +368558080, ASSETS163 end baseline +367886336, TMPIMAGE171 probe baseline +363405312, TMPIMAGE172 probe baseline +358240256, STATUS136 start baseline +359669760, STATUS136 end baseline +359395328, STATUS135 start baseline +332062720, STATUS135 end baseline +363663360, TMPIMAGE178 probe baseline +323485696, TMPIMAGE177 probe baseline +330489856; this lane start +324980736; this lane end +322875392 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7766900736 -> 7764795392 -2105344 B, still PASS margin +322875392 B end. DF volatile, re-measure live before any build.

Margin watch: ASSETS170 start +333541376 (~333MB) / end +332505088 (~332MB); ASSETS169 start +332636160 (~332MB) / end +336338944 (~336MB); margin ~332MB declining series — watch gate; this lane 7766900736 B start / 7764795392 B end, watch gate. Note start point 7766900736 comparisons: vs 170 start -8560640 B, vs 170 end -7524352 B, vs TMPIMAGE178 probe 1495040 B; within-lane delta -2105344 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets171-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS170 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE178/STATUS140/ASSETS170 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE172. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets171-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS170 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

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
at ASSETS169 start 12.909/14.413/12.912h remaining (46471/51886/46485s);
at ASSETS169 end 12.908/14.412/12.912h remaining (46469/51884/46483s);
at ASSETS170 start 12.874/14.379/12.878h remaining (46347/51762/46361s);
at ASSETS170 end 12.873/14.378/12.877h remaining (46344/51759/46358s);
at TMPIMAGE178 probe 12.853/14.357/12.857h remaining;
at this lane start 12.838/14.342/12.841h remaining (46215/51630/46229s);
at this lane end 12.834/14.339/12.838h remaining (46204/51619/46218s);
carried seconds tokens 46829/52244/46843; carried seconds tokens 46899/52314/46913;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE178 sibling (this lane — `TMPIMAGE178-AUDIT.md` PRESENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE178-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS140-AUDIT.md` sibling `STATUS140-AUDIT.md` ABSENT at start+end snapshots.
`ASSETS170-AUDIT.md` sibling `ASSETS170-AUDIT.md` PRESENT at start+end snapshots (22714 B).

`TMPIMAGE178-AUDIT.md` PRESENT at start+end snapshots (22436 B)
`STATUS140-AUDIT.md` ABSENT at start+end snapshots
`ASSETS170-AUDIT.md` PRESENT at start+end snapshots (22714 B)
`TMPIMAGE177-AUDIT.md` PRESENT at start+end snapshots (22352 B)
`STATUS139-AUDIT.md` PRESENT at start+end snapshots (45260 B)
`PUSH231-AUDIT.md` ABSENT at start+end snapshots
`PUSH230-AUDIT.md` PRESENT at start+end snapshots (4405 B)
`PUSH229-AUDIT.md` PRESENT at start+end snapshots (4354 B)
`ASSETS171-AUDIT.md` ABSENT at start+end snapshots
`TMPIMAGE176-AUDIT.md` PRESENT at start+end snapshots (22439 B)
`STATUS138-AUDIT.md` PRESENT at start+end snapshots (44682 B)
`PUSH228-AUDIT.md` PRESENT at start+end snapshots (4451 B)
`TMPIMAGE175-AUDIT.md` PRESENT at start+end snapshots (21650 B)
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

- Lane-start briefed token: HEAD fb043f043a1b461c2142c02deaaffe4ab57be320 per brief/ASSETS170 live (`fb043f043a1b461c2142c02deaaffe4ab57be320`, token form as found `fb043f04`) (PUSH231 may land) — live HEAD at start snapshot 0c07af97866a1133a8acaa23a5c8ae37c56579ac (token 0c07af97, short 0c07af9), unchanged at end snapshot 0c07af9:
  briefed token fb043f04 is parent at start and end; parent fb043f043a1b461c2142c02deaaffe4ab57be320 token fb043f04, grandparent 40d57714f1b59f7132a9eba0db8d054095780421 token 40d57714.
  PUSH231 audit ABSENT at start+end snapshots; PUSH230 audit PRESENT at start+end snapshots; PUSH231 may land (record commit may land after push231 record audit).
  `PUSH231-AUDIT.md` `PUSH231-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH230-AUDIT.md` `PUSH230-AUDIT.md` PRESENT at start+end snapshots (4405 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets171-snapshot.log`): HEAD_SHORT 0c07af9, token 0c07af97, token 0c07af9, token fb043f04, token fb043f0, token 40d57714, token 40d5771, token 67187280, token 6718728, token 9a483dfe, token 9a483df, HEAD_FULL `0c07af97866a1133a8acaa23a5c8ae37c56579ac`, parent `fb043f043a1b461c2142c02deaaffe4ab57be320` (token fb043f04, short fb043f0), grandparent `40d57714f1b59f7132a9eba0db8d054095780421` (token 40d57714, short 40d5771), subject `work: push230 record, status137, release131, health157, assets144, tmpimage132`.

- Recorded end snapshot (`logs/phase-assets171-snapshot-end.log`): HEAD_SHORT 0c07af9, token 0c07af97, token 0c07af9, token fb043f04, token fb043f0, token 40d57714, token 40d5771, token 67187280, token 6718728, token 9a483dfe, token 9a483df, HEAD_FULL `0c07af97866a1133a8acaa23a5c8ae37c56579ac`, parent `fb043f043a1b461c2142c02deaaffe4ab57be320` (token fb043f04), grandparent `40d57714f1b59f7132a9eba0db8d054095780421` (token 40d57714), subject `work: push230 record, status137, release131, health157, assets144, tmpimage132`. HEAD UNCHANGED between formal start and end snapshots (0c07af97 at start and end; PUSH231 may land):

ANC0 0c07af97866a1133a8acaa23a5c8ae37c56579ac fb043f043a1b461c2142c02deaaffe4ab57be320 work: push230 record, status137, release131, health157, assets144, tmpimage132
ANC1 fb043f043a1b461c2142c02deaaffe4ab57be320 40d57714f1b59f7132a9eba0db8d054095780421 work: push229 record, status136, release130, health156, assets143, tmpimage131
ANC2 40d57714f1b59f7132a9eba0db8d054095780421 67187280a58b5349dda8b4e67b6e7c73b024ab10 work: push228 record, status135, release129, health155, assets142, tmpimage130

- HEAD actual: 0c07af97 at start snapshot and 0c07af97 at end snapshot — start full 0c07af97866a1133a8acaa23a5c8ae37c56579ac verified above; end full 0c07af97866a1133a8acaa23a5c8ae37c56579ac verified above; tokens 0c07af97866a1133a8acaa23a5c8ae37c56579ac, 0c07af97, 0c07af9, fb043f043a1b461c2142c02deaaffe4ab57be320, fb043f04, fb043f0, 40d57714f1b59f7132a9eba0db8d054095780421, 40d57714, 40d5771, 67187280a58b5349dda8b4e67b6e7c73b024ab10, 67187280, 6718728, 9a483dfe1cec786fc26dc355e25907ff7e03d99b, 9a483dfe, 9a483df, 178e77456dd6293acb52d7cb56d6aca2bd24464a, 178e7745, 178e774, 74dc6b17baab25dfb168ef098eaaa00c2b8c5807, 74dc6b17, 74dc6b1, ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8, ec580bf3, ec580bf, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a carried; briefed token fb043f043a1b461c2142c02deaaffe4ab57be320 carried.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH231 record bundle lands after end snapshot it will show there.

PUSH231 may land note: `PUSH231-AUDIT.md` ABSENT at start+end snapshots; `PUSH230-AUDIT.md` `PUSH230-AUDIT.md` PRESENT at start+end snapshots (4405 B); PUSH231 record commit not yet HEAD at end snapshot (HEAD now 0c07af97866a1133a8acaa23a5c8ae37c56579ac full as found, briefed fb043f043a1b461c2142c02deaaffe4ab57be320 token form as found fb043f04 is parent). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (fb043f04 token form as found briefed HEAD, 0c07af97 actual HEAD start/end, fb043f04 actual HEAD parent, parent and ancestor chain + full forms).

PUSH231 may land note carried for continuity.
PUSH230 may land note carried for continuity.
PUSH229 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets171.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7766900736`, gate 7441920000 + margin 324980736 + arithmetic 7766900736-7441920000=324980736 + PASS, end DF 7764795392 delta -2105344 + arithmetic 7764795392-7766900736=-2105344 + end margin 322875392, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 0c07af97866a1133a8acaa23a5c8ae37c56579ac full HEAD actual token + 0c07af97 token + 0c07af9 token + fb043f043a1b461c2142c02deaaffe4ab57be320 briefed/parent token + fb043f04 token + fb043f0 token + 40d57714f1b59f7132a9eba0db8d054095780421 briefed/grandparent token + 40d57714 token + 40d5771 token + 67187280a58b5349dda8b4e67b6e7c73b024ab10 briefed/grand-great-grandparent token + 67187280 token + 6718728 token + 9a483dfe token + 9a483df token + 178e77456dd6293acb52d7cb56d6aca2bd24464a token + 178e7745 token + 178e774 token + 74dc6b17 token + 74dc6b1 token + ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 token + ec580bf3 token + ec580bf token + fb043f04 token form as found, PUSH231 may land + PUSH230 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets171-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets171/seed-audit.md`, df token flipped DF_FREE 7766900736 to DF_FREE 7766900737, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets171-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets171-harness-postclean.log`), seed FAIL (`logs/phase-assets171-seed-postclean.log`), scratch absent verified (`logs/phase-assets171-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets171-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets171.py`, `logs/phase-assets171-*.log`.
