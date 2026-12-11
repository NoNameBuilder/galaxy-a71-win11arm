# QCOM1409 MMU0/MMU1 SMMU `_HRV` bind audit — Galaxy A71 (SM-A715F, SM7150)

Lane scope: `patches/smmu-hrv-complete.patch`,
`scripts/test-smmu-hrv.py`, this file, `logs/phase-smmu7150-*.log`.
Host-only; no device. perfect2 DSL and driver staging **not** edited —
the patch is proposed against `acpi/perfect2/a71-perfect2.dsl`.

Sources (pinned):

- BSP INF: `Project-Aloha/windows_silicon_qcom_moorea@3a2f39bc612f648c1e12c6dfa38821229b0e95c7`,
  `Drivers/SOC/SMMU/qcsmmu7150.inf` (UTF-16LE+BOM, 50544 bytes, 447 lines).
  Cloned to `tmp/phase-smmu7150/moorea` for this lane, removed at lane end.
- Sisters: `Project-Silicium/Silicium-ACPI@d95abf48088db3ee186d9c218d924fdfecd0673d`,
  `Platforms/Xiaomi/surya/Decompiled/DSDT.dsl` (SM7150) and
  `Platforms/Samsung/a52q/Decompiled/DSDT.dsl` (SM7125) decompiled DSDTs.
- DT: `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi`.
- Context (read-only): `DRIVERS-AUDIT.md` gap row (QCOM1409
  UNKNOWN-needs-device-test), `acpi/GPU-AUDIT.md`, `acpi/SMMU-AUDIT.md`,
  `INVENTORY.md`.

## 1. INF decode — `qcsmmu7150.inf` @3a2f39b

| Item | Value (decoded, quoted) |
|---|---|
| Version | `DriverVer = 11/19/2024, 1.0.1030.0000`; `CatalogFile = qcsmmu7150.cat`; `PnpLockdown = 1`; Class System `{4d36e97d-e325-11ce-bfc1-08002be10318}` |
| Models `[QC.NTARM64.10.0...16299]` :43-44 | `%SMMU.DeviceDesc% = SMMU_Device_7150_TI, ACPI\VEN_QCOM&DEV_1409&REV_0001` |
| Models `[QC.NTARM64.10.0...19041]` :46-47 | `%SMMU.DeviceDesc% = SMMU_Device_7150, ACPI\VEN_QCOM&DEV_1409&REV_0001` |
| Plain / SUBSYS HWIDs for 1409 | **none** — whole-BSP decoded scan: exactly 2 `DEV_1409` hits, both lines above; no `ACPI\QCOM1409`, no `ACPI\VEN_QCOM&DEV_1409` (no REV), no `SUBSYS_` line in any of 109 INFs. Only 4 `REV_` lines exist in the whole BSP (these 2 + DXKM `REV_0D13`/`REV_0912` at `qcdx7150.inf:104-105`) |
| Install sections | `SMMU_Device_7150_TI.NT` CopyFiles `Drivers_Dir_TI`; `SMMU_Device_7150.NT` CopyFiles `Drivers_Dir` + `Resources_Dir`. Both `AddReg = SMMU_Resource_Registry, CHIP_VERSION_INFO, SMMU_Registry_Settings_Static, SMMU_Registry_Settings_Dynamic` |
| Service | `AddService = qcsmmu` in both. TI: `ServiceBinary = %13%\qcsmmuti7150.sys` (:146). Non-TI: `ServiceBinary = %13%\qcsmmu7150.sys` (:154). KMDF 1.13 (`KmdfLibraryVersion = 1.13`) |
| Registry: resource/chip | `HKR, Resources, "SMMU", %REG_SZ%, %13%\SMMC.bin`; `HKR,, "ChipSetVersion", %REG_DWORD%, 1`; `ErrataApplicableClients 0xFF` + MMU_ERRATA/PREFETCHDETAILS static settings |
| Registry: hardware base (via service `AddReg`) | `Parameters\0`: Guid `{36079AE4-78E8-452D-AF50-0CFF78B2F1CA}`, OFFSETS `00 01 02 03 04 FF 80`, `MMUV Type=0` (ARM SMMU500), HYPD=0, CLCK/SCLCK=1. `Parameters\1`: Guid `{9833C712-3292-4FFB-B0F4-2BD20E1F7F66}`, OFFSETS `00 01 02 03 04 06 08`, `MMUV Type=1` (QCSMMU), HYPD=0, CLCK/SCLCK=1 |
| Registry: dynamic | `0\CTXI MAP` (apps clients MDP/VIDEO/ROT/JPEG/VFE…), `0\S2CB\…` stream maps; `1\CTXI MAP` GFX CB0–CB3, `1\S2CB\0x03\…` GPU stream maps. Software: `PowerManaged=1, EnablePtCaching=1, EnableGuardPages=1` |
| SVMJ key | **absent** — zero `SVMJ` hits in the INF. `SVMJ` is an ACPI-side alias convention only; nothing INF-side reads it |

