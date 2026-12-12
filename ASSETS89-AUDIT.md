# ASSETS89 audit — disk + out/ assets snapshot #89 (report only)

Lane ASSETS89. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets89/` (removed at end, verified absent).
Logs: `logs/phase-assets89-*.log`. Harness: `scripts/test-assets89.py`.

Sources read: `ASSETS88-AUDIT.md` (DF 8318758912 start ->
8316108800 end, margin +876838912 start / +874188800 end,
HEAD d6082534 PUSH170, 15 imgs, feeds 2+symlink, mu du 356787644,
reclaim trio present HOLD, TMPIMAGE85 ABSENT-at-ASSETS88,
STATUS78 PRESENT-at-ASSETS88),
`TMPIMAGE86-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged),
`STATUS79-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane).
`ASSETS87-AUDIT.md` completed — PRESENT at start+end snapshots
this lane (21319 B).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets89-snapshot.log`, rc0, scratch
`tmp/phase-assets89/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets89-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets89-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:57:24+02:00 start,
2026-12-12T04:57:33+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS88; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets89-snapshot.log`):
DF_FREE 8309833728

Arithmetic: 8309833728-8318758912=-8925184
Arithmetic: 8309833728-8316108800=-6275072
Arithmetic: 8309833728-8316583936=-6750208
Arithmetic: 8309833728-8316366848=-6533120
Arithmetic: 8309833728-8320053248=-10219520
Arithmetic: 8309833728-8324988928=-15155200
Arithmetic: 8309833728-8324661248=-14827520
Arithmetic: 8309833728-8333631488=-23797760
Arithmetic: 8309833728-8330981376=-21147648
Arithmetic: 8309833728-8340934656=-31100928
Arithmetic: 8309833728-8340336640=-30502912
Arithmetic: 8309833728-8352276480=-42442752
Arithmetic: 8309833728-8352006144=-42172416
Arithmetic: 8309833728-8326676480=-16842752
Arithmetic: 8309833728-8327221248=-17387520
Arithmetic: 8309833728-8334594048=-24760320
Arithmetic: 8309833728-8339529728=-29696000
Arithmetic: 8309833728-8348786688=-38952960
Arithmetic: 8309833728-8350412800=-40579072
Arithmetic: 8309833728-8331321344=-21487616
Arithmetic: 8309833728-8331038720=-21204992
Arithmetic: 8309833728-8340176896=-30343168
Arithmetic: 8309833728-8364343296=-54509568
Arithmetic: 8309833728-8369938432=-60104704
Arithmetic: 8309833728-7441920000=867913728
Arithmetic: 8309653504-8309833728=-180224
Arithmetic: 8309653504-7441920000=867733504
Arithmetic: 8309653504-8318758912=-9105408
Arithmetic: 8309653504-8316108800=-6455296
Arithmetic: 8309653504-8324988928=-15335424
Arithmetic: 8309653504-8324661248=-15007744
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS89 now (start snapshot) | 8309833728 | — |
| ASSETS88 start baseline | 8318758912 | -8925184 |
| ASSETS88 end baseline | 8316108800 | -6275072 |
| ASSETS87 start baseline | 8316583936 | -6750208 |
| ASSETS87 end baseline | 8316366848 | -6533120 |
| STATUS78 live baseline | 8320053248 | -10219520 |
| ASSETS86 start baseline | 8324988928 | -15155200 |
| ASSETS86 end baseline | 8324661248 | -14827520 |
| ASSETS85 start baseline | 8333631488 | -23797760 |
| ASSETS85 end baseline | 8330981376 | -21147648 |
| ASSETS84 start baseline | 8340934656 | -31100928 |
| ASSETS84 end baseline | 8340336640 | -30502912 |
| ASSETS83 start baseline | 8352276480 | -42442752 |
| ASSETS83 end baseline | 8352006144 | -42172416 |
| TMPIMAGE84 probe baseline | 8326676480 | -16842752 |
| TMPIMAGE83 probe baseline | 8327221248 | -17387520 |
| TMPIMAGE82 probe baseline | 8334594048 | -24760320 |
| TMPIMAGE81 probe baseline | 8339529728 | -29696000 |
| TMPIMAGE80 probe baseline | 8348786688 | -38952960 |
| TMPIMAGE79 probe baseline | 8350412800 | -40579072 |
| STATUS77 start baseline | 8331321344 | -21487616 |
| STATUS77 end baseline | 8331038720 | -21204992 |
| STATUS76 start baseline | 8340176896 | -30343168 |
| STATUS74 live baseline | 8364343296 | -54509568 |
| STATUS73 live baseline | 8369938432 | -60104704 |
| Build gate | 7441920000 | +867913728 margin now |

