# Production Windows image builder audit — Galaxy A71 (host-only, NOT flashed)

Lane AY. `scripts/make-production-image.py` wires the rehearsal-proven
GPT/ESP mechanics to a real user ISO: ESP gets the ISO's real
`EFI/Microsoft` tree, the FD, and the full staged driver tree; the Windows
partition gets an empty NTFS volume. WIM apply is gated, never faked.
**No real ISO exists on this host, so nothing here is boot-proven.** No
device touched; all test images were built in `tmp/phase-prodimg/` and
removed at lane end.

Deliverables: `scripts/make-production-image.py`,
`scripts/test-production-image.py`, this audit, logs
`logs/phase-prodimg-*.log`. Existing `make-gpt.py`, `build.sh`,
`make-image-rehearsal.py`, `stage-drivers.py` were not edited.

## Tool reality (probed first, `logs/phase-prodimg-tools.log`)

| Tool | Version | Path | Notes |
|---|---|---|---|
| `xorriso` | 1.5.8.pl02 (libisoburn 1.5.8.2-1.1) | `/usr/bin/xorriso` | Primary ISO extractor (`-osirrox`) |
| `7z` | 26.06 (x64) (7zip 26.06-1.1) | `/usr/bin/7z` | Fallback extractor; `7zz` binary absent |
| `wimlib-imagex` / `wimapply` / `wiminfo` | 1.14.5 (wimlib 1.14.5-4.1) | `/usr/bin/wimlib-imagex` | Present — but see ntfs-3g below |
| `mkfs.ntfs` → `mkntfs` | v2026.9.28 (ntfsprogs 2026.9.28-1.1) | `/usr/bin/mkfs.ntfs` | Present; libntfs-3g also installed |
| `ntfs-3g` / `mount.ntfs-3g` | **MISSING** | — | FUSE driver package not installed (`pacman -Q ntfs-3g` fails; `ntfscp` exists, `ntfsmkdir` does not) |
| `mcopy`/`mmd`/`mdir` | mtools 4.0.50 | `/usr/bin/{mcopy,mmd,mdir}` | ESP population |
| `mkfs.fat` | dosfstools 4.2 (no `--version` flag) | `/usr/bin/mkfs.fat` | ESP format |
| Python | 3.14.10 | `/usr/bin/python3` | Stdlib only in both new scripts |

Consequence: default mode (ESP + empty NTFS) runs fully on this host.
`--apply-wim` cannot: wimlib can only apply to a mounted NTFS directory,
and there is no NTFS mount tool here. The builder fails clean at that gate
after the ESP is built, naming `ntfs-3g (mount.ntfs-3g)` exactly.

## Expected ISO layout — UNVERIFIED without a real ISO

From `build.sh` / rehearsal intent only; no Windows ARM64 ISO was present
or inspected in this lane. Case of on-disc names in a real UDF/ISO9660
hybrid ISO may differ (builder searches case-insensitively in its listing,
then extracts the actual-case prefix path):

| ISO path | Builder use | Status |
|---|---|---|
| `EFI/Microsoft/Boot/bootmgfw.efi` | Required; copied to ESP `/EFI/Microsoft/Boot/` | Expected, unverified |
| `EFI/Microsoft/Boot/BCD` (+ other `Boot/*`, e.g. `memtest.efi`, language files) | Whole `EFI/Microsoft` tree copied verbatim to ESP | Expected, unverified |
| `EFI/BOOT/*` (e.g. `BOOTAA64.EFI`) | Copied to ESP `/EFI/BOOT/` if present (FD keeps its own name) | Expected, unverified |
| `sources/install.wim` | Presence + size recorded from listing; extracted/applied only with `--apply-wim` | Expected, unverified |
| `sources/install.esd` / `install.swm` | Detected and named, then clean FAIL (unsupported) | Possible on modern ISOs — blocker if so |

## Builder steps + flags

`python3 scripts/make-production-image.py [--iso P] [--out P] [--fd P]
[--drivers-dir D] [--manifest P] [--work-dir D] [--apply-wim]
[--wim-index N] [--allow-raw-windows]`; env `WIN11ARM_ISO` (required —
fail-clean naming it), `IMAGE_SIZE_MIB` (default 32768), `ESP_SIZE_MIB`
(default 512), `IMAGE_PATH`, `DRIVERS_DIR`.

