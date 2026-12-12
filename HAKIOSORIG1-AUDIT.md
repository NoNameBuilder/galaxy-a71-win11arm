# HAKIOSORIG1 audit — original hakios a71Pkg built AS-IS (no UniXNU substitution, no our patches)

Override applied: prior diff lane discarded. No HAKIOSDIFF2 diff audit was written
(only an empty scratch mkdir); this lane builds original hakios firmware only.
No `/home/signalss/a71/UniXNU` feeds, no `mu_basecore-8f10084c` symlink under
`/home/signalss/a71/UniXNU`, no `/home/signalss/a71/uefi` tree, no
`fd-build-windows*.sh` scripts, no project `patches/` applied. No flash, no QEMU.
Scratch only `tmp/phase-hakiosorig1/` (deleted after artifact copy-out; see Cleanup).
Logs: `logs/phase-hakiosorig1-*.log`.

## Verdict

`HAKIOSORIG1-PACK-PASS` — hakios `a71Pkg` firmware built rc0 @85f10e23, packed
FD-only image `out/Mu-hakios-orig.img` 1488896 B <= 67108864 B boot-partition
web-evidence gate. Flash-readiness: SIZE-GATE PASS only; on-device PIT parse
(BOOT partition size >= image) still required before any flash. No flash this lane.

## Sources (fresh clones in scratch; original trees never edited)

Disk gate: `df` avail 39178199040 B >= 7441920000 B PASS (`logs/phase-hakiosorig1-clone.log`).

| Tree (scratch) | Origin | HEAD sha | Clone size |
|---|---|---|---|
| `hakios-devices/` | local clone of `https://github.com/NoNameBuilder/hakios.git` devices branch (object store reused, no re-clone download); `git ls-remote` proves upstream `HEAD` = `refs/heads/devices` = `85f10e23b8185adf854df78f63a721a0012b6240` | `85f10e23b8185adf854df78f63a721a0012b6240` checked out, working tree clean (0 dirty lines) | 173M |
| `UniXNU/` (packaging tool only) | `https://github.com/UniXNU/UniXNU` fresh clone | `46e733132a52b16fb92f12802cfbe244814e6f2b`, clean | 78M (476M after tool fetch) |
| `uefi/` (Mu-Silicium checkout hakios expects) | `https://github.com/Project-Silicium/Mu-Silicium` fresh clone | `0ae47b9ee63aacc8bca7122e3572eecc284e92d6` (author base recorded in hakios layout); 9 dirty lines after build = hakios preflight install (a71Pkg copy, `handoff-and-seclog.patch` on BootShim/Sec, Binaries content) | 368M (411M after Common/Mu* submodules; 1.3G after Binaries submodule + Build) |

Wait — tool revision: hakios @85f does not pin the UniXNU tool sha (its
`a71/unixnu.lock` pins feeds, below). Fresh tool HEAD `46e73313…` used; tool is
only the build driver (`scripts/unixnu/firmware.py` runs EDK2 `build` with
`board.toml [firmware]` packages/defines verbatim + `install-uefi-platform.py`
preflight). Submodules initialized per `board.toml [firmware] submodules`:
`Common/Mu` `1dc35b3f9076e37e16a7838fc3da3daa3a7b9ad8`,
`Common/Mu_OEM_Sample` `6d85c36cc7f45c69a2d8d9ff625d8062c1b124e0`, plus
`Binaries` `f878f9911485d606060a08c098f25e8dd0de1324` (Device-Binaries; needed
by DSC, see Step 2).

Feed fetched by hakios's own config (allowed, NOT our substitution): the tool
fetched `https://github.com/microsoft/mu_basecore.git` @
`cfb93724a06ff86ff5ba971413368a7809ee42a5` into
`tmp/phase-hakiosorig1/UniXNU/out/feeds/mu_basecore-8f10084c/` (+ its 5
submodules) per hakios `a71/unixnu.lock` (`[source."edk2"] commit cfb93724…`),
evidence `logs/phase-hakiosorig1-build.log` + `logs/phase-hakiosorig1-evidence.log`.
No-UniXNU proof greps: build log contains `"/home/signalss/a71/UniXNU"`: False;
contains `"/home/signalss/a71/uefi/"`: False; all build paths under scratch
(`tmp/phase-hakiosorig1/uefi`, scratch feed) — evidence log lines 11–15.

