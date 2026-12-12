# ASSETS103 audit — disk + out/ assets snapshot #103 (report only)

Lane ASSETS103. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets103/` (removed at end, verified absent).
Logs: `logs/phase-assets103-*.log`. Harness: `scripts/test-assets103.py`.

Sources read: `ASSETS102-AUDIT.md` (DF 8214323200 start ->
8214110208 end, margin +772403200 start / +772190208 end,
HEAD de394836 PUSH181 at its snapshots, 15 imgs,
feeds 2+symlink, mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE102-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane 19828 B; HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged via TMPIMAGE102),
`STATUS89-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end
snapshots this lane; DF/HEAD tokens in that file not applicable).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets103-snapshot.log`, rc0, scratch
`tmp/phase-assets103/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets103-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets103-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T05:25:03.522835+02:00 start,
2026-12-12T05:25:38.665853+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS102; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets103-snapshot.log`):
DF_FREE 8207802368

Arithmetic: 8207802368-8214323200=-6520832
Arithmetic: 8207802368-8214110208=-6307840
Arithmetic: 8207802368-8226762752=-18960384
Arithmetic: 8207802368-8224411648=-16609280
Arithmetic: 8207802368-8238333952=-30531584
Arithmetic: 8207802368-8232910848=-25108480
Arithmetic: 8207802368-8245518336=-37715968
Arithmetic: 8207802368-8241876992=-34074624
Arithmetic: 8207802368-8247971840=-40169472
Arithmetic: 8207802368-8245596160=-37793792
Arithmetic: 8207802368-8225357824=-17555456
Arithmetic: 8207802368-8256729088=-48926720
Arithmetic: 8207802368-8269012992=-61210624
Arithmetic: 8207802368-8262897664=-55095296
Arithmetic: 8207802368-8267870208=-60067840
Arithmetic: 8207802368-8267149312=-59346944
Arithmetic: 8207802368-8272089088=-64286720
Arithmetic: 8207802368-8271847424=-64045056
Arithmetic: 8207802368-8273739776=-65937408
Arithmetic: 8207802368-8273690624=-65888256
Arithmetic: 8207802368-8288169984=-80367616
Arithmetic: 8207802368-8288092160=-80289792
Arithmetic: 8207802368-8293601280=-85798912
Arithmetic: 8207802368-8260710400=-52908032
Arithmetic: 8207802368-8227926016=-20123648
Arithmetic: 8207802368-8211337216=-3534848
Arithmetic: 8207802368-7441920000=765882368
Arithmetic: 8206319616-8207802368=-1482752
Arithmetic: 8206319616-7441920000=764399616
Arithmetic: 8206319616-8214323200=-8003584
Arithmetic: 8206319616-8214110208=-7790592
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS103 now (start snapshot) | 8207802368 | — |
| ASSETS102 start baseline | 8214323200 | -6520832 |
| ASSETS102 end baseline | 8214110208 | -6307840 |
| ASSETS101 start baseline | 8226762752 | -18960384 |
| ASSETS101 end baseline | 8224411648 | -16609280 |
| ASSETS100 start baseline | 8238333952 | -30531584 |
| ASSETS100 end baseline | 8232910848 | -25108480 |
| ASSETS99 start baseline | 8245518336 | -37715968 |
| ASSETS99 end baseline | 8241876992 | -34074624 |
| ASSETS98 start baseline | 8247971840 | -40169472 |
| ASSETS98 end baseline | 8245596160 | -37793792 |
| ASSETS97 start baseline | 8225357824 | -17555456 |
| ASSETS97 end baseline | 8256729088 | -48926720 |
| ASSETS96 start baseline | 8269012992 | -61210624 |
| ASSETS96 end baseline | 8262897664 | -55095296 |
| ASSETS95 start baseline | 8267870208 | -60067840 |
| ASSETS95 end baseline | 8267149312 | -59346944 |
| ASSETS94 start baseline | 8272089088 | -64286720 |
| ASSETS94 end baseline | 8271847424 | -64045056 |
| ASSETS93 start baseline | 8273739776 | -65937408 |
| ASSETS93 end baseline | 8273690624 | -65888256 |
| ASSETS92 start baseline | 8288169984 | -80367616 |
| ASSETS92 end baseline | 8288092160 | -80289792 |
| ASSETS91 start baseline | 8293601280 | -85798912 |
| ASSETS91 end baseline | 8260710400 | -52908032 |
| TMPIMAGE100 probe baseline | 8227926016 | -20123648 |
| TMPIMAGE102 probe baseline | 8211337216 | -3534848 |
| Build gate | 7441920000 | +765882368 margin now |

Gate verdict: live free 8207802368 B ≥ 7441920000 B build gate — PASS,
margin +765882368 B. Vs ASSETS102 end 8214110208: -6307840 B
(margin +772190208 at its end); vs ASSETS102 start
8214323200: -6520832 B (margin +772403200 at its start); vs ASSETS101 start
8226762752: -18960384 B (margin +784842752 at its start); vs ASSETS101
end 8224411648: -16609280 B (margin +782491648 at its end); vs ASSETS100 start
8238333952: -30531584 B (margin +796413952 at its start); vs ASSETS100
end 8232910848: -25108480 B (margin +790990848 at its end); vs ASSETS99 start
8245518336: -37715968 B; vs ASSETS98 end
8245596160: -37793792 B; vs TMPIMAGE102 probe 8211337216: -3534848 B
(margin +769417216 at its probe).
Older margins carried: ASSETS83 end +910086144,
ASSETS84 end +898416640, ASSETS85 end +889061376,
ASSETS86 end +882741248, ASSETS87 end +874446848, ASSETS88 end +874188800,
ASSETS89 end +867733504, ASSETS90 end +860127232, ASSETS91 end +818790400,
ASSETS92 end +846172160, ASSETS93 end +831770624, ASSETS94 end +829927424,
ASSETS95 end +825229312, ASSETS96 end +820977664, ASSETS97 end +814809088,
ASSETS98 end +803676160, ASSETS99 end +799956992, ASSETS100 end +790990848,
ASSETS101 end +782491648, ASSETS102 end +772190208.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8207802368 -> 8206319616 -1482752 B, still PASS
margin +764399616 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS97 showed 8225357824->8256729088 rebound observed —
single snapshots not growth evidence, use series.
Margin ~772MB declining series carried; this lane
~765MB start / ~764MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets103-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS102 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS102 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS102 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE102/STATUS89 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS102).

Live names at start snapshot (exact, `logs/phase-assets103-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS102/TMPIMAGE102. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets103-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS102 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE102,
now (2026-12-12T05:25+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE102/ASSETS102, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
at ASSETS102 start 15.078/16.583/15.082h remaining;
at this lane start 15.026/16.53/15.03h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE102 sibling (this lane — present start+end):
`TMPIMAGE102-AUDIT.md` PRESENT at start+end snapshots this lane
(19828 B, snapshot-or-absent).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE102.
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

STATUS89 sibling (this lane — absent start+end):
`STATUS89-AUDIT.md` ABSENT at start+end snapshots this lane
(snapshot-or-absent).
`STATUS88-AUDIT.md` PRESENT at start+end snapshots (54635 B).
`STATUS87-AUDIT.md` PRESENT at start+end snapshots (52461 B).
`STATUS86-AUDIT.md` PRESENT at start+end snapshots (51082 B).
`STATUS85-AUDIT.md` PRESENT at start+end snapshots (47711 B).
`STATUS84-AUDIT.md` PRESENT at start+end snapshots (45781 B).
`STATUS83-AUDIT.md` PRESENT at start+end snapshots (45084 B).
`STATUS82-AUDIT.md` PRESENT at start+end snapshots (43752 B).
`STATUS81-AUDIT.md` PRESENT at start+end snapshots (43854 B).

`ASSETS102-AUDIT.md` PRESENT at start+end snapshots (23110 B, completed).
`ASSETS101-AUDIT.md` PRESENT at start+end snapshots (21936 B).
`ASSETS100-AUDIT.md` PRESENT at start+end snapshots (21273 B).
`ASSETS99-AUDIT.md` PRESENT at start+end snapshots (20271 B).
`ASSETS98-AUDIT.md` PRESENT at start+end snapshots (18977 B).
`ASSETS97-AUDIT.md` PRESENT at start+end snapshots (18202 B).
`ASSETS96-AUDIT.md` PRESENT at start+end snapshots (17756 B).
`ASSETS95-AUDIT.md` PRESENT at start+end snapshots (16802 B).
`ASSETS94-AUDIT.md` PRESENT at start+end snapshots (16253 B).
`ASSETS93-AUDIT.md` PRESENT at start+end snapshots (19038 B).
`PUSH182-AUDIT.md` PRESENT at start+end snapshots (4084 B).
`PUSH181-AUDIT.md` PRESENT at start+end snapshots (4026 B).
`PUSH180-AUDIT.md` PRESENT at start+end snapshots (3896 B).
`PUSH179-AUDIT.md` PRESENT at start+end snapshots (3814 B).
`PUSH178-AUDIT.md` PRESENT at start+end snapshots (4176 B).
`PUSH177-AUDIT.md` PRESENT at start+end snapshots (4027 B).
`PUSH176-AUDIT.md` PRESENT at start+end snapshots (4086 B).
`PUSH175-AUDIT.md` PRESENT at start+end snapshots (4243 B).
`PUSH174-AUDIT.md` PRESENT at start+end snapshots (4040 B).
`HEALTH111-AUDIT.md` PRESENT at start+end snapshots (16569 B).
`HEALTH110-AUDIT.md` PRESENT at start+end snapshots (14921 B).
`HEALTH109-AUDIT.md` PRESENT at start+end snapshots (15386 B).
`HEALTH108-AUDIT.md` PRESENT at start+end snapshots (16852 B).
`HEALTH107-AUDIT.md` PRESENT at start+end snapshots (18405 B).
`HEALTH106-AUDIT.md` PRESENT at start+end snapshots (15455 B).
`HEALTH105-AUDIT.md` PRESENT at start+end snapshots (16369 B).
`HEALTH104-AUDIT.md` PRESENT at start+end snapshots (16768 B).
`HEALTH103-AUDIT.md` PRESENT at start+end snapshots (15524 B).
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

- Lane-start briefed tokens: HEAD de394836 per ASSETS102/PUSH181 spawn —
  live HEAD at start+end snapshots is c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2
  (parent de3948362bd730439c2c831342b6714c22606d04 token de394836, grandparent 8f7c5182865b59b64c8642c014e6b6817e86bc23 token 8f7c5182).
  c10d4bc is the commit created by the PUSH181 lane record
  (`PUSH181-AUDIT.md` PRESENT 4026 B; parent
  `de3948362bd730439c2c831342b6714c22606d04`, subject
  `work: push180 record, status87, release81, health107, assets94, tmpimage82`);
  HEAD c10d4bc subject is `work: push181 record, status88, release82, health108, assets95, tmpimage83`.
- Recorded start snapshot (`logs/phase-assets103-snapshot.log`):
  HEAD_SHORT c10d4bc, token c10d4bc4, token c10d4bc, HEAD_FULL
  `c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2`,
  parent
  `de3948362bd730439c2c831342b6714c22606d04` (token de394836, short de39483),
  grandparent
  `8f7c5182865b59b64c8642c014e6b6817e86bc23` (token 8f7c5182, short 8f7c518),
  subject
  `work: push181 record, status88, release82, health108, assets95, tmpimage83`.
  Parent subject
  `work: push180 record, status87, release81, health107, assets94, tmpimage82`.
- Recorded end snapshot (`logs/phase-assets103-snapshot-end.log`):
  HEAD_SHORT c10d4bc, token c10d4bc4, token c10d4bc, HEAD_FULL
  `c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2`,
  parent
  `de3948362bd730439c2c831342b6714c22606d04` (token de394836),
  grandparent
  `8f7c5182865b59b64c8642c014e6b6817e86bc23` (token 8f7c5182),
  subject
  `work: push181 record, status88, release82, health108, assets95, tmpimage83`.
  HEAD stable between start and end snapshots (c10d4bc -> c10d4bc):
  `PUSH182-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH181-AUDIT.md` PRESENT at start+end snapshots.
- HEAD actual: c10d4bc at start snapshot and c10d4bc at end snapshot —
  start full c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 verified above;
  end full c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 verified above;
  briefed token de394836 verified live as parent / ASSETS102 HEAD (PUSH181 audit PRESENT; its record commit c10d4bc is now HEAD);
  tokens c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2, c10d4bc4, c10d4bc,
  de3948362bd730439c2c831342b6714c22606d04, de394836, de39483,
  8f7c5182865b59b64c8642c014e6b6817e86bc23, 8f7c5182, 8f7c518,
  8f8701d67909d456afa73c868cc72b939420fab1, 8f8701d6, 8f8701d,
  edfd92234d65c254de5f243a84cb297ac6d8d1f9, edfd9223, edfd922 carried;
  `PUSH182-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH181-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE102-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS89-AUDIT.md` ABSENT at start+end snapshots;
  `ASSETS102-AUDIT.md` PRESENT at start+end snapshots.
- PUSH182 may land note: `PUSH182-AUDIT.md` PRESENT at start+end snapshots;
  PUSH182 record commit not yet HEAD (PUSH182 may land note, HEAD still c10d4bc);
  PUSH181 audit PRESENT and its record commit is HEAD (HEAD
  c10d4bc is PUSH181 record), so a PUSH182 bundle may
  advance HEAD beyond c10d4bc (PUSH182 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (c10d4bc4, de394836, 8f7c5182, 8f8701d6, edfd9223 + full forms).
  PUSH181 may land note carried for continuity (superseded, landed as HEAD c10d4bc).
  PUSH180 may land note carried for continuity (superseded, landed as HEAD de394836).

## Harness / seed / cleanup

`scripts/test-assets103.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8207802368`, ASSETS102 start
8214323200 delta -6520832 + arithmetic 8207802368-8214323200=-6520832,
ASSETS102 end 8214110208 delta -6307840 + arithmetic 8207802368-8214110208=-6307840,
gate 7441920000 + margin 765882368 + arithmetic
8207802368-7441920000=765882368 + PASS, end DF 8206319616 delta
-1482752 + arithmetic 8206319616-8207802368=-1482752 + end margin
764399616 + arithmetic 8206319616-7441920000=764399616,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 full
HEAD token + c10d4bc4 token + c10d4bc token +
de3948362bd730439c2c831342b6714c22606d04 full parent/de394836 token + de394836 token + de39483 token +
8f7c5182865b59b64c8642c014e6b6817e86bc23 full grandparent token + 8f7c5182 token + 8f7c518 token,
PUSH182 may land note + PUSH181 may land note + PUSH180 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE102-AUDIT.md` PRESENT token,
`STATUS89-AUDIT.md` ABSENT token,
`STATUS88-AUDIT.md` PRESENT token,
`ASSETS102-AUDIT.md` PRESENT token,
`PUSH182-AUDIT.md` PRESENT token,
`PUSH181-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.078/16.583/15.082 + 15.026/16.53/15.03,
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

- Normal: PASS rc0 (`logs/phase-assets103-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets103/seed-audit.md`, df
  token flipped `DF_FREE 8207802368`->`DF_FREE 8207802369`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets103-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets103-harness-postclean.log`), seed FAIL
  (`logs/phase-assets103-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets103-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets103.py`,
`logs/phase-assets103-*.log`.
