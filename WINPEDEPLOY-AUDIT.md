# WINPEDEPLOY audit — `out/a71-winpe.img` layout vs PIT/TEST-GUIDE deploy plan (host-only)

Lane WINPEDEPLOY. Host-only spec audit, **no device ops**, no git ops.
Scratch only `tmp/phase-winpeploy/` (parse/arith scripts, slice/mcopy
tests), deleted at lane end (§7). This file is a **spec correction for
the next guide lane** — `TEST-GUIDE.md` itself is NOT edited here.
Device `userdata` size is **UNKNOWN** (no PIT dump exists, `PIT-AUDIT.md`
NEGATIVE-absent), so every on-device size below is a formula in the old
`userdata` start/end LBA, plus exact shrink sizes from the artifact.

Artifact reconciled: `out/a71-winpe.img` 1,677,721,600 B (1600 MiB),
sha256 `b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7`
(`WINPEBUILD-AUDIT.md` §4, independently re-parsed this lane,
`logs/phase-winpeploy-parse.log`).

## 1. Artifact layout, exact (GPT parse + FAT BPB/FSInfo + mdir)

Parse method: stdlib struct read of PMBR/GPT primary+backup headers and
entries (same patterns as `scripts/test-winpebuild.py`: PMBR `0xEE`+
`55 aa`, `EFI PART` sig, header CRC, entries CRC, 32×128 shape), then
FAT32 BPB (`FAT32   ` + `55 aa`, tot32, FSInfo free clusters at +488)
and read-only `mdir -i out/a71-winpe.img@@<off> -/` content sums
(`logs/phase-winpeploy-slices.log`). GPT: entries LBA 2, backup header
LBA 3276799, first usable 34, last usable 3276765.

| Partition | GPT type | LBA first–last | Sectors | Partition bytes (MiB) | Byte offset | BPB tot32 (sectors) | Data area (clusters×512) |
|---|---|---:|---:|---:|---:|---:|---:|
| `ESP` | `C12A7328-F81F-11D2-BA4B-00A0C93EC93B` | 34–1638433 | 1,638,400 | 838,860,800 (800.0) | 17,408 (`0x4400`) | 1,638,378 | 1,613,140 cl = 825,927,680 B |
| `pe` | `EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7` | 1638434–3276765 | 1,638,332 | 838,825,984 (799.966796875) | 838,878,208 (`0x32004400`) | 1,636,299 | 1,611,093 cl = 824,879,616 B |

Content vs partition size (the "800 MiB minus?" question, resolved):

- **ESP partition is exactly 800 MiB** — nothing is subtracted for the
  FD at GPT level. The FD (3,145,728 B) and `A71WINPE.txt` (506 B) are
  *contents inside* that 800 MiB: ESP file-content sum 636,816,545 B
  (54 populated files; mdir lists 86 entries incl. dir `.`/`..`) vs
  `pe` 633,670,311 B — difference exactly 3,146,234 B = FD + readme.
  ESP free (FSInfo 369,315 clusters = mdir) 189,089,280 B.
- **`pe` partition is 68 sectors (34,816 B) smaller than ESP**, not
  800 MiB exact. Builder logic (`scripts/make-winpe-image.py` L163–167,
  built `--size-mib 1600 --esp-mib 800`): total sectors
  = 1600×2048 = 3,276,800; ESP 34..34+800×2048−1; `pe_first = esp_last+1`,
  `pe_last = total-34-1` = 3,276,765. Front gap 34 sectors (PMBR+header+
  32 entries) + ESP 1,638,400 + pe 1,638,332 + tail gap 34 (32 backup
  entries + backup header) = 3,276,800. So pe = 800 MiB − 68×512 B.
- **FAT-file size ≠ GPT partition size for `pe`**: builder sets
  `pe_mib = (pe_last-pe_first+1)//2048` = 799 (floor), formats a
  799 MiB (837,812,224 B) FAT file, and copies it into the GPT slot;
  the last 1,980 sectors (1,013,760 B) of the GPT `pe` partition are
  zero slack past the FAT volume. ESP FAT file is 800 MiB exact.
  Content proof: pe file bytes 633,670,311 B, free 191,187,456 B
  (FSInfo 373,413 clusters, matches mdir), used clusters 1,237,680.
