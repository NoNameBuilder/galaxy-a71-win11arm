# UKEBUILD audit — UKE UFS port1+port2 apply + build-readiness (host-only)

Lane UKEBUILD. Scratch `tmp/phase-ukebuild/` only (clone deleted at lane
end, verified empty). No device touched. **No Windows build performed or
claimed: no MSVC/WDK on this Linux host.** Deliverables:
`acpi/UKEBUILD-AUDIT.md` (this), `patches/uke-buildfix.patch` (NEGATIVE),
`scripts/test-ukebuild.py`, `logs/phase-ukebuild-*.log`.

## Sources

- `patches/uke-ufs-sm7150-port.patch` (port1, 387 lines, 6 files)
- `patches/uke-ufs-sm7150-port2.patch` (port2, 431 lines, 3 files, stacked)
- Source: `https://github.com/MuxYang/uke-woa-repository` @
  `7051f4a6b0376fd01fc9b2f9d90ec65c7d826060` (URL+commit from both patch
  headers; shallow clone rc=0, `logs/phase-ukebuild-clone.log`). No local
  uke tree existed under `/home/signalss/a71` or project `tmp/`.
- `acpi/UKEPORT2-AUDIT.md` (exact UKE audit filename; no `UKE-AUDIT*.md` /
  UKE rows in `INVENTORY.md` — INVENTORY:73-74 only covers Moorea
  `SUBSYS_IDP07150/QRD07150` + "A71 SUBSYS not present — INF edit needed"
  for the WLAN-class INF, not UFS). `FD10-REPORT.md` env note irrelevant
  here (DXE-heap firmware lane).

## Apply results (own tmp clone, stacked order)

| Step | rc | Result |
|---|---|---|
| `git apply --check` port1 | 0 | 6/6 files clean |
| `git apply` port1 | 0 | applied cleanly, no fuzz/reject |
| `git apply --check` port2 (on port1) | 0 | 3/3 files clean |
| `git apply` port2 | 0 | applied cleanly, no fuzz/reject |

Hunks/context failures: **none**. Log: `logs/phase-ukebuild-apply.log`.
Overlap: port2 re-touches port1 files `uke_ufs_hw.h` + `uke_ufs_hwinit.c`
(stacked context) — zero conflict in stacked order; `uke_ufs.inf` is
port2-only. (Port2 alone on pristine source is not a supported order.)

Files changed (port1+port2 combined, `git diff --stat`):
`src/uke_ufs.h`, `src/uke_ufs_codec.c`, `src/uke_ufs_codec.h`,
`src/uke_ufs_hw.h` (+134), `src/uke_ufs_hwinit.c` (+371),
`src/uke_ufs_storport.c`, `uke_ufs.inf` — 7 files, +489/−40.

## Constant checklist (post-patch tree)

| # | Item | Verdict | Evidence (patched tree) |
|---|---|---|---|
| C1 | W7 lanes=1 | **PASS** | `uke_ufs_hw.h:110` `UFS_SM7150_LANES 1u`; runtime force `uke_ufs_hwinit.c:900` `NumLanes = 1u` (INF default 2 overridden pre-V4) |
| C2 | W7 HS-G3 | **PASS** | `uke_ufs_hw.h:111` `UFS_SM7150_MAX_GEAR_HS_G3 3u`; gear clamp `uke_ufs_hwinit.c:630` (`HwMajor<4 && targetGear>3`) |
| C3 | W7 BCR `0x77000` | **PASS (const) / FAIL (mechanism)** | define `uke_ufs_hw.h:132` `0x77000u` present but **unused** (grep: hw.h only) — outside 0x14000 BAR, GCC programming TODO-note only (`hwinit.c:760-761,911`) |
| C4 | W7 GDSC `0x77004` | **PASS (const) / FAIL (mechanism)** | define `uke_ufs_hw.h:133` `0x77004u`, likewise unused/TODO-note (`hwinit.c:761`) |
| C5 | W7 PHY table | **PASS** | `UkeUfsSm7150PhyCal[]` 63 entries, `UkeUfsSm7150PhyPowerUp` (`hwinit.c:675ff`); harness recounts 63 live |
| C6 | W8 TLMM119 | **PASS (const)** | `uke_ufs_hw.h:138` `DEVICE_RESET_TLMM_PIN 119u`, ACTIVE_LOW comment |
| C7 | W8 pulse 10–15µs | **PASS (const) / FAIL (mechanism)** | `hw.h:139-140` `PULSE_MIN_US 10u` / `MAX_US 15u` (+suspend 10000/11000); pulse not driven — `UkeUfsSm7150DeviceResetPulse` stub `return FALSE` (`hwinit.c:870-873`), no-op call `:1045` |
| C8 | W10 ICE v3 major | **PASS** | `hw.h:157` `UFS_QCOM_ICE_EXPECTED_MAJOR 3u`, mask/shift `:155-156`, VERSION check `hwinit.c:832-834` |
| C9 | W10 ICE sequence | **PASS** | `UkeUfsSm7150IceEnable` (`hwinit.c:808`): CCAP gate, FUSE clear, `ADVANCED_CONTROL |=0x7000` then `\|=0x0D807100` (`hw.h:162-163`) + BIST poll |
| C10 | W10 hw>=5 allocator excluded | **PASS** | No `ICE_CONFIG 0x260C` / `ICE_NUM_CORE 0x2664` define or write; tokens appear only in exclusion comment (`hwinit.c:805-806`) |
| C11 | INF `SUBSYS_SEC07150` model line | **FAIL (absent)** | `uke_ufs.inf:32-33` only `ACPI\UKE0001` + plain `ACPI\QCOM24A5`; grep SEC07150/SUBSYS in patched INF = 0 |
| C12 | INF `_REV_0001` model line | **FAIL (absent)** | No `REV_0001` token in INF (0 hits); UFS0 in `acpi/merged7/a71-merged7.dsl:432-456` has `_HID QCOM24A5`, `_SUB` alias→PSUB `SEC07150`, no `_HRV` asserted |

