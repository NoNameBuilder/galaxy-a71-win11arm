# WINPEBUILD audit — real out/a71-winpe.img from local zip (host-only)

Lane WINPEBUILD. Host-only build, NO device ops/flash, no git ops.
Scratch only `tmp/phase-winpebuild/` (extracted tree + builder work +
verify slices), deleted at lane end (§5, verified absent).
Builder: live `scripts/make-winpe-image.py` with integrated
bootmgfw←BOOTAA64 synthesis (WINPEINT).

## 1. Precheck (`logs/phase-winpebuild-precheck.log`)

- Disk: project filesystem `/dev/nvme0n1p2` free 41,614,532,608 B
  (df -h Avail 39G) ≥ 5 GB gate. PASS.
- Zip `/home/signalss/Downloads/winpe_desktop_NODRIVERS.zip`:
  611,718,614 B, sha256
  `d60f2f012fea787224e347b4c8c2e9f4ba32aca7e23e68e2ef4cc0fbc468c7c7`
  == full WINPECHK-recorded hash. PASS (verified before extract).
- Builder live sha256 `594a157e34da860a002205067ece6080a909e66c99667ef5e4264053f32b4e49`
  == WINPEINT patched sha. FD `out/SILICIUM_UEFI-windows8.fd`
  3,145,728 B sha `eb07c963…98e4` present.

## 2. Size params + evidence

Choice: `--size-mib 1600 --esp-mib 800` (explicit).

- `TEST-GUIDE.md` Step 2 (L161–166) gives `--size-mib <N>` to fit the
  real tree and states the 64 MiB default fits only the fixture; it
  states **no numeric production size**.
- `WINIMG-AUDIT.md` (§1 fixture row): real tree needs `--size-mib`
  recomputed; each partition carries the full tree verbatim.
- `WINPECHK-AUDIT.md` §3–4: 1600/800 **proven rc 0 on this exact
  tree** (each partition ~634 MB tree + ESP FD; per-partition listing
  633,670,311 B used, ~191 MB free).

No numeric spec in TEST-GUIDE/WINIMG overrides WINPECHK, so the
WINPECHK proven params were used.

## 3. Extract + build

- Extract (`logs/phase-winpebuild-extract.log`): `unzip` exe present,
  `unzip -q <zip> -d tmp/phase-winpebuild/pe` rc 0; 53 files,
  632,131,423 B. Tree matches WINPECHK: `efi/boot/bootaa64.efi`
  1,538,888 B, `efi/microsoft/boot/bcd` 16,384 B, `boot/boot.sdi`,
  `sources/boot.wim` 593,484,575 B; no media-level `bootmgfw.efi`.
- Build (`logs/phase-winpebuild-builder.log`):
  `python3 scripts/make-winpe-image.py --pe-dir tmp/phase-winpebuild/pe --out out/a71-winpe.img --size-mib 1600 --esp-mib 800 --fd out/SILICIUM_UEFI-windows8.fd --work-dir tmp/phase-winpebuild/build`
  **rc 0** (137.7 s). Live synthesis fired, input tree untouched:
  `SYNTH EFI/Microsoft/Boot/bootmgfw.efi copied from efi/boot/bootaa64.efi sha256=501fbc16…`
  54 files populated per partition (53 zip + synthesized bootmgfw);
  FD embedded ESP-only (`eb07c963…`).

## 4. Artifact + verify (`logs/phase-winpebuild-verify.log`)

| Field | Value |
|---|---|
| Path | `out/a71-winpe.img` |
| Size | 1,677,721,600 B (1600 MiB) |
| sha256 | `b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7` |
| ESP | LBA 34–1638433, 838,860,800 B, type `C12A7328…93B`, FAT32; tree + `SILICIUM_UEFI.fd` + `A71WINPE.txt` |
| pe | LBA 1638434–3276765, 838,825,984 B, type `EBD0A0A2…44A7`, FAT32; same tree at root |

Whole-image sha differs from WINPECHK's manual-synth run (`0a70bbd4…`):
builder mints random disk/partition GUIDs per run; per-file contents
below are hash-identical, so this is expected, not content drift.

Verify results (honest limits: builder has **no verify mode** — its
in-log `mdir` listings plus the independent checks here):

- Python struct parse (stdlib): PMBR `0xEE` + `55 aa`; GPT primary
  `EFI PART` sig, header CRC and entries CRC match; backup header
  sig/CRC match; 2 partitions with expected types/LBAs above;
  `FAT32   ` boot-sector signature + `55 aa` at both partition starts.
  All PASS.
- mtools parse-back (test-winpe-image pattern, read-only slices):
  `mcopy` hash PASS on **both** partitions for `bootmgfw.efi` and
  `BOOTAA64.EFI` (`501fbc16…`), `BCD` (`0865e429…`), `sources/boot.wim`
  (`0b50165b…`); ESP-only FD hash PASS (`eb07c963…`), FD absent on `pe`.
- Limits: header/FAT/hash checks prove container + file contents,
  not loader execution. BCD internal device paths not parsed
  (UNKNOWN carried from WINPECHK).

## 5. Harness + cleanup

`scripts/test-winpebuild.py` (stdlib only): embedded size/sha asserts,
live PMBR/GPT/entries-CRC/partition/FAT-sig asserts; seed = full tmp
copy with flipped GPT-header byte must FAIL (`SEED-DETECTED`,
`gpt-primary-sig`+`gpt-primary-crc`), harness self-cleans seed scratch.
Results: full rc 0, 7 PASS (`logs/phase-winpebuild-harness.log`);
`--seed-only` rc 0, 3 PASS (`logs/phase-winpebuild-seed.log`);
post-cleanup re-run rc 0, 7 PASS
(`logs/phase-winpebuild-harness-postclean.log`).

Cleanup (`logs/phase-winpebuild-cleanup.log`): `tmp/phase-winpebuild/`
(extract + work + verify slices) deleted and verified absent; the
post-cleanup harness run recreated only `tmp/phase-winpebuild/test`
for its seed and self-cleaned it + empty parent (absent after).
Builder-imported `scripts/__pycache__/make-gpt.cpython-314.pyc` from
this build removed; other pyc files there belong to parallel lanes,
left untouched. Only `out/a71-winpe.img` kept from scratch outputs.

Logs: `logs/phase-winpebuild-{precheck,extract,builder,verify,harness,seed,harness-postclean,cleanup}.log`.

## 6. Gate note

UEFI boot proof still **pending device GCD/assert hunt** (FD10-class
DxeCore ASSERT, per WINIMG/TEST-GUIDE): image is ready host-side,
deployment to the phone `pe` partition stays gated until a temporary
UEFI boot is proven on device. Never `fastboot flash` this whole-disk
image; on device, push tree contents to the `pe` partition root
(TEST-GUIDE Step 2).
