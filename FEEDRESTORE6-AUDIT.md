# FEEDRESTORE6 audit — documented soc_source/os_profile for sweet + ONE refetch (lane FEEDRESTORE6)

FEEDRESTORE6_VERDICT=STOP-NEGATIVE-P1-NOT-UNIQUE
BOARD_EDIT=0
FETCH_ATTEMPT=0
FETCH_RC=NOT-ATTEMPTED

Caps: NO EMULATION/QEMU ever, NO builds, NO config repoint, NO symlink.
Shell timeouts ≤1500s, `nice -n 10`. Python verification only.
`/home/signalss/a71/uefi` COPY-ONLY sentinel recheck only.
Scratch ONLY `tmp/phase-feedrestore6/` (deleted at end, verified absent).
Coordinator approval scoped: edit ONLY
`/home/signalss/a71/UniXNU-sweet/board.toml` adding documented
`soc_source`/`os_profile` lines IF values are uniquely documented verbatim
in the UniXNU clone for SM7150-class boards; ONE
`./unixnu fetch -D ../UniXNU-sweet` in `/home/signalss/a71/UniXNU`.
Both clones KEPT. Deliver ONLY: this audit,
`scripts/test-feedrestore6.py`, `logs/phase-feedrestore6-*.log`.

Prior audits read: FEEDRESTORE5-AUDIT.md (board `schema_version = 2`
insert, sha `e2485a67…`→`c9b5e82d…`, fetch rc1 verbatim
`schema_version = 2 requires [board] soc_source and os_profile`, board now
BROKEN-schema2 without those fields), FEEDHASH-AUDIT.md (naming rule
`feeds.py:242-243` sha1(`{git}\n{revision}`)[:8]; schema2=commit →
`8f10084c`, schema1=ref → `89034cbb`), FEEDWEB4-AUDIT.md (sweet board
`name = "sweet"`, `soc = "SM7150"`, schema1-quoted board, sweet repo
`CrackerCat/UniXNU-sweet`).

## Pre-gates P1–P5

### P1 documented values — FAIL (not unique for SM7150/sweet) → STOP

Method (bounded, python only; full log
`logs/phase-feedrestore6-gates.log`): walk depth≤3 below each named root
over clone top dirs named only — `docs/`, `examples/` — plus unixnu tool
`.py` (`scripts/unixnu/*.py`) and root `unixnu` file; files >512KB skipped
(none skipped). Scanned 1431 files; `soc_source`/`os_profile` hits = 182,
every hit file+line verbatim in `logs/phase-feedrestore6-gates.log`
(lines prefixed `P1 HIT`, then repeated verbatim under
`P1 ALL HITS verbatim list:`). Most hits are the path placeholder
`out/<device>/<os_profile>/<config>/…`. Every assignment hit is quoted
below (`logs/phase-feedrestore6-p1census.log`, same bounded scope):

```
soc_source assignment hits=7
docs/porting/device-repository.md:138: soc_source = "sm8550"
docs/porting/migration.md:195: soc_source = "sm8550"
docs/porting/soc-support.md:101: soc_source = "mychip"
docs/zh/porting/device-repository.md:121: soc_source = "sm8550"
docs/zh/porting/migration.md:154: soc_source = "sm8550"
docs/zh/porting/soc-support.md:90: soc_source = "mychip"
examples/device/board.toml:7: soc_source = "sm8550"

os_profile assignment hits=11 (quoted-assignment values: 3 distinct)
docs/porting/arm64e.md:88: 2. Set `board.os_profile = "ipados-27.0.1-24A446"` in the device configuration, or pass
docs/porting/device-repository.md:139: os_profile = "ipados-17.7.11-21H461"
docs/porting/migration.md:196: os_profile = "ipados-17.7.11-21H461"
docs/porting/soc-support.md:102: os_profile = "<selected OS profile>"
docs/zh/porting/arm64e.md:71: 2. 在设备配置中设置 `board.os_profile = "ipados-27.0.1-24A446"`，或对单次运行给 `./unixnu` 传 `--os 27`。macOS 传 `--os macos-27`，并按 [macOS 配置](/zh/porting/macos)操作。
docs/zh/porting/device-repository.md:122: os_profile = "ipados-17.7.11-21H461"
docs/zh/porting/migration.md:155: os_profile = "ipados-17.7.11-21H461"
docs/zh/porting/soc-support.md:91: os_profile = "<selected OS profile>"
examples/device/board.toml:8: os_profile = "ipados-17.7.11-21H461"
examples/device/porting.toml:6: os_profile = "ipados-17.7.11-21H461"
scripts/unixnu/feeds.py:70:     os_profile = ctx.board.get('os', {}) if ctx.schema_version == 2 else {}
```

