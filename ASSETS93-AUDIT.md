# ASSETS93 audit — disk + out/ assets snapshot #93 (report only)

Lane ASSETS93. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets93/` (removed at end, verified absent).
Logs: `logs/phase-assets93-*.log`. Harness: `scripts/test-assets93.py`.

Sources read: `ASSETS92-AUDIT.md` (DF 8288169984 start ->
8288092160 end, margin +846249984 start / +846172160 end,
HEAD 32c1a8d8 PUSH174, 15 imgs, feeds 2+symlink, mu du 356787644,
reclaim trio present HOLD),
`TMPIMAGE90-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged via TMPIMAGE89/ASSETS92),
`STATUS81-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane, 43854 B, completed since ASSETS92
where ABSENT; DF live 8290467840 margin +848547840 there,
DF end 8290295808 margin +848375808 there,
HEAD 32c1a8d8 there).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets93-snapshot.log`, rc0, scratch
`tmp/phase-assets93/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets93-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets93-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T05:07:48+02:00 start,
2026-12-12T05:07:48+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS92; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets93-snapshot.log`):
DF_FREE 8273739776

Arithmetic: 8273739776-8288169984=-14430208
Arithmetic: 8273739776-8288092160=-14352384
Arithmetic: 8273739776-8293601280=-19861504
Arithmetic: 8273739776-8260710400=13029376
Arithmetic: 8273739776-8302419968=-28680192
Arithmetic: 8273739776-8302047232=-28307456
Arithmetic: 8273739776-8309833728=-36093952
Arithmetic: 8273739776-8309653504=-35913728
Arithmetic: 8273739776-8318758912=-45019136
Arithmetic: 8273739776-8316108800=-42369024
Arithmetic: 8273739776-8303616000=-29876224
Arithmetic: 8273739776-8302718976=-28979200
Arithmetic: 8273739776-8290467840=-16728064
Arithmetic: 8273739776-8290295808=-16556032
Arithmetic: 8273739776-8316026880=-42287104
Arithmetic: 8273739776-8302305280=-28565504
Arithmetic: 8273739776-8309407744=-35667968
Arithmetic: 8273739776-8324988928=-51249152
Arithmetic: 8273739776-7441920000=831819776
Arithmetic: 8273690624-8273739776=-49152
Arithmetic: 8273690624-7441920000=831770624
Arithmetic: 8273690624-8288169984=-14479360
Arithmetic: 8273690624-8288092160=-14401536
Arithmetic: 8273690624-8293601280=-19910656
Arithmetic: 8273690624-8260710400=12980224
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS93 now (start snapshot) | 8273739776 | — |
| ASSETS92 start baseline | 8288169984 | -14430208 |
| ASSETS92 end baseline | 8288092160 | -14352384 |
| ASSETS91 start baseline | 8293601280 | -19861504 |
| ASSETS91 end baseline | 8260710400 | +13029376 |
| ASSETS90 start baseline | 8302419968 | -28680192 |
| ASSETS90 end baseline | 8302047232 | -28307456 |
| ASSETS89 start baseline | 8309833728 | -36093952 |
| ASSETS89 end baseline | 8309653504 | -35913728 |
| ASSETS88 start baseline | 8318758912 | -45019136 |
| ASSETS88 end baseline | 8316108800 | -42369024 |
| STATUS80 live baseline | 8303616000 | -29876224 |
| STATUS80 end baseline | 8302718976 | -28979200 |
| STATUS81 live baseline | 8290467840 | -16728064 |
| STATUS81 end baseline | 8290295808 | -16556032 |
| STATUS79 live baseline | 8316026880 | -42287104 |
| TMPIMAGE87 probe baseline | 8302305280 | -28565504 |
| TMPIMAGE86 probe baseline | 8309407744 | -35667968 |
| ASSETS86 start baseline | 8324988928 | -51249152 |
| Build gate | 7441920000 | +831819776 margin now |

