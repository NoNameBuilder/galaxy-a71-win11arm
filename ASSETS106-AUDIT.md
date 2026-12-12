# ASSETS106 audit — disk + out/ assets snapshot #106 (report only)

Lane ASSETS106. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets106/` (removed at end, verified absent).
Logs: `logs/phase-assets106-*.log`. Harness: `scripts/test-assets106.py`.

Sources read: `ASSETS105-AUDIT.md` (DF 8192868352 start ->
8195878912 end rebound, margin +750948352 start / +753958912 end,
HEAD f126b665 PUSH184-record-at-its-snapshots, 15 imgs,
feeds 2+symlink, mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE107-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end formal snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B carried
unchanged via TMPIMAGE102/ASSETS105),
`STATUS92-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end formal snapshots this lane; DF/HEAD tokens in that
file not applicable).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets106-snapshot.log`, rc0, scratch
`tmp/phase-assets106/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets106-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets106-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T05:31:32.557067+02:00 start,
2026-12-12T05:31:34.860069+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS105; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets106-snapshot.log`):
DF_FREE 8189480960

Arithmetic: 8189480960-8192868352=-3387392
Arithmetic: 8189480960-8195878912=-6397952
Arithmetic: 8189480960-8200982528=-11501568
Arithmetic: 8189480960-8192176128=-2695168
Arithmetic: 8189480960-8207802368=-18321408
Arithmetic: 8189480960-8206319616=-16838656
Arithmetic: 8189480960-8214323200=-24842240
Arithmetic: 8189480960-8214110208=-24629248
Arithmetic: 8189480960-8226762752=-37281792
Arithmetic: 8189480960-8224411648=-34930688
Arithmetic: 8189480960-8238333952=-48852992
Arithmetic: 8189480960-8232910848=-43429888
Arithmetic: 8189480960-8245518336=-56037376
Arithmetic: 8189480960-8241876992=-52396032
Arithmetic: 8189480960-8247971840=-58490880
Arithmetic: 8189480960-8245596160=-56115200
Arithmetic: 8189480960-8225357824=-35876864
Arithmetic: 8189480960-8256729088=-67248128
Arithmetic: 8189480960-8269012992=-79532032
Arithmetic: 8189480960-8262897664=-73416704
Arithmetic: 8189480960-8267870208=-78389248
Arithmetic: 8189480960-8267149312=-77668352
Arithmetic: 8189480960-8272089088=-82608128
Arithmetic: 8189480960-8271847424=-82366464
Arithmetic: 8189480960-8273739776=-84258816
Arithmetic: 8189480960-8273690624=-84209664
Arithmetic: 8189480960-8288169984=-98689024
Arithmetic: 8189480960-8288092160=-98611200
Arithmetic: 8189480960-8293601280=-104120320
Arithmetic: 8189480960-8260710400=-71229440
Arithmetic: 8189480960-8227926016=-38445056
Arithmetic: 8189480960-8211337216=-21856256
Arithmetic: 8189480960-7441920000=747560960
Arithmetic: 8188452864-8189480960=-1028096
Arithmetic: 8188452864-7441920000=746532864
Arithmetic: 8188452864-8192868352=-4415488
Arithmetic: 8188452864-8195878912=-7426048
Arithmetic: 8188452864-8200982528=-12529664
Arithmetic: 8188452864-8192176128=-3723264
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS106 now (start snapshot) | 8189480960 | — |
| ASSETS105 start baseline | 8192868352 | -3387392 |
| ASSETS105 end baseline | 8195878912 | -6397952 |
| ASSETS104 start baseline | 8200982528 | -11501568 |
| ASSETS104 end baseline | 8192176128 | -2695168 |
| ASSETS103 start baseline | 8207802368 | -18321408 |
| ASSETS103 end baseline | 8206319616 | -16838656 |
| ASSETS102 start baseline | 8214323200 | -24842240 |
| ASSETS102 end baseline | 8214110208 | -24629248 |
| ASSETS101 start baseline | 8226762752 | -37281792 |
| ASSETS101 end baseline | 8224411648 | -34930688 |
| ASSETS100 start baseline | 8238333952 | -48852992 |
| ASSETS100 end baseline | 8232910848 | -43429888 |
| ASSETS99 start baseline | 8245518336 | -56037376 |
| ASSETS99 end baseline | 8241876992 | -52396032 |
| ASSETS98 start baseline | 8247971840 | -58490880 |
| ASSETS98 end baseline | 8245596160 | -56115200 |
| ASSETS97 start baseline | 8225357824 | -35876864 |
| ASSETS97 end baseline | 8256729088 | -67248128 |
| ASSETS96 start baseline | 8269012992 | -79532032 |
| ASSETS96 end baseline | 8262897664 | -73416704 |
| ASSETS95 start baseline | 8267870208 | -78389248 |
| ASSETS95 end baseline | 8267149312 | -77668352 |
| ASSETS94 start baseline | 8272089088 | -82608128 |
| ASSETS94 end baseline | 8271847424 | -82366464 |
| ASSETS93 start baseline | 8273739776 | -84258816 |
| ASSETS93 end baseline | 8273690624 | -84209664 |
| ASSETS92 start baseline | 8288169984 | -98689024 |
| ASSETS92 end baseline | 8288092160 | -98611200 |
| ASSETS91 start baseline | 8293601280 | -104120320 |
| ASSETS91 end baseline | 8260710400 | -71229440 |
| TMPIMAGE100 probe baseline | 8227926016 | -38445056 |
| TMPIMAGE102 probe baseline | 8211337216 | -21856256 |
| Build gate | 7441920000 | +747560960 margin now |

Gate verdict: live free 8189480960 B ≥ 7441920000 B build gate — PASS,
margin +747560960 B. Vs ASSETS105 start 8192868352: -3387392 B
(margin +750948352 at its start); vs ASSETS105 end
8195878912: -6397952 B (margin +753958912 at its end); vs ASSETS104 start
8200982528: -11501568 B (margin +759062528 at its start); vs ASSETS103 end 8206319616: -16838656 B
(margin +764399616 at its end).
Older margins carried: ASSETS83 end +910086144,
ASSETS84 end +898416640, ASSETS85 end +889061376,
ASSETS86 end +882741248, ASSETS87 end +874446848, ASSETS88 end +874188800,
ASSETS89 end +867733504, ASSETS90 end +860127232, ASSETS91 end +818790400,
ASSETS92 end +846172160, ASSETS93 end +831770624, ASSETS94 end +829927424,
ASSETS95 end +825229312, ASSETS96 end +820977664, ASSETS97 end +814809088,
ASSETS98 end +803676160, ASSETS99 end +799956992, ASSETS100 end +790990848,
ASSETS101 end +782491648, ASSETS102 end +772190208, ASSETS103 end +764399616,
ASSETS104 end +750256128, ASSETS105 end +753958912.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8189480960 -> 8188452864 -1028096 B, still PASS
margin +746532864 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS97 showed 8225357824->8256729088 rebound observed;
ASSETS105 showed 8192868352->8195878912 rebound —
single snapshots not growth evidence, use series.
Margin ~753MB declining series carried (ASSETS105 end +753958912);
this lane ~748MB start / ~747MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets106-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS105 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS105 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS105 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE107/STATUS92 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS105).

Live names at start snapshot (exact, `logs/phase-assets106-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS105/TMPIMAGE106. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets106-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS105 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE106,
now (2026-12-12T05:31+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE102/ASSETS105, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
at ASSETS104 start 14.991/16.495/14.995h remaining;
at ASSETS105 start 14.946/16.451/14.95h remaining;
at this lane start 14.918/16.422/14.922h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE107 sibling (this lane — absent start+end):
`TMPIMAGE107-AUDIT.md` ABSENT at start snapshot this lane
(snapshot-or-absent).
`TMPIMAGE107-AUDIT.md` ABSENT at end snapshot this lane
(snapshot-or-absent).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE102.
`TMPIMAGE106-AUDIT.md` PRESENT at start+end snapshots (20309 B).
`TMPIMAGE105-AUDIT.md` PRESENT at start+end snapshots (20330 B).

STATUS92 sibling (this lane — absent start+end):
`STATUS92-AUDIT.md` ABSENT at start snapshot this lane
(snapshot-or-absent).
`STATUS92-AUDIT.md` ABSENT at end snapshot this lane
(snapshot-or-absent).
`STATUS91-AUDIT.md` PRESENT at start+end snapshots (41457 B).
`STATUS90-AUDIT.md` PRESENT at start+end snapshots (37748 B).

`ASSETS105-AUDIT.md` PRESENT at start+end snapshots (22711 B, completed).
`ASSETS104-AUDIT.md` PRESENT at start+end snapshots (21771 B).
`PUSH185-AUDIT.md` ABSENT at start+end snapshots.
`PUSH184-AUDIT.md` PRESENT at start+end snapshots (4131 B).
`PUSH183-AUDIT.md` PRESENT at start+end snapshots (4130 B).
`HEALTH114-AUDIT.md` PRESENT at start+end snapshots (16058 B).
`HEALTH113-AUDIT.md` PRESENT at start+end snapshots (15987 B).
`RELEASE87-AUDIT.md` PRESENT at start+end snapshots (28775 B).
`RELEASE86-AUDIT.md` PRESENT at start+end snapshots (29186 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD f126b665 per ASSETS105/PUSH184 spawn —
  live HEAD at start+end snapshots is fd10e1ea54a120cda0bdddc00d653707e3d911b4
  (parent f126b665e9719c4106ae0d35727b0cf772b92724 token f126b665, grandparent 81a61ef697866bde912abf4cabe3df993bfe2d26 token 81a61ef6).
  fd10e1ea is the commit created by the PUSH184 lane record
  (`PUSH184-AUDIT.md` PRESENT 4131 B; parent
  `f126b665e9719c4106ae0d35727b0cf772b92724`, subject
  `work: push184 record, status91, release85, health111, assets98, tmpimage86`);
  HEAD fd10e1ea subject is `work: push184 record, status91, release85, health111, assets98, tmpimage86`.
- Recorded start snapshot (`logs/phase-assets106-snapshot.log`):
  HEAD_SHORT fd10e1e, token fd10e1ea, token fd10e1e, HEAD_FULL
  `fd10e1ea54a120cda0bdddc00d653707e3d911b4`,
  parent
  `f126b665e9719c4106ae0d35727b0cf772b92724` (token f126b665, short f126b66),
  grandparent
  `81a61ef697866bde912abf4cabe3df993bfe2d26` (token 81a61ef6, short 81a61ef),
  subject
  `work: push184 record, status91, release85, health111, assets98, tmpimage86`.
  Parent subject
  `work: push183 record, status90, release84, health110, assets97, tmpimage85`.
- Recorded end snapshot (`logs/phase-assets106-snapshot-end.log`):
  HEAD_SHORT fd10e1e, token fd10e1ea, token fd10e1e, HEAD_FULL
  `fd10e1ea54a120cda0bdddc00d653707e3d911b4`,
  parent
  `f126b665e9719c4106ae0d35727b0cf772b92724` (token f126b665),
  grandparent
  `81a61ef697866bde912abf4cabe3df993bfe2d26` (token 81a61ef6),
  subject
  `work: push184 record, status91, release85, health111, assets98, tmpimage86`.
  HEAD stable between start and end snapshots (fd10e1ea -> fd10e1ea):
  `PUSH185-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH184-AUDIT.md` PRESENT at start+end snapshots.
- HEAD actual: fd10e1ea at start snapshot and fd10e1ea at end snapshot —
  start full fd10e1ea54a120cda0bdddc00d653707e3d911b4 verified above;
  end full fd10e1ea54a120cda0bdddc00d653707e3d911b4 verified above;
  briefed token f126b665 verified live as parent / ASSETS105 HEAD (PUSH184 audit PRESENT; its record commit fd10e1ea is now HEAD);
  tokens fd10e1ea54a120cda0bdddc00d653707e3d911b4, fd10e1ea, fd10e1e,
  f126b665e9719c4106ae0d35727b0cf772b92724, f126b665, f126b66,
  81a61ef697866bde912abf4cabe3df993bfe2d26, 81a61ef6, 81a61ef,
  c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2, c10d4bc4, c10d4bc,
  de3948362bd730439c2c831342b6714c22606d04, de394836, de39483,
  8f7c5182865b59b64c8642c014e6b6817e86bc23, 8f7c5182, 8f7c518,
  8f8701d67909d456afa73c868cc72b939420fab1, 8f8701d6, 8f8701d,
  edfd92234d65c254de5f243a84cb297ac6d8d1f9, edfd9223, edfd922 carried;
  `PUSH185-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH184-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE107-AUDIT.md` ABSENT at start snapshot;
  `TMPIMAGE107-AUDIT.md` ABSENT at end snapshot;
  `STATUS92-AUDIT.md` ABSENT at start+end snapshots;
  `ASSETS105-AUDIT.md` PRESENT at start+end snapshots.
- PUSH185 may land note: `PUSH185-AUDIT.md` ABSENT at start+end snapshots;
  PUSH185 record commit not yet HEAD (PUSH185 may land note, HEAD still fd10e1ea);
  PUSH184 audit PRESENT and its record commit is HEAD (HEAD
  fd10e1ea is PUSH184 record), so a PUSH185 bundle may
  advance HEAD beyond fd10e1ea (PUSH185 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (fd10e1ea, f126b665, 81a61ef6, c10d4bc4, de394836, 8f7c5182, 8f8701d6, edfd9223 + full forms).
  PUSH184 may land note carried for continuity (superseded, landed as HEAD fd10e1e).
  PUSH183 may land note carried for continuity (superseded, landed as HEAD f126b665).
  PUSH182 may land note carried for continuity (superseded, landed as HEAD 81a61ef).
  PUSH181 may land note carried for continuity (superseded, landed as HEAD c10d4bc).
  PUSH180 may land note carried for continuity (superseded, landed as HEAD de394836).

## Harness / seed / cleanup

`scripts/test-assets106.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8189480960`, ASSETS105 start
8192868352 delta -3387392 + arithmetic 8189480960-8192868352=-3387392,
ASSETS105 end 8195878912 delta -6397952 + arithmetic 8189480960-8195878912=-6397952,
gate 7441920000 + margin 747560960 + arithmetic
8189480960-7441920000=747560960 + PASS, end DF 8188452864 delta
-1028096 + arithmetic 8188452864-8189480960=-1028096 + end margin
746532864 + arithmetic 8188452864-7441920000=746532864,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, fd10e1ea54a120cda0bdddc00d653707e3d911b4 full
HEAD token + fd10e1ea token + fd10e1e token +
f126b665e9719c4106ae0d35727b0cf772b92724 full parent/f126b665 token + f126b665 token + f126b66 token +
81a61ef697866bde912abf4cabe3df993bfe2d26 full grandparent token + 81a61ef6 token + 81a61ef token +
c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 full token + c10d4bc4 token + c10d4bc token +
de3948362bd730439c2c831342b6714c22606d04 full token + de394836 token + de39483 token,
PUSH185 may land note + PUSH184 may land note + PUSH183 may land note + PUSH182 may land note + PUSH181 may land note + PUSH180 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE107-AUDIT.md` ABSENT token,
`TMPIMAGE106-AUDIT.md` PRESENT token,
`STATUS92-AUDIT.md` ABSENT token,
`STATUS91-AUDIT.md` PRESENT token,
`ASSETS105-AUDIT.md` PRESENT token,
`PUSH185-AUDIT.md` ABSENT token,
`PUSH184-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 14.991/16.495/14.995 + 14.946/16.451/14.95 + 14.918/16.422/14.922,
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

- Normal: PASS rc0 (`logs/phase-assets106-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets106/seed-audit.md`, df
  token flipped `DF_FREE 8189480960`->`DF_FREE 8189480961`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets106-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets106-harness-postclean.log`), seed FAIL
  (`logs/phase-assets106-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets106-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets106.py`,
`logs/phase-assets106-*.log`.
