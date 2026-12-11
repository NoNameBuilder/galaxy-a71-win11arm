# Windows host driver build guide — Galaxy A71 (SM7150) Win11 ARM64

Host-only static guide. No Windows build was performed on the Linux
authoring host (no MSVC/WDK there); every version, command, and output
name below is quoted from, or derived and marked against, the two
upstream source trees and the project audits/patches listed in the
source note. Items not stated in any source are marked `INFERENCE`,
`UNKNOWN`, or `general-knowledge` — never presented as quoted fact.
Required disk size for every install: **UNKNOWN** — not stated in any
source below, not invented here.

Sources (shallow clones, own scratch, deleted after extraction):

- uke: `https://github.com/MuxYang/uke-woa-repository` @
  `7051f4a6b0376fd01fc9b2f9d90ec65c7d826060`
  (`drivers/uke-ufs/build.py`, `README.md`, `uke_ufs.inf`).
- tas: `https://github.com/woa-miatoll/tas256X_win.git` @
  `f195c267f47cefc3c554bc14de00ee6f35b3f064`
  (`tas256X_win.sln`, both `.vcxproj`, both `.inf`, `Readme.md`).
- Project: `acpi/UKEWINBUILD-AUDIT.md`, `acpi/UKEREBASE-AUDIT.md`,
  `acpi/TASADAPT-AUDIT.md`, `acpi/TASSTAGE-AUDIT.md`,
  `acpi/Q6AFE-AUDIT.md`, `acpi/PPC3-AUDIT.md`,
  `acpi/TASDEFAULTS-AUDIT.md`, `acpi/UKESTAGE-AUDIT.md`,
  `acpi/UKEINT-AUDIT.md`, `acpi/TASWIMINT-AUDIT.md`,
  `DSDTFIX-AUDIT.md`, `scripts/stage-drivers.py`.
  (No UKEWINBUILD2 audit exists in-tree at guide time; uke strings
  above are UKEWINBUILD §3 verbatim.)

Canonical patch stacks applied clean (`git apply --check` + `git apply`,
rc=0 each step, `logs/phase-winhostspec-apply.log`):

- uke: `patches/uke-ufs-sm7150-port.patch` →
  `patches/uke-ufs-sm7150-port2.patch` →
  `patches/uke-wiring-fix.patch` →
  `patches/uke-gccbcr-fix2.patch`
  (port1 → port2 → wiring → gccbcr-fix2).
- tas: `patches/tas256x-adapt-draft.patch` →
  `patches/tas256x-mono-fix.patch` →
  `patches/tas256x-ppc3-fix.patch` →
  `patches/tas256x-defaults-fix.patch`
  (draft → mono → ppc3 → defaults).

## 1. Install list

### 1a. uke UFS StorPort miniport (no KMDF, no .vcxproj/.sln)

Quoted verbatim (`drivers/uke-ufs/README.md:22,25-27`):

```
Prerequisites: MSVC 14.51, WDK/SDK 10.0.26100, Python 3.11+.
$env:UKE_MSVC_DIR = "C:\path\to\VC\Tools\MSVC\14.51.36231"
$env:UKE_WDK_ROOT = "C:\path\to\wdk-toolchain"
$env:UKE_SDK_DIR  = "C:\Program Files (x86)\Windows Kits\10"  # optional
python build.py
```

Quoted from `drivers/uke-ufs/build.py`:

- `VERSION = '10.0.26100.0'` (:24) — WDK/SDK version `10.0.26100.0`.
- `UKE_MSVC_DIR` hard-fails if unset/not a dir (:15-17); example
  toolset dir `14.51.36231` (README above).
- `UKE_WDK_ROOT` hard-fails if unset (:19-23); expected subdirs
  `microsoft.windows.wdk.arm64/c` and `microsoft.windows.wdk.x64/c`
  (:20-21).