Gate verdict: live free 8273739776 B ≥ 7441920000 B build gate — PASS,
margin +831819776 B. Vs ASSETS92 start 8288169984: -14430208 B
(margin +846249984 at its start); vs ASSETS92 end 8288092160:
-14352384 B (margin +846172160 at its end); vs ASSETS91 start
8293601280: -19861504 B (margin +851681280 at its start); vs ASSETS91
end 8260710400: +13029376 B (margin +818790400 at its end — intra-lane
dip, recovered partially by later snapshots); vs ASSETS90 start
8302419968: -28680192 B (margin +860499968 at its start); vs
STATUS81 live 8290467840: -16728064 B (margin +848547840 at its snapshot);
vs STATUS81 end 8290295808: -16556032 B (margin +848375808 at its end);
vs STATUS80 live 8303616000: -29876224 B (margin +861696000 at its snapshot);
older margins: ASSETS83 end +910086144,
ASSETS84 end +898416640, ASSETS85 end +889061376,
ASSETS86 end +882741248, ASSETS87 end +874446848, ASSETS88 end +874188800,
ASSETS89 end +867733504, ASSETS90 end +860127232, ASSETS91 end +818790400,
ASSETS92 end +846172160. Older start/probe margins carried:
ASSETS89 start +867913728, ASSETS88 start +876838912,
STATUS80 end +860798976, TMPIMAGE87 probe +860385280,
TMPIMAGE86 probe +867487744, ASSETS86 start +883068928.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8273739776 -> 8273690624 -49152 B, still PASS
margin +831770624 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-92 margin series declining down to ~819MB band noted —
margin declining series noted, single snapshots not growth evidence.
Declining series margin ~819MB at ASSETS91 end dip,
now ~832MB at start / ~832MB at end — single snapshots not growth evidence.
Margin ~846MB declining series noted in brief; this lane ~832MB start / ~832MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets93-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS92 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS92 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS92 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE90/STATUS81 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS92).

