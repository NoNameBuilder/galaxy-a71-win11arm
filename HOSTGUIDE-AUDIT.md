# HOSTGUIDE audit — WINDOWS-HOST-GUIDE.md consistency vs current repo

Lane HOSTGUIDE. Host-only read/grep, no edits to the guide, no device
ops, no git ops. Scratch only `tmp/phase-hostguide/` (deleted at lane
end). Deliverables: this file, `scripts/test-hostguide.py`,
`logs/phase-hostguide-*.log`.

CLAIMS=26
SEVERITY-COUNTS blocks-user=9 stale-harmless=4 ok=11 total=24

## Snapshot-or-absent cross-checks

| Source | State at audit start |
|---|---|
| `acpi/UKEWINBUILD-AUDIT.md` | present (toolchain, unsigned, no signtool) |
| UKEWINBUILD2 audit (any path) | **absent** — glob `**/*UKEWINBUILD2*` = 0 files, repo-wide grep `UKEWINBUILD2` = 0 hits; no newer uke toolchain record exists to supersede UKEWINBUILD |
| `acpi/TASWIN-AUDIT.md`, `acpi/TASADAPT-AUDIT.md`, `acpi/TASSTAGE-AUDIT.md` | present (fork `woa-miatoll/tas256X_win@f195c26…`, VS2022 17.9, staging spec) |
| `acpi/UKESTAGE-AUDIT.md` (not in guide source list) | present; supersedes guide §4 uke path (see R01) |
| `DSDTFIX-AUDIT.md` | present; merged8 candidate appended, stage sha `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39` |
| `scripts/stage-drivers.py` live | sha256 `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39` — matches DSDTFIX verbatim; allowlist line 630 carries tas256X_win + fingertips556a + uke_ufs exact paths; `DSDT_CANDIDATES` line 93 ends with `acpi/merged8/a71-merged8.dsl` |
| `vendor/drivers/uke_ufs/` | present, holds only `README-STAGING.txt` (0 INFs) |
| `vendor/drivers/tas256X_win/` | **absent** on disk (trio unbuilt; path is spec only) |
| `vendor/drivers/Storage/` | absent |
| `logs/phase-winhostspec-apply.log` | present; 16 `git apply` steps rc=0 (both canonical stacks) |

## 1. Claim inventory

Each build/sign/stage instruction in WINDOWS-HOST-GUIDE.md, with section refs.

