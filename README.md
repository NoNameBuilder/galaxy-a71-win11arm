# Galaxy A71 (SM-A715F) — Windows 11 ARM port scaffold

Host-side research scaffold. Project lanes made no device writes (no
flashing, bootloader/unlock steps, or adb/fastboot writes by this
project). One user device test of the FD9 boot image has since run —
see Device test status below.

## Device test status — FD10 passes memory init, hangs in DxeCore (read first)

FD9 hang cause proven: `a71pkg-memmap-fwregions` renamed the only
remaining Conventional heap descriptor `DXE Heap` → `DXE Heap Upper`,
and SEC memory init looks the heap up by exact name `DXE Heap`, so the
lookup failed and FD9 hung after the DXE Heap line (first device test
2026, user, SM-A715F, `heimdall flash --BOOT out/Mu-a71-boot9.img`).
**Do not flash `Mu-a71-boot9.img` expecting a boot.**
FD10 fix (rename that segment back to exact `DXE Heap`) was flashed
with heimdall `--BOOT out/Mu-a71-boot10.img` (1533952 B, sha256
`ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032`,
BOOT rc=0; FD inside `out/SILICIUM_UEFI-windows10.fd`, sha256
`11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd`).
Device result: the phone passes memory init and the DXE Heap line,
then hangs at a DxeCore ASSERT Length. `Gcd.c:2518` is the suspect
line; the GCD cause is under investigation, not proven beyond the
assert text. **Do not flash `Mu-a71-boot10.img` expecting a boot until a GCD fix lands.**
No Windows boot was reached and no UEFI UI appeared on either test.
The FD8 release asset has **not** been device-tested (host-verified only).
Recovery if hung after flashing (unchanged): force-reboot, then Samsung
Download Mode + stock boot reflash (exact-variant stock firmware) — see
`TEST-GUIDE.md` troubleshooting.

## Release v0.1.0-alpha — status (honest)

- **No Windows boot proof on SM7150-A71 yet.** FD9 `boot9.img` was
  device-tested once (2026, hangs at DXE Heap — see above) and reached
  no UEFI UI or Windows; nothing in repo or Release assets has
  successfully booted on a real Galaxy A71.
- Proven host-side: Mu-Silicium FD8 build PASS (`FD8-REPORT.md`,
  sha256 in Release `SHA256SUMS.txt`), perfected/merged ACPI validator
  exit 0 (`scripts/check-acpi.py`, `ACPI-CHECK.md`), `boot.img`
  packed + header verified (`BOOTIMG-AUDIT.md`), GPT/ESP image builder
  rehearsal without ISO (`IMAGE-REHEARSAL-AUDIT.md`, not bootable).
- Not proven / missing: no successful device boot yet (FD9 test hung —
  see above); Windows install still needs
  user-supplied Win11 ARM ISO/WinPE ESP (`bootmgfw.efi` + BCD absent);
  UFS driver port incomplete; touch/charger drivers absent; GPU/camera/
  audio/sensors expected absent even on best sisters.
- Release assets: `Mu-a71-boot.img` (sha256 `f2cd324ddc4b9f31d82a714c1dbb8d537ef8d952a1d4a81a4e3757bf076ef5aa`, host-verified, **NOT device-tested**),
  `SILICIUM_UEFI-windows8.fd`, `SHA256SUMS.txt`. Verify hashes before use.

## Safety — read before touching a device

- **`fastboot boot` only. Do NOT flash** (`fastboot flash`, `dd`, EDL/firehose
  writes) any asset from this repo. A wrong/early flash can brick the phone.
- Already-unlocked bootloader required. This project provides no unlock
  or exploit steps.
- Wrong-variant risk: Galaxy A71 5G phones (SM-A716*, Exynos 980/SD765G)
  are excluded entirely — wrong DTB/variant can hard-brick. Confirm exact
  target SM-A715F (codename `a71`) before any `fastboot boot` test.
- Host-only lane produced these artifacts; device test is user's own risk,
  at their own unfolded bench, with stock firmware + recovery path ready.

