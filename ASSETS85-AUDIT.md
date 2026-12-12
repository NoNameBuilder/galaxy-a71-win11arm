# ASSETS85 audit — disk + out/ assets snapshot #85 (report only)

Lane ASSETS85. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets85/` (removed at end, verified absent).
Logs: `logs/phase-assets85-*.log`. Harness: `scripts/test-assets85.py`.

Sources read: `ASSETS84-AUDIT.md` (DF 8340934656 start ->
8340336640 end, margin +899014656 start / +898416640 end,
HEAD 093a3aec PUSH169 briefed, 15 imgs, feeds 2+symlink, mu du 356787644,
reclaim trio present HOLD, TMPIMAGE80 PRESENT-at-ASSETS84,
STATUS76 ABSENT-at-ASSETS84),
`TMPIMAGE81-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged),
`STATUS76-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets85-snapshot.log`, rc0, scratch
`tmp/phase-assets85/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets85-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets85-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:51:47+02:00 start,
2026-12-12T04:51:54+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS84; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets85-snapshot.log`):
DF_FREE 8333631488

Arithmetic: 8333631488-8340934656=-7303168
Arithmetic: 8333631488-8340336640=-6705152
Arithmetic: 8333631488-8352276480=-18644992
Arithmetic: 8333631488-8352006144=-18374656
Arithmetic: 8333631488-8361074688=-27443200
Arithmetic: 8333631488-8359256064=-25624576
Arithmetic: 8333631488-8364392448=-30760960
Arithmetic: 8333631488-8364212224=-30580736
Arithmetic: 8333631488-8369537024=-35905536
Arithmetic: 8333631488-8369258496=-35627008
Arithmetic: 8333631488-8339529728=-5898240
Arithmetic: 8333631488-8348786688=-15155200
Arithmetic: 8333631488-8350412800=-16781312
Arithmetic: 8333631488-8362643456=-29011968
Arithmetic: 8333631488-8373923840=-40292352
Arithmetic: 8333631488-8364343296=-30711808
Arithmetic: 8333631488-8369938432=-36306944
Arithmetic: 8333631488-8340176896=-6545408
Arithmetic: 8333631488-7441920000=891711488
Arithmetic: 8330981376-8333631488=-2650112
Arithmetic: 8330981376-7441920000=889061376
Arithmetic: 8330981376-8340934656=-9953280
Arithmetic: 8330981376-8340336640=-9355264
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS85 now (start snapshot) | 8333631488 | — |
| ASSETS84 start baseline | 8340934656 | -7303168 |
| ASSETS84 end baseline | 8340336640 | -6705152 |
| ASSETS83 start baseline | 8352276480 | -18644992 |
| ASSETS83 end baseline | 8352006144 | -18374656 |
| ASSETS82 start baseline | 8361074688 | -27443200 |
| ASSETS82 end baseline | 8359256064 | -25624576 |
| ASSETS81 start baseline | 8364392448 | -30760960 |
| ASSETS81 end baseline | 8364212224 | -30580736 |
| ASSETS80 start baseline | 8369537024 | -35905536 |
| ASSETS80 end baseline | 8369258496 | -35627008 |
| TMPIMAGE81 probe baseline | 8339529728 | -5898240 |
| TMPIMAGE80 probe baseline | 8348786688 | -15155200 |
| TMPIMAGE79 probe baseline | 8350412800 | -16781312 |
| TMPIMAGE77 probe baseline | 8362643456 | -29011968 |
| TMPIMAGE76 probe baseline | 8373923840 | -40292352 |
| STATUS76 start baseline | 8340176896 | -6545408 |
| STATUS74 live baseline | 8364343296 | -30711808 |
| STATUS73 live baseline | 8369938432 | -36306944 |
| Build gate | 7441920000 | +891711488 margin now |