1. Tool probe logged; base tools (mkfs.fat/mcopy/mmd/mdir) missing → fail
   before any output. Extractor = xorriso if present else 7z else fail.
2. ISO listed without extraction (`xorriso -find … -exec lsdl`, or
   `7z l -slt`): requires a `…/EFI/Microsoft/…/BOOTMGFW.EFI` entry and
   `sources/install.wim` (size logged as `WIM-PRESENCE`). Missing either →
   clean FAIL, no image.
3. `EFI/Microsoft` (and `EFI/BOOT` if listed) extracted; every extracted
   file logged as `ISO-FILE <path> size=… sha256=…`.
4. Drivers: `--drivers-dir`/`DRIVERS_DIR` tree used as-is (manifest from
   `--manifest`, else `<dir>/driver-manifest.json`, else
   `out/driver-manifest.json`); otherwise `scripts/stage-drivers.py` is run
   **as-is** into `<work-dir>/drivers-staging` with its manifest written to
   `<work-dir>/driver-manifest.json` (never `out/`, so a concurrent AR-lane
   regeneration cannot tear the build; stage-script + FD sha256 snapshotted
   at start, re-checked at end).
5. ESP: standalone FAT32 (`mkfs.fat -F 32 -S 512 -i A71E5001 -n A71ESP`),
   populated with `mcopy`: ISO `EFI/Microsoft` tree, ISO `EFI/BOOT` tree if
   any, FD → `/EFI/BOOT/SILICIUM_UEFI.fd`, every staged driver-tree file →
   `/A71DRV/<relpath>` (not just the manifest), manifest →
   `/A71DRV/driver-manifest.json`.
6. Windows partition file: `mkfs.ntfs -F -f -L Windows -s 512 -p <first-LBA>`.
   If `mkfs.ntfs` is missing: raw zero partition + `WARNING WINDOWS-RAW-ZERO`
   **only** with `--allow-raw-windows`, else clean FAIL after ESP built.
7. WIM gate: default stops cleanly — `WIM-STATUS NOT-APPLIED` + `NEXT-STEP`
   naming the exact `--apply-wim` requirement. With `--apply-wim`: requires
   `wimlib-imagex` + `mkfs.ntfs` + `ntfs-3g`/`mount.ntfs-3g`; any missing →
   `FAIL-WIM-GATE` naming the tool(s), ESP retained in work dir, no image.
   If all present: extract `install.wim`, format NTFS, `ntfs-3g`-mount the
   partition file, `wimlib-imagex apply <wim> <index> <mnt>`, unmount;
   `WIM-STATUS APPLIED` printed only after that exits 0. **This success
   path has never run** (no ntfs-3g here; harness wim is dummy bytes).
8. GPT assembly reusing `make-gpt.py` read-only via importlib (production
   shape: `uuid4` GUIDs, 32×128 B entries; duplicated fallback only if the
   import fails). `total = IMAGE_SIZE_MIB×2048` sectors; ESP LBA 34…,
   Windows partition = remainder to `total-35`. ESP generated `README.txt`
   (status + snapshot hashes) added before assembly. Whole-image sha256
   logged only ≤2 GiB (skipped for the 32 GiB production size).

Production command example:

```sh
export WIN11ARM_ISO=/path/to/Win11_ARM64.iso
python3 scripts/make-production-image.py            # ESP+NTFS skeleton, WIM NOT-APPLIED
# on a host with the ntfs-3g FUSE driver installed (binary ntfs-3g present):
python3 scripts/make-production-image.py --apply-wim --wim-index 1 --fd out/SILICIUM_UEFI-windows4.fd
python3 scripts/test-production-image.py           # fake-ISO harness, ALL PASS
```

## Harness result (`logs/phase-prodimg-harness.log`, exit 0, 41 PASS)