## Quickstart (host build)

Requirements: `iasl` (ACPI compiler), `wimlib` (`wimlib-imagex`),
`xorriso`, `mkfs.fat`/`mtools` (mkfs), plus EDK2/Mu-Silicium tree,
clang (`CLANGPDB`), stock A71 `xbl` for UFSDxe extraction — see
`config/a71.env.example`. Copy it to `config/a71.env` (gitignored,
dev-machine paths) and fill paths. Nothing is downloaded by scripts.

```bash
cp config/a71.env.example config/a71.env   # edit paths: MU_SILICIUM_SRC, MU_EDK2_DIR, A71_CLANG_BIN, A71_STOCK_XBL, WIN11ARM_ISO
bash scripts/fd-build-windows8.sh          # -> out/SILICIUM_UEFI-windows8.fd (FD8)
python3 scripts/pack-bootimg.py            # FD8 -> out/Mu-a71-boot.img (header v1)
python3 scripts/stage-drivers.py --verify  # stage + verify Moorea WOA drivers (see DRIVERS-AUDIT.md)
python3 scripts/check-acpi.py acpi/merged5/a71-merged5.dsl  # ACPI validator, exit 0 = PASS
(cd out && sha256sum -c ../SHA256SUMS.txt) # verify Release assets against SHA256SUMS.txt
```

`vendor/` is intentionally empty in git (user-supplied driver clones
stay local; `DRIVERS_DIR=vendor/drivers` in `config/a71.env.example`).
Clone Moorea/Mu-Silicium trees yourself per `RESEARCH.md` /
`MOOREA-AUDIT.md` / `acpi/MU-SISTER-AUDIT.md` and point `config/a71.env`
at them. `logs/*.log` bulk build logs stay local; only small
`logs/*.txt` evidence is tracked.

Verify a published release (repo + assets vs local files):

```bash
python3 scripts/test-github-release.py           # PASS/FAIL exit code
python3 scripts/test-github-release.py --seed    # corrupt expected sha -> FAIL expected
```

Next steps / blockers: see `FD8-REPORT.md`, `IMAGE-PRODUCTION-AUDIT.md`,
`DRIVERS-AUDIT.md`, `RELEASE-AUDIT.md`.

## Verdict

**Not feasible as a drop-in today. Feasible as new port work, ranked
below Linux mainline + SM7125 sister work.**

- No demonstrated Windows boot exists for the exact SM7150-A71 variant.
  Mu-Silicium's own SM7150 sister (phoenix, Poco X2) is marked
  "Windows Boot ❌"; Renegade Project lists SM7150 Windows support
  mostly N/W/U (see RESEARCH.md).
- hakios `a71Pkg` is a Darwin/XNU Mu-Silicium platform, not a Windows
  one: ACPI tables are commented out ("a71 ACPI tables are not
  extracted yet"), and its extra DXEs are an XNU loader stack.
  Windows needs ACPI, so a new DSDT must be written.
- The missing WOA driver problem is smaller than feared: Project
  Aloha's `windows_silicon_qcom_moorea` (SM7150 QRD/IDP BSP, 109 INFs)
  plausibly covers most SoC controllers. Work = new ACPI DSDT with an
  A71 `SUBSYS`, INF `SUBSYS` additions, and Samsung-specific peripheral
  drivers (touch, fingerprint, fuel gauge/charger, panel) written or
  adapted. Even the best sisters ship Windows without GPU accel,
  camera, audio or sensors — expect that ceiling.

## Exact target

Samsung Galaxy A71, model SM-A715F (DS and regional variants of the
same board; codenames `a71` / `a71nsxx`), Snapdragon 730
SM7150-AA (some regional units SD730G), not the A71 5G phones
(SM-A716*, Exynos 980 / SD765G) — those are excluded entirely.

## Boot model

Retail-unlock path, already-unlocked bootloader only. This project
provides no unlock or exploit steps. Gate: a demonstrated UEFI boot
path for the exact variant must exist before flashing anything —
currently unproven for Windows (hakios proves a Darwin kernel boots
via its own loader stack, which is a different claim).

## Phase 2 status (host-side only, nothing flashed)

- **FD build: PASS.** `scripts/fd-build.sh` replicates hakios
  `fdbuild.sh` intent against a copied Mu-Silicium tree: stock-DXE
  extraction from the user's own A71 xbl (42 drivers, UFSDxe sha256
  `064d4a6b…` matches the known-good phone build), BootShim, then
  EDK2 `build -p Platforms/Samsung/a71Pkg/a71.dsc` → `- Done -` in
  74 s, `SILICIUM_UEFI.fd` 3,145,728 bytes
  (sha256 `f4fbe704…`, log `logs/phase2-fdbuild.log`). Caveat: the
  FD is built from hakios `a71Pkg` as-is — its ACPI component is
  still commented out ("a71 ACPI tables are not extracted yet") and
  the Darwin loader DXEs are still in. Wiring the new DSDT into the
  FD is the next step, not done here.
