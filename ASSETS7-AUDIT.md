# ASSETS7 audit — disk + out/ assets snapshot post-R09FD4 (report only)

Lane ASSETS7. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets7/` (removed at end, verified absent).
Git read-only `rev-parse` in clones `/home/signalss/a71/UniXNU` and
`/home/signalss/a71/UniXNU-sweet` (recorded below). Logs:
`logs/phase-assets7-*.log`. Harness: `scripts/test-assets7.py`.

Sources read: `ASSETS6-AUDIT.md` (DF 9010442240 margin +1568522240,
feeds 2, r09rev ABSENT then, 13 imgs),
`R09FD4-AUDIT.md` (img 1564672 B sha
`10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`
full, FD in build scratch then deleted),
`FD12BUILD` sibling snapshot-or-absent (`FD12BUILD-AUDIT.md` absent at
this lane's snapshots; build scratch `tmp/phase-fd12build` exists
ACTIVE-HEAVY — size snapshot only, no touch beyond ONE du).

Method order: (1) python `os.listdir`+`statvfs`+readlink+read-only git
`rev-parse` snapshot at lane start
(`logs/phase-assets7-snapshot.log`, rc0), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets7-du.log`, rc0, timeout not hit) and ONE
`nice -n 10 timeout 60 du -sb` on `tmp/phase-fd12build`
(`logs/phase-assets7-du-fd12build.log`, rc0, timeout not hit),
(3) end listdir re-check (`logs/phase-assets7-snapshot-end.log`, rc0).
No recursive walks by python, no hashing, no other du this lane;
`out/` via listdir only.

## 1. Disk free — now vs ASSETS6; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets7-snapshot.log`):
DF_FREE 7927463936

Arithmetic: 7927463936-9010442240=-1082978304
Arithmetic: 7927463936-7441920000=485543936
Arithmetic: 7958781952-7927463936=31318016

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS7 now (start snapshot) | 7927463936 | — |
| ASSETS6 baseline | 9010442240 | -1082978304 |
| Build gate | 7441920000 | +485543936 margin now |

Gate verdict: live free 7927463936 B ≥ 7441920000 B build gate — PASS,
margin +485543936 B. Free fell 1082978304 B since ASSETS6 (concurrent
heavy FD12BUILD scratch present §4 — `tmp/phase-fd12build` 934130335 B
at its one du — plus other concurrent lanes; no per-lane attribution
beyond recorded du/snapshots). End snapshot
(`logs/phase-assets7-snapshot-end.log`): DF_FREE 7958781952
(start→end +31318016 B, still PASS; DF volatile per DISKGUARD2,
re-measure live before any build).

## 2. Feeds live — `out/feeds` names, symlink, mu du

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS5/
DISKGUARD2/TMPRM4/ASSETS6).