`Parameters\0` vs `\1` → MMU0/MMU1 mapping (inference, flagged): `\0` has
`MMUV Type=0` (SMMU500 = apps) and `\1` has `MMUV Type=1` (QCSMMU) plus the
GFX CTXI/S2CB maps — consistent with `\0`=apps SMMU (MMU0),
`\1`=adreno SMMU (MMU1). The INF carries no explicit MMU0/MMU1 label.
Stream/CB configuration itself is out of scope here (see Residual).

## 2. Sister MMU0/MMU1 (Silicium-ACPI @d95abf4, decompiled DSDTs)

| Field | surya MMU0 (29700-29709) | surya MMU1 (29950-29959) | a52q MMU0 (41261-41270) | a52q MMU1 (41535-41544) | perfect2 (current) |
|---|---|---|---|---|---|
| `_HID` | `"QCOM1409"` (:29702) | `"QCOM1409"` (:29952) | `"QCOM0809"` (:41263) | `"QCOM0809"` (:41537) | `"QCOM1409"` both (:281, :380) |
| `_UID` | Zero | One | Zero | One | Zero / One |
| `_SUB` | `Alias (\_SB.PSUB, _SUB)` | same | same | same | same |
| `PSUB` value | `"IDP07150"` (:76) | — | `"IDP07180"` (:115) | — | `"SEC07150"` (:15) |
| `_HRV` | `Alias (\_SB.SVMJ, _HRV)` (:29705) | `Alias (\_SB.SVMJ, _HRV)` (:29955) | `Alias (\_SB.SVMJ, _HRV)` (:41266) | `Alias (\_SB.SVMJ, _HRV)` (:41540) | `Alias (\_SB.SVMJ, _HRV)` (:284, :383) |
| `SVMJ` value | `Name (SVMJ, 0xFFFF)` (:81) | — | `Name (SVMJ, 0xFFFF)` (:120) | — | `Name (SVMJ, 0xFFFF)` (:16) |
| `_DEP` | `{MMU1}` | `{PEP0}` | `{MMU1}` | `{PEP0}` | `{PEP0}` both |
| `_CRS` window | `0x15000000+0x100000` | `0x05040000+0x10000` | `0x15000000+0x186000` | `0x05040000+0x10000` | `0x15000000+0x100000` / `0x05040000+0x10000` |
| IRQ trigger | Edge (sister) | Edge | Edge | Edge | Level (DT-traced) |

**Load-bearing finding:** neither sister emits `_HRV 0x0001`. Both sisters
alias `_HRV` to `SVMJ = 0xFFFF`, exactly like current perfect2. So the
sister pattern, copied verbatim, does **not** satisfy the REV_0001-only
INF. Either the sister Windows installs bind the SMMU driver by another
mechanism (different/patched INF, force-install, or SMMU unbound yet
booting) — not derivable from these sources — or they don't bind it.
This contradiction is preserved, not resolved (see Residual).

## 3. DT SMMU nodes (`sm7150.dtsi`)

| Node | compatible | reg | `#iommu-cells` | interrupts (GIC_SPI, LEVEL_HIGH) → ACPI GSI (+32) |
|---|---|---|---|---|
| `apps_smmu: iommu@15000000` (:2086-2089) | `qcom,sm7150-smmu-500`, `qcom,smmu-500`, `arm,mmu-500` | `<0 0x15000000 0 0x100000>` | 2 | 65, 96-118, 181-192, 315-343, 398-413 (81) → 97, 128-150, 213-224, 347-375, 430-445 |
| `adreno_smmu: iommu@5040000` (:1552-1567) | `qcom,sm7150-smmu-v2`, `qcom,adreno-smmu`, `qcom,smmu-v2` | `<0 0x05040000 0 0x10000>` | 1 | 229, 231, 364-371 (10) → 261, 263, 396-403 |