Gate verdict: live free 8309833728 B ≥ 7441920000 B build gate — PASS,
margin +867913728 B. Vs ASSETS88 start 8318758912: -8925184 B
(margin +876838912 at its start); vs ASSETS88 end 8316108800:
-6275072 B (margin +874188800 at its end); vs ASSETS87 start
8316583936: -6750208 B (margin +874663936 at its start); vs
STATUS78 live 8320053248: -10219520 B (margin +878133248 at its snapshot); vs ASSETS86 start
8324988928: -15155200 B (margin +883068928 at its start); vs ASSETS86 end
8324661248: -14827520 B (margin +882741248 at its end); vs ASSETS85 start
8333631488: -23797760 B (margin +891711488 at its start); vs
TMPIMAGE84 probe 8326676480: -16842752 B (margin +884756480 at its
probe); vs TMPIMAGE83 probe 8327221248: -17387520 B (margin +885301248 at its
probe); vs STATUS77 start 8331321344: -21487616 B (margin +889401344 at its snapshot); vs
STATUS76 start 8340176896: -30343168 B (margin +898256896 at its snapshot); vs
STATUS74 live 8364343296: -54509568 B (margin +922423296 at its snapshot); vs
STATUS73 live 8369938432: -60104704 B (margin +928018432 at its snapshot);
vs ASSETS83 start 8352276480: -42442752 B (margin +910356480 at its start); vs TMPIMAGE82 probe 8334594048: -24760320 B (margin +892674048 at its probe); vs TMPIMAGE81 probe 8339529728: -29696000 B (margin +897609728 at its probe); vs TMPIMAGE80 probe 8348786688: -38952960 B (margin +906866688 at its probe); vs TMPIMAGE79 probe 8350412800: -40579072 B (margin +908492800 at its probe); vs STATUS77 end 8331038720: -21204992 B (margin +889118720 at its end);
older margins: ASSETS80 end +927338496 (start +927617024), ASSETS81 end +922292224 (start +922472448),
ASSETS82 end +917336064 (start +919154688), ASSETS83 end +910086144,
ASSETS84 end +898416640, ASSETS85 end +889061376,
ASSETS86 end +882741248, ASSETS87 end +874446848, ASSETS88 end +874188800.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8309833728 -> 8309653504 -180224 B, still PASS
margin +867733504 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-88 margin series declining down to ~874MB band noted —
margin declining series noted, single snapshots not growth evidence.
Declining series margin ~874MB at ASSETS88 end,
now ~868MB at start, ~868MB at end — single snapshots not growth evidence.
Margin ~874MB declining series noted in brief; this lane ~868MB start / ~868MB end.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets89-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS88 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS88 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS88 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE86/STATUS79 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS88).

