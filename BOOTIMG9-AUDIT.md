# Boot image pack #9 — `Mu-a71-boot9.img` (FD9, header v1)

Host-only replacement parallel lane DX. No device, no flashing, no
`fastboot` calls made by this lane. Original Mu tree
`/home/signalss/a71/uefi` read-only (inputs copied to
`tmp/phase-pack9/` by the packer; scratch removed at end of lane).
Packer `scripts/pack-bootimg.py` executed read-only, not edited.

## Result

| Item | Value |
|---|---|
| Artifact | `out/Mu-a71-boot9.img` |
| sha256 | `4e8d31c83ecf82762b187b8b5994f28ac8a2de16e4f4fa0c457a0aa0d39c4143` |
| Size | 1533952 B (header page 2048 + kernel 747 pages + ramdisk 1 page) |
| Harness | **PASS** exit 0, 26/26 asserts (`logs/phase-pack9-test.log`) |
| Harness `--seed` | **FAIL** exit 1, expected — corrupt-FD mismatch detected, production artifact untouched (`logs/phase-pack9-test-seed.log`) |
| Harness vs v8 boot.img | **FAIL** exit 1, expected discrimination — exactly the 4 FD-identity asserts (`logs/phase-pack9-test-v8-discrimination.log`) |
| Reproducibility | repack to tmp byte-identical (`logs/phase-pack9-repro.log`) |

## Inputs (chosen, with sha256)

| Input | Source path | Size | sha256 |
|---|---|---|---|
| FD9 (chosen) | `out/SILICIUM_UEFI-windows9.fd` | 3145728 | `4a52da9aa3e4d8cfcb19296153f43ed456759303e28e8299e9f4fe1646f794fc` |
| BootShim.bin (prebuilt in Mu tree) | `/home/signalss/a71/uefi/BootShim/BootShim.bin` | 464 | `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd` |
| DTB | `/home/signalss/a71/uefi/Resources/DTBs/a71.dtb` | 388050 | `451e5946f841fab9ad8b65b16e328e03560c64001c4d5600bcac3d016a023c14` |
| ramdisk (`dummy`, 5 B, no newline) | `/home/signalss/a71/uefi/Resources/ramdisk` | 5 | `b5a2c96250612366ea272ffac6d9744aaf4b45aacd96aa7cfcb931ee3b558259` |
| mkbootimg.py (copied by packer) | `/home/signalss/a71/uefi/Resources/Scripts/mkbootimg.py` | 27032 | `55037fd1a6d6cd861add76c2083d5d4321373bf714acae3f6a40deb004c27d47` |
| a71.toml (copied by packer) | `/home/signalss/a71/uefi/Resources/Configs/a71.toml` | 360 | `3633c4b4a865eedd6c31fcdc13a5fafe22d25c60c4dc496e1dc8fe7a9eabb0f0` |
| packer (executed read-only) | `scripts/pack-bootimg.py` | 10296 | `78f6d0199c06514cceedef00e6f5f7f8368bcdf3798587391a74f54a60a236c1` |

Toml params read by the packer from its copy: `uefi_fd.base=0x9fc00000`,
`uefi_fd.size=0x300000`, `boot_image.header_version=1`,
`boot_image_kernel.kernel_compression="gzip"`, `append_dtb=true`,
`boot_shim.requires_kernel_header=true`, `status.model_count=2` (model 0).
BootShim kernel-header check passed: `text_offset=0x9fc00000`,
`image_size=0x300000` (`logs/phase-pack9-pack.log`).

## Exact commands

```bash
python3 scripts/pack-bootimg.py --fd out/SILICIUM_UEFI-windows9.fd \
  --out out/Mu-a71-boot9.img --work-dir tmp/phase-pack9/work
# expands (absolute paths in logs/phase-pack9-pack.log) to the copied
# mkbootimg.py --kernel <tmp kernel> --ramdisk <tmp ramdisk> \
#   -o out/Mu-a71-boot9.img --header_version 1
# (all other mkbootimg params are sister defaults, per BOOTIMG-AUDIT.md)

python3 scripts/test-pack9.py          # PASS exit 0
python3 scripts/test-pack9.py --seed   # FAIL exit 1, expected
```

Pack steps inside `pack-bootimg.py`: concat `BootShim.bin + FD9`
(464 + 3145728 = 3146192 B) → gzip `mtime=0` (1141727 B) → append
`a71.dtb` (388050 B) → kernel file 1529777 B → `mkbootimg.py` header v1.

## Header dump (Android bootimg v1, parsed by harness)

| Field | Value | Expected |
|---|---|---|
| magic | `ANDROID!` | `ANDROID!` |
| kernel_size | 1529777 | gzip blob 1141727 + DTB 388050 |
| kernel_addr | `0x10008000` | base `0x10000000` + kernel_offset `0x8000` |
| ramdisk_size | 5 | source ramdisk size |
| ramdisk_addr | `0x11000000` | base + ramdisk_offset `0x01000000` |
| second_size / second_addr | 0 / `0x0` | 0 |
| tags_addr | `0x10000100` | base + tags_offset `0x100` |
| page_size | 2048 | 2048 |
| header_version | 1 | 1 |
| os_version field | 0 | 0 |
| recovery_dtbo_size/offset | 0 / 0 | 0 |
| header_size | 1648 | `BOOT_IMAGE_HEADER_V1_SIZE` |

