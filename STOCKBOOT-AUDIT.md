# STOCKBOOT-AUDIT — stock BOOT image for Heimdall restore (lane EB)

## Verdict: NEGATIVE — no stock boot.img on host

No stock `boot.img` for DXB1 exists locally. The only DXB1 firmware file on
this host is the Samsung **BL** tarball, which contains bootloader/modem
firmware only — no `boot.img`, no `recovery.img`. No AP tarball for this
build is present anywhere under `/home/signalss/Downloads`. Therefore
`out/stock-boot-DXB1.img` is **not** delivered (this file is the NEGATIVE
statement / fallback record). No device operations were performed; no
Heimdall flash was executed by this lane. Host-only, read-only inventory.

## Source inventory

Source zip (the only A715F DXB1 firmware file found on host):

- Path: `/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
- Size: 50958440 bytes
- sha256: `a6d6fa4a569d4ee719e45ec40f76799390bc6a335e53f45a98abcd975ff3ee50`

Zip members (2):

| member | uncompressed size |
|---|---:|
| `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` | 64655472 |
| `_FirmwareInfo_Samfw.com.txt` | 719 |

Inner tar (`.tar.md5`) members (21) — read in memory, nothing extracted:

| member | size |
|---|---:|
| `abl.elf.lz4` | 1194380 |
| `xbl.elf.lz4` | 2752506 |
| `xbl_config.elf.lz4` | 23169 |
| `tz.mbn.lz4` | 829007 |
| `hyp.mbn.lz4` | 235374 |
| `devcfg.mbn.lz4` | 20979 |
| `aop.mbn.lz4` | 107425 |
| `bksecapp.mbn.lz4` | 52034 |
| `cmnlib.mbn.lz4` | 300079 |
| `cmnlib64.mbn.lz4` | 352759 |
| `keymaster64.mbn.lz4` | 143483 |
| `qupv3fw.elf.lz4` | 21261 |
| `sec.elf.lz4` | 3539 |
| `apdp.mbn.lz4` | 3262 |
| `msadp.mbn.lz4` | 3262 |
| `storsec.mbn.lz4` | 9518 |
| `vaultkeeper.mbn.lz4` | 875695 |
| `NON-HLOS.bin.lz4` | 41544433 |
| `dspso.bin.lz4` | 16088910 |
| `uefi_sec.mbn.lz4` | 71794 |
| `vbmeta.img.lz4` | 3339 |

No member is `boot.img` or `recovery.img` (also none ends with either name).
This is the expected BL-tarball shape: bootloader/modem only.

## AP tarball search (local only, no downloads)

Searched `/home/signalss/Downloads` recursively for `*A715F*`, `AP_*A715F*`,
`*A715F*DXB1*`, `AP_*DXB1*` (glob + `find`, maxdepth 4). Only hit: the BL
zip above. There is no AP tarball on this host.

Unlabeled loose files `boot.img`, `boot(1).img` … `boot(5).img`,
`recovery.img` exist in the Downloads root, but nothing ties them to the
DXB1 stock firmware tarball, so they were deliberately **not** used or
promoted as the stock restore image.

## Exact file needed

```
AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip
```

Obtain that exact AP tarball for build `A715FXXSBDXB1` from a trusted
Samsung firmware source and place it on the host. Inside the zip sits
`AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
and inside that tar sits `boot.img` (Samsung AP tars commonly store it as
`boot.img.lz4` — lz4-decompress before hashing/flashing; the hash that
matters is of the decompressed boot image), alongside `recovery.img`
(record its sha256 too when extracted — useful if stock recovery is ever
needed) and the other AP partitions.

## Header dump / PIT size comparison

Not applicable — no image was extracted, so there is no Android boot
header to dump: header_version, page size, kernel/ramdisk sizes and the
os_version/security-patch decode for DXB1 are all unknown until the AP
tarball above is present.

PIT comparison also not possible: `tmp/phase-flash-pit.txt` exists in the
project but contains only a failed Heimdall connection log
(`ERROR: Protocol initialisation failed!`) with no BOOT partition entry,
so the BOOT partition block count/size is unknown from available records.

## Restore command spec (NOT executed)

Once the AP tarball is on host, `boot.img` extracted (lz4-decompressed if
needed) to `out/stock-boot-DXB1.img`, header-parsed, sha256 recorded and
`scripts/test-stockboot.py` passing, the restore flash is:

```
heimdall flash --BOOT out/stock-boot-DXB1.img
```

Plain recovery steps:

1. Get the exact AP file named above onto the host; do not substitute a
   different regional/build AP tarball.
2. Extract `boot.img` from the AP tar to `out/stock-boot-DXB1.img`
   (decompress `boot.img.lz4` first if that is the stored form), record
   sha256, also record `recovery.img` sha256.
3. Put the phone in Download mode, connect USB.
4. Run `heimdall flash --BOOT out/stock-boot-DXB1.img` from the project
   root on the host.
5. Reboot the phone normally. Stock Android kernel/ramdisk should boot
   again.

Caveat: flashing stock `boot.img` restores the Android kernel/ramdisk in
the BOOT partition only. Other partitions are untouched by this restore —
the Mu flash being undone touched BOOT only (BOOT only was flashed), so
no other partition needs restoring for this path. It does not by itself
restore RECOVERY, DTBO, vbmeta or any other partition if those were ever
changed separately.

## Deliverables

- `STOCKBOOT-AUDIT.md` — this file (NEGATIVE statement / fallback).
- `scripts/test-stockboot.py` — stdlib check: in NEGATIVE mode re-inventories
  the BL zip/tar and asserts `boot.img`/`recovery.img` absence plus audit
  records; if `out/stock-boot-DXB1.img` later appears it strict-parses the
  Android boot header and rechecks sha256. Seed: flipped header magic in a
  tmp copy is rejected (see `logs/phase-stockboot-seed.log`).
- `logs/phase-stockboot-inventory.log`, `logs/phase-stockboot-harness.log`,
  `logs/phase-stockboot-seed.log`.
- `out/stock-boot-DXB1.img` — NOT delivered (does not exist locally).
