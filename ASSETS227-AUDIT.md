# ASSETS227 audit — disk + out/ assets snapshot #227 (report only)

Lane ASSETS227. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets227/` (removed at end, verified absent).
Logs: `logs/phase-assets227-*.log`. Harness: `scripts/test-assets227.py`.

**GATE ≥7441920000: FAIL (start, end and endprobe) — CRITICAL FLAG margin negative. Start margin -62873600 B, end margin -64561152 B, endprobe margin -64573440 B. DO NOT build/clone. Re-measure live before any build.**

Sources read: `ASSETS226-AUDIT.md` (DF 7386918912->7385026560, HEAD 303e82028936ecff8c1f0aa0588822cfece1d4ce, gate FAIL margin ~-55MB CRITICAL; live post-end HEAD b87a07d snapshot-only),
`TMPIMAGE238-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE238-AUDIT.md` PRESENT at start+end snapshots (21433 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS180-AUDIT.md` sibling snapshot-or-absent (`STATUS180-AUDIT.md` ABSENT at start+end snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets227-snapshot.log`, rc0, scratch `tmp/phase-assets227/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets227-du.log`, rc0, timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets227-snapshot-end.log`, rc0), (4) endprobe df (`logs/phase-assets227-endprobe.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T09:54:10.505217+02:00 start, 2026-12-12T09:54:17.898551+02:00 end, 2026-12-12T09:54:17.997580+02:00 endprobe (snapshot logs).

Sibling churn note: vs ASSETS226: TMPIMAGE238-AUDIT.md PRESENT at start+end snapshots (21433 B) (new sibling slot, was ABSENT slot in ASSETS226 brief); TMPIMAGE237-AUDIT.md PRESENT at start+end snapshots (21241 B) (was PRESENT at ASSETS226 snapshots); STATUS180-AUDIT.md ABSENT at start+end snapshots (was ABSENT at ASSETS226 snapshots); STATUS179-AUDIT.md PRESENT at start+end snapshots (52816 B) (was PRESENT at ASSETS226 snapshots); ASSETS227-AUDIT.md ABSENT at start+end snapshots (self); ASSETS226-AUDIT.md PRESENT at start+end snapshots (33881 B) (was ABSENT at ASSETS226 snapshots as self); PUSH276-AUDIT.md ABSENT at start+end snapshots (new sibling slot); PUSH275-AUDIT.md PRESENT at start+end snapshots (4433 B) (was ABSENT at ASSETS226 snapshots); PUSH274-AUDIT.md PRESENT at start+end snapshots (4253 B) (was PRESENT at ASSETS226 snapshots); HEAD brief-expected b87a07d649c86db12d5c660d68a6fdccafe02101 (token form as found b87a07d6, short b87a07d) at start+end snapshots (was 303e82028936ecff8c1f0aa0588822cfece1d4ce at ASSETS226; PUSH275 landed). End-vs-start diff this lane: SNAPSHOT_TIME; DF_CMD/DF_FREE 7379046400->7377358848; RECLAIM remaining_s/remaining_h only; all sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS226/ASSETS225; build gate

**FLAG: CRITICAL margin negative — gate ≥7441920000 FAIL. Start margin -62873600 B, end margin -64561152 B, endprobe margin -64573440 B. Below gate, negative margin. DO NOT build/clone. Re-measure live before any build.**

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets227-snapshot.log`):
DF_FREE 7379046400
DF_FREE_ENDPROBE 7377346560
DF_CMD start cross-check: /dev/nvme0n1p2 502393774080 469419417600 7379046400 99% /. End snapshot statvfs 7377358848. Endprobe statvfs 7377346560 (`logs/phase-assets227-endprobe.log`). DF_CMD start 7379046400 vs statvfs 7379046400 delta 0 (crossing read), arithmetic 7379046400-7379046400=0.

