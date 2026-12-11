# WinPE partition/ESP image builder audit — Galaxy A71 (host-only, NOT flashed)

Lane DC. Host-side proof only: no device touched, no partition writes, no
`fastboot`/`adb` executed. `scripts/make-winpe-image.py` turns a WinPE file
tree (fixture stand-in for the Driverless WinPE zip) into a 64 MiB GPT image
with two FAT32 partitions carrying the identical tree, and
`scripts/test-winpe-image.py` proves it by parse-back (42 PASS / 0 FAIL,
`logs/phase-winpe-harness.log`; seed-only also ALL PASS,
`logs/phase-winpe-seed.log`). Kept image: `out/a71-winpe.img` (67,108,864 B,
sha256 `ba313521a0eeb77971105e5c8d08d9bd0d42725fede94b426e74b3f5a7a3633b`,
builder log `logs/phase-winpe-builder.log`). All scratch lived under
`tmp/phase-winpe/` and was removed at lane end.

Tools (host): `mkfs.fat` /usr/bin/mkfs.fat, mtools 4.0.50 (`mcopy`/`mmd`/`mdir`),
`wimlib-imagex` 1.14.5 present; `ntfs-3g` MISSING and not required (builder
logs it, never gates on it; FAT ESP/pe via `mkfs.fat -F32 -s1`, the guide's
own format flags). No fallbackESP method needed: the
`scripts/test-image-rehearsal.py` / `scripts/make-production-image.py` mtools
method was reused directly.

| Snapshot | sha256 | Size |
|---|---|---|
| `scripts/make-winpe-image.py` | `6752a86d57fa9c3855de2478e634b600458e5095bafebf7334158113e24cc2c7` | — |
| `scripts/test-winpe-image.py` | `e37300d6bfb6bf55ba9c49fa236e4b88600fac80807ced8fc365f7b129a0a560` | — |
| FD embedded (`out/SILICIUM_UEFI-windows8.fd`) | `eb07c96378856d172b328c18327e4616b4c59ca19b0aa9b6ce6ef7c51a3987e4` | 3,145,728 B |
| fixture `bootmgfw.efi` | `785ce70a7fa9731134672258bd2171fbc128498ea99a0872ce982f1fb6a645ab` | 4,128 B |
| fixture `BCD` | `19a00b630b25cb8557b277804e8aade0253c0c3f6bfe3d89f179e80e9f5c7b37` | 535 B |
| fixture `boot.sdi` | `1d7db1322c49f1a65d03019c53148848e2d4aa2bdf1b7b67f0ad02c513f5555c` | 1,047 B |
| fixture `winload.efi` | `a0bb299ee0f65106d4b022742c18f7c95405390525e11855dbf7b81959a6aa15` | 2,079 B |
| fixture `sources/boot.wim` (real, wimlib capture) | differs per capture (timestamps): harness `23d7aaa3…`, kept run `77b3240f…` | 3,032 B |
| harness image (tmp, 64 MiB) | `4295255882731cd431f7a3dd76f9fed1c5639ffa69f0b323cdec5d7eeba90183` | 67,108,864 B |
| kept image `out/a71-winpe.img` | `ba313521a0eeb77971105e5c8d08d9bd0d42725fede94b426e74b3f5a7a3633b` | 67,108,864 B |

## Guide layout evidence (fetched raw, 4,774 B)

Source: `https://raw.githubusercontent.com/Project-Silicium/Guides/main/General/OS/Windows-PE/README.md`
(fetched this lane into scratch, then removed). Line numbers refer to that file.

