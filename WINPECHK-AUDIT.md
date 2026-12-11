# WINPECHK audit — local WinPE zip vs required tree (host-only)

Lane WINPECHK. No device ops, no downloads, no git ops. Scratch only
`tmp/phase-winpechk/` (removed at lane end; harness recreates
`tmp/phase-winpechk/test` on demand and self-cleans it).
Sources read: `WINIMG-AUDIT.md`, `WINPE-AUDIT.md`,
`scripts/make-winpe-image.py`, `TEST-GUIDE.md` Step 2.
Harness: `scripts/test-winpechk.py` (stdlib only) — rc 0, 28 PASS /
0 FAIL full (`logs/phase-winpechk-harness.log`), `--seed-only` rc 0,
9 PASS (`logs/phase-winpechk-seed.log`), post-cleanup rc 0, 28 PASS
(`logs/phase-winpechk-harness-postclean.log`). Real-tree builder run
in tmp scratch: rc 0 (§3).

Verdict: **usable-with-manual-synthesis** (one-file copy, hash-proven).
NOT usable-as-is by the builder, and builder synthesis does NOT fix it
(builder synthesizes the reverse direction). NOT
unusable-missing-core: `winload.efi` is present inside `boot.wim`.
No re-download needed if the local zip hash below matches.

## 1. Candidate search (bounded, `logs/phase-winpechk-search.log`)

Bounded find: `/home/signalss/Downloads` maxdepth 4 + project `tmp/`
+ `out/`; match `*winpe*` (any extension) OR `*.zip` > 50 MiB.
8 candidates. Hash policy: only the largest candidate was hashed per
run to save time — run 1 hashed the largest >50 MiB zip overall
(28 GB Samsung zip, irrelevant, see table note); the lane compare
hash is the largest **WinPE-named zip** (`d60f2f01…` below). All other
candidates are size-only.

| Size (B) | Path | Kind | sha256 |
|---|---|---|---|
| 28,837,725,506 | `/home/signalss/Downloads/SAMFW.COM_SM-S931B_EUX_S931BXXUCDZIF_fac.zip` | zip >50MiB, not WinPE | `427506d44f050a95563098ce4ca76afd5ededd5ba1d30cd7b5dafecfc6be43dc` (run-1 literal largest-only hash; not a WinPE candidate) |
| 611,718,614 | `/home/signalss/Downloads/winpe_desktop_NODRIVERS.zip` | **WinPE zip (lane subject)** | `d60f2f012fea787224e347b4c8c2e9f4ba32aca7e23e68e2ef4cc0fbc468c7c7` |
| 471,229,202 | `/home/signalss/Downloads/NikGapps-crdroid-official-arm64-16-20260223-signed.zip` | zip >50MiB | size-only (not hashed) |
| 449,029,984 | `/home/signalss/Downloads/PixelifyNext-BETA-v7.0.zip` | zip >50MiB | size-only (not hashed) |
| 222,712,392 | `/home/signalss/Downloads/agent_traffic_mod.zip` | zip >50MiB | size-only (not hashed) |
| 126,643,892 | `/home/signalss/Downloads/codecharta-visualization-linux-x64.zip` | zip >50MiB | size-only (not hashed) |
| 100,718,670 | `/home/signalss/Downloads/BL_S931BXXUCDZIF_S931BXXUCDZIF_MQB115062986_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` | zip >50MiB | size-only (not hashed) |
| 67,108,864 | `out/a71-winpe.img` | `*winpe*` name, fixture image (not a zip) | size-only this lane (fixture hash in WINPE-AUDIT) |

No `*winpe*` zip under project `tmp/` at search time. Zip compare
hash for any re-download: **611,718,614 B,
sha256 `d60f2f012fea787224e347b4c8c2e9f4ba32aca7e23e68e2ef4cc0fbc468c7c7`**
(`logs/phase-winpechk-inventory.log`). This matches the lane-observed
hash in `WINIMG-AUDIT.md` §2 (provenance vs the Drive folder there was
UNKNOWN; this lane still does not prove Drive provenance — only that
the local file is unchanged since WINIMG).

## 2. Zip member inventory vs required tree (`logs/phase-winpechk-inventory.log`)

Method: `zipfile` central-directory listing only for the table
(no full extract for this section), then a single-member
`sources/boot.wim` extract to scratch for `wimlib-imagex info/dir`
(`logs/phase-winpechk-wimextract.log`, `phase-winpechk-wiminfo.log`,
`phase-winpechk-wimdir-core.log`) and tiny member extracts for hashes
(`logs/phase-winpechk-hashes.log`). 63 entries = 53 files + 10 dirs;
top level exactly `boot/`, `efi/`, `sources/` (guide layout row 6).

Required paths are the exact verify list in `WINPE-AUDIT.md` L133–138
plus builder `REQUIRED` (`make-winpe-image.py` L30). Matching is
case-insensitive (builder `find_rel` semantics).