perfect2 MMU0 (`0x15000000+0x100000`, 81 IRQs) and MMU1
(`0x05040000+0x10000`, 10 IRQs) match these exactly (harness §5).

## 4. `_HRV` / `REV_` semantics

Microsoft Learn, "Device Management Namespace Objects"
(https://learn.microsoft.com/en-us/windows-hardware/drivers/bringup/device-management-namespace-objects,
fetched this lane):

- Acpi.sys assembles `_HID`/`_SUB`/`_HRV`/`_CLS` into identifiers, most
  specific first: `ACPI\VEN_vvv[v]&DEV_dddd&SUBSYS_sss[s]nnnn&REV_rrrr`,
  then `...&SUBSYS_...`, then `ACPI\VEN_vvv[v]&DEV_dddd&REV_rrrr`, then
  `ACPI\VEN_vvv[v]&DEV_dddd`, then `ACPI\vvv[v]dddd`. INF matching walks
  this list in order.
- "_SUB, _HRV, and _CLS objects ... used along with the _HID to create
  identifiers that more uniquely identify a specific version, integration,
  or hardware revision".

Microsoft Learn HID-over-I2C/SPI pages (same docs system): Hardware
Revision is object `_HRV`, format `0xRRRR` (two-byte revision), and the
generated hardware ID is `ACPI\Vid_xxxx&Pid_yyyy&Rev_zzzz`. I.e. the
`REV_rrrr` segment is the `_HRV` value, zero-padded to 4 hex digits.
(`_REV` is a different object — ACPI specification revision — not the
device hardware-revision segment.)

Consequence for QCOM1409: the shipped INF matches **only** the
`ACPI\VEN_QCOM&DEV_1409&REV_0001` identifier. With `_HRV=0xFFFF` the
generated list contains `REV_FFFF` (and plain/SUBSYS forms the INF does
not carry) → no match. With `_HRV=0x0001` the list contains
`...&REV_0001` (3rd, after the two SUBSYS forms the INF also does not
carry — harmless, matching falls through to it) → match.

An INF-side alternative (add a plain `ACPI\VEN_QCOM&DEV_1409` or
`SUBSYS_SEC07150` line) would also bind, but is a separate INF-patch
lane; this lane's patch is DSL-only by task scope.

## 5. Verdict per MMU — patch is REAL for both

`patches/smmu-hrv-complete.patch` (proposed, not applied to the tree):

```diff
@@ MMU0 (:281-284) @@
             Name (_HID, "QCOM1409")
             Name (_UID, Zero)
             Alias (\_SB.PSUB, _SUB)
-            Alias (\_SB.SVMJ, _HRV)
+            Name (_HRV, 0x0001)
@@ MMU1 (:380-383) @@
             Name (_HID, "QCOM1409")
             Name (_UID, One)
             Alias (\_SB.PSUB, _SUB)
-            Alias (\_SB.SVMJ, _HRV)
+            Name (_HRV, 0x0001)
```

| Device | Current perfect2 `_HRV` | Required by INF | Patch | Value source |
|---|---|---|---|---|
| MMU0 | `0xFFFF` (SVMJ alias) — does not bind | `0x0001` | **REAL**: alias → `Name (_HRV, 0x0001)` | INF Models `REV_0001` suffix (:44/:47); MS semantics §4 |
| MMU1 | `0xFFFF` (SVMJ alias) — does not bind | `0x0001` | **REAL**: alias → `Name (_HRV, 0x0001)` | same INF lines (single INF serves both `_UID`s) |

- `_HRV 0x0001` is **not** from the sisters (theirs is `0xFFFF`, §2) — it
  is derived solely from the shipped INF requirement. No other value is
  invented.