| ID | Guide section (lines) | Claim / instruction |
|---|---|---|
| C01 | §1a (43-51, 55-57) | uke prerequisites: MSVC 14.51, WDK/SDK 10.0.26100, Python 3.11+; example toolset dir `14.51.36231`; `VERSION = '10.0.26100.0'` |
| C02 | §1a (56-68) | `UKE_MSVC_DIR` hard-fails if unset/not a dir; `UKE_WDK_ROOT` hard-fails if unset, expected subdirs `microsoft.windows.wdk.arm64/c` and `microsoft.windows.wdk.x64/c`; `UKE_SDK_DIR` default `C:\Program Files (x86)\Windows Kits\10`; tools by path Hostx64/arm64 cl/dumpbin, infverif, Inf2Cat; no MSBuild, no .vcxproj/.sln, no KMDF |
| C03 | §1a (70-81) | VS year/workloads not stated in uke files; INFERENCE install VS providing `14.51.36231` + WDK 10.0.26100.0, lane-spec minimum VS2022; which VS ships the toolset UNKNOWN; disk UNKNOWN |
| C04 | §2a (122-140) | Clone uke @`7051f4a6b0376fd01fc9b2f9d90ec65c7d826060`, apply stack port1 then port2 then wiring then gccbcr-fix2; do not substitute `uke-gccbcr-fix.patch` or `uke-buildfix.patch` |
| C05 | §2a (142-152) | Build: set `UKE_MSVC_DIR` / `UKE_WDK_ROOT` / optional `UKE_SDK_DIR`, `cd drivers\uke-ufs`, `python build.py` |
| C06 | §2a (154-175) | build.py runs x64 host test, ARM64 kernel cl with StorPort flags, dumpbin import assert `== ['storport.sys']`, infverif + Inf2Cat `/os:10_VB_ARM64`; outputs host test exe, `out/arm64/uke_ufs_unsigned.sys`, pkg trio `out/pkg/uke_ufs.sys/.inf/.cat`, manifest `'signing': 'unsigned'`; optional `--no-catalog` |
| C07 | §2a (177-183) | INF identity after stack: Class SCSIAdapter, `DriverVer = 12/11/2026,1.0.0.11`, `CatalogFile = uke_ufs.cat`, `PnpLockdown = 1`, models `ACPI\QCOM24A5` `:33`, SUBSYS_SEC07150 `:34`, REV_0001 `:35`, section `NTarm64.10.0...16299`; trio co-located |
| C08 | §1b (85-110) | tas: `VisualStudioVersion = 17.9.34622.214` (VS2022 17.9); both .vcxproj `PlatformToolset WindowsKernelModeDriver10.0`, `TargetVersion Windows10` (exact WDK number UNKNOWN), `DriverType KMDF`, `Universal`, ARM64 Debug/Release only, `DriverSign` sha256, `Inf2CatUseLocalTime=true`; no Python required |
| C09 | §1 (112-116) | One host serves both only if it satisfies both rows (uke MSVC 14.51.36231 + WDK 10.0.26100.0 + Python 3.11+, tas VS2022 17.9 toolset); whether one VS provides both UNKNOWN, verify both paths |
| C10 | §2b (187-204) | Clone tas @`f195c267f47cefc3c554bc14de00ee6f35b3f064`, apply stack draft then mono then ppc3 then defaults (MONO_LEFT, format 16,16; PPC3 gate-off; defaults NEGATIVE comment-only) |
| C11 | §2b (206-213) | Pre-build edit (build lane only): set INF `DriverVer` (both INFs ship empty `:7`), leave Models `ACPI\TAS256X` `:27`, `CatalogFile` `:6`, `PnpLockdown` `:8` verbatim, no SUBSYS qualifier; `$KMDFVERSION$` `:51` placeholder filled by WDK build, do not hand-edit |
| C12 | §2b (215-233) | Build command: no verbatim msbuild command exists in tas repo; standard form `msbuild tas256X_win.sln /p:Configuration=Release /p:Platform=ARM64` (or VS2022 GUI Release\|ARM64); sources Device.c+Driver.c+spb.c, INF tas256X_win.inf; solution also builds AudFilter, excluded from first-boot package |
| C13 | §2b (235-254) | Expected outputs by filename (no TargetName/OutDir override): `tas256X_win.sys`, `.inf`, `.cat`; optional AudFilter trio excluded; no coinstaller/DLL/firmware .bin; with PPC3 gated off test at low OS volume first |
| C14 | §3 (260-265) | uke signing facts: build.py never signs, no `signtool` call in `drivers/uke-ufs/` (grep NONE), output `uke_ufs_unsigned.sys`, manifest `'signing': 'unsigned'` (build.py:150); Inf2Cat catalog is not a signature; INF `PnpLockdown = 1`, no `SignMode` |
| C15 | §3 (266-269) | tas signing facts: `DriverSign` sha256 configured in both projects, no cert in repo, no `SignMode` in either INF, WDK emits `.cat` from `CatalogFile` at build time |
| C16 | §3 (270-276) | Production blocker both drivers: no production cert available; neither build is Secure-Boot-acceptable alone; signed .sys+.cat need user-supplied EV cert + attestation/WHQL for Win11 ARM64; do not ship unsigned expecting Secure Boot |
| C17 | §3 (278-295) | Test-signing procedure (general-knowledge): `signtool sign /fd sha256 /a /s My /n "<test-cert-name>"` on tas256X_win.sys, tas256X_win.cat, uke_ufs.sys, uke_ufs.cat; WDK DriverSign test-signs automatically when a test cert is configured |
| C18 | §3 (291-300) | `bcdedit /set testsigning on` on the test device only (never production), reboot, install; turning it off makes test-signed drivers unloadable |
| C19 | §4 (304-317) | Staging layout: stage-drivers.py stages only Moorea BSP tree, no uke handling, tas invisible to QCOM-only HWID parser; stage in `tmp/` first (fresh_tree refuses existing out outside tmp/), then `cp -a` into `vendor/drivers/`; exact sh stage commands given |
| C20 | §4 (310-314) | Run `--verify` BEFORE adding tas (EXTRA trap, TASSTAGE §3b) |
| C21 | §4 (323-330) | uke staging: trio in `vendor/drivers/Storage/UKEUFS/` (proposed path, no in-tree code defines it, exact subdir UNKNOWN); add `driver-manifest.json` entry by hand (stage-drivers will not generate one for uke); `QCOM24A5` is `NO-INF-INBOX-STORAGE`/`INBOX_HIDS` until trio lands there |
| C22 | §4 (331-342) | tas staging: trio exactly in `vendor/drivers/tas256X_win/` (lowercase .inf extension); PowerShell New-Item + Copy-Item `$out\tas256X_win.inf/.sys/.cat`, Get-ChildItem must list exactly the trio |
| C23 | §4 (344-352) | Patch-file references restated for both stacks; staged INFs never patched by stage-drivers.py (uke INF via port2/wiring before build; tas stack touches no INF) |
| C24 | §4 (354-362) | Image consumption: pass `--drivers-dir vendor/drivers` explicitly or production builder self-runs Moorea-only stage and packages are silently absent; ESP `::/A71DRV/` recursive + wim-stage inject to `FileRepository/<pkg>/` |
| C25 | §4 (364-365) | Validation: validate.py `drivers-present` — `vendor/drivers` exists and holds ≥1 `*.inf` |
| C26 | §5 (367-404) | Troubleshooting tokens verbatim: uke `UKE_MSVC_DIR must point to…` (:17), `UKE_WDK_ROOT must point to…` (:23), `Non-Storport imports found:` (:117), `Inf2Cat did not produce a non-empty uke_ufs.cat` (:137), subprocess exit then `SystemExit(res.returncode)` (:40); tas has no build script/custom tokens (MSB text UNKNOWN/host-dependent), empty DriverVer and `$KMDFVERSION$` are install-time preconditions; signing failures emit no project token |

