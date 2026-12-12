# ASSETS100 audit — disk + out/ assets snapshot #100 (report only)

Lane ASSETS100. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets100/` (removed at end, verified absent).
Logs: `logs/phase-assets100-*.log`. Harness: `scripts/test-assets100.py`.

Sources read: `ASSETS99-AUDIT.md` (DF 8245518336 start ->
8241876992 end, margin +803598336 start / +799956992 end,
HEAD 8f8701d6 PUSH179 briefed in spawn, 15 imgs,
feeds 2+symlink, mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE99-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane 20230 B;
HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, conditional
1366644356 B carried unchanged via TMPIMAGE99),
`STATUS87-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end
snapshots this lane;
DF/HEAD tokens in that file not re-asserted here beyond presence).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets100-snapshot.log`, rc0, scratch
`tmp/phase-assets100/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets100-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets100-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T05:17:58.002271+02:00 start,
2026-12-12T05:18:05.457798+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS99; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets100-snapshot.log`):
DF_FREE 8238333952

Arithmetic: 8238333952-8245518336=-7184384
Arithmetic: 8238333952-8241876992=-3543040
Arithmetic: 8238333952-8247971840=-9637888
Arithmetic: 8238333952-8245596160=-7262208
Arithmetic: 8238333952-8225357824=12976128
Arithmetic: 8238333952-8256729088=-18395136
Arithmetic: 8238333952-8269012992=-30679040
Arithmetic: 8238333952-8262897664=-24563712
Arithmetic: 8238333952-8267870208=-29536256
Arithmetic: 8238333952-8267149312=-28815360
Arithmetic: 8238333952-8272089088=-33755136
Arithmetic: 8238333952-8271847424=-33513472
Arithmetic: 8238333952-8273739776=-35405824
Arithmetic: 8238333952-8273690624=-35356672
Arithmetic: 8238333952-8288169984=-49836032
Arithmetic: 8238333952-8288092160=-49758208
Arithmetic: 8238333952-8293601280=-55267328
Arithmetic: 8238333952-8260710400=-22376448
Arithmetic: 8238333952-8243363840=-5029888
Arithmetic: 8238333952-8242954240=-4620288
Arithmetic: 8238333952-8245940224=-7606272
Arithmetic: 8238333952-7441920000=796413952
Arithmetic: 8232910848-8238333952=-5423104
Arithmetic: 8232910848-7441920000=790990848
Arithmetic: 8232910848-8245518336=-12607488
Arithmetic: 8232910848-8241876992=-8966144
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS100 now (start snapshot) | 8238333952 | — |
| ASSETS99 start baseline | 8245518336 | -7184384 |
| ASSETS99 end baseline | 8241876992 | -3543040 |
| ASSETS98 start baseline | 8247971840 | -9637888 |
| ASSETS98 end baseline | 8245596160 | -7262208 |
| ASSETS97 start baseline | 8225357824 | +12976128 |
| ASSETS97 end baseline | 8256729088 | -18395136 |
| ASSETS96 start baseline | 8269012992 | -30679040 |
| ASSETS96 end baseline | 8262897664 | -24563712 |
| ASSETS95 start baseline | 8267870208 | -29536256 |
| ASSETS95 end baseline | 8267149312 | -28815360 |
| ASSETS94 start baseline | 8272089088 | -33755136 |
| ASSETS94 end baseline | 8271847424 | -33513472 |
| ASSETS93 start baseline | 8273739776 | -35405824 |
| ASSETS93 end baseline | 8273690624 | -35356672 |
| ASSETS92 start baseline | 8288169984 | -49836032 |
| ASSETS92 end baseline | 8288092160 | -49758208 |
| ASSETS91 start baseline | 8293601280 | -55267328 |
| ASSETS91 end baseline | 8260710400 | -22376448 |
| Build gate | 7441920000 | +796413952 margin now |

Gate verdict: live free 8238333952 B ≥ 7441920000 B build gate — PASS,
margin +796413952 B. Vs ASSETS99 end 8241876992: -3543040 B
(margin +799956992 at its end); vs ASSETS99 start
8245518336: -7184384 B (margin +803598336 at its start); vs ASSETS98 start
8247971840: -9637888 B (margin +806051840 at its start); vs ASSETS98
end 8245596160: -7262208 B (margin +803676160 at its end); vs ASSETS97 start
8225357824: +12976128 B (margin +783437824 at its start); vs ASSETS97
end 8256729088: -18395136 B (margin +814809088 at its end, rebound observed); vs ASSETS96 start
8269012992: -30679040 B (margin +827092992 at its start); vs ASSETS96
end 8262897664: -24563712 B (margin +820977664 at its end); vs ASSETS95 start
8267870208: -29536256 B (margin +825950208 at its start); vs ASSETS95
end 8267149312: -28815360 B (margin +825229312 at its end); vs ASSETS94 start
8272089088: -33755136 B (margin +830169088 at its start); vs ASSETS94
end 8271847424: -33513472 B (margin +829927424 at its end); vs ASSETS93 start
8273739776: -35405824 B (margin +831819776 at its start); vs ASSETS93
end 8273690624: -35356672 B (margin +831770624 at its end); vs ASSETS92 start
8288169984: -49836032 B (margin +846249984 at its start); vs ASSETS92
end 8288092160: -49758208 B (margin +846172160 at its end); vs ASSETS91
end 8260710400: -22376448 B (margin +818790400 at its end).
Older margins carried: ASSETS83 end +910086144,
ASSETS84 end +898416640, ASSETS85 end +889061376,
ASSETS86 end +882741248, ASSETS87 end +874446848, ASSETS88 end +874188800,
ASSETS89 end +867733504, ASSETS90 end +860127232, ASSETS91 end +818790400,
ASSETS92 end +846172160, ASSETS93 end +831770624, ASSETS94 end +829927424,
ASSETS95 end +825229312, ASSETS96 end +820977664, ASSETS97 end +814809088,
ASSETS98 end +803676160, ASSETS99 end +799956992.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8238333952 -> 8232910848 -5423104 B, still PASS
margin +790990848 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS97 showed 8225357824->8256729088 rebound observed —
single snapshots not growth evidence, use series.
Margin ~799MB declining series carried; this lane
~796MB start / ~791MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets100-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS99 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS99 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS99 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE99/STATUS87 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS99).

Live names at start snapshot (exact, `logs/phase-assets100-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS99/TMPIMAGE99. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets100-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS99 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE99,
now (2026-12-12T05:17+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE99/ASSETS99, not re-measured this lane).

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
at ASSETS97 start 15.228/16.732/15.232h remaining;
at TMPIMAGE96 probe 15.218/16.722/15.222h remaining;
at ASSETS98 start 15.206/16.710/15.210h remaining;
at TMPIMAGE97 probe 15.199/16.703/15.203h remaining;
at TMPIMAGE98 probe 15.181/16.685/15.185h remaining;
at ASSETS99 start 15.173/16.677/15.177h remaining;
at TMPIMAGE99 probe 15.157/16.661/15.161h remaining;
at this lane start 15.144/16.648/15.148h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE99 sibling (this lane — present start+end):
`TMPIMAGE99-AUDIT.md` PRESENT at start+end snapshots this lane
(20230 B, snapshot-or-absent).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE99.
`TMPIMAGE98-AUDIT.md` PRESENT at start+end snapshots (19492 B).
`TMPIMAGE97-AUDIT.md` PRESENT at start+end snapshots (19356 B).
`TMPIMAGE96-AUDIT.md` PRESENT at start+end snapshots (19676 B).
`TMPIMAGE95-AUDIT.md` PRESENT at start+end snapshots (18291 B).
`TMPIMAGE94-AUDIT.md` PRESENT at start+end snapshots (19882 B).
`TMPIMAGE93-AUDIT.md` PRESENT at start+end snapshots (19754 B).
`TMPIMAGE92-AUDIT.md` PRESENT at start+end snapshots (19809 B).