**Constants: 10/12 PASS** (C11+C12 FAIL). Mechanism caveats inside C3/C4/C7
do not change the constant count but block calling W7/W8 "done":
GCC BCR/GDSC never programmed, TLMM pulse never driven.
DSDT divergence vs port2 stub comment: merged7 UFS0 **already** has
`GpioIo … {119}` + `_DEP {PEP0, GIO0}` — ACPI side present in merged7,
driver stub still returns FALSE, so pulse remains undriven regardless.

## Build spec (Windows host only — NOT run here)

Recipe = upstream `drivers/uke-ufs/build.py` (verified in clone):

1. Windows host: Visual Studio 2022, MSVC v143 toolset + WDK/SDK
   `10.0.26100.0` ARM64. Env `UKE_MSVC_DIR` (toolset dir) and
   `UKE_WDK_ROOT` (extracted WDK root) — `build.py:15-24` hard-fails
   without them; `VERSION='10.0.26100.0'`; `UKE_SDK_DIR` optional.
2. Pristine clone @`7051f4a…` → `git apply port1` → `git apply port2`.
3. `drivers/uke-ufs`: `python build.py` — x64 host test
   (`Hostx64/x64 cl.exe`, `tests/uke_ufs_host_test.c`+`uke_ufs_codec.c`),
   then ARM64 `/kernel /D_ARM64_` build of 3 `.c` files
   (`Hostx64/arm64`) → `out/arm64/uke_ufs_unsigned.sys`; dumpbin imports
   asserted == `['storport.sys']`.
4. Packaging: InfVerif + Inf2Cat `/os:10_VB_ARM64` → `uke_ufs.cat`.
   **Regenerate catalog after port2** — W14 INF text changed; never
   reuse a stale `.cat`.
5. Signing caveat: output is **unsigned** (`signing: unsigned` in
   manifest). Dev test needs test-signing (`signtool sign /fd SHA256`,
   re-cat, testsigning on); Secure Boot needs production code-signing
   cert + signed catalog. Unsigned output proves nothing about boot.

**Missing on this host (proven):** no `cl.exe` (x64/arm64), no `infverif`,
no `Inf2Cat`, no `signtool` (`which` all empty); `UKE_MSVC_DIR`,
`UKE_WDK_ROOT`, `UKE_SDK_DIR` all unset. No `.sys`/`.cat` produced.

## Integration verdict

- No Moorea `UfsUcode.inf` exists in this repo (0 hits project-wide) and
  INVENTORY/`DRIVERS-AUDIT.md` record **no BSP INF at all for UFS0
  `QCOM24A5`** ("NO-INF-INBOX-STORAGE"). So uke has **no incumbent to
  displace**: signed `uke_ufs.sys`+`uke_ufs.inf`+`uke_ufs.cat` injected
  into the Windows image driver store is the sole UFS0 candidate.
- Plain `ACPI\QCOM24A5` matches UFS0 `_HID` as compatible ID despite
  `_SUB=SEC07150` (PSUB alias) — bind viable, but C11/C12 mean no
  A71-specific (`SUBSYS_SEC07150`/`REV_0001`) ranking is claimed. If a
  future Moorea UfsUcode INF adds
  `ACPI\VEN_QCOM&DEV_24A5&SUBSYS_SEC07150`, it would outrank uke's
  plain line — undecidable from this repo, no such file present.
- Prerequisites before image integration: Windows ARM64 build (above),
  signed catalog, device arbiter for PHY-cal/PCS-poll with GCC clocks
  untouched (C3/C4), ICE boot-LUN key state (C9), TLMM119 pulse driver
  (C7 — stub today). **Not build-ready for boot claim; source-apply-ready.**

## Buildfix patch

`patches/uke-buildfix.patch` = **NEGATIVE, comment-only** (no diff).
No apply defect exists (both rc=0 stacked), so no POSITIVE fix is
proven. INF SEC07150/REV gap and W7/W8 mechanisms are feature/device
work, deliberately not smuggled into a "buildfix".

## Harness

`python3 scripts/test-ukebuild.py` (stdlib): live mode re-reads patched
clone (20 checks: BCR/GDSC/TLMM119/ICE tokens in patch text + patched
sources, PHY recount=63, allocator exclusion, INF plain-only); static
fallback mode (clone absent) asserts embedded tokens in patch text and
prints its mode. `--seed` mutates BCR `0x77000u→0x77001u` in a tmp copy
→ `W7-BCR-0x77000` FAIL.

- Live: `logs/phase-ukebuild-harness.log` → PASS 20/20
- Seed: `logs/phase-ukebuild-seed.log` → RESULT FAIL (1 check), exit 1
- Post-cleanup static: re-run after clone deletion → PASS (see log)

Recreate scratch (deleted at lane end):
```sh
mkdir -p tmp/phase-ukebuild
git clone --depth 1 https://github.com/MuxYang/uke-woa-repository tmp/phase-ukebuild/uke
git -C tmp/phase-ukebuild/uke checkout 7051f4a6b0376fd01fc9b2f9d90ec65c7d826060
git -C tmp/phase-ukebuild/uke apply $PWD/patches/uke-ufs-sm7150-port.patch    # use absolute paths
git -C tmp/phase-ukebuild/uke apply $PWD/patches/uke-ufs-sm7150-port2.patch
```
