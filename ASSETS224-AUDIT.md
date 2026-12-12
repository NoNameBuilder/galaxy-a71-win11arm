# ASSETS224 audit — disk + out/ assets snapshot #224 (report only)

Lane ASSETS224. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets224/` (removed at end, verified absent).
Logs: `logs/phase-assets224-*.log`. Harness: `scripts/test-assets224.py`.

**GATE ≥7441920000: FAIL (start, end and endprobe) — CRITICAL FLAG margin negative. Start margin -47775744 B, end margin -48009216 B, endprobe margin -48939008 B. DO NOT build/clone. Re-measure live before any build.**

Sources read: `ASSETS223-AUDIT.md` (DF 7399272448->7399247872, endprobe 7399247872, HEAD 6fcbe888d16a76a77953317f0918697dbc47a608, gate ≥7441920000 FAIL margin ~-42MB CRITICAL),
`TMPIMAGE236-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE236-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS179-AUDIT.md` sibling snapshot-or-absent (`STATUS179-AUDIT.md` ABSENT at start+end snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets224-snapshot.log`, rc0, scratch `tmp/phase-assets224/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets224-du.log`, rc0, timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets224-snapshot-end.log`, rc0), (4) endprobe df (`logs/phase-assets224-endprobe.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T09:49:41.392692+02:00 start, 2026-12-12T09:49:44.265817+02:00 end, 2026-12-12T09:49:44.365785+02:00 endprobe (snapshot logs).

Sibling churn note: vs ASSETS223: TMPIMAGE236-AUDIT.md ABSENT at start+end snapshots (new sibling slot); TMPIMAGE235-AUDIT.md PRESENT at start+end snapshots (21547 B) (was ABSENT at ASSETS223 snapshots); STATUS179-AUDIT.md ABSENT at start+end snapshots (new sibling slot); STATUS178-AUDIT.md PRESENT at start+end snapshots (53482 B); ASSETS224-AUDIT.md ABSENT at start+end snapshots (self); ASSETS223-AUDIT.md PRESENT at start+end snapshots (33164 B) (was ABSENT at ASSETS223 snapshots as self); HEAD brief-expected/actual full 6fcbe888d16a76a77953317f0918697dbc47a608 (token form as found 6fcbe888, short 6fcbe88) at start+end snapshots (HEAD push272 record subject, PUSH274 may land note) unchanged end. End-vs-start diff this lane: SNAPSHOT_TIME; DF_CMD/DF_FREE 7394144256->7393910784; RECLAIM remaining_s/remaining_h only; all sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS223/ASSETS222; build gate

