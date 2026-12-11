# ASSETS6 audit — disk + out/ assets snapshot post TMPRM4/GENFW3 (report only)

Lane ASSETS6. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets6/` (removed at end, verified absent).
Git read-only `rev-parse` in clones `/home/signalss/a71/UniXNU` and
`/home/signalss/a71/UniXNU-sweet` (recorded below). Logs:
`logs/phase-assets6-*.log`. Harness: `scripts/test-assets6.py`.

Sources read: `ASSETS5-AUDIT.md` (DF 7835652096, feeds 9 pre-reclaim),
`TMPRM4-AUDIT.md` (deleted 347161698 B R1-R8, DF 9040936960 after,
feeds after `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`),
`DISKGUARD2-AUDIT.md` (feed sizes incl. mu_basecore-89034cbb
336274761 B BUILD-NEEDED), `GENFW3-AUDIT.md` (GenFw built in feed,
size 335784 B, `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, MAKE_RC=0).

Method order: (1) python `os.listdir`+`statvfs`+readlink+read-only git
`rev-parse` snapshot at lane start
(`logs/phase-assets6-snapshot.log`, rc0), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` only
(`logs/phase-assets6-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets6-snapshot-end.log`, rc0). No recursive
walks >depth2, no hashing, no other du this lane.

## 1. Disk free — now vs ASSETS5 and TMPRM4-after; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets6-snapshot.log`):
DF_FREE 9010442240

Arithmetic: 9010442240-7835652096=1174790144
Arithmetic: 9010442240-9040936960=-30494720
Arithmetic: 9010442240-7441920000=1568522240

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS6 now (start snapshot) | 9010442240 | — |
| ASSETS5 baseline | 7835652096 | +1174790144 |
| TMPRM4-after baseline | 9040936960 | -30494720 |
| Build gate | 7441920000 | +1568522240 margin now |

Gate verdict: live free 9010442240 B ≥ 7441920000 B build gate — PASS,
margin +1568522240 B. Free rose 1174790144 B since ASSETS5 (TMPRM4
deleted 347161698 B of R1-R8 feeds plus concurrent frees, per
TMPRM4-AUDIT) and fell 30494720 B since TMPRM4-after record
(concurrent lanes / GENFW3 make artifacts in feed §2; no per-lane
attribution beyond recorded du/snapshots). End snapshot
(`logs/phase-assets6-snapshot-end.log`): DF_FREE 9008926720
(start→end -1515520 B, still PASS; DF volatile per DISKGUARD2,
re-measure live before any build).

## 2. Feeds live — `out/feeds` names, symlink, mu du

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS5/
DISKGUARD2/TMPRM4).

Live names at start snapshot (exact, `logs/phase-assets6-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Matches TMPRM4-after expectation exactly: 8 deleted R1-R8 dirs
  (347161698 B total baseline) remain absent. End snapshot feeds
  identical (2 names, same symlink target implicit via listdir).

mu du (ONE run only, `logs/phase-assets6-du.log`):
`354428109<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Vs DISKGUARD2 pre-reclaim/pre-GenFw
336274761 B: +18153348 B
(354428109-336274761=18153348; includes GenFw make artifacts per
GENFW3: `BaseTools/Source/C/bin/GenFw` 335784 B plus sibling C tools
and objects built by the one documented make). No du taken on the
8f10084c symlink (target is the same tree; dereferencing would
double-count).

## 3. Img census — `out/*.img` names only (start snapshot)

Live `out/` listdir at start: 25 entries, 13 `.img` names
(`logs/phase-assets6-snapshot.log`).

Img names (sorted, start snapshot):
`Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`,
`Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`,
`Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`,
`Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12.img`,
`Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- Mu-a71-boot-r09rev.img ABSENT at snapshot — absent live at start.
- Note: R09FD4 in flight may land mid-lane/post-lane per lane spec;
  snapshot above is at lane start only. End snapshot
  (`logs/phase-assets6-snapshot-end.log`): still 13 img names,
  r09rev still absent at that check. No such landing is claimed
  beyond those two snapshots; harness tolerates a later landing
  (live set == snapshot-13 or snapshot-13+r09rev).

Census verdict: 13 names at start and end, unchanged vs ASSETS5 13,
r09rev absent at both snapshots this lane.

## 4. Clone HEADs (read-only rev-parse, start snapshot)

- UniXNU `/home/signalss/a71/UniXNU` HEAD short: `7b12379` rc0;
  full `7b1237932be1c66c85b39ddb702e1473deb1cc3b` — matches ASSETS5.
- Sweet `/home/signalss/a71/UniXNU-sweet` HEAD short: `d3dd6fd` rc0;
  full `d3dd6fdf9e889f08b2564d92f7fef5b5c913263e` — matches ASSETS5.
(`logs/phase-assets6-snapshot.log`.)

## Harness / seed / cleanup

`scripts/test-assets6.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 9010442240`, ASSETS5
7835652096, TMPRM4-after 9040936960, TMPRM4 deleted baseline
347161698, deltas 1174790144/-30494720, gate 7441920000 + margin
1568522240 + gate arithmetic strings, mu du 354428109 vs 336274761
delta 18153348, GenFw 335784, HEAD shorts 7b12379/d3dd6fd + fulls,
feed names + symlink readlink token, each img name, r09rev-absent-at-
snapshot token), live checks (clones present, mu dir-not-link,
8f10084c symlink readlink==mu_basecore-89034cbb, live img set ==
snapshot-13-or-+r09rev). Live DF/feeds printed snapshot-only
(`DF_FREE_LIVE`/`FEEDS_LIVE`/`R09REV_LIVE_PRESENT`), not hard-asserted
vs snapshot (DF volatile per DISKGUARD2; R09FD4 may land).

- Normal: PASS rc0 (`logs/phase-assets6-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets6/seed-audit.md`, df
  token flipped `DF_FREE 9010442240`->`DF_FREE 9010442241`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets6-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets6-harness-postclean.log`), seed FAIL
  (`logs/phase-assets6-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets6-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets6.py`,
`logs/phase-assets6-*.log`.
