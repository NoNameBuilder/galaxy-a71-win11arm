# ASSETS212 audit — disk + out/ assets snapshot #212 (report only)

Lane ASSETS212. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets212/` (removed at end, verified absent).
Logs: `logs/phase-assets212-*.log`. Harness: `scripts/test-assets212.py`.

**GATE ≥7441920000: PASS (start and end) but FLAG margin <100MB — start margin 60190720 B (~60MB), end margin 59158528 B (~59MB). Re-measure live before any build.**

Sources read: `ASSETS211-AUDIT.md` (DF 7507976192->7510618112, HEAD snapshot 0a1a50d0490fe816f3232a587f84af70e4927d56 / live c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 token form as found c2f0b33f, PUSH262 may land note carried, margin ~69MB FLAG),
`TMPIMAGE221-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE221-AUDIT.md` PRESENT at start+end snapshots (20505 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS170-AUDIT.md` sibling snapshot-or-absent (`STATUS170-AUDIT.md` PRESENT at start+end snapshots (48231 B)).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets212-snapshot.log`, rc0, scratch `tmp/phase-assets212/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets212-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets212-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T08:58:48.670816+02:00 start, 2026-12-12T08:59:03.082170+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS211: TMPIMAGE221-AUDIT.md PRESENT at start+end snapshots (20505 B) (new sibling slot, was ABSENT at ASSETS211 snapshots as TMPIMAGE220 slot analogue); TMPIMAGE220-AUDIT.md PRESENT at start+end snapshots (20349 B) (was ABSENT at ASSETS211 snapshots); STATUS170-AUDIT.md PRESENT at start+end snapshots (48231 B) (new sibling slot); STATUS169-AUDIT.md PRESENT at start+end snapshots (46556 B) (was PRESENT at ASSETS211 snapshots); ASSETS212-AUDIT.md ABSENT at start+end snapshots (self); ASSETS211-AUDIT.md PRESENT at start+end snapshots (36280 B) (was ABSENT at ASSETS211 snapshots as self); PUSH263-AUDIT.md ABSENT at start+end snapshots (new sibling slot, PUSH263 may land note); PUSH262-AUDIT.md PRESENT at start+end snapshots (4137 B) (was ABSENT at ASSETS211 snapshots); PUSH261-AUDIT.md PRESENT at start+end snapshots (4210 B) (was PRESENT at ASSETS211 snapshots); HEAD brief-expected token c2f0b33... (token form as found c2f0b33f, short c2f0b33, full c2f0b33ff3276807a9fe69e0d1c612009b6a37a1) -> start snapshot actual full c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 (token c2f0b33f, short c2f0b33; parent 0a1a50d0, HEAD push261 record commit at snapshots, PUSH263 may land note); end snapshot actual same c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 unchanged. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; DF_CMD; RECLAIM remaining_s/h rounding only; all sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS211/STATUS170/TMPIMAGE221; build gate