| Required path | Zip media level | Size / sha256 (where read) | Verdict |
|---|---|---|---|
| `efi/microsoft/boot/bootmgfw.efi` | **MISSING** (no `bootmgfw` anywhere at media level) | — | Builder hard-require FAIL (§3). Same binary present as `efi/boot/bootaa64.efi` (next rows) |
| `efi/microsoft/boot/bcd` | present `efi/microsoft/boot/bcd` | 16,384 B, sha `0865e42902204badb7f07f0b91bc30c8f58e7336f8f3a0687a355e933c70fc41` | BCD store present. Internal device paths not parsed this lane — UNKNOWN, may need offline `bcdedit /store` fix (WINPE-AUDIT) |
| `efi/microsoft/boot/winload.efi` | **MISSING at media level** (no `winload` anywhere in zip listing) | — | Present **inside** `boot.wim`: `/Windows/System32/winload.efi` and `/Windows/System32/Boot/winload.efi` (WIM dir listing). Normal WinPE media design; builder does not require media-level winload |
| `boot.sdi` (either location) | present `boot/boot.sdi`; absent `efi/microsoft/boot/boot.sdi` | 3,170,304 B, sha `cd2c00ce027687ce4a8bdc967f26a8ab82f651c9becd703658ba282ec49702bd` | Satisfies WINPE-AUDIT "either location" |
| `sources/boot.wim` | present `sources/boot.wim` (no `winpe.wim` anywhere) | 593,484,575 B; file sha `0b50165bf40ce64f0a5193a14439333aa78a498117846d5dbfa3169ef479925b` (builder as-is log). `wimlib-imagex info`: 1 image, boot index 1, LZX, "Windows PE 10.0.19041.1", ARM64, total bytes 2,234,093,347, default language zh-CN | Present and real (not a fixture stand-in) |
| `efi/boot/bootaa64.efi` | present `efi/boot/bootaa64.efi` | 1,538,888 B, sha `501fbc16120c43027d8ecab4482f6571adbdc9dd75048472ffc3031662bb1be1` | Present. Hash **equals** in-WIM `/Windows/Boot/EFI/bootmgfw.efi` (same size/hash, `logs/phase-winpechk-hashes.log`, `phase-winpechk-synth.log`) — proven same binary, safe to copy to `bootmgfw.efi` path |
| `boot/` directory contents | present: `boot/boot.sdi`, `boot/bootsect.exe`, `boot/etfsboot.com`, `boot/fonts/*.ttf`, `boot/resources/bootres.dll` | — | Present |
| `winpeshl.ini` / `startnet.cmd` | absent at media level | — | Inside WIM: `/Windows/System32/winpeshl.exe` and `/Windows/System32/startnet.cmd` present (dir listing); `winpeshl.ini` itself not seen in core listing |
| driver `.inf` tree | **none at media level**: 0 `.inf` members, no drivers dir | — | "Driverless" confirmed at media level. In-WIM inbox INFs exist (`/Windows/INF/*.inf` in dir listing) — those are stock PE inbox drivers, not an A71 driver tree; no A71 drivers expected or present |

Other media members: `efi/microsoft/boot/{cdboot.efi,cdboot_noprompt.efi,
efisys.bin,efisys_noprompt.bin,winsipolicy.p7b}`, duplicated font sets
under `boot/fonts/` and `efi/microsoft/boot/fonts/`. Uncompressed
total 632,131,423 B across 53 files (593,484,575 B is `boot.wim`).

## 3. Builder logic: synthesis vs hard-require (`scripts/make-winpe-image.py`)

- Hard-requires (L30, checked L186–195, fail rc 1 naming each missing
  file, no output written): `EFI/Microsoft/Boot/bootmgfw.efi`,
  `EFI/Microsoft/Boot/BCD`, `sources/boot.wim` (case-insensitive).
  Media-level `winload.efi` is **not** in `REQUIRED`.
- Synthesizes (L206–215): only `EFI/BOOT/BOOTAA64.EFI`, as a copy of
  `bootmgfw.efi`, when the tree lacks one (`SYNTH …` log line).
- Does **not** synthesize: `bootmgfw.efi` (reverse direction — it
  never copies `BOOTAA64.EFI` → `bootmgfw.efi`), `BCD`, `boot.wim`,
  `winload.efi`, `boot.sdi`.

Consequence for this zip: builder synthesis is the wrong direction
and cannot help (zip already has `BOOTAA64.EFI`; it lacks
`bootmgfw.efi`). The fix is a manual copy in the extracted tree,
proven hash-safe above:

```bash
cp <extracted>/efi/boot/bootaa64.efi <extracted>/efi/microsoft/boot/bootmgfw.efi
```

### Builder runs this lane (tmp only, `tmp/phase-winpechk/`)

- As-is on extracted zip tree: rc 1, `PE-FILE …bootmgfw.efi MISSING`,
  `BCD present`, `sources/boot.wim present`, no image written
  (`logs/phase-winpechk-builder-asis.log`). Exactly one of the three
  builder-required files is missing.
