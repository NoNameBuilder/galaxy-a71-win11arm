# ASSETS104 audit — disk + out/ assets snapshot #104 (report only)

Lane ASSETS104. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets104/` (removed at end, verified absent).
Logs: `logs/phase-assets104-*.log`. Harness: `scripts/test-assets104.py`.

Sources read: `ASSETS103-AUDIT.md` (DF 8207802368 start ->
8206319616 end, margin +765882368 start / +764399616 end,
HEAD c10d4bc4 PUSH182 at its snapshots, 15 imgs,
feeds 2+symlink, mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE104-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end
snapshots this lane; HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged via TMPIMAGE102/ASSETS103),
`STATUS90-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end
snapshots this lane; DF/HEAD tokens in that file not applicable).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets104-snapshot.log`, rc0, scratch
`tmp/phase-assets104/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets104-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets104-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T05:27:08.532600+02:00 start,
2026-12-12T05:27:14.467803+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS103; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets104-snapshot.log`):
DF_FREE 8200982528

Arithmetic: 8200982528-8207802368=-6819840
Arithmetic: 8200982528-8206319616=-5337088
Arithmetic: 8200982528-8214323200=-13340672
Arithmetic: 8200982528-8214110208=-13127680
Arithmetic: 8200982528-8226762752=-25780224
Arithmetic: 8200982528-8224411648=-23429120
Arithmetic: 8200982528-8238333952=-37351424
Arithmetic: 8200982528-8232910848=-31928320
Arithmetic: 8200982528-8245518336=-44535808
Arithmetic: 8200982528-8241876992=-40894464
Arithmetic: 8200982528-8247971840=-46989312
Arithmetic: 8200982528-8245596160=-44613632
Arithmetic: 8200982528-8225357824=-24375296
Arithmetic: 8200982528-8256729088=-55746560
Arithmetic: 8200982528-8269012992=-68030464
Arithmetic: 8200982528-8262897664=-61915136
Arithmetic: 8200982528-8267870208=-66887680
Arithmetic: 8200982528-8267149312=-66166784
Arithmetic: 8200982528-8272089088=-71106560
Arithmetic: 8200982528-8271847424=-70864896
Arithmetic: 8200982528-8273739776=-72757248
Arithmetic: 8200982528-8273690624=-72708096
Arithmetic: 8200982528-8288169984=-87187456
Arithmetic: 8200982528-8288092160=-87109632
Arithmetic: 8200982528-8293601280=-92618752
Arithmetic: 8200982528-8260710400=-59727872
Arithmetic: 8200982528-8227926016=-26943488
Arithmetic: 8200982528-8211337216=-10354688
Arithmetic: 8200982528-7441920000=759062528
Arithmetic: 8192176128-8200982528=-8806400
Arithmetic: 8192176128-7441920000=750256128
Arithmetic: 8192176128-8207802368=-15626240
Arithmetic: 8192176128-8206319616=-14143488
Arithmetic: 8192176128-8214323200=-22147072
Arithmetic: 8192176128-8214110208=-21934080
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS104 now (start snapshot) | 8200982528 | — |
| ASSETS103 start baseline | 8207802368 | -6819840 |
| ASSETS103 end baseline | 8206319616 | -5337088 |
| ASSETS102 start baseline | 8214323200 | -13340672 |
| ASSETS102 end baseline | 8214110208 | -13127680 |
| ASSETS101 start baseline | 8226762752 | -25780224 |
| ASSETS101 end baseline | 8224411648 | -23429120 |
| ASSETS100 start baseline | 8238333952 | -37351424 |
| ASSETS100 end baseline | 8232910848 | -31928320 |
| ASSETS99 start baseline | 8245518336 | -44535808 |
| ASSETS99 end baseline | 8241876992 | -40894464 |
| ASSETS98 start baseline | 8247971840 | -46989312 |
| ASSETS98 end baseline | 8245596160 | -44613632 |
| ASSETS97 start baseline | 8225357824 | -24375296 |
| ASSETS97 end baseline | 8256729088 | -55746560 |
| ASSETS96 start baseline | 8269012992 | -68030464 |
| ASSETS96 end baseline | 8262897664 | -61915136 |
| ASSETS95 start baseline | 8267870208 | -66887680 |
| ASSETS95 end baseline | 8267149312 | -66166784 |
| ASSETS94 start baseline | 8272089088 | -71106560 |
| ASSETS94 end baseline | 8271847424 | -70864896 |
| ASSETS93 start baseline | 8273739776 | -72757248 |
| ASSETS93 end baseline | 8273690624 | -72708096 |
| ASSETS92 start baseline | 8288169984 | -87187456 |
| ASSETS92 end baseline | 8288092160 | -87109632 |
| ASSETS91 start baseline | 8293601280 | -92618752 |
| ASSETS91 end baseline | 8260710400 | -59727872 |
| TMPIMAGE100 probe baseline | 8227926016 | -26943488 |
| TMPIMAGE102 probe baseline | 8211337216 | -10354688 |
| Build gate | 7441920000 | +759062528 margin now |

Gate verdict: live free 8200982528 B ≥ 7441920000 B build gate — PASS,
margin +759062528 B. Vs ASSETS103 end 8206319616: -5337088 B
(margin +764399616 at its end); vs ASSETS103 start
8207802368: -6819840 B (margin +765882368 at its start); vs ASSETS102 start
8214323200: -13340672 B (margin +772403200 at its start); vs ASSETS102
end 8214110208: -13127680 B (margin +772190208 at its end); vs ASSETS101 start
8226762752: -25780224 B (margin +784842752 at its start); vs ASSETS101
end 8224411648: -23429120 B (margin +782491648 at its end); vs ASSETS100 start
8238333952: -37351424 B (margin +796413952 at its start); vs TMPIMAGE102 probe 8211337216: -10354688 B
(margin +769417216 at its probe).
Older margins carried: ASSETS83 end +910086144,
ASSETS84 end +898416640, ASSETS85 end +889061376,
ASSETS86 end +882741248, ASSETS87 end +874446848, ASSETS88 end +874188800,
ASSETS89 end +867733504, ASSETS90 end +860127232, ASSETS91 end +818790400,
ASSETS92 end +846172160, ASSETS93 end +831770624, ASSETS94 end +829927424,
ASSETS95 end +825229312, ASSETS96 end +820977664, ASSETS97 end +814809088,
ASSETS98 end +803676160, ASSETS99 end +799956992, ASSETS100 end +790990848,
ASSETS101 end +782491648, ASSETS102 end +772190208, ASSETS103 end +764399616.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8200982528 -> 8192176128 -8806400 B, still PASS
margin +750256128 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS97 showed 8225357824->8256729088 rebound observed —
single snapshots not growth evidence, use series.
Margin ~764MB declining series carried (ASSETS103 end +764399616);
this lane ~759MB start / ~750MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets104-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS103 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS103 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS103 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE104/STATUS90 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS103).

Live names at start snapshot (exact, `logs/phase-assets104-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS103/TMPIMAGE103. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets104-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS103 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE103,
now (2026-12-12T05:27+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE102/ASSETS103, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
at ASSETS102 start 15.078/16.583/15.082h remaining;
at ASSETS103 start 15.026/16.53/15.03h remaining;
at this lane start 14.991/16.495/14.995h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE104 sibling (this lane — absent start+end):
`TMPIMAGE104-AUDIT.md` ABSENT at start+end snapshots this lane
(snapshot-or-absent).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE102.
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
`TMPIMAGE92-AUDIT.md` PRESENT at start+end snapshots (19809 B).

STATUS90 sibling (this lane — absent start+end):
`STATUS90-AUDIT.md` ABSENT at start+end snapshots this lane
(snapshot-or-absent).
`STATUS89-AUDIT.md` PRESENT at start+end snapshots (39335 B).
`STATUS88-AUDIT.md` PRESENT at start+end snapshots (54635 B).
`STATUS87-AUDIT.md` PRESENT at start+end snapshots (52461 B).
`STATUS86-AUDIT.md` PRESENT at start+end snapshots (51082 B).
`STATUS85-AUDIT.md` PRESENT at start+end snapshots (47711 B).
`STATUS84-AUDIT.md` PRESENT at start+end snapshots (45781 B).
`STATUS83-AUDIT.md` PRESENT at start+end snapshots (45084 B).
`STATUS82-AUDIT.md` PRESENT at start+end snapshots (43752 B).
`STATUS81-AUDIT.md` PRESENT at start+end snapshots (43854 B).

`ASSETS103-AUDIT.md` PRESENT at start+end snapshots (20588 B, completed).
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
`RELEASE74-AUDIT.md` PRESENT at start+end snapshots (28087 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD c10d4bc4 per ASSETS103/PUSH182 spawn —
  live HEAD at start+end snapshots is 81a61ef697866bde912abf4cabe3df993bfe2d26
  (parent c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 token c10d4bc4, grandparent de3948362bd730439c2c831342b6714c22606d04 token de394836).
  81a61ef is the commit created by the PUSH182 lane record
  (`PUSH182-AUDIT.md` PRESENT 4084 B; parent
  `c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2`, subject
  `work: push181 record, status88, release82, health108, assets95, tmpimage83`);
  HEAD 81a61ef subject is `work: push182 record, status89, release83, health109, assets96, tmpimage84`.
- Recorded start snapshot (`logs/phase-assets104-snapshot.log`):
  HEAD_SHORT 81a61ef, token 81a61ef6, token 81a61ef, HEAD_FULL
  `81a61ef697866bde912abf4cabe3df993bfe2d26`,
  parent
  `c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` (token c10d4bc4, short c10d4bc),
  grandparent
  `de3948362bd730439c2c831342b6714c22606d04` (token de394836, short de39483),
  subject
  `work: push182 record, status89, release83, health109, assets96, tmpimage84`.
  Parent subject
  `work: push181 record, status88, release82, health108, assets95, tmpimage83`.
- Recorded end snapshot (`logs/phase-assets104-snapshot-end.log`):
  HEAD_SHORT 81a61ef, token 81a61ef6, token 81a61ef, HEAD_FULL
  `81a61ef697866bde912abf4cabe3df993bfe2d26`,
  parent
  `c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` (token c10d4bc4),
  grandparent
  `de3948362bd730439c2c831342b6714c22606d04` (token de394836),
  subject
  `work: push182 record, status89, release83, health109, assets96, tmpimage84`.
  HEAD stable between start and end snapshots (81a61ef -> 81a61ef):
  `PUSH183-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH182-AUDIT.md` PRESENT at start+end snapshots.
- HEAD actual: 81a61ef at start snapshot and 81a61ef at end snapshot —
  start full 81a61ef697866bde912abf4cabe3df993bfe2d26 verified above;
  end full 81a61ef697866bde912abf4cabe3df993bfe2d26 verified above;
  briefed token c10d4bc4 verified live as parent / ASSETS103 HEAD (PUSH182 audit PRESENT; its record commit 81a61ef is now HEAD);
  tokens 81a61ef697866bde912abf4cabe3df993bfe2d26, 81a61ef6, 81a61ef,
  c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2, c10d4bc4, c10d4bc,
  de3948362bd730439c2c831342b6714c22606d04, de394836, de39483,
  8f7c5182865b59b64c8642c014e6b6817e86bc23, 8f7c5182, 8f7c518,
  8f8701d67909d456afa73c868cc72b939420fab1, 8f8701d6, 8f8701d,
  edfd92234d65c254de5f243a84cb297ac6d8d1f9, edfd9223, edfd922 carried;
  `PUSH183-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH182-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE104-AUDIT.md` ABSENT at start+end snapshots;
  `STATUS90-AUDIT.md` ABSENT at start+end snapshots;
  `ASSETS103-AUDIT.md` PRESENT at start+end snapshots.
- PUSH183 may land note: `PUSH183-AUDIT.md` PRESENT at start+end snapshots;
  PUSH183 record commit not yet HEAD (PUSH183 may land note, HEAD still 81a61ef);
  PUSH182 audit PRESENT and its record commit is HEAD (HEAD
  81a61ef is PUSH182 record), so a PUSH183 bundle may
  advance HEAD beyond 81a61ef (PUSH183 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (81a61ef6, c10d4bc4, de394836, 8f7c5182, 8f8701d6, edfd9223 + full forms).
  PUSH182 may land note carried for continuity (superseded, landed as HEAD 81a61ef).
  PUSH181 may land note carried for continuity (superseded, landed as HEAD c10d4bc).
  PUSH180 may land note carried for continuity (superseded, landed as HEAD de394836).

## Harness / seed / cleanup

`scripts/test-assets104.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8200982528`, ASSETS103 start
8207802368 delta -6819840 + arithmetic 8200982528-8207802368=-6819840,
ASSETS103 end 8206319616 delta -5337088 + arithmetic 8200982528-8206319616=-5337088,
gate 7441920000 + margin 759062528 + arithmetic
8200982528-7441920000=759062528 + PASS, end DF 8192176128 delta
-8806400 + arithmetic 8192176128-8200982528=-8806400 + end margin
750256128 + arithmetic 8192176128-7441920000=750256128,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 81a61ef697866bde912abf4cabe3df993bfe2d26 full
HEAD token + 81a61ef6 token + 81a61ef token +
c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 full parent/c10d4bc4 token + c10d4bc4 token + c10d4bc token +
de3948362bd730439c2c831342b6714c22606d04 full grandparent token + de394836 token + de39483 token,
PUSH183 may land note + PUSH182 may land note + PUSH181 may land note + PUSH180 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE104-AUDIT.md` ABSENT token,
`TMPIMAGE103-AUDIT.md` PRESENT token,
`STATUS90-AUDIT.md` ABSENT token,
`STATUS89-AUDIT.md` PRESENT token,
`ASSETS103-AUDIT.md` PRESENT token,
`PUSH183-AUDIT.md` PRESENT token,
`PUSH182-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.078/16.583/15.082 + 15.026/16.53/15.03 + 14.991/16.495/14.995,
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

- Normal: PASS rc0 (`logs/phase-assets104-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets104/seed-audit.md`, df
  token flipped `DF_FREE 8200982528`->`DF_FREE 8200982529`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets104-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets104-harness-postclean.log`), seed FAIL
  (`logs/phase-assets104-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets104-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets104.py`,
`logs/phase-assets104-*.log`.