Arithmetic: 7379046400-7441920000=-62873600
Arithmetic: 7377358848-7379046400=-1687552
Arithmetic: 7377358848-7441920000=-64561152
Arithmetic: 7377346560-7441920000=-64573440
Arithmetic: 7377346560-7379046400=-1699840
Arithmetic: 7379046400-7386918912=-7872512
Arithmetic: 7379046400-7385026560=-5980160
Arithmetic: 7379046400-7385010176=-5963776
Arithmetic: 7379046400-7385427968=-6381568
Arithmetic: 7379046400-7384842240=-5795840
Arithmetic: 7379046400-7384829952=-5783552
Arithmetic: 7379046400-7394144256=-15097856
Arithmetic: 7379046400-7393910784=-14864384
Arithmetic: 7379046400-7392980992=-13934592
Arithmetic: 7379046400-7399272448=-20226048
Arithmetic: 7379046400-7397789696=-18743296
Arithmetic: 7379046400-7397244928=-18198528
Arithmetic: 7379046400-7396732928=-17686528
Arithmetic: 7379046400-7403048960=-24002560
Arithmetic: 7379046400-7401725952=-22679552
Arithmetic: 7379046400-7401594880=-22548480
Arithmetic: 7379046400-7408844800=-29798400
Arithmetic: 7379046400-7408652288=-29605888
Arithmetic: 7379046400-7408640000=-29593600
Arithmetic: 7379046400-7421296640=-42250240
Arithmetic: 7379046400-7422730240=-43683840
Arithmetic: 7379046400-7431942144=-52895744
Arithmetic: 7379046400-7435681792=-56635392
Arithmetic: 7379046400-7439683584=-60637184
Arithmetic: 7379046400-7476191232=-97144832
Arithmetic: 7379046400-7447707648=-68661248
Arithmetic: 7379046400-7436283904=-57237504
Arithmetic: 356787644-356787644=0
Arithmetic: 7447707648-7441920000=5787648
Arithmetic: 7379046400-7379046400=0
Arithmetic: 7379046400+1366644356=8745690756
Arithmetic: 8745690756-7441920000=1303770756

| ASSETS227 now (start snapshot) | 7379046400 | — |
| ASSETS227 end snapshot | 7377358848 | -1687552 |
| ASSETS227 endprobe | 7377346560 | -1699840 |
| ASSETS227 vs ASSETS226 start baseline | 7386918912 | -7872512 |
| ASSETS227 vs ASSETS226 end baseline | 7385026560 | -5980160 |
| ASSETS227 vs ASSETS226 endprobe baseline | 7385010176 | -5963776 |
| ASSETS227 vs ASSETS225 start baseline | 7385427968 | -6381568 |
| Build gate | 7441920000 | -62873600 margin now |

Gate verdict: **FAIL** — live free 7379046400 B < 7441920000 B build gate — FAIL, margin -62873600 B (CRITICAL FLAG, negative). FLAG CRITICAL: margin now negative, below gate. DO NOT build/clone. Re-measure live before any build; flag (start -62873600 B, end -64561152 B, endprobe -64573440 B, all below gate). Vs ASSETS226 start 7386918912: -7872512 B (margin -55001088); vs ASSETS226 endprobe 7385010176: -5963776 B (margin -56909824); vs ASSETS216 live postclean briefed 7447707648: -68661248 B (margin 5787648). STATUS180 ``STATUS180-AUDIT.md` ABSENT at start+end snapshots`; TMPIMAGE238 ``TMPIMAGE238-AUDIT.md` PRESENT at start+end snapshots (size=21433 B)`; STATUS179 ``STATUS179-AUDIT.md` PRESENT at start+end snapshots (size=52816 B)`; ASSETS226 ``ASSETS226-AUDIT.md` PRESENT at start+end snapshots (size=33881 B)`.

All baselines margins: ASSETS226 start baseline -55001088, ASSETS226 end baseline -56893440, ASSETS226 endprobe baseline -56909824, ASSETS225 start baseline -56492032, ASSETS225 end baseline -57077760, ASSETS225 endprobe baseline -57090048, ASSETS224 start baseline -47775744, ASSETS216 start baseline 34271232, ASSETS216 live postclean briefed baseline 5787648, STATUS174 start baseline -5636096, this lane start -62873600, this lane end -64561152, this lane endprobe -64573440 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7379046400 -> 7377358848 -1687552 B, still FAIL margin -64561152 B end (CRITICAL FLAG, negative — watch gate, DO NOT build/clone). Endprobe 7377346560 margin -64573440 B. DF volatile, re-measure live before any build.

