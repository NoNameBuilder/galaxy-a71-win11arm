# ESPDEST audit — `out/a71-winpe.img` ESP destination/flow resolved (host-only)

Lane ESPDEST. Host-only docs+artifact parse, **no device ops**, no git ops.
Scratch only `tmp/phase-espdest/`, deleted at lane end (§6).
Question: the artifact's 800 MiB ESP slice has no deploy dest in
`TEST-GUIDE.md` Step 2 (`WINPEDEPLOY-AUDIT.md` M5: dest UNKNOWN).
This lane resolves it from builder logic + live artifact parse.

Sources read: `WINPEDEPLOY-AUDIT.md`, `WINPEBUILD-AUDIT.md`,
`WINPECHK-AUDIT.md`, `WINIMG-AUDIT.md`, `WINPE-AUDIT.md` (layout decision +
Mu/Renegade section), `BOOTIMG-AUDIT.md`, `PIT-AUDIT.md`,
`TEST-GUIDE.md` Step 2 + GUIDE2/2026-12 sections, `GUIDE3-AUDIT.md`,
`scripts/make-winpe-image.py` (live), `scripts/test-winpebuild.py`
(patterns reused read-only).

## 1. Intended flow trace (docs)

Artifact `out/a71-winpe.img` 1,677,721,600 B (1600 MiB), sha256
`b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7`
(`WINPEBUILD-AUDIT.md` §4, re-verified live this lane).

Builder intent (`make-winpe-image.py` L5–24 docstring): the builder writes
**both** GPT partitions with the identical PE tree verbatim *"to satisfy
both without picking a loser"* (`WINPE-AUDIT.md` L85–87):
`ESP` (type `C12A7328…93B`) = Mu/EDK2 default path
`\EFI\Microsoft\Boot\bootmgfw.efi`; `pe` (basic-data type) = Project-Silicium
guide Method-2 layout (tree at root, Renegade `@part_pe:\efi\boot\bootaa64.efi`
entry point). Optional `--fd` embeds `::/EFI/BOOT/SILICIUM_UEFI.fd` on ESP
only (production-image convention). So the artifact is a **standalone
GPT-disk carrier** (as if imaged to a standalone disk/USB stick) carrying
both boot paths redundantly — not a device-deploy unit.

On-device intent (Silicium guide Method 2 via `WINPE-AUDIT.md` rows 9–12 +
`TEST-GUIDE.md` Step 2 steps 4–5): recovery `parted` shrinks `userdata`,
creates **only** a new `pe` FAT32 partition, and the tree **contents** are
pushed (`adb push <extracted>/. /mnt/pe/`) or the `pe` slice is `dd`ed.
Verdicts restated (`WINPEDEPLOY-AUDIT.md` §3): contents-push primary,
`pe`-slice `dd` equivalent, **whole-image `dd` prohibited** (would stamp
foreign PMBR+GPT+ESP at offset 0), `fastboot flash` of the whole image
prohibited. `TEST-GUIDE.md` contains no `dd` deploy of ESP and creates no
ESP partition (its Step 2 step 5 ESP paragraph: host extraction given,
dest UNKNOWN/skip/do-not-invent).

Answer to flow options: intended = **(c) split, with the ESP leg dropped
on device** — `pe` slice/contents → new `pe` partition (only). Not (a)
whole-image `dd` onto UFS/`sda` (replaces device GPT; backup header at
artifact-total LBA would mismatch the real disk end, and artifact
ESP/pe LBAs 34… would collide with real device partitions), not (b)
`fastboot flash` to any named partition (no such token exists; the only
fastboot token in Step 2 is temp `fastboot boot out/Mu-a71-boot.img`,
RAM-only). `WINIMG-AUDIT.md` §4 / `WINPECHK-AUDIT.md` §4 restate the same
push-to-`pe` flow.

## 2. ESP contents inventory (live parse)

Methods (read-only, this lane): (i) mtools 4.0.50 present
(`/usr/bin/mdir`, `/usr/bin/mcopy`); `mdir -i out/a71-winpe.img@@17408 -/`
and `mcopy` extracts to scratch (`logs/phase-espdest-mcopy.log`,
`logs/phase-espdest-mdirexplore.log`); (ii) pure-python FAT32 walker in
`scripts/test-espdest.py` over the GPT ESP slice (LFN-aware directory
walk + cluster-chain hashes), cross-checking (i)
(`logs/phase-espdest-parse.log`).