- **DSDT: compiles.** `acpi/a71.dsl` (PSUB `SEC07150`, boot-critical
  devices only) → `iasl` 0 errors, 2831-byte AML. Every resource
  traced in `acpi/AUDIT.md`. Touch child and charger deliberately
  absent (documented hardware population conflicts).
- **INF patch: PASS.** `patches/moorea-a71-subsys.patch` +
  `scripts/patch-moorea-infs.py` add `SUBSYS_SEC07150` lines to the
  Moorea BSP BT/WLAN/Graphics INFs; USB/UART/I2C/GPIO INFs bind by
  plain HID and need no edit; storage has no BSP INF (in-box
  drivers). Audit before: FAIL, after: PASS
  (`logs/phase2-audit-infs*.log`).
- **Remaining blockers:** DSDT not yet wired into the FD (AcpiTables
  component + Moorea common tables); no Windows boot demonstrated
  on SM7150-A71 anywhere; WLAN/BT ACPI subsystem nodes, PEP0/PMIC
  method bodies, touch population and charger stack are phase-3
  work; GPT image still needs the user's Win11 ARM ISO + drivers.

## Phase 3 status (host-side only, nothing flashed)

- **BL package proven usable stock source: MATCH.** User-supplied
  `BL_A715FXXSBDXB1...tar.md5.zip` → Samsung `.tar.md5` trailer md5
  `a8415df5…` MATCH; 21 `.lz4` partitions inventoried
  (`logs/phase3-bl-inventory.log`). Decompressed `xbl.elf` (4,194,304 B,
  sha256 `abd42e71…`) is byte-identical to the phase-2 xbl; extracted
  UFSDxe sha256 `064d4a6b…` MATCH known-good. `make fd-build-windows`
  still uses the phase-2 `A71_STOCK_XBL` path in `config/a71.env`
  (identical bytes).
- **Windows FD build: PASS.** `make fd-build-windows`
  (`scripts/fd-build-windows.sh`: fresh copy → apply
  `patches/a71pkg-windows-acpi.patch` → build `acpi/DSDT.aml` into tree →
  `scripts/fd-build.sh` flow) → `- Done -`, artifact
  `out/SILICIUM_UEFI-windows.fd`, 3,145,728 bytes, sha256
  `55e9b2b4601cd430961cef0f73c8f49e1bb77a1f0d37f32d8c45540a1ea2e99a`
  (log `logs/phase3-fdbuild-windows.log`). Old `make fd-build` still
  works (env-sourced; plain regression PASS, log
  `logs/phase3-fdbuild-plain-regression.log`).