**FLAG: margin <100MB — watch gate ≥7441920000 closely. Start margin 60190720 B (~60MB), end margin 59158528 B (~59MB). PASS but <100MB. Gate ≥7441920000: PASS (start and end). Re-measure live before any build.**

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets212-snapshot.log`):
DF_FREE 7502110720
DF_CMD start cross-check: /dev/nvme0n1p2 502393774080 469296353280 7502110720 99% / (matches statvfs token this lane). End snapshot statvfs and df both 7501078528.

Arithmetic: 7502110720-7441920000=60190720
Arithmetic: 7501078528-7502110720=-1032192
Arithmetic: 7501078528-7441920000=59158528
Arithmetic: 7502110720-7507976192=-5865472
Arithmetic: 7502110720-7510618112=-8507392
Arithmetic: 7502110720-7511392256=-9281536
Arithmetic: 7502110720-7510851584=-8740864
Arithmetic: 7502110720-7509372928=-7262208
Arithmetic: 7502110720-7509770240=-7659520
Arithmetic: 7502110720-7522009088=-19898368
Arithmetic: 7502110720-7521783808=-19673088
Arithmetic: 7502110720-7514079232=-11968512
Arithmetic: 7502110720-7513812992=-11702272
Arithmetic: 356787644-356787644=0

| ASSETS212 now (start snapshot) | 7502110720 | — |
| ASSETS212 end snapshot | 7501078528 | -1032192 |
| ASSETS212 vs ASSETS211 start baseline | 7507976192 | -5865472 |
| ASSETS212 vs ASSETS211 end baseline | 7510618112 | -8507392 |
| ASSETS212 vs STATUS170 start baseline | 7511392256 | -9281536 |
| ASSETS212 vs STATUS170 end baseline | 7510851584 | -8740864 |
| ASSETS212 vs TMPIMAGE221 probe baseline | 7509372928 | -7262208 |
| ASSETS212 vs TMPIMAGE220 probe baseline | 7509770240 | -7659520 |
| ASSETS212 vs ASSETS210 start baseline | 7522009088 | -19898368 |
| ASSETS212 vs ASSETS210 end baseline | 7521783808 | -19673088 |
| ASSETS212 vs STATUS169 start baseline | 7514079232 | -11968512 |
| ASSETS212 vs STATUS169 end baseline | 7513812992 | -11702272 |
| Build gate | 7441920000 | 60190720 margin now |

Gate verdict: **PASS** — live free 7502110720 B ≥ 7441920000 B build gate — PASS, margin +60190720 B. FLAG: margin now ~60MB, below 100MB — watch gate ≥7441920000 closely, re-measure live before any build. Vs ASSETS211 start 7507976192: -5865472 B (margin +66056192); vs ASSETS211 end 7510618112: -8507392 B (margin +68698112); vs STATUS170 start 7511392256: -9281536 B (margin +69472256); vs STATUS170 end 7510851584: -8740864 B (margin +68931584); vs TMPIMAGE221 probe 7509372928: -7262208 B (margin +67452928); vs TMPIMAGE220 probe 7509770240: -7659520 B (margin +67850240). STATUS170 `STATUS170-AUDIT.md` PRESENT at start+end snapshots (48231 B); TMPIMAGE221 `TMPIMAGE221-AUDIT.md` PRESENT at start+end snapshots (20505 B); TMPIMAGE220 `TMPIMAGE220-AUDIT.md` PRESENT at start+end snapshots (20349 B); ASSETS211 `ASSETS211-AUDIT.md` PRESENT at start+end snapshots (36280 B).

All baselines margins: ASSETS211 start baseline +66056192, ASSETS211 end baseline +68698112, STATUS170 start baseline +69472256, STATUS170 end baseline +68931584, TMPIMAGE221 probe baseline +67452928, TMPIMAGE220 probe baseline +67850240, ASSETS210 start baseline +80089088, ASSETS210 end baseline +79863808, STATUS169 start baseline +72159232, STATUS169 end baseline +71892992; this lane start +60190720; this lane end +59158528 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7502110720 -> 7501078528 -1032192 B, still PASS margin +59158528 B end (still below 100MB, ~59MB — watch gate). DF volatile, re-measure live before any build.

Margin watch: margin ~60MB declining series — watch gate; margin ~59MB declining series — watch gate (end snapshot); margin ~66MB declining series — watch gate (ASSETS211); margin ~69MB declining series — watch gate (ASSETS211 end +68698112); margin ~72MB declining series — watch gate (STATUS169); this lane 7502110720 B start / 7501078528 B end, watch gate. Note start point 7502110720 comparisons: vs 211 start -5865472 B, vs 211 end -8507392 B, vs STATUS170 start -9281536 B, vs STATUS170 end -8740864 B, vs TMPIMAGE221 probe -7262208 B, vs TMPIMAGE220 probe -7659520 B, vs 210 start -19898368 B, vs 210 end -19673088 B, vs STATUS169 start -11968512 B, vs STATUS169 end -11702272 B; within-lane delta -1032192 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets212-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS211 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE221/STATUS170/ASSETS211 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets212-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS211 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS211 start 11.508/13.013/11.512 (41430.465/46845.465/41444.465s); ASSETS211 end 11.507/13.012/11.511 (41426.896/46841.896/41440.896s);
at this lane start 11.463/12.968/11.467h remaining (41268.329/46683.329/41282.329s);
at this lane end 11.459/12.964/11.463h remaining (41253.918/46668.918/41267.918s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE221 sibling (this lane — `TMPIMAGE221-AUDIT.md` PRESENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE221-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS170-AUDIT.md` sibling `STATUS170-AUDIT.md` PRESENT at start+end snapshots (48231 B).
`ASSETS211-AUDIT.md` sibling `ASSETS211-AUDIT.md` PRESENT at start+end snapshots (36280 B).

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
`ASSETS212-AUDIT.md` ABSENT at start+end snapshots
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

