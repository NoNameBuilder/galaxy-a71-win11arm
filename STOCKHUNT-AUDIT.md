# STOCKHUNT-AUDIT — deep local search for stock A715F AP / boot.img (lane STOCKHUNT)

## Verdict: NEGATIVE — no AP_DXB1 container, no stock DXB1 boot.img on host

Host-only search. No device ops. No web downloads. No git ops.
`out/stock-boot-DXB1.img` is **not** delivered.
Scratch was only `tmp/phase-stockhunt/` (cleaned, see cleanup below).

## Exact file needed

```
AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip
```

Inside it: `...tar.md5` tar, inside that `boot.img` (commonly `boot.img.lz4`,
lz4-decompress before flashing) and `recovery.img`.
Absent everywhere searched (0 loose, 0 nested in big archives).

## Search scope and counts (embedded manifest)

- Root: `/home/signalss`, maxdepth 6, names `*A715F*`, `AP_*`, `*boot*.img`
  (plus `boot.img.lz4` tag), excluding `.git`, `node_modules`,
  `__pycache__`, any `tmp/phase-*` scratch.
- Files scanned: 868180
- Name hits: 266 = `boot.img` 217 + `AP_` 38 + `boot*.lz4` 6 + `A715F` 4 + `A715F,boot.img` 1
- Hits by top dir: a71-mainline 108, a71 87, Downloads 16, root-my-galaxy-s931b 15,
  a71-work 10, work 10, .clones 5, pa1q-kernel 5, galaxy-a71-win11arm 4, dzif 3,
  .cache 1, .var 1, `/home/signalss/boot.img` 1.
- Downloads (depth ≤6, same exclusions): 592 files; name hits 16 = BL zip (below)
  + 15 loose `*boot*.img` in Downloads root.
- Downloads subdirs, full recursive lists in `logs/phase-stockhunt-probe.log`:
  Archives 129 files, Images 14 files, Misc 4 files. No A715F/AP_/boot hit in any.
- `a71` / `a71-mainline` / `a71-work` firmware-ish dirs are included in the
  whole-home walk above (87 / 108 / 10 hits, all test/Mu/phoenix/mainline boots
  or `ap_*` s390 source files, except the one A715F-named boot below).
- `AP_` 38 hits are all s390 crypto sources (`ap_bus.c`, `ap_card.c`, …).
  Samsung-shaped loose AP files (`AP_*.tar*` / `AP_*.zip` / `AP_*.md5`): 0.

Logs: `logs/phase-stockhunt-search.log` (walk, size+mtime per hit),
`logs/phase-stockhunt-probe.log` (headers, subdirs, big-archive members),
`logs/phase-stockhunt-kernel2.log` (boot-stock kernel/ramdisk probe).

## Big archives >100MB: nested-AP check

- `.zip` / `.tar` / `.tar.md5` / `.tgz` / `.tar.gz` / `.tar.xz` >100MB: 100 files.
- Candidates member-listed (filtered): 101 (100 big + BL A715F zip).
- Member filter: `A715F`, `DXB1`, leading `AP_`, `boot.img`, `boot.img.lz4`.
  A715F/DXB1 member hits: 0.
- Only `AP_` member found: `AP_S931BXXUCDZIF_..._MULTI_CERT_meta_OS17.tar.md5`
  inside `/home/signalss/Downloads/SAMFW.COM_SM-S931B_EUX_S931BXXUCDZIF_fac.zip`
  (28837725506 bytes, 5 members: BL/AP/CP/HOME_CSC/CSC for SM-S931B).
  Wrong device/build, not A715F DXB1. No other big archive nests an AP tar.
- Samsung BL tars for S931B (35 members each, >100MB) also checked: no boot/A715F.

## Only A715F-named firmware on host: BL zip (no boot)

