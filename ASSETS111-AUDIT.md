# ASSETS111 audit — disk + out/ assets snapshot #111 (report only)

Lane ASSETS111. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets111/` (removed at end, verified absent).
Logs: `logs/phase-assets111-*.log`. Harness: `scripts/test-assets111.py`.

Sources read: `ASSETS110-AUDIT.md` (DF 8159399936 start ->
8158867456 end, margin +717479936 start / +716947456 end,
HEAD d89975f1 PUSH187-record-at-its-snapshots, 15 imgs,
feeds 2+symlink, mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE112-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B carried
unchanged via TMPIMAGE102/ASSETS110),
`STATUS95-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane; DF/HEAD tokens in that
file not applicable).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets111-snapshot.log`, rc0, scratch
`tmp/phase-assets111/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets111-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets111-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T05:40:46.673384+02:00 start,
2026-12-12T05:40:49.503711+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS110; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets111-snapshot.log`):
DF_FREE 8157057024

Arithmetic: 8157057024-8159399936=-2342912
Arithmetic: 8157057024-8158867456=-1810432
Arithmetic: 8157057024-8168980480=-11923456
Arithmetic: 8157057024-8172650496=-15593472
Arithmetic: 8157057024-8174690304=-17633280
Arithmetic: 8157057024-8174174208=-17117184
Arithmetic: 8157057024-8180285440=-23228416
Arithmetic: 8157057024-8178036736=-20979712
Arithmetic: 8157057024-8189480960=-32423936
Arithmetic: 8157057024-8188452864=-31395840
Arithmetic: 8157057024-8192868352=-35811328
Arithmetic: 8157057024-8195878912=-38821888
Arithmetic: 8157057024-8200982528=-43925504
Arithmetic: 8157057024-8192176128=-35119104
Arithmetic: 8157057024-8207802368=-50745344
Arithmetic: 8157057024-8206319616=-49262592
Arithmetic: 8157057024-8214323200=-57266176
Arithmetic: 8157057024-8214110208=-57053184
Arithmetic: 8157057024-8226762752=-69705728
Arithmetic: 8157057024-8224411648=-67354624
Arithmetic: 8157057024-8238333952=-81276928
Arithmetic: 8157057024-8232910848=-75853824
Arithmetic: 8157057024-8245518336=-88461312
Arithmetic: 8157057024-8241876992=-84819968
Arithmetic: 8157057024-8247971840=-90914816
Arithmetic: 8157057024-8245596160=-88539136
Arithmetic: 8157057024-8225357824=-68300800
Arithmetic: 8157057024-8256729088=-99672064
Arithmetic: 8157057024-8269012992=-111955968
Arithmetic: 8157057024-8262897664=-105840640
Arithmetic: 8157057024-8267870208=-110813184
Arithmetic: 8157057024-8267149312=-110092288
Arithmetic: 8157057024-8272089088=-115032064
Arithmetic: 8157057024-8271847424=-114790400
Arithmetic: 8157057024-8273739776=-116682752
Arithmetic: 8157057024-8273690624=-116633600
Arithmetic: 8157057024-8288169984=-131112960
Arithmetic: 8157057024-8288092160=-131035136
Arithmetic: 8157057024-8293601280=-136544256
Arithmetic: 8157057024-8260710400=-103653376
Arithmetic: 8157057024-8227926016=-70868992
Arithmetic: 8157057024-8211337216=-54280192
Arithmetic: 8157057024-8185745408=-28688384
Arithmetic: 8157057024-7441920000=715137024
Arithmetic: 8156082176-8157057024=-974848
Arithmetic: 8156082176-7441920000=714162176
Arithmetic: 8156082176-8159399936=-3317760
Arithmetic: 8156082176-8158867456=-2785280
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS111 now (start snapshot) | 8157057024 | — |
| ASSETS110 start baseline | 8159399936 | -2342912 |
| ASSETS110 end baseline | 8158867456 | -1810432 |
| ASSETS109 start baseline | 8168980480 | -11923456 |
| ASSETS109 end baseline | 8172650496 | -15593472 |
| ASSETS108 start baseline | 8174690304 | -17633280 |
| ASSETS108 end baseline | 8174174208 | -17117184 |
| ASSETS107 start baseline | 8180285440 | -23228416 |
| ASSETS107 end baseline | 8178036736 | -20979712 |
| ASSETS106 start baseline | 8189480960 | -32423936 |
| ASSETS106 end baseline | 8188452864 | -31395840 |
| ASSETS105 start baseline | 8192868352 | -35811328 |
| ASSETS105 end baseline | 8195878912 | -38821888 |
| ASSETS104 start baseline | 8200982528 | -43925504 |
| ASSETS104 end baseline | 8192176128 | -35119104 |
| ASSETS103 start baseline | 8207802368 | -50745344 |
| ASSETS103 end baseline | 8206319616 | -49262592 |
| ASSETS102 start baseline | 8214323200 | -57266176 |
| ASSETS102 end baseline | 8214110208 | -57053184 |
| ASSETS101 start baseline | 8226762752 | -69705728 |
| ASSETS101 end baseline | 8224411648 | -67354624 |
| ASSETS100 start baseline | 8238333952 | -81276928 |
| ASSETS100 end baseline | 8232910848 | -75853824 |
| ASSETS99 start baseline | 8245518336 | -88461312 |
| ASSETS99 end baseline | 8241876992 | -84819968 |
| ASSETS98 start baseline | 8247971840 | -90914816 |
| ASSETS98 end baseline | 8245596160 | -88539136 |
| ASSETS97 start baseline | 8225357824 | -68300800 |
| ASSETS97 end baseline | 8256729088 | -99672064 |
| ASSETS96 start baseline | 8269012992 | -111955968 |
| ASSETS96 end baseline | 8262897664 | -105840640 |
| ASSETS95 start baseline | 8267870208 | -110813184 |
| ASSETS95 end baseline | 8267149312 | -110092288 |
| ASSETS94 start baseline | 8272089088 | -115032064 |
| ASSETS94 end baseline | 8271847424 | -114790400 |
| ASSETS93 start baseline | 8273739776 | -116682752 |
| ASSETS93 end baseline | 8273690624 | -116633600 |
| ASSETS92 start baseline | 8288169984 | -131112960 |
| ASSETS92 end baseline | 8288092160 | -131035136 |
| ASSETS91 start baseline | 8293601280 | -136544256 |
| ASSETS91 end baseline | 8260710400 | -103653376 |
| TMPIMAGE100 probe baseline | 8227926016 | -70868992 |
| TMPIMAGE102 probe baseline | 8211337216 | -54280192 |
| TMPIMAGE107 probe baseline | 8185745408 | -28688384 |
| Build gate | 7441920000 | +715137024 margin now |

Gate verdict: live free 8157057024 B ≥ 7441920000 B build gate — PASS,
margin +715137024 B. Vs ASSETS110 start 8159399936: -2342912 B
(margin +717479936 at its start); vs ASSETS110 end
8158867456: -1810432 B (margin +716947456 at its end); vs ASSETS109 start
8168980480: -11923456 B (margin +727060480 at its start); vs ASSETS109 end 8172650496: -15593472 B
(margin +730730496 at its end); vs ASSETS108 start
8174690304: -17633280 B (margin +732770304 at its start); vs ASSETS108 end 8174174208: -17117184 B
(margin +732254208 at its end); vs ASSETS107 start
8180285440: -23228416 B (margin +738365440 at its start); vs ASSETS107 end 8178036736: -20979712 B
(margin +736116736 at its end); vs ASSETS106 start
8189480960: -32423936 B (margin +747560960 at its start); vs ASSETS106 end 8188452864: -31395840 B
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
ASSETS107 end +736116736, ASSETS108 end +732254208, ASSETS109 end +730730496,
ASSETS110 end +716947456.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8157057024 -> 8156082176 -974848 B, still PASS
margin +714162176 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS97 showed 8225357824->8256729088 rebound observed;
ASSETS105 showed 8192868352->8195878912 rebound —
single snapshots not growth evidence, use series.
Margin ~716MB declining series carried (ASSETS110 end +716947456);
this lane ~715MB start / ~714MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets111-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS110 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS110 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS110 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE112/STATUS95 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS110).

Live names at start snapshot (exact, `logs/phase-assets111-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS110/TMPIMAGE111. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets111-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS110 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE111,
now (2026-12-12T05:40+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE102/ASSETS110, not re-measured this lane).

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
at ASSETS110 start 14.812/16.316/14.816h remaining;
at this lane start 14.764/16.268/14.768h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE112 sibling (this lane — present start+end):
`TMPIMAGE112-AUDIT.md` PRESENT at start snapshot this lane
(snapshot-or-absent, 19555 B).
`TMPIMAGE112-AUDIT.md` PRESENT at end snapshot this lane
(19555 B).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE102.
`TMPIMAGE111-AUDIT.md` PRESENT at start+end snapshots (19058 B).
`TMPIMAGE110-AUDIT.md` PRESENT at start+end snapshots (19572 B).

