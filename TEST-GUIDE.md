# Galaxy A71 (SM-A715F) — end-user device test guide

This guide is for the phone owner. It takes you through three tests, in
order of risk: a temporary UEFI boot that writes nothing to the phone,
a Windows PE (WinPE) test that repartitions your phone storage, and a
later full-Windows step that is not ready yet.

Honest status first. Everything in this project was built and checked
on a computer only (`FD8-REPORT.md`, `BOOTIMG-AUDIT.md`,
`RELEASE-AUDIT.md`). No Windows boot has been proven on a real Galaxy
A71 yet (boot10 was later device-flashed and hangs at the DxeCore
Length ASSERT — see the 2026-12 update §5; that is still not a
Windows boot). Even if Step 2 works, that means the WinPE installer
environment boots — it does **not** mean full Windows installs or runs
yet on this phone (see Step 3). Mu-Silicium's own status table marks
its SM7150 sister (phoenix) as Windows Boot ❌, and its surya sister is
Windows-PE/UEFI-only in the same sense.

Snapshot note: the WinPE step below follows `WINPE-AUDIT.md` (lane DC),
which had landed when this guide was written. That audit is host-side
proof only — every on-device command is still marked MUST-VERIFY
ON DEVICE below.

## Safety rules — read before touching the phone

1. **Unlocking the bootloader wipes the phone and trips Knox.**
   Unlocking an already-locked bootloader erases all user data, and
   Samsung's Knox e-fuse is blown permanently — re-locking or flashing
   stock firmware does not undo it. Samsung Pay and Secure Folder stop
   working for good. This guide assumes your bootloader is **already
   unlocked**; it contains no unlock steps. If it is not unlocked, stop
   here and back up first.
2. **Step 1 writes nothing. Do not flash anything.** `fastboot boot`
   loads the image into RAM for one boot only; the phone's own boot
   partition is untouched and the phone returns to stock Android on the
   next reboot. Never run `fastboot flash`, and never flash the
   whole-disk images mentioned in Step 2 to the phone.
3. **Step 2 erases Android userdata. Back up everything first** —
   photos, messages, authenticator codes, everything. There is no undo.

## Prerequisites

- **Exact model: SM-A715F only.** Check Settings → About phone → Model
  name, or the Download Mode screen, which shows the model. The Galaxy
  A71 5G phones (SM-A716*) are different phones (different chip) and
  are excluded entirely — the image in this guide has the wrong device
  tree for them and can brick them. DS (dual-SIM) and regional SM-A715F
  variants of the same board are the target (`INVENTORY.md`).
- **Already-unlocked bootloader** (see safety rule 1). This project
  provides no unlock or exploit steps.
- **A USB data cable** (not charge-only), plugged directly into the
  computer. Try a second cable if the phone is not detected.
- **`fastboot` and `adb` from Android platform-tools.** Install source:
  Google's official platform-tools package at
  https://developer.android.com/tools/releases/platform-tools
  (zip for Linux/Windows/macOS; on Linux, your distro package
  `android-tools-fastboot` / `android-tools-adb` provides the same
  binaries). Unzip it and put the folder on your PATH, or run the tools
  from inside the folder. Check with `fastboot --version` and
  `adb --version`.
- **Battery charged to at least 50%.** Do not start a test on a low
  battery.
- **The release files, hash-checked.** From the GitHub release
  `v0.1.0-alpha` (`RELEASE-AUDIT.md`): `Mu-a71-boot.img`,
  `SILICIUM_UEFI-windows8.fd`, `SHA256SUMS.txt`. On this development
  host they are at `out/Mu-a71-boot.img` and
  `out/SILICIUM_UEFI-windows8.fd`. Verify before use:
  `(cd out && sha256sum -c ../SHA256SUMS.txt)` — both lines must say OK.
  If anything else differs from the table in `RELEASE-AUDIT.md`, stop.

## Step 1 (safe): temporary UEFI boot — nothing is written

This step only proves that the Mu-Silicium UEFI firmware starts on your
phone. It does not boot Windows and it writes nothing to the phone.

1. Power the phone off. Enter fastboot mode: hold **Volume Down +
   Power** until the fastboot screen appears. (If instead the blue
   Download Mode screen appears, that is Samsung's own flashing mode —
   note it, and see the troubleshooting table; on an unlocked
   bootloader the fastboot screen is the one `fastboot boot` needs.)
2. Connect the USB cable. On the computer, confirm the phone is seen:

   ```bash
   fastboot devices
   ```

   You should see one line with your serial number and the word
   `fastboot`. If nothing appears, see the troubleshooting table —
   do not continue.
3. Boot the image temporarily:

   ```bash
   fastboot boot out/Mu-a71-boot.img
   ```

   (`out/Mu-a71-boot.img` is the release boot image packed by
   `scripts/pack-bootimg.py` from the FD8 firmware
   `out/SILICIUM_UEFI-windows8.fd`; see `BOOTIMG-AUDIT.md`. If you
   downloaded the release asset, use that copy of the same file.)

4. **Expected:** the Mu-Silicium UEFI console and/or the EDK2 Boot
   Manager menu appears (this firmware has no Setup screen — on module
   evidence it enumerates boot options and falls back to
   `\EFI\BOOT\BOOTAA64.EFI` / the Windows Boot Manager path). Navigation
   uses the phone's own buttons via A71KeysDxe — verified in that
   driver's source (`A71KeysCore.c`, mKeyFor table):
   **Volume Up = previous entry, Volume Down = next entry, Power =
   Enter (select).** There is no touchscreen input in UEFI and no USB
   keyboard (no USB host driver exists in this firmware), so the
   buttons are the only input.
5. **Leaving Step 1:** reboot. The temporary boot changed nothing on
   disk, so the phone returns to stock Android. From fastboot,
   `fastboot reboot` works; from a hung UEFI screen, use the recovery
   below.

Black screen / hung screen recovery: hold **Volume Down + Power for
10–20 seconds** until the phone force-reboots. Then boot Android
normally (or re-enter fastboot/Download Mode as needed). A failed temp
boot cannot erase your data because nothing was written.

Two honest caveats for Step 1: whether Samsung's bootloader (ABL)
accepts this custom boot image via `fastboot boot` on your unit
(vbmeta/AVB state) is **unproven** (`BOOTIMG-AUDIT.md`), and if the
image loads but the display stays black, that is a firmware/display
result to report back — not something to fix by flashing.

**Known FD9 hang (device-tested 2026):** the FD9 image
`out/Mu-a71-boot9.img` was flashed with heimdall on an SM-A715F,
reached the early UEFI memory-init console, printed a DXE Heap
memory-region message, then hung with no UEFI UI. That hang is a
known FD9 issue — it is not a Step 1 result for the FD8 release
image above (`Mu-a71-boot.img` is host-verified, **not
device-tested**). See the DXE Heap row in Troubleshooting below; do
not repeatedly flash the same FD9 image.