Gate verdict: live free 8333631488 B ≥ 7441920000 B build gate — PASS,
margin +891711488 B. Vs ASSETS84 start 8340934656: -7303168 B
(margin +899014656 at its start); vs ASSETS84 end 8340336640:
-6705152 B (margin +898416640 at its end); vs ASSETS83 start
8352276480: -18644992 B (margin +910356480 at its start); vs
TMPIMAGE81 probe 8339529728: -5898240 B (margin +897609728 at its
probe); vs TMPIMAGE80 probe 8348786688: -15155200 B
(margin +906866688 at its probe); vs TMPIMAGE79 probe 8350412800:
-16781312 B (margin +908492800 at its probe); vs STATUS76 start
8340176896: -6545408 B (margin +898256896 at its snapshot); vs
STATUS74 live 8364343296: -30711808 B (margin +922423296 at its snapshot); vs
STATUS73 live 8369938432: -36306944 B (margin +928018432 at its snapshot);
older margins: ASSETS80 end +927338496 (start +927617024), ASSETS81 end +922292224 (start +922472448),
ASSETS82 end +917336064 (start +919154688), ASSETS83 end +910086144.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8333631488 -> 8330981376 -2650112 B, still PASS
margin +889061376 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-84 margin series declining down to ~899MB band noted —
margin declining series noted, single snapshots not growth evidence.
Declining series margin ~898MB at ASSETS84 end,
now ~892MB at start, ~889MB at end — single snapshots not growth evidence.
Margin ~898MB declining series noted in brief; this lane ~892MB start / ~889MB end.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets85-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS84 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS84 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS84 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE81/STATUS76 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS84).