Live names at start snapshot (exact, `logs/phase-assets93-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS92/TMPIMAGE89. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets93-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS92 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE89,
now (2026-12-12T05:07+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE89/ASSETS92, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE88 probe 15.431/16.935/15.435h remaining;
at ASSETS91 start 15.427/16.932/15.431h remaining;
at ASSETS92 start 15.394/16.898/15.398h remaining;
at this lane start 15.314/16.818/15.317h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE90 sibling (this lane — absent at start+end):
`TMPIMAGE90-AUDIT.md` ABSENT at start+end snapshots this lane
(in-flight or not yet landed; snapshot-or-absent).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE89.
`TMPIMAGE89-AUDIT.md` PRESENT at start+end snapshots (18923 B, completed since ASSETS92 where absent).
`TMPIMAGE88-AUDIT.md` PRESENT at start+end snapshots (18467 B).
`TMPIMAGE87-AUDIT.md` PRESENT at start+end snapshots (19204 B).
`TMPIMAGE86-AUDIT.md` PRESENT at start+end snapshots (20348 B).

STATUS81 sibling (this lane — present at start+end):
`STATUS81-AUDIT.md` PRESENT at start+end snapshots this lane
(43854 B, completed since ASSETS92 where ABSENT; snapshot-or-absent).
Tokens carried: DF live 8290467840 margin +848547840 at STATUS81 snapshot,
DF end 8290295808 margin +848375808 at STATUS81 end,
HEAD 32c1a8d8 there (full 32c1a8d8a76c0588da8f17704df887df88386cb4 there);
DF live 8303616000 margin +861696000 at STATUS80 snapshot,
HEAD 43107844 there (full 43107844183c2db253e5dc80dbba13461bbedc7f there);
DF live 8316026880 margin +874106880 at STATUS79 snapshot,
HEAD d4e3dd06 there (full d4e3dd061f59b11c9003feb315d0917d55b0ca76 there).
`STATUS80-AUDIT.md` PRESENT at start+end snapshots (42870 B).
`STATUS79-AUDIT.md` PRESENT at start+end snapshots (47997 B).
`STATUS78-AUDIT.md` PRESENT at start+end snapshots (44977 B).

`ASSETS92-AUDIT.md` PRESENT at start+end snapshots (17905 B, completed).
`ASSETS91-AUDIT.md` PRESENT at start+end snapshots (17277 B).
`ASSETS90-AUDIT.md` PRESENT at start+end snapshots (16980 B).
`ASSETS89-AUDIT.md` PRESENT at start+end snapshots (22993 B).
`PUSH175-AUDIT.md` ABSENT at start+end snapshots.
`PUSH174-AUDIT.md` PRESENT at start+end snapshots (4040 B).
`PUSH173-AUDIT.md` PRESENT at start+end snapshots (3667 B).
`PUSH172-AUDIT.md` PRESENT at start+end snapshots (3845 B).
`HEALTH102-AUDIT.md` PRESENT at start+end snapshots (16443 B, completed since ASSETS92 where absent).
`HEALTH101-AUDIT.md` PRESENT at start+end snapshots (15722 B).
`HEALTH100-AUDIT.md` PRESENT at start+end snapshots (16532 B).
`RELEASE74-AUDIT.md` PRESENT at start+end snapshots (28087 B, completed since ASSETS92 where absent).
`RELEASE73-AUDIT.md` PRESENT at start+end snapshots (28962 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD 32c1a8d8 PUSH174 per ASSETS92 —
  verified live: HEAD at push174-record commit 32c1a8d8 at start+end
  snapshots (parent 43107844 token 43107844, grandparent d658c63b).
  HEAD unchanged since ASSETS92 (32c1a8d8 -> 32c1a8d8,
  `PUSH174-AUDIT.md` PRESENT 4040 B; `STATUS81-AUDIT.md` PRESENT,
  `TMPIMAGE89-AUDIT.md` PRESENT, `HEALTH102-AUDIT.md` PRESENT,
  `RELEASE74-AUDIT.md` PRESENT all landed since ASSETS92 snapshot window
  as worktree audits, not yet in HEAD bundle).
- Recorded start snapshot (`logs/phase-assets93-snapshot.log`):
  HEAD_SHORT 32c1a8d, token 32c1a8d8, token 32c1a8d, HEAD_FULL
  `32c1a8d8a76c0588da8f17704df887df88386cb4`,
  parent
  `43107844183c2db253e5dc80dbba13461bbedc7f` (token 43107844, short 4310784),
  grandparent
  `d658c63bb6397e1021b272e12fea61d62c19354b` (token d658c63b, short d658c63),
  great-grandparent
  `d4e3dd061f59b11c9003feb315d0917d55b0ca76` (token d4e3dd06, short d4e3dd0),
  subject
  `work: push173 record, status80, release73, health100, assets87, tmpimage75`.
  Parent subject
  `work: push172 record, status79, release72, health99, assets86, tmpimage74`.
- Recorded end snapshot (`logs/phase-assets93-snapshot-end.log`):
  HEAD_SHORT 32c1a8d, token 32c1a8d8, token 32c1a8d, HEAD_FULL
  `32c1a8d8a76c0588da8f17704df887df88386cb4`,
  parent
  `43107844183c2db253e5dc80dbba13461bbedc7f` (token 43107844),
  grandparent
  `d658c63bb6397e1021b272e12fea61d62c19354b` (token d658c63b),
  subject
  `work: push173 record, status80, release73, health100, assets87, tmpimage75`.
  HEAD stable between start and end snapshots (32c1a8d8 -> 32c1a8d8):
  `PUSH174-AUDIT.md` PRESENT at both snapshots (4040 B, audit file
  present, record commit is HEAD at snapshots).
- HEAD actual: 32c1a8d at start snapshot and 32c1a8d at end snapshot —
  start full 32c1a8d8a76c0588da8f17704df887df88386cb4 verified above;
  end full 32c1a8d8a76c0588da8f17704df887df88386cb4 verified above;
  briefed token 32c1a8d8 verified live as HEAD (PUSH174 HEAD at ASSETS92 and at ASSETS93);
  tokens 32c1a8d8a76c0588da8f17704df887df88386cb4, 32c1a8d8, 32c1a8d,
  43107844183c2db253e5dc80dbba13461bbedc7f, 43107844, 4310784,
  d658c63bb6397e1021b272e12fea61d62c19354b, d658c63b, d658c63,
  d4e3dd061f59b11c9003feb315d0917d55b0ca76, d4e3dd06, d4e3dd0,
  d6082534691f6b80a3ef6f6f07087d28ff6b56cb, d6082534, d608253,
  093a3aec29c966d0f660da13fcca2df228e27078, 093a3aec, 093a3ae,
  be06d14c86055b5476bb9d2747a003d036633f9b, be06d14c, be06d14,
  833de04f4028ba68b1c5e0a9177dd7489f63cb5b, 833de04f, 833de04 carried;
  `PUSH175-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH174-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH173-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE90-AUDIT.md` ABSENT at start+end snapshots;
  `STATUS81-AUDIT.md` PRESENT at start+end snapshots;
  `ASSETS92-AUDIT.md` PRESENT at start+end snapshots.
- PUSH175 may land note: `PUSH175-AUDIT.md` ABSENT at start+end;
  PUSH175 record commit not yet HEAD (PUSH175 may land note);
  PUSH174 record commit is HEAD (32c1a8d8, PUSH174 audit PRESENT);
  A further bundle may advance HEAD beyond 32c1a8d8 (PUSH175 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (32c1a8d8, 43107844, d658c63b, d4e3dd06, d6082534, 093a3aec, be06d14c, 833de04f + full forms).
  PUSH174 may land note carried for continuity (superseded, landed as HEAD 32c1a8d8).
  PUSH173 may land note carried for continuity (superseded, landed as HEAD 43107844 parent).
  PUSH172 may land note carried for continuity (superseded, landed).

## Harness / seed / cleanup

`scripts/test-assets93.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8273739776`, ASSETS92 start
8288169984 delta -14430208 + arithmetic 8273739776-8288169984=-14430208,
ASSETS92 end 8288092160 delta -14352384 + arithmetic 8273739776-8288092160=-14352384,
gate 7441920000 + margin 831819776 + arithmetic
8273739776-7441920000=831819776 + PASS, end DF 8273690624 delta
-49152 + arithmetic 8273690624-8273739776=-49152 + end margin
831770624 + arithmetic 8273690624-7441920000=831770624,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 32c1a8d8a76c0588da8f17704df887df88386cb4 full
HEAD token + 32c1a8d8 token + 32c1a8d token +
43107844183c2db253e5dc80dbba13461bbedc7f full parent token + 43107844 token + 4310784 token +
d658c63bb6397e1021b272e12fea61d62c19354b full grandparent token + d658c63b token +
d4e3dd061f59b11c9003feb315d0917d55b0ca76 full token + d4e3dd06 token +
d6082534691f6b80a3ef6f6f07087d28ff6b56cb full token + d6082534 token,
PUSH175 may land note + PUSH174 may land note + PUSH173 may land note + PUSH172 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE90-AUDIT.md` ABSENT token,
`STATUS81-AUDIT.md` PRESENT token,
`ASSETS92-AUDIT.md` PRESENT token,
`PUSH175-AUDIT.md` ABSENT token,
`PUSH174-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.431/16.935/15.435 + 15.427/16.932/15.431 + 15.394/16.898/15.398 + 15.314/16.818/15.317,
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

- Normal: PASS rc0 (`logs/phase-assets93-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets93/seed-audit.md`, df
  token flipped `DF_FREE 8273739776`->`DF_FREE 8273739777`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets93-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets93-harness-postclean.log`), seed FAIL
  (`logs/phase-assets93-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets93-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets93.py`,
`logs/phase-assets93-*.log`.