## Step 2: WinPE test path — repartitions userdata, back up first

> **DANGER — this step erases Android userdata.**
> The WinPE test needs its own partition on the phone's storage.
> Creating it shrinks `userdata`, and Android data on `userdata` is
> **erased in the process** (the Silicium guide says so itself).
> Back up everything first (safety rule 3). Check `(parted) print`
> twice before `rm`. Wrong partition numbers or wrong start/end values
> can wipe the phone's storage or leave it unbootable. The commands
> below are from `WINPE-AUDIT.md` ("Exact user steps AFTER UEFI boot is
> proven", lane DC, host-only proof). They were **not** executed by any
> host lane, so every on-device command here is **MUST-VERIFY ON
> DEVICE**. Note the correction to common advice: a `fastbootd`
> session only resizes *logical* (super) partitions — it does **not**
> replace the physical `userdata` shrink below, and the whole-disk
> builder image must **never** be `fastboot flash`ed over the phone;
> on device you push the *contents* of the WinPE tree into the new
> `pe` partition. Whole-image `dd` of `out/a71-winpe.img` to any
> device block is **prohibited** (it would stamp a foreign
> PMBR+GPT+ESP at offset 0) — only the exact `pe` partition slice
> (§5B in `WINPEDEPLOY-AUDIT.md`, step 5 below) may be `dd`ed.
> The shrink is the exact `pe` slot, 838825984 B (≈800 MiB), not
> 4 GiB (step 4 below).

1. Finish Step 1 first and confirm UEFI boots. Do not attempt this step
   until Step 1 works.
2. Download the Driverless WinPE zip (the recommended source in the
   Silicium Guides page `General/OS/Windows-PE/README.md`):
   https://drive.google.com/drive/folders/1-k4LwTuVw48e3Es_CIKPNf68CA9HXYRb
   Extract it. Verify the tree contains `efi/microsoft/boot/bcd`,
   `sources/boot.wim`, and `efi/boot/bootaa64.efi`. The zip tree
   itself has **no** `efi/microsoft/boot/bootmgfw.efi` — the live
   builder synthesises it inside the built image (step 3), so for a
   direct contents-push of the extracted tree you must copy it in
   yourself (step 5).
3. Build the host-side carrier image with the proven params for this
   **real** tree (`WINPEDEPLOY-AUDIT.md` §5.0 / `WINPEBUILD-AUDIT.md`
   §2 — do not rely on builder defaults, which silently rescale both
   slots for any other `--size-mib`):

   ```bash
   python3 scripts/make-winpe-image.py --pe-dir <extracted> --out out/a71-winpe.img --size-mib 1600 --esp-mib 800 --fd out/SILICIUM_UEFI-windows8.fd
   ```

   Built+verified artifact: `out/a71-winpe.img` 1677721600 B
   (1600 MiB), sha256
   `b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7`
   (`WINPEBUILD-AUDIT.md` §4). Layout: ESP 800 MiB exact
   (838860800 B, LBA 34–1638433, byte offset 17408) and `pe`
   838825984 B (799.967 MiB, LBA 1638434–3276765, byte offset
   838878208). This produces the image with the tree on both slices
   (guide Method-2 layout). It is a carrier/proof — you do not flash
   it whole; in step 5 you push the tree contents (or `dd` the `pe`
   slice only; the ESP slice is not deployed anywhere — step 5).
4. In a custom recovery with `adb` (this step needs a recovery that
   provides `adb` and lets you push `parted`/`gdisk` — the stock
   recovery cannot do this): push `parted` and `gdisk` into
   `/workspace`, run `parted /dev/block/by-name/sda`, note the
   `userdata` partition number/start/end from `print` (twice, before
   any `rm`) — number `<N>`, start `U0s`, end `U0e` are **UNKNOWN**
   until that `print`. Shrink `userdata` by the exact `pe` slot —
   create `pe` only, no ESP partition in the primary deploy:
   1638332 sectors = 838825984 B (≈800 MiB, 799.967 MiB), **not**
   4 GiB. Sector-exact (`WINPEDEPLOY-AUDIT.md` §5.1; GPT tail
   caveat: `<U0e>` must mean the old `userdata` end = last usable
   LBA, disk-end−34, **not** disk end — `pe` end past `U0e`
   overlaps the 34-sector backup GPT header; let `parted` itself
   rewrite primary+backup GPT on `quit`, never hand-`dd` GPT
   sectors):

   ```text
   parted /dev/block/by-name/sda
   print                                  ; confirm N, U0s, U0e twice
   rm <N>                                 ; deletes old userdata (erase)
   mkpart userdata ext4 <U0s> <U0e-1638332>
   mkpart pe fat32 <U0e-1638331> <U0e>    ; 1638332 sectors exactly
   print                                  ; VERIFY pe = 1638332s / 838825984B, end <= U0e, backup header intact
   quit                                   ; parted writes primary+backup GPT
   ```

   If this recovery build forces 1 MiB alignment, the
   alignment-safe allocation is 1638400 sectors (800 MiB exact,
   +68 sectors): `userdata` end `<U0e-1638400>`, `pe` start
   `<U0e-1638399>` — verify the printed `pe` size either way
   (1638332 sectors puts `pe` at 1980 mod 2048, not 1 MiB-aligned).
   Format (guide tokens; `<N>` UNKNOWN until `print`, and whether
   `/dev/block/by-name/pe` / `/dev/block/sda<N+1>` aliases both
   exist in the recovery build is **MUST-VERIFY ON DEVICE**):

   ```bash
   mke2fs -t ext4 /dev/block/sda<N>
   mkfs.fat -F32 -s1 /dev/block/sda<N+1>   # push method only; skip for slice-dd (step 5)
   ```
5. Deploy by **contents-push** (primary). First ensure the pushed
   tree carries `bootmgfw.efi` (`WINPEDEPLOY-AUDIT.md` M6): if
   pushing the extracted zip tree directly, copy it in —

   ```bash
   cp <extracted>/efi/boot/bootaa64.efi <extracted>/efi/microsoft/boot/bootmgfw.efi
   ```

   (the builder's synthesis of this file happens only inside the
   built image, so a literal push of `<extracted>` would lose it;
   the `pe`-root `EFI/BOOT/BOOTAA64.EFI` fallback path exists either
   way). Then mount and push the tree **contents** (not the folder)
   so `efi/`, `sources/`, `boot/` sit at the `pe` root:

   ```bash
   mount /dev/block/by-name/pe /mnt/pe
   adb push <extracted>/. /mnt/pe/
   ```

   Verify with a directory listing on device (`efi/`, `sources/`,
   `boot/` at the `pe` root).

   Equivalent alternative — `dd` the `pe` **slice only** (never the
   whole image; offsets/LBAs from `WINPEDEPLOY-AUDIT.md` §1/§5.2B).
   On the host, extract the slice (or the tree via `mcopy`):

   ```bash
   dd if=out/a71-winpe.img of=<host_pe_slice> bs=512 skip=1638434 count=1638332
   MTOOLS_SKIP_CHECK=1 mcopy -s -i out/a71-winpe.img@@838878208 '::/' <host_pe_tree>/
   ```

   (`<host_pe_tree>` then feeds the `adb push` above.) On device,
   with `pe` **not** mounted for the `dd`:

   ```bash
   adb push <host_pe_slice> /workspace/pe.fat
   dd if=/workspace/pe.fat of=/dev/block/by-name/pe bs=512 count=1638332
   ```

   Dest `/dev/block/by-name/pe` is the guide mount token; the
   alternate `/dev/block/sda<N+1>` (`<N>` UNKNOWN until `print`)
   may be used only if `print`/recovery shows that is the `pe`
   device. If this method is used, skip the `mkfs.fat` on `pe`
   above — the slice is already FAT32.

   ESP slice — **not deployed anywhere.** `pe` already carries the
   identical boot content (`EFI/BOOT/BOOTAA64.EFI` and
   `EFI/Microsoft/Boot/bootmgfw.efi`+BCD), so the primary deploy
   creates/tests `pe` only (1638332 sectors = 838825984 B,
   `skip=1638434 count=1638332` above). Whole-image `dd` and
   `fastboot flash out/a71-winpe.img` remain prohibited.

   <details><summary>Contingency only — ESP partition if BDS ignores `pe`</summary>
   Only if BDS does not find the `pe` files: shrink 3276732s,
   `userdata [U0s, U0e-3276732]`, ESP `[U0e-3276731, U0e-1638332]`
   host-extract ESP slice `dd if=out/a71-winpe.img of=<host_esp_slice> bs=512 skip=34 count=1638400`, then (only after `print` identifies the ESP device) device-write that slice to the ESP partition only — never the whole image, `pe [U0e-1638331, U0e]`
   (`skip=1638434 count=1638332`);
   ESP device token UNKNOWN until `print` — MUST-VERIFY ON DEVICE.
   </details>
6. Reboot into UEFI again (`fastboot boot out/Mu-a71-boot.img`) and
   boot Windows PE from `pe`: BDS → `\EFI\Microsoft\Boot\bootmgfw.efi`
   on `pe`, or the `pe` `\EFI\BOOT\BOOTAA64.EFI` fallback, or you
   create a Boot#### entry in the EDK2 Boot Manager pointing at
   `\EFI\BOOT\BOOTAA64.EFI` on the `pe` volume. BootOrder persistence
   across a temp boot, and whether BDS auto-enumerates the `pe`
   fallback without a Boot#### entry, are **UNKNOWN until tested on
   device**. Photo/success criteria per the `BISECT-PROTOCOL.md`
   pointer in the 2026-12 update below — keep that pointer, no
   second criteria set here.

**Expected if it works:** the Windows Boot Manager / WinPE boot menu,
then the WinPE desktop or command prompt, with `sources\boot.wim`
loaded. If bootmgfw fails or the BCD points at install media, the BCD
device path may need an offline fix (`bcdedit /store <BCD>` on a
Windows host) — status UNKNOWN in `WINPE-AUDIT.md`.

What Step 2 success means — and does not mean: WinPE booting proves
UEFI → Windows loader → WinPE on this exact phone. It does not prove
a full Windows install (Step 3), because the storage, touch and other
drivers Windows needs after boot are still missing (below). Set
expectations accordingly.

## Step 3 (later, gated): full Windows image — not ready

Do not attempt this step yet. It is gated on two things you must
supply and on blockers that are still open:

- **You must supply a Windows 11 ARM64 ISO** yourself. The image
  builder is `scripts/make-production-image.py`: it builds a GPT disk
  image (ESP with `bootmgfw.efi` + BCD from your ISO, plus a Windows
  partition) once you point it at your ISO (`--iso <path>` or the
  `WIN11ARM_ISO` environment variable) and the staged drivers. It
  refuses to fake a Windows apply when tools or drivers are missing.
  Exact download, placement, and both settings lines — the
  `export WIN11ARM_ISO=...` line for the builder and the same
  assignment in `config/a71.env` for `scripts/validate.py`, which
  does not read the process environment — are in §3 of the
  2026-12 update below.
- **Known blockers (honest list):**
  - **UFS storage driver:** the Moorea BSP has no UFS/storage INF for
    this controller (`DRIVERS-AUDIT.md`: no inbox/storahci/UFS driver
    found in the BSP). A source port exists as
    `patches/uke-ufs-sm7150-port.patch`, but it is **unproven** on
    A71 hardware — driver signing and actual boot-from-UFS behaviour
    are not established. Without a working storage driver, Windows
    cannot see its own disk after setup starts.
  - **Touch driver: absent (staged/proven).** No staged/proven Windows
    touch driver for the A71's touch controller exists in this project
    (vendor holds an un-staged, allowlist-ignored `fingertips556a`
    trio; the touch patch is comment-only, documenting the absence of
    a staged/proven driver). Expect keyboard/mouse-class input only,
    if that.
  - **Charger/battery drivers absent;** GPU/camera/audio/sensors are
    expected absent even on the best sister ports (`README.md`).

Step 3 becomes attemptable only when a device-tested UFS driver and a
user ISO exist. Until then, Step 2 is the ceiling.

## Troubleshooting

| Symptom | Likely cause | What to do |
|---|---|---|
| `fastboot devices` shows nothing | Wrong cable (charge-only), missing platform-tools on PATH, or phone not actually in fastboot mode | Use a known data cable in a rear USB port; re-check `fastboot --version`; re-enter fastboot (Volume Down + Power from off); on Windows install Google's USB drivers from the same platform-tools page above |
| Hang at DXE Heap memory-region message (early UEFI console, no UEFI UI) | Known FD9 issue: `Mu-a71-boot9.img` device-tested 2026 on SM-A715F hangs at DXE Heap; memmap patch stack suspected, fix in progress | Do **not** repeatedly flash the same FD9 image. Force-reboot (Volume Down + Power held 10–20 s), then recover via Samsung Download Mode + exact-variant stock boot reflash (exact AP tarball named in §3 below must be downloaded first — it is not present on this host yet; until it arrives the phone may not boot Android after a `--BOOT` flash, recovery/Download Mode remain reachable) (see reboot-loop row below). FD8 `Mu-a71-boot.img` is host-verified, not device-tested |
| DxeCore assert / Length hang (after DXE Heap line, no UEFI UI) | Known FD10 result: `out/Mu-a71-boot10.img` passes memory init, then hangs at a DxeCore Length ASSERT; exact screen text **unproven** (paraphrase only). Two binary-proven candidates, neither reachable on modelled inputs (`acpi/GCD-AUDIT.md` NEGATIVE, `acpi/ASSERTSCAN-AUDIT.md`): `ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0` or `ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded` (FD10 line; pristine 2518) | **Photograph the screen first** — see "ASSERT photo step" in the 2026-12 update below; the photo decides which candidate it is. Hold **Volume Down + Power ~10 s** until the phone powers off / force-reboots. Do **not** repeatedly flash the same image. Then recover via Samsung Download Mode + exact-variant stock boot reflash (exact AP tarball named in §3 below must be downloaded first — it is not present on this host yet; until it arrives the phone may not boot Android after a `--BOOT` flash, recovery/Download Mode remain reachable) (see reboot-loop row below) |
| Phone hangs at the Samsung logo / black screen after `fastboot boot` | Wrong-variant DTB, or a firmware (XBL) version mismatch — this build is based on stock firmware `DXB1` (`BL_A715FXXSBDXB1...`, see `README.md` Phase 3) | Abort with Volume Down + Power held 10–20 s. Confirm the model really is SM-A715F (not SM-A716*). Do not retry flashing anything — report back (below) with your exact stock firmware/build |
| UEFI/Boot Manager shows no boot entry for Windows/WinPE | `pe` files missing, or BDS did not enumerate the partition | In Step 2 terms: verify `efi/`, `sources/`, `boot/` are at the `pe` root and `EFI/BOOT/BOOTAA64.EFI` exists; check whether Mu needs a manual Boot#### entry (UNKNOWN — `WINPE-AUDIT.md`), and only then the step-5 ESP contingency. Note the temp-boot image alone contains no Windows files |
| Reboot loop / phone will not boot Android | A Step 2 partition change went wrong, or a temp boot left the bootloader waiting | Force-reboot (Volume Down + Power). If Android still will not boot, recovery is Samsung Download Mode + Odin with the **exact-variant stock firmware** (same model, region/CSC and binary-revision family — a mismatched package may refuse to flash) (exact AP tarball named in §3 below must be downloaded first — it is not present on this host yet; until it arrives the phone may not boot Android after a `--BOOT` flash, recovery/Download Mode remain reachable). Example stock BL package on this host (example only, not a download link): `/home/signalss/Downloads/BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` |
| `fastboot boot` errors immediately (e.g. "Failed to boot") | Bootloader locked, or AVB/vbmeta rejects the custom image | Confirm the bootloader is unlocked and the screen shows fastboot mode. AVB acceptance is unproven (`BOOTIMG-AUDIT.md`) — report the exact error text back |

## What to report back

For every attempt, report all of this — a result without it cannot be
used:

- **A photo of the phone screen** at the point of success or failure
  (UEFI menu, black screen, logo — whatever it shows).
- **The exact command output lines** from your computer (copy-paste,
  not a summary), including `fastboot devices` output and any error
  text.
- **Which step failed** (Step 1 temp boot, Step 2 partition/pe push,
  Step 2 WinPE boot, or Step 3) and what the screen showed.
- Your exact model (`SM-A715F` + regional suffix), stock firmware
  build string, and whether the bootloader was already unlocked.

## References

- `RELEASE-AUDIT.md` — release v0.1.0-alpha assets, sizes, hashes.
- `BOOTIMG-AUDIT.md` — how `out/Mu-a71-boot.img` is packed (header v1,
  BootShim + FD8 + A71 DTB) and its AVB caveat.
- `FD8-REPORT.md` — FD8 firmware build (`out/SILICIUM_UEFI-windows8.fd`).
- `WINPE-AUDIT.md` — WinPE partition/ESP builder, Silicium Guides
  evidence rows, UNKNOWN list, and the exact user steps Step 2 follows.
- `WINPEBUILD-AUDIT.md` / `WINPEDEPLOY-AUDIT.md` — built+verified
  `out/a71-winpe.img` (1677721600 B, sha256 above) and the corrected
  Step 2 deploy spec (exact 838825984 B `pe` slot, contents-push,
  whole-image `dd` prohibited, ESP slice not deployed anywhere —
  identical boot content on `pe`; ESP-partition contingency only if
  BDS ignores `pe`).
- `scripts/pack-bootimg.py`, `scripts/make-winpe-image.py`,
  `scripts/make-production-image.py` — the three host tools named above.
- `README.md`, `INVENTORY.md` — project status and exact-variant notes.

## 2026-12 update (GUIDE2)

This section consolidates later host-only audits. It **adds to** the
steps above; it does not replace them. Where an audit supersedes an
older note, the older row above says so.

Full flash+photo bisect order: BISECT-PROTOCOL.md (Stages
0-3 incl. 1.5 pristine control; boot12 supersedes boot11 pending
protocol update — see §1 equivalence note)

### 1. ASSERT photo step — do this first on a hang

If the phone is still showing the assert screen, **photograph it now,
before rebooting**. The debug text stays frozen on screen (the firmware
stops there and prints nothing more), so the photo is still readable.
The phone screen holds **90 columns × 100 rows with no scrollback**
(`acpi/DEBUGCAP-AUDIT.md`): the last 100 printed rows are on screen,
anything older is erased. Photograph the **whole screen, top to
bottom**, in focus — the last lines at the bottom matter most.

Lines needed in the photo: the `ASSERT [module] file(line): expression`
line, **and the line above it** (plus the few printed lines before
that, if they fit). Two exact candidates are proven in the FD10
binary (`acpi/GCD-AUDIT.md`, `acpi/ASSERTSCAN-AUDIT.md`) — match the
photo's last ASSERT line against them verbatim:

```
ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0
```

```
CoreInitializeMemoryServices:
BaseAddress - 0x<BASE> Length - 0x<LENGTH> MinimalMemorySizeNeeded - 0x<MINNEEDED>
ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded
```

Send that photo back with your report. The hex values on the
`BaseAddress` line settle which candidate fired.
Fill PHOTO-INTAKE.md (one form per flash + boot) and send it with the photo.

If the phone is already off (you rebooted or it powered down), write
"Stage 0 skipped — phone already off" and go to Stage 1 below:
do not reflash boot10/boot11 just to recreate Stage 0
Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash.
(`BISECT-PROTOCOL.md` Stage 0). Do not run
`heimdall flash --BOOT out/Mu-a71-boot10.img` or
`heimdall flash --BOOT out/Mu-a71-boot11.img` to reproduce the frozen
screen for the photo.

**BISECT order — FD2 first.** Verify the shas from the
`BISECT-PROTOCOL.md` artifacts table first (stop on mismatch):

```bash
sha256sum out/Mu-a71-boot-bisect.img out/Mu-a71-boot-pristine.img out/Mu-a71-boot12.img
heimdall detect
```

Continue only on a positive `heimdall detect` (stop if it does not
detect the phone). **BOOT overwrite risk — stock AP is absent:**
every `--BOOT` flash overwrites the phone's BOOT partition, the
exact-variant stock AP tarball (§3 below) is **not present locally
yet**, and until it arrives the phone may not boot Android after a
bisect flash (recovery partition untouched, Download Mode remains
reachable; `BISECT-PROTOCOL.md` Safety).

1. **Stage 1 — FD2 bisect first (always).** With the phone in Samsung
   Download Mode showing SM-A715F, USB connected, from the project
   root, flash the bisect image, then photograph and classify the
   outcome (A)/(B)/(C) per `BISECT-PROTOCOL.md` Stage 1:

   Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).
   (GUIDECUR1: the direct `heimdall flash` commands in Stages 1/1.5/2
   below are superseded — use `scripts/capture-pit.sh` then
   `scripts/flash-a71-boot.sh` dry-run → `--execute` with `PITGO=1`
   per the GUIDECUR1 FLASH section at the end. Kept verbatim for
   history; do not run them direct for a candidate image.)
   ```bash
   heimdall flash --BOOT out/Mu-a71-boot-bisect.img
   ```

