# WINIMG audit — Windows/WinPE image builder readiness post-FD10 (host-only)

Lane WINIMG. No device ops, no downloads, no git ops. Existing harness
`scripts/test-winpe-image.py` re-run read-only (rc 0, 42 PASS;
`logs/phase-winimg-winpe-harness.log`, seed rc 0
`logs/phase-winimg-winpe-seed.log`). New harness
`scripts/test-winimg.py` (stdlib + builder's mtools/mkfs.fat): rc 0,
68 PASS / 0 FAIL (`logs/phase-winimg-harness.log`), `--seed-only` rc 0
(`logs/phase-winimg-seed.log`), manual rename-pe seed rc 1
(`logs/phase-winimg-seed-manual.log`). Scratch `tmp/phase-winimg/`
(plus existing winpe harness scratch `tmp/phase-winpe/`) removed at
lane end; harness recreates `tmp/phase-winimg/test/` on demand.

Verdict: WinPE builder ready for fixture/proof builds; production
builder code present but real run blocked by missing ISO, missing
wim-stage/stager scripts, `ntfs-3g` absent, and FD10 device gate.

## 1. Builder inventory (`logs/phase-winimg-inventory.log`, `logs/phase-winimg-gates.log`)

Host tools present: `mkfs.fat`, mtools 4.0.50, `wimlib-imagex` 1.14.5,
`xorriso` 1.5.8, `7z`, `mkfs.ntfs`. Absent: `ntfs-3g`/`mount.ntfs-3g`
(WinPE builder: logged, never gated; production `--apply-wim`: hard gate).

| Script | Exists | sha256 (this lane unless noted) | Size | Inputs required | Outputs |
|---|---|---|---|---|---|
| `scripts/make-winpe-image.py` | yes | `6752a86d…cc2c7` (matches WINPE-AUDIT) | 13,528 B | `--pe-dir` (required, tree with `EFI/Microsoft/Boot/bootmgfw.efi`, `…/BCD`, `sources/boot.wim` case-insensitive); optional `--fd` file, `--size-mib` (def 64), `--esp-mib` (def half, min 16), `--out` (def `out/a71-winpe.img`), `--work-dir` | GPT image: ESP (32 MiB at 64 total) + `pe` partitions, identical tree verbatim both, synthesized `EFI/BOOT/BOOTAA64.EFI` from bootmgfw if absent, optional FD at ESP `/EFI/BOOT/SILICIUM_UEFI.fd`, `A71WINPE.txt` |
| `scripts/make-production-image.py` | yes | `22b41a03…ca5ab` (matches IMAGE-E2E/PREINJ audits) | 29,210 B | `--iso` or env `WIN11ARM_ISO` (required, fail-clean rc 1 naming it — re-verified this lane); `--fd`/env `FD_PATH` else windows4→windows3 default; drivers via `--drivers-dir`/`DRIVERS_DIR`+manifest else `scripts/stage-drivers.py`; `--wim-index` (def 1), `--wim-stage-dir`, `--apply-wim`; env `IMAGE_SIZE_MIB` (def 32768), `ESP_SIZE_MIB` (def 512) | GPT image: ESP (ISO `EFI/Microsoft`+`EFI/BOOT` verbatim, FD, `/A71DRV` drivers+manifest+README) + Windows NTFS partition (empty default; `WIM-STATUS NOT-APPLIED`/`STAGED-DIR`/`APPLIED`) |
| `scripts/test-winpe-image.py` | yes | `e37300d6…a560` | 13,511 B | fixture tree it builds itself in `tmp/phase-winpe/test`; `out/SILICIUM_UEFI-windows8.fd` | harness verdict only (no kept image) |
| `scripts/test-winimg.py` | yes (new) | `f2f5cab6…9c17` | 13,097 B | own fixture in `tmp/phase-winimg/test`; `out/SILICIUM_UEFI-windows8.fd` if present (else runs without `--fd`, NOTE) | verdict only |
| `build.sh` | yes | `4c92c6b5…e2d2` | 1,975 B | `config/a71.env` with `WIN11ARM_ISO`, `DRIVERS_DIR` | skeleton only; calls now-missing `scripts/make-gpt.py` + `scripts/validate.py` → broken until restored |
| `scripts/wim-stage.py` | **MISSING** | audit-recorded `1d4825c7…3042`, 8,267 B (IMAGE-PREINJ); current: absent | — | was: `--wim`/`--index` apply/inject/update | was: plain-dir apply + DriverStore inject + WIM update. Production `--wim-stage-dir` gates on it (`FAIL-WIM-STAGE`, clean) |
| `scripts/stage-drivers.py` | **MISSING** | audit-recorded `5eddbd19…5668`, 26,719 B (IMAGE-E2E) | — | was: Moorea clone/patch staging | was: staged tree + `out/driver-manifest.json`. Production default driver path needs it; `--drivers-dir`+manifest bypasses it |
| `scripts/make-gpt.py` | **MISSING** | — | — | — | Both surviving builders fall back to duplicated minimal GPT writer (proven: winpe harness + test-winimg pass without it) |
| `scripts/test-production-image.py`, `test-production-e2e.py`, `test-preinjected-wim.py`, `test-wim-stage.py`, `make-image-rehearsal.py`, `test-image-rehearsal.py`, `validate.py`, `config/a71.env.example` | **MISSING** | — (audits claim PASS historically) | — | — | Cannot re-run this lane; claims rest on audit logs, not re-verified |
| `out/SILICIUM_UEFI-windows8.fd` | yes | `eb07c963…98e4` | 3,145,728 B | — | WinPE `--fd` input; TEST-GUIDE Step 2 command uses this FD |
| `out/SILICIUM_UEFI-windows10.fd` | yes | `11e99730…1dd` | 3,145,728 B | — | FD10 build; device-gated (below); production builder does **not** default to it — pass `--fd` explicitly |
| `out/a71-winpe.img` | yes (kept fixture image) | `ba313521…363b` (matches WINPE-AUDIT) | 67,108,864 B | — | fixture proof only, NOT flashed, NOT real WinPE |

Fixture builder run (own fake tree, `logs/phase-winimg-fixture.log`):
builder rc 0, image 67,108,864 B sha `16ddfafa…20df3` (this run),
ESP LBA 34–65569, pe LBA 65570–131037 — matches WINPE-AUDIT `pe`
layout spec exactly (ESP type `C12A7328…93B` name `ESP`; pe type
`EBD0A0A2…44A7` name `pe`, tree at partition root, `efi/`+`sources/`+
`boot/`). ESP+pe each: `EFI/Microsoft/Boot/{bootmgfw.efi,BCD,boot.sdi,
winload.efi}`, `sources/boot.wim`, `boot/boot.sdi`, synthesized
`EFI/BOOT/BOOTAA64.EFI` (=bootmgfw hash), ESP-only `SILICIUM_UEFI.fd`
+ `A71WINPE.txt`. Diff vs spec: none on layout; 64 MiB total fits
fixture only — real tree needs `--size-mib` recomputed (WINPE-AUDIT).

## 2. Gaps to real run

- **Win11 ARM64 ISO: ABSENT.** `WIN11ARM_ISO` unset,
  `config/a71.env` (202 B) has no ISO line, no `*win11*arm64*.iso`
  under project/Downloads (only `archlinux-x86_64.iso`,
  `Misc/tools.iso`). Production builder re-verified rc 1
  `FAIL WIN11ARM_ISO unset …`, no image (`logs/phase-winimg-gates.log`).
- **Driverless WinPE zip: locally present but layout-mismatched.**
  `/home/signalss/Downloads/winpe_desktop_NODRIVERS.zip` (lane-observed,
  611,718,614 B, sha256 `d60f2f01…8c7c7`; **no hash is recorded in any
  audit — provenance vs Drive folder below is UNKNOWN, do not treat
  as the audit's zip**). Central-directory listing (53 files):
  `efi/boot/bootaa64.efi` 1,538,888 B present, `efi/microsoft/boot/bcd`
  16,384 B present, `boot/boot.sdi` present, `sources/boot.wim`
  593,484,575 B present — but **`efi/microsoft/boot/bootmgfw.efi`
  ABSENT and `winload.efi` ABSENT**. Builder REQUIRED check fails rc 1
  on this tree as-is. Fix before build: inject real `bootmgfw.efi`
  (from Win11 ISO `EFI/Microsoft/Boot/`) into extracted tree (and
  confirm `winload.efi`/BCD device paths). `boot.wim` index/size
  uninspected this lane (593 MB extraction skipped, host-only read).
- **wim-stage driver injection (106 pkgs): NOT re-runnable.**
  IMAGE-E2E-AUDIT proves historically: 106 packages, 734 files injected
  into fixture WIM, ESP 766 driver files. This lane: `wim-stage.py`,
  `test-wim-stage.py`, `test-production-image.py`, `test-production-e2e.py`,
  `test-preinjected-wim.py`, `stage-drivers.py` all absent — static
  token check only in production builder (`--wim-index`,
  `--wim-stage-dir`, `/SOURCES/INSTALL.WIM` present). Skipped slow/full
  harnesses: files missing + they rebuild 512 MiB ESP/766-file staging.
  Restore scripts (or re-derive wim-stage from audits) before real run.
- **`ntfs-3g` absent** → production `--apply-wim` (NTFS-partition finish)
  cannot run; `--wim-stage-dir` route (updated-WIM media) is the only
  finish, and it needs the missing `wim-stage.py`.
- **Driver list sanity (INVENTORY + ESPFW-CHECKLIST + DRIVERS-AUDIT):**
  inject list = staged Moorea tree, 109 INFs / 106 INF-dirs / 766 files,
  10 patched INFs (SEC07150). ESPFW: 23 PIL firmware files (+ADSP/CDSP
  `.so` sets) deploy to `%13%`=`System32\drivers` via INF CopyFiles
  inside the WIM/PE image — **not** to ESP FAT (no loader traced there);
  DriverStore drop-in via wim-stage copy ≠ DISM enrollment (no INF
  validation/signature/PnP decision). Known no-INF gaps: UFS `QCOM24A5`,
  SDC2 `QCOM2466` (expected inbox, unproven), SMMU `QCOM1409` REV-only,
  touch (conflict populations, no Windows driver), WLAN/BT SUBSYS patched
  to `SEC07150` but bind on A71 unproven.
- **FD default trap:** production default windows4→windows3, WinPE
  harness/TEST-GUIDE use windows8, latest is windows10 — always pass
  `--fd out/SILICIUM_UEFI-windowsN.fd` explicitly, name stays
  `SILICIUM_UEFI.fd` on ESP.

## 3. Exact user download spec (no downloads done this lane)

Hashes below: **UNKNOWN if not recorded in audits — none invented.**

| Item | Filename / source | Size | Hash | Place at |
|---|---|---|---|---|
| Driverless WinPE zip | From Project-Silicium Guides `General/OS/Windows-PE/README.md` L36: Google Drive folder `1-k4LwTuVw48e3Es_CIKPNf68CA9HXYRb` (https://drive.google.com/drive/folders/1-k4LwTuVw48e3Es_CIKPNf68CA9HXYRb). Exact zip filename inside folder: UNKNOWN. Local candidate present: `~/Downloads/winpe_desktop_NODRIVERS.zip` (see §2 mismatch) | local candidate 611,718,614 B | audit-recorded: UNKNOWN; lane-observed local: `d60f2f012fea787224e347b4c8c2e9f4ba32aca7e23e68e2ef4cc0fbc468c7c7` | keep zip in `~/Downloads/`; extract to `~/Downloads/winpe/` (outside repo); build with `--pe-dir /home/<you>/Downloads/winpe` after adding missing `efi/microsoft/boot/bootmgfw.efi` |
| Windows 11 ARM64 ISO (user-supplied, official Microsoft media) | Pattern only: audits use placeholder `Win11_ARM64.iso` (`/path/to/Win11_ARM64.iso`); canonical Microsoft filename: UNKNOWN in audits. Must contain `EFI/Microsoft/Boot/bootmgfw.efi` + `sources/install.wim` (`.esd`/`.swm` layouts fail clean — convert first via `wimlib-imagex export`) | approx: multi-GiB class (builder default image 32,768 MiB is the only size evidence; exact ISO size UNKNOWN/unrecorded) | UNKNOWN — record `sha256sum` on arrival, do not trust any listed here | `~/Downloads/` e.g. `~/Downloads/Win11_ARM64.iso`; set `WIN11ARM_ISO=/home/<you>/Downloads/Win11_ARM64.iso` or pass `--iso`; pick edition index via `wimlib-imagex info` → `--wim-index N` |
| UFS storage driver | No download spec exists: source port `patches/uke-ufs-sm7150-port.patch` unproven (TEST-GUIDE Step 3) | — | — | blocks full-Windows step, not WinPE step |

## 4. Post-FD10 gated checklist (TEST-GUIDE Step 2 order)

Device now: FD10 passes memory init then hangs at DxeCore ASSERT
Length (Gcd.c:2518 suspect, TEST-GUIDE troubleshooting) — no Windows
loader has booted. Image claims stay gated until UEFI boots Windows:

1. Fix GCD/DxeCore assert → new FD build (pass `--fd` explicitly).
2. UEFI temp-boot proves console/BDS on SM-A715F (`fastboot boot`, Step 1).
3. WinPE boot test (Step 2): build real tree (§3 fix), push tree
   contents to `pe` partition root, boot `\EFI\BOOT\BOOTAA64.EFI` /
   ESP `bootmgfw.efi`; fix BCD offline if device path wrong.
4. Full Windows deploy (Step 3) only after: real ISO + restored
   `wim-stage.py`/`stage-drivers.py` + proven UFS driver. Never
   `fastboot flash` whole-disk builder images; Step 2 erases userdata.

Reproduce: `python3 scripts/test-winimg.py` (full),
`python3 scripts/test-winimg.py --seed-only`,
`python3 scripts/test-winpe-image.py`. Logs:
`logs/phase-winimg-*.log`.
