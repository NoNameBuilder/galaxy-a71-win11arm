# ASSETS60 audit — disk + out/ assets snapshot #60 (report only)

Lane ASSETS60. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets60/` (removed at end, verified absent).
Logs: `logs/phase-assets60-*.log`. Harness: `scripts/test-assets60.py`.

Sources read: `ASSETS59-AUDIT.md` (DF 8516841472 start / 8519208960 end,
margin +1074921472 start / +1077288960 end,
HEAD 4b9aa4e6 at its end snapshot, parent a1ac6c99,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD, PUSH143 absent then,
PUSH142 PRESENT then),
`TMPIMAGE52-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried, probe DF 8513777664),
`STATUS56-AUDIT.md` sibling snapshot-or-absent (ABSENT at start snapshot,
PRESENT at end snapshot this lane — volatile, landed during lane).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets60-snapshot.log`, rc0, scratch
`tmp/phase-assets60/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets60-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets60-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:57:19+02:00 start,
2026-12-12T03:57:22+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS59; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets60-snapshot.log`):
DF_FREE 8511623168

Arithmetic: 8511623168-8516841472=-5218304
Arithmetic: 8511623168-8519208960=-7585792
Arithmetic: 8511623168-8513777664=-2154496
Arithmetic: 8511623168-8518135808=-6512640
Arithmetic: 8511623168-8523534336=-11911168
Arithmetic: 8511623168-8523255808=-11632640
Arithmetic: 8511623168-8520462336=-8839168
Arithmetic: 8511623168-8520306688=-8683520
Arithmetic: 8511623168-8520482816=-8859648
Arithmetic: 8511623168-7441920000=1069703168
Arithmetic: 8510844928-8511623168=-778240
Arithmetic: 8510844928-7441920000=1068924928
Arithmetic: 8510844928-8516841472=-5996544
Arithmetic: 8510844928-8519208960=-8364032
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS60 now (start snapshot) | 8511623168 | — |
| ASSETS59 start baseline | 8516841472 | -5218304 |
| ASSETS59 end baseline | 8519208960 | -7585792 |
| TMPIMAGE52 probe baseline | 8513777664 | -2154496 |
| TMPIMAGE51 probe baseline | 8518135808 | -6512640 |
| TMPIMAGE50 probe baseline | 8523534336 | -11911168 |
| STATUS55 live baseline | 8523255808 | -11632640 |
| STATUS55 end baseline | 8520462336 | -8839168 |
| ASSETS58 start baseline | 8520306688 | -8683520 |
| ASSETS58 end baseline | 8520482816 | -8859648 |
| Build gate | 7441920000 | +1069703168 margin now |

Gate verdict: live free 8511623168 B ≥ 7441920000 B build gate — PASS,
margin +1069703168 B. Vs ASSETS59 start 8516841472: -5218304 B
(margin +1074921472 at its start); vs ASSETS59 end 8519208960:
-7585792 B (margin +1077288960 at its end); vs TMPIMAGE52 probe
8513777664: -2154496 B (margin +1071857664 at its probe); vs
TMPIMAGE51 probe 8518135808: -6512640 B (margin +1076215808 at its probe);
vs TMPIMAGE50 probe 8523534336: -11911168 B (margin +1081614336 at its probe);
vs STATUS55 live 8523255808: -11632640 B (margin +1081335808 at its live); vs
STATUS55 end 8520462336: -8839168 B (margin +1078542336 at its end);
vs ASSETS58 start 8520306688: -8683520 B (margin +1078386688 at its start);
vs ASSETS58 end 8520482816: -8859648 B (margin +1078562816 at its end).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8511623168 -> 8510844928 -778240 B, still PASS
margin +1068924928 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
this lane snapshots sit in same band — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets60-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS59 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS59 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS59 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE52/STATUS56 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS59).

Live names at start snapshot (exact, `logs/phase-assets60-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS59/TMPIMAGE52. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets60-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS59 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE52,
now (2026-12-12T03:57+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE52/ASSETS59, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE52 probe 16.506/18.010/16.510h remaining;
at TMPIMAGE51 probe 16.534/18.038/16.538h remaining;
at this lane start 16.488/17.992/16.492h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE52 sibling (this lane — present at start+end):
`TMPIMAGE52-AUDIT.md` PRESENT at start+end snapshots (18255 B stat).
Tokens carried: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings TODAY 2026-12-12 20:26/21:56 +02:00 above,
`STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8513777664 margin +1071857664,
hours 16.506/18.010/16.510 at its probe.

STATUS56 sibling (this lane — absent at start, present at end):
`STATUS56-AUDIT.md` ABSENT at start snapshot /
`STATUS56-AUDIT.md` PRESENT at end snapshot (48484 B stat).
Tokens carried: HEAD 4b9aa4e6 at its freeze (carried below).

TMPIMAGE51 sibling:
`TMPIMAGE51-AUDIT.md` PRESENT at start+end snapshots (18291 B).
Tokens from TMPIMAGE51: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8518135808 margin +1076215808.

STATUS55 sibling:
`STATUS55-AUDIT.md` PRESENT at start+end snapshots (46622 B).
Tokens from STATUS55: live DF 8523255808 margin +1081335808,
end DF 8520462336 margin +1078542336.

`ASSETS59-AUDIT.md` PRESENT at start+end snapshots (15864 B).
`ASSETS58-AUDIT.md` PRESENT at start+end snapshots (19315 B).
`PUSH144-AUDIT.md` ABSENT at start+end snapshots.
`PUSH143-AUDIT.md` PRESENT at start+end snapshots (3824 B).
`PUSH142-AUDIT.md` PRESENT at start+end snapshots (3808 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS59 recorded HEAD 4b9aa4e6 at its
  end snapshot (token 4b9aa4e6, full
  4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26, parent a1ac6c99).
- Recorded start snapshot (`logs/phase-assets60-snapshot.log`):
  HEAD_SHORT 4b9aa4e, token 4b9aa4e6, HEAD_FULL
  `4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` (token 4b9aa4e6),
  parent
  `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` (token a1ac6c99),
  grandparent
  `8544b4bd45734b124bad122a0ddce7279c72b3f9` (token 8544b4bd),
  subject
  `work: push142 record, status53, release44, health73, assets55, tmpimage46`.
- Recorded end snapshot (`logs/phase-assets60-snapshot-end.log`):
  HEAD_SHORT 4b9aa4e, token 4b9aa4e6, HEAD_FULL
  `4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` (token 4b9aa4e6),
  parent
  `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` (token a1ac6c99),
  grandparent
  `8544b4bd45734b124bad122a0ddce7279c72b3f9` (token 8544b4bd),
  subject
  `work: push142 record, status53, release44, health73, assets55, tmpimage46`.
  HEAD unchanged between start and end snapshots (4b9aa4e6 both).
- HEAD actual: 4b9aa4e6 at start snapshot and 4b9aa4e6 at end snapshot —
  start full 4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26 verified above;
  end full 4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26 verified above;
  briefed token 4b9aa4e6 is HEAD at start+end (token 4b9aa4e6,
  HEADshort-as-found token 4b9aa4e);
  tokens 4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26, 4b9aa4e6, 4b9aa4e carried;
  `PUSH144-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH143-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE52-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS56-AUDIT.md` ABSENT at start snapshot /
  `STATUS56-AUDIT.md` PRESENT at end snapshot.
- PUSH144 may land note: HEAD unchanged during snapshots (4b9aa4e6 both);
  PUSH144 may land note — a PUSH144 bundle recording PUSH143 (3824 B
  PRESENT) may land during/after this lane and advance HEAD beyond
  4b9aa4e6. Live HEAD is printed snapshot-only by the harness, not
  hard-asserted (volatile under concurrent push lanes). Tokens carried
  above (4b9aa4e6, 4b9aa4e, a1ac6c99, 8544b4bd + full forms).
  PUSH143 may land note carried for continuity (PUSH143 audit PRESENT,
  not yet committed at HEAD 4b9aa4e6).
  PUSH142 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets60.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8511623168`, ASSETS59 start
8516841472 delta -5218304 + arithmetic 8511623168-8516841472=-5218304,
ASSETS59 end 8519208960 delta -7585792 + arithmetic
8511623168-8519208960=-7585792,
gate 7441920000 + margin 1069703168 + arithmetic
8511623168-7441920000=1069703168 + PASS, end DF 8510844928 delta
-778240 + arithmetic 8510844928-8511623168=-778240 + end margin
1068924928 + arithmetic 8510844928-7441920000=1068924928,
TMPIMAGE52 probe 8513777664 delta -2154496 + margin 1071857664,
TMPIMAGE51 probe 8518135808 delta -6512640 + margin 1076215808,
STATUS55 live 8523255808 delta -11632640 + margin 1081335808,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26 full
HEAD token + 4b9aa4e6 token + 4b9aa4e token +
a1ac6c99b64872cabd0f8de4dc9bfa31a1553161 full parent token +
a1ac6c99 token + 8544b4bd token +
PUSH144 may land note + PUSH143 may land note + PUSH142 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE52-AUDIT.md` PRESENT token,
`STATUS56-AUDIT.md` PRESENT token + `STATUS56-AUDIT.md` ABSENT token,
`TMPIMAGE51-AUDIT.md` PRESENT token,
`ASSETS59-AUDIT.md` PRESENT token,
`PUSH144-AUDIT.md` ABSENT token,
`PUSH143-AUDIT.md` PRESENT token,
`PUSH142-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.534/18.038/16.538 +
16.506/18.010/16.510 + 16.488/17.992/16.492,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE52/STATUS56/
PUSH143/PUSH144 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets60-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets60/seed-audit.md`, df
  token flipped `DF_FREE 8511623168`->`DF_FREE 8511623169`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets60-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets60-harness-postclean.log`), seed FAIL
  (`logs/phase-assets60-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets60-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets60.py`,
`logs/phase-assets60-*.log`.
