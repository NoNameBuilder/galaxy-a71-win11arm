# ASSETS213 audit — disk + out/ assets snapshot #213 (report only)

Lane ASSETS213. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets213/` (removed at end, verified absent).
Logs: `logs/phase-assets213-*.log`. Harness: `scripts/test-assets213.py`.

**GATE ≥7441920000: PASS (start and end) but FLAG margin <100MB — start margin 52154368 B (~52MB), end margin 51052544 B (~51MB), declining. Re-measure live before any build.**

Sources read: `ASSETS212-AUDIT.md` (DF 7502110720->7501078528, HEAD snapshot c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 token form as found c2f0b33f, PUSH263 may land note carried, margin ~59MB FLAG),
`TMPIMAGE222-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE222-AUDIT.md` PRESENT at start+end snapshots (20450 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS171-AUDIT.md` sibling snapshot-or-absent (`STATUS171-AUDIT.md` ABSENT at start+end snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets213-snapshot.log`, rc0, scratch `tmp/phase-assets213/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets213-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets213-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T09:00:45.871263+02:00 start, 2026-12-12T09:00:49.130491+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS212: TMPIMAGE222-AUDIT.md PRESENT at start+end snapshots (20450 B) (new sibling slot, was ABSENT at ASSETS212 snapshots as absence analogue); TMPIMAGE221-AUDIT.md PRESENT at start+end snapshots (20505 B) (was PRESENT at ASSETS212 snapshots); STATUS171-AUDIT.md ABSENT at start+end snapshots (new sibling slot); STATUS170-AUDIT.md PRESENT at start+end snapshots (48231 B) (was PRESENT at ASSETS212 snapshots); ASSETS213-AUDIT.md ABSENT at start+end snapshots (self); ASSETS212-AUDIT.md PRESENT at start+end snapshots (31551 B) (was ABSENT at ASSETS212 snapshots as self); PUSH263-AUDIT.md ABSENT at start+end snapshots (new sibling slot, PUSH263 may land note); PUSH262-AUDIT.md PRESENT at start+end snapshots (4137 B) (was PRESENT at ASSETS212 snapshots); HEAD brief-expected token c2f0b33... (token form as found c2f0b33f, short c2f0b33, full c2f0b33ff3276807a9fe69e0d1c612009b6a37a1) -> start snapshot actual full 9e99e450a89a692f4df4c74cdd0f9071b978b7bf (token 9e99e450, short 9e99e45; parent c2f0b33f, HEAD push262 record commit at snapshots, PUSH263 may land note); end snapshot actual same 9e99e450a89a692f4df4c74cdd0f9071b978b7bf unchanged. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; DF_CMD; RECLAIM remaining_s/h rounding only; all sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS212/STATUS170/TMPIMAGE222; build gate

**FLAG: margin <100MB — watch gate ≥7441920000 closely. Start margin 52154368 B (~52MB), end margin 51052544 B (~51MB). PASS but <100MB, declining. Gate ≥7441920000: PASS (start and end). Re-measure live before any build.**

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets213-snapshot.log`):
DF_FREE 7494074368
DF_CMD start cross-check: /dev/nvme0n1p2 502393774080 469304389632 7494074368 99% / (matches statvfs token this lane). End snapshot statvfs and df both 7492972544.

Arithmetic: 7494074368-7441920000=52154368
Arithmetic: 7492972544-7494074368=-1101824
Arithmetic: 7492972544-7441920000=51052544
Arithmetic: 7494074368-7502110720=-8036352
Arithmetic: 7494074368-7501078528=-7004160
Arithmetic: 7494074368-7507976192=-13901824
Arithmetic: 7494074368-7510618112=-16543744
Arithmetic: 7494074368-7511392256=-17317888
Arithmetic: 7494074368-7510851584=-16777216
Arithmetic: 7494074368-7509372928=-15298560
Arithmetic: 7494074368-7509770240=-15695872
Arithmetic: 7494074368-7522009088=-27934720
Arithmetic: 7494074368-7521783808=-27709440
Arithmetic: 7494074368-7514079232=-20004864
Arithmetic: 7494074368-7513812992=-19738624
Arithmetic: 356787644-356787644=0

| ASSETS213 now (start snapshot) | 7494074368 | — |
| ASSETS213 end snapshot | 7492972544 | -1101824 |
| ASSETS213 vs ASSETS212 start baseline | 7502110720 | -8036352 |
| ASSETS213 vs ASSETS212 end baseline | 7501078528 | -7004160 |
| ASSETS213 vs ASSETS211 start baseline | 7507976192 | -13901824 |
| ASSETS213 vs ASSETS211 end baseline | 7510618112 | -16543744 |
| ASSETS213 vs STATUS170 start baseline | 7511392256 | -17317888 |
| ASSETS213 vs STATUS170 end baseline | 7510851584 | -16777216 |
| ASSETS213 vs TMPIMAGE221 probe baseline | 7509372928 | -15298560 |
| ASSETS213 vs TMPIMAGE220 probe baseline | 7509770240 | -15695872 |
| ASSETS213 vs ASSETS210 start baseline | 7522009088 | -27934720 |
| ASSETS213 vs ASSETS210 end baseline | 7521783808 | -27709440 |
| ASSETS213 vs STATUS169 start baseline | 7514079232 | -20004864 |
| ASSETS213 vs STATUS169 end baseline | 7513812992 | -19738624 |
| Build gate | 7441920000 | 52154368 margin now |

Gate verdict: **PASS** — live free 7494074368 B ≥ 7441920000 B build gate — PASS, margin +52154368 B. FLAG: margin now ~52MB, below 100MB — watch gate ≥7441920000 closely, re-measure live before any build. Vs ASSETS212 start 7502110720: -8036352 B (margin +60190720); vs ASSETS212 end 7501078528: -7004160 B (margin +59158528); vs ASSETS211 start 7507976192: -13901824 B (margin +66056192); vs ASSETS211 end 7510618112: -16543744 B (margin +68698112); vs STATUS170 start 7511392256: -17317888 B (margin +69472256); vs STATUS170 end 7510851584: -16777216 B (margin +68931584); vs TMPIMAGE221 probe 7509372928: -15298560 B (margin +67452928); vs TMPIMAGE220 probe 7509770240: -15695872 B (margin +67850240). STATUS171 `STATUS171-AUDIT.md` ABSENT at start+end snapshots; TMPIMAGE222 `TMPIMAGE222-AUDIT.md` PRESENT at start+end snapshots (20450 B); TMPIMAGE221 `TMPIMAGE221-AUDIT.md` PRESENT at start+end snapshots (20505 B); ASSETS212 `ASSETS212-AUDIT.md` PRESENT at start+end snapshots (31551 B).

All baselines margins: ASSETS212 start baseline +60190720, ASSETS212 end baseline +59158528, ASSETS211 start baseline +66056192, ASSETS211 end baseline +68698112, STATUS170 start baseline +69472256, STATUS170 end baseline +68931584, TMPIMAGE221 probe baseline +67452928, TMPIMAGE220 probe baseline +67850240, ASSETS210 start baseline +80089088, ASSETS210 end baseline +79863808, STATUS169 start baseline +72159232, STATUS169 end baseline +71892992; this lane start +52154368; this lane end +51052544 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7494074368 -> 7492972544 -1101824 B, still PASS margin +51052544 B end (still below 100MB, ~51MB — watch gate). DF volatile, re-measure live before any build.

Margin watch: margin ~52MB declining series — watch gate; margin ~51MB declining series — watch gate (end snapshot); margin ~60MB declining series — watch gate (ASSETS212 start +60190720); margin ~59MB declining series — watch gate (ASSETS212 end +59158528); margin ~66MB declining series — watch gate (ASSETS211); margin ~69MB declining series — watch gate (ASSETS211 end +68698112); margin ~72MB declining series — watch gate (STATUS169); this lane 7494074368 B start / 7492972544 B end, watch gate. Note start point 7494074368 comparisons: vs 212 start -8036352 B, vs 212 end -7004160 B, vs 211 start -13901824 B, vs 211 end -16543744 B, vs STATUS170 start -17317888 B, vs STATUS170 end -16777216 B, vs TMPIMAGE221 probe -15298560 B, vs TMPIMAGE220 probe -15695872 B, vs 210 start -27934720 B, vs 210 end -27709440 B, vs STATUS169 start -20004864 B, vs STATUS169 end -19738624 B; within-lane delta -1101824 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets213-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS212 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE222/STATUS171/ASSETS212 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets213-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS212 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS212 start 11.463/12.968/11.467 (41268.329/46683.329/41282.329s); ASSETS212 end 11.459/12.964/11.463 (41253.918/46668.918/41267.918s);
at this lane start 11.431/12.935/11.435h remaining (41151.129/46566.129/41165.129s);
at this lane end 11.430/12.934/11.434h remaining (41147.870/46562.870/41161.870s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE222 sibling (this lane — `TMPIMAGE222-AUDIT.md` PRESENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE222-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS171-AUDIT.md` sibling `STATUS171-AUDIT.md` ABSENT at start+end snapshots.
`ASSETS212-AUDIT.md` sibling `ASSETS212-AUDIT.md` PRESENT at start+end snapshots (31551 B).

`TMPIMAGE222-AUDIT.md` PRESENT at start+end snapshots (20450 B)
`TMPIMAGE221-AUDIT.md` PRESENT at start+end snapshots (20505 B)
`TMPIMAGE220-AUDIT.md` PRESENT at start+end snapshots (20349 B)
`TMPIMAGE219-AUDIT.md` PRESENT at start+end snapshots (20929 B)
`TMPIMAGE218-AUDIT.md` PRESENT at start+end snapshots (21188 B)
`TMPIMAGE217-AUDIT.md` PRESENT at start+end snapshots (21244 B)
`TMPIMAGE216-AUDIT.md` PRESENT at start+end snapshots (21024 B)
`TMPIMAGE215-AUDIT.md` PRESENT at start+end snapshots (20660 B)
`TMPIMAGE214-AUDIT.md` PRESENT at start+end snapshots (20577 B)
`TMPIMAGE213-AUDIT.md` PRESENT at start+end snapshots (20777 B)
`TMPIMAGE212-AUDIT.md` PRESENT at start+end snapshots (20753 B)
`TMPIMAGE211-AUDIT.md` PRESENT at start+end snapshots (20310 B)
`TMPIMAGE210-AUDIT.md` PRESENT at start+end snapshots (20199 B)
`TMPIMAGE209-AUDIT.md` PRESENT at start+end snapshots (20719 B)
`TMPIMAGE208-AUDIT.md` PRESENT at start+end snapshots (20858 B)
`TMPIMAGE207-AUDIT.md` PRESENT at start+end snapshots (20724 B)
`TMPIMAGE206-AUDIT.md` PRESENT at start+end snapshots (22931 B)
`TMPIMAGE205-AUDIT.md` PRESENT at start+end snapshots (23130 B)
`TMPIMAGE204-AUDIT.md` PRESENT at start+end snapshots (24207 B)
`TMPIMAGE203-AUDIT.md` PRESENT at start+end snapshots (22789 B)
`TMPIMAGE202-AUDIT.md` PRESENT at start+end snapshots (23147 B)
`TMPIMAGE201-AUDIT.md` PRESENT at start+end snapshots (23100 B)
`TMPIMAGE200-AUDIT.md` PRESENT at start+end snapshots (23003 B)
`TMPIMAGE199-AUDIT.md` PRESENT at start+end snapshots (22768 B)
`TMPIMAGE198-AUDIT.md` PRESENT at start+end snapshots (22487 B)
`STATUS171-AUDIT.md` ABSENT at start+end snapshots
`STATUS170-AUDIT.md` PRESENT at start+end snapshots (48231 B)
`STATUS169-AUDIT.md` PRESENT at start+end snapshots (46556 B)
`STATUS168-AUDIT.md` PRESENT at start+end snapshots (44903 B)
`STATUS167-AUDIT.md` PRESENT at start+end snapshots (43436 B)
`STATUS166-AUDIT.md` PRESENT at start+end snapshots (43548 B)
`STATUS165-AUDIT.md` PRESENT at start+end snapshots (42070 B)
`STATUS164-AUDIT.md` PRESENT at start+end snapshots (43410 B)
`STATUS163-AUDIT.md` PRESENT at start+end snapshots (43721 B)
`STATUS162-AUDIT.md` PRESENT at start+end snapshots (42825 B)
`STATUS161-AUDIT.md` PRESENT at start+end snapshots (47375 B)
`STATUS160-AUDIT.md` PRESENT at start+end snapshots (51728 B)
`STATUS159-AUDIT.md` PRESENT at start+end snapshots (51102 B)
`STATUS158-AUDIT.md` PRESENT at start+end snapshots (48872 B)
`STATUS157-AUDIT.md` PRESENT at start+end snapshots (50966 B)
`STATUS156-AUDIT.md` PRESENT at start+end snapshots (60234 B)
`STATUS155-AUDIT.md` PRESENT at start+end snapshots (53863 B)
`STATUS154-AUDIT.md` PRESENT at start+end snapshots (54695 B)
`STATUS153-AUDIT.md` PRESENT at start+end snapshots (51324 B)
`ASSETS213-AUDIT.md` ABSENT at start+end snapshots
`ASSETS212-AUDIT.md` PRESENT at start+end snapshots (31551 B)
`ASSETS211-AUDIT.md` PRESENT at start+end snapshots (36280 B)
`ASSETS210-AUDIT.md` PRESENT at start+end snapshots (34146 B)
`ASSETS209-AUDIT.md` PRESENT at start+end snapshots (33145 B)
`ASSETS208-AUDIT.md` PRESENT at start+end snapshots (32050 B)
`ASSETS207-AUDIT.md` PRESENT at start+end snapshots (30336 B)
`ASSETS206-AUDIT.md` PRESENT at start+end snapshots (28861 B)
`ASSETS205-AUDIT.md` PRESENT at start+end snapshots (27893 B)
`ASSETS204-AUDIT.md` PRESENT at start+end snapshots (26848 B)
`ASSETS203-AUDIT.md` PRESENT at start+end snapshots (27669 B)
`ASSETS202-AUDIT.md` PRESENT at start+end snapshots (26807 B)
`ASSETS201-AUDIT.md` PRESENT at start+end snapshots (26163 B)
`ASSETS200-AUDIT.md` PRESENT at start+end snapshots (25161 B)
`ASSETS199-AUDIT.md` PRESENT at start+end snapshots (23508 B)
`ASSETS198-AUDIT.md` PRESENT at start+end snapshots (24161 B)
`ASSETS197-AUDIT.md` PRESENT at start+end snapshots (23143 B)
`ASSETS196-AUDIT.md` PRESENT at start+end snapshots (21916 B)
`ASSETS195-AUDIT.md` PRESENT at start+end snapshots (22370 B)
`ASSETS194-AUDIT.md` PRESENT at start+end snapshots (21055 B)
`ASSETS193-AUDIT.md` PRESENT at start+end snapshots (23221 B)
`ASSETS192-AUDIT.md` PRESENT at start+end snapshots (21850 B)
`ASSETS191-AUDIT.md` PRESENT at start+end snapshots (20374 B)
`PUSH263-AUDIT.md` ABSENT at start+end snapshots
`PUSH262-AUDIT.md` PRESENT at start+end snapshots (4137 B)
`PUSH261-AUDIT.md` PRESENT at start+end snapshots (4210 B)
`PUSH260-AUDIT.md` PRESENT at start+end snapshots (4200 B)
`PUSH259-AUDIT.md` PRESENT at start+end snapshots (4124 B)
`PUSH258-AUDIT.md` PRESENT at start+end snapshots (4169 B)
`PUSH257-AUDIT.md` PRESENT at start+end snapshots (3848 B)
`PUSH256-AUDIT.md` PRESENT at start+end snapshots (4043 B)
`PUSH255-AUDIT.md` PRESENT at start+end snapshots (4037 B)
`PUSH254-AUDIT.md` PRESENT at start+end snapshots (3678 B)
`PUSH253-AUDIT.md` PRESENT at start+end snapshots (3822 B)
`PUSH252-AUDIT.md` PRESENT at start+end snapshots (4170 B)
`PUSH251-AUDIT.md` PRESENT at start+end snapshots (4714 B)
`PUSH250-AUDIT.md` PRESENT at start+end snapshots (4415 B)
`PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B)
`PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B)
`PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B)
`PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B)
`PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B)
`PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B)
`PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B)

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD c2f0b33... per brief/ASSETS212 (token form as found `c2f0b33f`, short `c2f0b33`, PUSH263 may land) — start snapshot HEAD 9e99e450a89a692f4df4c74cdd0f9071b978b7bf (token 9e99e450, short 9e99e45, parent c2f0b33f; HEAD push262 record commit at snapshots, PUSH263 may land), unchanged at end snapshot 9e99e450a89a692f4df4c74cdd0f9071b978b7bf:
  briefed token c2f0b33... found as parent of HEAD at start and end snapshots (c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 token form as found c2f0b33f); actual HEAD 9e99e450a89a692f4df4c74cdd0f9071b978b7bf token 9e99e450 is HEAD, actual start/end HEAD 9e99e450a89a692f4df4c74cdd0f9071b978b7bf token 9e99e450, short 9e99e45, parent c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 token c2f0b33f, grandparent 0a1a50d0490fe816f3232a587f84af70e4927d56 token 0a1a50d0.
  PUSH263 audit ABSENT at start+end snapshots and HEAD is push262 record commit; PUSH262 audit PRESENT at start+end snapshots (4137 B); PUSH261 audit PRESENT at start+end snapshots (4210 B); PUSH263 may land (record commit may land after push263 record audit).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets213-snapshot.log`): HEAD_SHORT 9e99e45, token 9e99e450, token 9e99e45, token c2f0b33f, token c2f0b33, token 0a1a50d0, token 0a1a50d, token fc7953ca, token fc7953c, token 45cb0983, token 45cb098, token 15b63f70, token 15b63f7, token 284f6d29, token 284f6d2, token 602e99cc, token 602e99c, token 62787104, token 6278710, token f5e76ef2, token f5e76ef, token 8c4651fc, token 8c4651f, token 8cedc7c2, token 8cedc7c, token 21bbaf8a, token 21bbaf8, HEAD_FULL `9e99e450a89a692f4df4c74cdd0f9071b978b7bf`, parent `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` (token c2f0b33f, short c2f0b33), grandparent `0a1a50d0490fe816f3232a587f84af70e4927d56` (token 0a1a50d0, short 0a1a50d), subject `work: push262 record, status169, release163, health189, assets176, tmpimage164`.

