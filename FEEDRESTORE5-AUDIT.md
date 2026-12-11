# FEEDRESTORE5 audit — schema2 board fix in sweet clone + ONE refetch (lane FEEDRESTORE5)

FEEDRESTORE5_VERDICT=STOP-NEGATIVE-FETCH-RC1
FETCH_ATTEMPT=1
FETCH_RC=1
BOARD_EDIT=1

Caps: NO EMULATION/QEMU ever, NO builds, NO config repoint, NO symlink.
Shell timeouts ≤1500s, `nice -n 10`. Python verification only.
`/home/signalss/a71/uefi` COPY-ONLY (sentinel recheck only).
Scratch ONLY `tmp/phase-feedrestore5/` (deleted at end, verified absent).
Coordinator approval scoped: edit ONLY
`/home/signalss/a71/UniXNU-sweet/board.toml` adding documented
`schema_version` form IF quoted in UniXNU clone docs/code; ONE
`./unixnu fetch -D ../UniXNU-sweet` in `/home/signalss/a71/UniXNU`.
Both clones KEPT. Deliver ONLY: this audit,
`scripts/test-feedrestore5.py`, `logs/phase-feedrestore5-*.log`.

Prior audits read: FEEDHASH-AUDIT.md (naming
`feeds.py:242-243` sha1(`{git}\n{revision}`)[:8]; schema2=commit else
ref=`release/202608`; `89034cbb`=https+`\n`+`release/202608` reproduced;
`8f10084c`=https+`\n`+full `cfb93724a06ff86ff5ba971413368a7809ee42a5`
reproduced; sweet board no `schema_version`; GenFw binary ABSENT
`BaseTools/Source/C/bin/GenFw` blocker note), FEEDRESTORE4-AUDIT.md
(found dir tokens + sentinel), FEEDTOML2-AUDIT.md (`feeds.toml` pin),
FD12SPEC3-AUDIT.md (Gate 3A).

## Pre-gates P1–P5 (STOP NEGATIVE any fail) — all PASS before edit

### P1 board.toml verbatim (sweet clone) — PASS, schema_version ABSENT before

Path `/home/signalss/a71/UniXNU-sweet/board.toml`, size 972 B,
sha256 before `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191`.
Full file verbatim (also `logs/phase-feedrestore5-gates.log`):
```
# Platform-stage device port. Read NOTES.md before building a phone image.
[board]
name = "sweet"
soc = "SM7150"
description = "Xiaomi Redmi Note 10 Pro"
kit = "sweet"

[kernel]
defconfig = "sweet_defconfig"
archives = [
  "build-corecrypto-14.py",
  "build-corecrypto-14.py --namespace",
  "build-arm-driver.py ArmDTPlatform",
  "build-arm-driver.py ArmCpu",
  "build-libpthread-kernel.py",
]

[payload]
volume = "SWEETESP"
size_mib = 96
loader = "firmware"
title = "sweet: UniXNU platform bring-up"
dram_size = "0xfcc00000"
panic_screen = false
kernel_args = ["-v", "serial=3", "debug=0x14e", "kt_fixed_zones=120", "cpus=1", "armcpu-self-ipi=1"]

[payload.adt]
tool = "scripts/make-sweet-adt.py"
owned_memory_size = "0x40000000"
cpu_regs = "0"
psci_method = "smc"

[port]
stage = "platform"
hardware_tested = false
# No firmware path, prelink target, userdata geometry or Apple identity has
# been qualified for this port. The upstream default full build is incomplete.
```
`schema_version` absent before edit: confirmed (`schema_version ABSENT=True`).

Documented schema2 form quoted verbatim in UniXNU clone (bounded grep
`schema` in `docs/building.md`/`scripts/unixnu/config.py`/
`scripts/unixnu/feeds.py`, plus `docs/**/*.md` `schema_version` census;
full lines in `logs/phase-feedrestore5-schema-doc.log`):
```
docs/reference/configuration.md:3: Format 2 uses `schema_version = 2` at the top of `board.toml`. Files without
docs/porting/migration.md:184: Add `schema_version = 2` before the first table. Merge the following fields
docs/porting/migration.md:189: schema_version = 2
docs/porting/device-repository.md:133: schema_version = 2
scripts/unixnu/config.py:131:         self.schema_version = self.raw_board.get('schema_version', 1)
scripts/unixnu/config.py:165:                 raise Error('schema_version = 2 needs [kernel] defconfig or a selected defconfig')
scripts/unixnu/feeds.py:242:     revision = (revision or entry.get('commit') or entry.get('ref', '')) if ctx.schema_version == 2 else entry.get('ref', '')
```
Exact key+value form and position: top-level line `schema_version = 2`
before the first table (i.e. before `[board]`, not inside `[board]`;
`config.py:131` reads it from the top-level raw board). Documented
verbatim, so the approved edit was permitted (no invented form).

