# Moorea driver staging audit — Galaxy A71 (host-side only)

Reproducible staging of the patched Moorea SM7150 WOA drivers for a
future Windows image. No device touched, no image built, no ISO present
(staging is host prep only). Tooling: `scripts/stage-drivers.py`
(stdlib only), harness `scripts/test-driver-staging.py`, kept artifacts
`out/driver-manifest.json` + `logs/phase-drivers-*.log`. Scratch clones
under `tmp/phase-drivers/` are deleted at lane end; re-running the
stager re-clones shallow at the pinned commit.

## Sources (exact)

- BSP: `Project-Aloha/windows_silicon_qcom_moorea@3a2f39bc612f648c1e12c6dfa38821229b0e95c7`
  (RESEARCH.md), cloned into `tmp/phase-drivers/moorea-pristine`
  (`logs/phase-drivers-clone.log`).
- Patches applied, in order: `patches/moorea-a71-subsys.patch` (BT/WLAN/
  Graphics `SUBSYS_SEC07150`), `patches/moorea-amss-subsys.patch`
  (`DEV_141E` qcsubsys), `patches/moorea-pil-pgm.patch` (PIL PGCM winner
  `0x8D000000+0x8C00000` + ext INF `SEC07150`).
- DSDT checklist source: `acpi/perfect2/a71-perfect2.dsl` (exists, so it
  wins over `acpi/merged/a71-merged.dsl` per the task rule). `_HID`
  QCOM values, `_SUB`/`PSUB`/`_HRV` are parsed by the stager, never
  hand-listed. PSUB = `SEC07150`.
- Context read-only: `acpi/POWER-AUDIT.md` (USB/UART/I2C/GPIO bind by
  HID, no INF patch needed), `INVENTORY.md` driver-bound table,
  `scripts/audit-infs.py` (storage note), `scripts/make-gpt.py`,
  `build.sh`, `scripts/validate.py` (image steps below).

## Inventory summary

| Measure | Value |
|---|---|
| `.inf` files in pristine BSP @3a2f39b | **109** (case-insensitive scan; equals the RESEARCH.md "109 INFs" claim — verified, not assumed) |
| INF encoding | 109/109 UTF-16LE+BOM (`fffe`) in pristine and in staging |
| Tree files copied | 800 files (full BSP tree, `.git` excluded) |
| Patched INFs | **7** (4 + 1 + 2 targets across the 3 patches, no overlap) |
| Added `SUBSYS_SEC07150` lines | **10** (5 a71 + 2 amss + 3 pil-ext) |
| Other added patch lines | 4 (PIL PGCM BaseAddress/Size + MODEM MemoryAddress/MemoryReservation) |
| Checklist (DSDT QCOM `_HID`s) | 18 HIDs → **15 ready, 1 gap, 2 no-INF** |

Per-INF records (`path`, `size`/`size_before`, `sha256_before`/
`sha256_after`, `encoding`, decoded `hid_models[]` HWID strings,
`hid_codes[]`, `subsys_lines[]`, `patched`) are in
`out/driver-manifest.json`. Plain-HID verdicts agree with
POWER-AUDIT.md: UART (`QCOM1418`), I2C (`QCOM1411`), GPIO (`QCOM140D`),
SPI, USB (`QCOM1497`/`QCOM14A9`) bind by HID and need no INF edit.

## HID → INF → DSDT bind matrix (the money table)

DSDT = `acpi/perfect2/a71-perfect2.dsl`, PSUB `SEC07150`. "Patched"
means the INF is a target of one of the 3 patches and changed bytes.