SM7150 census in the same bounded scope: SM7150 census hits=10, verbatim
in `logs/phase-feedrestore6-p1census.log`. None of the 10 lines contains
`soc_source` or `os_profile`; they are device-identity lines only, e.g.
`docs/devices/index.md:164: | [Redmi Note 10 Pro](/devices/models/sweet) | sweet | SM7150 | 2 |`
and `docs/devices/sweet.md:3: A community-maintained port for SM7150. …`.
No documented SM7150→`soc_source` mapping/enum exists in scope.

Definitions (bounded scope), verbatim:
```
docs/reference/configuration.md:50: | `board` | `soc_source` | Name of a pinned `kind = "soc"` source |
docs/reference/configuration.md:51: | `board` | `os_profile` | Directory under `profiles/os/` |
docs/porting/device-repository.md:187: | `soc_source` | Pinned source of kind `soc` in `feeds.toml` |
docs/porting/device-repository.md:188: | `os_profile` | Directory name under `UniXNU/profiles/os/` |
docs/building.md:230: | `--os VERSION` | OS profile for this run: `17`, `26`, `27`, `macos-27` or a `profiles/os` directory name. Default `board.os_profile`. |
scripts/unixnu/profiles.py:41:     soc_name, os_name = board.get('soc_source'), board.get('os_profile')
scripts/unixnu/profiles.py:45:         raise Error('schema_version = 2 requires [board] soc_source and os_profile')
scripts/unixnu/profiles.py:47:         raise Error('[board] os_profile must be a profile directory name')
scripts/unixnu/feeds.py:278:     entry = sources.get(('soc', name))
scripts/unixnu/feeds.py:287:         raise Error(f'feeds.toml needs a source with kind = "soc" and name = "{name}"')
scripts/unixnu/feeds.py:289:         raise Error(f'soc source {name} needs a pinned commit')
```

Context tying the only concrete pair to SM8550, not SM7150/sweet:
`examples/device/board.toml:6: soc = "SM8550"` directly above
`soc = "SM8550"` example lines 7-8; `docs/porting/device-repository.md:137: soc = "SM8550"`
above lines 138-139; `docs/porting/migration.md:185: This example selects SM8550 and iPadOS 17.7.11;`
above lines 195-196. The `ipados-27.0.1-24A446` line sits in the arm64e
procedure (`docs/porting/arm64e.md:83: SM8550 has no SME.` section context),
with no SM7150/sweet link. Sweet-specific doc:
`docs/devices/sweet.md:14: The separate zeroninevibedslop port targets iOS 16.7.16 / Darwin 22. … Follow each repository's own OS inputs and build path.`
— no `os_profile` directory name is given for sweet/CrackerCat.

Supplementary single-file/listdir enum checks (labelled SUPPLEMENTARY in
`logs/phase-feedrestore6-p1census.log`; not walks, for the options table):
root UniXNU `feeds.toml` (2454 B) contains 8 `[[source]]` entries, all
`kind = "refer"` — zero `kind = "soc"` sources, so no root
`('soc', <name>)` exists for `resolve_soc` to return;
`profiles/os` listdir = `ipados-17.7.11-21H461`, `ipados-26.5.2-23F84`,
`ipados-27.0.1-24A446`, `macos-27.3-26C5035r` (no iOS-16 profile name);
sweet clone root has no `feeds.toml`, no `local.toml`, no `porting.toml`.