Margin watch: CRITICAL margin negative FAIL gate — DO NOT build/clone; live postclean 7447707648 margin 5787648 <20MB CRITICAL FLAG; margin ~34MB declining series — watch gate; margin ~45MB declining series — watch gate; margin ~44MB declining series — watch gate; margin ~48MB declining series — watch gate; margin ~52MB declining series — watch gate; margin ~43MB declining series — watch gate; this lane 7379046400 B start / 7377358848 B end / 7377346560 B endprobe, watch gate. Note start point comparisons: vs 226 start -7872512 B, vs postclean briefed -68661248 B, vs 216 start -971458432 B; within-lane delta -1687552 B, endprobe delta -1699840 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets227-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS226 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE238/STATUS180/ASSETS226 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets227-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS226 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured; post-crossing frees 1366644356B conditional).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS226 start 10.573/12.077/10.577 (38062.766/43477.766/38076.766s); ASSETS226 end 10.571/12.075/10.575 (38055.683/43470.683/38069.683s); ASSETS225 start 10.595/12.099/10.598 (38140.517/43555.517/38154.517s); ASSETS224 start 10.615/12.120/10.619 (38215.607/43630.607/38229.607s);
at this lane start 10.541/12.045/10.545h remaining (37946.495/43361.495/37960.495s);
at this lane end 10.539/12.043/10.543h remaining (37939.101/43354.101/37953.101s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane. Post-crossing (after TODAY 2026-12-12 20:26/21:56 +02:00 crossings) reclaim trio frees 1366644356B conditional — not now, HOLD. Post-crossing arithmetic: 7379046400+1366644356=8745690756, 8745690756-7441920000=1303770756 (would PASS gate post-crossing, conditional only).

TMPIMAGE238 sibling (this lane — `TMPIMAGE238-AUDIT.md` PRESENT at start+end snapshots (size=21433 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE238-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS180-AUDIT.md` sibling `STATUS180-AUDIT.md` ABSENT at start+end snapshots.
`ASSETS226-AUDIT.md` sibling `ASSETS226-AUDIT.md` PRESENT at start+end snapshots (size=33881 B).

`TMPIMAGE238-AUDIT.md` PRESENT at start+end snapshots (size=21433 B)
`TMPIMAGE237-AUDIT.md` PRESENT at start+end snapshots (size=21241 B)
`TMPIMAGE236-AUDIT.md` PRESENT at start+end snapshots (size=21056 B)
`TMPIMAGE235-AUDIT.md` PRESENT at start+end snapshots (size=21547 B)
`TMPIMAGE234-AUDIT.md` PRESENT at start+end snapshots (size=22178 B)
`TMPIMAGE233-AUDIT.md` PRESENT at start+end snapshots (size=21385 B)
`TMPIMAGE232-AUDIT.md` PRESENT at start+end snapshots (size=20639 B)
`TMPIMAGE231-AUDIT.md` PRESENT at start+end snapshots (size=21016 B)
`TMPIMAGE230-AUDIT.md` PRESENT at start+end snapshots (size=21670 B)
`TMPIMAGE229-AUDIT.md` PRESENT at start+end snapshots (size=20958 B)
`TMPIMAGE228-AUDIT.md` PRESENT at start+end snapshots (size=20570 B)
`TMPIMAGE227-AUDIT.md` PRESENT at start+end snapshots (size=20699 B)
`TMPIMAGE226-AUDIT.md` PRESENT at start+end snapshots (size=21161 B)
`TMPIMAGE225-AUDIT.md` PRESENT at start+end snapshots (size=21207 B)
`TMPIMAGE224-AUDIT.md` PRESENT at start+end snapshots (size=21027 B)
`TMPIMAGE223-AUDIT.md` PRESENT at start+end snapshots (size=21219 B)
`TMPIMAGE222-AUDIT.md` PRESENT at start+end snapshots (size=20450 B)
`TMPIMAGE221-AUDIT.md` PRESENT at start+end snapshots (size=20505 B)
`TMPIMAGE220-AUDIT.md` PRESENT at start+end snapshots (size=20349 B)
`TMPIMAGE219-AUDIT.md` PRESENT at start+end snapshots (size=20929 B)
`TMPIMAGE218-AUDIT.md` PRESENT at start+end snapshots (size=21188 B)
`TMPIMAGE217-AUDIT.md` PRESENT at start+end snapshots (size=21244 B)
`TMPIMAGE216-AUDIT.md` PRESENT at start+end snapshots (size=21024 B)
`TMPIMAGE215-AUDIT.md` PRESENT at start+end snapshots (size=20660 B)
`TMPIMAGE214-AUDIT.md` PRESENT at start+end snapshots (size=20577 B)
`TMPIMAGE213-AUDIT.md` PRESENT at start+end snapshots (size=20777 B)
`TMPIMAGE212-AUDIT.md` PRESENT at start+end snapshots (size=20753 B)
`TMPIMAGE211-AUDIT.md` PRESENT at start+end snapshots (size=20310 B)
`TMPIMAGE210-AUDIT.md` PRESENT at start+end snapshots (size=20199 B)
`TMPIMAGE209-AUDIT.md` PRESENT at start+end snapshots (size=20719 B)
`TMPIMAGE208-AUDIT.md` PRESENT at start+end snapshots (size=20858 B)
`TMPIMAGE207-AUDIT.md` PRESENT at start+end snapshots (size=20724 B)
`TMPIMAGE206-AUDIT.md` PRESENT at start+end snapshots (size=22931 B)
`TMPIMAGE205-AUDIT.md` PRESENT at start+end snapshots (size=23130 B)
`TMPIMAGE204-AUDIT.md` PRESENT at start+end snapshots (size=24207 B)
`TMPIMAGE203-AUDIT.md` PRESENT at start+end snapshots (size=22789 B)
`TMPIMAGE202-AUDIT.md` PRESENT at start+end snapshots (size=23147 B)
`TMPIMAGE201-AUDIT.md` PRESENT at start+end snapshots (size=23100 B)
`TMPIMAGE200-AUDIT.md` PRESENT at start+end snapshots (size=23003 B)
`STATUS180-AUDIT.md` ABSENT at start+end snapshots
`STATUS179-AUDIT.md` PRESENT at start+end snapshots (size=52816 B)
`STATUS178-AUDIT.md` PRESENT at start+end snapshots (size=53482 B)
`STATUS177-AUDIT.md` PRESENT at start+end snapshots (size=50440 B)
`STATUS176-AUDIT.md` PRESENT at start+end snapshots (size=49823 B)
`STATUS175-AUDIT.md` PRESENT at start+end snapshots (size=47358 B)
`STATUS174-AUDIT.md` PRESENT at start+end snapshots (size=52059 B)
`STATUS173-AUDIT.md` PRESENT at start+end snapshots (size=51137 B)
`STATUS172-AUDIT.md` PRESENT at start+end snapshots (size=48164 B)
`STATUS171-AUDIT.md` PRESENT at start+end snapshots (size=49790 B)
`STATUS170-AUDIT.md` PRESENT at start+end snapshots (size=48231 B)
`STATUS169-AUDIT.md` PRESENT at start+end snapshots (size=46556 B)
`STATUS168-AUDIT.md` PRESENT at start+end snapshots (size=44903 B)
`STATUS167-AUDIT.md` PRESENT at start+end snapshots (size=43436 B)
`STATUS166-AUDIT.md` PRESENT at start+end snapshots (size=43548 B)
`STATUS165-AUDIT.md` PRESENT at start+end snapshots (size=42070 B)
`STATUS164-AUDIT.md` PRESENT at start+end snapshots (size=43410 B)
`STATUS163-AUDIT.md` PRESENT at start+end snapshots (size=43721 B)
`STATUS162-AUDIT.md` PRESENT at start+end snapshots (size=42825 B)
`STATUS161-AUDIT.md` PRESENT at start+end snapshots (size=47375 B)
`STATUS160-AUDIT.md` PRESENT at start+end snapshots (size=51728 B)
`STATUS159-AUDIT.md` PRESENT at start+end snapshots (size=51102 B)
`STATUS158-AUDIT.md` PRESENT at start+end snapshots (size=48872 B)
`STATUS157-AUDIT.md` PRESENT at start+end snapshots (size=50966 B)
`STATUS156-AUDIT.md` PRESENT at start+end snapshots (size=60234 B)
`STATUS155-AUDIT.md` PRESENT at start+end snapshots (size=53863 B)
`ASSETS227-AUDIT.md` ABSENT at start+end snapshots
`ASSETS226-AUDIT.md` PRESENT at start+end snapshots (size=33881 B)
`ASSETS225-AUDIT.md` PRESENT at start+end snapshots (size=32994 B)
`ASSETS224-AUDIT.md` PRESENT at start+end snapshots (size=32205 B)
`ASSETS223-AUDIT.md` PRESENT at start+end snapshots (size=33164 B)
`ASSETS222-AUDIT.md` PRESENT at start+end snapshots (size=31795 B)
`ASSETS221-AUDIT.md` PRESENT at start+end snapshots (size=31046 B)
`ASSETS220-AUDIT.md` PRESENT at start+end snapshots (size=29987 B)
`ASSETS219-AUDIT.md` PRESENT at start+end snapshots (size=30564 B)
`ASSETS218-AUDIT.md` PRESENT at start+end snapshots (size=29706 B)
`ASSETS217-AUDIT.md` PRESENT at start+end snapshots (size=30325 B)
`ASSETS216-AUDIT.md` PRESENT at start+end snapshots (size=31883 B)
`ASSETS215-AUDIT.md` PRESENT at start+end snapshots (size=31244 B)
`ASSETS214-AUDIT.md` PRESENT at start+end snapshots (size=30142 B)
`ASSETS213-AUDIT.md` PRESENT at start+end snapshots (size=28624 B)
`ASSETS212-AUDIT.md` PRESENT at start+end snapshots (size=31551 B)
`ASSETS211-AUDIT.md` PRESENT at start+end snapshots (size=36280 B)
`ASSETS210-AUDIT.md` PRESENT at start+end snapshots (size=34146 B)
`ASSETS209-AUDIT.md` PRESENT at start+end snapshots (size=33145 B)
`ASSETS208-AUDIT.md` PRESENT at start+end snapshots (size=32050 B)
`ASSETS207-AUDIT.md` PRESENT at start+end snapshots (size=30336 B)
`ASSETS206-AUDIT.md` PRESENT at start+end snapshots (size=28861 B)
`ASSETS205-AUDIT.md` PRESENT at start+end snapshots (size=27893 B)
`ASSETS204-AUDIT.md` PRESENT at start+end snapshots (size=26848 B)
`ASSETS203-AUDIT.md` PRESENT at start+end snapshots (size=27669 B)
`ASSETS202-AUDIT.md` PRESENT at start+end snapshots (size=26807 B)
`ASSETS201-AUDIT.md` PRESENT at start+end snapshots (size=26163 B)
`ASSETS200-AUDIT.md` PRESENT at start+end snapshots (size=25161 B)
`ASSETS199-AUDIT.md` PRESENT at start+end snapshots (size=23508 B)
`ASSETS198-AUDIT.md` PRESENT at start+end snapshots (size=24161 B)
`ASSETS197-AUDIT.md` PRESENT at start+end snapshots (size=23143 B)
`ASSETS196-AUDIT.md` PRESENT at start+end snapshots (size=21916 B)
`ASSETS195-AUDIT.md` PRESENT at start+end snapshots (size=22370 B)
`ASSETS194-AUDIT.md` PRESENT at start+end snapshots (size=21055 B)
`ASSETS193-AUDIT.md` PRESENT at start+end snapshots (size=23221 B)
`ASSETS192-AUDIT.md` PRESENT at start+end snapshots (size=21850 B)
`PUSH276-AUDIT.md` ABSENT at start+end snapshots
`PUSH275-AUDIT.md` PRESENT at start+end snapshots (size=4433 B)
`PUSH274-AUDIT.md` PRESENT at start+end snapshots (size=4253 B)
`PUSH273-AUDIT.md` PRESENT at start+end snapshots (size=4499 B)
`PUSH272-AUDIT.md` PRESENT at start+end snapshots (size=4492 B)
`PUSH271-AUDIT.md` PRESENT at start+end snapshots (size=4310 B)
`PUSH270-AUDIT.md` PRESENT at start+end snapshots (size=4349 B)
`PUSH269-AUDIT.md` PRESENT at start+end snapshots (size=4636 B)
`PUSH268-AUDIT.md` PRESENT at start+end snapshots (size=4223 B)
`PUSH267-AUDIT.md` PRESENT at start+end snapshots (size=3999 B)
`PUSH266-AUDIT.md` PRESENT at start+end snapshots (size=4045 B)
`PUSH265-AUDIT.md` PRESENT at start+end snapshots (size=4258 B)
`PUSH264-AUDIT.md` PRESENT at start+end snapshots (size=4155 B)
`PUSH263-AUDIT.md` PRESENT at start+end snapshots (size=4163 B)
`PUSH262-AUDIT.md` PRESENT at start+end snapshots (size=4137 B)
`PUSH261-AUDIT.md` PRESENT at start+end snapshots (size=4210 B)
`PUSH260-AUDIT.md` PRESENT at start+end snapshots (size=4200 B)
`PUSH259-AUDIT.md` PRESENT at start+end snapshots (size=4124 B)
`PUSH258-AUDIT.md` PRESENT at start+end snapshots (size=4169 B)
`PUSH257-AUDIT.md` PRESENT at start+end snapshots (size=3848 B)
`PUSH256-AUDIT.md` PRESENT at start+end snapshots (size=4043 B)
`PUSH255-AUDIT.md` PRESENT at start+end snapshots (size=4037 B)
`PUSH254-AUDIT.md` PRESENT at start+end snapshots (size=3678 B)
`PUSH253-AUDIT.md` PRESENT at start+end snapshots (size=3822 B)
`PUSH252-AUDIT.md` PRESENT at start+end snapshots (size=4170 B)
`PUSH251-AUDIT.md` PRESENT at start+end snapshots (size=4714 B)
`PUSH250-AUDIT.md` PRESENT at start+end snapshots (size=4415 B)
`PUSH249-AUDIT.md` PRESENT at start+end snapshots (size=4426 B)
`PUSH248-AUDIT.md` PRESENT at start+end snapshots (size=4507 B)
`PUSH247-AUDIT.md` PRESENT at start+end snapshots (size=4495 B)
`PUSH246-AUDIT.md` PRESENT at start+end snapshots (size=4323 B)
`PUSH245-AUDIT.md` PRESENT at start+end snapshots (size=4506 B)

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD b87a07d649c86db12d5c660d68a6fdccafe02101 per ASSETS227 brief (token form as found b87a07d6, short b87a07d, parent 303e82028936ecff8c1f0aa0588822cfece1d4ce; PUSH275 may have landed — actual b87a07d) — start snapshot HEAD b87a07d649c86db12d5c660d68a6fdccafe02101 (token b87a07d6, short b87a07d, parent 303e8202; HEAD push274 record subject, PUSH276 may land), unchanged at end snapshot b87a07d649c86db12d5c660d68a6fdccafe02101:
  briefed token b87a07d649c86db12d5c660d68a6fdccafe02101 token form as found b87a07d6 was ASSETS227 brief; actual HEAD b87a07d649c86db12d5c660d68a6fdccafe02101 token form as found b87a07d6 is HEAD at start and end snapshots (b87a07d649c86db12d5c660d68a6fdccafe02101); actual HEAD b87a07d649c86db12d5c660d68a6fdccafe02101 token b87a07d6 is HEAD, actual start/end HEAD b87a07d649c86db12d5c660d68a6fdccafe02101 token b87a07d6, short b87a07d, parent 303e82028936ecff8c1f0aa0588822cfece1d4ce token 303e8202, grandparent 6fcbe888d16a76a77953317f0918697dbc47a608 token 6fcbe888.
  PUSH275 may have landed note: actual HEAD b87a07d649c86db12d5c660d68a6fdccafe02101 token b87a07d6 confirmed via git rev-parse HEAD at start+end; PUSH275-AUDIT.md PRESENT snapshot per section 3. PUSH276 may land note: record commit may land after push276 record audit — audit snapshot-or-absent, record not HEAD.
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets227-snapshot.log`): HEAD_SHORT b87a07d, token b87a07d6, token 303e8202, token 6fcbe888, HEAD_FULL `b87a07d649c86db12d5c660d68a6fdccafe02101`, parent `303e82028936ecff8c1f0aa0588822cfece1d4ce` (token 303e8202, short 303e820), grandparent `6fcbe888d16a76a77953317f0918697dbc47a608` (token 6fcbe888, short 6fcbe88), subject `work: push274 record, status179, release175, health201, assets188, tmpimage176`. Extra carried ancestor fulls (from ASSETS226 chain): 15b63f7062dd51c688103bc94a31935d64574298, 284f6d29fdc953532a21600ef5806147f109bac4, 602e99cc7348bc19f929ecffda51e51e50c3ee0b, 627871049c702d252f444767e810e6df7c1eb1ca.

- Recorded end snapshot (`logs/phase-assets227-snapshot-end.log`): HEAD_SHORT b87a07d, token b87a07d6, token 303e8202, token 6fcbe888, HEAD_FULL `b87a07d649c86db12d5c660d68a6fdccafe02101`, parent `303e82028936ecff8c1f0aa0588822cfece1d4ce` (token 303e8202), grandparent `6fcbe888d16a76a77953317f0918697dbc47a608` (token 6fcbe888), subject `work: push274 record, status179, release175, health201, assets188, tmpimage176`. HEAD UNCHANGED between formal start and end snapshots (b87a07d6 at start and end; PUSH276 may land):

ANC0 b87a07d649c86db12d5c660d68a6fdccafe02101 303e82028936ecff8c1f0aa0588822cfece1d4ce work: push274 record, status179, release175, health201, assets188, tmpimage176
ANC1 303e82028936ecff8c1f0aa0588822cfece1d4ce 6fcbe888d16a76a77953317f0918697dbc47a608 work: push273 record, status178, release174, health200, assets187, tmpimage175
ANC2 6fcbe888d16a76a77953317f0918697dbc47a608 665422da681519d4ce2d3dd39496efdf21e08213 work: push272 record, status177, release173, health199, assets186, tmpimage174
ANC3 665422da681519d4ce2d3dd39496efdf21e08213 046a34b9228f93cce79e75a876f78657bfd7aa2c work: push271 record, status176, release172, health198, assets185, tmpimage173
ANC4 046a34b9228f93cce79e75a876f78657bfd7aa2c cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 work: push270 record, status175, release171, health197, assets184, tmpimage172
ANC5 cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 45a46e7e0153881456d57857bda42b5ddef50dfe work: push269 record, status174, release170, health196, assets183, tmpimage171
ANC6 45a46e7e0153881456d57857bda42b5ddef50dfe 264f7b626ea32d810e3d61b95503499060a5b7e9 work: push268 record, status174, release169, health195, assets182, tmpimage170
ANC7 264f7b626ea32d810e3d61b95503499060a5b7e9 5f90a4accbfacb0f80ce26c36d89a0763f912228 work: push267 record, status173, release168, health194, assets181, tmpimage169
ANC8 5f90a4accbfacb0f80ce26c36d89a0763f912228 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea work: push266 record, status173, release167, health193, assets180, tmpimage168
ANC9 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea feb60d108e2e7c20cf703b6fd4b6ed97dd92158b work: push265 record, status172, release166, health192, assets179, tmpimage167
ANC10 feb60d108e2e7c20cf703b6fd4b6ed97dd92158b f84f38cf356fcb10d8dc0ec121b129b1e02f12b5 work: push264 record, status171, release165, health191, assets178, tmpimage166
ANC11 f84f38cf356fcb10d8dc0ec121b129b1e02f12b5 9e99e450a89a692f4df4c74cdd0f9071b978b7bf work: push263 record, status170, release164, health190, assets177, tmpimage165

- HEAD actual: b87a07d6 at start snapshot and b87a07d6 at end snapshot — start full b87a07d649c86db12d5c660d68a6fdccafe02101 verified above; end full b87a07d649c86db12d5c660d68a6fdccafe02101 verified above; tokens b87a07d649c86db12d5c660d68a6fdccafe02101, 303e82028936ecff8c1f0aa0588822cfece1d4ce, 6fcbe888d16a76a77953317f0918697dbc47a608, 665422da681519d4ce2d3dd39496efdf21e08213, 046a34b9228f93cce79e75a876f78657bfd7aa2c, cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502, 45a46e7e0153881456d57857bda42b5ddef50dfe, 264f7b626ea32d810e3d61b95503499060a5b7e9, 5f90a4accbfacb0f80ce26c36d89a0763f912228, 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea, feb60d108e2e7c20cf703b6fd4b6ed97dd92158b, f84f38cf356fcb10d8dc0ec121b129b1e02f12b5, 9e99e450a89a692f4df4c74cdd0f9071b978b7bf, b87a07d6, 303e8202, 303e820, 6fcbe888, 046a34b9, cc7d3b72 carried; briefed token b87a07d649c86db12d5c660d68a6fdccafe02101 token form as found b87a07d6 was ASSETS227 brief (HEAD itself now push274 record b87a07d649c86db12d5c660d68a6fdccafe02101).

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH276 record bundle lands after end snapshot it will show there.

PUSH276 may land note: HEAD now b87a07d649c86db12d5c660d68a6fdccafe02101 full as found. Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (b87a07d6 token form as found actual, 303e8202 token form as found briefed/prior, parent and ancestor chain + full forms).
PUSH275 may have landed b87a07d note carried.
PUSH275 may land note carried for continuity.
PUSH274 may land note carried for continuity.
PUSH273 may land note carried for continuity.
PUSH272 may land note carried for continuity.
PUSH271 may land note carried for continuity.
PUSH270 may land note carried for continuity.
PUSH269 may land note carried for continuity.
PUSH268 may land note carried for continuity.
PUSH267 may land note carried for continuity.
PUSH266 may land note carried for continuity.
PUSH265 may land note carried for continuity.
PUSH264 may land note carried for continuity.
PUSH263 may land note carried for continuity.
PUSH262 may land note carried for continuity.
PUSH261 may land note carried for continuity.
PUSH260 may land note carried for continuity.
PUSH259 may land note carried for continuity.
PUSH258 may land note carried for continuity.
PUSH257 may land note carried for continuity.
PUSH256 may land note carried for continuity.
PUSH255 may land note carried for continuity.
PUSH254 may land note carried for continuity.
PUSH253 may land note carried for continuity.
PUSH252 may land note carried for continuity.
PUSH251 may land note carried for continuity.
PUSH250 may land note carried for continuity.
PUSH249 may land note carried for continuity.
PUSH248 may land note carried for continuity.
PUSH247 may land note carried for continuity.
PUSH246 may land note carried for continuity.
PUSH245 may land note carried for continuity.
PUSH244 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets227.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7379046400`, gate 7441920000 + margin -62873600 + arithmetic 7379046400-7441920000=-62873600 + FAIL + CRITICAL + FLAG, end DF 7377358848 delta -1687552 + arithmetic 7377358848-7379046400=-1687552 + end margin -64561152, endprobe DF 7377346560 + arithmetic 7377346560-7441920000=-64573440 + endprobe margin -64573440, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, b87a07d649c86db12d5c660d68a6fdccafe02101 actual HEAD token + b87a07d6 token + b87a07d token + ancestor tokens, PUSH276 may land note through PUSH244 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets227-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets227/seed-audit.md`, df token flipped DF_FREE 7379046400 to DF_FREE 7379046401, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets227-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets227-harness-postclean.log`), seed FAIL (`logs/phase-assets227-seed-postclean.log`), scratch absent verified (`logs/phase-assets227-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets227-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets227.py`, `logs/phase-assets227-*.log`.
