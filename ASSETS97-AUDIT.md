# ASSETS97 audit — disk + out/ assets snapshot #97 (report only)

Lane ASSETS97. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets97/` (removed at end, verified absent).
Logs: `logs/phase-assets97-*.log`. Harness: `scripts/test-assets97.py`.

Sources read: `ASSETS96-AUDIT.md` (DF 8269012992 start ->
8262897664 end, margin +827092992 start / +820977664 end,
HEAD a98e535f2469e7af21b3d5e37414e3c68392b586 PUSH177 briefed in spawn
as next bundle, 15 imgs, feeds 2+symlink, mu du 356787644,
reclaim trio present HOLD),
`TMPIMAGE95-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane, 18291 B; HOLD crossings TODAY 2026-12-12
20:26/21:56 +02:00, conditional 1366644356 B carried unchanged via
TMPIMAGE95),
`STATUS84-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane, 45781 B;
DF/HEAD tokens in that file not re-asserted here beyond presence).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets97-snapshot.log`, rc0, scratch
`tmp/phase-assets97/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets97-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets97-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T05:12:57+02:00 start,
2026-12-12T05:13:02+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS96; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets97-snapshot.log`):
DF_FREE 8225357824

Arithmetic: 8225357824-8269012992=-43655168
Arithmetic: 8225357824-8262897664=-37539840
Arithmetic: 8225357824-8267870208=-42512384
Arithmetic: 8225357824-8267149312=-41791488
Arithmetic: 8225357824-8272089088=-46731264
Arithmetic: 8225357824-8271847424=-46489600
Arithmetic: 8225357824-8273739776=-48381952
Arithmetic: 8225357824-8273690624=-48332800
Arithmetic: 8225357824-8288169984=-62812160
Arithmetic: 8225357824-8288092160=-62734336
Arithmetic: 8225357824-8293601280=-68243456
Arithmetic: 8225357824-8260710400=-35352576
Arithmetic: 8225357824-7441920000=783437824
Arithmetic: 8256729088-8225357824=31371264
Arithmetic: 8256729088-7441920000=814809088
Arithmetic: 8256729088-8269012992=-12283904
Arithmetic: 8256729088-8262897664=-6168576
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS97 now (start snapshot) | 8225357824 | — |
| ASSETS96 start baseline | 8269012992 | -43655168 |
| ASSETS96 end baseline | 8262897664 | -37539840 |
| ASSETS95 start baseline | 8267870208 | -42512384 |
| ASSETS95 end baseline | 8267149312 | -41791488 |
| ASSETS94 start baseline | 8272089088 | -46731264 |
| ASSETS94 end baseline | 8271847424 | -46489600 |
| ASSETS93 start baseline | 8273739776 | -48381952 |
| ASSETS93 end baseline | 8273690624 | -48332800 |
| ASSETS92 start baseline | 8288169984 | -62812160 |
| ASSETS92 end baseline | 8288092160 | -62734336 |
| ASSETS91 start baseline | 8293601280 | -68243456 |
| ASSETS91 end baseline | 8260710400 | -35352576 |
| Build gate | 7441920000 | +783437824 margin now |

Gate verdict: live free 8225357824 B ≥ 7441920000 B build gate — PASS,
margin +783437824 B. Vs ASSETS96 start 8269012992: -43655168 B
(margin +827092992 at its start); vs ASSETS96 end 8262897664:
-37539840 B (margin +820977664 at its end); vs ASSETS95 start
8267870208: -42512384 B (margin +825950208 at its start); vs ASSETS95
end 8267149312: -41791488 B (margin +825229312 at its end); vs ASSETS94 start
8272089088: -46731264 B (margin +830169088 at its start); vs ASSETS94
end 8271847424: -46489600 B (margin +829927424 at its end); vs ASSETS93 start
8273739776: -48381952 B (margin +831819776 at its start); vs ASSETS93
end 8273690624: -48332800 B (margin +831770624 at its end); vs ASSETS92 start
8288169984: -62812160 B (margin +846249984 at its start); vs ASSETS92
end 8288092160: -62734336 B (margin +846172160 at its end); vs ASSETS91
end 8260710400: -35352576 B (margin +818790400 at its end).
Older margins carried: ASSETS83 end +910086144,
ASSETS84 end +898416640, ASSETS85 end +889061376,
ASSETS86 end +882741248, ASSETS87 end +874446848, ASSETS88 end +874188800,
ASSETS89 end +867733504, ASSETS90 end +860127232, ASSETS91 end +818790400,
ASSETS92 end +846172160, ASSETS93 end +831770624, ASSETS94 end +829927424,
ASSETS95 end +825229312, ASSETS96 end +820977664.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8225357824 -> 8256729088 +31371264 B, still PASS
margin +814809088 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-96 margin series declining down to ~820MB band noted —
margin declining series noted, single snapshots not growth evidence.
Margin ~820MB declining series noted in brief carried from ASSETS96;
this lane ~783MB start / ~815MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets97-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS96 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS96 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS96 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE95/STATUS84 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS96).

