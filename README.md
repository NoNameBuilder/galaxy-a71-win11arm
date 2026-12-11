# Galaxy A71 (SM-A715F) — Windows 11 ARM port scaffold

Host-side research scaffold. Project lanes made no device writes (no
flashing, bootloader/unlock steps, or adb/fastboot writes by this
project). User device tests of the FD9 and FD10 boot images have since
run — see Device test status below.

**Git snapshot:** snapshot 00:53, 124 uncommitted lane files at lane
start; local HEAD `18a124567a8a9a280763d909247298d36da66da6` (snapshot
only per `PUSH62-AUDIT.md`; `PUSH63` may land mid-lane, no push-state
claim beyond that snapshot). Prior v8 snapshot: snapshot 00:31, 100
uncommitted lane files at lane start; HEAD
`cfb1c885ba6c5656ffa72f89949d4736fdfb9f8b` (snapshot only per
`PUSH57-AUDIT.md`; `PUSH58` may land mid-lane). Prior v7 snapshot: snapshot 00:21, 90
uncommitted lane files at lane start; HEAD
`99327f32d3b22ee8fb933e1d7406d0814140bbd0` (snapshot only per
`PUSH53-AUDIT.md`; `PUSH54` may land mid-lane). Prior v6 snapshot: snapshot 00:11, 69
uncommitted lane files at lane start; HEAD
`cfeacfc83f6a43bb1a49687581e8466df8a38c45` (snapshot only per
`PUSH50-AUDIT.md`; `PUSH51` may land mid-lane). Prior v5 snapshot:
snapshot 23:45, 43
uncommitted lane files at lane start; HEAD
`797086d3226352dc66c4d9ce2e0663a824d25669` (snapshot only per
`PUSH47-AUDIT.md`; `PUSH48` may land mid-lane). Prior v4 snapshot: snapshot 23:26, 34
uncommitted lane files at lane start; HEAD
`ca593b019faab9592979869b2de293ddab2fc382`, also the last known pushed
sha per `PUSH41-AUDIT.md` (no network check here).