- `/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
  size=50958440 sha256=a6d6fa4a569d4ee719e45ec40f76799390bc6a335e53f45a98abcd975ff3ee50
- Zip members (2): inner `.tar.md5`, `_FirmwareInfo_Samfw.com.txt`.
- Inner tar members (21): abl/xbl/xbl_config/tz/hyp/devcfg/aop/bksecapp/cmnlib/
  cmnlib64/keymaster64/qupv3fw/sec/apdp/msadp/storsec/vaultkeeper/NON-HLOS/
  dspso/uefi_sec/vbmeta — all `.lz4`. No `boot.img`, no `recovery.img`.
  (Re-verified by harness; same finding as STOCKBOOT-AUDIT.md lane EB.)

## A715F substring files (5) — all accounted for

1. `.cache/mesa_shader_cache/…a715f…` shader hash name, 2465 B. False positive.
2. `.var/…Discord/cache/mesa_shader_cache/…a715f…`, 492 B. False positive.
3. BL zip above. Bootloader only.
4. `/home/signalss/a71-work/a715f.config` (179559 B): Lineage kernel config
   header `Linux/arm64 4.14.336`. Not firmware.
5. `/home/signalss/a71-work/boot-stock-a715f.img` — see disqualification next.

## Loose candidate disqualified: boot-stock-a715f.img is NOT stock DXB1

Found only by this deep search (EB searched Downloads top level only).
Name suggests stock; content proves otherwise. Do not flash as DXB1 restore.

- Path: `/home/signalss/a71-work/boot-stock-a715f.img`
- size=67108864 sha256=85ffbaad37307ac86c52ac80402525a58f103d77bad501b4534e6d27ee2e40e7
- Header: magic `ANDROID!`, page_size=4096, header_version=2,
  kernel_size=17391320, ramdisk_size=1356811, second_size=0,
  os_version_raw=536871339, decode Android 16.0.0, patch 2026-11.
  DXB1 is a 2024 build; Android 16 / Nov 2026 cannot be it.
- Kernel gzip stream decompressed: 49143832 B,
  sha256=59159f273158eed38b62355f30c7e2bc77f11bd81a1eb8d74cb1cb7863ac1712
  `Linux version 4.14.336+ (root@e27101928a35) (Android … clang version 21.0.0 …)`
  `#1 SMP PREEMPT Wed Nov 18 02:42:02 UTC 2026`
- Ramdisk gzip decompressed 1443680 B contains Magisk strings
  (`magisk`, `.magisk/rootdir/init`, `/data/magiskinit`).
- DTB appended in kernel stream (388050 B) sha256 prefix `451e5946f841fab9`,
  identical to `/home/signalss/a71-work/tmp/boot-lineage-os.img`
  (same os_version, kernel `#1 SMP PREEMPT Wed Nov 25 06:10:42 UTC 2026`,
  same DTB, Magisk ramdisk). That DTB identity is why
  `a71/hakios/.../docs/verification.md` called it a stock boot image:
  it is the stock **LineageOS** boot backup pulled from the phone, not
  Samsung DXB1 stock. Kernel build Nov 2026, clang 21, builder root@hash
  also rule out a Samsung ship build.
- Harness re-checks sha, os_version decode, kernel date string, Magisk
  ramdisk from the live file. If this file changes, harness fails.

Other loose boots are likewise not DXB1 stock (headers in probe log):
Downloads root 15 boots mostly os_version=0 repacked Mu/test images
(`SILICI…` kernel, 1.3MB–85MB); `boot(4).img` is a 4.19.325-cip132
Oct 2026 kernel (S931B-class control, different DTB); a71/a71-mainline
boots are phoenix/displaydxe/mainline test builds; dzif/root-my-galaxy
boots are S931B. None carries A715F/DXB1 provenance. None promoted.

## xbl.elf distinction (not Android boot)

Task-named `tmp/phase-stockxbl/xbl.elf`: absent at probe time.
Present instead: `tmp/stockxbl/xbl.elf` (4194304 B) and
`/home/signalss/a71/artifacts/android/partitions/full-20261202/xbl.elf`.
Both start `7f 45 4c 46` (ELF), not ANDROID!. Bootloader XBL from the
BL tar. Excluded from boot search by name and by type; never a candidate.

## Recovery alternative — plain statement

`recovery.img` is also inside the needed AP tar, but
sideload stock recovery in current recovery mode cannot restore boot.
Stock recovery
sideload / Apply-update accepts a signed OTA package for system/vendor
slots; it does not write a raw `boot.img` to the BOOT partition.
Current phone recovery `adb shell` (stock recovery shell is restricted,
unrooted) does not expose a usable `/dev/block` boot-partition pull:
no root, by-name block devices are not readable that way. Spec only,
no device probing in this host-only lane: a boot pull would need a
rooted custom recovery (`dd if=/dev/block/by-name/boot of=/sdcard/…`)
or Download-mode Heimdall, neither attempted here.

## Restore command spec (NOT executed)

Once the exact AP file above is on host, extract `boot.img`
(lz4-decompress if stored as `boot.img.lz4`), parse header, record sha,
then from project root in Download mode:

```
heimdall flash --BOOT out/stock-boot-DXB1.img
```

## Deliverables and cleanup

- `STOCKHUNT-AUDIT.md` — this file (NEGATIVE).
- `scripts/test-stockhunt.py` — NEGATIVE harness: embedded counts above,
  stock path absent, BL re-inventory, boot-stock disqualifiers re-checked
  live. `<image>` mode strict-parses one image (seed flips land here).
  Internal seed: flipped magic on a synthetic valid header is rejected.
- `logs/phase-stockhunt-search.log`, `logs/phase-stockhunt-probe.log`,
  `logs/phase-stockhunt-kernel2.log`, `logs/phase-stockhunt-seed.log`,
  `logs/phase-stockhunt-harness.log`.
- `out/stock-boot-DXB1.img` — NOT delivered (does not exist locally).
- Scratch `tmp/phase-stockhunt/` cleaned after seed log; harness then
  re-run post-cleanup must PASS (see harness log).