Determination: `soc_source` for SM7150 is NOT uniquely documented (only
`sm8550` for SM8550 boards and placeholder `mychip`, whose template at
`docs/porting/soc-support.md:85-102` requires adding a pinned device
`feeds.toml` soc source — none exists root-side or sweet-side), and
`os_profile` for sweet is NOT uniquely documented (only the SM8550 pair
`ipados-17.7.11-21H461`, the arm64e `ipados-27.0.1-24A446`, placeholder
`"<selected OS profile>"`, and generically 17/26/27/macos-27/dir-name).
Per spec: values not uniquely documented → STOP, NO guessing. No board
edit, no fetch. Options for coordinator (no action taken):

| # | Option | Evidence / consequence |
|---|---|---|
| A | Coordinator names explicit `soc_source` + `os_profile`, and approves adding a pinned `kind = "soc"` source (device `feeds.toml`, per `soc-support.md:85-94` template) if needed | Any inserted name otherwise fails `feeds.py:287` (`feeds.toml needs a source with kind = "soc"…`); `os_profile` must be one existing `profiles/os` dir with `arm64`/`arm64e` profile (`profiles.py:49-52`) |
| B | Insert example pair verbatim `soc_source = "sm8550"` + `os_profile = "ipados-17.7.11-21H461"` | Documented only for SM8550 boards (above); mislabels SM7150 SoC source, and no `('soc','sm8550')` source exists in root/sweet feeds today → expect `resolve_soc` error, not a fetchable board |
| C | Insert `os_profile = "ipados-27.0.1-24A446"` (arm64e doc) | No SM7150/sweet link in scope; still needs a `soc_source` under A/B |
| D | Revert board to format 1 (remove `schema_version = 2` line) | Exact spec in STATE below; restores sha `e2485a67…` and ref-named fetch behaviour (`89034cbb`) |
| E | Leave board as-is (current BROKEN-schema2) | Any further schema2 `fetch` fails at `profiles.py:45` until A/D decided |

### P2 board.toml verbatim — PASS (sha c9b5e82d… as expected)