- Therefore the deploy-relevant numbers are three distinct things:
  (a) **artifact `pe` partition bytes = 838,825,984** (GPT slot, dd
  `count`), (b) **FAT volume bytes ≈ 799 MiB file / BPB tot32
  1,636,299 sectors**, (c) **tree content bytes = 633,670,311**
  (minimum payload a push-format must hold, before FAT overhead).
  Sizing the device `pe` partition to (a) satisfies all three.

## 2. Deploy-plan arithmetic (userdata UNKNOWN → formulas)

Let old `userdata` be: number `N` (UNKNOWN until recovery `print`, no
PIT), start LBA `U0s`, end LBA `U0e` (last usable LBA of old userdata,
i.e. disk-end − 34; both UNKNOWN host-side). Old size
`U_bytes = (U0e-U0s+1)×512` UNKNOWN.

Corrected shrink (exact artifact `pe` slot):

```
shrink_sectors = 1638332          shrink_bytes = 838825984  (799.966796875 MiB)
userdata_new_end = U0e - 1638332
userdata_new_bytes = U_bytes - 838825984        ; start U0s unchanged
pe_start_LBA = userdata_new_end + 1 = U0e - 1638331
pe_end_LBA   = U0e                  ; sectors = 1638332 exactly
```

Scenarios compared (`logs/phase-winpeploy-arith.log`):

| Plan | Shrink | pe allocated | Δ vs artifact `pe` bytes (838,825,984) |
|---|---:|---:|---:|
| Corrected (this audit) | 838,825,984 B = 1638332 s | 838,825,984 B | 0 |
| TEST-GUIDE `<End - 4GB> <End>` read as 4 GiB (PIT-AUDIT reading) | 4,294,967,296 B = 4096 MiB = 8388608 s | 4 GiB | **+3,456,141,312 B (+3296.033 MiB, 5.12×)** |
| Same expression if parted reads `GB` decimal | 4,000,000,000 B = 7812500 s | 4 GB | +3,161,174,016 B; unit ambiguity alone = 294,967,296 B |
| PIT Scenario A (obsolete 64 MiB carrier) | 67,108,864 B | was 32 MiB pe slice then | **−771,717,120 B short** for today's `pe` slot; −805,271,552 B vs old 32 MiB slice diff |
| Whole-image dd misreading (PROHIBITED, §3) | 1,677,721,600 B | whole 1600 MiB GPT disk | +838,895,616 B over `pe` slot, and would stamp a foreign GPT at offset 0 |

GPT backup-header relocation — what the guide actually says, quoted:

> "Check `(parted) print` twice before `rm`." (`TEST-GUIDE.md` L140–141)
>
> "push `parted` and `gdisk` into `/workspace`, run
> `parted /dev/block/by-name/sda`, note the `userdata` partition
> number/start/end from `print`, delete it (`rm <Number>`), recreate
> `userdata` smaller, then `mkpart pe fat32 <End - 4GB> <End>`, `quit`."
> (`TEST-GUIDE.md` L173–177)

`PIT-AUDIT.md` L100–107 caveat (MUST-VERIFY ON DEVICE): the sequence
only frees tail space if recreated `userdata` ends mid-disk, `pe`
starts at that new end, and `pe` End = old `userdata` End (last usable
LBA before the backup GPT header at disk end); recreating `userdata`
to the old End first, or letting `pe` End run past old `userdata` End,
overwrites/overlaps the backup header. Host-side exact LBAs are
UNKNOWN — they come from the recovery `print`. Operationally: let
`parted` itself rewrite primary+backup GPT on `quit`; never hand-dd
GPT sectors; re-`print` after `quit` and confirm `pe` end ≤ old
`userdata` end and the backup header is intact (exact verify command
beyond `print` is UNKNOWN in the guide — `gdisk` is only named as a
pushed tool).

## 3. Intended deploy method (verdict from guide text)

**Intended = contents-push into a freshly parted+formatted `pe`
partition. NOT whole-image dd, NOT fastboot flash.** Evidence:

- "the whole-disk builder image must **never** be `fastboot flash`ed
  over the phone; on device you push the *contents* of the WinPE tree
  into the new `pe` partition" (`TEST-GUIDE.md` L149–151).
- Step 2.3: builder output "is a carrier/proof — you do not flash it;
  in step 5 you push the tree contents" (L169–170); Step 2.5:
  `adb push <extracted>/. /mnt/pe/` so `efi/`, `sources/`, `boot/`
  sit at the `pe` root (L181–185).