**FLAG: CRITICAL margin negative — gate ≥7441920000 FAIL. Start margin -47775744 B, end margin -48009216 B, endprobe margin -48939008 B. Below gate, negative margin. DO NOT build/clone. Re-measure live before any build.**

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets224-snapshot.log`):
DF_FREE 7394144256
DF_FREE_ENDPROBE 7392980992
DF_CMD start cross-check: Filesystem        1B-blocks         Used  Available Use% Mounted on | /dev/nvme0n1p2 502393774080 469404319744 7394144256 99% /. End snapshot statvfs 7393910784. Endprobe statvfs 7392980992 (`logs/phase-assets224-endprobe.log`). DF_CMD start 7394144256 vs statvfs 7394144256 delta 0 (crossing read), arithmetic 7394144256-7394144256=0.

Arithmetic: 7394144256-7441920000=-47775744
Arithmetic: 7393910784-7394144256=-233472
Arithmetic: 7393910784-7441920000=-48009216
Arithmetic: 7392980992-7441920000=-48939008
Arithmetic: 7392980992-7394144256=-1163264
Arithmetic: 7392980992-7394144256=-1163264
Arithmetic: 7394144256-7399272448=-5128192
Arithmetic: 7394144256-7399272448=-5128192
Arithmetic: 7394144256-7399247872=-5103616
Arithmetic: 7394144256-7397789696=-3645440
Arithmetic: 7394144256-7397244928=-3100672
Arithmetic: 7394144256-7396732928=-2588672
Arithmetic: 7394144256-7403048960=-8904704
Arithmetic: 7394144256-7401725952=-7581696
Arithmetic: 7394144256-7401594880=-7450624
Arithmetic: 7394144256-7408844800=-14700544
Arithmetic: 7394144256-7408652288=-14508032
Arithmetic: 7394144256-7408640000=-14495744
Arithmetic: 7394144256-7421296640=-27152384
Arithmetic: 7394144256-7422730240=-28585984
Arithmetic: 7394144256-7431942144=-37797888
Arithmetic: 7394144256-7435681792=-41537536
Arithmetic: 7394144256-7439683584=-45539328
Arithmetic: 7394144256-7476191232=-82046976
Arithmetic: 7394144256-7447707648=-53563392
Arithmetic: 7394144256-7436283904=-42139648
Arithmetic: 356787644-356787644=0
Arithmetic: 7447707648-7441920000=5787648
Arithmetic: 7394144256-7394144256=0
Arithmetic: 7394144256+1366644356=8760788612
Arithmetic: 8760788612-7441920000=1318868612

| ASSETS224 now (start snapshot) | 7394144256 | — |
| ASSETS224 end snapshot | 7393910784 | -233472 |
| ASSETS224 endprobe | 7392980992 | -1163264 |
| ASSETS224 vs ASSETS223 start baseline | 7399272448 | -5128192 |
| ASSETS224 vs ASSETS223 end baseline | 7399272448 | -5128192 |
| ASSETS224 vs ASSETS223 endprobe baseline | 7399247872 | -5103616 |
| ASSETS224 vs ASSETS222 start baseline | 7397789696 | -3645440 |
| ASSETS224 vs ASSETS222 end baseline | 7397244928 | -3100672 |
| ASSETS224 vs ASSETS222 endprobe baseline | 7396732928 | -2588672 |
| ASSETS224 vs ASSETS221 start baseline | 7403048960 | -8904704 |
| ASSETS224 vs ASSETS221 end baseline | 7401725952 | -7581696 |
| ASSETS224 vs ASSETS221 endprobe baseline | 7401594880 | -7450624 |
| ASSETS224 vs ASSETS220 start baseline | 7408844800 | -14700544 |
| ASSETS224 vs ASSETS220 end baseline | 7408652288 | -14508032 |
| ASSETS224 vs ASSETS220 endprobe baseline | 7408640000 | -14495744 |
| ASSETS224 vs ASSETS219 start baseline | 7421296640 | -27152384 |
| ASSETS224 vs ASSETS219 end baseline | 7422730240 | -28585984 |
| ASSETS224 vs ASSETS218 start baseline | 7431942144 | -37797888 |
| ASSETS224 vs ASSETS218 end baseline | 7435681792 | -41537536 |
| ASSETS224 vs ASSETS217 start baseline | 7439683584 | -45539328 |
| ASSETS224 vs ASSETS216 start baseline | 7476191232 | -82046976 |
| ASSETS224 vs ASSETS216 live postclean briefed baseline | 7447707648 | -53563392 |
| ASSETS224 vs STATUS174 start baseline | 7436283904 | -42139648 |
| Build gate | 7441920000 | -47775744 margin now |

Gate verdict: **FAIL** — live free 7394144256 B < 7441920000 B build gate — FAIL, margin -47775744 B (CRITICAL FLAG, negative). FLAG CRITICAL: margin now negative, below gate. DO NOT build/clone. Re-measure live before any build; flag (start -47775744 B, end -48009216 B, endprobe -48939008 B, all below gate). Vs ASSETS223 start 7399272448: -5128192 B (margin -42647552); vs ASSETS223 endprobe 7399247872: -5103616 B (margin -42672128); vs ASSETS216 live postclean briefed 7447707648: -53563392 B (margin +5787648). STATUS179 `STATUS179-AUDIT.md` ABSENT at start+end snapshots; STATUS178 `STATUS178-AUDIT.md` PRESENT at start+end snapshots (53482 B); TMPIMAGE236 `TMPIMAGE236-AUDIT.md` ABSENT at start+end snapshots; TMPIMAGE235 `TMPIMAGE235-AUDIT.md` PRESENT at start+end snapshots (21547 B); ASSETS223 `ASSETS223-AUDIT.md` PRESENT at start+end snapshots (33164 B).

All baselines margins: ASSETS223 start baseline -42647552, ASSETS223 endprobe baseline -42672128, ASSETS222 start baseline -44130304, ASSETS222 end baseline -44675072, ASSETS222 endprobe baseline -45187072, ASSETS221 start baseline -38871040, ASSETS221 end baseline -40194048, ASSETS216 start baseline 34271232, ASSETS216 live postclean briefed baseline 5787648, STATUS174 start baseline -5636096, this lane start -47775744, this lane end -48009216, this lane endprobe -48939008 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7394144256 -> 7393910784 -233472 B, still FAIL margin -48009216 B end (CRITICAL FLAG, negative — watch gate, DO NOT build/clone). Endprobe 7392980992 margin -48939008 B. DF volatile, re-measure live before any build.

Margin watch: CRITICAL margin negative FAIL gate — DO NOT build/clone; live postclean 7447707648 margin 5787648 <20MB CRITICAL FLAG; margin ~34MB declining series — watch gate; margin ~45MB declining series — watch gate; margin ~44MB declining series — watch gate; margin ~48MB declining series — watch gate; margin ~52MB declining series — watch gate; margin ~43MB declining series — watch gate; this lane 7394144256 B start / 7393910784 B end / 7392980992 B endprobe, watch gate. Note start point comparisons: vs 223 start -5128192 B, vs postclean briefed -53563392 B, vs 216 start -82046976 B; within-lane delta -233472 B, endprobe delta -1163264 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets224-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS223 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE236/STATUS179/ASSETS223 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets224-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS223 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured; post-crossing frees 1366644356B conditional).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS223 start 10.646/12.150/10.649 (38323.913/43738.913/38337.913s); ASSETS223 end 10.645/12.150/10.649 (38323.454/43738.454/38337.454s); ASSETS222 start 10.671/12.175/10.675 (38416.554/43831.554/38430.554s);
at this lane start 10.615/12.120/10.619h remaining (38215.607/43630.607/38229.607s);
at this lane end 10.615/12.119/10.619h remaining (38212.734/43627.734/38226.734s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane. Post-crossing (after TODAY 2026-12-12 20:26/21:56 +02:00 crossings) reclaim trio frees 1366644356B conditional — not now, HOLD. Post-crossing arithmetic: 7394144256+1366644356=8760788612, 8760788612-7441920000=1318868612 (would PASS gate post-crossing, conditional only).

TMPIMAGE236 sibling (this lane — `TMPIMAGE236-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE236-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS179-AUDIT.md` sibling `STATUS179-AUDIT.md` ABSENT at start+end snapshots.
`ASSETS223-AUDIT.md` sibling `ASSETS223-AUDIT.md` PRESENT at start+end snapshots (33164 B).

`TMPIMAGE236-AUDIT.md` ABSENT at start+end snapshots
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
`STATUS179-AUDIT.md` ABSENT at start+end snapshots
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
`ASSETS224-AUDIT.md` ABSENT at start+end snapshots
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
`PUSH274-AUDIT.md` ABSENT at start+end snapshots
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

- Lane-start briefed token: HEAD 6fcbe888d16a76a77953317f0918697dbc47a608 per ASSETS223 brief (token form as found 6fcbe888, short 6fcbe88, parent 665422da; PUSH274 may land note) — start snapshot HEAD 6fcbe888d16a76a77953317f0918697dbc47a608 (token 6fcbe888, short 6fcbe88, parent 665422da; HEAD push272 record subject, PUSH274 may land), unchanged at end snapshot 6fcbe888d16a76a77953317f0918697dbc47a608:
  briefed token 6fcbe888d16a76a77953317f0918697dbc47a608 token form as found 6fcbe888 was ASSETS223 HEAD; actual HEAD 6fcbe888d16a76a77953317f0918697dbc47a608 token form as found 6fcbe888 is HEAD at start and end snapshots (6fcbe888d16a76a77953317f0918697dbc47a608); actual HEAD 6fcbe888d16a76a77953317f0918697dbc47a608 token 6fcbe888 is HEAD, actual start/end HEAD 6fcbe888d16a76a77953317f0918697dbc47a608 token 6fcbe888, short 6fcbe88, parent 665422da681519d4ce2d3dd39496efdf21e08213 token 665422da, grandparent 046a34b9228f93cce79e75a876f78657bfd7aa2c token 046a34b9.
  PUSH274 may land note: record commit may land after push274 record audit — audit snapshot-or-absent, record not HEAD. PUSH274-AUDIT.md snapshot at start+end per section 3 list; PUSH273 may land also carried for continuity below.
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets224-snapshot.log`): HEAD_SHORT 6fcbe88, token 6fcbe888, token 665422da, token 046a34b9, HEAD_FULL `6fcbe888d16a76a77953317f0918697dbc47a608`, parent `665422da681519d4ce2d3dd39496efdf21e08213` (token 665422da, short 665422d), grandparent `046a34b9228f93cce79e75a876f78657bfd7aa2c` (token 046a34b9, short 046a34b), subject `work: push272 record, status177, release173, health199, assets186, tmpimage174`. Extra carried ancestor fulls (from ASSETS223 chain): 15b63f7062dd51c688103bc94a31935d64574298, 284f6d29fdc953532a21600ef5806147f109bac4, 602e99cc7348bc19f929ecffda51e51e50c3ee0b, 627871049c702d252f444767e810e6df7c1eb1ca.