## Documented build command (hakios README @85f, adapted paths/jobs only)

Hakios `a71/README.md` build entry (verbatim, author layout):

```
./unixnu build firmware --uefi ../../uefi -D ../hakios-devices/a71
./unixnu bootimg --uefi ../../uefi -D ../hakios-devices/a71
```

Executed (cwd `tmp/phase-hakiosorig1/UniXNU`, sibling layout preserved inside
scratch; `-j2` is the tool's own jobs flag fed to EDK2 `-n 2` and BaseTools
`make -j2`; no tmp-copy source edit needed; `MAKEFLAGS=-j2 nice -n 10`):

```
MAKEFLAGS=-j2 nice -n 10 ./unixnu build -j2 firmware --uefi ../uefi -D ../hakios-devices/a71
```

Attempts (all in `logs/phase-hakiosorig1-build.log`):
1. rc1 wall 82s — tool fetched edk2 feed, then `missing file: …/uefi/Resources/Configs/a71.toml`.
2. rc1 wall 57s — EDK2 `error 000E … EnvDxe.efi is not found` (see Steps).
3. rc0 wall 96s — `==- firmware: …/uefi/Build/a71Pkg/DEBUG_CLANGPDB/FV/SILICIUM_UEFI.fd`.

### Steps between attempts (hakios-documented only; no source/config patches)

1. **Preflight run early.** `board.toml [firmware] preflight =
   ["scripts/install-uefi-platform.py"]` copies a71Pkg from hakios device repo
   into the uefi checkout + `a71.toml` + `Binaries/a71`, applies
   `uefi/patches/handoff-and-seclog.patch`. The tool reads
   `Resources/Configs/a71.toml` before preflight (author uefi-sheng local
   branch already contained it), so the hakios preflight script was run once
   standalone first (`UNIXNU_UEFI`/`UNIXNU_DEVICE` env, rc0); tool reran it
   idempotently ("already applied"). Installed `MemoryMapLib.c` sha256
   `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99` ==
   hakios @85f source sha (pristine pin from HAKIOSDIFF1).
2. **Binaries submodule.** `EnvDxe.efi` missing: hakios `Binaries/a71` ships
   only `.inf`/`.depex` (0 `.efi` in @85f tree). Mu-Silicium `Binaries`
   submodule (Device-Binaries @f878f99) cloned after moving the preflight-copied
   `Binaries/a71` aside and restoring it over the submodule's `a71/` dir.
3. **Stock `.efi` extraction (hakios script).** `a71/proprietary-files.txt`
   item 2: Binaries/a71 DXE drivers extracted from stock abl/xbl are required
   and "not generated yet" in the public tree. Ran hakios
   `scripts/extract-stock-drivers.py` on stock `xbl.elf` from the documented
   stock BL package (`BL_A715FXXSBDXB1…zip` in `~/Downloads`, members lz4-
   decompressed to scratch): 42 `.efi` (+42 generated INF, 38 depex) extracted;
   only `.efi` files copied into scratch `uefi/Binaries/a71/QcomPkg/Drivers/*`
   (42/42 dirs matched). Stock `xbl.elf` sha256
   `abd42e71ecc2f73148ded6aa9f17c860f3dd1d3cded9bcd660653510dc8f3500` 4194304 B.
   No author-tree binaries copied.

## Artifacts

