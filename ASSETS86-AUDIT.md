# ASSETS86 audit — disk + out/ assets snapshot #86 (report only)

Lane ASSETS86. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets86/` (removed at end, verified absent).
Logs: `logs/phase-assets86-*.log`. Harness: `scripts/test-assets86.py`.

Sources read: `ASSETS85-AUDIT.md` (DF 8333631488 start ->
8330981376 end, margin +891711488 start / +889061376 end,
HEAD 093a3aec PUSH169 briefed, 15 imgs, feeds 2+symlink, mu du 356787644,
reclaim trio present HOLD, TMPIMAGE81 PRESENT-at-ASSETS85,
STATUS76 PRESENT-at-ASSETS85),
`TMPIMAGE84-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged),
`STATUS77-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets86-snapshot.log`, rc0, scratch
`tmp/phase-assets86/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets86-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets86-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:54:27+02:00 start,
2026-12-12T04:54:31+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS85; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets86-snapshot.log`):
DF_FREE 8324988928

Arithmetic: 8324988928-8333631488=-8642560
Arithmetic: 8324988928-8330981376=-5992448
Arithmetic: 8324988928-8340934656=-15945728
Arithmetic: 8324988928-8340336640=-15347712
Arithmetic: 8324988928-8352276480=-27287552
Arithmetic: 8324988928-8352006144=-27017216
Arithmetic: 8324988928-8327221248=-2232320
Arithmetic: 8324988928-8334594048=-9605120
Arithmetic: 8324988928-8339529728=-14540800
Arithmetic: 8324988928-8348786688=-23797760
Arithmetic: 8324988928-8350412800=-25423872
Arithmetic: 8324988928-8331321344=-6332416
Arithmetic: 8324988928-8331038720=-6049792
Arithmetic: 8324988928-8340176896=-15187968
Arithmetic: 8324988928-8364343296=-39354368
Arithmetic: 8324988928-8369938432=-44949504
Arithmetic: 8324988928-7441920000=883068928
Arithmetic: 8324661248-8324988928=-327680
Arithmetic: 8324661248-7441920000=882741248
Arithmetic: 8324661248-8333631488=-8970240
Arithmetic: 8324661248-8330981376=-6320128
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS86 now (start snapshot) | 8324988928 | — |
| ASSETS85 start baseline | 8333631488 | -8642560 |
| ASSETS85 end baseline | 8330981376 | -5992448 |
| ASSETS84 start baseline | 8340934656 | -15945728 |
| ASSETS84 end baseline | 8340336640 | -15347712 |
| ASSETS83 start baseline | 8352276480 | -27287552 |
| ASSETS83 end baseline | 8352006144 | -27017216 |
| TMPIMAGE83 probe baseline | 8327221248 | -2232320 |
| TMPIMAGE82 probe baseline | 8334594048 | -9605120 |
| TMPIMAGE81 probe baseline | 8339529728 | -14540800 |
| TMPIMAGE80 probe baseline | 8348786688 | -23797760 |
| TMPIMAGE79 probe baseline | 8350412800 | -25423872 |
| STATUS77 start baseline | 8331321344 | -6332416 |
| STATUS77 end baseline | 8331038720 | -6049792 |
| STATUS76 start baseline | 8340176896 | -15187968 |
| STATUS74 live baseline | 8364343296 | -39354368 |
| STATUS73 live baseline | 8369938432 | -44949504 |
| Build gate | 7441920000 | +883068928 margin now |