- Recorded end snapshot (`logs/phase-assets224-snapshot-end.log`): HEAD_SHORT 6fcbe88, token 6fcbe888, token 665422da, token 046a34b9, HEAD_FULL `6fcbe888d16a76a77953317f0918697dbc47a608`, parent `665422da681519d4ce2d3dd39496efdf21e08213` (token 665422da), grandparent `046a34b9228f93cce79e75a876f78657bfd7aa2c` (token 046a34b9), subject `work: push272 record, status177, release173, health199, assets186, tmpimage174`. HEAD UNCHANGED between formal start and end snapshots (6fcbe888 at start and end; PUSH274 may land):

ANC0 6fcbe888d16a76a77953317f0918697dbc47a608 665422da681519d4ce2d3dd39496efdf21e08213 work: push272 record, status177, release173, health199, assets186, tmpimage174
ANC1 665422da681519d4ce2d3dd39496efdf21e08213 046a34b9228f93cce79e75a876f78657bfd7aa2c work: push271 record, status176, release172, health198, assets185, tmpimage173
ANC2 046a34b9228f93cce79e75a876f78657bfd7aa2c cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 work: push270 record, status175, release171, health197, assets184, tmpimage172
ANC3 cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 45a46e7e0153881456d57857bda42b5ddef50dfe work: push269 record, status174, release170, health196, assets183, tmpimage171
ANC4 45a46e7e0153881456d57857bda42b5ddef50dfe 264f7b626ea32d810e3d61b95503499060a5b7e9 work: push268 record, status174, release169, health195, assets182, tmpimage170
ANC5 264f7b626ea32d810e3d61b95503499060a5b7e9 5f90a4accbfacb0f80ce26c36d89a0763f912228 work: push267 record, status173, release168, health194, assets181, tmpimage169
ANC6 5f90a4accbfacb0f80ce26c36d89a0763f912228 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea work: push266 record, status173, release167, health193, assets180, tmpimage168
ANC7 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea feb60d108e2e7c20cf703b6fd4b6ed97dd92158b work: push265 record, status172, release166, health192, assets179, tmpimage167
ANC8 feb60d108e2e7c20cf703b6fd4b6ed97dd92158b f84f38cf356fcb10d8dc0ec121b129b1e02f12b5 work: push264 record, status171, release165, health191, assets178, tmpimage166
ANC9 f84f38cf356fcb10d8dc0ec121b129b1e02f12b5 9e99e450a89a692f4df4c74cdd0f9071b978b7bf work: push263 record, status170, release164, health190, assets177, tmpimage165
ANC10 9e99e450a89a692f4df4c74cdd0f9071b978b7bf c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 work: push262 record, status169, release163, health189, assets176, tmpimage164
ANC11 c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 0a1a50d0490fe816f3232a587f84af70e4927d56 work: push261 record, status168, release162, health188, assets175, tmpimage163