ESP GPT/BPB (live): LBA 34–1638433, 1,638,400 sectors = 838,860,800 B,
byte offset 17,408; BPB tot32 1,638,378, FSInfo free 369,315 clusters
(189,089,280 B free). **56 populated files, content sum 636,816,545 B**
(mdir lists 86 entries incl. directories/`./..`/volume label).
Structure: `boot/`, `efi/`, `sources/` at root + `A71WINPE.txt` (506 B).
Boot-relevant files (sizes + sha256 re-derived live):

| ESP path | Bytes | sha256 |
|---|---:|---|
| `EFI/BOOT/BOOTAA64.EFI` | 1,538,888 | `501fbc16120c43027d8ecab4482f6571adbdc9dd75048472ffc3031662bb1be1` |
| `EFI/Microsoft/Boot/bootmgfw.efi` | 1,538,888 | `501fbc16120c43027d8ecab4482f6571adbdc9dd75048472ffc3031662bb1be1` (identical binary; builder synthesis `make-winpe-image.py` L200–210) |
| `EFI/Microsoft/Boot/BCD` | 16,384 | `0865e42902204badb7f07f0b91bc30c8f58e7336f8f3a0687a355e933c70fc41` (internal device paths UNKNOWN — not parsed) |
| `EFI/BOOT/SILICIUM_UEFI.fd` | 3,145,728 | `eb07c96378856d172b328c18327e4616b4c59ca19b0aa9b6ce6ef7c51a3987e4` (== host `out/SILICIUM_UEFI-windows8.fd`) |
| `sources/boot.wim` | 593,484,575 | `0b50165bf40ce64f0a5193a14439333aa78a498117846d5dbfa3169ef479925b` |
| `boot/boot.sdi` | 3,170,304 | `cd2c00ce027687ce4a8bdc967f26a8ab82f651c9becd703658ba282ec49702bd` |
| `A71WINPE.txt` | 506 | `40fef1298a181fa6d57a4dccfb80b03a4f172c0bb73bdf09d8b9917537b174a9` |

Remainder (identical on ESP and `pe`): `boot/fonts/*`, `boot/resources/`,
`boot/bootsect.exe`, `boot/etfsboot.com`,
`efi/microsoft/boot/{cdboot,cdboot_noprompt,efisys,efisys_noprompt,winsipolicy.p7b,fonts/*,resources/}`.

**ESP vs `pe` diff = exactly FD + readme**: ESP 636,816,545 B vs `pe`
633,670,311 B; difference 3,146,234 B = 3,145,728 + 506
(`logs/phase-espdest-arith.log`). `pe` carries the same
BOOTAA64/bootmgfw/BCD/boot.wim/boot.sdi at the same sizes and hashes
(live); FD and `A71WINPE.txt` absent on `pe`. Every boot-relevant file
the ESP slice holds already exists on `pe` at the same relative path.

## 3. Contradiction checks

- **BOOT-merge (option ii) — impossible.** Device `BOOT` does not hold a
  FAT volume. What `fastboot boot`/flash targets is the Android bootimg
  `out/Mu-a71-boot.img` (1,519,616 B): header v1, magic `ANDROID!` (live
  check in harness), page 2048; kernel = gzip(BootShim+FD)+DTB
  (`BOOTIMG-AUDIT.md` L91–113). No `FAT32` BPB signature at offset 82.
  ESP slice is 838,860,800 B = **552.0×** that bootimg; whole image
  1104.0× (`logs/phase-espdest-arith.log`). Device BOOT block count is
  UNKNOWN (no PIT dump, `PIT-AUDIT.md`), but the format contradiction
  alone kills (ii): ABL/fastboot parse the Android header at offset 0 —
  the winpe image starts with a PMBR, no `ANDROID!` kernel to load.
  Merging files "into BOOT FAT" has no FAT to merge into.
- **FD-in-ESP ≠ FD-in-BOOT role.** Identical bytes (windows8 FD,
  `eb07c963…`), different mechanism: BOOT FD is executed — BootShim
  decompresses the bootimg kernel and jumps to the FD in RAM
  (`BOOTIMG-AUDIT.md` pack steps). ESP FD is an inert FAT file:
  *"reference/rescue copy; Mu loads the FD from the boot.img kernel, not
  from the ESP"* (`WINPE-AUDIT.md` L210–212). No doc token loads
  `\EFI\BOOT\SILICIUM_UEFI.fd` as an EFI app; it is the builder's
  production-image convention (host-side rescue/repack source). Its
  presence justifies no device dest.
