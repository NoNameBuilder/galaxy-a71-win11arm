# FEEDRESTORE7 audit — revert sweet board schema_version + expected-name feed symlink (lane FEEDRESTORE7)

FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE
BOARD_EDIT=1
SYMLINK_CREATED=1
FETCH_ATTEMPT=0

Caps: NO EMULATION/QEMU ever, NO builds, NO fetch, NO config repoint.
Python verification only (`nice -n 10`, ≤60s/run).
`/home/signalss/a71/uefi` COPY-ONLY sentinel.
Scratch ONLY `tmp/phase-feedrestore7/` (deleted at end, verified absent).
Coordinator approval scoped: (1) revert ONLY the `schema_version=2`
line in `/home/signalss/a71/UniXNU-sweet/board.toml` (inverse of
FEEDRESTORE5 edit); (2) create symlink
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` ->
`mu_basecore-89034cbb`. Clones KEPT.
Deliver ONLY: this audit, `scripts/test-feedrestore7.py`,
`logs/phase-feedrestore7-*.log`.

Prior audits read: FEEDRESTORE6-AUDIT.md (P1 STOP-NOT-UNIQUE sm8550/mychip
only, board sha `c9b5e82d…` still schema2-broken, revert spec verified),
FEEDDECIDE-AUDIT.md (OPTION B symlink spec + census 46 files/90 lines
hardcode `8f10084c` path), FEEDRESTORE5-AUDIT.md (original edit:
`schema_version=2` before `[board]`, sha `e2485a67…`→`c9b5e82d…`),
GENFW2-AUDIT.md (GenFw production spec state: feed `bin/GenFw` ABSENT,
spec recorded, no build this lane).

## Gates G1–G4 (STOP NEGATIVE any fail) — all PASS before edit

Log: `logs/phase-feedrestore7-gates.log`.

### G1 board.toml — PASS

Path `/home/signalss/a71/UniXNU-sweet/board.toml`, size 991 B,
sha256 `c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c`
(prefix `c9b5e82d`). `schema_version = 2` present exactly once
(count 1, line 2).
Revert lines from FEEDRESTORE6 audit match file verbatim — top lines:
```
# Platform-stage device port. Read NOTES.md before building a phone image.
schema_version = 2
[board]
name = "sweet"
soc = "SM7150"
description = "Xiaomi Redmi Note 10 Pro"
kit = "sweet"
```
FEEDRESTORE6 exact revert spec quoted: "remove only line 2,
`schema_version = 2`, from `/home/signalss/a71/UniXNU-sweet/board.toml`
→ size 972, sha256
`e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191`
(reconstruction match True)."

### G2 symlink path absent, target dir — PASS

`mu_basecore-8f10084c` ABSENT pre-edit: `lexists=False`,
`exists=False`. Target `mu_basecore-89034cbb` IS dir
(`is_dir=True`) in `/home/signalss/a71/UniXNU/out/feeds`.

### G3 sentinel before — PASS

`/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw`
size 335744 B, sha256
`2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd`
(prefix `2055ecdee465e3e4`). COPY-ONLY.

### G4 disk — PASS

`shutil.disk_usage(/home/signalss/a71)` free `8678998016` B
≥ `1000000000` PASS.

## REVERT — board.toml ONLY schema_version line

Log: `logs/phase-feedrestore7-apply.log`. Python exact-line removal
(`schema_version = 2` only, count asserted 1 before, 0 after):
- before sha256 `c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c` size 991
- after sha256 `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972

After sha matches expected-original prefix `e2485a67` (full match).
No mismatch headline. No other board change.

## SYMLINK — expected-name -> found dir

`os.symlink("mu_basecore-89034cbb", expected_abs_path)` relative target
(portable within feeds dir), expected path
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`.
- `os.readlink` == `mu_basecore-89034cbb`
- readlink target token: `mu_basecore-89034cbb`
- symlink present: `lexists=True exists=True is_dir=True`
- realpath `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`

This is FEEDDECIDE OPTION B. Census context: 46 files/90 lines
hardcode `8f10084c` path (FEEDDECIDE-AUDIT.md §2/§3) — symlink keeps
all those paths valid, zero config change.

## VERIFY — via expected (symlink) path

Log: `logs/phase-feedrestore7-apply.log`.
- HEAD via symlink path == `cfb93724a06ff86ff5ba971413368a7809ee42a5`
  (`.git/HEAD` read via expected dir).
- GenFw bin via expected path: `BaseTools/Source/C/bin` ABSENT
  (no `bin/` dir in `Source/C` listdir), `bin/GenFw` ABSENT — as
  expected per GENFW2 (snapshot-or-absent; production spec owned by
  GENFW2 lane, not executed here). Wrapper via expected path present
  43 B (`BaseTools/BinWrappers/PosixLike/GenFw`).
- Gate3A via expected path (present through symlink into found tree):
  `FfsInfStatement.py` (56034 B) `Trying to apply common rule` line 620,
  `Packing binaries from inf file` line 519;
  `Section.py` (6664 B) `is not same with file type` line 134.
- Sentinel after == before: sha256 prefix `2055ecdee465e3e4` PASS
  (full `2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd`).
- Board sha-prefix token as found after: `e2485a67`.

## STATE

Name gate satisfied: `mu_basecore-8f10084c` path now resolves (via
relative symlink to `mu_basecore-89034cbb` at HEAD
`cfb93724a06ff86ff5ba971413368a7809ee42a5`), board reverted to
schema1 sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191`.
Builds STILL blocked: GenFw binary `BaseTools/Source/C/bin/GenFw`
absent in feed (GENFW2 lane owns spec) — no build approval implied.
No fetch, no config repoint, no builds. Both clones KEPT.

## Harness

`scripts/test-feedrestore7.py` (stdlib, bounded python reads ≤512KB/file):
tokens (readlink target token `mu_basecore-89034cbb`, board sha-prefix
token `e2485a67`, board before full sha, after full sha, verdict,
`BOARD_EDIT=1`, `SYMLINK_CREATED=1`, sentinel full sha, HEAD
`cfb93724a06ff86ff5ba971413368a7809ee42a5`, `schema_version = 2`
removed-line token, Gate3A tokens) plus live checks: board sha ==
after sha + size 972 + `schema_version` count 0, readlink ==
`mu_basecore-89034cbb`, expected path `is_dir`, HEAD via expected ==
commit, GenFw bin ABSENT via expected, wrapper present 43 B,
Gate3A tokens via expected, sentinel sha, disk ≥1000000000.
`--seed`: flips target token `mu_basecore-89034cbb` →
`mu_basecore-89034cbX` in a tmp audit copy under
`tmp/phase-feedrestore7/`; seeded verify must FAIL rc1, production
audit untouched (sha256 before/after), seed copy removed by harness.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-feedrestore7.py` | PASS rc0 | `logs/phase-feedrestore7-harness.log` |
| `nice -n 10 python3 scripts/test-feedrestore7.py --seed` | FAIL rc1 expected | `logs/phase-feedrestore7-seed.log` |
| post-cleanup harness | PASS rc0 | `logs/phase-feedrestore7-harness-postclean.log` |
| post-cleanup `--seed` | FAIL rc1 expected | `logs/phase-feedrestore7-seed-postclean.log` |

Cleanup: `tmp/phase-feedrestore7/` deleted, verified absent
(`logs/phase-feedrestore7-cleanup.log`). Both clones KEPT.
Symlink + reverted board KEPT (post-cleanup rerun PASS relies on them).