## 2. Contradiction table

Claim → current truth → source audit verbatim. Severity: blocks-user /
stale-harmless / ok.

| ID | Claim (guide §) | Current truth | Source audit verbatim | Severity |
|---|---|---|---|---|
| R01 | C21 §4 uke trio in `vendor/drivers/Storage/UKEUFS/`, subdir UNKNOWN no code defines it | Superseded: canonical dir is `vendor/drivers/uke_ufs/` (present on disk, README-STAGING.txt only, 0 INFs); `Storage/` absent; wim-stage package name and stage verify allowlist both key on `uke_ufs/uke_ufs.inf`, never `Storage/UKEUFS/uke_ufs.inf` | UKESTAGE: "Subdir: `vendor/drivers/uke_ufs/`" and "This supersedes the UKEWINBUILD §4 *proposed* `Storage/UKEUFS/` path"; live stage-drivers.py:630 allowlist contains `"uke_ufs/uke_ufs.inf"` | blocks-user |
| R02 | C21 §4 add a driver-manifest.json entry for uke INF by hand if consistency required | No longer needed for `--verify`: exact-path allowlist EXTRA-IGNOREDs `uke_ufs/uke_ufs.inf` against Moorea-only manifest; hand entry harmless only if path corrected per R01 | UKEINT verdict row: fixture `uke_ufs/uke_ufs.inf` stub rc=0 `VERIFY PASS`, `EXTRA-IGNORED uke_ufs/uke_ufs.inf`, no bare EXTRA; stage-drivers.py:640 prints `(allowlisted tas256X_win/fingertips556a/uke_ufs)` | stale-harmless |
| R03 | C20 §4 verify BEFORE adding tas (EXTRA trap) | Trap defused: tas path allowlisted, post-trio `--verify vendor/drivers` rc=0 with `EXTRA-IGNORED tas256X_win/tas256X_win.inf`; guide order still safe but no longer required | TASWIMINT: fixture rc=0 `VERIFY PASS`, `EXTRA-IGNORED tas256X_win/tas256X_win.inf (allowlisted tas256X_win)`, no bare EXTRA; stage-drivers.py:630 first tuple entry `"tas256X_win/tas256X_win.inf"` | stale-harmless |
| R04 | C19 §4 stage-drivers.py has no uke handling | Half stale: `cmd_stage` still Moorea-only (true), but `cmd_verify` now has uke (and tas, fingertips) exact-path handling; reader following §4 over-hand-edits manifest per R02 | stage-drivers.py:623-640 allowlist comment "UKESTAGE: uke_ufs/uke_ufs.inf (ACPI\QCOM24A5) staged outside Moorea tree, Moorea manifest never lists it" and the exact-path tuple at :630 | stale-harmless |
| R05 | C03 §1a lane-spec minimum VS2022 for uke toolset `14.51.36231` | UKEWINBUILD records no VS year at all; guide itself marks which VS ships `14.51.36231` UNKNOWN. Installing VS2022 alone does not prove the toolset dir exists; build.py hard-fails without it. Binding requirement is the `UKE_MSVC_DIR` path only | UKEWINBUILD §3: "No Visual Studio year name, no `v143`, no `PlatformToolset` string exists in `drivers/uke-ufs/`… Any "VS2022" mapping is **not** in the project files and is not claimed here"; guide §1a: "Which VS release ships toolset `14.51.36231`: **UNKNOWN** from sources alone" | blocks-user |
| R06 | C02/C03 §1a WDK/SDK components (VS install) supply the uke paths | `UKE_WDK_ROOT` expects an extracted NuGet-style layout (`microsoft.windows.wdk.arm64/c` + `microsoft.windows.wdk.x64/c`), not the default `Windows Kits\10` MSI layout; guide never says where/how to obtain and extract that layout. §5 token text says "extracted WDK root" but §1 install list does not | UKEWINBUILD §3: "`UKE_WDK_ROOT` hard-fail if unset (:19-23) with expected subdirs `'microsoft.windows.wdk.arm64/c'` and `'microsoft.windows.wdk.x64/c'` (:20-21)"; guide §1a workload note is marked general-knowledge only | blocks-user |
| R07 | C04 §2a `git clone --depth 1` then `git -C uke-woa-repository checkout 7051f4a6…` | Shallow depth-1 clone fetches only the tip commit; checkout of a pinned SHA fails (invalid object/reference is not a tree) once upstream tip moves past 7051f4a6. No fetch-by-SHA step given. Contrast C10 tas full clone (no `--depth`), which works | Guide §2a lines 126-127 (the command itself); UKEWINBUILD recreate block used the same form when tip was the pinned commit | blocks-user |
| R08 | C04/C10 §2 patch applies use literal `<galaxy-a71-win11arm>\patches\…` | Angle-bracket placeholder is not a valid path as written; no variable or absolute-path instruction is given anywhere in §2, so copy-paste PowerShell fails path-not-found on both stacks | Guide §2a lines 128-131 and §2b lines 193-196 (verbatim placeholder form) | blocks-user |
| R09 | C12 §2b bare `msbuild tas256X_win.sln …` in plain PowerShell | `msbuild` is not on PATH outside a VS Developer Prompt (or full-path invocation); guide never opens the Developer Prompt, sets PATH, or gives the VS2022 MSBuild.exe path. Same gap applies to `signtool` in §3 | Guide §2b lines 222-227 (bare command, general-knowledge marked); TASADAPT build spec names VS2022 17.9 + WDK 10.0 but no PATH setup | blocks-user |
| R10 | C17 §3 signtool test-sign block (sys then cat, both drivers) | Incomplete and order-wrong as a standalone procedure: (a) no test-cert creation command (New-SelfSignedCertificate absent) and no trust/import step on the test device, yet `/s My /n` requires the cert to pre-exist; (b) `signtool.exe` PATH unstated; (c) signing `.sys` after build.py/Inf2Cat already generated `.cat` breaks the catalog hash binding — cat must be regenerated after sys signing (uke), then cat signed; for tas the WDK DriverSign order already does this, manual re-sign of .sys breaks it; (d) no `signtool verify` step | UKEWINBUILD §3 Signing: "Signed `.sys` + signed `.cat` (for test-signing or Secure Boot) require a user-supplied cert and `signtool sign` steps outside build.py — not run, not claimable here"; TASSTAGE §4: "WDK test-signing (VS creates/uses a test cert; `signtool` signs `.sys`+`.cat`) + `bcdedit /set testsigning on`" | blocks-user |
| R11 | C22 §4 PowerShell `Copy-Item $out\tas256X_win.inf …` | `$out` is never assigned in the guide; the TASSTAGE spec it was copied from defines it ("from build output dir `$out` = dir holding the trio"), guide dropped the definition, so the block fails as written | TASSTAGE §4: "Windows host (PowerShell, from build output dir `$out` = dir holding the trio after step above)"; guide §4 lines 337-341 use `$out` with no assignment | blocks-user |
| R12 | C19/C22 §4 single staging flow mixing `sh` block then PowerShell block | Two hosts conflated: first block is Linux (`cp -a`, `mkdir -p`, `python3`), second is Windows PowerShell with repo-relative `vendor\drivers\…` paths; no step transfers the Windows-built trio back to the Linux staging host, and no Windows clone of the galaxy repo itself is ever instructed (§2 placeholders assume it). Impossible as one continuous Windows-host flow as written | Guide §4 lines 310-317 (sh block) vs lines 336-342 (PowerShell block); TASSTAGE §4 separates "Copy commands — Windows host" from "Copy commands — Linux staging (after Moorea stage)" | blocks-user |
| R13 | C19 §4 stage command has no `--dsdt` argument | Works today: DSDT_CANDIDATES now ends with merged8 (appended last by DSDTFIX, perfect2 > merged > merged8 preference preserved), merged8 file present on disk, live stage sha matches DSDTFIX record exactly. Pre-DSDTFIX this command failed; guide does not mention merged8 at all | DSDTFIX verdict: "merged8 added to `DSDT_CANDIDATES`… default (no `--dsdt`) staging now selects `acpi/merged8/a71-merged8.dsl`"; stage-drivers.py:93 `DSDT_CANDIDATES = […, "acpi/merged8/a71-merged8.dsl"]`; sha `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39` | ok |
| R14 | C01/C02/C05/C06/C14 uke toolchain versions, env hard-fails, unsigned output, no signtool in build.py | Matches UKEWINBUILD verbatim quotes exactly (MSVC 14.51 / `14.51.36231`, WDK/SDK `10.0.26100.0`, Python 3.11+, `VERSION`, env tokens, subdirs, unsigned sys, manifest unsigned, signtool NONE). UKEWINBUILD2 absent, so no newer record supersedes these strings | UKEWINBUILD §3 README block verbatim "Prerequisites: MSVC 14.51, WDK/SDK 10.0.26100, Python 3.11+."; §3 Signing: "build.py: signtool-invocation: NONE (no `signtool` call); output `uke_ufs_unsigned.sys`, manifest `'signing': 'unsigned'`" | ok |
| R15 | C08/C10/C11/C12/C13 tas fork, toolset, stack, pre-build DriverVer, outputs | Matches TASWIN/TASADAPT/TASSTAGE: `woa-miatoll/tas256X_win@f195c267f47cefc3c554bc14de00ee6f35b3f064`, VS2022 17.9 (`17.9.34622.214` sln header), `WindowsKernelModeDriver10.0`, ARM64 only, DriverSign sha256, stack draft→mono→ppc3→defaults, empty DriverVer `:7`, `$KMDFVERSION$` `:51`, no TargetName/OutDir, trio filenames | TASADAPT build spec: "`VisualStudioVersion = 17.9.34622.214` → **Visual Studio 2022 17.9**; … `PlatformToolset WindowsKernelModeDriver10.0`, `TargetVersion Windows10`"; TASSTAGE §1a trio table with INF `:17` SourceDisksFiles verbatim | ok |
| R16 | C22 §4 tas canonical path `vendor/drivers/tas256X_win/` | Path spec matches TASSTAGE §3a and the live allowlist token exactly; directory absent on disk today is consistent (trio unbuilt, guide phrasing is imperative future staging, not an existence claim). Lowercase `.inf` warning matches validate/build.sh case-sensitive glob | TASSTAGE §3a: "**`vendor/drivers/tas256X_win/`** containing exactly `tas256X_win.inf` + `tas256X_win.sys` + `tas256X_win.cat`"; validate.py/build.sh case-sensitive `*.inf` per TASSTAGE §3a table | ok |
| R17 | C24 §4 `--drivers-dir` trap (omit it and packages silently absent) | Still true against live builder: `--drivers-dir`/`DRIVERS_DIR` used as-is, else builder self-runs stage-drivers.py (Moorea-only) into its work staging | make-production-image.py:351-352 `--drivers-dir`/`DRIVERS_DIR` branch; TASSTAGE §3a: "**Trap:** without `--drivers-dir`, builder self-runs `stage-drivers.py`… tas **silently absent**" | ok |
| R18 | C06/C07 §2a uke outputs table and INF identity | Matches UKEWINBUILD §2/§4: unsigned ARM64 sys path, pkg trio paths, manifest signing token, Class SCSIAdapter, `DriverVer = 12/11/2026,1.0.0.11`, CatalogFile, PnpLockdown, SUBSYS_SEC07150 `:34` + REV_0001 `:35` + plain `:33`, NTarm64 section | UKEWINBUILD §2 table: INF publish row "`uke_ufs.inf`, `CatalogFile = uke_ufs.cat`, `PnpLockdown = 1`, Class `SCSIAdapter`, `DriverVer = 12/11/2026,1.0.0.11`"; §4 outputs table rows verbatim | ok |
| R19 | C04/C10/C23 canonical patch stacks and exclusions | Both stacks rc=0 proven; uke order port1→port2→wiring→gccbcr-fix2 with old `uke-gccbcr-fix.patch` sibling conflict and comment-only `uke-buildfix.patch` exclusion correct; tas order draft→mono→ppc3→defaults correct | `logs/phase-winhostspec-apply.log` lines 1-31 (16 apply steps rc=0); UKEREBASE: "`patches/uke-gccbcr-fix2.patch` supersedes `patches/uke-gccbcr-fix.patch` in the combined stack" and buildfix "NEGATIVE, comment-only… "Do not git-apply this file"" | ok |
| R20 | C16 §3 production signing blocker (EV cert + attestation/WHQL, no unsigned Secure Boot shipping) | Matches both driver audits; no cert exists in repo/host records | TASADAPT: "Production path would need an EV code-signing cert + attestation/WHQL for Win11 ARM64 — out of scope for this community driver; do not ship unsigned `.sys` expecting Secure Boot acceptance"; UKEWINBUILD §3 same blocker | ok |
| R21 | C26 §5 troubleshooting tokens (uke verbatim; tas no custom tokens) | Uke tokens match build.py quotes pinned in UKEWINBUILD §3; tas "no build script, no custom error strings" matches TASADAPT (MSBuild project only); guide marks MSB text UNKNOWN/general-knowledge, which no audit contradicts | UKEWINBUILD §3 build.py pinned tokens (`:15-24` env hard-fails, `:117` import assert); TASADAPT: driver compiles from .vcxproj only, no build script token exists | ok |
| R22 | Preamble source list (lines 12-23) | Stale: lists UKEWINBUILD/UKEREBASE/TASADAPT/TASSTAGE/Q6AFE/PPC3/TASDEFAULTS + stage-drivers.py, but omits the lanes that supersede §4/DSDT defaults (UKESTAGE, UKEINT, TASWIMINT/TASWIMFIX, DSDTFIX). This omission is the root cause of R01-R04 going stale in the guide | UKESTAGE verdict lines (uke_ufs supersession) and DSDTFIX verdict (merged8 candidate) exist in-tree but appear nowhere in guide lines 12-23 | stale-harmless |
| R23 | C09 §1 combined-host UNKNOWN hedge (both toolchains, verify paths) | Hedge itself is correct and matches audits: tas pins VS2022 17.9-family + `WindowsKernelModeDriver10.0`, uke pins a toolset *directory* path; guide explicitly refuses to claim one install covers both. (The VS2022-specific wording inside that hedge is the R05 problem, not this row) | Guide §1 lines 112-116: "Whether one VS install provides both toolsets: **UNKNOWN** from sources — verify both paths exist before building"; TASADAPT VS2022 17.9 spec vs UKEWINBUILD directory-path spec | ok |
| R24 | C25 §4 validate.py `drivers-present` (dir + ≥1 `*.inf`) | Matches live validator and build.sh; guide retains the lowercase-extension caution for tas | TASSTAGE §3a table: "`scripts/validate.py:53-57` + `build.sh:14-16` … pass iff dir exists and ≥1 `*.inf` found — case-sensitive extension"; guide §4 lines 364-365 same rule | ok |