- After manual copy (§ above, all three hashes equal `501fbc16…`,
  `logs/phase-winpechk-synth.log`): **rc 0** on the full real
  extracted tree, output only in scratch
  (`logs/phase-winpechk-builder-real.log`): image 1,677,721,600 B
  (1600 MiB), sha256
  `0a70bbd45c1cadc78a3f62e31f5eabb541f176002e13888d2611ab71a803b749`;
  ESP LBA 34–1638433 (838,860,800 B), `pe` LBA 1638434–3276765
  (838,825,984 B); 54 files per partition (53 zip files + manual
  `bootmgfw.efi` copy); `EFI/BOOT/BOOTAA64.EFI present … (no
  synthesis)` sha `501fbc16…`; FD embedded on ESP only, hash
  `eb07c963…` = `out/SILICIUM_UEFI-windows8.fd`. Builder log notes
  GPT writer imported `scripts/make-gpt.py`. Parse-back verify
  (`logs/phase-winpechk-verify.log`): `mcopy` hash PASS on **both**
  partitions for `bootmgfw.efi`/`bootaa64.efi` (`501fbc16…`), `BCD`
  (`0865e429…`), `sources/boot.wim` (`0b50165b…`). Scratch image and
  FAT slices deleted at lane end; hashes above are the record. The
  kept fixture `out/a71-winpe.img` was not overwritten.

## 4. Exact user actions

No download needed now: local zip present and hash recorded (§1).
Re-download **only** if that file is lost/corrupt (hash mismatch):
Drive folder `1-k4LwTuVw48e3Es_CIKPNf68CA9HXYRb`
(https://drive.google.com/drive/folders/1-k4LwTuVw48e3Es_CIKPNf68CA9HXYRb,
per WINPE-AUDIT/WINIMG-AUDIT; exact zip filename inside the folder is
UNKNOWN in the audits). After any download, require size
611,718,614 B and sha256 `d60f2f01…c7c7` (§1) before use; if a
download differs, treat it as a different zip and re-inventory.

Rebuild with the real tree (host, outside-repo extract; TEST-GUIDE
Step 2 form, sized for the real 632 MB tree — the 64 MiB default
fits only the audit fixture):

```bash
mkdir -p ~/Downloads/winpe
unzip -q ~/Downloads/winpe_desktop_NODRIVERS.zip -d ~/Downloads/winpe
cp ~/Downloads/winpe/efi/boot/bootaa64.efi ~/Downloads/winpe/efi/microsoft/boot/bootmgfw.efi
python3 scripts/make-winpe-image.py --pe-dir /home/<you>/Downloads/winpe \
  --out out/a71-winpe.img --size-mib 1600 --esp-mib 800 \
  --fd out/SILICIUM_UEFI-windows8.fd
```

Sizing rule behind 1600/800: each FAT partition carries the full
tree verbatim (~634 MB after the `bootmgfw.efi` copy; ESP also carries
the 3,145,728 B FD), so ESP and `pe` must each exceed the tree size
plus margin; recompute `--size-mib`/`--esp-mib` if the tree changes.
1600/800 is proven on this exact tree (§3 rc 0): mdir listing per
partition totals 633,670,311 B with 191,187,456 B free on the `pe`
listing.

On device (TEST-GUIDE Step 2, MUST-VERIFY ON DEVICE, not done here):
push the extracted tree **contents** (now including
`efi/microsoft/boot/bootmgfw.efi`) to the `pe` partition root so
`efi/`, `sources/`, `boot/` sit at root, then boot
`\EFI\BOOT\BOOTAA64.EFI` fallback or ESP `bootmgfw.efi`. Never
`fastboot flash` the whole-disk builder image.

## 5. Harness

`scripts/test-winpechk.py` (stdlib: `zipfile`/`hashlib`/`pathlib`):
bounded-search record; live-zip member-token asserts incl. NEGATIVE
absent-token asserts (absent branch: negative asserts over the
recorded search); builder static asserts (REQUIRED contents,
BOOTAA64 synthesis direction, no reverse synthesis, no media
winload requirement); seed = tiny tmp zip mirroring live tokens
passes, same zip minus `sources/boot.wim` FAILS inventory
(`SEED-DETECTED`). Results: full rc 0, 28 PASS / 0 FAIL; seed-only
rc 0, 9 PASS; scratch `tmp/phase-winpechk/` removed, then full
harness re-run post-cleanup rc 0, 28 PASS (harness recreates and
self-cleans `tmp/phase-winpechk/test`); final scratch removal
recorded in `logs/phase-winpechk-cleanup.log` (absent at lane end).

Reproduce: `python3 scripts/test-winpechk.py`,
`python3 scripts/test-winpechk.py --seed-only`.
Logs: `logs/phase-winpechk-*.log`.
UNKNOWN carried over (not resolved host-side): BCD internal device
paths; whether Mu BDS auto-enumerates the `pe` `BOOTAA64.EFI`
fallback without a Boot#### entry; zh-CN default WIM language
impact on the PE shell.