Live names at start snapshot (exact, `logs/phase-assets85-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS84/TMPIMAGE81. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets85-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS84 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE81,
now (2026-12-12T04:51+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE81/ASSETS84, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE81 probe 15.609/17.113/15.613h remaining;
at TMPIMAGE80 probe 15.646/17.150/15.650h remaining;
at ASSETS84 start 15.614/17.118/15.617h remaining;
at ASSETS83 start 15.660/17.164/15.664h remaining;
at this lane start 15.580/17.085/15.584h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE81 sibling (this lane — present at start+end):
`TMPIMAGE81-AUDIT.md` PRESENT at start+end snapshots this lane
(18887 B, snapshot-or-absent present-now).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE81.
`TMPIMAGE80-AUDIT.md` PRESENT at start+end snapshots (18303 B).
`TMPIMAGE79-AUDIT.md` PRESENT at start+end snapshots (19193 B).

STATUS76 sibling (this lane — present at start+end):
`STATUS76-AUDIT.md` PRESENT at start+end snapshots this lane
(43125 B, snapshot-or-absent present-now; was ABSENT at ASSETS84).
`STATUS75-AUDIT.md` PRESENT at start+end snapshots (49778 B).
`STATUS74-AUDIT.md` PRESENT at start+end snapshots (51181 B).
Tokens carried: DF live 8340176896 margin +898256896 at STATUS76 snapshot,
HEAD 093a3aec there (full 093a3aec29c966d0f660da13fcca2df228e27078 there);
DF live 8364343296 margin +922423296 at STATUS74 snapshot,
HEAD e2f0f378 there (full e2f0f378e48cb02227fdeff5a667e41b9a825358 there);
DF live 8369938432 margin +928018432 at STATUS73 snapshot,
HEAD 091054c9 there (full 091054c9523f6d7ae5a0162f50cc8c838f351d98 there).

`ASSETS84-AUDIT.md` PRESENT at start+end snapshots (18555 B).
`ASSETS83-AUDIT.md` PRESENT at start+end snapshots (17498 B).
`ASSETS82-AUDIT.md` PRESENT at start+end snapshots (16996 B).
`PUSH170-AUDIT.md` ABSENT at start+end snapshots.
`PUSH169-AUDIT.md` PRESENT at start+end snapshots (3902 B).
`PUSH168-AUDIT.md` PRESENT at start+end snapshots (3938 B).
`PUSH167-AUDIT.md` PRESENT at start+end snapshots (3877 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD 093a3aec PUSH169 — verified live:
  HEAD still at push168-record commit 093a3aec at start+end snapshots
  (parent be06d14c token be06d14c, grandparent 833de04f).
- Recorded start snapshot (`logs/phase-assets85-snapshot.log`):
  HEAD_SHORT 093a3ae, token 093a3aec, token 093a3ae, HEAD_FULL
  `093a3aec29c966d0f660da13fcca2df228e27078`,
  parent
  `be06d14c86055b5476bb9d2747a003d036633f9b` (token be06d14c, short be06d14),
  grandparent
  `833de04f4028ba68b1c5e0a9177dd7489f63cb5b` (token 833de04f, short 833de04),
  great-grandparent
  `e2f0f378e48cb02227fdeff5a667e41b9a825358` (token e2f0f378, short e2f0f37),
  subject
  `work: push168 record, status75, release66, health93, assets82, tmpimage70`.
  Parent subject
  `work: push167 record, status74, release65, health92, assets81, tmpimage69`.
- Recorded end snapshot (`logs/phase-assets85-snapshot-end.log`):
  HEAD_SHORT 093a3ae, token 093a3aec, token 093a3ae, HEAD_FULL
  `093a3aec29c966d0f660da13fcca2df228e27078`,
  parent
  `be06d14c86055b5476bb9d2747a003d036633f9b` (token be06d14c),
  grandparent
  `833de04f4028ba68b1c5e0a9177dd7489f63cb5b` (token 833de04f),
  subject
  `work: push168 record, status75, release66, health93, assets82, tmpimage70`.
  HEAD stable between start and end snapshots (093a3aec -> 093a3aec):
  `PUSH169-AUDIT.md` PRESENT at both snapshots (3902 B, audit file
  present, record commit not yet HEAD at snapshots).
- HEAD actual: 093a3ae at start snapshot and 093a3ae at end snapshot —
  start full 093a3aec29c966d0f660da13fcca2df228e27078 verified above;
  end full 093a3aec29c966d0f660da13fcca2df228e27078 verified above;
  briefed token 093a3aec verified live as HEAD;
  tokens 093a3aec29c966d0f660da13fcca2df228e27078, 093a3aec, 093a3ae,
  be06d14c86055b5476bb9d2747a003d036633f9b, be06d14c, be06d14,
  833de04f4028ba68b1c5e0a9177dd7489f63cb5b, 833de04f, 833de04,
  e2f0f378e48cb02227fdeff5a667e41b9a825358, e2f0f378, e2f0f37,
  091054c9523f6d7ae5a0162f50cc8c838f351d98, 091054c9, 091054c,
  36cbb9636f2256aaafe85f37249f2a323549e95e, 36cbb963, 36cbb96,
  9c3d5ffa410b84f2a90885fe2502bff4c666758b, 9c3d5ffa, 9c3d5ff,
  cc38b5bb577b829aeac3ee33512d49beff0aa393, cc38b5bb, cc38b5b carried;
  `PUSH170-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH169-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH168-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH167-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE81-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE80-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS76-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS75-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS74-AUDIT.md` PRESENT at start+end snapshots.
- PUSH170 may land note: `PUSH170-AUDIT.md` ABSENT at start+end;
  PUSH170 record commit not yet HEAD (PUSH170 may land note);
  PUSH169 record commit not yet HEAD either (PUSH169 audit PRESENT,
  HEAD still push168-record 093a3aec) — PUSH169 may land note;
  A further bundle may advance HEAD beyond 093a3aec (PUSH170 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (093a3aec, be06d14c, 833de04f, e2f0f378, 091054c9, 36cbb963, 9c3d5ffa, cc38b5bb + full forms).
  PUSH169 may land note carried for continuity.
  PUSH168 may land note carried for continuity (superseded, landed).
  PUSH167 may land note carried for continuity.
  PUSH166 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets85.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8333631488`, ASSETS84 start
8340934656 delta -7303168 + arithmetic 8333631488-8340934656=-7303168,
ASSETS84 end 8340336640 delta -6705152 + arithmetic
8333631488-8340336640=-6705152,
gate 7441920000 + margin 891711488 + arithmetic
8333631488-7441920000=891711488 + PASS, end DF 8330981376 delta
-2650112 + arithmetic 8330981376-8333631488=-2650112 + end margin
889061376 + arithmetic 8330981376-7441920000=889061376,
TMPIMAGE81 probe 8339529728 delta -5898240 + margin 897609728 + arithmetic 8333631488-8339529728=-5898240,
TMPIMAGE80 probe 8348786688 delta -15155200 + margin 906866688 + arithmetic 8333631488-8348786688=-15155200,
TMPIMAGE79 probe 8350412800 delta -16781312 + margin 908492800 + arithmetic 8333631488-8350412800=-16781312,
TMPIMAGE77 probe 8362643456 delta -29011968 + margin 920723456 + arithmetic 8333631488-8362643456=-29011968,
TMPIMAGE76 probe 8373923840 delta -40292352 + margin 932003840 + arithmetic 8333631488-8373923840=-40292352,
STATUS76 start 8340176896 delta -6545408 + margin 898256896 + arithmetic 8333631488-8340176896=-6545408,
STATUS74 live 8364343296 delta -30711808 + margin 922423296 + arithmetic 8333631488-8364343296=-30711808,
STATUS73 live 8369938432 delta -36306944 + margin 928018432 + arithmetic 8333631488-8369938432=-36306944,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 093a3aec29c966d0f660da13fcca2df228e27078 full
HEAD token + 093a3aec token + 093a3ae token +
be06d14c86055b5476bb9d2747a003d036633f9b full parent token + be06d14c token + be06d14 token +
833de04f4028ba68b1c5e0a9177dd7489f63cb5b full grandparent token + 833de04f token + 833de04 token +
e2f0f378e48cb02227fdeff5a667e41b9a825358 full token + e2f0f378 token + e2f0f37 token +
091054c9523f6d7ae5a0162f50cc8c838f351d98 full token + 091054c9 token + 091054c token +
36cbb9636f2256aaafe85f37249f2a323549e95e full token + 36cbb963 token + 36cbb96 token +
9c3d5ffa410b84f2a90885fe2502bff4c666758b full token + 9c3d5ffa token + 9c3d5ff token +
cc38b5bb577b829aeac3ee33512d49beff0aa393 full token + cc38b5bb token + cc38b5b token +
PUSH170 may land note + PUSH169 may land note + PUSH168 may land note + PUSH167 may land note + PUSH166 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE81-AUDIT.md` PRESENT token,
`TMPIMAGE80-AUDIT.md` PRESENT token,
`TMPIMAGE79-AUDIT.md` PRESENT token,
`STATUS76-AUDIT.md` PRESENT token,
`STATUS75-AUDIT.md` PRESENT token,
`STATUS74-AUDIT.md` PRESENT token,
`ASSETS84-AUDIT.md` PRESENT token,
`ASSETS83-AUDIT.md` PRESENT token,
`PUSH170-AUDIT.md` ABSENT token,
`PUSH169-AUDIT.md` PRESENT token,
`PUSH168-AUDIT.md` PRESENT token,
`PUSH167-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.609/17.113/15.613 +
15.646/17.150/15.650 + 15.614/17.118/15.617 +
15.660/17.164/15.664 + 15.580/17.085/15.584,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE81/TMPIMAGE80/TMPIMAGE79/STATUS76/STATUS75/STATUS74/ASSETS84/ASSETS83/
PUSH170/PUSH169/PUSH168/PUSH167 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets85-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets85/seed-audit.md`, df
  token flipped `DF_FREE 8333631488`->`DF_FREE 8333631489`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets85-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets85-harness-postclean.log`), seed FAIL
  (`logs/phase-assets85-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets85-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets85.py`,
`logs/phase-assets85-*.log`.