- Lane-start briefed token: HEAD c2f0b33... per brief/ASSETS211 live (token form as found `c2f0b33f`, short `c2f0b33`, PUSH263 may land) — start snapshot HEAD c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 (token c2f0b33f, short c2f0b33, parent 0a1a50d0; HEAD push261 record commit at snapshots, PUSH263 may land), unchanged at end snapshot c2f0b33ff3276807a9fe69e0d1c612009b6a37a1:
  briefed token c2f0b33... found as HEAD at start and end snapshots; actual HEAD c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 token c2f0b33f is HEAD, actual start/end HEAD c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 token c2f0b33f, short c2f0b33, parent 0a1a50d0490fe816f3232a587f84af70e4927d56 token 0a1a50d0, grandparent fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 token fc7953ca.
  PUSH263 audit ABSENT at start+end snapshots and HEAD is push261 record commit; PUSH262 audit PRESENT at start+end snapshots (4137 B); PUSH261 audit PRESENT at start+end snapshots (4210 B); PUSH260 audit PRESENT at start+end snapshots (4200 B); PUSH259 audit PRESENT at start+end snapshots (4124 B); PUSH258 audit PRESENT at start+end snapshots (4169 B); PUSH257 audit PRESENT at start+end snapshots (3848 B); PUSH256 audit PRESENT at start+end snapshots (4043 B); PUSH255 audit PRESENT at start+end snapshots (4037 B); PUSH254 audit PRESENT at start+end snapshots (3678 B); PUSH253 audit PRESENT at start+end snapshots (3822 B); PUSH252 audit PRESENT at start+end snapshots (4170 B); PUSH251 audit PRESENT at start+end snapshots (4714 B); PUSH250 audit PRESENT at start+end snapshots (4415 B); PUSH249 audit PRESENT at start+end snapshots (4426 B); PUSH248 audit PRESENT at start+end snapshots; PUSH263 may land (record commit may land after push263 record audit).
  `PUSH263-AUDIT.md` `PUSH263-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH262-AUDIT.md` `PUSH262-AUDIT.md` PRESENT at start+end snapshots (4137 B).
  `PUSH261-AUDIT.md` `PUSH261-AUDIT.md` PRESENT at start+end snapshots (4210 B).
  `PUSH260-AUDIT.md` `PUSH260-AUDIT.md` PRESENT at start+end snapshots (4200 B).
  `PUSH259-AUDIT.md` `PUSH259-AUDIT.md` PRESENT at start+end snapshots (4124 B).
  `PUSH258-AUDIT.md` `PUSH258-AUDIT.md` PRESENT at start+end snapshots (4169 B).
  `PUSH257-AUDIT.md` `PUSH257-AUDIT.md` PRESENT at start+end snapshots (3848 B).
  `PUSH256-AUDIT.md` `PUSH256-AUDIT.md` PRESENT at start+end snapshots (4043 B).
  `PUSH255-AUDIT.md` `PUSH255-AUDIT.md` PRESENT at start+end snapshots (4037 B).
  `PUSH254-AUDIT.md` `PUSH254-AUDIT.md` PRESENT at start+end snapshots (3678 B).
  `PUSH253-AUDIT.md` `PUSH253-AUDIT.md` PRESENT at start+end snapshots (3822 B).
  `PUSH252-AUDIT.md` `PUSH252-AUDIT.md` PRESENT at start+end snapshots (4170 B).
  `PUSH251-AUDIT.md` `PUSH251-AUDIT.md` PRESENT at start+end snapshots (4714 B).
  `PUSH250-AUDIT.md` `PUSH250-AUDIT.md` PRESENT at start+end snapshots (4415 B).
  `PUSH249-AUDIT.md` `PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B).
  `PUSH248-AUDIT.md` `PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B).
  `PUSH247-AUDIT.md` `PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B).
  `PUSH246-AUDIT.md` `PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B).
  `PUSH245-AUDIT.md` `PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B).
  `PUSH244-AUDIT.md` `PUSH244-AUDIT.md` PRESENT at start+end snapshots.
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets212-snapshot.log`): HEAD_SHORT c2f0b33, token c2f0b33f, token c2f0b33, token 0a1a50d0, token 0a1a50d, token fc7953ca, token fc7953c, token 45cb0983, token 45cb098, token 15b63f70, token 15b63f7, token 284f6d29, token 284f6d2, token 602e99cc, token 602e99c, token 62787104, token 6278710, token f5e76ef2, token f5e76ef, token 8c4651fc, token 8c4651f, token 8cedc7c2, token 8cedc7c, token 21bbaf8a, token 21bbaf8, token 9e44f179, token 9e44f17, HEAD_FULL `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1`, parent `0a1a50d0490fe816f3232a587f84af70e4927d56` (token 0a1a50d0, short 0a1a50d), grandparent `fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466` (token fc7953ca, short fc7953c), subject `work: push261 record, status168, release162, health188, assets175, tmpimage163`.

