# ASSETS105 audit — disk + out/ assets snapshot #105 (report only)

Lane ASSETS105. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets105/` (removed at end, verified absent).
Logs: `logs/phase-assets105-*.log`. Harness: `scripts/test-assets105.py`.

Sources read: `ASSETS104-AUDIT.md` (DF 8200982528 start ->
8192176128 end, margin +759062528 start / +750256128 end,
HEAD 81a61ef6 PUSH183-record-at-its-snapshots, 15 imgs,
feeds 2+symlink, mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE105-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end formal snapshots this lane, 20330 B; was ABSENT at
census probe 2026-12-12T05:28:11+02:00 per that file; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B carried
unchanged via TMPIMAGE102/ASSETS104),
`STATUS91-AUDIT.md` sibling snapshot-or-absent (ABSENT at start
snapshot, PRESENT at end snapshot this lane; DF/HEAD tokens in that
file not applicable).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets105-snapshot.log`, rc0, scratch
`tmp/phase-assets105/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets105-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets105-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T05:29:50.106075+02:00 start,
2026-12-12T05:29:55.081570+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS104; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets105-snapshot.log`):
DF_FREE 8192868352

Arithmetic: 8192868352-8200982528=-8114176
Arithmetic: 8192868352-8192176128=692224
Arithmetic: 8192868352-8207802368=-14934016
Arithmetic: 8192868352-8206319616=-13451264
Arithmetic: 8192868352-8214323200=-21454848
Arithmetic: 8192868352-8214110208=-21241856
Arithmetic: 8192868352-8226762752=-33894400
Arithmetic: 8192868352-8224411648=-31543296
Arithmetic: 8192868352-8238333952=-45465600
Arithmetic: 8192868352-8232910848=-40042496
Arithmetic: 8192868352-8245518336=-52649984
Arithmetic: 8192868352-8241876992=-49008640
Arithmetic: 8192868352-8247971840=-55103488
Arithmetic: 8192868352-8245596160=-52727808
Arithmetic: 8192868352-8225357824=-32489472
Arithmetic: 8192868352-8256729088=-63860736
Arithmetic: 8192868352-8269012992=-76144640
Arithmetic: 8192868352-8262897664=-70029312
Arithmetic: 8192868352-8267870208=-75001856
Arithmetic: 8192868352-8267149312=-74280960
Arithmetic: 8192868352-8272089088=-79220736
Arithmetic: 8192868352-8271847424=-78979072
Arithmetic: 8192868352-8273739776=-80871424
Arithmetic: 8192868352-8273690624=-80822272
Arithmetic: 8192868352-8288169984=-95301632
Arithmetic: 8192868352-8288092160=-95223808
Arithmetic: 8192868352-8293601280=-100732928
Arithmetic: 8192868352-8260710400=-67842048
Arithmetic: 8192868352-8227926016=-35057664
Arithmetic: 8192868352-8211337216=-18468864
Arithmetic: 8192868352-7441920000=750948352
Arithmetic: 8195878912-8192868352=3010560
Arithmetic: 8195878912-7441920000=753958912
Arithmetic: 8195878912-8200982528=-5103616
Arithmetic: 8195878912-8192176128=3702784
Arithmetic: 8195878912-8207802368=-11923456
Arithmetic: 8195878912-8206319616=-10440704
Arithmetic: 8195878912-8214323200=-18444288
Arithmetic: 8195878912-8214110208=-18231296
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS105 now (start snapshot) | 8192868352 | — |
| ASSETS104 start baseline | 8200982528 | -8114176 |
| ASSETS104 end baseline | 8192176128 | +692224 |
| ASSETS103 start baseline | 8207802368 | -14934016 |
| ASSETS103 end baseline | 8206319616 | -13451264 |
| ASSETS102 start baseline | 8214323200 | -21454848 |
| ASSETS102 end baseline | 8214110208 | -21241856 |
| ASSETS101 start baseline | 8226762752 | -33894400 |
| ASSETS101 end baseline | 8224411648 | -31543296 |
| ASSETS100 start baseline | 8238333952 | -45465600 |
| ASSETS100 end baseline | 8232910848 | -40042496 |
| ASSETS99 start baseline | 8245518336 | -52649984 |
| ASSETS99 end baseline | 8241876992 | -49008640 |
| ASSETS98 start baseline | 8247971840 | -55103488 |
| ASSETS98 end baseline | 8245596160 | -52727808 |
| ASSETS97 start baseline | 8225357824 | -32489472 |
| ASSETS97 end baseline | 8256729088 | -63860736 |
| ASSETS96 start baseline | 8269012992 | -76144640 |
| ASSETS96 end baseline | 8262897664 | -70029312 |
| ASSETS95 start baseline | 8267870208 | -75001856 |
| ASSETS95 end baseline | 8267149312 | -74280960 |
| ASSETS94 start baseline | 8272089088 | -79220736 |
| ASSETS94 end baseline | 8271847424 | -78979072 |
| ASSETS93 start baseline | 8273739776 | -80871424 |
| ASSETS93 end baseline | 8273690624 | -80822272 |
| ASSETS92 start baseline | 8288169984 | -95301632 |
| ASSETS92 end baseline | 8288092160 | -95223808 |
| ASSETS91 start baseline | 8293601280 | -100732928 |
| ASSETS91 end baseline | 8260710400 | -67842048 |
| TMPIMAGE100 probe baseline | 8227926016 | -35057664 |
| TMPIMAGE102 probe baseline | 8211337216 | -18468864 |
| Build gate | 7441920000 | +750948352 margin now |