Live names at start snapshot (exact, `logs/phase-assets89-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS88/TMPIMAGE85. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets89-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS88 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE85,
now (2026-12-12T04:57+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE85/ASSETS88, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE81 probe 15.609/17.113/15.613h remaining;
at ASSETS85 start 15.580/17.085/15.584h remaining;
at ASSETS86 start 15.536/17.040/15.540h remaining;
at ASSETS84 start 15.614/17.118/15.617h remaining;
at STATUS77 snapshot 15.57/17.07h remaining;
at TMPIMAGE84 probe 15.570/17.070/15.570h remaining (drivers2 17.070h / pack10 15.570h carried);
at ASSETS88 start 15.506/17.010/15.510h remaining;
at this lane start 15.487/16.991/15.491h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE86 sibling (this lane — absent at start+end):
`TMPIMAGE86-AUDIT.md` ABSENT at start+end snapshots this lane
(snapshot-or-absent absent-now; TMPIMAGE85 PRESENT 20609 B below).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE85.
`TMPIMAGE85-AUDIT.md` PRESENT at start+end snapshots (20609 B).
`TMPIMAGE84-AUDIT.md` PRESENT at start+end snapshots (20120 B).
`TMPIMAGE83-AUDIT.md` PRESENT at start+end snapshots (19764 B).
`TMPIMAGE82-AUDIT.md` PRESENT at start+end snapshots (19737 B).
`TMPIMAGE81-AUDIT.md` PRESENT at start+end snapshots (18887 B).

STATUS79 sibling (this lane — absent at start+end):
`STATUS79-AUDIT.md` ABSENT at start+end snapshots this lane
(snapshot-or-absent absent-now; STATUS78 PRESENT 44977 B below).
`STATUS78-AUDIT.md` PRESENT at start+end snapshots (44977 B).
`STATUS77-AUDIT.md` PRESENT at start+end snapshots (46408 B).
`STATUS76-AUDIT.md` PRESENT at start+end snapshots (43125 B).
`STATUS75-AUDIT.md` PRESENT at start+end snapshots (49778 B).
Tokens carried: DF live 8320053248 margin +878133248 at STATUS78 snapshot,
HEAD d6082534 there (full d6082534691f6b80a3ef6f6f07087d28ff6b56cb there);
DF live 8331321344 margin +889401344 at STATUS77 snapshot,
HEAD 093a3aec there (full 093a3aec29c966d0f660da13fcca2df228e27078 there);
DF live 8340176896 margin +898256896 at STATUS76 snapshot,
HEAD 093a3aec there (full 093a3aec29c966d0f660da13fcca2df228e27078 there);
DF live 8364343296 margin +922423296 at STATUS74 snapshot,
HEAD e2f0f378 there (full e2f0f378e48cb02227fdeff5a667e41b9a825358 there);
DF live 8369938432 margin +928018432 at STATUS73 snapshot,
HEAD 091054c9 there (full 091054c9523f6d7ae5a0162f50cc8c838f351d98 there).

`ASSETS87-AUDIT.md` PRESENT at start+end snapshots (21319 B, completed).
`ASSETS88-AUDIT.md` PRESENT at start+end snapshots (21616 B).
`ASSETS86-AUDIT.md` PRESENT at start+end snapshots (19994 B).
`ASSETS85-AUDIT.md` PRESENT at start+end snapshots (19275 B).
`ASSETS84-AUDIT.md` PRESENT at start+end snapshots (18555 B).
`PUSH172-AUDIT.md` ABSENT at start+end snapshots.
`PUSH171-AUDIT.md` PRESENT at start+end snapshots (4423 B).
`PUSH170-AUDIT.md` PRESENT at start+end snapshots (4088 B).
`PUSH169-AUDIT.md` PRESENT at start+end snapshots (3902 B).
`PUSH168-AUDIT.md` PRESENT at start+end snapshots (3938 B).
`HEALTH98-AUDIT.md` PRESENT at start+end snapshots (16405 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD d4e3dd06 PUSH171 per HEALTH98 sighting —
  verified live: HEAD at push170-record commit d4e3dd06 at start+end
  snapshots (parent d6082534 token d6082534, grandparent 093a3aec).
- Recorded start snapshot (`logs/phase-assets89-snapshot.log`):
  HEAD_SHORT d4e3dd0, token d4e3dd06, token d4e3dd0, HEAD_FULL
  `d4e3dd061f59b11c9003feb315d0917d55b0ca76`,
  parent
  `d6082534691f6b80a3ef6f6f07087d28ff6b56cb` (token d6082534, short d608253),
  grandparent
  `093a3aec29c966d0f660da13fcca2df228e27078` (token 093a3aec, short 093a3ae),
  great-grandparent
  `be06d14c86055b5476bb9d2747a003d036633f9b` (token be06d14c, short be06d14),
  subject
  `work: push170 record, status77, release70, health97, assets84, tmpimage72`.
  Parent subject
  `work: push169 record, status76, release67, health94, assets83, tmpimage71`.
- Recorded end snapshot (`logs/phase-assets89-snapshot-end.log`):
  HEAD_SHORT d4e3dd0, token d4e3dd06, token d4e3dd0, HEAD_FULL
  `d4e3dd061f59b11c9003feb315d0917d55b0ca76`,
  parent
  `d6082534691f6b80a3ef6f6f07087d28ff6b56cb` (token d6082534),
  grandparent
  `093a3aec29c966d0f660da13fcca2df228e27078` (token 093a3aec),
  subject
  `work: push170 record, status77, release70, health97, assets84, tmpimage72`.
  HEAD stable between start and end snapshots (d4e3dd06 -> d4e3dd06):
  `PUSH171-AUDIT.md` PRESENT at both snapshots (4423 B, audit file
  present, record commit is HEAD at snapshots).
- HEAD actual: d4e3dd0 at start snapshot and d4e3dd0 at end snapshot —
  start full d4e3dd061f59b11c9003feb315d0917d55b0ca76 verified above;
  end full d4e3dd061f59b11c9003feb315d0917d55b0ca76 verified above;
  briefed token d4e3dd06 verified live as HEAD;
  tokens d4e3dd061f59b11c9003feb315d0917d55b0ca76, d4e3dd06, d4e3dd0,
  d6082534691f6b80a3ef6f6f07087d28ff6b56cb, d6082534, d608253,
  093a3aec29c966d0f660da13fcca2df228e27078, 093a3aec, 093a3ae,
  be06d14c86055b5476bb9d2747a003d036633f9b, be06d14c, be06d14,
  833de04f4028ba68b1c5e0a9177dd7489f63cb5b, 833de04f, 833de04,
  e2f0f378e48cb02227fdeff5a667e41b9a825358, e2f0f378, e2f0f37,
  091054c9523f6d7ae5a0162f50cc8c838f351d98, 091054c9, 091054c,
  36cbb9636f2256aaafe85f37249f2a323549e95e, 36cbb963, 36cbb96,
  9c3d5ffa410b84f2a90885fe2502bff4c666758b, 9c3d5ffa, 9c3d5ff,
  cc38b5bb577b829aeac3ee33512d49beff0aa393, cc38b5bb, cc38b5b carried;
  `PUSH172-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH171-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH170-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH169-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH168-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE86-AUDIT.md` ABSENT at start+end snapshots;
  `TMPIMAGE85-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS79-AUDIT.md` ABSENT at start+end snapshots;
  `STATUS78-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS77-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS76-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS75-AUDIT.md` PRESENT at start+end snapshots;
  `ASSETS87-AUDIT.md` PRESENT at start+end snapshots;
  `ASSETS88-AUDIT.md` PRESENT at start+end snapshots.
- PUSH172 may land note: `PUSH172-AUDIT.md` ABSENT at start+end;
  PUSH172 record commit not yet HEAD (PUSH172 may land note);
  PUSH171 record commit is HEAD (d4e3dd06, PUSH171 audit PRESENT);
  A further bundle may advance HEAD beyond d4e3dd06 (PUSH172 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (d4e3dd06, d6082534, 093a3aec, be06d14c, 833de04f, e2f0f378, 091054c9, 36cbb963, 9c3d5ffa, cc38b5bb + full forms).
  PUSH172 may land note carried for continuity.
  PUSH171 may land note carried for continuity (superseded, landed as HEAD d4e3dd06).
  PUSH170 may land note carried for continuity (superseded, landed).
  PUSH169 may land note carried for continuity (superseded, landed).
  PUSH168 may land note carried for continuity.
  PUSH167 may land note carried for continuity.
  PUSH166 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets89.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8309833728`, ASSETS88 start
8318758912 delta -8925184 + arithmetic 8309833728-8318758912=-8925184,
ASSETS88 end 8316108800 delta -6275072 + arithmetic 8309833728-8316108800=-6275072,
ASSETS87 start 8316583936 delta -6750208 + arithmetic 8309833728-8316583936=-6750208,
gate 7441920000 + margin 867913728 + arithmetic
8309833728-7441920000=867913728 + PASS, end DF 8309653504 delta
-180224 + arithmetic 8309653504-8309833728=-180224 + end margin
867733504 + arithmetic 8309653504-7441920000=867733504,
ASSETS86 start 8324988928 delta -15155200 + margin 883068928 + arithmetic 8309833728-8324988928=-15155200,
ASSETS86 end 8324661248 delta -14827520 + margin 882741248 + arithmetic 8309833728-8324661248=-14827520,
TMPIMAGE84 probe 8326676480 delta -16842752 + margin 884756480 + arithmetic 8309833728-8326676480=-16842752,
TMPIMAGE83 probe 8327221248 delta -17387520 + margin 885301248 + arithmetic 8309833728-8327221248=-17387520,
STATUS77 start 8331321344 delta -21487616 + margin 889401344 + arithmetic 8309833728-8331321344=-21487616,
STATUS74 live 8364343296 delta -54509568 + margin 922423296 + arithmetic 8309833728-8364343296=-54509568,
STATUS73 live 8369938432 delta -60104704 + margin 928018432 + arithmetic 8309833728-8369938432=-60104704,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, d4e3dd061f59b11c9003feb315d0917d55b0ca76 full
HEAD token + d4e3dd06 token + d4e3dd0 token +
d6082534691f6b80a3ef6f6f07087d28ff6b56cb full parent token + d6082534 token + d608253 token +
093a3aec29c966d0f660da13fcca2df228e27078 full grandparent token + 093a3aec token + 093a3ae token +
be06d14c86055b5476bb9d2747a003d036633f9b full token + be06d14c token + be06d14 token +
833de04f4028ba68b1c5e0a9177dd7489f63cb5b full token + 833de04f token + 833de04 token +
e2f0f378e48cb02227fdeff5a667e41b9a825358 full token + e2f0f378 token + e2f0f37 token +
091054c9523f6d7ae5a0162f50cc8c838f351d98 full token + 091054c9 token + 091054c token +
36cbb9636f2256aaafe85f37249f2a323549e95e full token + 36cbb963 token + 36cbb96 token +
9c3d5ffa410b84f2a90885fe2502bff4c666758b full token + 9c3d5ffa token + 9c3d5ff token +
cc38b5bb577b829aeac3ee33512d49beff0aa393 full token + cc38b5bb token + cc38b5b token +
PUSH172 may land note + PUSH171 may land note + PUSH170 may land note + PUSH169 may land note + PUSH168 may land note + PUSH167 may land note + PUSH166 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE86-AUDIT.md` ABSENT token,
`TMPIMAGE85-AUDIT.md` PRESENT token,
`TMPIMAGE84-AUDIT.md` PRESENT token,
`TMPIMAGE83-AUDIT.md` PRESENT token,
`TMPIMAGE82-AUDIT.md` PRESENT token,
`STATUS79-AUDIT.md` ABSENT token,
`STATUS78-AUDIT.md` PRESENT token,
`STATUS77-AUDIT.md` PRESENT token,
`STATUS76-AUDIT.md` PRESENT token,
`STATUS75-AUDIT.md` PRESENT token,
`ASSETS87-AUDIT.md` PRESENT token,
`ASSETS88-AUDIT.md` PRESENT token,
`ASSETS86-AUDIT.md` PRESENT token,
`PUSH172-AUDIT.md` ABSENT token,
`PUSH171-AUDIT.md` PRESENT token,
`PUSH170-AUDIT.md` PRESENT token,
`PUSH169-AUDIT.md` PRESENT token,
`PUSH168-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.609/17.113/15.613 +
15.580/17.085/15.584 + 15.536/17.040/15.540 +
15.57/17.07 + 15.506/17.010/15.510 +
15.487/16.991/15.491,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE86/TMPIMAGE85/TMPIMAGE84/TMPIMAGE83/TMPIMAGE82/STATUS79/STATUS78/STATUS77/STATUS76/STATUS75/ASSETS87/ASSETS88/ASSETS86/
PUSH172/PUSH171/PUSH170/PUSH169/PUSH168 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets89-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets89/seed-audit.md`, df
  token flipped `DF_FREE 8309833728`->`DF_FREE 8309833729`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets89-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets89-harness-postclean.log`), seed FAIL
  (`logs/phase-assets89-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets89-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets89.py`,
`logs/phase-assets89-*.log`.