2. **Stage 1.5 — pristine control only on class (A).** Flash the
   pristine control **only if FD2 class A** (same hang text as FD10);
   it is discrimination only, **NOT a fix**:

   Gate: pristine img 1488896 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).
   ```bash
   heimdall flash --BOOT out/Mu-a71-boot-pristine.img
   ```

3. **Stage 2 — boot12 only on class (B).** Flash boot12 **only if
   FD2 passes DxeCore** (Stage 1 class (B), MemoryBaseAddress line
   present); it is **NOT a hang-fix**, **NOT a fix**:

   Gate: boot12 img 1564672 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).
   ```bash
   heimdall flash --BOOT out/Mu-a71-boot12.img
   ```

   Equivalence note: `BISECT-PROTOCOL.md` Stage 2 still names boot11
   (gate: flash boot11 **only if FD2 passes DxeCore**) — boot12 is
   the canonical repack of that boot11-class image, functionally the
   same, delta = embedded FD only (`BOOT12PACK-AUDIT.md`); do not
   flash either as a fix or for a Stage 0 photo.

After `BOOT upload successful`, run no reboot command: the phone reboots itself. Wait for freeze or UI; if neither appears within <TIMEOUT TBD by protocol owner>, stop, photograph whatever is on screen, report 'no freeze/UI within timeout' + exact flash output. Do not unplug/replug before the photo unless told.