- Recorded end snapshot (`logs/phase-assets212-snapshot-end.log`): HEAD_SHORT c2f0b33, token c2f0b33f, token c2f0b33, token 0a1a50d0, token 0a1a50d, token fc7953ca, token fc7953c, token 45cb0983, token 45cb098, token 15b63f70, token 15b63f7, token 284f6d29, token 284f6d2, token 602e99cc, token 602e99c, token 62787104, token 6278710, token f5e76ef2, token f5e76ef, token 8c4651fc, token 8c4651f, HEAD_FULL `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1`, parent `0a1a50d0490fe816f3232a587f84af70e4927d56` (token 0a1a50d0), grandparent `fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466` (token fc7953ca), subject `work: push261 record, status168, release162, health188, assets175, tmpimage163`. HEAD UNCHANGED between formal start and end snapshots (c2f0b33f at start and end; PUSH263 may land):

ANC0 c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 0a1a50d0490fe816f3232a587f84af70e4927d56 work: push261 record, status168, release162, health188, assets175, tmpimage163
ANC1 0a1a50d0490fe816f3232a587f84af70e4927d56 fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 work: push260 record, status167, release161, health187, assets174, tmpimage162
ANC2 fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 45cb09838371c3630578f654411dc52fe5c5a62e work: push259 record, status166, release160, health186, assets173, tmpimage161
ANC3 45cb09838371c3630578f654411dc52fe5c5a62e 15b63f7062dd51c688103bc94a31935d64574298 work: push258 record, status165, release159, health185, assets172, tmpimage160
ANC4 15b63f7062dd51c688103bc94a31935d64574298 284f6d29fdc953532a21600ef5806147f109bac4 work: push257 record, status164, release158, health184, assets171, tmpimage159
ANC5 284f6d29fdc953532a21600ef5806147f109bac4 602e99cc7348bc19f929ecffda51e51e50c3ee0b work: push256 record, status163, release157, health183, assets170, tmpimage158
ANC6 602e99cc7348bc19f929ecffda51e51e50c3ee0b 627871049c702d252f444767e810e6df7c1eb1ca work: push255 record, status162, release156, health182, assets169, tmpimage157
ANC7 f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 work: push253 record, status160, release154, health180, assets167, tmpimage155
ANC8 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e work: push252 record, status159, release153, health179, assets166, tmpimage154
ANC9 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e 21bbaf8a2caf9f324c745787262741a194301691 work: push251 record, status158, release152, health178, assets165, tmpimage153
ANC10 21bbaf8a2caf9f324c745787262741a194301691 9e44f179874847c369589714d11e4745a37d5726 work: push250 record, status157, release151, health177, assets164, tmpimage152
ANC11 9e44f179874847c369589714d11e4745a37d5726 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b work: push249 record, status156, release150, health176, assets163, tmpimage151