| DSDT HID | DSDT device(s) | DSDT `_SUB` | Staged INF(s) | Patched | Verdict |
|---|---|---|---|---|---|
| QCOM1409 | MMU0, MMU1 | SEC07150 | `Drivers/SOC/SMMU/qcsmmu7150.inf` (DEV_1409&REV_0001 only) | no | **GAP-REV-ONLY** |
| QCOM140B | SCM0 | — (none) | `Drivers/SOC/System/SCM/qcscm7150.inf` | no | READY-PLAIN-HID |
| QCOM140C | SPMI | — (none) | `Drivers/SOC/SPMI/qcspmi7150.inf` | no | READY-PLAIN-HID |
| QCOM140D | GIO0 | SEC07150 | `Drivers/SOC/GPIO/qcgpio7150.inf` | no | READY-PLAIN-HID |
| QCOM140F | SPI2, SP07 | SEC07150 | `Drivers/SOC/SPI/qcspi7150.inf` | no | READY-PLAIN-HID |
| QCOM1411 | I2C3, I2C1, I2C8, IC10 | SEC07150 | `Drivers/SOC/I2C/qci2c7150.inf` | no | READY-PLAIN-HID |
| QCOM1412 | ADC1, ADC2 | SEC07150 | `Drivers/SOC/VoltageCurrentMonitoring/qcadc7150.inf` | no | READY-PLAIN-HID |
| QCOM1418 | UARD | SEC07150 | `Drivers/SOC/UART/qcuart7150.inf` | no | READY-PLAIN-HID |
| QCOM1419 | PEP0 | SEC07150 | `qcpep.wd7150.inf`, `qcpep.wp7150.inf`, `Extensions/PowerManagement/qcpepextension7150.inf` | no | READY-PLAIN-HID |
| QCOM1427 | ABD | SEC07150 | `Drivers/SOC/ACPI/qcabd.inf` | no | READY-PLAIN-HID |
| QCOM142E | PMIC | SEC07150 | `Drivers/SOC/PMIC/Core/qcpmic7150.inf` | no | READY-PLAIN-HID |
| QCOM142F | PMAP | SEC07150 | `Drivers/SOC/PMIC/Apps/QcPmicApps7150.inf` | no | READY-PLAIN-HID |
| QCOM1430 | PM01 | SEC07150 | `Drivers/SOC/PMIC/GPIO/qcpmicgpio7150.inf` | no | READY-PLAIN-HID |
| QCOM143A | GPU0 | SEC07150 | `Drivers/Graphics/DXKM/qcdx7150.inf` | **yes** | **READY-SEC07150-PATCHED** |
| QCOM1497 | URS0 | SEC07150 | `Drivers/USBHost/QcXhciFilter7150.inf` (URS\QCOM1497&HOST), `Drivers/USBFn/SuperSpeedFilter/QcUsbFnSsFilter7150.inf` (&FUNCTION) | no | READY-PLAIN-HID (URS role suffix) |
| QCOM14A9 | UCS0 | SEC07150 | `Drivers/USB/UCSI/qcusbcucsi7150.inf` | no | READY-PLAIN-HID |
| QCOM2466 | SDC2 | SEC07150 | — none in BSP — | — | **NO-INF-INBOX-STORAGE** |
| QCOM24A5 | UFS0 | SEC07150 | — none in BSP — | — | **NO-INF-INBOX-STORAGE** |

Footnote: URS0 `_CID` includes `QCOMFFE1`; its INF
(`Extensions/USB/DualRoleExtension/qcursext.inf`) is present in staging.
CID-only, so it is not a checklist row (checklist keys are `_HID`s).

## Gaps

1. **QCOM1409 REV-only (1 gap).** The only SMMU INF lines are
   `ACPI\VEN_QCOM&DEV_1409&REV_0001`; MMU0/MMU1 `_HRV` resolves to
   `0xFFFF` (alias of `_SB.SVMJ`). REV match is unproven — verdict
   stays GAP until the SMMU `_HRV`/INF pair is reconciled on evidence.
2. **Storage has no BSP INF (2).** `QCOM24A5` (UFS0) and `QCOM2466`
   (SDC2) ship no Moorea INF at all. Expected binding is the in-box
   Windows driver, as on sisters (`scripts/audit-infs.py`
   STORAGE_NOTE); recorded as explicit `NO-INF-INBOX-STORAGE` rows,
   not silently ready. POWER-AUDIT.md likewise traces no power
   methods for UFS0/SDC2 (rails are RPMH-mediated).