- `PIT-AUDIT.md` L87–90: "The carrier is never flashed whole; on
  device the `pe` partition is created with recovery `parted` and the
  tree contents are pushed into it … so device `pe` size ≠ carrier
  size." (Its 64 MiB numbers are the obsolete fixture, §4 M2.)
- A partition-slice dd is only an *equivalent* mentioned in
  `WINPE-AUDIT.md` L190–191: "Equivalently, push the pe-partition
  slice extracted from the builder image." `TEST-GUIDE.md` contains
  **no `dd` deploy command at all**.

So: artifact **total** (1600 MiB) is never the shrink size; only the
`pe` slot/content is. A `dd` of the whole image to any device block
would overwrite that block's start with PMBR+GPT+ESP — prohibited.

## 4. Mismatches (8)

- **M1 — Guide shrink magnitude + unit.** `<End - 4GB>` allocates
  4 GiB/4 GB where the artifact `pe` slot needs 838,825,984 B
  (799.967 MiB): over-allocation 3,456,141,312 B (GiB reading) wasted
  from `userdata` for zero benefit (content is 633,670,311 B). The
  typed `4GB` unit is itself ambiguous (decimal GB vs GiB differ by
  294,967,296 B) and depends on recovery `parted`'s current unit —
  UNKNOWN host-side. PIT-AUDIT's "4032 MiB more than the 64 MiB
  carrier" line is doubly stale (see M2).
- **M2 — PIT 64 MiB carrier plan obsolete.** PIT Scenario A
  (`userdata_new = userdata_old − 67108864`, ESP 32 + pe 32 MiB)
  describes the old fixture `out/a71-winpe.img` (67,108,864 B). The
  real artifact is 1,677,721,600 B with a 838,825,984 B `pe` slot:
  the 64 MiB shrink is short by 771,717,120 B, and a whole-image
  reading is short by 1,610,612,736 B. Do not use PIT Scenario A
  numbers; use §2 formulas.
- **M3 — Builder sizing in guide underspecified.** TEST-GUIDE Step
  2.3 pins only `--size-mib <N>` (no number, no `--esp-mib`). Builder
  default `esp_mib = max(16, total//2)` (L163) coincidentally gives
  800 for 1600, but any other `<N>` silently rescales both slots and
  `pe_last` (`total-34-1`, L166). Proven-for-this-tree params are
  `--size-mib 1600 --esp-mib 800` (`WINPEBUILD-AUDIT.md` §2); guide
  must pin them (recompute only if the tree changes).
- **M4 — Method ambiguity (whole-image vs slice vs push).** Guide
  primary is contents-push (§3); no dd exists in TEST-GUIDE. PIT's
  "carrier" wording + a 1600 MiB file invite whole-image dd
  misreadings. Verdict: push contents (primary) or dd the `pe`
  slice only (equivalent, §5B); whole-image dd / `fastboot flash`
  prohibited. Artifact total ≠ shrink.