## 3. Windows-side gaps (impossible or incomplete as written)

- G1 (R10, §3): signtool commands exist, but the test certificate they
  reference (`/s My /n "<test-cert-name>"`) is never created
  (no `New-SelfSignedCertificate`), never imported/trusted on the
  test device, and `signtool.exe` PATH (WDK bin dir) is never given.
  `/a` combined with `/n` is redundant. No `signtool verify` check.
- G2 (R10, §3): signing order breaks catalogs. build.py already ran
  Inf2Cat over the unsigned .sys; signing uke_ufs.sys afterwards
  invalidates uke_ufs.cat hash binding. Correct order: sign .sys,
  regenerate .cat (Inf2Cat), sign .cat. For tas, WDK DriverSign
  already signs in the right order at build time; manual .sys
  re-signing after the build breaks tas256X_win.cat the same way.
- G3 (R10/C18, §3): `bcdedit /set testsigning on` needs elevation
  (admin PowerShell) and, on Secure Boot machines, Secure Boot
  disabled; guide states neither. Reboot step is noted only as a
  comment.
- G4 (R09, §2b/§3): bare `msbuild` and `signtool` assume PATH entries
  that plain PowerShell does not have; no Developer Prompt, vcvars,
  or full-path VS2022\…\MSBuild.exe / Windows Kits\10\bin\…\signtool.exe
  form is given. `python` (not python3) is correctly used for uke
  in §2a, but PATH presence is still assumed unstated.