- Recorded end snapshot (`logs/phase-assets213-snapshot-end.log`): HEAD_SHORT 9e99e45, token 9e99e450, token 9e99e45, token c2f0b33f, token c2f0b33, token 0a1a50d0, token 0a1a50d, token fc7953ca, token fc7953c, token 45cb0983, token 45cb098, token 15b63f70, token 15b63f7, token 284f6d29, token 284f6d2, token 602e99cc, token 602e99c, token 62787104, token 6278710, token f5e76ef2, token f5e76ef, token 8c4651fc, token 8c4651f, HEAD_FULL `9e99e450a89a692f4df4c74cdd0f9071b978b7bf`, parent `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` (token c2f0b33f), grandparent `0a1a50d0490fe816f3232a587f84af70e4927d56` (token 0a1a50d0), subject `work: push262 record, status169, release163, health189, assets176, tmpimage164`. HEAD UNCHANGED between formal start and end snapshots (9e99e450 at start and end; PUSH263 may land):

ANC0 9e99e450a89a692f4df4c74cdd0f9071b978b7bf c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 work: push262 record, status169, release163, health189, assets176, tmpimage164
ANC1 c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 0a1a50d0490fe816f3232a587f84af70e4927d56 work: push261 record, status168, release162, health188, assets175, tmpimage163
ANC2 0a1a50d0490fe816f3232a587f84af70e4927d56 fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 work: push260 record, status167, release161, health187, assets174, tmpimage162
ANC3 fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 45cb09838371c3630578f654411dc52fe5c5a62e work: push259 record, status166, release160, health186, assets173, tmpimage161
ANC4 45cb09838371c3630578f654411dc52fe5c5a62e 15b63f7062dd51c688103bc94a31935d64574298 work: push258 record, status165, release159, health185, assets172, tmpimage160
ANC5 15b63f7062dd51c688103bc94a31935d64574298 284f6d29fdc953532a21600ef5806147f109bac4 work: push257 record, status164, release158, health184, assets171, tmpimage159
ANC6 284f6d29fdc953532a21600ef5806147f109bac4 602e99cc7348bc19f929ecffda51e51e50c3ee0b work: push256 record, status163, release157, health183, assets170, tmpimage158
ANC7 602e99cc7348bc19f929ecffda51e51e50c3ee0b 627871049c702d252f444767e810e6df7c1eb1ca work: push255 record, status162, release156, health182, assets169, tmpimage157
ANC8 627871049c702d252f444767e810e6df7c1eb1ca f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2 work: push254 record, status161, release155, health181, assets168, tmpimage156
ANC9 f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 work: push253 record, status160, release154, health180, assets167, tmpimage155
ANC10 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e work: push252 record, status159, release153, health179, assets166, tmpimage154
ANC11 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e 21bbaf8a2caf9f324c745787262741a194301691 work: push251 record, status158, release152, health178, assets165, tmpimage153