3. **6 of 7 patched INFs have no device in perfect2.** The SEC07150
   lines for BT (`DEV_1471`), WLAN (`DEV_142B`), AMSS (`DEV_141E`),
   PIL/PDSR (`DEV_14DF`/`DEV_14DC`) are ahead of the perfect2 tables:
   perfect2 contains no AMSS/WLAN/BT devices (0 occurrences of
   `142B`/`1471`/`141E`/`14DF`/`14DC`). Only the patched DXKM/GPU INF
   (`QCOM143A`) binds in perfect2. For context, `acpi/merged/a71-merged.dsl`
   does carry the AMSS parent chain (extra `_HID`s `QCOM141E`,
   `QCOM1471`, `QCOM14DC`, `QCOM14DF`, …; its own comment notes the
   WLAN INF binds a qcsubsys-created bus child) — but the checklist
   rule selects perfect2, so this audit does not claim merged bind.
4. **INFs without a (perfect2) DSDT device: 89 of 109.** 107 distinct
   INF QCOM codes have no perfect2 HID/CID (full list in manifest
   `gaps.inf_hid_codes_without_dsdt_hid_or_cid`). By tree area:
   Drivers 67 (Cellular 20, SOC 14, Audio 9, Camera 5, Battery 3, …),
   Extensions 13, Libraries 4, Services 3, ProvisioningPkgs 1,
   Settings 1. 8 INFs carry zero QCOM HWID codes at all (software/
   settings components, empty `hid_codes` in the manifest). This is
   BSP completeness for QRD/IDP boards, not A71 bind evidence.
5. **Bind-ready here is INF-level only.** Display/GPU driver behaviour
   on the Samsung panel, PIL firmware loading, and PMIC/codec wiring
   differences (RESEARCH.md risks) are unproven on A71 hardware; no
   Windows boot claim is made anywhere in this lane.

## Patch application notes

Method replicates the prior verification logs exactly
(`logs/phase-pil-inf.log`, `logs/phase-amss-inf.log`,
`scripts/test-pil-regions.py`): the patches were generated against
**decoded** INF text, so for each patch the stager (1) copies the
pristine tree to the staging dir, (2) decodes only that patch's target
INFs (`+++ b/...` paths parsed from the patch) from UTF-16LE to a temp
UTF-8 copy with `newline=""`, (3) runs `git apply --whitespace=nowarn`
there (fallback `patch -p1`), (4) re-encodes each patched INF to its
original encoding (UTF-16LE+BOM), preserving CRLF, and (5) deletes the
temp copy. All 3 patches applied via `git apply` (exit 0, no fallback
needed). Targets: a71-subsys → BT UART, BT ext, WLAN, DXKM;
amss-subsys → `qcsubsys7150.inf`; pil-pgm → `qcpil7150.inf` (PGCM
values only, no SEC line) + `qcsubsys_ext_mpss7150.inf`.

## Exact Windows-image staging steps

Aligned to the existing (unmodified) `scripts/make-gpt.py` +
`build.sh` + `scripts/validate.py`. `make-gpt.py` only creates the
GPT skeleton — ESP partition (512 MiB default, type
`C12A7328-…93B`) first, Windows partition (`EBD0A0A2-…44A7`) second,
both zero-filled, CRC-correct; it populates nothing (its own
`ponytail:` comment). `build.sh` requires `WIN11ARM_ISO` and a
non-empty `DRIVERS_DIR` (default `vendor/drivers`), runs
`make-gpt.py`, extracts the ISO with `7z`, then lists the remaining
population steps as manual. So:

```sh
# 1. Stage drivers (host prep; re-clones pristine if scratch was cleaned)
python3 scripts/stage-drivers.py            # -> tmp/phase-drivers/staging + out/driver-manifest.json
python3 scripts/stage-drivers.py --verify   # re-hash staged INFs vs manifest; must PASS

# 2. Put the staged BSP tree where build.sh/validate.py look by default
mkdir -p vendor/drivers
cp -a tmp/phase-drivers/staging/. vendor/drivers/
# (alternative: set DRIVERS_DIR=<abs path of staging> in config/a71.env)

# 3. Point config/a71.env at the user ISO (absent in this lane, by design)
#    WIN11ARM_ISO=/path/to/Win11_ARM64.iso   IMAGE_SIZE_MIB=32768  ESP_SIZE_MIB=512

# 4. Skeleton image + ISO extract (build.sh; fails cleanly without items 2-3)
make image        # = bash build.sh -> out/a71-win11arm.img (GPT skeleton only)
python3 scripts/validate.py
```

