# Boot image pack — Mu-sister `Mu-a71-boot.img` (header v1)

Host-only lane CZ. No device, no flashing, no `fastboot` calls made by this
lane. Original Mu tree `/home/signalss/a71/uefi` read-only; all Mu inputs
copied to `tmp/phase-pack/` (cleaned at end). Method per
`acpi/MU-SISTER-AUDIT.md` §5 (`build_uefi.py` + `Resources/Configs/a71.toml`
+ `Resources/Scripts/mkbootimg.py`).

Deliverables: `scripts/pack-bootimg.py`, `scripts/test-pack-bootimg.py`,
`out/Mu-a71-boot.img`, this audit, `logs/phase-pack-*.log`.

## Result

| Item | Value |
|---|---|
| Artifact | `out/Mu-a71-boot.img` |
| sha256 | `f2cd324ddc4b9f31d82a714c1dbb8d537ef8d952a1d4a81a4e3757bf076ef5aa` |
| Size | 1519616 B (header page 2048 + kernel 740 pages + ramdisk 1 page) |
| Harness | **PASS** exit 0, 23/23 asserts (`logs/phase-pack-test.log`) |
| Harness `--seed` | **FAIL** exit 1, expected — FD mismatch detected, production artifact untouched (`logs/phase-pack-test-seed.log`) |
| Reproducibility | repack to tmp byte-identical sha256 (`logs/phase-pack-repro-fallback.log`) |

`FD8-REPORT.md` did not exist at lane start (only `FD8-PLAN.md`), so
`FD7-REPORT.md` is the fallback reference (windows7 FD sha256
`90806758…`). At pack time `out/SILICIUM_UEFI-windows8.fd` was present and
was chosen (see Inputs); the windows7 FD was also pack-verified explicitly
to a tmp output for fallback proof (`logs/phase-pack-repro-fallback.log`,
PASS) — production artifact is the windows8 pack only.

## Inputs (all copies used from `tmp/phase-pack/inputs/`)

| Input | Source path | Size | sha256 |
|---|---|---|---|
| FD (chosen) | `out/SILICIUM_UEFI-windows8.fd` | 3145728 | `eb07c96378856d172b328c18327e4616b4c59ca19b0aa9b6ce6ef7c51a3987e4` |
| FD (fallback, not packed into production) | `out/SILICIUM_UEFI-windows7.fd` | 3145728 | `9080675802a59a5fd880a5a6f95fc2fa71bdf5273235e788bf84e494221b1d54` |
| BootShim.bin (prebuilt in Mu tree) | `/home/signalss/a71/uefi/BootShim/BootShim.bin` | 464 | `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd` |
| DTB | `/home/signalss/a71/uefi/Resources/DTBs/a71.dtb` | 388050 | `451e5946f841fab9ad8b65b16e328e03560c64001c4d5600bcac3d016a023c14` |
| ramdisk (`dummy`, 5 B, no newline) | `/home/signalss/a71/uefi/Resources/ramdisk` | 5 | `b5a2c96250612366ea272ffac6d9744aaf4b45aacd96aa7cfcb931ee3b558259` |
| mkbootimg.py (copied, invoked from tmp) | `/home/signalss/a71/uefi/Resources/Scripts/mkbootimg.py` | — | `55037fd1a6d6cd861add76c2083d5d4321373bf714acae3f6a40deb004c27d47` |
| a71.toml (copied, parsed for params) | `/home/signalss/a71/uefi/Resources/Configs/a71.toml` | — | `3633c4b4a865eedd6c31fcdc13a5fafe22d25c60c4dc496e1dc8fe7a9eabb0f0` |

Toml params read from the copy (not hardcoded): `uefi_fd.base=0x9fc00000`,
`uefi_fd.size=0x300000`, `boot_image.header_version=1`,
`boot_image_kernel.kernel_compression="gzip"`, `append_dtb=true`,
`boot_shim.requires_kernel_header=true`, `status.model_count=2`.

Model note: `a71.toml` contains no model string — only `model_count=2`.
The packer's `--model` defaults to `0` (`build_uefi.py` `-m/--model`
default 0, line 78) and is validated `0 <= model < model_count`; this
matches `scripts/fd-build-windows8.sh` which builds the FD with
`-D DEVICE_MODEL=0`. No model guess is hardcoded.

BootShim check: prebuilt `BootShim.bin` was present, so it was copied
(not rebuilt). Its kernel-header quads verify the toml geometry:
`text_offset=0x9fc00000`, `image_size=0x300000` (pack log). The
build-from-source branch (copy `BootShim/{Makefile,BootShim.S}` to tmp,
`make REQUIRES_KERNEL_HEADER=1 FD_BASE=0x9FC00000 FD_SIZE=0x300000`) is
implemented in the packer for the absent-prebuilt case but was not
exercised this run.

## Exact commands

```bash
python3 scripts/pack-bootimg.py
# defaults: --fd auto (windows8 else windows7), --out out/Mu-a71-boot.img
# expands (absolute paths in logs/phase-pack-pack.log) to:
python3 tmp/phase-pack/inputs/mkbootimg.py \
  --kernel tmp/phase-pack/a71-kernel \
  --ramdisk tmp/phase-pack/inputs/ramdisk \
  -o out/Mu-a71-boot.img \
  --header_version 1
# nothing else: no --pagesize/--base/--cmdline/--os_version/
# --os_patch_level/--kernel_offset/--ramdisk_offset/--tags_offset/
# --board/--dtb/--second (all sister mkbootimg defaults)

python3 scripts/test-pack-bootimg.py          # PASS exit 0
python3 scripts/test-pack-bootimg.py --seed   # FAIL exit 1, expected
```