- **ACPI actually in FD: YES (evidence).** FFS GUID
  `7E374E25-8E01-4FEE-87F2-390C23C606CD` (AcpiTables) in FVMAIN holds 11
  sections: DSDT (byte-identical to `acpi/DSDT.aml`, contains
  `SEC07150`), Common SSDT, Moorea APIC/CSRT/DBG2/FACP/FACS/GTDT/IORT/
  MCFG/PPTT; payload sizes = source AML sizes. Raw FD `strings` shows
  nothing because FVMAIN is LZMA-compressed in the FD
  (`logs/phase3-fd-verify.log`). Moorea tables vs A71 map: no
  FD/DRAM conflict (FACP addresses 0, filled by AcpiPlatformDxe); IORT
  extra SMMU `0x05040000` node recorded as conflict, reused as-is.
- **Darwin DXEs removed/kept** (`logs/phase3-darwin-dxes.log`):
  removed from build lists — HakiShim (dsc+fdf), DeviceBootManagerLib
  override, SecLogSerialPortLib override (sister defaults apply).
  Kept — A71KeysDxe (generic UEFI key input). DecompressDxe was never
  in the build lists. Survivors in FD: one `HakiShim` comment in
  `uefipil.cfg`, host-path `UniXNU` debug strings, A71Keys names.
- **Still NOT proven / blockers:** no Windows boot demonstrated on
  SM7150-A71 anywhere (host FD only, never flashed/tested); PEP0/PMIC
  method bodies stub-only; WLAN/BT ACPI subsystem nodes absent (INF
  SUBSYS lines ahead of tables); touch population and charger stack
  open; GPT image still needs the user's Win11 ARM ISO + drivers.
  Do not flash these outputs.

## Layout

- `INVENTORY.md` — per-component hardware inventory with evidence levels.
- `RESEARCH.md` — sources, exact commits, sister sweep, risks, falsifiers
  (Phase 2 appended).
- `config/a71.env.example` — copy to `config/a71.env`, set paths
  (ISO, stock xbl, EDK2 feed, clang, Moorea tree).
- `Makefile` / `build.sh` — host-side GPT image assembly from a
  user-supplied Windows 11 ARM ISO (`WIN11ARM_ISO` env var). Fails
  cleanly when ISO or drivers are absent; never downloads them.
  Makefile targets: `validate`, `build-check`, `fd-build`, `acpi`,
  `inf-patch`, `inf-audit`, `image`.
- `acpi/a71.dsl` + `acpi/AUDIT.md` — minimal A71 DSDT and its
  per-resource source audit.
- `patches/moorea-a71-subsys.patch` — SEC07150 lines for Moorea INFs.
- `patches/a71pkg-windows-acpi.patch` + `scripts/fd-build-windows.sh` —
  reproducible Windows-variant a71Pkg changes (ACPI on, Darwin loader
  DXEs off); `make fd-build-windows` → `out/SILICIUM_UEFI-windows.fd`.
- `scripts/make-gpt.py` — GPT disk image: 512 MiB ESP + Windows partition.
- `scripts/validate.py` — host validation (config, partition sizes, GPT CRCs, hashes).
- `scripts/fd-build.sh`, `scripts/extract-stock-drivers.py` — FD build.
- `scripts/patch-moorea-infs.py`, `scripts/audit-infs.py` — INF patch/audit.
- `logs/` — clone/commit/build-check outputs from this research pass.
- `vendor/` — user-supplied drivers go here (none fetched by this project).

## Host-side quick check

```bash
cp config/a71.env.example config/a71.env   # set WIN11ARM_ISO, DRIVERS_DIR
make validate                              # config + GPT self-check, no ISO needed
make image                                 # needs WIN11ARM_ISO + drivers; fails cleanly otherwise
```

No output here has successfully run on hardware (the one FD9 device
test hangs at DXE Heap — see Device test status above). Do not flash
`Mu-a71-boot9.img` until the hang is fixed; do not flash any other
output.
Phase 3 (above) host-built the Windows-variant FD with ACPI wired in
and Darwin loader DXEs removed from the build lists. Still ahead:
prove a UEFI→Windows boot on the exact variant (unproven anywhere),
then PEP0/PMIC bodies, WLAN/BT ACPI nodes, touch/charger drivers,
and GPT image assembly from the user's ISO.