Manual population after `make image` (not automated by any script in
this repo — `build.sh` says so verbatim): format the ESP FAT32 and copy
`EFI/Microsoft` + `EFI/BOOT` from the extracted ISO, apply
`install.wim` to the Windows partition, and inject drivers from
`vendor/drivers` (e.g. DISM `/Add-Driver /Driver:vendor\drivers
/Recurse` against the mounted Windows partition). Staging under `tmp/`
is gitignored scratch: if it was cleaned, repeat step 1 before step 2;
`out/driver-manifest.json` remains the hash record either way.

## Harness + seed result

`python3 scripts/test-driver-staging.py` → **RESULT: PASS**
(0 failing checks; `logs/phase-drivers-harness.log`): fresh stage into
tmp, manifest valid, 109 == fresh scan, all hashes re-verified, all
14 `+` patch lines (incl. 10 SEC07150) present decoded in staged INFs,
checklist HID set == independent DSDT parse (18), every no-INF HID
carrying an explicit `NO-INF*` row. Seed (`logs/phase-drivers-seed.log`):
one byte flipped in the tmp staged `qcwlan7150.inf` →
`--verify` exit 1 naming `HASH-MISMATCH Drivers/WLAN/qcwlan7150.inf`;
byte restored → exit 0 PASS. Reproduce:
`python3 scripts/test-driver-staging.py && python3 scripts/stage-drivers.py --verify`.

## Staging update: PIL-ext + gap HIDs

Lane AR (host-only, scratch `tmp/phase-drivers2/` only, clones removed at
lane end). PIL-ext patch snapshot at lane start: **present**
(`patches/moorea-pil-ext-subsys.patch`, sha256 `6db013cd…`, 59 lines,
rechecked mid-run unchanged; `logs/phase-drivers2-snapshot.log`) — so the
positive path below applies, no PENDING report needed for the shipped
manifest. The PENDING path is still implemented and harness-tested (see
`--extra-patch` below).

### PIL-ext integration (counts delta)

`scripts/stage-drivers.py` now applies `moorea-pil-ext-subsys.patch`
**after** `moorea-pil-pgm.patch` (patch order: a71-subsys → amss-subsys →
pil-pgm → pil-ext). Manifest schema extended minimally, backward fields
kept: top-level + summary `pil_ext_patch` (`APPLIED`/`PENDING`), per-INF
`patched_by` patch-file list (also aggregated per checklist row), and
`gap_hid_audit` rows. If the PIL-ext file is absent the stager warns,
skips it, records `pil_ext_patch: PENDING`, and exits 0 with base-patch
counts — the mandatory base patches still fail hard if missing/broken.
`--extra-patch PATH` (repeatable, documented in `--help`) replaces the
default PIL-ext path; a missing `--extra-patch` file exercises the same
PENDING skip.

| Measure | Before | After | Delta |
|---|---|---|---|
| Patched INFs | 7 | **10** | +3 (`Extensions/HexagonLoader/qcpilEXT7150.inf`, `Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf`, `Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf`) |
| `SUBSYS_SEC07150` lines | 10 | **17** | +7 (PIL-ext 1 + ADSP ext 3 + CDSP ext 3) |
| `+` patch lines verified | 14 | 22 | +7 SEC + 1 ADSP `MemoryReservation 0x1E00000→0x2800000` |
| Checklist | 18 (ready 15, gap 1, no-INF 2) | unchanged | — |

Note on gap #3 above: the 3 new patched INFs target `DEV_14DF`/`DEV_14DC`/
`DEV_141D`/`DEV_1423`, none of which perfect2 emits — now **9 of 10**
patched INFs have no perfect2 device (only the patched DXKM/GPU INF
binds). PIL-ext lines are ahead of the perfect2 tables, same status as
the earlier BT/WLAN/AMSS/PIL lines.

### Gap-HID audit (QCOM1409 / QCOM24A5 / QCOM2466)

Method (`logs/phase-drivers2-gap-audit.log`): decoded grep of all 109
Moorea@3a2f39b INFs (UTF-16) for each code; sister context from a
Silicium-ACPI@d95abf4 clone (surya = Xiaomi `Platforms/Xiaomi/surya`,
a52q = Samsung `Platforms/Samsung/a52q`); inbox evidence searched in BSP
text only (decoded INFs + docs) — no inbox driver is claimed without a
name found there.