| # | Guide line (quote) | Meaning |
|---|---|---|
| 1 | L3-4: `> This Guide is Outdated! A Remaster will come soon.` | Whole guide is stale; treat layout as historical, verify on device. |
| 2 | L36: `[Driverless WinPE](https://drive.google.com/drive/folders/1-k4LwTuVw48e3Es_CIKPNf68CA9HXYRb)` | Recommended WinPE source (Google Drive folder). Not downloaded this lane. |
| 3 | L51-57 (Method 1): `We will now format the cust Partition to FAT32:` / `mkfs.fat -F32 -s1 /dev/block/by-name/cust` | Method 1 reuses a `cust` FAT32 partition. |
| 4 | L53-55: `# NOTE: Not all Devices have a cust Partition` | `cust` existence is device-specific, not guaranteed on A71. |
| 5 | L61-70 (Method 1): `mount /dev/block/by-name/cust /cust` … `adb push <Path to Windows PE Files> /cust/` | Tree is pushed to the partition root. |
| 6 | L71: `After that it should contain \`sources\`, \`efi\` and \`boot\`.` | **On-device root layout: `efi/`, `sources/`, `boot/` at partition root** — not nested under a subfolder, not an ESP-only `EFI/Microsoft` split. |
| 7 | L80-83 (Method 2): download `parted` and `gdisk`, push into `/workspace` | Method 2 edits the live GPT on-device. |
| 8 | L103: `⚠️ ***This Section can break your Device if you are not careful!*** ⚠️` | Guide itself warns the partition step is dangerous. |
| 9 | L116-119: `First delete userdada (This will erase all your Data in Android) and create it again but smaller:` / `(parted) mkpart userdata ext4 <Start> <End - 4GB>` | Shrink `userdata` by ~4 GB. Data loss is expected and stated. |
| 10 | L121-124: `After that create the Win PE Partition:` / `(parted) mkpart pe fat32 <End - 4GB> <End>` | **New GPT partition named `pe`, FAT32, last 4 GB of userdata.** |
| 11 | L128-133: `mke2fs -t ext4 /dev/block/sda<Number>` / `mkfs.fat -F32 -s1 /dev/block/sda<Number + 1>` | Format `pe` FAT32 (-s1: one sector per cluster). |
| 12 | L137-143 (Method 2 copy): `mount /dev/block/by-name/pe /mnt/pe` … `adb push <Path to WinPE Files> /mnt/pe/` | Same push-to-root as Method 1. |
| 13 | L144: `Reboot into UEFI and thats it! You successfully installed Windows PE!` | Boot entry = reboot into UEFI; guide gives no Boot####/BCD detail. |

Renegade bootmenu page (`https://renegade-project.tech/en/config/bootmenu`,
fetched this lane; plain curl returned 0 B, browser-UA curl returned 200 /
13,430 B) says: “edk2-msm uses SimpleInit as boot manager. You can configure
it by modifying simpleinit.static.uefi.cfg in logfs partition” and
“SimpleInit will detect Windows automatically, so there’s no need to add
Windows boot entry.” Its tested example (“Example of booting to Windows PE”)
is:

```
pe {
    mode = "efi"
    desc = "Windows PE"
    show = true
    enabled = true
    icon = "distributor-logo-windows.svg"
    extra {
        efi_file = "@part_pe:\\efi\\boot\\bootaa64.efi"
    }
}
```

with `locates { part_pe { by_disk_label = "gpt" by_gpt_name = "pe" } }`.
So Renegade's entry point is `\efi\boot\bootaa64.efi` on the partition named
`pe` — consistent with guide row 6 (`efi/` at pe root).

### Layout decision (builder)

Guide layout is a **dedicated FAT32 partition (`pe` Method 2, or `cust`
Method 1) with the WinPE tree at its root**. Mu-Silicium A71 instead boots by
standard EDK2 enumeration (see next section), whose well-known path is the
ESP `\EFI\Microsoft\Boot\bootmgfw.efi`. To satisfy both without picking a
loser on a host-only proof, the builder writes **both** partitions with the
identical tree preserved verbatim:

- `ESP` (GPT type `C12A7328-F81F-11D2-BA4B-00A0C93EC93B`, name `ESP`, FAT32)
  LBA 34–65569 (32 MiB): `EFI/Microsoft/Boot/{bootmgfw.efi,BCD,boot.sdi,winload.efi}`,
  `sources/boot.wim`, synthesized `EFI/BOOT/BOOTAA64.EFI`, optional FD at
  `/EFI/BOOT/SILICIUM_UEFI.fd`, `A71WINPE.txt`.
- `pe` (GPT type basic-data `EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7`, name `pe`,
  FAT32) LBA 65570–131037: same tree at partition root (guide Method 2).

`--size-mib` default 64 (ESP = half, min 16 MiB); `--esp-mib` overrides the
split. Required files checked case-insensitively before any output is
written: `EFI/Microsoft/Boot/bootmgfw.efi`, `EFI/Microsoft/Boot/BCD`,
`sources/boot.wim`; each missing file is named (`FAIL missing required PE
file: sources/boot.wim …`) and the builder exits 1 with no image.
`EFI/BOOT/BOOTAA64.EFI` is synthesized as a copy of `bootmgfw.efi` when the
tree lacks one (logged `SYNTH …`), giving Renegade's `@part_pe:\efi\boot\bootaa64.efi`
entry point and the standard UEFI fallback path.

