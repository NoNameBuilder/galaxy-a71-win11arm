# UKEWINBUILD audit — uke UFS driver Windows build spec (host-only, NO build claimed)

Lane UKEWINBUILD. Scratch `tmp/phase-ukewinbuild/` only (clone deleted at
lane end, verified empty). No device touched, no Windows build performed
or claimed: no MSVC/WDK on this Linux host. Deliverables: this file,
`scripts/test-ukewinbuild.py`, `logs/phase-ukewinbuild-*.log`. **No patch
deliverable** (stack conflict proven below — note only, per lane spec).

## Sources

- `acpi/UFSWIN-AUDIT.md` (uke_ufs.inf sole binder `ACPI\QCOM24A5`,
  SUBSYS+REV_0001 wired), `acpi/UKEBUILD-AUDIT.md`, `acpi/UKEFIX-AUDIT.md`.
- Stack: `patches/uke-ufs-sm7150-port.patch` (port1) →
  `patches/uke-ufs-sm7150-port2.patch` (port2) →
  `patches/uke-wiring-fix.patch` (wiring) →
  `patches/uke-gccbcr-fix.patch` (gccbcr), as assigned.
- Source: `https://github.com/MuxYang/uke-woa-repository` @
  `7051f4a6b0376fd01fc9b2f9d90ec65c7d826060` (URL+full SHA from
  UKEBUILD-AUDIT; shallow clone to own tmp, rc=0,
  `logs/phase-ukewinbuild-clone.log`).
- `INVENTORY.md` UFS rows: :19 (UFS 2.1 HS-G3 ×1), :54-55 (HC/PHY
  addresses, stock UFSDxe mandate). No toolchain rows.
- Staging cross-check: `VENDRV-AUDIT.md`, `scripts/stage-drivers.py`.

## 1. Stack verification — CONFLICT (wiring ⊥ gccbcr)

Assigned order, pristine clone, each `git apply --check` + `git apply`
(`logs/phase-ukewinbuild-apply.log`):

| Step | check rc | apply rc | Result |
|---|---|---|---|
| port1 | 0 | 0 | clean |
| port2 (on port1) | 0 | 0 | clean |
| wiring (on port1+port2) | 0 | 0 | clean |
| gccbcr (on port1+port2+wiring) | **1** | skipped | `patch failed: drivers/uke-ufs/src/uke_ufs_hw.h:121` |

Branch probes (`logs/phase-ukewinbuild-apply-branches.log`):