| HID | DSDT devices (perfect2) | BSP INF decoded lines | Sister DSDT emitters | Inbox evidence in BSP text | Verdict |
|---|---|---|---|---|---|
| QCOM1409 | MMU0, MMU1 | **2** in 1 INF: `Drivers/SOC/SMMU/qcsmmu7150.inf:44,47`, both `ACPI\VEN_QCOM&DEV_1409&REV_0001` only | surya MMU0+MMU1 `QCOM1409` (DSDT:29702,29952); a52q MMU0+MMU1 `QCOM0809` (SM7125 analog) | n/a (BSP INF present, REV-only); cf. `acpi/GPU-AUDIT.md`: MMU1 = Adreno SMMU, HID by surya analogy | **UNKNOWN-needs-device-test** — `_HRV` (≠`REV_0001` proven; SVMJ=`0xFFFF`) vs REV-only INF still unreconciled |
| QCOM24A5 | UFS0 | **0** in 0 INFs (no UFS/storage INF in BSP; only SMMU-named INF is `qcsmmu7150.inf`) | surya UFS0, a52q UFS0 (both `QCOM24A5`) | **none found**: zero `inbox`/`storahci`/`stornvme`/`UfsD` hits in decoded BSP; docs/DTs only (`ufshc@1d84000`, `compatible="qcom,ufshc"`), `docs/NTDBG.md` "Windows installed on the UFS" names no driver | **BSP-INF-missing-proven** (inbox bind UNKNOWN-needs-device-test; prior `NO-INF-INBOX-STORAGE` checklist verdict kept, not upgraded) |
| QCOM2466 | SDC2 | **0** in 0 INFs | surya SDC2, a52q SDC2 (both `QCOM2466`) | **none found**: zero inbox hits (above); docs/DTs only (`sdhc_2: sdhci@8804000`, `compatible="qcom,sdhci-msm-v5"`) | **BSP-INF-missing-proven** (inbox bind UNKNOWN-needs-device-test; prior verdict kept) |

Manifest equivalent: `gap_hid_audit[]` in `out/driver-manifest.json`
(computed `bsp_inf_decoded_lines` 2/0/0, devices, sister/inbox/DT
evidence strings, verdicts above).

### Updated Windows staging steps (final image build)

Patch application order is now fixed as: 1) `moorea-a71-subsys.patch`,
2) `moorea-amss-subsys.patch`, 3) `moorea-pil-pgm.patch`,
4) `moorea-pil-ext-subsys.patch` (skip → `PENDING` only if the file is
absent; do not hand-edit counts). Steps 2–4 of the earlier section are
unchanged, with the new scratch defaults:

```sh
python3 scripts/stage-drivers.py            # -> tmp/phase-drivers2/staging + out/driver-manifest.json (10 patched, 17 SEC lines, pil_ext_patch: APPLIED)
python3 scripts/stage-drivers.py --verify   # must PASS
python3 scripts/test-driver-staging.py      # RESULT: PASS (phase-drivers2 logs)
mkdir -p vendor/drivers && cp -a tmp/phase-drivers2/staging/. vendor/drivers/
make image && python3 scripts/validate.py   # as before; requires WIN11ARM_ISO + DRIVERS_DIR
```

### Harness + seed result (lane AR)

`python3 scripts/test-driver-staging.py` → **RESULT: PASS** (0 failing
checks; `logs/phase-drivers2-harness.log`): 22 `+` lines incl. 17
SEC07150 present decoded, patched-by/patched counts (10) match distinct
patch targets, `pil_ext_patch: APPLIED`, gap rows/verdicts/line counts
asserted, missing-`--extra-patch` PENDING sub-run PASS (7 patched / 10
SEC, exit 0), checklist == independent DSDT parse (18). Seed
(`logs/phase-drivers2-seed.log`): byte flip in staged `qcwlan7150.inf` →
`--verify` exit 1 naming the path; restored → exit 0. Final manifest
regenerated by the stager (`logs/phase-drivers2-stage.log`, VERIFY PASS).