Gate verdict: live free 8192868352 B ≥ 7441920000 B build gate — PASS,
margin +750948352 B. Vs ASSETS104 end 8192176128: +692224 B
(margin +750256128 at its end); vs ASSETS104 start
8200982528: -8114176 B (margin +759062528 at its start); vs ASSETS103 start
8207802368: -14934016 B (margin +765882368 at its start); vs ASSETS103
end 8206319616: -13451264 B (margin +764399616 at its end); vs ASSETS102 start
8214323200: -21454848 B (margin +772403200 at its start); vs TMPIMAGE102 probe 8211337216: -18468864 B
(margin +769417216 at its probe).
Older margins carried: ASSETS83 end +910086144,
ASSETS84 end +898416640, ASSETS85 end +889061376,
ASSETS86 end +882741248, ASSETS87 end +874446848, ASSETS88 end +874188800,
ASSETS89 end +867733504, ASSETS90 end +860127232, ASSETS91 end +818790400,
ASSETS92 end +846172160, ASSETS93 end +831770624, ASSETS94 end +829927424,
ASSETS95 end +825229312, ASSETS96 end +820977664, ASSETS97 end +814809088,
ASSETS98 end +803676160, ASSETS99 end +799956992, ASSETS100 end +790990848,
ASSETS101 end +782491648, ASSETS102 end +772190208, ASSETS103 end +764399616,
ASSETS104 end +750256128.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8192868352 -> 8195878912 +3010560 B, still PASS
margin +753958912 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS97 showed 8225357824->8256729088 rebound observed —
single snapshots not growth evidence, use series.
Margin ~750MB declining series carried (ASSETS104 end +750256128);
this lane ~751MB start / ~754MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets105-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev +
boot12-fd12):
`Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`,
`Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`,
`Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`,
`Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`,
`Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`,
`Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog,
  boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256
  `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`
  carried from R09FD4/ASSETS104 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS104 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS104 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE105/STATUS91 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS104).

Live names at start snapshot (exact, `logs/phase-assets105-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS104/TMPIMAGE105. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets105-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS104 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE105,
now (2026-12-12T05:29+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE102/ASSETS104, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
at ASSETS103 start 15.026/16.53/15.03h remaining;
at ASSETS104 start 14.991/16.495/14.995h remaining;
at this lane start 14.946/16.451/14.95h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE105 sibling (this lane — present start+end formal snapshots):
`TMPIMAGE105-AUDIT.md` PRESENT at start+end snapshots (20330 B).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE102.
`TMPIMAGE104-AUDIT.md` PRESENT at start+end snapshots (19700 B).
`TMPIMAGE103-AUDIT.md` PRESENT at start+end snapshots (20400 B).
`TMPIMAGE102-AUDIT.md` PRESENT at start+end snapshots (19828 B).
`TMPIMAGE101-AUDIT.md` PRESENT at start+end snapshots (19331 B).
`TMPIMAGE100-AUDIT.md` PRESENT at start+end snapshots (19829 B).
`TMPIMAGE99-AUDIT.md` PRESENT at start+end snapshots (20230 B).
`TMPIMAGE98-AUDIT.md` PRESENT at start+end snapshots (19492 B).
`TMPIMAGE97-AUDIT.md` PRESENT at start+end snapshots (19356 B).
`TMPIMAGE96-AUDIT.md` PRESENT at start+end snapshots (19676 B).
`TMPIMAGE95-AUDIT.md` PRESENT at start+end snapshots (18291 B).
`TMPIMAGE94-AUDIT.md` PRESENT at start+end snapshots (19882 B).
`TMPIMAGE93-AUDIT.md` PRESENT at start+end snapshots (19754 B).

STATUS91 sibling (this lane — absent start, present end):
`STATUS91-AUDIT.md` ABSENT at start snapshot this lane
(snapshot-or-absent).
`STATUS91-AUDIT.md` PRESENT at end snapshot this lane (41457 B).
`STATUS90-AUDIT.md` PRESENT at start+end snapshots (37748 B).
`STATUS89-AUDIT.md` PRESENT at start+end snapshots (39335 B).
`STATUS88-AUDIT.md` PRESENT at start+end snapshots (54635 B).
`STATUS87-AUDIT.md` PRESENT at start+end snapshots (52461 B).
`STATUS86-AUDIT.md` PRESENT at start+end snapshots (51082 B).
`STATUS85-AUDIT.md` PRESENT at start+end snapshots (47711 B).
`STATUS84-AUDIT.md` PRESENT at start+end snapshots (45781 B).
`STATUS83-AUDIT.md` PRESENT at start+end snapshots (45084 B).
`STATUS82-AUDIT.md` PRESENT at start+end snapshots (43752 B).
`STATUS81-AUDIT.md` PRESENT at start+end snapshots (43854 B).

`ASSETS104-AUDIT.md` PRESENT at start+end snapshots (21771 B, completed).
`ASSETS103-AUDIT.md` PRESENT at start+end snapshots (20588 B).
`ASSETS102-AUDIT.md` PRESENT at start+end snapshots (23110 B).
`ASSETS101-AUDIT.md` PRESENT at start+end snapshots (21936 B).
`ASSETS100-AUDIT.md` PRESENT at start+end snapshots (21273 B).
`ASSETS99-AUDIT.md` PRESENT at start+end snapshots (20271 B).
`ASSETS98-AUDIT.md` PRESENT at start+end snapshots (18977 B).
`ASSETS97-AUDIT.md` PRESENT at start+end snapshots (18202 B).
`ASSETS96-AUDIT.md` PRESENT at start+end snapshots (17756 B).
`ASSETS95-AUDIT.md` PRESENT at start+end snapshots (16802 B).
`ASSETS94-AUDIT.md` PRESENT at start+end snapshots (16253 B).
`ASSETS93-AUDIT.md` PRESENT at start+end snapshots (19038 B).
`PUSH184-AUDIT.md` PRESENT at start+end snapshots (4131 B).
`PUSH183-AUDIT.md` PRESENT at start+end snapshots (4130 B).
`PUSH182-AUDIT.md` PRESENT at start+end snapshots (4084 B).
`PUSH181-AUDIT.md` PRESENT at start+end snapshots (4026 B).
`PUSH180-AUDIT.md` PRESENT at start+end snapshots (3896 B).
`PUSH179-AUDIT.md` PRESENT at start+end snapshots (3814 B).
`PUSH178-AUDIT.md` PRESENT at start+end snapshots (4176 B).
`PUSH177-AUDIT.md` PRESENT at start+end snapshots (4027 B).
`PUSH176-AUDIT.md` PRESENT at start+end snapshots (4086 B).
`PUSH175-AUDIT.md` PRESENT at start+end snapshots (4243 B).
`PUSH174-AUDIT.md` PRESENT at start+end snapshots (4040 B).
`HEALTH113-AUDIT.md` PRESENT at start+end snapshots (15987 B).
`HEALTH112-AUDIT.md` PRESENT at start+end snapshots (16129 B).
`HEALTH111-AUDIT.md` PRESENT at start+end snapshots (16569 B).
`HEALTH110-AUDIT.md` PRESENT at start+end snapshots (14921 B).
`HEALTH109-AUDIT.md` PRESENT at start+end snapshots (15386 B).
`HEALTH108-AUDIT.md` PRESENT at start+end snapshots (16852 B).
`HEALTH107-AUDIT.md` PRESENT at start+end snapshots (18405 B).
`HEALTH106-AUDIT.md` PRESENT at start+end snapshots (15455 B).
`HEALTH105-AUDIT.md` PRESENT at start+end snapshots (16369 B).
`HEALTH104-AUDIT.md` PRESENT at start+end snapshots (16768 B).
`HEALTH103-AUDIT.md` PRESENT at start+end snapshots (15524 B).
`RELEASE86-AUDIT.md` PRESENT at start+end snapshots (29186 B).
`RELEASE85-AUDIT.md` PRESENT at start+end snapshots (29693 B).
`RELEASE84-AUDIT.md` PRESENT at start+end snapshots (29567 B).
`RELEASE83-AUDIT.md` PRESENT at start+end snapshots (29088 B).
`RELEASE82-AUDIT.md` PRESENT at start+end snapshots (28768 B).
`RELEASE81-AUDIT.md` PRESENT at start+end snapshots (28360 B).
`RELEASE80-AUDIT.md` PRESENT at start+end snapshots (28846 B).
`RELEASE79-AUDIT.md` PRESENT at start+end snapshots (28373 B).
`RELEASE78-AUDIT.md` PRESENT at start+end snapshots (28631 B).
`RELEASE77-AUDIT.md` PRESENT at start+end snapshots (29714 B).
`RELEASE76-AUDIT.md` PRESENT at start+end snapshots (28114 B).
`RELEASE75-AUDIT.md` PRESENT at start+end snapshots (28144 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD 81a61ef6 per ASSETS104/PUSH183 spawn —
  live HEAD at start+end snapshots is f126b665e9719c4106ae0d35727b0cf772b92724
  (parent 81a61ef697866bde912abf4cabe3df993bfe2d26 token 81a61ef6, grandparent c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 token c10d4bc4).
  f126b665 is the commit created by the PUSH183 lane record
  (`PUSH183-AUDIT.md` PRESENT 4130 B; parent
  `81a61ef697866bde912abf4cabe3df993bfe2d26`, subject
  `work: push182 record, status89, release83, health109, assets96, tmpimage84`);
  HEAD f126b665 subject is `work: push183 record, status90, release84, health110, assets97, tmpimage85`.
- Recorded start snapshot (`logs/phase-assets105-snapshot.log`):
  HEAD_SHORT f126b66, token f126b665, token f126b66, HEAD_FULL
  `f126b665e9719c4106ae0d35727b0cf772b92724`,
  parent
  `81a61ef697866bde912abf4cabe3df993bfe2d26` (token 81a61ef6, short 81a61ef),
  grandparent
  `c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` (token c10d4bc4, short c10d4bc),
  subject
  `work: push183 record, status90, release84, health110, assets97, tmpimage85`.
  Parent subject
  `work: push182 record, status89, release83, health109, assets96, tmpimage84`.
- Recorded end snapshot (`logs/phase-assets105-snapshot-end.log`):
  HEAD_SHORT f126b66, token f126b665, token f126b66, HEAD_FULL
  `f126b665e9719c4106ae0d35727b0cf772b92724`,
  parent
  `81a61ef697866bde912abf4cabe3df993bfe2d26` (token 81a61ef6),
  grandparent
  `c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` (token c10d4bc4),
  subject
  `work: push183 record, status90, release84, health110, assets97, tmpimage85`.
  HEAD stable between start and end snapshots (f126b665 -> f126b665):
  `PUSH184-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH183-AUDIT.md` PRESENT at start+end snapshots.
- HEAD actual: f126b665 at start snapshot and f126b665 at end snapshot —
  start full f126b665e9719c4106ae0d35727b0cf772b92724 verified above;
  end full f126b665e9719c4106ae0d35727b0cf772b92724 verified above;
  briefed token 81a61ef6 verified live as parent / ASSETS104 HEAD (PUSH183 audit PRESENT; its record commit f126b665 is now HEAD);
  tokens f126b665e9719c4106ae0d35727b0cf772b92724, f126b665, f126b66,
  81a61ef697866bde912abf4cabe3df993bfe2d26, 81a61ef6, 81a61ef,
  c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2, c10d4bc4, c10d4bc,
  de3948362bd730439c2c831342b6714c22606d04, de394836, de39483,
  8f7c5182865b59b64c8642c014e6b6817e86bc23, 8f7c5182, 8f7c518,
  8f8701d67909d456afa73c868cc72b939420fab1, 8f8701d6, 8f8701d,
  edfd92234d65c254de5f243a84cb297ac6d8d1f9, edfd9223, edfd922 carried;
  `PUSH184-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH183-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE105-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS91-AUDIT.md` ABSENT at start snapshot;
  `STATUS91-AUDIT.md` PRESENT at end snapshot;
  `ASSETS104-AUDIT.md` PRESENT at start+end snapshots.
- PUSH184 may land note: `PUSH184-AUDIT.md` PRESENT at start+end snapshots;
  PUSH184 record commit not yet HEAD (PUSH184 may land note, HEAD still f126b665);
  PUSH183 audit PRESENT and its record commit is HEAD (HEAD
  f126b665 is PUSH183 record), so a PUSH184 bundle may
  advance HEAD beyond f126b665 (PUSH184 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (f126b665, 81a61ef6, c10d4bc4, de394836, 8f7c5182, 8f8701d6, edfd9223 + full forms).
  PUSH183 may land note carried for continuity (superseded, landed as HEAD f126b665).
  PUSH182 may land note carried for continuity (superseded, landed as HEAD 81a61ef).
  PUSH181 may land note carried for continuity (superseded, landed as HEAD c10d4bc).
  PUSH180 may land note carried for continuity (superseded, landed as HEAD de394836).

## Harness / seed / cleanup

`scripts/test-assets105.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8192868352`, ASSETS104 start
8200982528 delta -8114176 + arithmetic 8192868352-8200982528=-8114176,
ASSETS104 end 8192176128 delta +692224 + arithmetic 8192868352-8192176128=692224,
gate 7441920000 + margin 750948352 + arithmetic
8192868352-7441920000=750948352 + PASS, end DF 8195878912 delta
+3010560 + arithmetic 8195878912-8192868352=3010560 + end margin
753958912 + arithmetic 8195878912-7441920000=753958912,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, f126b665e9719c4106ae0d35727b0cf772b92724 full
HEAD token + f126b665 token + f126b66 token +
81a61ef697866bde912abf4cabe3df993bfe2d26 full parent/81a61ef6 token + 81a61ef6 token + 81a61ef token +
c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 full grandparent token + c10d4bc4 token + c10d4bc token +
de3948362bd730439c2c831342b6714c22606d04 full token + de394836 token + de39483 token,
PUSH184 may land note + PUSH183 may land note + PUSH182 may land note + PUSH181 may land note + PUSH180 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE105-AUDIT.md` PRESENT token,
`TMPIMAGE104-AUDIT.md` PRESENT token,
`STATUS91-AUDIT.md` ABSENT token,
`STATUS91-AUDIT.md` PRESENT token at end,
`STATUS90-AUDIT.md` PRESENT token,
`ASSETS104-AUDIT.md` PRESENT token,
`PUSH184-AUDIT.md` PRESENT token,
`PUSH183-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.026/16.53/15.03 + 14.991/16.495/14.995 + 14.946/16.451/14.95,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; siblings live presence
printed snapshot-only, not hard-asserted). Live DF and live HEAD
printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not
hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets105-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets105/seed-audit.md`, df
  token flipped `DF_FREE 8192868352`->`DF_FREE 8192868353`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets105-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets105-harness-postclean.log`), seed FAIL
  (`logs/phase-assets105-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets105-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets105.py`,
`logs/phase-assets105-*.log`.