- `UKE_SDK_DIR` default `C:\Program Files (x86)\Windows Kits\10` (:18).
- ARM64 build tools used by path: `Hostx64/arm64/cl.exe` (:90),
  `Hostx64/arm64/dumpbin.exe` (:108), host-test `Hostx64/x64/cl.exe`
  (:65), `infverif.exe` (:126), `Inf2Cat.exe` (:129). No MSBuild, no
  Visual Studio project files exist in the uke tree (0 `.vcxproj` /
  `.sln` — UKEWINBUILD-AUDIT §2).
- Python `3.11+` (README:22, quoted above). Direct `cl` ARM64 build,
  StorPort (`storport.lib`, :101), no KMDF (§2 below).

Visual Studio year/workloads: **not stated anywhere in the uke files**
(no `VS2022`, no `v143`, no `PlatformToolset` string — grep NONE,
UKEWINBUILD-AUDIT §3). `INFERENCE` (marked, not quoted): install a
current Visual Studio providing the quoted MSVC toolset directory
`14.51.36231`, with the Windows 11 SDK / WDK `10.0.26100.0` and the
ARM64 (Hostx64/arm64 cross) compiler tools enabled. Which VS release
ships toolset `14.51.36231`: **UNKNOWN** from sources alone (do NOT
assume VS2022 provides it — UKEWINBUILD-AUDIT §3 claims no VS year);
the binding requirement is the toolset directory path itself
(`UKE_MSVC_DIR`). Verify first:
`Test-Path "$env:UKE_MSVC_DIR\Hostx64\arm64\cl.exe"` must be `True`.
Workload names: **UNKNOWN** in uke sources. `UKE_WDK_ROOT` must be an
*extracted* WDK toolchain root containing
`microsoft.windows.wdk.arm64/c` + `microsoft.windows.wdk.x64/c`
(NuGet layout, build.py:20-21) — a default `Windows Kits\10` MSI
install alone does NOT satisfy it. Obtain/extract that layout and
verify both subdirs exist before building. (tas §1b instead uses
the VS-installed `WindowsKernelModeDriver10.0` toolset.)
Disk sizes: **UNKNOWN** (above).

### 1b. tas256X_win KMDF audio driver (+ optional AudFilter)

Quoted from `tas256X_win.sln:4-5`:

```
VisualStudioVersion = 17.9.34622.214
MinimumVisualStudioVersion = 10.0.40219.1
```

i.e. **Visual Studio 2022 17.9** (`17.9.34622.214`, TASADAPT build
spec). Quoted from both `.vcxproj` files (e.g.
`tas256X_win/tas256X_win.vcxproj:41-46,49-54`, AudFilter identical):

- `PlatformToolset` = `WindowsKernelModeDriver10.0`
- `TargetVersion` = `Windows10` (WDK 10.0; no exact WDK build number
  pinned in-repo — UNKNOWN beyond `10.0`)
- `DriverType` = `KMDF`, `DriverTargetPlatform` = `Universal`
- `ConfigurationType` = `Driver`
- ARM64 only: `Debug|ARM64` / `Release|ARM64` (`.sln:12-13`)
- `DriverSign` `FileDigestAlgorithm` = `sha256` (both configs);
  `Inf2CatUseLocalTime` = `true` (both configs)

Workload names: **not stated in any tas source file** (`INFERENCE` /
general-knowledge: a VS2022 install with the Windows driver
development (WDK) components for the `WindowsKernelModeDriver10.0`
toolset). Exact WDK build number the `10.0` toolset resolves to on
your host: **UNKNOWN** from repo files. Python: none required by tas
sources (no Python mention in repo). Disk sizes: **UNKNOWN**.

One host can serve both drivers only if it satisfies both rows:
MSVC toolset `14.51.36231` + WDK/SDK `10.0.26100.0` + Python `3.11+`
(uke) **and** VS2022 `17.9.34622.214`-family + `WindowsKernelModeDriver10.0`
toolset (tas). Whether one VS install provides both toolsets:
**UNKNOWN** from sources — verify both paths exist before building.

## 2. Per-driver build

### 2a. uke UFS (`uke-woa-repository@7051f4a6…`)