| Artifact | Size | sha256 |
|---|---|---|
| FD `uefi/Build/a71Pkg/DEBUG_CLANGPDB/FV/SILICIUM_UEFI.fd` (in clone, deleted with scratch) | 3145728 | `b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721` |
| `out/Mu-hakios-orig.img` (copy-out deliverable) | 1488896 | `82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188` |
| DTB pack input `device-tree.dtb` | 388050 | `451e5946f841fab9ad8b65b16e328e03560c64001c4d5600bcac3d016a023c14` |
| BootShim built by packer (tmp copy of scratch Mu BootShim + hakios patch) | 464 | `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd` |

Descriptor count (FD parse): `descriptor_count=71` counted from pristine
`MemoryMapLib.c` descriptor lines (`{"name", …}`) in hakios @85f source;
heap line verbatim `{"DXE Heap", 0x97700000, 0x04500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},`.
Raw FD bytes: `DXE Heap` x3, `DXE Heap Upper` x0 (method/output:
`logs/phase-hakiosorig1-verify.log`).

## Pack (FD-only → Android boot image)

Hakios firmware subcommand outputs FD only; packed per pivot instruction with
project `scripts/pack-bootimg.py` sha256
`a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91` using
FD12BUILD params (header v1, gzip mtime=0, BootShim+FD+DTB kernel), with
`--mu-src` pointed at the scratch uefi clone (never the author tree):

```
python3 scripts/pack-bootimg.py \
  --fd tmp/phase-hakiosorig1/uefi/Build/a71Pkg/DEBUG_CLANGPDB/FV/SILICIUM_UEFI.fd \
  --out tmp/phase-hakiosorig1/hakios-orig.img \
  --work-dir tmp/phase-hakiosorig1/work-pack \
  --mu-src tmp/phase-hakiosorig1/uefi \
  --dtb tmp/phase-hakiosorig1/device-tree.dtb
```

rc0 (`logs/phase-hakiosorig1-packrun.log`): img 1488896 B sha
`82aad9fb…07188`, kernel 1483259 B, BootShim built 464 B sha `33465060…ce4bfd`
(kernel-header check text_offset 0x9fc00000 image_size 0x300000 pass).

DTB provenance/caveat: `*.dtb` is gitignored in every hakios repo
(`firmware/README.md`: device-tree.dtb is a local unpublished artifact), so a
fresh @85f clone contains no stock DTB (`a71/scripts/a71-stock-dtb.dtb` named
in board.toml also absent). A `dtc` compile of hakios `a71.dts` was tried and
rejected (2656 B ≠ stock 388050 B, not used; attempt in
`logs/phase-hakiosorig1-pack.log`). Pack DTB instead copied from the hakios
common checkout's own `firmware/a71/uefi/device-tree.dtb` (388050 B, sha
above) into scratch. This affects only the appended-DTB tail, not the FD.

Embedded verify (independent re-parse, `logs/phase-hakiosorig1-verify.log`):
header `ANDROID!` v1 page 2048 kernel_size 1483259; zlib decompressobj(31)
stops at gzip EOF (DTB tail is not a gzip member); plain 3146192 B =
BootShim 464 + FD byte-equal `embedded_eq_fd=True` sha `b908c665…eec721`;
gzip unused tail == DTB byte-equal.

Boot-size gate: img 1488896 B <= 67108864 B (web-evidence PIT BOOT size)
PASS on size token. On-device PIT gate (parse real PIT, BOOT >= img) still
required before any flash. NO flash this lane.

## Cleanup

Scratch `tmp/phase-hakiosorig1/` (all three clones + build outputs, ~1.9G)
deleted after copying `hakios-orig.img` to `out/Mu-hakios-orig.img`;
verified absent post-cleanup. Clone retention: none (re-clone from GitHub /
local object store at shas above reproduces).

## Harness

`scripts/test-hakiosorig1.py` (stdlib): audit pins + verdict token, out img
sha/size, embedded FD sha == pinned FD sha (byte-equal), descriptor token,
no-UniXNU proof token. `--seed`: flipped img copy in `tmp/phase-hakiosorig1/`
→ FAIL rc1, seed removed, production img untouched. Post-cleanup PASS.