| Order | Result |
|---|---|
| port1 → port2 → gccbcr (gccbcr's own intended base) | all rc=0 (7 files, +510/−40) |
| port1 → port2 → gccbcr → wiring | wiring check rc=1, `uke_ufs_hw.h:128` does not apply |
| port1 → port2 → wiring (restored for harness live mode) | all rc=0 (7 files, +504/−40) |

Root cause (textual, proven from patch headers): wiring and gccbcr are
**sibling branches off the same port1+port2 tree** — both carry
`index c3da35b..` (uke_ufs_hw.h) and `index 1a873fe..` (uke_ufs_hwinit.c).
Wiring expands the GCC comment block above the BCR/GDSC defines and
keeps the defines; gccbcr's hw.h hunk expects the original comment and
removes `-#define UFS_SM7150_GCC_UFS_PHY_BCR_OFF 0x77000u` /
`_GDSC_OFF 0x77004u`. Neither order stacks as written. The hwinit.c
hunks are disjoint (wiring: stub/callsite comments; gccbcr: PhyPowerUp/
InitController comments) — the collision is only the hw.h comment/define
block. **Note only (no patch deliverable per lane spec):** a rebased
gccbcr-after-wiring (or wiring-after-gccbcr) patch would be required for
the combined tree; until then, build-test the wiring tree for INF
binding, or the gccbcr tree for BCR-define removal. The BCR defines are
unused in both trees (UKEFIX/GCCBCR audits), so the conflict blocks a
combined artifact, not either branch's build.

Post-stack greps per reachable tree (`logs/phase-ukewinbuild-greps.log`,
`logs/phase-ukewinbuild-apply-branches.log`):

| Grep | wiring tree | gccbcr tree |
|---|---|---|
| `ACPI\VEN_QCOM&DEV_24A5&SUBSYS_SEC07150` in INF | **present** (`uke_ufs.inf:34`, + `&REV_0001` :35, plain `ACPI\QCOM24A5` :33) | absent (wiring not applied) |
| no `0x77000` BCR defines | **present by design** (`uke_ufs_hw.h:136-137`, wiring keeps them, UKEFIX NEGATIVE comment) | **absent** (grep NONE) |
| TLMM119 stub `return FALSE` retained | **yes** (`uke_ufs_hwinit.c:875-877`, pin 119 `uke_ufs_hw.h`) | yes (gccbcr does not touch stub body) |
| SM7150 PHY tables present | **yes** (`UkeUfsSm7150PhyCal[]`, `UkeUfsSm7150PhyPowerUp`, `UkeUfsSm7150IceEnable`; PhyCal entries: 63) | yes (gccbcr hwinit hunks are comments only, table untouched) |

The four desired greps simultaneously are **not reachable** by plain
sequential `git apply` of the four patches in either wiring/gccbcr
order. Stated, not papered over.

## 2. Build-system inventory (clone, post port1+port2+wiring)

`drivers/uke-ufs/` contains exactly 10 files (source sizes in
`logs/phase-ukewinbuild-inventory.log`):

```
README.md  build.py  uke_ufs.inf
src/uke_ufs.h  src/uke_ufs_codec.c  src/uke_ufs_codec.h
src/uke_ufs_hw.h  src/uke_ufs_hwinit.c  src/uke_ufs_storport.c
tests/uke_ufs_host_test.c
```
plus the out-of-dir include `../../common/tier0_hdr/uke_ufs_rpmb_if.h`
(`uke_ufs.h:39`, present at `drivers/common/tier0_hdr/` in the clone).

| Item | Finding |
|---|---|
| `.vcxproj` / `.sln` / `.props` / `.targets` | **none in the whole clone** (find = 0): no .vcxproj, no .sln, no TargetPlatform/PlatformToolset property exists anywhere. `no .vcxproj` is the inventory result, not an omission. |
| Build entry point | `drivers/uke-ufs/build.py` (Python, direct `cl.exe` invocation; no MSBuild) |
| Target platform (equivalents, quoted) | `Hostx64/arm64` cl, `/D_ARM64_`, `/DNTDDI_VERSION=0x0A00000C`, `/D_WIN32_WINNT=0x0A00` (build.py:79,90-93); INF `NTarm64.10.0...16299` Manufacturer + Models section; Inf2Cat `/os:10_VB_ARM64` |
| KMDF refs | **none in uke-ufs code** (grep hits are wiring-audit comments only). StorPort miniport: `storport.lib` linked (build.py:101), imports asserted `== ['storport.sys']` (build.py:117), `StorPortInitialize` path (UKEFIX-AUDIT §3) |
| INF publish name | `uke_ufs.inf`, `CatalogFile = uke_ufs.cat`, `PnpLockdown = 1`, Class `SCSIAdapter`, `DriverVer = 12/11/2026,1.0.0.11` (post-port2 Strings: SM7150) |
| ARM64 sources (build.py:95-97) | `src/uke_ufs_codec.c`, `src/uke_ufs_hwinit.c`, `src/uke_ufs_storport.c` (3 `.c`; headers via `/I src`) |
| Host-test sources (build.py:68-69) | `tests/uke_ufs_host_test.c` + `src/uke_ufs_codec.c` only — hwinit.c is **not** host-tested |
| Port2-added files | **none** — all 4 patches have `new file mode` count 0. Port2 modifies only `uke_ufs_hw.h`, `uke_ufs_hwinit.c`, `uke_ufs.inf`; its SM7150 code lands inside already-built `uke_ufs_hwinit.c`. Port1 modifies 6 src files, adds none. |

## 3. Toolchain spec (exact quotes — no .vcxproj exists to quote)

README.md:22,25-27, verbatim:

```
Prerequisites: MSVC 14.51, WDK/SDK 10.0.26100, Python 3.11+.
$env:UKE_MSVC_DIR = "C:\path\to\VC\Tools\MSVC\14.51.36231"
$env:UKE_WDK_ROOT = "C:\path\to\wdk-toolchain"
$env:UKE_SDK_DIR  = "C:\Program Files (x86)\Windows Kits\10"  # optional
python build.py
```

build.py pinned tokens: `VERSION = '10.0.26100.0'` (:24);
`UKE_MSVC_DIR` hard-fail if unset (:15-17); `UKE_WDK_ROOT` hard-fail if
unset (:19-23) with expected subdirs `'microsoft.windows.wdk.arm64/c'`
and `'microsoft.windows.wdk.x64/c'` (:20-21); `UKE_SDK_DIR` default
`C:\Program Files (x86)\Windows Kits\10` (:18). Build steps: x64 host
test (`Hostx64/x64/cl.exe`), ARM64 kernel build (`Hostx64/arm64/cl.exe`,
`/kernel /GS- /Zl /D_ARM64_ /DARM64 /DUKE_KERNEL_BUILD=1`, link
`/driver /subsystem:native /entry:DriverEntry`, `'storport.lib'`),
dumpbin import assert, then `infverif` (`tools/10.0.26100.0/x64/`) +
Inf2Cat (`bin/10.0.26100.0/x86/Inf2Cat.exe`, `/os:10_VB_ARM64`) over
`out/pkg`.

No Visual Studio year name, no `v143`, no `PlatformToolset`, no
`WindowsTargetPlatformVersion` string exists in `drivers/uke-ufs/` or
the repo README (grep NONE) — the only version identifiers are
`MSVC 14.51` / example toolset dir `14.51.36231` and SDK/WDK
`10.0.26100.0`. Any "VS2022" mapping is **not** in the project files
and is not claimed here.

**Exact user-side install spec (blocker item):** Windows host with
MSVC toolset `14.51.36231` (set `UKE_MSVC_DIR` to that toolset dir),
WDK/SDK `10.0.26100.0` extracted so `UKE_WDK_ROOT` contains
`microsoft.windows.wdk.arm64/c` + `microsoft.windows.wdk.x64/c`
(`UKE_SDK_DIR` optional, default Windows Kits path above), Python
3.11+. Then: clone @`7051f4a6b0376fd01fc9b2f9d90ec65c7d826060` →
`git apply` port1 → port2 → wiring (or gccbcr branch, §1) →
`cd drivers\uke-ufs && python build.py`. **Required disk size:
UNKNOWN — not stated in README/build.py, not invented here.**

### Signing

- INF: `CatalogFile = uke_ufs.cat`, `PnpLockdown = 1`. SignMode/testsign: absent (no such property in `uke_ufs.inf`, grep 0).
- build.py: signtool-invocation: NONE (no `signtool` call); output
  `uke_ufs_unsigned.sys`, manifest `'signing': 'unsigned'`. Inf2Cat
  generates the catalog file; a generated `.cat` is not a signature.
- **Production signing blocker:** no code-signing certificate exists
  on this host (lane spec + project cert scan empty), and build.py
  never signs. Signed `.sys` + signed `.cat` (for test-signing or
  Secure Boot) require a user-supplied cert and `signtool sign`
  steps outside build.py — not run, not claimable here. This host
  also lacks `cl.exe`/`dumpbin`/`infverif`/`Inf2Cat.exe`/`signtool.exe`
  and all `UKE_*` env vars (inventory log).

## 4. Expected output artifacts + staging spec

Outputs (names from build.py; **sizes UNKNOWN until a Windows build
runs** — `arm64_sys_bytes`/`cat_bytes` are only recorded post-build in
`out/build-manifest.json`):

| Artifact | Path (build.py) | Size |
|---|---|---|
| host test exe + logs | `out/x64/uke_ufs_host_test.exe`, `build.log`, `test.log` | UNKNOWN |
| ARM64 driver (unsigned) | `out/arm64/uke_ufs_unsigned.sys` (+ `build.log`, `imports.log`) | UNKNOWN |
| package trio | `out/pkg/uke_ufs.sys` (copy of unsigned), `out/pkg/uke_ufs.inf` (copy of source INF, 2468 B in clone), `out/pkg/uke_ufs.cat` (`uke_ufs.cat`, >0 asserted) (+ `infverif.log`, `inf2cat.log`) | .inf known (source); .sys/.cat UNKNOWN |
| build manifest | `out/build-manifest.json` (`'signing': 'unsigned'`) | UNKNOWN |

Staging into `vendor/drivers` (cross-checked, VENDRV-AUDIT +
stage-drivers.py): `scripts/stage-drivers.py` stages **only** the
Moorea BSP tree — it has no uke handling (`QCOM24A5` is
`NO-INF-INBOX-STORAGE` / `INBOX_HIDS`, VENDRV-AUDIT:125), stage in
`tmp/` first (`fresh_tree` refuses existing out outside `tmp/`), then
`cp -a` into `vendor/drivers/` (validate.py `drivers-present`:
dir exists + ≥1 `*.inf`); the image builder copies that tree to ESP
`::/A71DRV/`. **Spec (proposed path — no in-tree code defines it):**
after a Windows build, place the co-located trio
`uke_ufs.inf` + `uke_ufs.sys` + `uke_ufs.cat` (must stay together:
INF `SourceDisksFiles`/`CopyFiles` name `uke_ufs.sys`,
`CatalogFile = uke_ufs.cat`) in one new dir under the staged tree,
e.g. `Storage/UKEUFS/`, before the `cp -a` to `vendor/drivers/`, and
add a `driver-manifest.json` entry for the INF (stage-drivers.py
will not generate one for uke). Exact subdir name is **not** defined
by any in-tree code today.

## 5. Blockers

1. **No Windows toolchain on this host** (above) — build spec only.
2. **Signing:** no cert on host; build.py output unsigned (§3).
3. **Stack conflict:** wiring ⊥ gccbcr (§1) — combined tree needs a
   rebased patch (note only, no deliverable this lane).
4. Device prerequisites unchanged (UKEFIX/GCCBCR): TLMM119 stub
   still `return FALSE`; BCR/GDSC firmware-owned (defines removed
   only on the gccbcr branch).
5. Disk size for VS/WDK install: UNKNOWN-not-invented (§3).

## 6. Harness

`python3 scripts/test-ukewinbuild.py` (stdlib only):

- **Clone mode** (wiring tree present): no .vcxproj/.sln in clone;
  build.py tokens (VERSION, env vars, 3 ARM64 sources, storport.lib,
  import assert, 10_VB_ARM64, unsigned/no-signtool); README toolchain
  tokens; INF CatalogFile/PnpLockdown/no-SignMode, SUBSYS_SEC07150,
  plain+REV_0001, NTarm64; PhyCal entries: 63; TLMM stub FALSE;
  ICE token; tier0_hdr include; wiring-tree BCR defines present;
  stack-branch-conflict patch tokens; no new files in any patch;
  port2 file list exact.
- **Static mode** (post-cleanup default): same classes asserted
  against the 4 patch files + verbatim quotes in this audit; prints
  its mode.
- **Seed** (`--seed`): flips `SEC07150`→`SEC07151` in a tmp INF copy
  (clone INF, else the wiring patch `+` SUBSYS line) → `inf-subsys`
  FAIL, exit 1; seed copy removed by the harness.

Recreate scratch (deleted at lane end):
```sh
mkdir -p tmp/phase-ukewinbuild
git clone --depth 1 https://github.com/MuxYang/uke-woa-repository tmp/phase-ukewinbuild/uke
git -C tmp/phase-ukewinbuild/uke checkout 7051f4a6b0376fd01fc9b2f9d90ec65c7d826060
git -C tmp/phase-ukewinbuild/uke apply $PWD/patches/uke-ufs-sm7150-port.patch
git -C tmp/phase-ukewinbuild/uke apply $PWD/patches/uke-ufs-sm7150-port2.patch
git -C tmp/phase-ukewinbuild/uke apply $PWD/patches/uke-wiring-fix.patch
python3 scripts/test-ukewinbuild.py
```