- G5 (R06, §1a): no acquisition step for the extracted WDK NuGet
  layout (`microsoft.windows.wdk.arm64/c` + `.x64/c` under
  `UKE_WDK_ROOT`). "Install WDK" per §1 inference yields the Kits
  layout, which build.py rejects under the §5 root token.
- G6 (R05, §1a): "VS2022 minimum" can send the user to install a VS
  that does not contain `14.51.36231`; combined with C09 the guide
  needs one instruction: locate/create the exact toolset directory
  first (any VS year that ships it), set `UKE_MSVC_DIR`, verify with
  `Test-Path`, only then build.
- G7 (R07/R08, §2): uke shallow-clone checkout can fail once tip
  moves; both stacks' patch paths are literal `<galaxy-a71-win11arm>`
  placeholders; the galaxy repo clone on Windows itself is never
  instructed (no clone URL/path for the project repo, cwd assumed).
- G8 (R11/R12, §4): `$out` undefined in the PowerShell tas copy
  block; sh and PowerShell blocks are interleaved with no
  Windows→Linux transfer step for the built trios and no stated
  cwd (repo root) on either host.
- G9 (C08/C12, §1b/§2b): exact WDK build number for tas toolset
  `WindowsKernelModeDriver10.0` is UNKNOWN in-repo (guide says so,
  ok), but the guide never warns that a newer VS2022 (post-17.9)
  may prompt to retarget the legacy ToolsVersion 12.0 sln, nor which
  WDK servicing version to pick. Minor; recorded, not a contradiction.