Pack steps inside `pack-bootimg.py` (audit §5 order exactly):
(1) copy BootShim.bin + FD, assert FD size == toml `0x300000`;
(2) concat `BootShim.bin + FD` (464 + 3145728 = 3146192 B);
(3) gzip whole with `mtime=0` (deliberate deviation from sister
nondeterministic gzip; audit §5 note d) → 1126709 B;
(4) append `a71.dtb` bytes → kernel file 1514759 B;
(5) invoke copied `mkbootimg.py` as above.
Missing inputs fail clean (exit 2) naming each missing path — verified in
`logs/phase-pack-repro-fallback.log` (`MISSING: out/NOPE-missing.fd`).
The packer packs the existing FD as-is; it does not rebuild EDK2.

## Header dump (Android bootimg v1, parsed by harness)

| Field | Value | Expected (audit §5 / mkbootimg defaults) |
|---|---|---|
| magic | `ANDROID!` | `ANDROID!` |
| kernel_size | 1514759 | gzip blob 1126709 + DTB 388050 |
| kernel_addr | `0x10008000` | base `0x10000000` + kernel_offset `0x8000` |
| ramdisk_size | 5 | source ramdisk size |
| ramdisk_addr | `0x11000000` | base + ramdisk_offset `0x01000000` |
| second_size / second_addr | 0 / `0x0` | 0 |
| tags_addr | `0x10000100` | base + tags_offset `0x100` |
| page_size | 2048 | 2048 (mkbootimg default, not passed) |
| header_version | 1 | 1 (only mkbootimg arg passed) |
| os_version field | 0 | `os_version`/`os_patch_level` defaults 0 |
| recovery_dtbo_size/offset | 0 / 0 | 0 |
| header_size | 1648 | `BOOT_IMAGE_HEADER_V1_SIZE` |

Payload layout asserted by harness: kernel at page offset 2048; gzip
stream consumed 1126709 B, decompresses to 3146192 B == BootShim.bin
prefix (byte-equal to source) + chosen FD (sha256 above); DTB magic
`0xd00dfeed` at kernel-payload offset 1126709, trailing bytes byte-equal
to source `a71.dtb` (388050 B; its FDT totalsize `0x5ebd2` equals file
size); ramdisk bytes byte-equal to source `Resources/ramdisk`.

Harness seed: `--seed` byte-flips one FD byte (offset 1572864) in a tmp
copy (corrupt sha256 `7cc2dee8…`), packs it to
`tmp/phase-pack/seed/Mu-a71-boot-seed.img` via the real packer, then
verifies against the original FD: exactly the two FD-identity asserts
FAIL, all structural asserts PASS, production artifact sha unchanged —
`RESULT FAIL (seed, expected)`, exit 1.

## How the user tests (temporary boot only)

Requires an unlocked bootloader, and the appended DTB must be the exact
variant DTB for the device (this pack uses the Mu tree `a71.dtb` for
SM-A715F/a71; a different variant would need its own DTB repack). From
fastboot mode, boot the image temporarily — do not flash it:

```bash
fastboot boot out/Mu-a71-boot.img
```

If the image fails to boot and leaves the phone unbootable, recovery is
Samsung Download Mode flashing of the exact-variant stock firmware (same
model, region/CSC and binary revision family) — a mismatched stock
package may refuse to flash.

## Residuals / NOT proven

- **`patches/a71pkg-mu-sister-sync.patch` is NOT in FD7 or FD8** (the FD8
  build stack in `scripts/fd-build-windows8.sh` does not apply it). This
  boot.img therefore still carries the hakios `PcdPlatformBootTimeOut|0`
  and `PcdImageLargeAddressLoad|FALSE` overrides. An FD9 rebuild should
  fold the patch in (refreshing the GIC patch anchor per audit §6);
  repacking alone cannot add it.
- **Windows still needs an ISO ESP for bootmgfw**: this boot.img only
  reaches the UEFI UI / Boot Manager. Booting Windows additionally
  requires the production ESP image (bootmgfw.efi chain) on storage —
  packing here does not create or modify it.
- **AVB/vbmeta unproven** (audit §7): whether Samsung ABL accepts this
  custom boot.img via `fastboot boot` on an unlocked A71 (vbmeta state)
  is untested host-side; do not assume acceptance.
- **BootShim payload scan** (audit §5c): the hakios BootShim treats the
  bytes after the FD (here the DTB header; totalsize < `0x4000000`) as a
  possible XNUP payload and copies them to reserved `0xF0000000` —
  believed inert for Windows with HakiShim removed, noted as waste/risk.
- DTB append is inert at header v1 (no DTB header field); kept for
  sister parity. No Windows boot proof: host-side packing + parse
  verification only; nothing was flashed or booted by this lane.
- BootShim build-from-source branch unexercised (prebuilt present and
  geometry-verified this run).

## Logs

- `logs/phase-pack-inventory.log` — FD candidates, Mu input shas, DTB magic
- `logs/phase-pack-pack.log` — production pack run
- `logs/phase-pack-test.log` — harness PASS (exit 0)
- `logs/phase-pack-test-seed.log` — harness `--seed` FAIL expected (exit 1)
- `logs/phase-pack-repro-fallback.log` — repack byte-identical; windows7
  explicit tmp pack+verify PASS; missing-input fail-clean exit 2
- `logs/phase-pack-final-recheck.log` — post-clean harness re-run + shas

Scratch `tmp/phase-pack/` removed at end of lane. Re-running the packer
recreates it; the harness needs only the Mu source inputs + `out/` FDs.
