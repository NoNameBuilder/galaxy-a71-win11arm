# ASSETS8 audit — disk + out/ assets snapshot post-FD12BUILD (report only)

Lane ASSETS8. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets8/` (removed at end, verified absent).
Logs: `logs/phase-assets8-*.log`. Harness: `scripts/test-assets8.py`.

Sources read: `ASSETS7-AUDIT.md` (DF start 7927463936 → end
7958781952, 14 imgs start+end, r09rev PRESENT, boot12-fd12 absent,
`tmp/phase-fd12build` PRESENT 934130335 B at its one du,
`FD12BUILD-AUDIT.md` ABSENT then), `FD12BUILD-AUDIT.md` (BUILD PASS,
packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256
`5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`,
full FD11 stack, scratch deleted at end verified absent),
`STATUS11-AUDIT.md` (disk 8964366336, margin +1522446336, 15 imgs
incl. r09rev+boot12-fd12 present at its snapshot).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets8-snapshot.log`, rc0), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets8-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets8-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (r09rev/boot12-fd12 sizes).

## 1. Disk free — now vs ASSETS7/STATUS11; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets8-snapshot.log`):
DF_FREE 8948649984

Arithmetic: 8948649984-7927463936=1021186048
Arithmetic: 8948649984-7958781952=989868032
Arithmetic: 8948649984-8964366336=-15716352
Arithmetic: 8948649984-7441920000=1506729984
Arithmetic: 8948203520-8948649984=-446464
Arithmetic: 8948203520-7441920000=1506283520

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS8 now (start snapshot) | 8948649984 | — |
| ASSETS7 start baseline | 7927463936 | +1021186048 |
| ASSETS7 end baseline | 7958781952 | +989868032 |
| STATUS11 baseline | 8964366336 | -15716352 |
| Build gate | 7441920000 | +1506729984 margin now |

Gate verdict: live free 8948649984 B ≥ 7441920000 B build gate — PASS,
margin +1506729984 B. Free rebounded +989868032 B vs ASSETS7 end
(free fell then with FD12BUILD scratch 934130335 B present per
ASSETS7 §4; that scratch is ABSENT now §3 — FD12BUILD cleaned —
plus other concurrent lanes; no per-lane attribution beyond recorded
snapshots). Vs STATUS11 8964366336: -15716352 B (volatile band).
End snapshot (`logs/phase-assets8-snapshot-end.log`): DF_FREE
8948203520 (start→end -446464 B, still PASS margin +1506283520 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets8-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS7 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD-AUDIT (no hash this lane). Landed since
  ASSETS7 (absent then, boot12-fd12-absent token there).
- End snapshot: still IMG_COUNT 15, same names, r09rev+boot12-fd12
  both size 1564672.

Census verdict: 15 names at start and end, +1 vs ASSETS7 14
(boot12-fd12 landed per FD12BUILD, r09rev retained), as expected
post-FD12BUILD (15).

## 3. FD12BUILD scratch — absent confirm (cleaned)

- `tmp/phase-fd12build` ABSENT at start snapshot
  (lexists=False, `logs/phase-assets8-snapshot.log`:
  FD12BUILD_SCRATCH_ABSENT True) and at end snapshot
  (lexists=False, `logs/phase-assets8-snapshot-end.log`).
  Token: `tmp/phase-fd12build` ABSENT, fd12build-scratch-absent.
  Confirms FD12BUILD cleaned its scratch (934130335 B present at
  ASSETS7; FD12BUILD-AUDIT §Cleanup deleted+verified absent).
- `FD12BUILD-AUDIT.md` PRESENT at start+end snapshots
  (token: `FD12BUILD-AUDIT.md` PRESENT) — BUILD PASS tokens §2
  above; img sha 5b82dc20 full token carried from it.

## 4. Feeds live — `out/feeds` names, readlink, mu du

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS7).

Live names at start snapshot (exact, `logs/phase-assets8-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS7/STATUS11. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets8-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS7 du 356787644 B: +0 B unchanged. No du taken on the
8f10084c symlink (target is the same tree; dereferencing would
double-count).

## Harness / seed / cleanup

`scripts/test-assets8.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8948649984`, ASSETS7 start
7927463936 delta 1021186048 + arithmetic, ASSETS7 end 7958781952
delta 989868032 + arithmetic, STATUS11 8964366336 delta -15716352 +
arithmetic, gate 7441920000 + margin 1506729984 + gate arithmetic +
PASS, end DF 8948203520 delta -446464 + arithmetic 8948203520-8948649984=-446464
+ end margin 1506283520, mu du 356787644 delta-0 arithmetic
356787644-356787644=0, ASSETS7 scratch 934130335 carried token,
1564672 size token, 5b82dc20 audit token + boot12-fd12 full sha,
r09rev full sha carried, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12-fd12 PRESENT tokens,
`tmp/phase-fd12build` ABSENT + fd12build-scratch-absent tokens,
`FD12BUILD-AUDIT.md` PRESENT token), live checks (live img set ==
snapshot-15, r09rev+boot12-fd12 stat sizes ==1564672 listdir+stat
only, fd12build scratch absent live, mu dir-not-link, 8f10084c
symlink readlink==mu_basecore-89034cbb, feeds count 2). Live DF
printed snapshot-only (`DF_FREE_LIVE`), not hard-asserted vs
snapshot (DF volatile).

- Normal: PASS rc0 (`logs/phase-assets8-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets8/seed-audit.md`, df
  token flipped `DF_FREE 8948649984`->`DF_FREE 8948649985`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets8-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets8-harness-postclean.log`), seed FAIL
  (`logs/phase-assets8-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets8-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets8.py`,
`logs/phase-assets8-*.log`.
