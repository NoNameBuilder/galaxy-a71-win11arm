# PRISTINEBUILD audit — pristine hakios control FD + boot image

Lane PRISTINEBUILD. Host-only clone+build in own scratch, no flash/device
ops, no edits to `/home/signalss/a71/uefi` (read-only snapshot; live
BootShim.bin re-sha'd unchanged at cleanup), no git ops on project repo.
Scratch only `tmp/phase-pristinebuild/` (clone+build+work, deleted
entirely at end). Sources: `HAKIOSDIFF-AUDIT.md` (clone URL/commit/build
tokens), `BOOT11-AUDIT.md` + `BOOT12PACK-AUDIT.md` (pack method),
`config/a71.env` var names only. Logs: `logs/phase-pristinebuild-*.log`.

## STATE — control only, not a fix

Pristine control image for the FD2 bisect discriminator: if FD2 fails
class-A (same hang as FD10), this image separates pristine-base/build-
environment failure from patch-stack failure (`HAKIOSDIFF-AUDIT.md`
§Bisect mapping). Flash gated on FD2 outcome-A per `BISECT-PROTOCOL.md`;
do not flash as a fix. Nothing flashed in this lane.

## Clone

| Item | Value |
|---|---|
| URL | `github.com/NoNameBuilder/hakios` (branch `devices`) |
| Clone cmd | `git clone --depth 50 https://github.com/NoNameBuilder/hakios.git tmp/phase-pristinebuild/hakios`, then `git fetch --depth 1 origin 7f8ded7158576897706146550454d9d08b5d2837` + checkout |
| Recorded commit | `7f8ded7158576897706146550454d9d08b5d2837` ("a71: ramdisk builder optionally carries DARWIN_JOBS + xpc plists") — checked out exactly, no mismatch |
| Submodules | none: no `.gitmodules` in clone at this commit; `git submodule status` empty. Nothing initialized (build script requires none) |
| Log | `logs/phase-pristinebuild-clone.log` |

## Build entry (clone-verbatim tokens)

- `a71/README.md:43-44`: `./unixnu build firmware --uefi ../../uefi -D ../hakios-devices/a71` (UniXNU checkout entry).
- Direct replication script `a71/scripts/fdbuild.sh` ("Replicates UniXNU/scripts/unixnu/firmware.py build() for a71, minus UniXNU"): line 27 `build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -b DEBUG -t CLANGPDB -n 4 -D FD_BASE=0x9fc00000 -D FD_SIZE=0x300000 -D FD_BLOCKS=768 -D DEVICE_MODEL=0 -D ENABLE_SECUREBOOT=0`, with `UEFI=/home/signalss/a71/uefi`, `EDK2=/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`, BootShim `make ... REQUIRES_KERNEL_HEADER=1 FD_BASE=0x9FC00000 FD_SIZE=0x300000`, `CLANG_BIN=/home/signalss/a71/UniXNU/out/a71/ipados-17.7.11-21H461/a71/toolchain/`.

Adaptation (only deviations, forced by no-edit-to-live-tree + own-tmp
constraint): `fdbuild.sh` run against a tmp copy — live uefi tree rsync'd
to `tmp/phase-pristinebuild/uefi/` (excl `Build/`,`.git`,`__pycache__`),
pristine clone `a71/uefi/Platforms/Samsung/a71Pkg/` overlaid on the copy
(byte-identical to live a71Pkg except live-only `DeviceBuild.py` +
`__pycache__`; `MemoryMapLib.c` sha256 `3f4872e5…bfde99` clone==live==copy),
`UEFI`/`WORK`/`CONF_PATH`/`PACKAGES_PATH` retargeted to the tmp copy
(tokens otherwise verbatim, incl. UniXNU `package`/`DarwinBoot` entries
read-only), `SOURCE_DATE_EPOCH=0` (tmp copy has no `.git`; fdbuild reads
`git -C $UEFI log`). `CLANG_BIN` = fdbuild-verbatim ipados toolchain
(exists: clang+lld-link+llvm-lib+llvm-rc). `GenFw` prebuilt present under
EDK2 feed — fdbuild's conditional BaseTools rebuild not triggered.
No patches applied anywhere (that is the point of the control).

Build cmd (executed from tmp copy):

```bash
build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -b DEBUG -t CLANGPDB -n 4 \
  -D FD_BASE=0x9fc00000 -D FD_SIZE=0x300000 -D FD_BLOCKS=768 \
  -D DEVICE_MODEL=0 -D ENABLE_SECUREBOOT=0
# rc=0, 1m48s, log: logs/phase-pristinebuild-build.log ("- Done -")
```

## Pristine FD artifact

| Item | Value |
|---|---|
| Path (in scratch, deleted at cleanup) | `tmp/phase-pristinebuild/SILICIUM_UEFI-pristine.fd` (copy of `Build/a71Pkg/DEBUG_CLANGPDB/FV/SILICIUM_UEFI.fd`) |
| Size | 3145728 B (0x300000) |
| sha256 | `ad1800f0a052f72f994a5410308a1f13b42e3b608007ad4b4750f5b367ad8b5e` |
| Descriptor count (source) | 71 (`gMemoryDescriptor[]` entries `{"…` in clone `MemoryMapLib.c`) |
| Heap descriptor (line 48) | `{"DXE Heap", 0x97700000, 0x04500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},` |
| In-FD tokens | `DXE Heap\0` x2, `DXE Heap Upper` x0; `0x97700000` LE x1, adjacent after a `DXE Heap\0` at FD offset 45888 (base at +32, size `0x04500000` LE at +40) |

FV: FVMAIN_COMPACT 45% full (1428640/3145728 B used). No overflow.

## Pack (BOOT11 method verbatim)

```bash
python3 scripts/pack-bootimg.py \
  --fd tmp/phase-pristinebuild/SILICIUM_UEFI-pristine.fd \
  --out out/Mu-a71-boot-pristine.img \
  --work-dir tmp/phase-pristinebuild/work
# rc=0, log: logs/phase-pristinebuild-pack.log (pack-bootimg: OK)
```

| Input | Path | sha256 | Size |
|---|---|---|---|
| FD (pristine) | `tmp/phase-pristinebuild/SILICIUM_UEFI-pristine.fd` | `ad1800f0…b5e` (above) | 3145728 B |
| BootShim | `/home/signalss/a71/uefi/BootShim/BootShim.bin` (prebuilt, read-only) | `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd` | 464 B |
| DTB | `/home/signalss/a71/uefi/Resources/DTBs/a71.dtb` | `451e5946f841fab9ad8b65b16e328e03560c64001c4d5600bcac3d016a023c14` | 388050 B |
| ramdisk | `/home/signalss/a71/uefi/Resources/ramdisk` | `b5a2c96250612366ea272ffac6d9744aaf4b45aacd96aa7cfcb931ee3b558259` | 5 B |
| mkbootimg | `/home/signalss/a71/uefi/Resources/Scripts/mkbootimg.py` | `55037fd1a6d6cd861add76c2083d5d4321373bf714acae3f6a40deb004c27d47` | — |

| Output | Size | sha256 |
|---|---|---|
| `out/Mu-a71-boot-pristine.img` | **1488896 B** | **`d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7`** |

Pack geometry: combined (BootShim+FD) 3146192 B, gzip 1095108 B
(mtime=0), kernel gzip+DTB 1483158 B. Header v1, page 2048,
kernel/ramdisk/tags `0x10008000`/`0x11000000`/`0x10000100`.

## Verify (`scripts/test-pristinebuild.py`, stdlib)

Success mode: embedded-FD asserts live (standalone byte-equal while FD
existed pre-cleanup; embedded sha256 vs recorded constant always).

| Check | Expected | Observed |
|---|---|---|
| Image sha256 / size | `d6fb941a…20923be7` / 1488896 B | match |
| Header magic/version/header_size/page | `ANDROID!` / 1 / 1648 / 2048 | match |
| kernel/ramdisk/tags addr; second/dtbo/osver | `0x10008000`/`0x11000000`/`0x10000100`; 0/0/0 | match |
| name/cmdline/extra_cmdline | all zero | match |
| kernel_size | 1483158 = gzip 1095108 + DTB 388050 | 1483158 |
| gzip | EOF, consumed 1095108, mtime 0; plain 3146192 = BootShim 464 + FD 3145728 | match |
| BootShim prefix | byte-equal live, sha `33465060…ce4bfd` | match |
| Embedded FD | byte-equal standalone pristine FD; sha `ad1800f0…b5e` | match |
| DTB after gzip | magic `d00dfeed`, 388050 B, byte-equal live `a71.dtb` | match |
| Ramdisk | 5 B byte-equal source | match |
| Heap in embedded FD | `DXE Heap\0` x2, `DXE Heap Upper` x0, `0x97700000` LE adjacent after heap name, `0x04500000` LE present | match |

Harness: PASS rc0 36/36 pre-cleanup (`logs/phase-pristinebuild-test.log`);
PASS rc0 34/34 post-cleanup (standalone-FD checks drop out by design,
embedded-sha asserts live) (`logs/phase-pristinebuild-test-postclean.log`,
`logs/phase-pristinebuild-test-final.log`).
Seed `--seed` (one byte flip at offset 7048 in gzip kernel payload):
FAIL rc1 as expected pre- and post-cleanup — embedded-FD/sha/heap asserts
fire; production artifact untouched (`logs/phase-pristinebuild-test-seed.log`,
`logs/phase-pristinebuild-test-seed-postclean.log`).

## Cleanup / logs

- `tmp/phase-pristinebuild/` (clone 39M + uefi copy + Build + work +
  FD; 977M total) deleted entirely; verified absent
  (`logs/phase-pristinebuild-cleanup.log`). Disk: 30G free before →
  31G free after. Post-cleanup harness PASS (above); empty seed parent
  dir from post-cleanup `--seed` removed, final harness PASS rc0, scratch
  absent at end.
- Logs: `logs/phase-pristinebuild-clone.log`,
  `logs/phase-pristinebuild-build.log`,
  `logs/phase-pristinebuild-pack.log`,
  `logs/phase-pristinebuild-test.log`,
  `logs/phase-pristinebuild-test-seed.log`,
  `logs/phase-pristinebuild-cleanup.log`,
  `logs/phase-pristinebuild-test-postclean.log`,
  `logs/phase-pristinebuild-test-seed-postclean.log`,
  `logs/phase-pristinebuild-test-final.log`.
- Deliverables: `out/Mu-a71-boot-pristine.img`, this audit,
  `scripts/test-pristinebuild.py`, `logs/phase-pristinebuild-*.log`.
  (Standalone pristine FD is not a deliverable; it survives only as the
  embedded FD inside the packed image, sha above.)
