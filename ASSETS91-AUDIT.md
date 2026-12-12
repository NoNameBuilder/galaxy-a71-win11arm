# ASSETS91 audit — disk + out/ assets snapshot #91 (report only)

Lane ASSETS91. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets91/` (removed at end, verified absent).
Logs: `logs/phase-assets91-*.log`. Harness: `scripts/test-assets91.py`.

Sources read: `ASSETS90-AUDIT.md` (DF 8302419968 start ->
8302047232 end, margin +860499968 start / +860127232 end,
HEAD d658c63b PUSH172, 15 imgs, feeds 2+symlink, mu du 356787644,
reclaim trio present HOLD),
`TMPIMAGE88-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged via TMPIMAGE87/ASSETS90),
`STATUS80-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets91-snapshot.log`, rc0, scratch
`tmp/phase-assets91/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets91-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets91-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T05:00:58+02:00 start,
2026-12-12T05:01:04+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS90; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets91-snapshot.log`):
DF_FREE 8293601280

Arithmetic: 8293601280-8302419968=-8818688
Arithmetic: 8293601280-8302047232=-8445952
Arithmetic: 8293601280-8309833728=-16232448
Arithmetic: 8293601280-8309653504=-16052224
Arithmetic: 8293601280-8318758912=-25157632
Arithmetic: 8293601280-8316108800=-22507520
Arithmetic: 8293601280-8303616000=-10014720
Arithmetic: 8293601280-8302718976=-9117696
Arithmetic: 8293601280-8316026880=-22425600
Arithmetic: 8293601280-8302305280=-8704000
Arithmetic: 8293601280-8309407744=-15806464
Arithmetic: 8293601280-8324988928=-31387648
Arithmetic: 8293601280-7441920000=851681280
Arithmetic: 8260710400-8293601280=-32890880
Arithmetic: 8260710400-7441920000=818790400
Arithmetic: 8260710400-8302419968=-41709568
Arithmetic: 8260710400-8302047232=-41336832
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS91 now (start snapshot) | 8293601280 | — |
| ASSETS90 start baseline | 8302419968 | -8818688 |
| ASSETS90 end baseline | 8302047232 | -8445952 |
| ASSETS89 start baseline | 8309833728 | -16232448 |
| ASSETS89 end baseline | 8309653504 | -16052224 |
| ASSETS88 start baseline | 8318758912 | -25157632 |
| ASSETS88 end baseline | 8316108800 | -22507520 |
| STATUS80 live baseline | 8303616000 | -10014720 |
| STATUS80 end baseline | 8302718976 | -9117696 |
| STATUS79 live baseline | 8316026880 | -22425600 |
| TMPIMAGE87 probe baseline | 8302305280 | -8704000 |
| TMPIMAGE86 probe baseline | 8309407744 | -15806464 |
| ASSETS86 start baseline | 8324988928 | -31387648 |
| Build gate | 7441920000 | +851681280 margin now |

Gate verdict: live free 8293601280 B ≥ 7441920000 B build gate — PASS,
margin +851681280 B. Vs ASSETS90 start 8302419968: -8818688 B
(margin +860499968 at its start); vs ASSETS90 end 8302047232:
-8445952 B (margin +860127232 at its end); vs ASSETS89 start
8309833728: -16232448 B (margin +867913728 at its start); vs
STATUS80 live 8303616000: -10014720 B (margin +861696000 at its snapshot);
vs STATUS80 end 8302718976: -9117696 B (margin +860798976 at its end);
vs TMPIMAGE87 probe 8302305280: -8704000 B (margin +860385280 at its probe);
vs TMPIMAGE86 probe 8309407744 margin +867487744;
vs ASSETS88 start 8318758912 margin +876838912; vs ASSETS86 start 8324988928 margin +883068928;
older margins: ASSETS83 end +910086144,
ASSETS84 end +898416640, ASSETS85 end +889061376,
ASSETS86 end +882741248, ASSETS87 end +874446848, ASSETS88 end +874188800,
ASSETS89 end +867733504, ASSETS90 end +860127232.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8293601280 -> 8260710400 -32890880 B, still PASS
margin +818790400 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-90 margin series declining down to ~860MB band noted —
margin declining series noted, single snapshots not growth evidence.
Declining series margin ~860MB at ASSETS90 end,
now ~852MB at start, ~819MB at end — single snapshots not growth evidence.
Margin ~860MB declining series noted in brief; this lane ~852MB start / ~819MB end.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets91-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS90 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS90 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS90 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE88/STATUS80 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS90).