STATUS87 sibling (this lane — absent start+end):
`STATUS87-AUDIT.md` ABSENT at start+end snapshots this lane
(snapshot-or-absent).
`STATUS86-AUDIT.md` PRESENT at start+end snapshots (51082 B).
`STATUS85-AUDIT.md` PRESENT at start+end snapshots (47711 B).
`STATUS84-AUDIT.md` PRESENT at start+end snapshots (45781 B).
`STATUS83-AUDIT.md` PRESENT at start+end snapshots (45084 B).
`STATUS82-AUDIT.md` PRESENT at start+end snapshots (43752 B).
`STATUS81-AUDIT.md` PRESENT at start+end snapshots (43854 B).

`ASSETS99-AUDIT.md` PRESENT at start+end snapshots (20271 B, completed).
`ASSETS98-AUDIT.md` PRESENT at start+end snapshots (18977 B).
`ASSETS97-AUDIT.md` PRESENT at start+end snapshots (18202 B).
`ASSETS96-AUDIT.md` PRESENT at start+end snapshots (17756 B).
`ASSETS95-AUDIT.md` PRESENT at start+end snapshots (16802 B).
`ASSETS94-AUDIT.md` PRESENT at start+end snapshots (16253 B).
`ASSETS93-AUDIT.md` PRESENT at start+end snapshots (19038 B).
`PUSH180-AUDIT.md` ABSENT at start+end snapshots this lane.
`PUSH179-AUDIT.md` PRESENT at start+end snapshots (3814 B).
`PUSH178-AUDIT.md` PRESENT at start+end snapshots (4176 B).
`PUSH177-AUDIT.md` PRESENT at start+end snapshots (4027 B).
`PUSH176-AUDIT.md` PRESENT at start+end snapshots (4086 B).
`PUSH175-AUDIT.md` PRESENT at start+end snapshots (4243 B).
`PUSH174-AUDIT.md` PRESENT at start+end snapshots (4040 B).
`HEALTH109-AUDIT.md` PRESENT at start+end snapshots (15386 B).
`HEALTH108-AUDIT.md` PRESENT at start+end snapshots (16852 B).
`HEALTH107-AUDIT.md` PRESENT at start+end snapshots (18405 B).
`HEALTH106-AUDIT.md` PRESENT at start+end snapshots (15455 B).
`HEALTH105-AUDIT.md` PRESENT at start+end snapshots (16369 B).
`HEALTH104-AUDIT.md` PRESENT at start+end snapshots (16768 B).
`HEALTH103-AUDIT.md` PRESENT at start+end snapshots (15524 B).
`RELEASE80-AUDIT.md` PRESENT at start+end snapshots (28846 B).
`RELEASE79-AUDIT.md` PRESENT at start+end snapshots (28373 B).
`RELEASE78-AUDIT.md` PRESENT at start+end snapshots (28631 B).
`RELEASE77-AUDIT.md` PRESENT at start+end snapshots (29714 B).
`RELEASE76-AUDIT.md` PRESENT at start+end snapshots (28114 B).
`RELEASE75-AUDIT.md` PRESENT at start+end snapshots (28144 B).
`RELEASE74-AUDIT.md` PRESENT at start+end snapshots (28087 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD 8f8701d6 per ASSETS99 snapshot —
  live HEAD at start+end snapshots is 8f7c5182865b59b64c8642c014e6b6817e86bc23
  (parent 8f8701d67909d456afa73c868cc72b939420fab1 token 8f8701d6, grandparent edfd92234d65c254de5f243a84cb297ac6d8d1f9 token edfd9223).
  8f7c518 is the commit created by the PUSH179 lane
  (`PUSH179-AUDIT.md` PRESENT 3814 B; parent
  `8f8701d67909d456afa73c868cc72b939420fab1`, subject
  `work: push179 record, status86, release80, health106, assets93, tmpimage81`);
  HEAD 8f7c518 subject is `work: push179 record, status86, release80, health106, assets93, tmpimage81`.
- Recorded start snapshot (`logs/phase-assets100-snapshot.log`):
  HEAD_SHORT 8f7c518, token 8f7c5182, token 8f7c518, HEAD_FULL
  `8f7c5182865b59b64c8642c014e6b6817e86bc23`,
  parent
  `8f8701d67909d456afa73c868cc72b939420fab1` (token 8f8701d6, short 8f8701d),
  grandparent
  `edfd92234d65c254de5f243a84cb297ac6d8d1f9` (token edfd9223, short edfd922),
  subject
  `work: push179 record, status86, release80, health106, assets93, tmpimage81`.
  Parent subject
  `work: push178 record, status85, release79, health105, assets92, tmpimage80`.
- Recorded end snapshot (`logs/phase-assets100-snapshot-end.log`):
  HEAD_SHORT 8f7c518, token 8f7c5182, token 8f7c518, HEAD_FULL
  `8f7c5182865b59b64c8642c014e6b6817e86bc23`,
  parent
  `8f8701d67909d456afa73c868cc72b939420fab1` (token 8f8701d6),
  grandparent
  `edfd92234d65c254de5f243a84cb297ac6d8d1f9` (token edfd9223),
  subject
  `work: push179 record, status86, release80, health106, assets93, tmpimage81`.
  HEAD stable between start and end snapshots (8f7c5182 -> 8f7c5182):
  `PUSH180-AUDIT.md` ABSENT at both snapshots,
  `PUSH179-AUDIT.md` PRESENT at both snapshots.
- HEAD actual: 8f7c518 at start snapshot and 8f7c518 at end snapshot —
  start full 8f7c5182865b59b64c8642c014e6b6817e86bc23 verified above;
  end full 8f7c5182865b59b64c8642c014e6b6817e86bc23 verified above;
  briefed token 8f8701d6 verified live as parent / PUSH178-record commit (PUSH179 audit PRESENT and landed as HEAD 8f7c5182);
  tokens 8f7c5182865b59b64c8642c014e6b6817e86bc23, 8f7c5182, 8f7c518,
  8f8701d67909d456afa73c868cc72b939420fab1, 8f8701d6, 8f8701d,
  edfd92234d65c254de5f243a84cb297ac6d8d1f9, edfd9223, edfd922,
  a98e535f2469e7af21b3d5e37414e3c68392b586, a98e535f, a98e535,
  af53e403713e7e749e434890088656a83caba748, af53e403, af53e40,
  ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a, ee07a9ba, ee07a9b,
  32c1a8d8a76c0588da8f17704df887df88386cb4, 32c1a8d8, 32c1a8d,
  43107844183c2db253e5dc80dbba13461bbedc7f, 43107844, 4310784,
  d658c63bb6397e1021b272e12fea61d62c19354b, d658c63b, d658c63,
  d4e3dd061f59b11c9003feb315d0917d55b0ca76, d4e3dd06, d4e3dd0 carried;
  `PUSH180-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH179-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH178-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH177-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH176-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH175-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH174-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE99-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS87-AUDIT.md` ABSENT at start+end snapshots;
  `ASSETS99-AUDIT.md` PRESENT at start+end snapshots.
- PUSH180 may land note: `PUSH180-AUDIT.md` ABSENT at start+end;
  PUSH180 record commit not yet HEAD (PUSH180 may land note, HEAD still 8f7c5182);
  PUSH179 audit PRESENT and its record commit is HEAD (HEAD
  8f7c5182 is PUSH179 record), so a PUSH180 bundle may
  advance HEAD beyond 8f7c5182 (PUSH180 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (8f7c5182, 8f8701d6, edfd9223, a98e535f, af53e403, ee07a9ba, 32c1a8d8, 43107844, d658c63b, d4e3dd06 + full forms).
  PUSH179 may land note carried for continuity (superseded, landed as HEAD 8f7c5182).
  PUSH178 may land note carried for continuity (superseded, landed as parent 8f8701d6).

## Harness / seed / cleanup

`scripts/test-assets100.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8238333952`, ASSETS99 start
8245518336 delta -7184384 + arithmetic 8238333952-8245518336=-7184384,
ASSETS99 end 8241876992 delta -3543040 + arithmetic 8238333952-8241876992=-3543040,
gate 7441920000 + margin 796413952 + arithmetic
8238333952-7441920000=796413952 + PASS, end DF 8232910848 delta
-5423104 + arithmetic 8232910848-8238333952=-5423104 + end margin
790990848 + arithmetic 8232910848-7441920000=790990848,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 8f7c5182865b59b64c8642c014e6b6817e86bc23 full
HEAD token + 8f7c5182 token + 8f7c518 token +
8f8701d67909d456afa73c868cc72b939420fab1 full parent/PUSH178 token + 8f8701d6 token + 8f8701d token +
edfd92234d65c254de5f243a84cb297ac6d8d1f9 full grandparent/PUSH177 token + edfd9223 token + edfd922 token +
a98e535f2469e7af21b3d5e37414e3c68392b586 full token + a98e535f token +
43107844183c2db253e5dc80dbba13461bbedc7f full token + 43107844 token,
PUSH180 may land note + PUSH179 may land note + PUSH178 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE99-AUDIT.md` PRESENT token,
`STATUS87-AUDIT.md` ABSENT token,
`STATUS86-AUDIT.md` PRESENT token,
`ASSETS99-AUDIT.md` PRESENT token,
`PUSH180-AUDIT.md` ABSENT token,
`PUSH179-AUDIT.md` PRESENT token,
`PUSH178-AUDIT.md` PRESENT token,
`PUSH177-AUDIT.md` PRESENT token,
`PUSH176-AUDIT.md` PRESENT token,
`PUSH175-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.298/16.802/15.302 + 15.271/16.775/15.275 + 15.258/16.762/15.262 + 15.244/16.749/15.248 + 15.228/16.732/15.232 + 15.218/16.722/15.222 + 15.206/16.710/15.210 + 15.199/16.703/15.203 + 15.181/16.685/15.185 + 15.173/16.677/15.177 + 15.157/16.661/15.161 + 15.144/16.648/15.148,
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

- Normal: PASS rc0 (`logs/phase-assets100-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets100/seed-audit.md`, df
  token flipped `DF_FREE 8238333952`->`DF_FREE 8238333953`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets100-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets100-harness-postclean.log`), seed FAIL
  (`logs/phase-assets100-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets100-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets100.py`,
`logs/phase-assets100-*.log`.