## Device test status — FD10 passes memory init, hangs in DxeCore; FD11 packed, hang cause unknown (read first)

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
then hangs at a DxeCore ASSERT Length (paraphrase only — the exact
screen text was never captured). **Hang cause unknown:** `acpi/GCD-AUDIT.md`
is NEGATIVE (1 line: no memmap patch justified; `patches/memmap-heap2-fix.patch`
is comment-only) — modelled `Length >= MinimalMemorySizeNeeded` cannot
fire (Length `0x966000` vs Minimal `0x1D2000`). `acpi/ASSERTSCAN-AUDIT.md`
narrows the FD10 binary to exactly 2 non-boilerplate candidates:
`MemoryProtectionSupport.c:529` `(*Length & 0xFFF) == 0` (prime by
elimination at that snapshot) and `Gcd.c:2791`
`Length >= MinimalMemorySizeNeeded`. Update (README3): all 3 Length
asserts modelled dead — `acpi/GAP529-AUDIT.md`, `acpi/CHKSUM2-AUDIT.md`,
`acpi/MEMPROT3-AUDIT.md` and `acpi/CPUDXE-AUDIT.md` model `:529`,
`Gcd2518` and `CheckSum118` unreachable on FD10 inputs, so the
paraphrase likely wrong (non-Length / non-assert deadloop) and the
EnvDxe/non-Length census pending (`HAKIOSDIFF-AUDIT.md` 20-row
pristine census: R01 only early).
**Next step on a hang: photograph the frozen ASSERT screen** (whole
screen plus the preceding DEBUG lines) per `TEST-GUIDE.md` GUIDE2 §1
and `BISECT-PROTOCOL.md` (FD2 first, then classify) — the photographed
hex values settle which candidate fired.
**Do not flash `Mu-a71-boot10.img` expecting a boot until a GCD fix lands.**
FD11/boot11 is ready as a packed host artifact only (`BOOT11-AUDIT.md`):
`out/Mu-a71-boot11.img` (1564672 B, sha256
`592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17`),
FD inside `out/SILICIUM_UEFI-windows11.fd` (3145728 B, sha256
`5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1`) with
DWC3 in FV (XhciDxe + XhciPciEmulationDxe GUID-proven, `FD11IASL-AUDIT.md`)
and the merged8 DSDT (16357 B). FD11 was built without heap2, so it is
**NOT a flash-fix: the same ASSERT is expected on device** — flash it
only to reproduce the frozen screen for the photo above.
Canonical rebuild (`FD11BUILD2-AUDIT.md`): FD11 canonical defaults (no
env overrides: no `MERGED8_DSDT`, no `FD11_ALLOW_NO_HEAP2`), FD
`out/SILICIUM_UEFI-windows11.fd` sha256
`b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`;
boot12 canonical repack `out/Mu-a71-boot12.img` (1564672 B, sha256
`81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5`,
`BOOT12PACK-AUDIT.md`) is **NOT a fix** (canonical repack only) — do
not flash it as a fix.
FD2 bisect is ready host-side (integrity only, `BISECTREADY-AUDIT.md`):
`out/Mu-a71-boot-bisect.img` (1517568 B, sha256
`c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82`),
FD2 inside byte-proven, header/gzip/DTB layout verified — FLASH-READY
by integrity, with no device boot claimed for FD2. Pristine control
`out/Mu-a71-boot-pristine.img` (1488896 B, sha256
`d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7`,
`PRISTINEBUILD-AUDIT.md`) is control only, **not a fix** — flash gated
on FD2 outcome-A only (Stage 1.5 in `BISECT-PROTOCOL.md`; outcomes
A1/A2). Next device step
is that FD2 image first (phone pending download mode, then photograph
+ classify; pristine Stage 1.5 only on outcome-A) per
`BISECT-PROTOCOL.md` — photo needed before any
boot11/boot12 flash.
No Windows boot was reached and no UEFI UI appeared on either test.
The FD8 release asset has **not** been device-tested (host-verified only).
Recovery if hung after flashing (unchanged): force-reboot, then Samsung
Download Mode + stock boot reflash (exact-variant stock firmware) — see
`TEST-GUIDE.md` troubleshooting.
Stock restore: exact-variant AP+BL files now on disk in `~/Downloads/`
per `STOCK-READY.md` (AP sha256 pending APVERIFY — no sha claimed;
boot.img inside AP not claimed).
Phone-steps runbook (FD2 first, one page): `PHONE-READY.md`.
`PHONE-READY.md` PHOTO-INTAKE pointer landed per `RUNBOOK4-AUDIT.md`
(snapshot at lane start: audit present — not claimed pushed).

## Release v0.1.0-alpha — status (honest)

- **No Windows boot proof on SM7150-A71 yet.** FD9 `boot9.img` was
  device-tested once (2026, hangs at DXE Heap — see above) and reached
  no UEFI UI or Windows; nothing in repo or Release assets has
  successfully booted on a real Galaxy A71.