Clone (URL + full SHA quoted from UKEWINBUILD/UKEREBASE audits), then
apply the canonical stack in order (exact filenames, rc=0 proven):

```powershell
$repo = "<absolute path to your galaxy-a71-win11arm clone>"  # e.g. C:\src\galaxy-a71-win11arm
git clone https://github.com/MuxYang/uke-woa-repository
git -C uke-woa-repository checkout 7051f4a6b0376fd01fc9b2f9d90ec65c7d826060
# shallow alternative: git clone --depth 1 … then
# git -C uke-woa-repository fetch --depth 1 origin 7051f4a6b0376fd01fc9b2f9d90ec65c7d826060
# git -C uke-woa-repository checkout FETCH_HEAD
git -C uke-woa-repository apply $repo\patches\uke-ufs-sm7150-port.patch
git -C uke-woa-repository apply $repo\patches\uke-ufs-sm7150-port2.patch
git -C uke-woa-repository apply $repo\patches\uke-wiring-fix.patch
git -C uke-woa-repository apply $repo\patches\uke-gccbcr-fix2.patch
```

Stack order: port1 → port2 → wiring → gccbcr-fix2, i.e.
`uke-ufs-sm7150-port.patch` → `uke-ufs-sm7150-port2.patch` →
`uke-wiring-fix.patch` → `uke-gccbcr-fix2.patch`. Do **not** substitute
`patches/uke-gccbcr-fix.patch` (pre-rebase sibling: `git apply` after
wiring fails, `uke_ufs_hw.h:121`) and do not apply
`patches/uke-buildfix.patch` (comment-only NEGATIVE, "Do not
git-apply this file" — UKEREBASE-AUDIT).

Build command, verbatim from `drivers/uke-ufs/README.md:24-29`
(build.py generates every `cl`/`dumpbin`/`infverif`/`Inf2Cat`
invocation itself; `:65,90,108,126-129`):

```powershell
$env:UKE_MSVC_DIR = "C:\path\to\VC\Tools\MSVC\14.51.36231"
$env:UKE_WDK_ROOT = "C:\path\to\wdk-toolchain"
$env:UKE_SDK_DIR  = "C:\Program Files (x86)\Windows Kits\10"  # optional
cd drivers\uke-ufs
python build.py
```

What that runs (build.py, quoted tokens): x64 host test
(`Hostx64/x64/cl.exe`, `tests/uke_ufs_host_test.c` +
`src/uke_ufs_codec.c`); ARM64 kernel build
(`Hostx64/arm64/cl.exe`, `/kernel /GS- /Zl /D_ARM64_ /DARM64`,
`/DUKE_KERNEL_BUILD=1`, `/DNTDDI_VERSION=0x0A00000C`,
`/D_WIN32_WINNT=0x0A00`, sources `src/uke_ufs_codec.c`,
`src/uke_ufs_hwinit.c`, `src/uke_ufs_storport.c`, link `/driver`,
`/subsystem:native`, `/entry:DriverEntry`, `storport.lib`);
dumpbin import assert `== ['storport.sys']` (:117); `infverif`
(`tools/10.0.26100.0/x64/`) + Inf2Cat (`bin/10.0.26100.0/x86/Inf2Cat.exe`,
`/os:10_VB_ARM64`) over `out/pkg`. Optional `--no-catalog` flag exists
(:13) — not in the README command; omit for a normal package.

Expected outputs (names from build.py; sizes UNKNOWN until a Windows
build runs):

| Artifact | Path |
|---|---|
| host test exe + logs | `out/x64/uke_ufs_host_test.exe`, `build.log`, `test.log` |
| ARM64 driver, **unsigned** | `out/arm64/uke_ufs_unsigned.sys` (+ `build.log`, `imports.log`) |
| package trio | `out/pkg/uke_ufs.sys`, `out/pkg/uke_ufs.inf`, `out/pkg/uke_ufs.cat` (+ `infverif.log`, `inf2cat.log`) |
| build manifest | `out/build-manifest.json` (`'signing': 'unsigned'`) |

INF identity after the stack (quoted, `uke_ufs.inf`): Class
`SCSIAdapter`, `DriverVer = 12/11/2026,1.0.0.11` (:12),
`CatalogFile = uke_ufs.cat` (:13), `PnpLockdown = 1` (:14), models
`ACPI\QCOM24A5` (:33), `ACPI\VEN_QCOM&DEV_24A5&SUBSYS_SEC07150` (:34),
`ACPI\VEN_QCOM&DEV_24A5&REV_0001` (:35), section
`NTarm64.10.0...16299` (:29-31). The trio must stay co-located (INF
`SourceDisksFiles`/`CopyFiles` name `uke_ufs.sys`).

### 2b. tas256X_win KMDF (`woa-miatoll/tas256X_win@f195c26…`)

Clone (URL + full SHA quoted from TASADAPT-AUDIT), then apply the
canonical stack in order (exact filenames, rc=0 proven):

```powershell
$repo = "<absolute path to your galaxy-a71-win11arm clone>"  # e.g. C:\src\galaxy-a71-win11arm
git clone https://github.com/woa-miatoll/tas256X_win.git
git -C tas256X_win checkout f195c267f47cefc3c554bc14de00ee6f35b3f064
git -C tas256X_win apply $repo\patches\tas256x-adapt-draft.patch
git -C tas256X_win apply $repo\patches\tas256x-mono-fix.patch
git -C tas256X_win apply $repo\patches\tas256x-ppc3-fix.patch
git -C tas256X_win apply $repo\patches\tas256x-defaults-fix.patch
```

Stack order: draft → mono → ppc3 → defaults, i.e.
`tas256x-adapt-draft.patch` → `tas256x-mono-fix.patch` →
`tas256x-ppc3-fix.patch` → `tas256x-defaults-fix.patch`
(Q6AFE: slot stays `MONO_LEFT`, format fix `16,16`; PPC3: gate-off
via `TAS256X_A71_DISABLE_PPC3 1`; defaults: NEGATIVE comment-only —
no value change).

Pre-build edit (build lane only, not in any patch — TASADAPT/
TASSTAGE): set INF `DriverVer` before building. Both INFs ship it
empty (`tas256X_win.inf:7` `DriverVer =`, `AudFilter.inf:7`); e.g.
`DriverVer = <build-date>,1.0.0.0`. Leave Models (`ACPI\TAS256X`,
:27), `CatalogFile` (:6), `PnpLockdown` (:8) verbatim — no SUBSYS
qualifier (would break the exact plain-HID binding, TASSTAGE §2/§3b).
`KmdfLibraryVersion = $KMDFVERSION$` (:51) is a placeholder the WDK
build fills; do not hand-edit.

Build command: **no verbatim build command exists in the tas repo**
(0 hits for `msbuild`/`devenv` command lines in `.sln`/`.vcxproj`/
`Readme.md` — the only "msbuild" strings are the MSBuild project
namespace URIs). The command below is the standard MSBuild form
(general-knowledge), with configuration/platform names quoted from
`tas256X_win.sln` (`Debug|ARM64` / `Release|ARM64`):

```powershell
# Run inside a "Developer Command Prompt for VS 2022" (puts msbuild
# on PATH) — short form there: msbuild tas256X_win.sln /p:Configuration=Release /p:Platform=ARM64
# OR call it by full path from plain PowerShell:
& "C:\Program Files\Microsoft Visual Studio\2022\<edition>\MSBuild\Current\Bin\MSBuild.exe" `
  tas256X_win.sln /p:Configuration=Release /p:Platform=ARM64
```

(or open `tas256X_win.sln` in Visual Studio 2022 and build
`Release|ARM64` — same configuration names, quoted above.) Project
facts the build consumes (quoted): sources `Device.c` + `Driver.c` +
`spb.c` (`tas256X_win.vcxproj:14-16`), INF `tas256X_win.inf` (:28),
`WindowsKernelModeDriver10.0` toolset, `KMDF`/`Universal` (§1b). The
solution also builds the optional `AudFilter` project; AudFilter is
**not** part of the first-boot package (no `\SB.AFT1`/`ACPI\AFLT0001`
device exists — TASSTAGE §1b).

Expected outputs (names from INF + vcxproj; no `<TargetName>` /
`<OutDir>` override exists, so the WDK default target name = project
stem — TASSTAGE §1a/§4). Find by filename, not assumed subdir:

| Artifact | Provenance |
|---|---|
| `tas256X_win.sys` | `$(TargetPath)` default stem; INF `SourceDisksFiles` :17, `ServiceBinary = %13%\tas256X_win.sys` :45 |
| `tas256X_win.inf` | `<Inf Include="tas256X_win.inf" />` (vcxproj:28) staged by WDK; binds `ACPI\TAS256X` (:27), Class `Media` (:3-4) |
| `tas256X_win.cat` | Inf2Cat-generated from `CatalogFile = tas256X_win.cat` (INF:6); `Inf2CatUseLocalTime=true` |

Optional companion trio, only if ever built/staged:
`AudFilter.inf` + `AudFilter.sys` + `AudFilter.cat` (Class `System`,
binds `ACPI\AFLT0001`, `CatalogFile = AudFilter.cat` :6) — exclude
from first-boot staging (TASSTAGE §1b). No coinstaller, DLL, or
firmware `.bin` ships in either package (0 hits — TASSTAGE §1a).

First-boot caution carried from the audits (not a build step): with
PPC3 gated off, DVC sits at the chip reset coefficient (~unity vs the
gated miatoll −50 dB write) — test at **low OS volume** first
(TASDEFAULTS-AUDIT verdict).

## 3. Signing

Facts from project files first, then the general procedure.

- uke: build.py never signs — no `signtool` call anywhere in
  `drivers/uke-ufs/` (grep NONE); output is `uke_ufs_unsigned.sys`,
  manifest `'signing': 'unsigned'` (build.py:150). Inf2Cat generates
  `uke_ufs.cat` from INF `CatalogFile = uke_ufs.cat`; a generated
  catalog is not a signature. INF has `PnpLockdown = 1`, no
  `SignMode` property.
- tas: `DriverSign` sha256 digest is configured in both projects
  (§1b), but no certificate exists in the repo and no `SignMode`
  exists in either INF. WDK emits `tas256X_win.cat` /
  `AudFilter.cat` from `CatalogFile` at build time.
- **Production blocker (both drivers):** no production code-signing
  certificate is available here, and neither build produces a
  Secure-Boot-acceptable signed package by itself. Signed `.sys` +
  signed `.cat` for production require a user-supplied EV
  code-signing certificate and attestation/WHQL for Win11 ARM64
  (TASADAPT build spec) — out of scope for these community drivers.
  Do not ship unsigned binaries expecting Secure Boot acceptance.

Test-signing path (general-knowledge procedure — not quoted from
project files; the project files only establish the unsigned/test
state above and, for TASADAPT, "WDK test-sign + `bcdedit /set
testsign on`"):

```powershell
# 0. Create a test certificate (admin PowerShell, YOUR host):
$cert = New-SelfSignedCertificate -Type CodeSigningCert `
  -Subject "CN=A71 Test Code Signing" -CertStoreLocation Cert:\CurrentUser\My `
  -KeyUsage DigitalSignature -NotAfter (Get-Date).AddYears(2)
#    Export + trust it on the TEST device (import .cer into
#    Trusted Publishers / Local Machine root per your test setup).
#    signtool.exe lives under the WDK: Windows Kits\10\bin\<ver>\x64\
# 1. Sign .sys FIRST, then regenerate + sign .cat (catalog hashes .sys):
signtool sign /fd sha256 /sha1 $cert.Thumbprint out\pkg\uke_ufs.sys
#    then re-run Inf2Cat over the uke INF to regenerate uke_ufs.cat,
#    then: signtool sign /fd sha256 /sha1 $cert.Thumbprint out\pkg\uke_ufs.cat
#    (tas: prefer the build's own WDK DriverSign order; do not
#    re-sign tas256X_win.sys after tas256X_win.cat exists.)
signtool verify /pa /v out\pkg\uke_ufs.sys   # repeat per signed file
# 2. Admin PowerShell on the TEST device only; Secure Boot must be
#    off for test-signing to take effect:
bcdedit /set testsigning on
# 3. Reboot the test device, then install the signed package.
```

`bcdedit /set testsigning on` is run on the user's test PC/device
only. Turning it back off (`bcdedit /set testsigning off`) makes
test-signed drivers unloadable again — plan the device test
accordingly.

## 4. Staging

Project layout (`vendor/drivers`): `scripts/stage-drivers.py`
`cmd_stage` stages **only** the Moorea BSP tree — no uke/tas input;
tas is invisible to its QCOM-only HWID parser (TASSTAGE §3b; no
filter drop, no code change). `cmd_verify` allowlists the exact
third-party INF paths `tas256X_win/tas256X_win.inf`,
`uke_ufs/uke_ufs.inf`, `fingertips556a/FingerTipS556A.inf`
(EXTRA-IGNORED), so `--verify` may run before or after adding
those trios. The Moorea tree is staged in `tmp/` first
(`fresh_tree` refuses existing out outside `tmp/`), then copied:

Staging runs on the Linux host (Moorea stage, §4a); the Windows
build host (§4b, PowerShell block below) returns the built trios
to the Linux host first (copy/transfer them into the repo tree),
then §4a copies them under vendor/drivers/. Run each block with
cwd = galaxy-a71-win11arm repo root on its own host.

```sh
python3 scripts/stage-drivers.py --src tmp/phase-drivers2/moorea-pristine \
    --dsdt acpi/merged8/a71-merged8.dsl \
    --out tmp/phase-drivers2/staging --manifest out/driver-manifest.json
python3 scripts/stage-drivers.py --verify --out tmp/phase-drivers2/staging \
    --manifest out/driver-manifest.json        # verify Moorea tree (allowlisted trios EXTRA-IGNORED)
mkdir -p vendor/drivers
cp -a tmp/phase-drivers2/staging/. vendor/drivers/
```

Then add each Windows-built trio as its own co-located package dir
under `vendor/drivers/` (never at the `vendor/drivers/` root — the
root would become one giant package, TASSTAGE §3a):

- uke: `vendor/drivers/uke_ufs/` holding `uke_ufs.inf` +
  `uke_ufs.sys` + `uke_ufs.cat` (subdir defined by UKESTAGE-AUDIT;
  placeholder `vendor/drivers/uke_ufs/README-STAGING.txt` present).
  `vendor/drivers/Storage/UKEUFS/` is superseded (former
  UKEWINBUILD-AUDIT §4 proposed path) — do not use it. No hand manifest
  entry needed: `--verify` EXTRA-IGNOREDs the exact path
  `uke_ufs/uke_ufs.inf` (stage-drivers.py allowlist).
  `QCOM24A5` checklist verdict stays `NO-INF-INBOX-STORAGE` until
  the trio lands there.
- tas: `vendor/drivers/tas256X_win/` holding exactly
  `tas256X_win.inf` + `tas256X_win.sys` + `tas256X_win.cat`
  (TASSTAGE §3a, the landed staging spec; extension `.inf` stays
  lowercase — validate.py/build.sh glob case-sensitively). Copy with:

```powershell
$out = "<dir holding tas256X_win.inf/.sys/.cat from the WDK build>"  # e.g. tas256X_win\x64\Release or ARM64\Release — find by filename
New-Item -ItemType Directory -Force vendor\drivers\tas256X_win | Out-Null
Copy-Item $out\tas256X_win.inf  vendor\drivers\tas256X_win\
Copy-Item $out\tas256X_win.sys  vendor\drivers\tas256X_win\
Copy-Item $out\tas256X_win.cat  vendor\drivers\tas256X_win\
Get-ChildItem vendor\drivers\tas256X_win   # must list exactly the trio
```

Patch-file references for both packages (apply to pristine clones on
the Windows host, §2): uke —
`patches/uke-ufs-sm7150-port.patch`, `patches/uke-ufs-sm7150-port2.patch`,
`patches/uke-wiring-fix.patch`, `patches/uke-gccbcr-fix2.patch`;
tas — `patches/tas256x-adapt-draft.patch`,
`patches/tas256x-mono-fix.patch`, `patches/tas256x-ppc3-fix.patch`,
`patches/tas256x-defaults-fix.patch`. The staged INFs themselves are
never patched by stage-drivers.py (stack touches uke INF via
port2/wiring before build; tas stack touches no INF).

Image consumption: pass the tree explicitly — without
`--drivers-dir vendor/drivers` the production builder self-runs
stage-drivers.py (Moorea-only) and these packages are **silently
absent** (TASSTAGE §3a trap):

```sh
python3 scripts/make-production-image.py --drivers-dir vendor/drivers …
# -> ESP ::/A71DRV/ (recursive) + wim-stage inject -> FileRepository/<pkg>/
```

Validation (`scripts/validate.py` `drivers-present`): `vendor/drivers`
exists and holds ≥1 `*.inf`.

## 5. Troubleshooting tokens

Exact strings the builds themselves emit (quoted from source —
use these verbatim to recognise the failure):

uke `build.py` (run before any compiler starts):

| Token (verbatim) | Cause / fix |
|---|---|
| `UKE_MSVC_DIR must point to the MSVC toolset directory` (:17) | `UKE_MSVC_DIR` unset or not a directory → set it to the `14.51.36231` toolset dir (§1a) |
| `UKE_WDK_ROOT must point to the extracted WDK toolchain root` (:23) | `UKE_WDK_ROOT` unset/not a directory → point it at the extracted WDK root containing `microsoft.windows.wdk.arm64/c` + `microsoft.windows.wdk.x64/c` |
| `Non-Storport imports found:` (:117 assert) | dumpbin import list is not exactly `['storport.sys']` — wrong link/imports |
| `Inf2Cat did not produce a non-empty uke_ufs.cat` (:137 assert) | Inf2Cat step produced no/empty catalog |
| subprocess exit code printed, then `SystemExit(res.returncode)` (:40) | a `cl`/`dumpbin`/`infverif`/`Inf2Cat.exe` step failed — read that step's log under `out/` (`build.log`, `imports.log`, `infverif.log`, `inf2cat.log`) |

A missing `cl.exe`/`dumpbin.exe`/`infverif.exe`/`Inf2Cat.exe` under
the env-var roots surfaces through that last row (the step's own
output is printed, then its exit code), after the two env-var tokens
above pass. No other custom error strings exist in build.py.

tas: **no build script exists in the repo** — there are no custom
error strings to quote. A missing VS/WDK/MSBuild tool surfaces as
the host tool's own diagnostic (general-knowledge: MSBuild errors
such as `MSB3xxx` / project-load failures naming the missing
`WindowsKernelModeDriver10.0` toolset or SDK), not as a
repo-defined token. Repo-side preconditions that fail at install
time, verbatim from the INF: empty `DriverVer =` (must be set, §2b)
and the `$KMDFVERSION$` placeholder in `KmdfLibraryVersion` (filled
by the WDK build — if it survives into a hand-packed INF, the WDK
toolset was not really used). Exact MSBuild token text for a given
failure: **UNKNOWN** from sources (host-dependent) — record the
MSBuild output verbatim when it happens; do not guess it here.

Signing failures (both drivers): a test-signed package rejected at
install means the §3 procedure was not completed (cert not applied
to **both** `.sys` and `.cat`, or `bcdedit /set testsigning on` not
set on the test device). No project file emits a signing token —
build.py contains no `signtool` invocation at all (grep NONE).