- **Whole-image / fastboot (options a/b) — prohibited, §1.** Tokens:
  `TEST-GUIDE.md` L149–156 ("must **never** be `fastboot flash`ed…
  Whole-image `dd`… prohibited"), `WINPEBUILD-AUDIT.md` §6,
  `WINPEDEPLOY-AUDIT.md` §3. `fastbootd` only resizes logical (super)
  partitions, not physical `userdata` (`TEST-GUIDE.md` L147–149).

## 4. ESP dest verdict (ranked, with evidence)

| Rank | Dest | Evidence for / against |
|---|---|---|
| **1 (minimal spec)** | **Nowhere — ESP slice not deployed.** `pe` only: contents-push (§5.2A pattern) or `pe`-slice `dd`. ESP contents (minus FD/readme) reach the phone **as the `pe` tree**, which already contains both `EFI/BOOT/BOOTAA64.EFI` and `EFI/Microsoft/Boot/bootmgfw.efi`+BCD at identical hashes (§2). | Matches every existing TEST-GUIDE Step 2 token (only `pe` created/pushed/`dd`ed; ESP explicitly skip-if-unknown). Builder wrote the identical tree to both partitions precisely so either path boots (`WINPE-AUDIT.md` L82–94). Cost: one 838,825,984 B shrink (WINPEDEPLOY §5.1). Gate: Mu BDS reaching the `pe` volume file (auto-enumeration UNKNOWN, §5 boot chain) — device test decides, not host docs. |
| 2 (contingency) | **New ESP-typed partition alongside `pe`, ESP slice `dd`ed** (exact layout §5.3). | Matches the artifact GPT layout/builder intent literally. Needed only if the device test shows Mu's registered `\EFI\Microsoft\Boot\bootmgfw.efi` option (§5) selects volumes by ESP GPT type and ignores `pe`, while the `pe` BOOTAA64 fallback also fails to enumerate. Costs a double shrink (1,677,686,784 B) duplicating 633 MB of tree — why the guide never tokenised it. FD/readme still inert. |
| 3 (Step 3 only) | **Windows-deploy ESP created by full-Windows flow** — the production builder builds its own ISO-derived ESP (512 MiB default, `make-production-image.py`), a different content set (install BCD, not PE `boot.wim` BCD). | Correct frame for Step 3, irrelevant to the Step 2 PE-boot test: before any Windows Setup runs, something must boot PE, and that something is the Mu FD → BDS → FAT-file chain on `pe`. Whether Setup itself creates/reuses an ESP on this UFS target is unproven (UFS driver gated) — do not spec the WinPE ESP slice as that future ESP. |
| Reject | Merge into BOOT FAT (ii); whole-image `dd`/`fastboot flash` (a/b). | §3 contradictions; prohibition tokens §1. |

So WINPEDEPLOY M5 is resolved functionally: **ESP slice dest = none in
the minimal WinPE deploy** (its boot content is duplicated on `pe`);
rank-2 ESP partition is a device-test contingency, not the guide default.

## 5. Corrected minimal deploy spec (for GUIDE4; not applied)

Preconditions unchanged: backup done, Step 1 UEFI temp-boot proven
(currently gated on the FD hang — nothing here authorises flashing),
custom recovery with `adb` + pushed `parted`/`gdisk`. Record from
`(parted) print` twice: `userdata` number `N`, start `U0s`, end `U0e`
(all UNKNOWN until then; no PIT).

### 5.1 Partitions to create: `pe` only (one new partition)

```text
parted /dev/block/by-name/sda
print                                  ; confirm N, U0s, U0e twice
rm <N>                                 ; deletes old userdata (erase)
mkpart userdata ext4 <U0s> <U0e-1638332>
mkpart pe fat32 <U0e-1638331> <U0e>    ; 1638332 sectors = 838825984 B exactly
print                                  ; VERIFY pe=1638332s/838825984B, end<=U0e
quit                                   ; parted writes primary+backup GPT
```

(`U0e` = old `userdata` end = last usable LBA, disk-end−34, not disk
end; 1 MiB-alignment variant 1638400 s per WINPEDEPLOY §5.1/M8; never
hand-`dd` GPT sectors.)

### 5.2 Deploy `pe` (exact slice offsets from WINPEDEPLOY §1/§5.2B)

Primary — contents-push (format first):
`mke2fs -t ext4 /dev/block/sda<N>`; `mkfs.fat -F32 -s1 /dev/block/sda<N+1>`
(push only); ensure tree carries `efi/microsoft/boot/bootmgfw.efi`
(`cp <extracted>/efi/boot/bootaa64.efi <extracted>/efi/microsoft/boot/bootmgfw.efi`
for a direct zip-tree push); `mount /dev/block/by-name/pe /mnt/pe`;
`adb push <extracted>/. /mnt/pe/`.

Equivalent — slice `dd` (skip `mkfs.fat` on `pe`; slice already FAT32):
host `dd if=out/a71-winpe.img of=<host_pe_slice> bs=512 skip=1638434
count=1638332` (or `mcopy -s -i out/a71-winpe.img@@838878208 '::/' …`);
device `adb push <host_pe_slice> /workspace/pe.fat`, `pe` unmounted,
`dd if=/workspace/pe.fat of=/dev/block/by-name/pe bs=512 count=1638332`.
Alias tokens (`by-name/pe` vs `sda<N+1>`) MUST-VERIFY ON DEVICE (M7);
`<N>` UNKNOWN until `print`.

ESP slice in the minimal spec: **do not deploy** (host extraction only:
`dd … bs=512 skip=34 count=1638400`, offset 17408 — contingency §5.3).

### 5.3 Rank-2 contingency layout (only if §5.4 device test fails on `pe`)

Shrink 3,276,732 sectors = 1,677,686,784 B (`logs/phase-espdest-arith.log`):
`userdata [U0s, U0e-3276732]`; **ESP [U0e-3276731, U0e-1638332]**
(1,638,400 s = 838,860,800 B; artifact `skip=34 count=1638400`);
`pe [U0e-1638331, U0e]` (1,638,332 s; `skip=1638434 count=1638332`).
Slice-`dd` both (skip both `mkfs.fat`); device block tokens for the ESP
partition (`by-name` casing/number) UNKNOWN until `print` — MUST-VERIFY,
do not invent. FD/readme on the ESP slice remain inert.

### 5.4 Boot chain after deploy

```text
fastboot boot out/Mu-a71-boot.img        (temp, RAM only; writes nothing)
  -> ABL loads Android bootimg kernel -> BootShim -> Mu FD (RAM)
  -> EDK2 BDS boot options, candidates in order:
     (1) Mu registered option: \EFI\Microsoft\Boot\bootmgfw.efi
         (EFI_BOOTMGFW_FILE_PATH, WINPE-AUDIT L111-113) — volume selection
         (any FAT volume vs ESP-typed only): UNKNOWN host-side.
         On `pe` the file exists with ESP-identical hash (§2).
     (2) \EFI\BOOT\BOOTAA64.EFI fallback on the `pe` volume —
         auto-enumeration by Mu BDS without Boot####: UNKNOWN until
         device test (WINPECHK/WINPE-AUDIT carried UNKNOWN).
     (3) manual Boot#### entry in EDK2 Boot Manager -> pe volume
         \EFI\BOOT\BOOTAA64.EFI (TEST-GUIDE Step 2 step 6).
  -> bootmgfw.efi (501fbc16…) -> BCD (0865e429…; internal device paths
     UNKNOWN, offline bcdedit fix may be needed)
  -> winload.efi inside boot.wim -> sources\boot.wim (0b50165b…) -> WinPE
```

BootOrder/NVRAM persistence across the temp `fastboot boot`: UNKNOWN
host-side (no doc token); a manual Boot#### may need recreating per temp
boot. FD executed en route is the bootimg-kernel FD — the ESP
`SILICIUM_UEFI.fd` file participates at no step (§3).

## 6. Harness / logs / cleanup

`scripts/test-espdest.py` (stdlib only): artifact size/sha; live
PMBR/GPT/ESP+pe layout+BPB+FSInfo; pure-python FAT inventories of ESP
(56 files/636,816,545 B) and `pe` (54/633,670,311 B, FD+readme absent)
with cluster-chain sha256 of BOOTAA64/bootmgfw/BCD/boot.wim/boot.sdi
(both) + FD/readme (ESP); BOOTIMG `ANDROID!`/not-FAT/size tokens;
TEST-GUIDE/WINPEDEPLOY/WINPEBUILD/WINPE-AUDIT/builder/BOOTIMG token
asserts. Seed: sparse tmp parse-copy with ESP LastLBA flipped −1 (GPT
CRCs recalculated) must FAIL the ESP expected-size compare
(`SEED-DETECTED`), scratch self-cleaned. Results: full rc 0, 83 PASS
(`logs/phase-espdest-harness.log`); `--seed-only` rc 0, 3 PASS
(`logs/phase-espdest-seed.log`); post-cleanup re-run rc 0, 83 PASS
(`logs/phase-espdest-harness-postclean.log`).

Logs: `logs/phase-espdest-{parse,mdirexplore,mcopy,arith,harness,seed,harness-postclean,cleanup}.log`.
Scratch `tmp/phase-espdest/` (explorer, mcopy extracts; harness seed
self-cleans `tmp/phase-espdest/test`) deleted at lane end, verified absent.