- `_SUB`: **no change**. perfect2 already aliases `_SUB` to PSUB
  (`SEC07150`), as do both sisters (traced). The INF has no SUBSYS line,
  but the `REV_`-only identifier is still generated (§4), so bind works
  without an INF edit. `_SUB` is kept for parity/future INF lines.
- `SVMJ` definition (`\_SB.SVMJ = 0xFFFF`, perfect2:16) becomes unused by
  MMU0/MMU1 after the patch; left in place (minimal diff, may serve other
  lanes/devices — in perfect2 its only uses were these two aliases).
- `_DEP`, `_CRS`, IRQ trigger: unchanged (DT/sister divergences already
  adjudicated in PERFECT-AUDIT/GPU-AUDIT; not this lane's scope).

## 6. Integration (merge round 3)

1. Add `patches/smmu-hrv-complete.patch` to the round-3 patch list,
   applied to `acpi/perfect2/a71-perfect2.dsl`. Hunks are independent
   (MMU0:284, MMU1:383); no overlap with the `_CLS`/GPU0-CRS hunks.
2. Verify after merge: `python3 scripts/test-smmu-hrv.py` must PASS
   (its "unpatched-bind-fails" checks then simply document the pre-patch
   state; patched checks run on the temp-applied copy regardless).
3. Downstream: `scripts/stage-drivers.py` parses direct `Name (_HRV, …)`
   (its `_HRV` regex), so after merge + re-stage the QCOM1409 checklist
   row should leave GAP-REV-ONLY. That edit/re-stage is the drivers
   lane's, not done here.
4. On-device confirmation still required (UNKNOWN-needs-device-test
   until then): Device Manager Hardware IDs for MMU0/MMU1 should list
   `ACPI\VEN_QCOM&DEV_1409&REV_0001` and bind `qcsmmu` (`qcsmmu7150.sys`
   / TI variant per OS build).

## 7. Harness + seed result

`scripts/test-smmu-hrv.py` (stdlib): parses perfect2 MMU0/MMU1
(`_HID`/`_HRV`/`_CRS` incl. SVMJ-alias resolution), decodes BSP INF
Models lines from the tmp clone when present (pre-cleanup mode) or uses
the embedded asserted fixture of the two lines `qcsmmu7150.inf:44,47`
(post-cleanup standalone mode; both modes exercised, see logs),
temp-applies the patch to a perfect2 copy under
`tmp/phase-smmu7150/harness-scratch/`, runs iasl, asserts patched
`_HRV` matches the INF REV requirement, and asserts MMU windows/IRQs ⊆
DT parsed set.

- PASS run: `logs/phase-smmu7150-harness.log` (clone mode) — RESULT PASS,
  exit 0: unpatched `_HRV=0xFFFF` bind-fails proven for both MMUs;
  patched `_HRV=0x0001` binds; iasl 0 errors; DT subset exact.
- Standalone run (post-cleanup, fixture mode):
  `logs/phase-smmu7150-standalone.log` — RESULT PASS.
- Seed (planned): `--seed-hrv-ffff` flips temp-copy `_HRV` to `0xFFFF` →
  both `patched-*-hrv-binds` FAIL, exit 1
  (`logs/phase-smmu7150-seed.log`).

## 8. Residual (not fixed here)

- **Sister bind mystery:** surya/a52q ship `_HRV=0xFFFF` with the same
  alias pattern. How (or whether) their Windows installs bind the SMMU
  driver is not in these sources. If a sister's Device Manager shows the
  driver bound with `REV_FFFF`, the `REV_`-from-`_HRV` reading above
  needs revision — device test settles it.
- **Driver stream config separate:** INF `Parameters\0/\1` OFFSETS,
  `MMUV`, CTXI/S2CB maps, `SMMC.bin`, and the IORT stream-ID allocation
  (`acpi/SMMU-AUDIT.md` UNRESOLVED-1…8) are untouched by this patch.
  Bind ≠ correct DMA translation.
- **TI vs non-TI:** which install section (`_TI`/`qcsmmuti7150.sys` vs
  plain) a given Windows build picks is OS-build dependent (Models
  sections `...16299` vs `...19041`); both carry the same HWID, so this
  patch serves either.
- `_DEP` (MMU0 `{PEP0}` vs sister `{MMU1}`) and sister Edge vs DT Level
  IRQ trigger divergences stand as previously audited.