Path `/home/signalss/a71/UniXNU-sweet/board.toml`, size 991 B,
sha256 `c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c`.
`[board]` section lines verbatim:
```
[board]
name = "sweet"
soc = "SM7150"
description = "Xiaomi Redmi Note 10 Pro"
kit = "sweet"
```
Full file verbatim (`logs/phase-feedrestore6-gates.log`):
```
# Platform-stage device port. Read NOTES.md before building a phone image.
schema_version = 2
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
`soc_source` ABSENT and `os_profile` ABSENT in board before (and after:
no edit made). P2 PASS on sha/presence; board remains BROKEN-schema2.

### P3 disk — PASS

Gates live python `shutil.disk_usage(/home/signalss/a71)`:
`free=7644323840` B ≥ `2000000000` PASS
(`logs/phase-feedrestore6-gates.log`; after-check free `8098713600` B,
`logs/phase-feedrestore6-after.log`).

### P4 sentinel before — PASS

`/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw`
size 335744 B, sha256
`2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd`
(prefix `2055ecdee465e3e4`). COPY-ONLY; nothing written under
`/home/signalss/a71/uefi`.

### P5 8f10084c still absent before — PASS (recorded)

`mu_basecore-8f10084c` ABSENT in `/home/signalss/a71/UniXNU/out/feeds`;
names unchanged from FEEDRESTORE5 (9 dirs, incl. `mu_basecore-89034cbb`
present).

## EDIT / FETCH — none (P1 gate STOP)

No board edit: P1 uniqueness failed, so the approved conditional edit
was not permitted. No fetch attempt (FETCH_ATTEMPT=0): spec allows the
ONE fetch only after a documented-values edit; with no edit, a fetch
would deterministically re-fail at `profiles.py:45` and consume the
single approved attempt. Board left as-is (see STATE); no auto-revert.

## VERIFY — after-state (no edit, no fetch)

`logs/phase-feedrestore6-after.log`:
- Board after == before: size 991, sha256
  `c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c`;
  `schema_version = 2` count 1; `soc_source`/`os_profile` tokens absent.
- `mu_basecore-8f10084c` present/absent token as found: ABSENT
  (after, unchanged). Expected-dir HEAD check not applicable (dir absent).
- Found `mu_basecore-89034cbb` PRESENT; `.git/HEAD` (python file read) =
  `cfb93724a06ff86ff5ba971413368a7809ee42a5` == feeds commit.
- GenFw in found dir: `BaseTools/Source/C/bin/GenFw` ABSENT (no `bin/GenFw`);
  wrapper `BaseTools/BinWrappers/PosixLike/GenFw` present, 43 B.
  At expected `mu_basecore-8f10084c`: bin and wrapper ABSENT (dir absent).
- Gate 3A tokens in FOUND dir only (not claimed at expected path):
  `FfsInfStatement.py` (56034 B) `Trying to apply common rule` line 620,
  `Packing binaries from inf file` line 519; `Section.py` (6664 B)
  `is not same with file type` line 134.
- Sentinel after == before: sha256
  `2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd`. PASS.

## STATE / rollback spec (coordinator decides; no auto-revert)

Board left as-is at sha256
`c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c`
(size 991), still BROKEN-schema2. Exact revert line spec, verified by
in-memory reconstruction this lane (`logs/phase-feedrestore6-after.log`):
remove only line 2, `schema_version = 2`, from
`/home/signalss/a71/UniXNU-sweet/board.toml` → size 972, sha256
`e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191`
(reconstruction match True). Not executed. Both clones KEPT. Feed
restored ≠ builds approved. No config repoint, no symlink, no builds.

## Harness

`scripts/test-feedrestore6.py` (stdlib, bounded python reads ≤512KB/file):
tokens (verdict, BOARD_EDIT=0/FETCH_ATTEMPT=0, board before/after sha,
sentinel full sha, `mu_basecore-8f10084c` ABSENT token, found HEAD +
GenFw bin-absent/wrapper + Gate3A tokens, P1 assignment lines
`soc_source = "sm8550"` / `soc_source = "mychip"` /
`os_profile = "ipados-17.7.11-21H461"` / `os_profile = "<selected OS profile>"`,
SM7150 census hits=10) plus live recomputation: bounded P1 walk
assignment value sets `{sm8550, mychip}` and
`{ipados-17.7.11-21H461, ipados-27.0.1-24A446, <selected OS profile>}`,
SM7150 lines containing no soc_source/os_profile, root feeds has no
`kind = "soc"`, `profiles/os` names set, sweet feeds/local/porting
absent, revert-reconstruction sha, disk ≥2000000000.
`--seed`: flips `FEEDRESTORE6_VERDICT=STOP-NEGATIVE-P1-NOT-UNIQUE` →
`FEEDRESTORE6_VERDICT=FLIPPED` in a tmp audit copy under
`tmp/phase-feedrestore6/`; seeded verify must FAIL rc1, production
audit untouched (sha256 before/after), seed copy removed by the harness.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-feedrestore6.py` | PASS rc0 | `logs/phase-feedrestore6-harness.log` |
| `nice -n 10 python3 scripts/test-feedrestore6.py --seed` | FAIL rc1 expected | `logs/phase-feedrestore6-seed.log` |
| post-cleanup harness | PASS rc0 | `logs/phase-feedrestore6-harness-postclean.log` |
| post-cleanup `--seed` | FAIL rc1 expected | `logs/phase-feedrestore6-seed-postclean.log` |

Cleanup: `tmp/phase-feedrestore6/` deleted, verified absent
(`logs/phase-feedrestore6-cleanup.log`). Both clones KEPT.