## Renegade bootmenu vs Mu: which applies to Mu-Silicium A71?

**Renegade's SimpleInit `pe {}` entry does NOT directly apply to Mu.**
Mu-Silicium (a71Pkg/SiliciumPkg) uses standard EDK2 Boot####/BootOrder
variables: `Platforms/Samsung/a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.c`
registers a load option and puts it “first in BootOrder before BDS
enumerates boot options” using “Only standard UEFI variables … (Boot####,
BootOrder)”, and `Silicon/Silicium/SiliciumPkg/Library/SecureBootHandlerLib/SecureBootHandler.h`
defines `EFI_BOOTMGFW_FILE_PATH L"\\EFI\\Microsoft\\Boot\\bootmgfw.efi"`.
No `simpleinit`/`bootmenu` references exist in a71Pkg, SiliciumPkg, or
`build_uefi.py` (grep this lane). Honest translation: on Mu, PE boots when
BDS enumeration (or an EDK2 Boot Manager entry the user creates) reaches
either the ESP `\EFI\Microsoft\Boot\bootmgfw.efi` or the pe-partition
`\EFI\BOOT\BOOTAA64.EFI` fallback. Whether Mu's BDS auto-enumerates the
`pe` partition fallback is **UNKNOWN until tested on device**.

## UNKNOWN rows (guide outdated / zip not downloaded)