### P2 root UniXNU feeds.toml mu_basecore pin — PASS

Live verbatim (`/home/signalss/a71/UniXNU/feeds.toml`):
```
feeds.toml:40: name = "edk2"
feeds.toml:41: kind = "refer"
feeds.toml:42: git = "https://github.com/microsoft/mu_basecore.git"
feeds.toml:43: ref = "release/202608"
feeds.toml:44: commit = "cfb93724a06ff86ff5ba971413368a7809ee42a5"
```
Matches FEEDHASH input (https URL + full commit
`cfb93724a06ff86ff5ba971413368a7809ee42a5`).

### P3 disk — PASS

Live python `shutil.disk_usage(/home/signalss/a71)`:
`free=8444231680` B. Arithmetic: `8444231680 >= 2000000000` PASS.

### P4 sentinel in-tree GenFw before — PASS

`/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw`
size 335744 B (≤10MB), sha256 prefix before = `2055ecdee465e3e4`
(full `2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd`).
COPY-ONLY recheck only; nothing written under `/home/signalss/a71/uefi`.

### P5 found dir before — PASS (recorded)

Found dir `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`
exists; `.git` present; read-only `git rev-parse HEAD` =
`cfb93724a06ff86ff5ba971413368a7809ee42a5` (rc0) == feeds.toml:44 commit.
GenFw paths in found dir: `BaseTools/Source/C/bin` ABSENT (no `bin/` dir);
`BaseTools/Source/C` listdir names only:
`['Common', 'GenCrc32', 'VfrCompile', 'Include', 'GenFfs', 'GenFv', 'GenStm', 'Makefiles', 'DevicePath', 'PyEfiCompressor', 'EfiRom', 'TianoCompress', 'GNUmakefile', 'GenFw', 'BrotliCompress', 'Makefile', 'VolInfo', 'GenSec', 'LzmaCompress']`
(`GenFw` there is the C source dir, not `bin/GenFw`).
Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` exists, size 43 B.

## EDIT — board.toml ONLY the quoted schema_version line

Python exact-match insert (anchor = first comment line + `[board]`,
count==1 asserted; `schema_version` absent before asserted). No other
board change. Single line inserted before the first table `[board]`:
```
schema_version = 2
```
Before/after (log `logs/phase-feedrestore5-edit.log`):
- before sha256 `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972
- after sha256 `c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c` size 991
- diff lines verbatim:
```
--- board.toml.before
+++ board.toml.after
@@ -1,4 +1,5 @@
 # Platform-stage device port. Read NOTES.md before building a phone image.
+schema_version = 2
 [board]
 name = "sweet"
 soc = "SM7150"
```
`schema_version = 2` count after = 1. Sweet board still has NO
`[board] soc_source` and NO `os_profile` (tokens absent live) — adding
those would be a board change beyond the approved single line, so not done.

## FETCH — ONE attempt, rc1 (STOP)

Exact form, cwd `/home/signalss/a71/UniXNU`, `timeout 1500 nice -n 10`:
```
cd /home/signalss/a71/UniXNU && timeout 1500 nice -n 10 ./unixnu fetch -D ../UniXNU-sweet
```
`FETCH_RC=1`. Full log: `logs/phase-feedrestore5-fetch.log`.
Tail-30 verbatim (entire log is these 2 lines + rc line):
```
unixnu: on Linux the kernel step uses the toolchain of scripts/linux/setup-toolchain.py; --skip-setup and seed-data-grow need macOS hdiutil
unixnu: schema_version = 2 requires [board] soc_source and os_profile
FETCH_RC=1
```
Cause (live code): schema2 load path requires both fields —
`scripts/unixnu/profiles.py:45: raise Error('schema_version = 2 requires [board] soc_source and os_profile')`
(via `scripts/unixnu/config.py:141-143` schema2 `profiles.load`).
The approved edit was ONLY the `schema_version = 2` line; supplying
`soc_source`/`os_profile` (and any profile/component migration) is a
further board change, NOT approved in this lane. Per spec rc≠0 STOP:
no second fetch, no further edit.

## VERIFY — fetch failed, so the rc0 verify does not pass