Gate verdict: live free 8324988928 B ≥ 7441920000 B build gate — PASS,
margin +883068928 B. Vs ASSETS85 start 8333631488: -8642560 B
(margin +891711488 at its start); vs ASSETS85 end 8330981376:
-5992448 B (margin +889061376 at its end); vs ASSETS84 start
8340934656: -15945728 B (margin +899014656 at its start;
margin +898416640 at its end); vs ASSETS83 start 8352276480:
-27287552 B (margin +910356480 at its start); vs
TMPIMAGE83 probe 8327221248: -2232320 B (margin +885301248 at its
probe); vs TMPIMAGE82 probe 8334594048: -9605120 B
(margin +892674048 at its probe); vs TMPIMAGE81 probe 8339529728:
-14540800 B (margin +897609728 at its probe); vs STATUS77 start
8331321344: -6332416 B (margin +889401344 at its snapshot); vs
STATUS77 end 8331038720: -6049792 B (margin +889118720 at its end); vs
STATUS76 start 8340176896: -15187968 B (margin +898256896 at its snapshot); vs
STATUS74 live 8364343296: -39354368 B (margin +922423296 at its snapshot); vs
STATUS73 live 8369938432: -44949504 B (margin +928018432 at its snapshot);
older margins: ASSETS80 end +927338496 (start +927617024), ASSETS81 end +922292224 (start +922472448),
ASSETS82 end +917336064 (start +919154688), ASSETS83 end +910086144.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8324988928 -> 8324661248 -327680 B, still PASS
margin +882741248 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-85 margin series declining down to ~889MB band noted —
margin declining series noted, single snapshots not growth evidence.
Declining series margin ~889MB at ASSETS85 end,
now ~883MB at start, ~883MB at end — single snapshots not growth evidence.
Margin ~889MB declining series noted in brief; this lane ~883MB start / ~883MB end.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets86-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS85 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS85 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS85 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE84/STATUS77 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS85).