Live names at start snapshot (exact, `logs/phase-assets91-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS90/TMPIMAGE87. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets91-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS90 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE87,
now (2026-12-12T05:00+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE87/ASSETS90, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE87 probe 15.463/16.967/15.467h remaining;
at ASSETS90 start 15.463/16.967/15.467h remaining;
at this lane start 15.427/16.932/15.431h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE88 sibling (this lane — absent at start+end):
`TMPIMAGE88-AUDIT.md` ABSENT at start+end snapshots this lane
(in-flight or not yet landed; snapshot-or-absent).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE87.
`TMPIMAGE87-AUDIT.md` PRESENT at start+end snapshots (19204 B).
`TMPIMAGE86-AUDIT.md` PRESENT at start+end snapshots (20348 B).
`TMPIMAGE85-AUDIT.md` PRESENT at start+end snapshots (20609 B).
`TMPIMAGE84-AUDIT.md` PRESENT at start+end snapshots (20120 B).

STATUS80 sibling (this lane — present at start+end):
`STATUS80-AUDIT.md` PRESENT at start+end snapshots this lane
(42870 B; completed since ASSETS90 where HEAD d658c63 was live and STATUS80 in-flight).
`STATUS79-AUDIT.md` PRESENT at start+end snapshots (47997 B).
`STATUS78-AUDIT.md` PRESENT at start+end snapshots (44977 B).
`STATUS77-AUDIT.md` PRESENT at start+end snapshots (46408 B).
`STATUS76-AUDIT.md` PRESENT at start+end snapshots (43125 B).
Tokens carried: DF live 8303616000 margin +861696000 at STATUS80 snapshot,
DF end 8302718976 margin +860798976 at STATUS80 end,
HEAD 43107844 there (full 43107844183c2db253e5dc80dbba13461bbedc7f there);
DF live 8316026880 margin +874106880 at STATUS79 snapshot,
HEAD d4e3dd06 there (full d4e3dd061f59b11c9003feb315d0917d55b0ca76 there).

`ASSETS90-AUDIT.md` PRESENT at start+end snapshots (16980 B, completed).
`ASSETS89-AUDIT.md` PRESENT at start+end snapshots (22993 B).
`ASSETS88-AUDIT.md` PRESENT at start+end snapshots (21616 B).
`ASSETS87-AUDIT.md` PRESENT at start+end snapshots (21319 B).
`ASSETS86-AUDIT.md` PRESENT at start+end snapshots (19994 B).
`PUSH174-AUDIT.md` ABSENT at start+end snapshots.
`PUSH173-AUDIT.md` PRESENT at start+end snapshots (3667 B).
`PUSH172-AUDIT.md` PRESENT at start+end snapshots (3845 B).
`PUSH171-AUDIT.md` PRESENT at start+end snapshots (4423 B).
`PUSH170-AUDIT.md` PRESENT at start+end snapshots (4088 B).
`HEALTH100-AUDIT.md` PRESENT at start+end snapshots (16532 B).
`HEALTH99-AUDIT.md` PRESENT at start+end snapshots (16171 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD d658c63b PUSH172 per ASSETS90 —
  verified live: HEAD at push172-record commit 43107844 at start+end
  snapshots (parent d658c63b token d658c63b, grandparent d4e3dd06).
  PUSH173 landed since ASSETS90 (HEAD moved d658c63b -> 43107844).
- Recorded start snapshot (`logs/phase-assets91-snapshot.log`):
  HEAD_SHORT 4310784, token 43107844, token 4310784, HEAD_FULL
  `43107844183c2db253e5dc80dbba13461bbedc7f`,
  parent
  `d658c63bb6397e1021b272e12fea61d62c19354b` (token d658c63b, short d658c63),
  grandparent
  `d4e3dd061f59b11c9003feb315d0917d55b0ca76` (token d4e3dd06, short d4e3dd0),
  great-grandparent
  `d6082534691f6b80a3ef6f6f07087d28ff6b56cb` (token d6082534, short d608253),
  subject
  `work: push172 record, status79, release72, health99, assets86, tmpimage74`.
  Parent subject
  `work: push171 record, status78, release71, health98, assets85, tmpimage73`.
- Recorded end snapshot (`logs/phase-assets91-snapshot-end.log`):
  HEAD_SHORT 4310784, token 43107844, token 4310784, HEAD_FULL
  `43107844183c2db253e5dc80dbba13461bbedc7f`,
  parent
  `d658c63bb6397e1021b272e12fea61d62c19354b` (token d658c63b),
  grandparent
  `d4e3dd061f59b11c9003feb315d0917d55b0ca76` (token d4e3dd06),
  subject
  `work: push172 record, status79, release72, health99, assets86, tmpimage74`.
  HEAD stable between start and end snapshots (43107844 -> 43107844):
  `PUSH173-AUDIT.md` PRESENT at both snapshots (3667 B, audit file
  present, record commit is HEAD at snapshots).
- HEAD actual: 4310784 at start snapshot and 4310784 at end snapshot —
  start full 43107844183c2db253e5dc80dbba13461bbedc7f verified above;
  end full 43107844183c2db253e5dc80dbba13461bbedc7f verified above;
  briefed token 43107844 verified live as HEAD (PUSH173 HEAD at ASSETS91);
  tokens 43107844183c2db253e5dc80dbba13461bbedc7f, 43107844, 4310784,
  d658c63bb6397e1021b272e12fea61d62c19354b, d658c63b, d658c63,
  d4e3dd061f59b11c9003feb315d0917d55b0ca76, d4e3dd06, d4e3dd0,
  d6082534691f6b80a3ef6f6f07087d28ff6b56cb, d6082534, d608253,
  093a3aec29c966d0f660da13fcca2df228e27078, 093a3aec, 093a3ae,
  be06d14c86055b5476bb9d2747a003d036633f9b, be06d14c, be06d14,
  833de04f4028ba68b1c5e0a9177dd7489f63cb5b, 833de04f, 833de04,
  e2f0f378e48cb02227fdeff5a667e41b9a825358, e2f0f378, e2f0f37,
  091054c9523f6d7ae5a0162f50cc8c838f351d98, 091054c9, 091054c carried;
  `PUSH174-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH173-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH172-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE88-AUDIT.md` ABSENT at start+end snapshots;
  `STATUS80-AUDIT.md` PRESENT at start+end snapshots;
  `ASSETS90-AUDIT.md` PRESENT at start+end snapshots.
- PUSH174 may land note: `PUSH174-AUDIT.md` ABSENT at start+end;
  PUSH174 record commit not yet HEAD (PUSH174 may land note);
  PUSH173 record commit is HEAD (43107844, PUSH173 audit PRESENT);
  A further bundle may advance HEAD beyond 43107844 (PUSH174 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (43107844, d658c63b, d4e3dd06, d6082534, 093a3aec, be06d14c, 833de04f, e2f0f378, 091054c9 + full forms).
  PUSH173 may land note carried for continuity (superseded, landed as HEAD 43107844).
  PUSH172 may land note carried for continuity (superseded, landed as HEAD d658c63b parent).
  PUSH171 may land note carried for continuity (superseded, landed).

## Harness / seed / cleanup

`scripts/test-assets91.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8293601280`, ASSETS90 start
8302419968 delta -8818688 + arithmetic 8293601280-8302419968=-8818688,
ASSETS90 end 8302047232 delta -8445952 + arithmetic 8293601280-8302047232=-8445952,
gate 7441920000 + margin 851681280 + arithmetic
8293601280-7441920000=851681280 + PASS, end DF 8260710400 delta
-32890880 + arithmetic 8260710400-8293601280=-32890880 + end margin
818790400 + arithmetic 8260710400-7441920000=818790400,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 43107844183c2db253e5dc80dbba13461bbedc7f full
HEAD token + 43107844 token + 4310784 token +
d658c63bb6397e1021b272e12fea61d62c19354b full parent token + d658c63b token + d658c63 token +
d4e3dd061f59b11c9003feb315d0917d55b0ca76 full grandparent token + d4e3dd06 token +
d6082534691f6b80a3ef6f6f07087d28ff6b56cb full token + d6082534 token,
PUSH174 may land note + PUSH173 may land note + PUSH172 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE88-AUDIT.md` ABSENT token,
`STATUS80-AUDIT.md` PRESENT token,
`ASSETS90-AUDIT.md` PRESENT token,
`PUSH174-AUDIT.md` ABSENT token,
`PUSH173-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.463/16.967/15.467 + 15.427/16.932/15.431,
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

- Normal: PASS rc0 (`logs/phase-assets91-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets91/seed-audit.md`, df
  token flipped `DF_FREE 8293601280`->`DF_FREE 8293601281`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets91-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets91-harness-postclean.log`), seed FAIL
  (`logs/phase-assets91-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets91-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets91.py`,
`logs/phase-assets91-*.log`.