Wrong-version-string check requested in the lane spec: **none
found**. Guide WDK string `10.0.26100.0` and MSVC `14.51` /
`14.51.36231` match UKEWINBUILD verbatim; UKEWINBUILD2 is absent so
there is no competing record. Tas `17.9.34622.214` matches
TASADAPT/TASSTAGE verbatim.

## 4. Fix spec for follow-up lane (exact old → new, no edits this lane)

F1 (R01, §4 lines 323-330) uke staging path + manifest sentence:

```diff
-- uke: `vendor/drivers/Storage/UKEUFS/` holding `uke_ufs.inf` +
-  `uke_ufs.sys` + `uke_ufs.cat` (subdir name `Storage/UKEUFS/` is the
-  UKEWINBUILD-AUDIT §4 proposed path — **no in-tree code defines it**;
-  exact subdir is UNKNOWN until an integrator defines it). Add a
-  `driver-manifest.json` entry for the INF by hand (stage-drivers.py
-  will not generate one for uke) if manifest-tree consistency is
-  required. `QCOM24A5` is `NO-INF-INBOX-STORAGE`/`INBOX_HIDS` in
-  stage-drivers.py until this trio lands there.
+- uke: `vendor/drivers/uke_ufs/` holding `uke_ufs.inf` +
+  `uke_ufs.sys` + `uke_ufs.cat` (subdir defined by UKESTAGE-AUDIT;
+  placeholder `vendor/drivers/uke_ufs/README-STAGING.txt` present).
+  No hand manifest entry needed: `--verify` EXTRA-IGNOREDs the exact
+  path `uke_ufs/uke_ufs.inf` (stage-drivers.py allowlist).
+  `QCOM24A5` checklist verdict stays `NO-INF-INBOX-STORAGE` until
+  the trio lands there.
```