STATUS95 sibling (this lane — present start+end):
`STATUS95-AUDIT.md` PRESENT at start snapshot this lane
(snapshot-or-absent, 44567 B).
`STATUS95-AUDIT.md` PRESENT at end snapshot this lane
(44567 B).
`STATUS94-AUDIT.md` PRESENT at start+end snapshots (43510 B).
`STATUS93-AUDIT.md` PRESENT at start+end snapshots (46690 B).

`ASSETS110-AUDIT.md` PRESENT at start+end snapshots (21894 B, completed).
`ASSETS109-AUDIT.md` PRESENT at start+end snapshots (20802 B).
`ASSETS108-AUDIT.md` PRESENT at start+end snapshots (20277 B).
`ASSETS107-AUDIT.md` PRESENT at start+end snapshots (20482 B).
`PUSH190-AUDIT.md` ABSENT at start+end snapshots.
`PUSH189-AUDIT.md` ABSENT at start+end snapshots.
`PUSH188-AUDIT.md` PRESENT at start+end snapshots (4179 B).
`PUSH187-AUDIT.md` PRESENT at start+end snapshots (4179 B).
`PUSH186-AUDIT.md` PRESENT at start+end snapshots (4135 B).
`PUSH185-AUDIT.md` PRESENT at start+end snapshots (4280 B).
`PUSH184-AUDIT.md` PRESENT at start+end snapshots (4131 B).
`HEALTH121-AUDIT.md` PRESENT at start+end snapshots (16072 B).
`HEALTH120-AUDIT.md` PRESENT at start+end snapshots (15443 B).
`HEALTH119-AUDIT.md` PRESENT at start+end snapshots (15904 B).
`HEALTH118-AUDIT.md` PRESENT at start+end snapshots (16210 B).
`HEALTH117-AUDIT.md` PRESENT at start+end snapshots (15971 B).
`HEALTH116-AUDIT.md` PRESENT at start+end snapshots (16387 B).
`RELEASE92-AUDIT.md` PRESENT at start+end snapshots (27897 B).
`RELEASE91-AUDIT.md` PRESENT at start+end snapshots (27941 B).
`RELEASE90-AUDIT.md` PRESENT at start+end snapshots (27835 B).
`RELEASE89-AUDIT.md` PRESENT at start+end snapshots (28834 B).
`RELEASE88-AUDIT.md` PRESENT at start+end snapshots (26886 B).
`RELEASE87-AUDIT.md` PRESENT at start+end snapshots (28775 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD d89975f1 per ASSETS110/PUSH187 spawn —
  live HEAD at start+end snapshots moved to bab4323c (PUSH187 record landed):
  bab4323c622dc8e8413d3308c8aab2bbf9b2e344 is HEAD, parent
  d89975f1b3abdb7c7eabf63c33137f122be85991 token d89975f1, grandparent
  6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 token 6ba012e9.
  bab4323c is the commit created by the PUSH187 lane record bundle
  (`PUSH187-AUDIT.md` PRESENT 4179 B; parent
  `d89975f1b3abdb7c7eabf63c33137f122be85991`, subject
  `work: push186 record, status93, release87, health113, assets100, tmpimage88`);
  HEAD bab4323c subject is `work: push187 record, status94, release88, health114, assets101, tmpimage89`.
- Recorded start snapshot (`logs/phase-assets111-snapshot.log`):
  HEAD_SHORT bab4323, token bab4323c, token bab4323, HEAD_FULL
  `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`,
  parent
  `d89975f1b3abdb7c7eabf63c33137f122be85991` (token d89975f1, short d89975f),
  grandparent
  `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` (token 6ba012e9, short 6ba012e),
  subject
  `work: push187 record, status94, release88, health114, assets101, tmpimage89`.
  Parent subject
  `work: push186 record, status93, release87, health113, assets100, tmpimage88`.
- Recorded end snapshot (`logs/phase-assets111-snapshot-end.log`):
  HEAD_SHORT bab4323, token bab4323c, token bab4323, HEAD_FULL
  `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`,
  parent
  `d89975f1b3abdb7c7eabf63c33137f122be85991` (token d89975f1),
  grandparent
  `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` (token 6ba012e9),
  subject
  `work: push187 record, status94, release88, health114, assets101, tmpimage89`.
  HEAD stable between start and end snapshots (bab4323c -> bab4323c):
  `PUSH190-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH189-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH188-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH187-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH186-AUDIT.md` PRESENT at start+end snapshots.
- HEAD actual: bab4323c at start snapshot and bab4323c at end snapshot —
  start full bab4323c622dc8e8413d3308c8aab2bbf9b2e344 verified above;
  end full bab4323c622dc8e8413d3308c8aab2bbf9b2e344 verified above;
  briefed token d89975f1 is parent (PUSH187 audit PRESENT; its bundle commit bab4323c is HEAD);
  tokens bab4323c622dc8e8413d3308c8aab2bbf9b2e344, bab4323c, bab4323,
  d89975f1b3abdb7c7eabf63c33137f122be85991, d89975f1, d89975f,
  6ba012e9a1378bd96f3a83325801fcd8ab7e1f35, 6ba012e9, 6ba012e,
  fd10e1ea54a120cda0bdddc00d653707e3d911b4, fd10e1ea, fd10e1e,
  f126b665e9719c4106ae0d35727b0cf772b92724, f126b665, f126b66,
  81a61ef697866bde912abf4cabe3df993bfe2d26, 81a61ef6, 81a61ef,
  c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2, c10d4bc4, c10d4bc,
  de3948362bd730439c2c831342b6714c22606d04, de394836, de39483 carried;
  `PUSH190-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH189-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH188-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH187-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE112-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS95-AUDIT.md` PRESENT at start+end snapshots;
  `ASSETS110-AUDIT.md` PRESENT at start+end snapshots.
- PUSH188 may land note: `PUSH188-AUDIT.md` PRESENT at start+end snapshots;
  PUSH188 record commit not yet HEAD (PUSH188 may land note, HEAD still bab4323c);
  PUSH187 audit PRESENT and its bundle commit is HEAD (HEAD
  bab4323c is PUSH187 record substrate), so a PUSH188 bundle may
  advance HEAD beyond bab4323c (PUSH188 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (bab4323c, d89975f1, 6ba012e9, fd10e1ea, f126b665, 81a61ef6, c10d4bc4, de394836 + full forms).
  PUSH190 may land note carried for continuity.
  PUSH189 may land note carried for continuity.
  PUSH188 may land note carried for continuity.
  PUSH187 may land note carried for continuity (superseded, landed as HEAD bab4323c).
  PUSH186 may land note carried for continuity (superseded, landed as HEAD d89975f1).
  PUSH185 may land note carried for continuity (superseded, landed as HEAD 6ba012e9).
  PUSH184 may land note carried for continuity (superseded, landed as HEAD fd10e1e).

## Harness / seed / cleanup

`scripts/test-assets111.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8157057024`, ASSETS110 start
8159399936 delta -2342912 + arithmetic 8157057024-8159399936=-2342912,
ASSETS110 end 8158867456 delta -1810432 + arithmetic 8157057024-8158867456=-1810432,
gate 7441920000 + margin 715137024 + arithmetic
8157057024-7441920000=715137024 + PASS, end DF 8156082176 delta
-974848 + arithmetic 8156082176-8157057024=-974848 + end margin
714162176 + arithmetic 8156082176-7441920000=714162176,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, bab4323c622dc8e8413d3308c8aab2bbf9b2e344 full
HEAD token + bab4323c token + bab4323 token +
d89975f1b3abdb7c7eabf63c33137f122be85991 full parent/d89975f1 token + d89975f1 token + d89975f token +
6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 full grandparent token + 6ba012e9 token + 6ba012e token +
fd10e1ea54a120cda0bdddc00d653707e3d911b4 full token + fd10e1ea token + fd10e1e token +
81a61ef697866bde912abf4cabe3df993bfe2d26 full token + 81a61ef6 token + 81a61ef token +
c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 full token + c10d4bc4 token + c10d4bc token,
PUSH190 may land + PUSH189 may land + PUSH188 may land + PUSH187 may land note + PUSH186 may land note + PUSH185 may land note + PUSH184 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE112-AUDIT.md` PRESENT token,
`TMPIMAGE111-AUDIT.md` PRESENT token,
`TMPIMAGE110-AUDIT.md` PRESENT token,
`STATUS95-AUDIT.md` PRESENT token,
`STATUS94-AUDIT.md` PRESENT token,
`ASSETS110-AUDIT.md` PRESENT token,
`PUSH190-AUDIT.md` ABSENT token,
`PUSH189-AUDIT.md` ABSENT token,
`PUSH188-AUDIT.md` PRESENT token,
`PUSH187-AUDIT.md` PRESENT token,
`PUSH186-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 14.991/16.495/14.995 + 14.946/16.451/14.95 + 14.918/16.422/14.922 + 14.912/16.416/14.916 + 14.894/16.399/14.898 + 14.863/16.367/14.866 + 14.843/16.347/14.847 + 14.812/16.316/14.816 + 14.764/16.268/14.768,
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

- Normal: PASS rc0 (`logs/phase-assets111-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets111/seed-audit.md`, df
  token flipped `DF_FREE 8157057024`->`DF_FREE 8157057025`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets111-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets111-harness-postclean.log`), seed FAIL
  (`logs/phase-assets111-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets111-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets111.py`,
`logs/phase-assets111-*.log`.