- HEAD actual: 9e99e450 at start snapshot and 9e99e450 at end snapshot — start full 9e99e450a89a692f4df4c74cdd0f9071b978b7bf verified above; end full 9e99e450a89a692f4df4c74cdd0f9071b978b7bf verified above; tokens 9e99e450a89a692f4df4c74cdd0f9071b978b7bf, 9e99e450, 9e99e45, c2f0b33ff3276807a9fe69e0d1c612009b6a37a1, c2f0b33f, c2f0b33, 0a1a50d0490fe816f3232a587f84af70e4927d56, 0a1a50d0, 0a1a50d, fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466, fc7953ca, fc7953c, 45cb09838371c3630578f654411dc52fe5c5a62e, 45cb0983, 45cb098, 15b63f7062dd51c688103bc94a31935d64574298, 15b63f70, 15b63f7, 284f6d29fdc953532a21600ef5806147f109bac4, 284f6d29, 284f6d2, 602e99cc7348bc19f929ecffda51e51e50c3ee0b, 602e99cc, 602e99c, 627871049c702d252f444767e810e6df7c1eb1ca, 62787104, 6278710, f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2, f5e76ef2, f5e76ef, 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4, 8c4651fc, 8c4651f, 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e, 8cedc7c2, 8cedc7c, 21bbaf8a2caf9f324c745787262741a194301691, 21bbaf8a, 21bbaf8 carried; briefed token c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 token form as found c2f0b33f is parent of HEAD at start+end snapshots (HEAD itself push262 record 9e99e450a89a692f4df4c74cdd0f9071b978b7bf).

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH263 record bundle lands after end snapshot it will show there.