- **M5 — ESP slice has no deploy dest.** The guide creates only a
  `pe` partition and pushes only there ("either BDS enumerates the
  ESP … or the `pe` fallback", Step 2.6). The artifact's 800 MiB ESP
  slice (tree + FD + `A71WINPE.txt`) is deployed nowhere by Step 2;
  an existing phone ESP partition (name/number/size) is UNKNOWN
  (no PIT). ESP-slice dd dest = **UNKNOWN** — do not invent one (§5).
- **M6 — Pushed-tree source loses builder synthesis.** Step 2.5
  pushes `<extracted>` (zip tree), which lacks
  `efi/microsoft/boot/bootmgfw.efi` (`WINPECHK-AUDIT.md` §2); the
  builder's synthesis of that file from `BOOTAA64.EFI` happens only
  inside the built image (live `make-winpe-image.py` L200–210,
  input tree untouched) and is discarded by a literal Step 2.5.
  GUIDE2 §3's "the builder does not do this copy itself" is stale
  w.r.t. the live builder. Pe-root `EFI/BOOT/BOOTAA64.EFI` fallback
  exists in the zip tree, so push still works for that path; for
  the bootmgfw path either apply GUIDE2's manual `cp` in `<extracted>`
  or push/dd the builder `pe` slice (§5).
- **M7 — Device-path/number tokens incomplete across lanes.**
  TEST-GUIDE Step 2.4 names `parted /dev/block/by-name/sda` and
  `mkfs.fat -F32 -s1` with **no device argument**; the mount token
  `mount /dev/block/by-name/pe /mnt/pe` and format tokens
  `mke2fs -t ext4 /dev/block/sda<Number>` /
  `mkfs.fat -F32 -s1 /dev/block/sda<Number + 1>` (`WINPE-AUDIT.md`
  rows 11–12) never appear in TEST-GUIDE. `<Number>` is UNKNOWN
  until recovery `print`; whether `/dev/block/by-name/pe` and
  `/dev/block/sda<N>` both exist in the recovery build is UNKNOWN.
  §5 uses only these guide tokens, with placeholders marked UNKNOWN.
- **M8 — GPT tail / `<End>` / alignment ambiguity.** `<End>` must
  mean old `userdata` End (last usable LBA, disk-end−34), not disk
  end — otherwise `pe` overlaps the 34-sector backup area (§2
  quote). `pe` size 1,638,332 sectors is **not** 1 MiB-aligned
  (≡1980 mod 2048): a recovery `parted` that aligns to 1 MiB or
  rounds by display unit will silently change the size. Corrected
  spec (§5) requires verifying printed `pe` size = 1638332 sectors
  before `quit`, with an alignment-safe 800 MiB variant noted.

## 5. Corrected deploy spec (text for next guide lane; NOT applied)

### 5.0 Host build (pin the proven params for this tree)

```bash
python3 scripts/make-winpe-image.py --pe-dir <extracted> --out out/a71-winpe.img --size-mib 1600 --esp-mib 800 --fd out/SILICIUM_UEFI-windows8.fd
```

(If the WinPE tree changes, recompute: each slot ≥ tree bytes +
margin; ESP also carries the 3,145,728 B FD. Builder defaults must
not be relied on — M3.)

### 5.1 Recovery repartition (parted; sector-exact)

Preconditions (MUST-VERIFY ON DEVICE): backup done; custom recovery
with `adb`; `parted`/`gdisk` pushed to `/workspace` (guide tokens).
Record from `(parted) print` — twice, before any `rm`: `userdata`
number `N` (UNKNOWN until then), start `U0s`, end `U0e`, and the
display unit/alignment behaviour of this recovery build (UNKNOWN).

```text
parted /dev/block/by-name/sda
print                                  ; confirm N, U0s, U0e twice
rm <N>                                 ; deletes old userdata (erase)
mkpart userdata ext4 <U0s> <U0e-1638332>        ; new end = U0e-1638332
mkpart pe fat32 <U0e-1638331> <U0e>             ; =1638332 sectors exactly
print                                  ; VERIFY pe = 1638332s / 838825984B,
                                       ; end <= U0e, backup header intact
quit                                   ; parted writes primary+backup GPT
```

Replace the guide's `<End - 4GB> <End>` with the sector expressions
above (M1/M8). If this recovery build forces 1 MiB alignment, the
alignment-safe allocation is 1638400 sectors (800 MiB exact,
+68 sectors): `userdata` end `U0e-1638400`, `pe` start `U0e-1638399`
— stated variant only, verify printed size either way. Never let
`pe` end pass `U0e`; never dd GPT sectors by hand (M8, §2 caveat).

Format (guide tokens only; `<N>` still UNKNOWN until `print`):

```bash
mke2fs -t ext4 /dev/block/sda<N>                    # WINPE-AUDIT row 11
mkfs.fat -F32 -s1 /dev/block/sda<N+1>               # WINPE-AUDIT row 11 (push method only, §5.2A)
```

`/dev/block/by-name/pe` is the same partition by the mount token
(`WINPE-AUDIT.md` L187); which alias this recovery exposes for
format/dd is **MUST-VERIFY ON DEVICE** (M7). No other device path
is asserted in this audit.

### 5.2A Deploy — guide-primary: push contents (no dd)

Ensure the pushed tree carries `bootmgfw.efi` (M6), either:

```bash
cp <extracted>/efi/boot/bootaa64.efi <extracted>/efi/microsoft/boot/bootmgfw.efi
```

(GUIDE2 §3 token; tree then matches builder output), or use the
builder `pe` slice extracted on host (§5.3 mcopy) as the tree.
Then, on device:

```bash
mount /dev/block/by-name/pe /mnt/pe
adb push <extracted>/. /mnt/pe/
```

(`adb push` token verbatim from TEST-GUIDE Step 2.5; with the
mcopy-extracted tree, substitute that directory for `<extracted>`.)
Verify `efi/`, `sources/`, `boot/` at `pe` root with a directory
listing on device (TEST-GUIDE L188; listing tool token UNKNOWN).

### 5.2B Deploy — equivalent: partition-slice dd (exact offsets)

Host, extract both slices read-only from the artifact (offsets =
GPT first-LBA×512 from §1; tested this lane,
`logs/phase-winpeploy-slices.log`):

```bash
dd if=out/a71-winpe.img of=<host_esp_slice> bs=512 skip=34       count=1638400
dd if=out/a71-winpe.img of=<host_pe_slice>  bs=512 skip=1638434 count=1638332
```

Host mcopy alternative, contents extraction (tested; direct
`@@offset` form, no slice files needed):

```bash
MTOOLS_SKIP_CHECK=1 mcopy -s -i out/a71-winpe.img@@838878208 '::/' <host_pe_tree>/
MTOOLS_SKIP_CHECK=1 mcopy -s -i out/a71-winpe.img@@17408 '::/EFI/BOOT/SILICIUM_UEFI.fd' <host_fd_copy>
```

(`<host_pe_tree>` then feeds §5.2A's `adb push`.) On device, push
the slice into the guide's `/workspace` token area and dd it to the
`pe` block device — `pe` must NOT be mounted for the dd:

```bash
adb push <host_pe_slice> /workspace/pe.fat
dd if=/workspace/pe.fat of=/dev/block/by-name/pe bs=512 count=1638332
```

Dest token `/dev/block/by-name/pe` is the guide's mount source
(`WINPE-AUDIT.md` L187); the alternate token
`/dev/block/sda<N+1>` (`N` UNKNOWN) may be used only if `print`/the
recovery shows that is the `pe` device (M7). If dd method is used,
skip `mkfs.fat` on `pe` (slice is already FAT32, builder
`mkfs.fat -F32 -S512 -s1`); order: parted → (userdata format) →
dd pe slice → mount+verify listing.

### 5.2C ESP slice — commands exist, dest UNKNOWN (do not deploy)

Host extraction commands are in §5.2B (`skip=34 count=1638400`,
offset 17408). **No corrected device dest is specified**: TEST-GUIDE
creates no ESP partition and names no ESP block device (M5).
Next guide lane must assign a dest from a real PIT/`print` first.
Whole-image dd and `fastboot flash out/a71-winpe.img` remain
prohibited in all variants (M4).

### 5.3 Boot (unchanged, still gated)

`fastboot boot out/Mu-a71-boot.img`, then ESP `\EFI\Microsoft\Boot\bootmgfw.efi`
enumeration, or `pe` `\EFI\BOOT\BOOTAA64.EFI` fallback / manual
Boot#### entry — auto-enumeration UNKNOWN until device test
(TEST-GUIDE Step 2.6). UEFI boot proof remains pending
(`WINPEBUILD-AUDIT.md` §6); nothing here authorises flashing.

## 6. Harness

`scripts/test-winpeploy.py` (stdlib only): artifact size/sha asserts;
live PMBR/GPT primary+backup CRC, ESP/pe type/LBA/sector-size, BPB
tot32 and FSInfo free-cluster asserts matching §1; TEST-GUIDE Step
2/GUIDE2 token asserts; PIT/builder token asserts. Seed: sparse
parse-copy in `tmp/phase-winpeploy/test` (only sectors the parser
reads) with pe LastLBA flipped −1 and GPT CRCs recalculated must
FAIL the expected-size compare (`SEED-DETECTED`); seed scratch
self-cleans. Results: full rc 0, 27 PASS
(`logs/phase-winpeploy-harness.log`); `--seed-only` rc 0, 3 PASS
(`logs/phase-winpeploy-seed.log`); post-cleanup re-run rc 0, 27 PASS
(`logs/phase-winpeploy-harness-postclean.log`).

## 7. Logs / cleanup

Logs: `logs/phase-winpeploy-{parse,arith,slices,harness,seed,harness-postclean,cleanup}.log`.
Scratch `tmp/phase-winpeploy/` (parse/arith scripts, slice/mcopy
tests, harness seed) deleted at lane end and verified absent;
post-cleanup harness re-run re-creates only its own seed dir and
self-cleans it (parent `rmdir` if empty).