`mu_basecore-8f10084c` ABSENT in `/home/signalss/a71/UniXNU/out/feeds`
after the single fetch (dir token as found: ABSENT).
Live `out/feeds` names unchanged from FEEDRESTORE4:
`['AvailabilityVersions-1c8ff76f', 'IOStorageFamily-ad2e13e0', 'UniXNU-sm8550-common-3394c251', 'corecrypto-2023-5ef10490', 'libdispatch-50d3508d', 'libplatform-08d11127', 'libpthread-67dc7894', 'mu_basecore-89034cbb', 'xnu-0b4b910d']`
(`logs/phase-feedrestore5-verify.log`).
Headline: PIN-MISMATCH-REFETCH did not occur because fetch rc1 —
expected `mu_basecore-8f10084c` HEAD check is not applicable (dir absent);
found `mu_basecore-89034cbb` HEAD still
`cfb93724a06ff86ff5ba971413368a7809ee42a5` == feeds.toml commit.

GenFw state (honest): at expected `mu_basecore-8f10084c`,
`BaseTools/Source/C/bin/GenFw` ABSENT because the dir itself is absent
(`BaseTools/Source/C/bin` absent, wrapper absent). In found
`mu_basecore-89034cbb` (unchanged): `BaseTools/Source/C/bin/GenFw`
ABSENT (no `bin/` dir); wrapper `BaseTools/BinWrappers/PosixLike/GenFw`
present, 43 B, content `#!/usr/bin/env bash` + `. GenericShellWrapper`
(FEEDRESTORE4 tokens: wrapper exec present). The 8f dir does NOT exist,
so there is no 8f wrapper/bin to compare — same absent-bin state as found,
by absence of the whole tree. BaseTools-build spec NOT executed
(follow-up lane only).

Gate 3A (FD12SPEC3): at expected `mu_basecore-8f10084c` NOT satisfied
(dir absent; both GenFds files absent). In FOUND `mu_basecore-89034cbb`:
`BaseTools/Source/Python/GenFds/FfsInfStatement.py` present (56034 B) with
`Trying to apply common rule` at line 620 and
`Packing binaries from inf file` at line 519;
`BaseTools/Source/Python/GenFds/Section.py` present (6664 B) with
`is not same with file type` at line 134. Presence/emitter tokens pass in
found dir only; do not claim Gate 3A pass at expected path.

Sentinel after: sha256 prefix `2055ecdee465e3e4` == before. PASS
(full `2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd`).

## STATE

Board edit done (one documented line, sha after
`c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c`),
fetch rc1 STOP, expected feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` remains ABSENT.
Found feed is `mu_basecore-89034cbb` at correct commit `cfb93724…`.
Feed restored ≠ builds approved. No config repoint, no symlink.
Both clones KEPT (`/home/signalss/a71/UniXNU`, `/home/signalss/a71/UniXNU-sweet`).
Note: board.toml now carries `schema_version = 2` without
`soc_source`/`os_profile`, so any further `unixnu fetch` in this device
context will fail the same way until a coordinator approves the fuller
schema2 board migration (follow-up lane decision, not taken here).

## Harness

`scripts/test-feedrestore5.py` (stdlib, bounded python reads only): tokens
(`schema_version = 2` line token, `mu_basecore-8f10084c` ABSENT dir token
as found, verdict, fetch rc1 + `schema_version = 2 requires [board] soc_source and os_profile`
error line, board before/after sha256, feeds.toml pin + recomputed
`8f10084c`/`89034cbb` hashes, disk free `8444231680`, sentinel prefix
`2055ecdee465e3e4`, found HEAD + GenFw wrapper/bin + Gate3A tokens,
documented-form quotes). `--seed`: flips verdict token
`STOP-NEGATIVE-FETCH-RC1` → `STOP-NEGATIVE-FETCH-RC1X` in a tmp audit copy
under `tmp/phase-feedrestore5/`; seeded verify must FAIL rc1, production
audit untouched (sha before/after), seed copy removed by the harness.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-feedrestore5.py` | PASS rc0 | `logs/phase-feedrestore5-harness.log` |
| `nice -n 10 python3 scripts/test-feedrestore5.py --seed` | FAIL rc1 expected | `logs/phase-feedrestore5-seed.log` |
| post-cleanup harness | PASS rc0 | `logs/phase-feedrestore5-harness-postclean.log` |
| post-cleanup `--seed` | FAIL rc1 expected | `logs/phase-feedrestore5-seed-postclean.log` |

Cleanup: `tmp/phase-feedrestore5/` deleted, verified absent
(`logs/phase-feedrestore5-cleanup.log`). Both clones KEPT.