Photograph the screen as soon as it freezes, then force-reboot
(Volume Down + Power ~10 s) and recover as in the troubleshooting
table. Stop and report after each stage before flashing the next
(`BISECT-PROTOCOL.md` order above).

### 2. PIT capture — when the phone is in Download mode

No usable partition table (PIT) dump exists on this computer yet
(`PIT-AUDIT.md`, NEGATIVE-absent), so real partition sizes are still
unknown. Capture one when the phone is next in **Samsung Download
mode**: USB data cable connected, from the project root. Run the
detect first and **stop if it does not detect the phone** — only
continue on a positive detect (the phone must actually be in Download
mode):

```bash
heimdall detect
heimdall print-pit > tmp/phase-flash-pit.txt
```

Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing `--- Entry #` lines before pit-parse. On rc≠0 or empty file: stop, report exact heimdall output, do not flash.

```bash
python3 scripts/pit-parse.py tmp/phase-flash-pit.txt
```

Parser is entry-aware: multi-entry output, BOOT one entry among many.
Record BOOT size with its unit exactly as printed in the raw `tmp/phase-flash-pit.txt` BOOT entry; state the conversion used to bytes (if any) next to `parsed_int` before the ≤ compare. If unit is unclear, eyeball the raw BOOT size line and record both numbers; do not flash on an unstated conversion.
Gate: image size must be ≤ BOOT size else STOP — do not flash.
BOOT_bytes = parsed_int × F (F = stated unit→bytes factor; parser does no multiplication/conversion).
Decision: `BOOT_bytes` unknown → STOP all — do not flash.
`BOOT_bytes < 1564672` → STOP oversize class (`PIT-BOOT-OVERSIZE`) for 1564672 B images; smaller candidates GO* only iff `BOOT_bytes ≥ <img size>` (bisect 1517568 B, smallest Stage-1 candidate; pristine 1488896 B class-A only; boot10 1533952 B proven-fit class).
`BOOT_bytes ≥ 1564672` → size-GO only (GO*).
GO* alone never unlocks a branch; branch/photo gate still required — one flash, then stop and report.
Web PIT (WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT `16384` blocks (wrong-device SM-A716 excluded).
`APPLICABLE-4096` (type8 UFS sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall libpit no block-size field.
BOOT_bytes=67108864 (16384×4096=67108864 B); rejected 512B candidate 8388608 B (16384×512) noted as rejected, not applicable.
Flash gate STOP pending same-session device print-pit: `heimdall print-pit > tmp/phase-flash-pit.txt` + pit-parse rc0 + stated F; web PIT is not a device dump.

Send that file back. It is read-only: it changes nothing on the phone.

### 3. Downloads still needed

- **Samsung AP tarball (stock restore).** Exact filename — do not
  substitute a different build/region (`RECOVERYALT-AUDIT.md`):

  ```
  AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip
  ```

  On samfw.com, search model `A715F` and PDA `A715FXXSBDXB1`. Put the
  file in `~/Downloads/` with that exact name. CSC/OJM-only or
  BL-only files cannot restore the boot partition — only this AP file
  can. Tell us "AP here" once it is downloaded.
  (GUIDECUR1 superseded note: live file present 2026-12 is
  `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`,
  5853721210 B, in `~/Downloads/` — the filename/absence wording above
  is superseded by that live name; see GUIDECUR1 section at end.)
- **Windows 11 ARM64 ISO (Step 3 only, not yet usable).** Get it
  yourself from the official Microsoft download page (no download
  URL is recorded in this guide). Keep the file **outside this
  repo**, e.g. in `~/Downloads/`. The audits use the placeholder
  pattern `Win11_ARM64.iso` (e.g. `~/Downloads/Win11_ARM64.iso`,
  `WINIMG-AUDIT.md`, `ISOHUNT-AUDIT.md`); the exact Microsoft
  filename is not recorded — a real Microsoft name containing
  Win11/Windows + ARM64, e.g. a `26100` build name, also matches
  the `ISOHUNT-AUDIT.md` hunt filters (`2441`/`26100` build
  tokens, `>500MiB` class). `scripts/validate.py` makes **no
  filename, size, or magic check** on the ISO: its `iso-present`
  check passes for any existing path, so the content itself must
  be a Windows 11 ARM64 ISO for the later builder stages. It must
  contain `EFI/Microsoft/Boot/bootmgfw.efi` and
  `sources/install.wim` (an `.esd`/`.swm` layout fails clean —
  convert first via `wimlib-imagex export`, per
  `ISOHUNT-AUDIT.md`). Record its `sha256sum` when it arrives.
  Point both tools at the file (use your actual downloaded path
  if the name differs — the placeholder path is only an example):

  ```bash
  export WIN11ARM_ISO=/home/signalss/Downloads/Win11_ARM64.iso
  ```

  The export above is for the production builder
  (`scripts/make-production-image.py`, which also accepts
  `--iso`). `scripts/validate.py` does **not** read the process
  environment — it reads `config/a71.env` — so add the same
  assignment there too (no `export` prefix in that file):

  ```text
  WIN11ARM_ISO=/home/signalss/Downloads/Win11_ARM64.iso
  ```

  Then rerun `python3 scripts/validate.py`; the `iso-present`
  check should now PASS.
- **WinPE zip.** The local `~/Downloads/winpe_desktop_NODRIVERS.zip`
  is usable after one manual copy in the extracted tree
  (`WINPECHK-AUDIT.md`): `cp <extracted>/efi/boot/bootaa64.efi
  <extracted>/efi/microsoft/boot/bootmgfw.efi`. Corrected
  (`WINPEDEPLOY-AUDIT.md` M6): the live builder **does** synthesise
  `bootmgfw.efi` itself inside the built image — the manual copy is
  needed only when pushing the extracted zip tree directly (Step 2
  step 5); pushing/`dd`ing the builder `pe` slice needs no copy.
  No re-download needed if the local file is intact (Step 2 above).
- **Optional host package:** `sudo pacman -S ntfs-3g` (needed later by
  the production image builder's NTFS finish; not needed for Steps
  1–2).

### 4. Drivers — build on a Windows host

Two drivers are built on the user's **Windows** host, never on this
Linux computer. Full commands, patch stacks, signing notes and
troubleshooting tokens: **`WINDOWS-HOST-GUIDE.md`** — use that guide,
do not improvise from this summary.

- **uke UFS storage driver** (the Step 3 storage blocker): build
  outputs staged under `vendor/drivers/Storage/UKEUFS/` per
  `WINDOWS-HOST-GUIDE.md` §4 (guide-proposed subdir; the package is
  `uke_ufs.inf` + `uke_ufs.sys` + `uke_ufs.cat` together) (this host
  currently has only `vendor/drivers/uke_ufs/README-STAGING.txt`, no
  uke INF staged; reconcile the subdir name with `WINDOWS-HOST-GUIDE`
  before staging).
- **tas256X audio driver:** build on the Windows host, then stage at
  `vendor/drivers/tas256X_win/` (not present on this host yet) holding
  exactly `tas256X_win.inf` + `tas256X_win.sys` + `tas256X_win.cat`.

Both packages must be passed explicitly (`--drivers-dir
vendor/drivers`) or the image builder silently omits them
(`WINDOWS-HOST-GUIDE.md` §4). Neither build produces a
Secure-Boot-acceptable signed package by itself — see the guide's
signing section before expecting either driver to load.

### 5. Status snapshot (2026-12, host-verified)

| Item | State |
|---|---|
| `out/Mu-a71-boot10.img` (FD10) | 1533952 B, sha256 `ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032` — device-flashed; hangs at the DxeCore Length ASSERT above (`FD10-REPORT.md`) |
| `out/Mu-a71-boot11.img` (FD11) | 1564672 B, sha256 `592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17` — superseded/historical: superseded by boot12 canonical repack (same size, embedded FD only differs); prior FD sha256 `5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1` is **not** the live FD (standalone old FD unavailable). Artifact ready only, **NOT a fix**, same ASSERT expected (`BOOT11-AUDIT.md`, `BOOT12PACK-AUDIT.md`) |
| `out/Mu-a71-boot12.img` (FD11 canonical repack) | 1564672 B, sha256 `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5`; FD `out/SILICIUM_UEFI-windows11.fd` 3145728 B, sha256 `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` — canonical repack, **NOT a hang-fix**, flash gated on FD2 bisect (`BOOT12PACK-AUDIT.md`) |
| `out/Mu-a71-boot-bisect.img` (FD2 bisect) | 1517568 B, sha256 `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` — Stage 1 first, FD2 bisect (`BISECT-PROTOCOL.md`) |
| `out/Mu-a71-boot-pristine.img` (pristine control) | 1488896 B, sha256 `d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7` — Stage 1.5 only if FD2 class (A), discrimination only, **not a fix** (`PRISTINEBUILD-AUDIT.md`) |
| WinPE image | Built+verified (`WINPEBUILD-AUDIT.md` §4): `out/a71-winpe.img` 1677721600 B (1600 MiB), sha256 `b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7`; ESP 838860800 B + `pe` 838825984 B (≈800 MiB) — deploy per Step 2 steps 4–5 as corrected by `WINPEDEPLOY-AUDIT.md`/`ESPDEST-AUDIT.md` (exact 838825984 B shrink, contents-push, `pe` only — ESP slice not deployed anywhere, identical boot content on `pe`; contingency ESP partition only if BDS ignores `pe`) |
| ACPI validator (merged8) | `python3 scripts/check-acpi.py acpi/merged8/a71-merged8.dsl` → exit 0, 74 pass / 0 fail / 45 warn, CAMP PASS (`acpi/CHECKINT-AUDIT.md`) |
| GCD investigation | **Negative:** no memmap patch justified; both ASSERT candidates are unreachable on modelled inputs — modelled Length `0x966000` vs Minimal `0x1D2000`, margin `0x794000` (`acpi/GCD-AUDIT.md`). The photo in §1 is what settles it |

New audit sources for this section: `acpi/DEBUGCAP-AUDIT.md`,
`acpi/GCD-AUDIT.md`, `acpi/ASSERTSCAN-AUDIT.md`, `RECOVERYALT-AUDIT.md`,
`PIT-AUDIT.md`, `WINIMG-AUDIT.md`, `WINPECHK-AUDIT.md`, `BOOT11-AUDIT.md`,
`FD11IASL-AUDIT.md`, `WINDOWS-HOST-GUIDE.md`, `acpi/CHECKINT-AUDIT.md`.

## Boot image assets

| Image | Size | sha256 | Embedded FD | Branch / status |
|---|---:|---|---|---|
| `out/Mu-a71-boot-bisect.img` | 1517568 B | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` | windows2 `0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f` | Stage 1 bisect (FD2) |
| `out/Mu-a71-boot-pristine.img` | 1488896 B | `d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7` | pristine `ad1800f0a052f72f994a5410308a1f13b42e3b608007ad4b4750f5b367ad8b5e` (embedded only) | Branch A pristine (control) |
| `out/Mu-a71-boot-seclog.img` | 1542144 B ⚠ oversize | `75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3` | seclog `79db00735d6b34d4ea35e752cf710f84db3410450dafec3e0a48c00d495818ed` (embedded only) | Branch A1 seclog |
| `out/Mu-a71-boot-memmaprev.img` | 1564672 B ⚠ oversize | `731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4` | memmaprev `266fd7480b6fa9230ed2dc47a2c5edb9e2ca768d11c7acf3cb6e5d32af9f3702` (embedded only) | Branch B memmaprev / outcome-B |
| `out/Mu-a71-boot12.img` | 1564672 B ⚠ oversize | `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5` | windows11 `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` | Stage 2 boot12, NOT a hang-fix |
| `out/Mu-a71-boot11.img` | 1564672 B ⚠ oversize | `592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17` | prior windows11 `5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1` (embedded only) | superseded boot11 |
| `out/Mu-a71-boot10.img` | 1533952 B | `ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032` | windows10 `11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd` | superseded boot10 (proven-fit size class) |
| `out/Mu-a71-boot9.img` | 1533952 B | `4e8d31c83ecf82762b187b8b5994f28ac8a2de16e4f4fa0c457a0aa0d39c4143` | windows9 `4a52da9aa3e4d8cfcb19296153f43ed456759303e28e8299e9f4fe1646f794fc` | superseded historical |
| `out/Mu-a71-boot.img` | 1519616 B | `f2cd324ddc4b9f31d82a714c1dbb8d537ef8d952a1d4a81a4e3757bf076ef5aa` | windows8 `eb07c96378856d172b328c18327e4616b4c59ca19b0aa9b6ce6ef7c51a3987e4` | superseded historical (boot8) |
| `out/Mu-a71-boot-r08rev.img` | 1564672 B ⚠ oversize | `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb` | r08rev `676167cc503ae2de423cfbf50302fa9979af5c93dbee4821c0c2d0b3e680a1a3` (embedded only) | B1-split R08-only gated-on-photo (V-R08only, NOT a fix) |
| `out/Mu-a71-boot-r11rev.img` | 1564672 B ⚠ oversize | `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b` | r11rev `001cf95bd2ed1cbc4c4d69ad8ae94a3b0e1aa736720daad37a90a4346d25753e` (embedded only) | B1-split R11-only gated-on-photo (V-R11only, NOT a fix) |
| `out/Mu-a71-boot-r09rev.img` | 1564672 B ⚠ oversize | `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` | r09rev `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` (embedded only) | B1-split R09-only gated-on-B1-photo-sequence (R08→R11→R09) (V-R09only, NOT a fix); R09FD4 PASS, 87 desc, Heap 2/1, WLAN present; flash-gated-on-B1-photo-sequence only |
| `out/Mu-a71-boot12-fd12.img` | 1564672 B ⚠ oversize | `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` | fd12 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` (embedded only) | canonical FD12 (full FD11 stack, NOT a fix); FD12BUILD PASS, 89 desc, Heap 2/1 (DXE Heap 0x9A917000+0x012E9000), WLAN present, embedded byte-equal; ⚠ oversize vs 1533952 B flash-gated — pit-parse BOOT size ≥ img required |
| `out/a71-winpe.img` | 1677721600 B | `b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7` | carrier (ESP+pe slices), not a boot pack | WinPE carrier — never flashed whole |

⚠ oversize = larger than boot10 1533952 B proven-fit class; BOOT
partition size UNKNOWN (no real print-pit sample), margin uncomputable
— fit not claimed. Same-session print-pit at flash time decides.

Gate: image size must be ≤ BOOT size else STOP — do not flash (`BISECT-PROTOCOL.md` Stage 1 pit-parse compare).

## 2026-12 update (GUIDECUR1) — shipped flash tools, FD13-16 candidates

This section is the current operator manual (live-verified against disk
2026-12). It supersedes, and does not delete, older lines noted as
superseded inline above: direct `heimdall flash --BOOT` in §1
Stages 1/1.5/2, the manual `heimdall print-pit > tmp/phase-flash-pit.txt`
sequence in §2, the §3 AP filename/absence wording, and the §5 /
Boot-image-assets tables ending at boot12-fd12.

### FLASH — capture → dry-run → execute (only sanctioned path)

Tools on disk: `scripts/flash-a71-boot.sh` (sha256
`12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5`),
`scripts/capture-pit.sh` (sha256
`549380df3cf77c5909463a4841ac230f739e6c3db5f7d40aba5730f4375d454b`),
`scripts/pit-parse.py`, `scripts/rehearse-flash.py`. Heimdall cannot send `.lz4` files directly — UNSUPPORTED direct
(https://github.com/Benjamin-Dobell/Heimdall/issues/502): flash only
the decompressed `.img` candidates below via the script, never a
`.lz4` file direct.

Exact commands (phone in Samsung Download mode, USB connected,
project root; substitute the candidate `.img`):

```bash
heimdall detect
bash scripts/capture-pit.sh --img out/Mu-a71-boot15-fd15.img
bash scripts/flash-a71-boot.sh out/Mu-a71-boot15-fd15.img
PITGO=1 bash scripts/flash-a71-boot.sh out/Mu-a71-boot15-fd15.img --execute
```

Run `capture-pit.sh` in the **same session** as the flash (it always
writes a fresh `tmp/phase-flash-pit.txt`, replacing any stale dump;
default `--img` is the bisect image, so pass `--img` per candidate).
Review the dry-run output **before** `--execute`: dry-run is the
default, prints `heimdall flash --BOOT <img>` and executes nothing.
Only then, with explicit go-ahead, run `--execute` with `PITGO=1`.

Gates (all in code, stop on any refusal):

- **PIT parse gate:** `pit-parse.py` prints
  `BOOT raw_token=<tok> parsed_int=<value>` rc0, or
  `BOOT-SIZE-NOT-FOUND` rc2. Parser does no conversion; scripts apply
  `BOOT_bytes = parsed_int * 4096`. rc2 → `REFUSE rc2` /
  `PIT-STOP rc2`, BOOT_bytes unknown → STOP, do not flash.
  `capture-pit.sh` rc: 0 `PIT-GO`, 2 `PIT-STOP` (parser), 3 too-small /
  img-missing, 4 heimdall failure (`PIT-STOP-HEIMDALL`).
- **Known-sha gate:** `flash-a71-boot.sh` Gate 4 table (15 entries,
  incl. boot13 `704d003cf7feb28baba9137b7f0622a360a0791ba3faae7637764590a5b369be`,
  boot14 `f648208b3a8d3ebebef13dc915da9d1ec3399240dd5b4e46d5c7421ddeb0cd51`,
  boot15 `d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed`).
  Mismatch or unknown basename → rc1 refuse (do not use
  `--allow-unknown-sha` for a listed candidate).
- **Size gate:** `img_size <= BOOT_bytes` else rc1 `STOP — do not flash`.
- **Execute gate:** `--execute` without `PITGO=1` → rc1 refuse, nothing
  executed.

PIT numbers — keep the distinction explicit: web evidence
`BOOT_bytes=67108864` (= 16384 × 4096 B; rejected 512 B candidate
8388608 B noted rejected in §2) is **not** a device dump. The
same-session measured dump governs. Until a same-session capture
parses rc0, BOOT_bytes unknown and the gate is PIT-STOP.

Rehearsal (host-only, stub heimdall, no device): 
`python3 scripts/rehearse-flash.py --img out/Mu-a71-boot15-fd15.img --workdir tmp/phase-guidecur1/rehearse`
(workdir must be under project `tmp/`). Per `FLASHREHEARSE1-AUDIT.md`:
5 legs — 1 stub detect rc0, 2 capture `PIT-GO BOOT_bytes=67108864`,
3 flash dry-run `KNOWN MATCH` + nothing executed, 4 junk PIT rc2
refuse, 5 flipped-byte copy rc1 unknown-sha refuse;
`REHEARSAL-PASS legs=5 ... stub_flash=0`. Stub ≠ device.

### CANDIDATE IMAGES (GUIDECUR1, live `out/`)

| Image | FD | sha256 (full; prefix = first 8) | Size | T01-T07 state | Use |
|---|---|---|---:|---|---|
| `out/Mu-a71-boot-bisect.img` | FD2 | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` | 1517568 B | — (no trace stack) | bisect — Stage 1 first (`BISECT-PROTOCOL.md`) |
| `out/Mu-a71-boot12-fd12.img` | FD12 | `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` | 1564672 B | — (no sec-dxe-trace) | clean canonical FD12, NOT a fix (`FD12BUILD-AUDIT.md`) |
| `out/Mu-a71-boot13-fd13.img` | FD13 | `704d003cf7feb28baba9137b7f0622a360a0791ba3faae7637764590a5b369be` | 1564672 B | — (exact FD12 stack, seclog NOT stacked) | clean rebuild, NOT a fix (`FD13BUILD-AUDIT.md`) |
| `out/Mu-a71-boot14-fd14.img` | FD14 | `f648208b3a8d3ebebef13dc915da9d1ec3399240dd5b4e46d5c7421ddeb0cd51` | 1564672 B | T01/T02 only (T03-T07 absent, feed-compile) | trace-diagnostic partial (`FD14BUILD-AUDIT.md`) |
| `out/Mu-a71-boot15-fd15.img` | FD15 | `d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed` | 1564672 B | T01-T07 ALL present | trace-diagnostic full (`FD15BUILD-AUDIT.md`) |
| `out/Mu-a71-boot16-fd16.img` | FD16 | `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a` | 1564672 B | T01-T07 ALL ABSENT (trace stripped) | clean candidate (FD15 minus trace: timer fix + merged9) (`FD16BUILD-AUDIT.md`, landed mid-GUIDECUR1 lane) |

### DEVICE SESSION checklist (live state)

Live state (`DEVSESS-LIVE-AUDIT.md`): NOT-IN-DOWNLOAD — `heimdall detect`
rc1 (`ERROR: Failed to detect compatible download-mode device.`),
`adb devices` empty. `tmp/phase-flash-pit.txt` is stale 389 B junk
(sha256 `5288ab756353bcacc01b8d3742390ae637891cf1d8bca3cc30c094cf6784b45b`,
`ERROR: Protocol initialisation failed!`): PIT-STOP, BOOT_bytes unknown.
Do not flash from that dump.

Next device session, in order:

1. Phone → Samsung Download mode first (blue screen showing
   SM-A715F; VolDn+Power ~10 s from off, or `adb reboot download`
   from recovery). Battery ≥50%, USB data cable.
2. `heimdall detect` must succeed — rc1 = STOP, no capture, no flash.
3. Same session: `bash scripts/capture-pit.sh --img <candidate.img>`
   → require `PIT-GO` rc0. Send `tmp/phase-flash-pit.txt` back.
4. `bash scripts/flash-a71-boot.sh <candidate.img>` dry-run — review
   `img_size`, `sha_gate=KNOWN MATCH`, `BOOT_bytes`, `size_gate=PASS`
   before proceeding. No `--execute` yet.
5. Only with go-ahead: `PITGO=1 bash scripts/flash-a71-boot.sh <candidate.img> --execute`.
6. Bisect order (`BISECT-PROTOCOL.md`): FD2 bisect first, always;
   pristine (1.5) only on FD2 class (A); boot12-class (2) only on
   class (B). One flash, then stop and report.
7. **Photo duty:** photograph **ALL** screen text (whole screen,
   top to bottom, last lines first) as soon as it freezes, **before**
   any power cycle. Transcribe every visible line verbatim.
8. Recovery from a hang: hold Volume Down + Power ~10 s until the
   phone powers off / force-reboots, then re-enter Download mode as
   needed. Do not repeatedly flash the same image.

### WinPE chain tools (present state)

On disk: `scripts/deploy-winpe-pe.py` (creates `pe` in a GPT image),
`scripts/push-winpe-contents.py` (pushes WinPE contents into the
`pe` slice only), `scripts/rehearse-winpe-deploy.py` (host rehearsal
chain), `scripts/make-production-image.py`. Production payload state
per `PRODPAYLOAD1-AUDIT.md` (landed): `--execute` does a real streaming
raw-ISO copy into the Windows slice with sha256 slice-verify
(`slice-verify=OK`); ESP carries only a placeholder marker (no FAT32,
no `bootmgfw.efi`/BCD written), `pe` stays zeroed until
`push-winpe-contents.py` runs separately. LIMIT: raw ISO bytes only,
not an extracted/applied Windows install and not bootable by itself —
honest limit, Step 3 stays gated as above.