Live names at start snapshot (exact, `logs/phase-assets86-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS85/TMPIMAGE83. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets86-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS85 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE83,
now (2026-12-12T04:54+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE83/ASSETS85, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE81 probe 15.609/17.113/15.613h remaining;
at ASSETS84 start 15.614/17.118/15.617h remaining;
at ASSETS85 start 15.580/17.085/15.584h remaining;
at STATUS77 snapshot 15.57/17.07h remaining;
at this lane start 15.536/17.040/15.540h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE84 sibling (this lane — absent at start+end):
`TMPIMAGE84-AUDIT.md` ABSENT at start+end snapshots this lane
(snapshot-or-absent absent-now; TMPIMAGE83 PRESENT 19764 B below).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE83.
`TMPIMAGE83-AUDIT.md` PRESENT at start+end snapshots (19764 B).
`TMPIMAGE82-AUDIT.md` PRESENT at start+end snapshots (19737 B).
`TMPIMAGE81-AUDIT.md` PRESENT at start+end snapshots (18887 B).

STATUS77 sibling (this lane — present at start+end):
`STATUS77-AUDIT.md` PRESENT at start+end snapshots this lane
(46408 B, snapshot-or-absent present-now).
`STATUS76-AUDIT.md` PRESENT at start+end snapshots (43125 B).
`STATUS75-AUDIT.md` PRESENT at start+end snapshots (49778 B).
Tokens carried: DF live 8331321344 margin +889401344 at STATUS77 snapshot,
HEAD 093a3aec there (full 093a3aec29c966d0f660da13fcca2df228e27078 there);
DF live 8340176896 margin +898256896 at STATUS76 snapshot,
HEAD 093a3aec there (full 093a3aec29c966d0f660da13fcca2df228e27078 there);
DF live 8364343296 margin +922423296 at STATUS74 snapshot,
HEAD e2f0f378 there (full e2f0f378e48cb02227fdeff5a667e41b9a825358 there);
DF live 8369938432 margin +928018432 at STATUS73 snapshot,
HEAD 091054c9 there (full 091054c9523f6d7ae5a0162f50cc8c838f351d98 there).

`ASSETS85-AUDIT.md` PRESENT at start+end snapshots (19275 B).
`ASSETS84-AUDIT.md` PRESENT at start+end snapshots (18555 B).
`ASSETS83-AUDIT.md` PRESENT at start+end snapshots (17498 B).
`PUSH170-AUDIT.md` PRESENT at start+end snapshots (4088 B).
`PUSH169-AUDIT.md` PRESENT at start+end snapshots (3902 B).
`PUSH168-AUDIT.md` PRESENT at start+end snapshots (3938 B).
`PUSH167-AUDIT.md` PRESENT at start+end snapshots (3877 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD 093a3aec PUSH169 — superseded live:
  HEAD advanced to push169-record commit d6082534 at start+end snapshots
  (parent 093a3aec token 093a3aec from ASSETS85, grandparent be06d14c).
- Recorded start snapshot (`logs/phase-assets86-snapshot.log`):
  HEAD_SHORT d608253, token d6082534, token d608253, HEAD_FULL
  `d6082534691f6b80a3ef6f6f07087d28ff6b56cb`,
  parent
  `093a3aec29c966d0f660da13fcca2df228e27078` (token 093a3aec, short 093a3ae),
  grandparent
  `be06d14c86055b5476bb9d2747a003d036633f9b` (token be06d14c, short be06d14),
  great-grandparent
  `833de04f4028ba68b1c5e0a9177dd7489f63cb5b` (token 833de04f, short 833de04),
  subject
  `work: push169 record, status76, release67, health94, assets83, tmpimage71`.
  Parent subject
  `work: push168 record, status75, release66, health93, assets82, tmpimage70`.
- Recorded end snapshot (`logs/phase-assets86-snapshot-end.log`):
  HEAD_SHORT d608253, token d6082534, token d608253, HEAD_FULL
  `d6082534691f6b80a3ef6f6f07087d28ff6b56cb`,
  parent
  `093a3aec29c966d0f660da13fcca2df228e27078` (token 093a3aec),
  grandparent
  `be06d14c86055b5476bb9d2747a003d036633f9b` (token be06d14c),
  subject
  `work: push169 record, status76, release67, health94, assets83, tmpimage71`.
  HEAD stable between start and end snapshots (d6082534 -> d6082534):
  `PUSH170-AUDIT.md` PRESENT at both snapshots (4088 B, audit file
  present, record commit not yet HEAD at snapshots).
- HEAD actual: d608253 at start snapshot and d608253 at end snapshot —
  start full d6082534691f6b80a3ef6f6f07087d28ff6b56cb verified above;
  end full d6082534691f6b80a3ef6f6f07087d28ff6b56cb verified above;
  briefed token 093a3aec verified live as parent (no longer HEAD);
  tokens d6082534691f6b80a3ef6f6f07087d28ff6b56cb, d6082534, d608253,
  093a3aec29c966d0f660da13fcca2df228e27078, 093a3aec, 093a3ae,
  be06d14c86055b5476bb9d2747a003d036633f9b, be06d14c, be06d14,
  833de04f4028ba68b1c5e0a9177dd7489f63cb5b, 833de04f, 833de04,
  e2f0f378e48cb02227fdeff5a667e41b9a825358, e2f0f378, e2f0f37,
  091054c9523f6d7ae5a0162f50cc8c838f351d98, 091054c9, 091054c,
  36cbb9636f2256aaafe85f37249f2a323549e95e, 36cbb963, 36cbb96,
  9c3d5ffa410b84f2a90885fe2502bff4c666758b, 9c3d5ffa, 9c3d5ff,
  cc38b5bb577b829aeac3ee33512d49beff0aa393, cc38b5bb, cc38b5b carried;
  `PUSH170-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH169-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH168-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH167-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE84-AUDIT.md` ABSENT at start+end snapshots;
  `TMPIMAGE83-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS77-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS76-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS75-AUDIT.md` PRESENT at start+end snapshots.
- PUSH170 may land note: `PUSH170-AUDIT.md` PRESENT at start+end;
  PUSH170 record commit not yet HEAD (PUSH170 may land note);
  PUSH169 record commit is HEAD (d6082534, PUSH169 audit PRESENT);
  A further bundle may advance HEAD beyond d6082534 (PUSH170 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (d6082534, 093a3aec, be06d14c, 833de04f, e2f0f378, 091054c9, 36cbb963, 9c3d5ffa, cc38b5bb + full forms).
  PUSH170 may land note carried for continuity.
  PUSH169 may land note carried for continuity (superseded, landed as HEAD d6082534).
  PUSH168 may land note carried for continuity (superseded, landed).
  PUSH167 may land note carried for continuity.
  PUSH166 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets86.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8324988928`, ASSETS85 start
8333631488 delta -8642560 + arithmetic 8324988928-8333631488=-8642560,
ASSETS85 end 8330981376 delta -5992448 + arithmetic
8324988928-8330981376=-5992448,
gate 7441920000 + margin 883068928 + arithmetic
8324988928-7441920000=883068928 + PASS, end DF 8324661248 delta
-327680 + arithmetic 8324661248-8324988928=-327680 + end margin
882741248 + arithmetic 8324661248-7441920000=882741248,
TMPIMAGE83 probe 8327221248 delta -2232320 + margin 885301248 + arithmetic 8324988928-8327221248=-2232320,
TMPIMAGE82 probe 8334594048 delta -9605120 + margin 892674048 + arithmetic 8324988928-8334594048=-9605120,
TMPIMAGE81 probe 8339529728 delta -14540800 + margin 897609728 + arithmetic 8324988928-8339529728=-14540800,
TMPIMAGE80 probe 8348786688 delta -23797760 + margin 906866688 + arithmetic 8324988928-8348786688=-23797760,
TMPIMAGE79 probe 8350412800 delta -25423872 + margin 908492800 + arithmetic 8324988928-8350412800=-25423872,
STATUS77 start 8331321344 delta -6332416 + margin 889401344 + arithmetic 8324988928-8331321344=-6332416,
STATUS77 end 8331038720 delta -6049792 + margin 889118720 + arithmetic 8324988928-8331038720=-6049792,
STATUS76 start 8340176896 delta -15187968 + margin 898256896 + arithmetic 8324988928-8340176896=-15187968,
STATUS74 live 8364343296 delta -39354368 + margin 922423296 + arithmetic 8324988928-8364343296=-39354368,
STATUS73 live 8369938432 delta -44949504 + margin 928018432 + arithmetic 8324988928-8369938432=-44949504,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, d6082534691f6b80a3ef6f6f07087d28ff6b56cb full
HEAD token + d6082534 token + d608253 token +
093a3aec29c966d0f660da13fcca2df228e27078 full parent token + 093a3aec token + 093a3ae token +
be06d14c86055b5476bb9d2747a003d036633f9b full grandparent token + be06d14c token + be06d14 token +
833de04f4028ba68b1c5e0a9177dd7489f63cb5b full token + 833de04f token + 833de04 token +
e2f0f378e48cb02227fdeff5a667e41b9a825358 full token + e2f0f378 token + e2f0f37 token +
091054c9523f6d7ae5a0162f50cc8c838f351d98 full token + 091054c9 token + 091054c token +
36cbb9636f2256aaafe85f37249f2a323549e95e full token + 36cbb963 token + 36cbb96 token +
9c3d5ffa410b84f2a90885fe2502bff4c666758b full token + 9c3d5ffa token + 9c3d5ff token +
cc38b5bb577b829aeac3ee33512d49beff0aa393 full token + cc38b5bb token + cc38b5b token +
PUSH170 may land note + PUSH169 may land note + PUSH168 may land note + PUSH167 may land note + PUSH166 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE84-AUDIT.md` ABSENT token,
`TMPIMAGE83-AUDIT.md` PRESENT token,
`TMPIMAGE82-AUDIT.md` PRESENT token,
`TMPIMAGE81-AUDIT.md` PRESENT token,
`STATUS77-AUDIT.md` PRESENT token,
`STATUS76-AUDIT.md` PRESENT token,
`STATUS75-AUDIT.md` PRESENT token,
`ASSETS85-AUDIT.md` PRESENT token,
`ASSETS84-AUDIT.md` PRESENT token,
`PUSH170-AUDIT.md` PRESENT token,
`PUSH169-AUDIT.md` PRESENT token,
`PUSH168-AUDIT.md` PRESENT token,
`PUSH167-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.609/17.113/15.613 +
15.614/17.118/15.617 + 15.580/17.085/15.584 +
15.57/17.07 + 15.536/17.040/15.540,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE84/TMPIMAGE83/TMPIMAGE82/TMPIMAGE81/STATUS77/STATUS76/STATUS75/ASSETS85/ASSETS84/
PUSH170/PUSH169/PUSH168/PUSH167 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets86-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets86/seed-audit.md`, df
  token flipped `DF_FREE 8324988928`->`DF_FREE 8324988929`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets86-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets86-harness-postclean.log`), seed FAIL
  (`logs/phase-assets86-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets86-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets86.py`,
`logs/phase-assets86-*.log`.