| Question | Status |
|---|---|
| Driverless WinPE zip exact contents, case, sizes | UNKNOWN — Google Drive folder not downloaded this lane |
| `boot.sdi` canonical location (`\EFI\Microsoft\Boot\` vs `\boot\`, guide row 6) | UNKNOWN — fixture uses `EFI/Microsoft/Boot/boot.sdi` |
| `EFI/BOOT/BOOTAA64.EFI` present in zip? | UNKNOWN — builder synthesizes from `bootmgfw.efi` if absent |
| `cust` partition exists on Galaxy A71? | UNKNOWN — guide warns not all devices have it |
| Mu BDS auto-enumerates `pe` fallback without a Boot#### entry? | UNKNOWN until device test |
| Zip BCD device paths point at `pe` partition or USB/install media? | UNKNOWN — may need offline `bcdedit /store` fix |
| Real WinPE tree fits 64 MiB total? | Almost certainly NO (fixture only proves layout); recompute `--size-mib` from real tree size + FD + margin before building |

On Driverless WinPE arrival, verify presence/case of: `efi/microsoft/boot/bootmgfw.efi`,
`efi/microsoft/boot/bcd`, `efi/microsoft/boot/winload.efi`, `boot.sdi` (either
location), `sources/boot.wim` (+ `wimlib-imagex info` index/size),
`efi/boot/bootaa64.efi`, any `boot/` directory contents, `winpeshl.ini` /
`startnet.cmd`, and whether any driver `.inf` tree is present (“Driverless”
implies none — confirm, do not assume).

## Verified (host, this lane)

- Tools: `mkfs.fat`, mtools 4.0.50, `wimlib-imagex` 1.14.5 present;
  `ntfs-3g` MISSING, logged `not required by this builder`, never gated.
- Builder exit 0; GPT parse PASS: protective MBR `55aa`, primary+backup
  header CRCs, entries CRC, 32×128 shape; ESP LBA 34–65569, pe LBA
  65570–131037; ESP files=6, pe files=6 (5 fixture + synthesized BOOTAA64).
- Parse-back via mtools (extracted FAT slices, `mdir -/`, `mcopy` out):
  `bootmgfw.efi`, `BCD`, `sources/boot.wim`, `BOOTAA64.EFI` hash-equal to
  fixture on **both** ESP and pe; FD hash-equal to
  `out/SILICIUM_UEFI-windows8.fd` on ESP iff `--fd` given; no-FD run asserts
  FD absent. Harness: 42 PASS / 0 FAIL.
- Seed: fixture tree missing `sources/boot.wim` → builder exit 1,
  `FAIL missing required PE file: sources/boot.wim`, no image written
  (`SEED-DETECTED` in both full and `--seed-only` logs).
- Prior proof reused (not re-run): `IMAGE-E2E-AUDIT.md` ESP builder
  (bootmgfw hash==fixture, BCD, FD, 766 drivers) is the same mtools/GPT
  method; `out/Mu-a71-boot.img` is CZ-packed UEFI only and needs this
  ESP/pe bootmgfw chain behind it.

## Exact user steps AFTER UEFI boot is proven (NOT executed host-side)

> **DANGER — read this before touching partitions.**
> Shrinking `userdata` with `parted` **erases everything in Android
> userdata** (guide row 9 says so itself). If you delete the wrong
> partition number, or pick wrong Start/End values, you can wipe the
> phone's storage or leave it unbootable. Back up **everything** first.
> Check `(parted) print` twice before `rm`. The commands below are a
> checklist for later, on your device, at your risk. None of them were
> run by this lane, and nothing here flashes the builder GPT image onto
> the phone — the builder image is a host-side carrier/proof; on device
> you push the *contents* of the tree into the new `pe` partition.

1. Back up all data. Download the Driverless WinPE zip (guide row 2),
   extract it, verify the expected-files list above, then build the real
   image with a size that fits the real tree, e.g.:
   `python3 scripts/make-winpe-image.py --pe-dir <extracted> --out out/a71-winpe.img --size-mib <N> --fd out/SILICIUM_UEFI-windows8.fd`
2. Prove Mu boots (temporary, does not flash): `fastboot boot out/Mu-a71-boot.img`
   and confirm the UEFI console/BDS comes up.
3. In a custom recovery with adb (guide Method 2), push `parted`/`gdisk`
   to `/workspace`, then `parted /dev/block/by-name/sda`, note userdata
   Start/End/Number from `print`, `rm <Number>`, recreate userdata smaller,
   `mkpart pe fat32 <End - 4GB> <End>`, `quit`; format userdata ext4 and
   `pe` with `mkfs.fat -F32 -s1` (guide rows 9–11). A `fastbootd` session
   (`fastboot reboot fastboot`) only resizes *logical* super partitions;
   it does not replace the physical userdata shrink above — do not
   `fastboot flash` the whole-disk builder image over the phone.
4. Mount `pe` (`mount /dev/block/by-name/pe /mnt/pe`) and push the tree
   **contents** so `efi/`, `sources/`, `boot/` sit at the pe root:
   `adb push <extracted>/. /mnt/pe/` (guide row 12, contents not the folder).
   Equivalently, push the pe-partition slice extracted from the builder
   image. Verify with a directory listing on device.
5. Reboot into UEFI (`fastboot boot out/Mu-a71-boot.img` again) and boot
   Windows PE: either BDS enumerates the ESP `bootmgfw.efi` / pe
   `BOOTAA64.EFI` fallback, or create a Boot#### entry in the EDK2 Boot
   Manager pointing at `\EFI\BOOT\BOOTAA64.EFI` on the `pe` volume.
6. At the PE prompt, confirm `sources\boot.wim` loaded. If bootmgfw/BCD
   fails or BCD points at install media, fix the BCD offline
   (`bcdedit /store <BCD>`) on a Windows host — device path UNKNOWN (row above).

## Integration: pack-bootimg chain

```
out/SILICIUM_UEFI-windows8.fd
  | scripts/pack-bootimg.py  (BootShim + FD --gzip(mtime=0)--> blob + a71.dtb
  |                           --mkbootimg.py header_version 1--> boot.img)
  v
out/Mu-a71-boot.img --fastboot boot--> Mu EDK2 BDS (Boot####/BootOrder enumeration)
  +--> ESP  \EFI\Microsoft\Boot\bootmgfw.efi --> BCD --> winload.efi --> \sources\boot.wim
  +--> pe   \EFI\BOOT\BOOTAA64.EFI  (fallback / user Boot#### entry)
scripts/make-winpe-image.py --fd embeds the same windows8 FD at
  ESP /EFI/BOOT/SILICIUM_UEFI.fd (reference/rescue copy; Mu loads the FD
  from the boot.img kernel, not from the ESP).
```

Reproduce: `python3 scripts/test-winpe-image.py` (full),
`python3 scripts/test-winpe-image.py --seed-only`,
`python3 scripts/make-winpe-image.py --pe-dir <tree> --out out/a71-winpe.img --size-mib 64 --fd out/SILICIUM_UEFI-windows8.fd`.
Scratch `tmp/phase-winpe/` (guide fetch, fixtures, probe images) removed at
lane end; the harness recreates it on demand.