F2 (R02/R03/R04, §4 lines 304-314) stage/verify wording:

```diff
-Project layout (`vendor/drivers`): `scripts/stage-drivers.py` stages
-**only** the Moorea BSP tree — it has no uke handling and tas is
-invisible to its QCOM-only HWID parser (TASSTAGE §3b; no filter drop,
-no code change).
+Project layout (`vendor/drivers`): `scripts/stage-drivers.py`
+`cmd_stage` stages **only** the Moorea BSP tree — no uke/tas input;
+tas is invisible to its QCOM-only HWID parser (TASSTAGE §3b; no
+filter drop, no code change). `cmd_verify` allowlists the exact
+third-party INF paths `tas256X_win/tas256X_win.inf`,
+`uke_ufs/uke_ufs.inf`, `fingertips556a/FingerTipS556A.inf`
+(EXTRA-IGNORED), so `--verify` may run before or after adding
+those trios.
```

and in the sh block replace comment `# verify BEFORE adding tas (EXTRA trap, TASSTAGE §3b)` with `# verify Moorea tree (tas/uke trios are allowlisted EXTRA-IGNORED)`.

```diff
-    --manifest out/driver-manifest.json        # verify BEFORE adding tas (EXTRA trap, TASSTAGE §3b)
+    --manifest out/driver-manifest.json        # verify Moorea tree (allowlisted trios EXTRA-IGNORED)
```

F3 (R05, §1a lines 70-81) remove VS2022 minimum for uke:

```diff
-ARM64 (Hostx64/arm64 cross) compiler tools enabled — lane-spec
-minimum: VS2022 + WDK `10.0.26100.0`. Which VS release ships toolset
-`14.51.36231`: **UNKNOWN** from sources alone; the binding requirement
-is the toolset directory path itself (`UKE_MSVC_DIR`), not the VS year
-name.
+ARM64 (Hostx64/arm64 cross) compiler tools enabled. Which VS release
+ships toolset `14.51.36231`: **UNKNOWN** from sources alone (do NOT
+assume VS2022 provides it — UKEWINBUILD-AUDIT §3 claims no VS year);
+the binding requirement is the toolset directory path itself
+(`UKE_MSVC_DIR`). Verify first:
+`Test-Path "$env:UKE_MSVC_DIR\Hostx64\arm64\cl.exe"` must be `True`.
```

F4 (R06, §1a lines 79-80) WDK acquisition for uke:

```diff
-Workload names: **UNKNOWN** in uke sources (general-knowledge:
-"C++ Desktop development" + WDK/SDK components supply these paths).
+Workload names: **UNKNOWN** in uke sources. `UKE_WDK_ROOT` must be an
+*extracted* WDK toolchain root containing
+`microsoft.windows.wdk.arm64/c` + `microsoft.windows.wdk.x64/c`
+(NuGet layout, build.py:20-21) — a default `Windows Kits\10` MSI
+install alone does NOT satisfy it. Obtain/extract that layout and
+verify both subdirs exist before building. (tas §1b instead uses
+the VS-installed `WindowsKernelModeDriver10.0` toolset.)
```

F5 (R07, §2a lines 126-127) uke clone fetch-by-SHA:

```diff
-git clone --depth 1 https://github.com/MuxYang/uke-woa-repository
-git -C uke-woa-repository checkout 7051f4a6b0376fd01fc9b2f9d90ec65c7d826060
+git clone https://github.com/MuxYang/uke-woa-repository
+git -C uke-woa-repository checkout 7051f4a6b0376fd01fc9b2f9d90ec65c7d826060
+# shallow alternative: git clone --depth 1 … then
+# git -C uke-woa-repository fetch --depth 1 origin 7051f4a6b0376fd01fc9b2f9d90ec65c7d826060
+# git -C uke-woa-repository checkout FETCH_HEAD
```

F6 (R08, §2a/§2b patch lines) define the repo path once per block:

```diff
 ```powershell
+$repo = "<absolute path to your galaxy-a71-win11arm clone>"  # e.g. C:\src\galaxy-a71-win11arm
 git clone --depth 1 https://github.com/MuxYang/uke-woa-repository
 ```
 
-then each `git -C uke-woa-repository apply <galaxy-a71-win11arm>\patches\…` line
+then each `git -C uke-woa-repository apply $repo\patches\…` line
 (same `$repo` substitution in the §2b tas block).
```