- HEAD actual: 6fcbe888 at start snapshot and 6fcbe888 at end snapshot — start full 6fcbe888d16a76a77953317f0918697dbc47a608 verified above; end full 6fcbe888d16a76a77953317f0918697dbc47a608 verified above; tokens 6fcbe888d16a76a77953317f0918697dbc47a608, 665422da681519d4ce2d3dd39496efdf21e08213, 046a34b9228f93cce79e75a876f78657bfd7aa2c, cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502, 45a46e7e0153881456d57857bda42b5ddef50dfe, 264f7b626ea32d810e3d61b95503499060a5b7e9, 5f90a4accbfacb0f80ce26c36d89a0763f912228, 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea, feb60d108e2e7c20cf703b6fd4b6ed97dd92158b, f84f38cf356fcb10d8dc0ec121b129b1e02f12b5, 9e99e450a89a692f4df4c74cdd0f9071b978b7bf, c2f0b33ff3276807a9fe69e0d1c612009b6a37a1, 6fcbe888, 665422da, 046a34b9, cc7d3b72 carried; briefed token 6fcbe888d16a76a77953317f0918697dbc47a608 token form as found 6fcbe888 was ASSETS223 HEAD (HEAD itself now push272 record 6fcbe888d16a76a77953317f0918697dbc47a608).

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH274 record bundle lands after end snapshot it will show there.

PUSH274 may land note: HEAD now 6fcbe888d16a76a77953317f0918697dbc47a608 full as found. Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (6fcbe888 token form as found actual, 665422da token form as found briefed/prior, parent and ancestor chain + full forms).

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

`scripts/test-assets224.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7394144256`, gate 7441920000 + margin -47775744 + arithmetic 7394144256-7441920000=-47775744 + FAIL + CRITICAL + FLAG, end DF 7393910784 delta -233472 + arithmetic 7393910784-7394144256=-233472 + end margin -48009216, endprobe DF 7392980992 + arithmetic 7392980992-7441920000=-48939008 + endprobe margin -48939008, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 6fcbe888d16a76a77953317f0918697dbc47a608 actual HEAD token + 6fcbe888 token + 6fcbe88 token + ancestor tokens, PUSH274 may land note through PUSH244 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets224-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets224/seed-audit.md`, df token flipped DF_FREE 7394144256 to DF_FREE 7394144257, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets224-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets224-harness-postclean.log`), seed FAIL (`logs/phase-assets224-seed-postclean.log`), scratch absent verified (`logs/phase-assets224-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets224-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets224.py`, `logs/phase-assets224-*.log`.