`test-production-image.py` builds fake ISOs with xorriso (dummy
`bootmgfw.efi`/`BCD`/`memtest.efi`, dummy 19 B `sources/install.wim` — not a
valid WIM) and runs the builder at `IMAGE_SIZE_MIB=768` (env) with a small
fake drivers dir. Verified: unset `WIN11ARM_ISO` fails naming the env with
no image; good run exits 0 logging `WIM-STATUS NOT-APPLIED` + `NEXT-STEP`
and never `WIM-STATUS APPLIED`; GPT CRCs/partitions parse; ESP extracted via
`mcopy` hashes equal fixtures — bootmgfw.efi `181535a1…`, BCD `b4c0c383…`,
FD `e5c80aaf…` (real `out/SILICIUM_UEFI-windows3.fd`), fake manifest
`a6bd9d03…`; Windows slice carries NTFS signature at offset 3 (`-p` fix
included). `--apply-wim` run: exit 1, `FAIL-WIM-GATE … ntfs-3g
(mount.ntfs-3g)`, ESP retained, no image, no applied claim. Seed ISO without
`EFI/Microsoft`: exit 1 naming `bootmgfw.efi`, no image left.

Extra manual proofs (builder only, fake ISO, images in tmp only):

- **Default staging path** (`logs/phase-prodimg-staged-run.log`): ran
  `stage-drivers.py` as-is into tmp (109 INFs, pil_ext APPLIED under the
  concurrently-updated script) and copied all 766 staged files to the ESP:
  311,899,174 B used, 221,614,080 B free of 512 MiB. This run caught and
  fixed a duplicate-`mmd ::/A71DRV` bug for root-level driver files.
- **7z fallback** (`logs/phase-prodimg-7z-fallback.log`): xorriso hidden via
  a shim `PATH`; `7z l -slt` listing + `7z x` extraction produced identical
  ISO-FILE hashes and a clean exit 0.

Input snapshots this lane: FD `out/SILICIUM_UEFI-windows3.fd` sha256
`e5c80aaf7186bd29440e7d79c229379ac14f3d14445070db3cac721475f9542b`
(unchanged); `out/driver-manifest.json` `53552d87…` (unchanged in `out/`;
builder staged-mode manifest in tmp was `99766d72…`, 92918 B);
`scripts/stage-drivers.py` changed during the lane from `e133f67f…` to
`5eddbd19…` (concurrent AR lane — the builder snapshots + logs this).

## Remaining production blockers

1. **No real ISO on host.** Layout table above is intent, not observation:
   actual UDF paths/case, `install.wim` vs `.esd`/`.swm`, split WIMs, and
   `EFI/BOOT/BOOTAA64.EFI` presence are all unverified. First real-ISO run
   must re-check the `ISO-FILE` log section.
2. **`ntfs-3g` FUSE driver missing here** → `--apply-wim` unproven and
   unrunnable on this host despite `wimlib-imagex` + `mkfs.ntfs` being
   present. Success path (mount partition file → `wimlib-imagex apply`)
   is coded but has never executed; needs a host with the `ntfs-3g` binary
   and a real WIM.
3. **Driver injection into applied Windows is not implemented** (by design,
   no DISM on Linux). Exact future step: after a real apply, mount the
   Windows partition writable (ntfs-3g) or update the WIM offline, and copy
   each staged driver package dir (INF+SYS+CAT) into
   `\Windows\System32\DriverStore\FileRepository\<inf-stem>_<arch>_<hash>\`
   — equivalently `wimlib-imagex update install.wim --command "add <pkg> …"`
   per package — then validate PnP staging on real Windows. The `/A71DRV`
   ESP copy is cargo for that step/first-boot, not injection itself.
4. **BCD device paths unverified.** The ISO ESP BCD is copied verbatim; it
   may reference the install media/`install.wim` boot entry rather than the
   Windows partition. Offline BCD correction (`bcdedit /store …`) or
   Setup-generated BCD may be required — untestable without real ISO+device.
5. FD default is `out/SILICIUM_UEFI-windows3.fd`; if FD4 supersedes it, pass
   `--fd` (ESP destination name stays `SILICIUM_UEFI.fd`).
6. ESP capacity: staged tree (312 MB used here) + real ISO `EFI/Microsoft`
   must fit `ESP_SIZE_MIB=512`; overflow fails at `mcopy` (honest FAIL, no
   partial image kept). FAT LFN collisions in a future larger tree would
   surface the same way.
7. `build.sh`/`validate.py` unchanged and not wired to this builder; this
   script is the production populator template rehearsal lacked.

Reproduce: `python3 scripts/test-production-image.py` → `ALL PASS`, exit 0.
Scratch `tmp/phase-prodimg/` (fixture ISOs, 768 MiB test images, staged
tree) removed at lane end; both scripts recreate it on demand.