- HEAD actual: c2f0b33f at start snapshot and c2f0b33f at end snapshot — start full c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 verified above; end full c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 verified above; tokens c2f0b33ff3276807a9fe69e0d1c612009b6a37a1, c2f0b33f, c2f0b33, 0a1a50d0490fe816f3232a587f84af70e4927d56, 0a1a50d0, 0a1a50d, fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466, fc7953ca, fc7953c, 45cb09838371c3630578f654411dc52fe5c5a62e, 45cb0983, 45cb098, 15b63f7062dd51c688103bc94a31935d64574298, 15b63f70, 15b63f7, 284f6d29fdc953532a21600ef5806147f109bac4, 284f6d29, 284f6d2, 602e99cc7348bc19f929ecffda51e51e50c3ee0b, 602e99cc, 602e99c, 627871049c702d252f444767e810e6df7c1eb1ca, 62787104, 6278710, f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2, f5e76ef2, f5e76ef, 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4, 8c4651fc, 8c4651f, 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e, 8cedc7c2, 8cedc7c, 21bbaf8a2caf9f324c745787262741a194301691, 21bbaf8a, 21bbaf8, 9e44f179874847c369589714d11e4745a37d5726, 9e44f179, 9e44f17, 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b, 159c2d4f, 159c2d4 carried; briefed token c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 found as HEAD at start+end snapshots (HEAD itself push261 record c2f0b33ff3276807a9fe69e0d1c612009b6a37a1).

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH263 record bundle lands after end snapshot it will show there.

PUSH263 may land note: `PUSH263-AUDIT.md` ABSENT at start+end snapshots, and HEAD is push261 record commit; `PUSH262-AUDIT.md` PRESENT at start+end snapshots (4137 B); `PUSH261-AUDIT.md` PRESENT at start+end snapshots (4210 B); `PUSH260-AUDIT.md` PRESENT at start+end snapshots (4200 B); `PUSH259-AUDIT.md` PRESENT at start+end snapshots (4124 B); `PUSH258-AUDIT.md` PRESENT at start+end snapshots (4169 B); `PUSH257-AUDIT.md` PRESENT at start+end snapshots (3848 B); `PUSH256-AUDIT.md` PRESENT at start+end snapshots (4043 B); `PUSH255-AUDIT.md` PRESENT at start+end snapshots (4037 B); `PUSH254-AUDIT.md` PRESENT at start+end snapshots (3678 B); `PUSH253-AUDIT.md` PRESENT at start+end snapshots (3822 B); `PUSH252-AUDIT.md` PRESENT at start+end snapshots (4170 B); `PUSH251-AUDIT.md` PRESENT at start+end snapshots (4714 B); `PUSH250-AUDIT.md` PRESENT at start+end snapshots (4415 B); `PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B); PUSH263 record commit not yet HEAD at end snapshot (HEAD now c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 full as found, briefed c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 token form as found c2f0b33f is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (c2f0b33f token form as found briefed, c2f0b33f actual HEAD start/end, parent and ancestor chain + full forms).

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

`scripts/test-assets212.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7502110720`, gate 7441920000 + margin 60190720 + arithmetic 7502110720-7441920000=60190720 + PASS + FLAG, end DF 7501078528 delta -1032192 + arithmetic 7501078528-7502110720=-1032192 + end margin 59158528, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 actual HEAD token + c2f0b33f token + c2f0b33 token + 0a1a50d0 token + 0a1a50d token + fc7953ca token + fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 parent token + fc7953c token + 45cb0983 token + 45cb098 token + 15b63f70 token + 15b63f7 token + 284f6d29 token + 284f6d2 token + 602e99cc token + 602e99c token + 62787104 token + 6278710 token + f5e76ef2 token + f5e76ef token + 8c4651fc token + 8c4651f token + ancestor tokens, PUSH263 may land + PUSH262 may land + PUSH261 may land + PUSH260 may land + PUSH259 may land + PUSH258 may land + PUSH257 may land + PUSH256 may land + PUSH255 may land + PUSH254 may land + PUSH253 may land + PUSH252 may land + PUSH251 may land + PUSH250 may land + PUSH249 may land + PUSH248 may land + PUSH247 may land + PUSH246 may land + PUSH245 may land + PUSH244 may land + PUSH243 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets212-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets212/seed-audit.md`, df token flipped DF_FREE 7502110720 to DF_FREE 7502110721, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets212-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets212-harness-postclean.log`), seed FAIL (`logs/phase-assets212-seed-postclean.log`), scratch absent verified (`logs/phase-assets212-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets212-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets212.py`, `logs/phase-assets212-*.log`.