Live names at start snapshot (exact, `logs/phase-assets7-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS6. End snapshot feeds identical
  (2 names, same readlink).

mu du (ONE run only, `logs/phase-assets7-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Vs ASSETS6 du 354428109 B: +2359535 B
(356787644-354428109=2359535). Vs DISKGUARD2 pre-reclaim/pre-GenFw
336274761 B: +20512883 B
(356787644-336274761=20512883; GenFw artifacts growth token — includes
GenFw make artifacts per GENFW3: `BaseTools/Source/C/bin/GenFw`
335784 B plus sibling C tools/objects; GenFw size token 335784 from
R09FD4 gate, unchanged). No du taken on the 8f10084c symlink (target
is the same tree; dereferencing would double-count).

## 3. Img census — `out/*.img` names only (start+end listdir)

Live `out/` listdir at start: 26 entries, 14 `.img` names
(`logs/phase-assets7-snapshot.log`).

Img names (sorted, start snapshot):
`Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`,
`Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`,
`Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`,
`Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`,
`Mu-a71-boot11.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`,
`a71-esp-rehearsal.img`, `a71-winpe.img`.

- `Mu-a71-boot-r09rev.img` PRESENT at snapshot — 1564672 B sha256
  `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`
  per R09FD4-AUDIT (1564672 token; size/sha by-name from R09FD4, this
  lane listdir-only names, no hash). Count 14 = ASSETS6 13 + r09rev,
  as expected post-R09FD4.
- `Mu-a71-boot12-fd12.img` ABSENT at start snapshot
  (`boot12-fd12-absent`). FD12BUILD in flight: no fd12 img landed yet.
- End snapshot (`logs/phase-assets7-snapshot-end.log`): still 14 img
  names, r09rev still present, `Mu-a71-boot12-fd12.img` ABSENT
  (`boot12-fd12-absent`) at end snapshot too. No landing claimed
  beyond those two snapshots; harness tolerates a later landing
  (live set == snapshot-14 or snapshot-14+boot12-fd12).

Census verdict: 14 names at start and end, +1 vs ASSETS6 13 (r09rev
landed per R09FD4), boot12-fd12 absent at both snapshots this lane
(FD12BUILD snapshot-or-absent).

## 4. FD12BUILD sibling — scratch existence/size-token only

- `tmp/phase-fd12build` PRESENT at start snapshot (lexists=True
  isdir=True, `logs/phase-assets7-snapshot.log`) and at end snapshot
  (lexists=True, `logs/phase-assets7-snapshot-end.log`) — ACTIVE-HEAVY
  sibling build scratch, size snapshot only, no touch beyond the one
  du below (no listdir/walk by python this lane).
- ONE du (`logs/phase-assets7-du-fd12build.log`): `934130335
  tmp/phase-fd12build`, rc=0, timeout 60 not hit. Size token as found:
  934130335 (volatile/active — sibling may grow/shrink after).
- `FD12BUILD-AUDIT.md` ABSENT at start and end snapshots
  (snapshot-or-absent, FD12BUILD in flight) — no FD12 sha/desc/img
  outcome claimed from it.

## 5. Clone HEADs (read-only rev-parse, start snapshot)

- UniXNU `/home/signalss/a71/UniXNU` HEAD short: `7b12379` rc0;
  full `7b1237932be1c66c85b39ddb702e1473deb1cc3b` — matches ASSETS6.
- Sweet `/home/signalss/a71/UniXNU-sweet` HEAD short: `d3dd6fd` rc0;
  full `d3dd6fdf9e889f08b2564d92f7fef5b5c913263e` — matches ASSETS6.
(`logs/phase-assets7-snapshot.log`.)

## Harness / seed / cleanup

`scripts/test-assets7.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 7927463936`, ASSETS6
9010442240, delta -1082978304, gate 7441920000 + margin 485543936 +
gate arithmetic strings, end DF 7958781952 delta 31318016, mu du
356787644 vs ASSETS6 354428109 delta 2359535 vs 336274761 delta
20512883, GenFw 335784, r09rev 1564672 token + sha full, HEAD shorts
7b12379/d3dd6fd + fulls, feed names + symlink readlink token, each img
name, r09rev PRESENT token, `boot12-fd12-absent` token,
`tmp/phase-fd12build` present + 934130335 size token,
`FD12BUILD-AUDIT.md` ABSENT token), live checks (clones present, mu
dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, live
img set == snapshot-14-or-+boot12-fd12). Live DF/feeds/fd12 tokens
printed snapshot-only (`DF_FREE_LIVE`/`FEEDS_LIVE`/
`BOOT12FD12_LIVE_PRESENT`/`FD12BUILD_LIVE_PRESENT`), not hard-asserted
vs snapshot (DF volatile per DISKGUARD2; FD12BUILD active may land).

- Normal: PASS rc0 (`logs/phase-assets7-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets7/seed-audit.md`, df
  token flipped `DF_FREE 7927463936`->`DF_FREE 7927463937`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets7-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets7-harness-postclean.log`), seed FAIL
  (`logs/phase-assets7-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets7-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets7.py`,
`logs/phase-assets7-*.log`.