Exact per-line replacements: `<galaxy-a71-win11arm>\patches\uke-ufs-sm7150-port.patch` → `$repo\patches\uke-ufs-sm7150-port.patch`, and likewise for `uke-ufs-sm7150-port2.patch`, `uke-wiring-fix.patch`, `uke-gccbcr-fix2.patch`, `tas256x-adapt-draft.patch`, `tas256x-mono-fix.patch`, `tas256x-ppc3-fix.patch`, `tas256x-defaults-fix.patch`.

F7 (R09/G4, §2b lines 222-227) msbuild invocation context:

```diff
 ```powershell
-msbuild tas256X_win.sln /p:Configuration=Release /p:Platform=ARM64
+# Run inside a "Developer Command Prompt for VS 2022" (puts msbuild
+# on PATH), OR call it by full path:
+& "C:\Program Files\Microsoft Visual Studio\2022\<edition>\MSBuild\Current\Bin\MSBuild.exe" `
+  tas256X_win.sln /p:Configuration=Release /p:Platform=ARM64
 ```
```

F8 (R10/G1-G3, §3 lines 283-295) complete test-sign procedure. Replace the whole signtool block with:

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

F9 (R11, §4 lines 336-342) define `$out`:

```diff
 ```powershell
+$out = "<dir holding tas256X_win.inf/.sys/.cat from the WDK build>"  # e.g. tas256X_win\x64\Release or ARM64\Release — find by filename
 New-Item -ItemType Directory -Force vendor\drivers\tas256X_win | Out-Null
```

F10 (R12, §4) split hosts explicitly. Insert before the sh block:

```text
Staging runs on the Linux host (Moorea stage, §4a); the Windows
build host (§4b, PowerShell block below) returns the built trios
to the Linux host first (copy/transfer them into the repo tree),
then §4a copies them under vendor/drivers/. Run each block with
cwd = galaxy-a71-win11arm repo root on its own host.
```

F11 (R22, preamble lines 20-23) extend source list:

```diff
 - Project: `acpi/UKEWINBUILD-AUDIT.md`, `acpi/UKEREBASE-AUDIT.md`,
-  `acpi/TASADAPT-AUDIT.md`, `acpi/TASSTAGE-AUDIT.md`,
-  `acpi/Q6AFE-AUDIT.md`, `acpi/PPC3-AUDIT.md`,
-  `acpi/TASDEFAULTS-AUDIT.md`, `scripts/stage-drivers.py`.
+  `acpi/TASADAPT-AUDIT.md`, `acpi/TASSTAGE-AUDIT.md`,
+  `acpi/Q6AFE-AUDIT.md`, `acpi/PPC3-AUDIT.md`,
+  `acpi/TASDEFAULTS-AUDIT.md`, `acpi/UKESTAGE-AUDIT.md`,
+  `acpi/UKEINT-AUDIT.md`, `acpi/TASWIMINT-AUDIT.md`,
+  `DSDTFIX-AUDIT.md`, `scripts/stage-drivers.py`.
+  (No UKEWINBUILD2 audit exists in-tree at guide time; uke strings
+  above are UKEWINBUILD §3 verbatim.)
```

F12 (R13, §4 lines 311-312) make DSDT selection explicit (robust
even if candidate list changes):

```diff
-python3 scripts/stage-drivers.py --src tmp/phase-drivers2/moorea-pristine \
+python3 scripts/stage-drivers.py --src tmp/phase-drivers2/moorea-pristine \
+    --dsdt acpi/merged8/a71-merged8.dsl \
```

## 5. Harness

`scripts/test-hostguide.py` (stdlib only):

- Static (post-cleanup default): parses this audit's claim rows
  (`| C…`) and contradiction rows (`| R…`), recomputes severity
  counts and compares with the declared `SEVERITY-COUNTS` /
  `CLAIMS=` lines; asserts live stage-drivers sha256
  `7b45ef9c…`, allowlist tokens, merged8 candidate, vendor layout
  (uke_ufs README-only, tas256X_win absent, Storage absent), and
  guide tokens (`14.51.36231`, `10.0.26100.0`, `17.9.34622.214`,
  `WindowsKernelModeDriver10.0`, `Storage/UKEUFS` still present in
  guide = the R01 claim under audit).
- Seed (`--seed`): copies this audit into
  `tmp/phase-hostguide/seed-audit.md`, flips the first
  `blocks-user` severity cell to `ok` in the copy, re-runs the
  severity-count check on the copy → must FAIL (exit 1); copy and
  scratch dir removed by the harness.
- Default mode also runs the same flip in-memory and asserts the
  detector catches it.

Logs: `logs/phase-hostguide-{evidence,harness,seed,harness-postcleanup}.log`.