PUSH263 may land note: `PUSH263-AUDIT.md` ABSENT at start+end snapshots, and HEAD is push262 record commit; PUSH263 record commit not yet HEAD at end snapshot (HEAD now 9e99e450a89a692f4df4c74cdd0f9071b978b7bf full as found, briefed c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 token form as found c2f0b33f is parent). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (c2f0b33f token form as found briefed, 9e99e450 actual HEAD start/end, parent and ancestor chain + full forms).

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
PUSH243 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets213.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7494074368`, gate 7441920000 + margin 52154368 + arithmetic 7494074368-7441920000=52154368 + PASS + FLAG, end DF 7492972544 delta -1101824 + arithmetic 7492972544-7494074368=-1101824 + end margin 51052544, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 9e99e450a89a692f4df4c74cdd0f9071b978b7bf actual HEAD token + 9e99e450 token + 9e99e45 token + c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 briefed token + c2f0b33f token form as found + c2f0b33 token + 0a1a50d0 token + 0a1a50d token + fc7953ca token + fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 parent token + ancestor tokens, PUSH263 may land note through PUSH243 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets213-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets213/seed-audit.md`, df token flipped DF_FREE 7494074368 to DF_FREE 7494074369, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets213-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets213-harness-postclean.log`), seed FAIL (`logs/phase-assets213-seed-postclean.log`), scratch absent verified (`logs/phase-assets213-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets213-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets213.py`, `logs/phase-assets213-*.log`.