- Proven host-side: Mu-Silicium FD8 build PASS (`FD8-REPORT.md`,
  sha256 in Release `SHA256SUMS.txt`), ACPI validator on merged8
  exit 0 — 74 pass / 0 fail / 45 warn, CAMP PASS (`scripts/check-acpi.py`
  on `acpi/merged8/a71-merged8.dsl`; `TEST-GUIDE.md` GUIDE2 §5,
  `acpi/CHECKINT-AUDIT.md`), `boot.img` packed + header verified
  (`BOOTIMG-AUDIT.md`), FD11 built DWC3-in and `boot11` packed
  (`FD11IASL-AUDIT.md`, `BOOT11-AUDIT.md` — artifact ready only, NOT a
  flash-fix), FD2 bisect image integrity verified (`BISECTREADY-AUDIT.md`),
  Moorea stack complete — `vendor/drivers` populated locally (gitignored):
  109 INFs staged (110 on disk), 13 patched, 20 `&SUBSYS_SEC07150` lines (SEC07150=20; was
  17 before audio+mcfg integration), `pil_ext_patch: APPLIED`
  (`VENDORPOP-AUDIT.md`, `PILEXTRECOVER-AUDIT.md`); vendor SEC07150=20
  with audio+mcfg integrated live in `scripts/stage-drivers.py`
  sha256 `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39` (pushed in PUSH43, HEAD blob; README4-era `(uncommitted)`)
  (`SHAFIX2-AUDIT.md`, `PUSH43-AUDIT.md`; historical former committed HEAD blob `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831` per `VERIFY3-AUDIT.md` / `PUSH41-AUDIT.md`), and `validate.py` sole FAIL `iso-present`
  (drivers-present PASS),
  harness health (snapshot): 117/187 pass (`HARNSWEEP-AUDIT.md`, drift noted); SHAFIX3-27 fixed 48 harnesses since (39+2+2+2+1+2=48: SHAFIX23 +2, SHAFIX24 +2, SHAFIX25 +2, SHAFIX26 +1, SHAFIX27 +2; README8-era SHAFIX3-22 fixed 39 harnesses, README7-era SHAFIX3-20 fixed 36 harnesses, README6-era SHAFIX3-13 fixed 22 harnesses, README5-era SHAFIX3-8 fixed 12 harnesses), not re-swept — no new pass count claimed,
  WinPE zip usable-with-manual-synthesis with the real-tree builder run
  rc 0 (`WINPECHK-AUDIT.md`; no `WINPEBUILD-AUDIT.md` at this snapshot),
  GPT/ESP image builder rehearsal without ISO (`IMAGE-REHEARSAL-AUDIT.md`,
  not bootable).
- Not proven / missing: no successful device boot yet (FD9 test hung at
  DXE Heap, FD10 test hangs at the DxeCore Length ASSERT — cause unknown,
  GCD NEGATIVE, photo needed, see above; all 3 Length asserts modelled
  dead, paraphrase likely wrong, EnvDxe/non-Length census pending);
  Windows install still needs
  the user-supplied Win11 ARM ISO / WinPE image built from the local zip
  (one manual `bootaa64.efi` → `bootmgfw.efi` copy first, `WINPECHK-AUDIT.md`).
  Windows boot flow (`acpi/BDSWIN-AUDIT.md`): MsBootPolicy BOOTAA64
  fallback tries `\EFI\BOOT\BOOTAA64.EFI` on each non-USB FAT volume
  (the `\EFI\Microsoft\Boot\bootmgfw.efi` path is never a boot option),
  with no BootOrder persistence (emulated RAM, rebuilt each temp boot);
  pe-only deploy — ESP slice not deployed anywhere (`ESPDEST-AUDIT.md`,
  `GUIDE4-AUDIT.md`);
  UFS driver is built on the user's Windows host per
  `WINDOWS-HOST-GUIDE.md` (pointer in `TEST-GUIDE.md` GUIDE2 §4; staged
  at `vendor/drivers/Storage/UKEUFS/`); touch/charger drivers absent;
  GPU/camera/audio/sensors expected absent even on best sisters.