Live names at start snapshot (exact, `logs/phase-assets97-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS96/TMPIMAGE95. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets97-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS96 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE95,
now (2026-12-12T05:12+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE95/ASSETS96, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE93 probe 15.298/16.802/15.302h remaining;
at TMPIMAGE94 probe 15.271/16.775/15.275h remaining;
at ASSETS96 start 15.258/16.762/15.262h remaining;
at TMPIMAGE95 probe 15.244/16.749/15.248h remaining;
at this lane start 15.228/16.732/15.232h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE95 sibling (this lane — present start+end):
`TMPIMAGE95-AUDIT.md` PRESENT at start+end snapshots this lane
(18291 B, snapshot-or-absent).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE95.
`TMPIMAGE94-AUDIT.md` PRESENT at start+end snapshots (19882 B).
`TMPIMAGE93-AUDIT.md` PRESENT at start+end snapshots (19754 B).
`TMPIMAGE92-AUDIT.md` PRESENT at start+end snapshots (19809 B).
`TMPIMAGE91-AUDIT.md` PRESENT at start+end snapshots (19521 B).

STATUS84 sibling (this lane — present start+end):
`STATUS84-AUDIT.md` PRESENT at start+end snapshots this lane
(45781 B, snapshot-or-absent).
`STATUS85-AUDIT.md` ABSENT at start+end snapshots.
`STATUS83-AUDIT.md` PRESENT at start+end snapshots (45084 B).
`STATUS82-AUDIT.md` PRESENT at start+end snapshots (43752 B).
`STATUS81-AUDIT.md` PRESENT at start+end snapshots (43854 B).

`ASSETS96-AUDIT.md` PRESENT at start+end snapshots (17756 B, completed).
`ASSETS95-AUDIT.md` PRESENT at start+end snapshots (16802 B).
`ASSETS94-AUDIT.md` PRESENT at start+end snapshots (16253 B).
`ASSETS93-AUDIT.md` PRESENT at start+end snapshots (19038 B).
`PUSH178-AUDIT.md` ABSENT at start+end snapshots.
`PUSH177-AUDIT.md` PRESENT at start+end snapshots (4027 B).
`PUSH176-AUDIT.md` PRESENT at start+end snapshots (4086 B).
`PUSH175-AUDIT.md` PRESENT at start+end snapshots (4243 B).
`PUSH174-AUDIT.md` PRESENT at start+end snapshots (4040 B).
`HEALTH107-AUDIT.md` PRESENT at start+end snapshots (18405 B).
`HEALTH106-AUDIT.md` PRESENT at start+end snapshots (15455 B).
`HEALTH105-AUDIT.md` PRESENT at start+end snapshots (16369 B).
`HEALTH104-AUDIT.md` PRESENT at start+end snapshots (16768 B).
`HEALTH103-AUDIT.md` PRESENT at start+end snapshots (15524 B).
`RELEASE78-AUDIT.md` PRESENT at start+end snapshots (28631 B).
`RELEASE77-AUDIT.md` PRESENT at start+end snapshots (29714 B).
`RELEASE76-AUDIT.md` PRESENT at start+end snapshots (28114 B).
`RELEASE75-AUDIT.md` PRESENT at start+end snapshots (28144 B).
`RELEASE74-AUDIT.md` PRESENT at start+end snapshots (28087 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD a98e535f per ASSETS96 snapshot —
  live HEAD at start+end snapshots is a98e535f2469e7af21b3d5e37414e3c68392b586
  (parent af53e403 token af53e403, grandparent ee07a9ba token ee07a9ba).
  af53e403 is the commit created by the PUSH176 lane
  (`PUSH176-AUDIT.md` PRESENT 4086 B; parent
  `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`, subject
  `work: push175 record, status82, release76, health102, assets89, tmpimage77`);
  HEAD a98e535f subject is `work: push176 record, status83, release77, health103, assets90, tmpimage78`.
- Recorded start snapshot (`logs/phase-assets97-snapshot.log`):
  HEAD_SHORT a98e535, token a98e535f, token a98e535, HEAD_FULL
  `a98e535f2469e7af21b3d5e37414e3c68392b586`,
  parent
  `af53e403713e7e749e434890088656a83caba748` (token af53e403, short af53e40),
  grandparent
  `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` (token ee07a9ba, short ee07a9b),
  subject
  `work: push176 record, status83, release77, health103, assets90, tmpimage78`.
  Parent subject
  `work: push175 record, status82, release76, health102, assets89, tmpimage77`.
- Recorded end snapshot (`logs/phase-assets97-snapshot-end.log`):
  HEAD_SHORT a98e535, token a98e535f, token a98e535, HEAD_FULL
  `a98e535f2469e7af21b3d5e37414e3c68392b586`,
  parent
  `af53e403713e7e749e434890088656a83caba748` (token af53e403),
  grandparent
  `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` (token ee07a9ba),
  subject
  `work: push176 record, status83, release77, health103, assets90, tmpimage78`.
  HEAD stable between start and end snapshots (a98e535f -> a98e535f):
  `PUSH177-AUDIT.md` PRESENT at both snapshots,
  `PUSH178-AUDIT.md` ABSENT at both snapshots.
- HEAD actual: a98e535 at start snapshot and a98e535 at end snapshot —
  start full a98e535f2469e7af21b3d5e37414e3c68392b586 verified above;
  end full a98e535f2469e7af21b3d5e37414e3c68392b586 verified above;
  briefed token a98e535f verified live as HEAD / PUSH176-record commit (PUSH177 audit PRESENT, commit not yet HEAD);
  tokens a98e535f2469e7af21b3d5e37414e3c68392b586, a98e535f, a98e535,
  af53e403713e7e749e434890088656a83caba748, af53e403, af53e40,
  ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a, ee07a9ba, ee07a9b,
  32c1a8d8a76c0588da8f17704df887df88386cb4, 32c1a8d8, 32c1a8d,
  43107844183c2db253e5dc80dbba13461bbedc7f, 43107844, 4310784,
  d658c63bb6397e1021b272e12fea61d62c19354b, d658c63b, d658c63,
  d4e3dd061f59b11c9003feb315d0917d55b0ca76, d4e3dd06, d4e3dd0 carried;
  `PUSH178-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH177-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH176-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH175-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH174-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE95-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS84-AUDIT.md` PRESENT at start+end snapshots;
  `ASSETS96-AUDIT.md` PRESENT at start+end snapshots.
- PUSH178 may land note: `PUSH178-AUDIT.md` ABSENT at start+end;
  PUSH178 record commit not yet HEAD (PUSH178 may land note);
  PUSH177 audit PRESENT but its record commit is not HEAD (HEAD
  a98e535f is PUSH176 record), so a PUSH177/PUSH178 bundle may
  advance HEAD beyond a98e535f (PUSH178 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (a98e535f, af53e403, ee07a9ba, 32c1a8d8, 43107844, d658c63b, d4e3dd06 + full forms).
  PUSH177 may land note carried for continuity (audit PRESENT, commit not yet HEAD).
  PUSH176 may land note carried for continuity (superseded, landed as HEAD a98e535f).

## Harness / seed / cleanup

`scripts/test-assets97.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8225357824`, ASSETS96 start
8269012992 delta -43655168 + arithmetic 8225357824-8269012992=-43655168,
ASSETS96 end 8262897664 delta -37539840 + arithmetic 8225357824-8262897664=-37539840,
gate 7441920000 + margin 783437824 + arithmetic
8225357824-7441920000=783437824 + PASS, end DF 8256729088 delta
31371264 + arithmetic 8256729088-8225357824=31371264 + end margin
814809088 + arithmetic 8256729088-7441920000=814809088,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, a98e535f2469e7af21b3d5e37414e3c68392b586 full
HEAD token + a98e535f token + a98e535 token +
af53e403713e7e749e434890088656a83caba748 full parent/PUSH176 token + af53e403 token + af53e40 token +
ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a full grandparent/PUSH175 token + ee07a9ba token + ee07a9b token +
32c1a8d8a76c0588da8f17704df887df88386cb4 full token + 32c1a8d8 token +
43107844183c2db253e5dc80dbba13461bbedc7f full token + 43107844 token,
PUSH178 may land note + PUSH177 may land note + PUSH176 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE95-AUDIT.md` PRESENT token,
`STATUS84-AUDIT.md` PRESENT token,
`ASSETS96-AUDIT.md` PRESENT token,
`PUSH178-AUDIT.md` ABSENT token,
`PUSH177-AUDIT.md` PRESENT token,
`PUSH176-AUDIT.md` PRESENT token,
`PUSH175-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.298/16.802/15.302 + 15.271/16.775/15.275 + 15.258/16.762/15.262 + 15.244/16.749/15.248 + 15.228/16.732/15.232,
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

- Normal: PASS rc0 (`logs/phase-assets97-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets97/seed-audit.md`, df
  token flipped `DF_FREE 8225357824`->`DF_FREE 8225357825`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets97-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets97-harness-postclean.log`), seed FAIL
  (`logs/phase-assets97-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets97-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets97.py`,
`logs/phase-assets97-*.log`.
