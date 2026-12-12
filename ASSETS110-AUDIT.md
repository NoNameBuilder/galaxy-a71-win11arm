# ASSETS110 audit — disk + out/ assets snapshot #110 (report only)

Lane ASSETS110. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets110/` (removed at end, verified absent).
Logs: `logs/phase-assets110-*.log`. Harness: `scripts/test-assets110.py`.

Sources read: `ASSETS109-AUDIT.md` (DF 8168980480 start ->
8172650496 end, margin +727060480 start / +730730496 end,
HEAD 6ba012e9 PUSH186-record-at-its-snapshots, 15 imgs,
feeds 2+symlink, mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE111-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start snapshot, PRESENT at end snapshot this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B carried
unchanged via TMPIMAGE102/ASSETS109),
`STATUS95-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end formal snapshots this lane; DF/HEAD tokens in that
file not applicable).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets110-snapshot.log`, rc0, scratch
`tmp/phase-assets110/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets110-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets110-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T05:37:54.825438+02:00 start,
2026-12-12T05:38:00.873926+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS109; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets110-snapshot.log`):
DF_FREE 8159399936

Arithmetic: 8159399936-8168980480=-9580544
Arithmetic: 8159399936-8172650496=-13250560
Arithmetic: 8159399936-8174690304=-15290368
Arithmetic: 8159399936-8174174208=-14774272
Arithmetic: 8159399936-8180285440=-20885504
Arithmetic: 8159399936-8178036736=-18636800
Arithmetic: 8159399936-8189480960=-30081024
Arithmetic: 8159399936-8188452864=-29052928
Arithmetic: 8159399936-8192868352=-33468416
Arithmetic: 8159399936-8195878912=-36478976
Arithmetic: 8159399936-8200982528=-41582592
Arithmetic: 8159399936-8192176128=-32776192
Arithmetic: 8159399936-8207802368=-48402432
Arithmetic: 8159399936-8206319616=-46919680
Arithmetic: 8159399936-8214323200=-54923264
Arithmetic: 8159399936-8214110208=-54710272
Arithmetic: 8159399936-8226762752=-67362816
Arithmetic: 8159399936-8224411648=-65011712
Arithmetic: 8159399936-8238333952=-78934016
Arithmetic: 8159399936-8232910848=-73510912
Arithmetic: 8159399936-8245518336=-86118400
Arithmetic: 8159399936-8241876992=-82477056
Arithmetic: 8159399936-8247971840=-88571904
Arithmetic: 8159399936-8245596160=-86196224
Arithmetic: 8159399936-8225357824=-65957888
Arithmetic: 8159399936-8256729088=-97329152
Arithmetic: 8159399936-8269012992=-109613056
Arithmetic: 8159399936-8262897664=-103497728
Arithmetic: 8159399936-8267870208=-108470272
Arithmetic: 8159399936-8267149312=-107749376
Arithmetic: 8159399936-8272089088=-112689152
Arithmetic: 8159399936-8271847424=-112447488
Arithmetic: 8159399936-8273739776=-114339840
Arithmetic: 8159399936-8273690624=-114290688
Arithmetic: 8159399936-8288169984=-128770048
Arithmetic: 8159399936-8288092160=-128692224
Arithmetic: 8159399936-8293601280=-134201344
Arithmetic: 8159399936-8260710400=-101310464
Arithmetic: 8159399936-8227926016=-68526080
Arithmetic: 8159399936-8211337216=-51937280
Arithmetic: 8159399936-8185745408=-26345472
Arithmetic: 8159399936-7441920000=717479936
Arithmetic: 8158867456-8159399936=-532480
Arithmetic: 8158867456-7441920000=716947456
Arithmetic: 8158867456-8168980480=-10113024
Arithmetic: 8158867456-8172650496=-13783040
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS110 now (start snapshot) | 8159399936 | — |
| ASSETS109 start baseline | 8168980480 | -9580544 |
| ASSETS109 end baseline | 8172650496 | -13250560 |
| ASSETS108 start baseline | 8174690304 | -15290368 |
| ASSETS108 end baseline | 8174174208 | -14774272 |
| ASSETS107 start baseline | 8180285440 | -20885504 |
| ASSETS107 end baseline | 8178036736 | -18636800 |
| ASSETS106 start baseline | 8189480960 | -30081024 |
| ASSETS106 end baseline | 8188452864 | -29052928 |
| ASSETS105 start baseline | 8192868352 | -33468416 |
| ASSETS105 end baseline | 8195878912 | -36478976 |
| ASSETS104 start baseline | 8200982528 | -41582592 |
| ASSETS104 end baseline | 8192176128 | -32776192 |
| ASSETS103 start baseline | 8207802368 | -48402432 |
| ASSETS103 end baseline | 8206319616 | -46919680 |
| ASSETS102 start baseline | 8214323200 | -54923264 |
| ASSETS102 end baseline | 8214110208 | -54710272 |
| ASSETS101 start baseline | 8226762752 | -67362816 |
| ASSETS101 end baseline | 8224411648 | -65011712 |
| ASSETS100 start baseline | 8238333952 | -78934016 |
| ASSETS100 end baseline | 8232910848 | -73510912 |
| ASSETS99 start baseline | 8245518336 | -86118400 |
| ASSETS99 end baseline | 8241876992 | -82477056 |
| ASSETS98 start baseline | 8247971840 | -88571904 |
| ASSETS98 end baseline | 8245596160 | -86196224 |
| ASSETS97 start baseline | 8225357824 | -65957888 |
| ASSETS97 end baseline | 8256729088 | -97329152 |
| ASSETS96 start baseline | 8269012992 | -109613056 |
| ASSETS96 end baseline | 8262897664 | -103497728 |
| ASSETS95 start baseline | 8267870208 | -108470272 |
| ASSETS95 end baseline | 8267149312 | -107749376 |
| ASSETS94 start baseline | 8272089088 | -112689152 |
| ASSETS94 end baseline | 8271847424 | -112447488 |
| ASSETS93 start baseline | 8273739776 | -114339840 |
| ASSETS93 end baseline | 8273690624 | -114290688 |
| ASSETS92 start baseline | 8288169984 | -128770048 |
| ASSETS92 end baseline | 8288092160 | -128692224 |
| ASSETS91 start baseline | 8293601280 | -134201344 |
| ASSETS91 end baseline | 8260710400 | -101310464 |
| TMPIMAGE100 probe baseline | 8227926016 | -68526080 |
| TMPIMAGE102 probe baseline | 8211337216 | -51937280 |
| TMPIMAGE107 probe baseline | 8185745408 | -26345472 |
| Build gate | 7441920000 | +717479936 margin now |

Gate verdict: live free 8159399936 B ≥ 7441920000 B build gate — PASS,
margin +717479936 B. Vs ASSETS109 start 8168980480: -9580544 B
(margin +727060480 at its start); vs ASSETS109 end
8172650496: -13250560 B (margin +730730496 at its end); vs ASSETS108 start
8174690304: -15290368 B (margin +732770304 at its start); vs ASSETS108 end 8174174208: -14774272 B
(margin +732254208 at its end); vs ASSETS107 start
8180285440: -20885504 B (margin +738365440 at its start); vs ASSETS107 end 8180285440 note 8178036736: -18636800 B
(margin +736116736 at its end); vs ASSETS106 start
8189480960: -30081024 B (margin +747560960 at its start); vs ASSETS106 end 8188452864: -29052928 B
(margin +746532864 at its end).
Older margins carried: ASSETS83 end +910086144,
ASSETS84 end +898416640, ASSETS85 end +889061376,
ASSETS86 end +882741248, ASSETS87 end +874446848, ASSETS88 end +874188800,
ASSETS89 end +867733504, ASSETS90 end +860127232, ASSETS91 end +818790400,
ASSETS92 end +846172160, ASSETS93 end +831770624, ASSETS94 end +829927424,
ASSETS95 end +825229312, ASSETS96 end +820977664, ASSETS97 end +814809088,
ASSETS98 end +803676160, ASSETS99 end +799956992, ASSETS100 end +790990848,
ASSETS101 end +782491648, ASSETS102 end +772190208, ASSETS103 end +764399616,
ASSETS104 end +750256128, ASSETS105 end +753958912, ASSETS106 end +746532864,
ASSETS107 end +736116736, ASSETS108 end +732254208, ASSETS109 end +730730496.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8159399936 -> 8158867456 -532480 B, still PASS
margin +716947456 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS97 showed 8225357824->8256729088 rebound observed;
ASSETS105 showed 8192868352->8195878912 rebound —
single snapshots not growth evidence, use series.
Margin ~730MB declining series carried (ASSETS109 end +730730496);
this lane ~717MB start / ~716MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets110-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS109 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS109 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS109 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE111/STATUS95 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS109).

Live names at start snapshot (exact, `logs/phase-assets110-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS109/TMPIMAGE110. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets110-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS109 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE110,
now (2026-12-12T05:37+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE102/ASSETS109, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
at ASSETS104 start 14.991/16.495/14.995h remaining;
at ASSETS105 start 14.946/16.451/14.95h remaining;
at ASSETS106 start 14.918/16.422/14.922h remaining;
at TMPIMAGE107 probe 14.912/16.416/14.916h remaining;
at ASSETS107 start 14.894/16.399/14.898h remaining;
at ASSETS108 start 14.863/16.367/14.866h remaining;
at ASSETS109 start 14.843/16.347/14.847h remaining;
at this lane start 14.812/16.316/14.816h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE111 sibling (this lane — absent start, present end):
`TMPIMAGE111-AUDIT.md` ABSENT at start snapshot this lane
(snapshot-or-absent).
`TMPIMAGE111-AUDIT.md` PRESENT at end snapshot this lane
(19058 B, landed mid-lane between snapshots).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE102.
`TMPIMAGE110-AUDIT.md` PRESENT at start+end snapshots (19572 B).
`TMPIMAGE109-AUDIT.md` PRESENT at start+end snapshots (19353 B).

STATUS95 sibling (this lane — absent start+end):
`STATUS95-AUDIT.md` ABSENT at start snapshot this lane
(snapshot-or-absent).
`STATUS95-AUDIT.md` ABSENT at end snapshot this lane
(snapshot-or-absent).
`STATUS94-AUDIT.md` PRESENT at start+end snapshots (43510 B).
`STATUS93-AUDIT.md` PRESENT at start+end snapshots (46690 B).

`ASSETS109-AUDIT.md` PRESENT at start+end snapshots (20802 B, completed).
`ASSETS108-AUDIT.md` PRESENT at start+end snapshots (20277 B).
`ASSETS107-AUDIT.md` PRESENT at start+end snapshots (20482 B).
`ASSETS106-AUDIT.md` PRESENT at start+end snapshots (19514 B).
`PUSH189-AUDIT.md` ABSENT at start+end snapshots.
`PUSH188-AUDIT.md` ABSENT at start+end snapshots.
`PUSH187-AUDIT.md` ABSENT at start+end snapshots.
`PUSH186-AUDIT.md` PRESENT at start+end snapshots (4135 B).
`PUSH185-AUDIT.md` PRESENT at start+end snapshots (4280 B).
`PUSH184-AUDIT.md` PRESENT at start+end snapshots (4131 B).
`HEALTH119-AUDIT.md` PRESENT at start+end snapshots (15904 B).
`HEALTH118-AUDIT.md` PRESENT at start+end snapshots (16210 B).
`HEALTH117-AUDIT.md` PRESENT at start+end snapshots (15971 B).
`HEALTH116-AUDIT.md` PRESENT at start+end snapshots (16387 B).
`RELEASE90-AUDIT.md` PRESENT at start+end snapshots (27835 B).
`RELEASE89-AUDIT.md` PRESENT at start+end snapshots (28834 B).
`RELEASE88-AUDIT.md` PRESENT at start+end snapshots (26886 B).
`RELEASE87-AUDIT.md` PRESENT at start+end snapshots (28775 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD 6ba012e9 per ASSETS109/PUSH186 spawn —
  live HEAD at start+end snapshots moved to d89975f1 (PUSH186 record landed):
  d89975f1b3abdb7c7eabf63c33137f122be85991 is HEAD, parent
  6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 token 6ba012e9, grandparent fd10e1ea54a120cda0bdddc00d653707e3d911b4 token fd10e1ea.
  d89975f1 is the commit created by the PUSH186 lane record bundle
  (`PUSH186-AUDIT.md` PRESENT 4135 B; parent
  `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35`, subject
  `work: push185 record, status92, release86, health112, assets99, tmpimage87`);
  HEAD d89975f1 subject is `work: push186 record, status93, release87, health113, assets100, tmpimage88`.
- Recorded start snapshot (`logs/phase-assets110-snapshot.log`):
  HEAD_SHORT d89975f, token d89975f1, token d89975f, HEAD_FULL
  `d89975f1b3abdb7c7eabf63c33137f122be85991`,
  parent
  `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` (token 6ba012e9, short 6ba012e),
  grandparent
  `fd10e1ea54a120cda0bdddc00d653707e3d911b4` (token fd10e1ea, short fd10e1e),
  subject
  `work: push186 record, status93, release87, health113, assets100, tmpimage88`.
  Parent subject
  `work: push185 record, status92, release86, health112, assets99, tmpimage87`.
- Recorded end snapshot (`logs/phase-assets110-snapshot-end.log`):
  HEAD_SHORT d89975f, token d89975f1, token d89975f, HEAD_FULL
  `d89975f1b3abdb7c7eabf63c33137f122be85991`,
  parent
  `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` (token 6ba012e9),
  grandparent
  `fd10e1ea54a120cda0bdddc00d653707e3d911b4` (token fd10e1ea),
  subject
  `work: push186 record, status93, release87, health113, assets100, tmpimage88`.
  HEAD stable between start and end snapshots (d89975f1 -> d89975f1):
  `PUSH189-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH188-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH187-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH186-AUDIT.md` PRESENT at start+end snapshots.
- HEAD actual: d89975f1 at start snapshot and d89975f1 at end snapshot —
  start full d89975f1b3abdb7c7eabf63c33137f122be85991 verified above;
  end full d89975f1b3abdb7c7eabf63c33137f122be85991 verified above;
  briefed token 6ba012e9 is parent (PUSH186 audit PRESENT; its bundle commit d89975f1 is HEAD);
  tokens d89975f1b3abdb7c7eabf63c33137f122be85991, d89975f1, d89975f,
  6ba012e9a1378bd96f3a83325801fcd8ab7e1f35, 6ba012e9, 6ba012e,
  fd10e1ea54a120cda0bdddc00d653707e3d911b4, fd10e1ea, fd10e1e,
  f126b665e9719c4106ae0d35727b0cf772b92724, f126b665, f126b66,
  81a61ef697866bde912abf4cabe3df993bfe2d26, 81a61ef6, 81a61ef,
  c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2, c10d4bc4, c10d4bc,
  de3948362bd730439c2c831342b6714c22606d04, de394836, de39483 carried;
  `PUSH189-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH188-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH187-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH186-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE111-AUDIT.md` ABSENT at start snapshot;
  `TMPIMAGE111-AUDIT.md` PRESENT at end snapshot;
  `STATUS95-AUDIT.md` ABSENT at start+end snapshots;
  `ASSETS109-AUDIT.md` PRESENT at start+end snapshots.
- PUSH187 may land note: `PUSH187-AUDIT.md` ABSENT at start+end snapshots;
  PUSH187 record commit not yet HEAD (PUSH187 may land note, HEAD still d89975f1);
  PUSH186 audit PRESENT and its bundle commit is HEAD (HEAD
  d89975f1 is PUSH186 record substrate), so a PUSH187 bundle may
  advance HEAD beyond d89975f1 (PUSH187 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (d89975f1, 6ba012e9, fd10e1ea, f126b665, 81a61ef6, c10d4bc4, de394836 + full forms).
  PUSH189 may land note carried for continuity.
  PUSH188 may land note carried for continuity.
  PUSH186 may land note carried for continuity (superseded, landed as HEAD d89975f1).
  PUSH185 may land note carried for continuity (superseded, landed as HEAD 6ba012e9).
  PUSH184 may land note carried for continuity (superseded, landed as HEAD fd10e1e).

## Harness / seed / cleanup

`scripts/test-assets110.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8159399936`, ASSETS109 start
8168980480 delta -9580544 + arithmetic 8159399936-8168980480=-9580544,
ASSETS109 end 8172650496 delta -13250560 + arithmetic 8159399936-8172650496=-13250560,
gate 7441920000 + margin 717479936 + arithmetic
8159399936-7441920000=717479936 + PASS, end DF 8158867456 delta
-532480 + arithmetic 8158867456-8159399936=-532480 + end margin
716947456 + arithmetic 8158867456-7441920000=716947456,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, d89975f1b3abdb7c7eabf63c33137f122be85991 full
HEAD token + d89975f1 token + d89975f token +
6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 full parent/6ba012e9 token + 6ba012e9 token + 6ba012e token +
fd10e1ea54a120cda0bdddc00d653707e3d911b4 full grandparent token + fd10e1ea token + fd10e1e token +
81a61ef697866bde912abf4cabe3df993bfe2d26 full token + 81a61ef6 token + 81a61ef token +
c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 full token + c10d4bc4 token + c10d4bc token,
PUSH189 may land + PUSH188 may land + PUSH187 may land note + PUSH186 may land note + PUSH185 may land note + PUSH184 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE111-AUDIT.md` ABSENT token,
`TMPIMAGE111-AUDIT.md` PRESENT token,
`TMPIMAGE110-AUDIT.md` PRESENT token,
`STATUS95-AUDIT.md` ABSENT token,
`STATUS94-AUDIT.md` PRESENT token,
`ASSETS109-AUDIT.md` PRESENT token,
`PUSH189-AUDIT.md` ABSENT token,
`PUSH188-AUDIT.md` ABSENT token,
`PUSH187-AUDIT.md` ABSENT token,
`PUSH186-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 14.991/16.495/14.995 + 14.946/16.451/14.95 + 14.918/16.422/14.922 + 14.912/16.416/14.916 + 14.894/16.399/14.898 + 14.863/16.367/14.866 + 14.843/16.347/14.847 + 14.812/16.316/14.816,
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

- Normal: PASS rc0 (`logs/phase-assets110-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets110/seed-audit.md`, df
  token flipped `DF_FREE 8159399936`->`DF_FREE 8159399937`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets110-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets110-harness-postclean.log`), seed FAIL
  (`logs/phase-assets110-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets110-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets110.py`,
`logs/phase-assets110-*.log`.