- Release assets: `Mu-a71-boot.img` (sha256 `f2cd324ddc4b9f31d82a714c1dbb8d537ef8d952a1d4a81a4e3757bf076ef5aa`, host-verified, **NOT device-tested**),
  `SILICIUM_UEFI-windows8.fd`, `SHA256SUMS.txt`. Verify hashes before use.
  - `Mu-a71-boot-seclog.img` (1542144 B, sha256
    `75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3`,
    embedded FD sha256
    `79db00735d6b34d4ea35e752cf710f84db3410450dafec3e0a48c00d495818ed`,
    inner FrameBuffer glyph 0 vs canonical 43; ⚠ oversize >1533952 B
    boot10 class, fit not claimed, `TEST-GUIDE.md` Boot image assets):
    A1-branch asset
    (`SECLOGFD-AUDIT.md`), flash gated on photo evidence (FD2 class
    A1); kills FB diagnostics — **not a fix**.
  - `Mu-a71-boot-memmaprev.img` (1564672 B, sha256
    `731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4`,
    embedded FD sha256
    `266fd7480b6fa9230ed2dc47a2c5edb9e2ca768d11c7acf3cb6e5d32af9f3702`,
    82 descriptors; ⚠ oversize >1533952 B boot10 class, fit not
    claimed, `TEST-GUIDE.md` Boot image assets): B-branch asset, outcome-B (`MEMMAPFD-AUDIT.md`),
    flash gated on photo — **NOT a fix**.
  - `Mu-a71-boot-r08rev.img` (1564672 B, sha256
    `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb`,
    embedded FD sha256
    `676167cc503ae2de423cfbf50302fa9979af5c93dbee4821c0c2d0b3e680a1a3`;
    ⚠ oversize >1533952 B boot10 class, fit not claimed,
    `TEST-GUIDE.md` Boot image assets): B1-split R08-only asset,
    present host-side (`R08FD2-AUDIT.md`), flash gated on photo
    (BISECT-PROTOCOL Stage 3 B1) — **NOT a fix**. `TEST-GUIDE.md`
    r08rev row landed per `GUIDE13-AUDIT.md` (pushed in PUSH57, HEAD
    `cfb1c885…` snapshot).
  - `Mu-a71-boot-r11rev.img` (1564672 B, sha256
    `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b`,
    embedded FD sha256
    `001cf95bd2ed1cbc4c4d69ad8ae94a3b0e1aa736720daad37a90a4346d25753e`;
    ⚠ oversize >1533952 B boot10 class, fit not claimed,
    `TEST-GUIDE.md` Boot image assets): B1-split R11-only asset,
    present host-side (`R11FD2-AUDIT.md`), flash gated on photo
    (BISECT-PROTOCOL Stage 3 B1) — **NOT a fix**. `TEST-GUIDE.md`
    r11rev row landed per `GUIDE13-AUDIT.md` (pushed in PUSH57, HEAD
    `cfb1c885…` snapshot).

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
bash scripts/fd-build-windows11.sh         # -> out/SILICIUM_UEFI-windows11.fd (FD11; same config/a71.env sourcing as fd-build-windows10.sh)
python3 scripts/pack-bootimg.py --fd out/SILICIUM_UEFI-windows11.fd --out out/Mu-a71-boot11.img  # FD11 -> boot11 (header v1, BOOT11-AUDIT.md)
python3 scripts/stage-drivers.py --verify  # stage + verify Moorea WOA drivers (see DRIVERS-AUDIT.md)
python3 scripts/check-acpi.py acpi/merged8/a71-merged8.dsl  # ACPI validator, exit 0 = PASS
(cd out && sha256sum -c ../SHA256SUMS.txt) # verify Release assets against SHA256SUMS.txt
```

`vendor/` stays empty in git (gitignored; user-supplied driver clones
stay local; `DRIVERS_DIR=vendor/drivers` in `config/a71.env.example`),
but `vendor/drivers` is now populated locally with the complete
Moorea stack — 109 INFs staged (110 on disk), 13 patched, 20 `&SUBSYS_SEC07150` lines
(SEC07150=20), `pil_ext_patch: APPLIED` (`VENDORPOP-AUDIT.md`);
vendor SEC07150=20 (audio+mcfg integrated live, `scripts/stage-drivers.py`
sha256 `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39` (pushed in PUSH43, HEAD blob; README4-era `(uncommitted)`),
`SHAFIX2-AUDIT.md`, `PUSH43-AUDIT.md`; historical former committed HEAD blob `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`, `VERIFY3-AUDIT.md` / `PUSH41-AUDIT.md`); `validate.py` passes `drivers-present` and its sole
FAIL is `iso-present` until the user supplies the Win11 ARM ISO.
Build status: FD11 canonical defaults (no env overrides — no
`MERGED8_DSDT`, no `FD11_ALLOW_NO_HEAP2`; `FD11BUILD2-AUDIT.md`), FD
`b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`,
with PDB-GUID-only nondeterminism (REPRO8 1-line stamp/strip spec,
`acpi/REPRO8-AUDIT.md`); boot12 repack `81fbd008…` (full sha above)
is canonical-defaults only, NOT a fix. Clone Moorea/Mu-Silicium trees yourself per
`RESEARCH.md` / `MOOREA-AUDIT.md` / `acpi/MU-SISTER-AUDIT.md` and point
`config/a71.env` at them. Two drivers (UKE UFS storage, TAS256X audio)
are built on the user's Windows host instead — staged at
`vendor/drivers/Storage/UKEUFS/` and `vendor/drivers/tas256X_win/`
per `WINDOWS-HOST-GUIDE.md` (step summary + downloads still needed:
`TEST-GUIDE.md` GUIDE2 §§3–4). `logs/*.log` bulk build logs stay
local; only small `logs/*.txt` evidence is tracked.

Verify a published release (repo + assets vs local files):

```bash
python3 scripts/test-github-release.py           # PASS/FAIL exit code
python3 scripts/test-github-release.py --seed    # corrupt expected sha -> FAIL expected
```

Next steps / blockers: photograph the frozen ASSERT screen first
(`TEST-GUIDE.md` GUIDE2 §1), then see `FD8-REPORT.md`,
`IMAGE-PRODUCTION-AUDIT.md`, `DRIVERS-AUDIT.md`, `RELEASE-AUDIT.md`;
downloads still needed and the Windows-host driver builds are in
`TEST-GUIDE.md` GUIDE2 §§3–4 / `WINDOWS-HOST-GUIDE.md`.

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

No output here has successfully run on hardware (the FD9 device test
hangs at DXE Heap and the FD10 test hangs at the DxeCore Length ASSERT
— cause unknown, GCD NEGATIVE, photo needed; all 3 Length asserts
modelled dead, paraphrase likely wrong, EnvDxe/non-Length census
pending; see Device test status above). Do not flash
`Mu-a71-boot9.img` until the hang is fixed; do not
flash any other output expecting a fix. Host-side, FD11/`boot11` is
packed (DWC3-in, merged8 DSDT, NOT a flash-fix; canonical FD11/build
`b6444567…`, boot12 repack `81fbd008…` NOT a fix), the FD2 bisect image
is FLASH-READY integrity-verified, the pristine control
`Mu-a71-boot-pristine.img` (`d6fb941a…`) is control-only (flash gated
on FD2 outcome-A, Stage 1.5 A1/A2), the merged8 validator exits 0, the
Moorea stack
is complete in `vendor/drivers` (109 INFs staged, SEC07150=20, live
`7b45ef9c…` (pushed in PUSH43, HEAD blob; README4-era `(uncommitted)`); `validate.py` sole FAIL `iso-present`), and the local
WinPE zip is usable
after one manual copy — the next device step is the ASSERT photo in
`TEST-GUIDE.md` GUIDE2 §1 / `BISECT-PROTOCOL.md` (FD2 first, phone
pending download mode; pristine only on outcome-A). ISO remains the production blocker.
Phase 3 (above) host-built the Windows-variant FD with ACPI wired in
and Darwin loader DXEs removed from the build lists. Still ahead:
prove a UEFI→Windows boot on the exact variant (unproven anywhere),
then PEP0/PMIC bodies, WLAN/BT ACPI nodes, touch/charger drivers,
and GPT image assembly from the user's ISO.