Payload layout asserted by harness: kernel at page offset 2048; gzip
stream consumed 1141727 B, decompresses to 3146192 B == BootShim.bin
prefix (byte-equal to source) + FD9 (payload sha256
`4a52da9a…`, byte-equal to `out/SILICIUM_UEFI-windows9.fd`); DTB magic
`0xd00dfeed` at kernel-payload offset 1141727 (gzip end), trailing bytes
byte-equal to source `a71.dtb`; ramdisk size matches source (5 B) and
bytes byte-equal to source ramdisk.

## Harness: `scripts/test-pack9.py`

Stdlib only, adapted from `scripts/test-pack-bootimg.py` (read-only,
sha256 `cc31bee6cb34e04f17c3ca28aa461fc70c6a120d78c21cb33d72d3f6da426eb7`
unchanged). Defaults: `--bootimg out/Mu-a71-boot9.img`,
`--fd out/SILICIUM_UEFI-windows9.fd`; hardcoded FD9/FD8 payload-sha
asserts (FD9 `4a52da9a…`, FD8 `eb07c963…`). Exit: 0 PASS, 1 FAIL,
2 BLOCKED.

- Normal: **PASS** exit 0, 26/26 asserts — header fields above, BootShim
  prefix byte-equal, FD9 sha256 inside payload, DTB byte-equal at
  gzip-end offset, ramdisk size match.
- Discrimination vs v8: `--bootimg out/Mu-a71-boot.img` (FD8 pack) →
  **FAIL** exit 1, exactly the 4 FD-identity asserts fail; payload FD
  sha256 `eb07c963…` (FD8) ≠ FD9. All structural asserts pass.
- Seed: `--seed` byte-flips one byte (offset 1572864) in a tmp FD9 copy
  (corrupt sha256 `6eac22293b23a243382bb159284cd607c4296a5742b301f673dfff6635bd59d0`),
  repacks it to `tmp/phase-pack9/seed/Mu-a71-boot9-seed.img` via the real
  packer, then verifies against the original FD9: exactly the 3
  FD-identity asserts FAIL (FD bytes, payload-FD9 sha, decompressed
  sha), all structural asserts PASS, production `out/Mu-a71-boot9.img`
  sha unchanged — `RESULT FAIL (seed, expected)`, exit 1.

## Delta vs v8 boot.img (`out/Mu-a71-boot.img`, untouched)

| Item | v8 (`Mu-a71-boot.img`) | v9 (`Mu-a71-boot9.img`) | Delta |
|---|---|---|---|
| boot.img size | 1519616 B | 1533952 B | **+14336 B** (kernel 740 → 747 pages) |
| boot.img sha256 | `f2cd324ddc4b9f31d82a714c1dbb8d537ef8d952a1d4a81a4e3757bf076ef5aa` | `4e8d31c83ecf82762b187b8b5994f28ac8a2de16e4f4fa0c457a0aa0d39c4143` | differs |
| FD inside | FD8 3145728 B `eb07c963…` | FD9 3145728 B `4a52da9a…` | same size, different sha256 |
| gzip blob | 1126709 B | 1141727 B | +15018 B |
| kernel_size | 1514759 | 1529777 | +15018 B |

BootShim, DTB, ramdisk and all header fields are identical to v8;
only the FD payload (and the resulting gzip size) changed.

## Device test pointer

`TEST-GUIDE.md` Step 1 (`fastboot boot`), using
`out/Mu-a71-boot9.img` in place of the guide's default filename.
No device test was run by this lane.

## FD10 note

Per the DG verdict recorded in `FD9-REPORT.md`, the next FD build drops
the 72288 B DisplayReEnablerDxe module (fv-trim-fix instead of fv-trim),
so the FD10 boot.img will differ again — repack from the FD10 artifact
with the same `--fd`/`--out` pattern and re-verify with a matching
harness.

## Logs

- `logs/phase-pack9-inventory.log` — input sizes + sha256 at lane start
- `logs/phase-pack9-pack.log` — production pack run (`pack_rc=0`)
- `logs/phase-pack9-test.log` — harness PASS (exit 0)
- `logs/phase-pack9-test-v8-discrimination.log` — harness vs v8 img FAIL (exit 1, expected)
- `logs/phase-pack9-test-seed.log` — harness `--seed` FAIL expected (exit 1)
- `logs/phase-pack9-repro.log` — repack to tmp byte-identical
- `logs/phase-pack9-final-recheck.log` — post-clean harness re-run + shas

Scratch `tmp/phase-pack9/` removed at end of lane. Re-running the
packer/harness recreates it; the harness needs only the Mu source
inputs + `out/SILICIUM_UEFI-windows9.fd`.
