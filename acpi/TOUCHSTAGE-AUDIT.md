# TOUCHSTAGE audit — FingerTipS556A touch package staging + build spec

Lane TOUCHSTAGE. Host-only static, no device ops, no WDK build.
Scratch `tmp/phase-touchstage/` only, shallow clone deleted at lane
end, verified empty. Deliverables: this file,
`patches/stage-drivers-touchfix.patch` (proven needed, §3),
`scripts/test-touchstage.py`, `logs/phase-touchstage-*.log`.

**Verdicts**

- **Prebuilt, not source-only:** a52sxq pack ships the ready trio
  `FingerTipS556A.inf` + `FingerTipS556A.sys` (PE ARM64, `0xAA64`) +
  `fingertips556a.cat`. Repo has 0 `.vcxproj`/`.sln`/`.c`/`.h`/`.cpp`
  — no build step, no toolchain to spec (§2).
- **Binding: exact HID match.** INF `ACPI\STFT556A` == merged8 TSC1
  `_HID "STFT556A"` (`acpi/merged8/a71-merged8.dsl:783`). No `_CID`,
  no `&SUBSYS_SEC07150` qualifier (§4).
- **Staging path:** `vendor/drivers/fingertips556a/` holding exactly
  the trio, filenames verbatim. Fed via `--drivers-dir vendor/drivers`;
  `wim-stage.py inject` then copies it whole to
  `FileRepository/fingertips556a/` (§3a). Lowercase package dir =
  `fingertips556a` (on-disk catalog stem `fingertips556a.cat`, §1),
  following the `tas256X_win` precedent of one package-stem dir per
  third-party package under `vendor/drivers/` (TASSTAGE §3a,
  WINDOWS-HOST-GUIDE §4): package name from the INF/dir in the source
  tree, trio co-located, never at the `vendor/drivers/` root.
- **`stage-drivers.py --verify`: EXTRA proven, allowlist patch needed.**
  Live file (sha256 `01e368c6a3d828f9f1d1786a7714f697eab9a90e32d7ef3d8f1fe438a2e1ece3`)
  allowlists only `tas256X_win/tas256X_win.inf`; the touch INF at
  `fingertips556a/FingerTipS556A.inf` flags `EXTRA`, rc=1
  (`logs/phase-touchstage-verify-live.log`). Fix =
  `patches/stage-drivers-touchfix.patch`, one-line exact-path addition
  based on the LIVE file (already carries the tas allowlist from
  taswimfix; touchfix stacks after it, does not re-add it), apply-tested
  in tmp: patched rc=0 on the touch fixture, unknown-extra still rc=1,
  tas still ignored (`logs/phase-touchstage-patch.log`). §3b.

Source: `https://github.com/Project-Aloha/windows_oem_samsung_a52sxq`
@ `da4c28f26ea886c66691537d0c432cd2377d2309` (prefix `da4c28f26ea` per
TOUCHHUNT-AUDIT §2/§3; shallow clone HEAD verified,
`logs/phase-touchstage-{clone,inventory}.log`).

## 1. Package inventory (prebuilt trio, `Drivers/Touch/`)

| File (verbatim name) | Size | sha256 | Role (INF file:line) |
|---|---|---|---|
| `FingerTipS556A.inf` | 4968 | `9a13578d526205a1ea85c194dbd7b8af11926780264ffdf2a0e4e68626d536d9` | Package INF, UTF-16LE+BOM. Decoded verbatim below. |
| `FingerTipS556A.sys` | 36400 | `6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7` | KMDF driver binary. INF `SourceDisksFiles` (:32), `CopyFiles` via `[KMDriverCopy]` (:82-83), `ServiceBinary = %13%\FingerTipS556A.sys` (:72). PE: `MZ`, `PE\0\0` @e_lfanew 248, `Machine=0xAA64` (ARM64), PE32+ (`0x20B`), 8 sections (`.text fothk .rdata .data .pdata INIT .rsrc .reloc`) — stdlib `struct` check, `logs/phase-touchstage-inventory.log`. Imports only `ntoskrnl.exe` + `WDFLDR.SYS` (`logs/phase-touchstage-binding.log`). PDB path string in binary: `C:\Users\Arminas\Documents\STFingerTipS556A-Touch\driver\kmdf\ARM64\Release\FingerTipS556A.pdb` (provenance only, not a build spec). |
| `fingertips556a.cat` | 11887 | `2ac2e523bf2ac94af8b4c3bae66f8c0d509bf59aa6998a3c590e0687b1355052` | Driver catalog (PKCS#7 head `30 82 2e 6b 06 09 2a 86`). Generated from INF `CatalogFile = FingerTipS556A.cat` (:22) — **case-only mismatch**: INF names `FingerTipS556A.cat`, on-disk file is lowercase `fingertips556a.cat`. Fine on case-insensitive Windows; stage the file under its shipped lowercase name verbatim, do not rename (§4). |

**No coinstaller / helper files:** Touch dir holds exactly these
3 files (0 `.dll`, 0 `.bin`). INF has 0 hits for `CoInstaller` /
`AddCoinstaller` / `WdfCoInstaller`
(`logs/phase-touchstage-binding.log`). KMDF is satisfied by the
inbox `MsHidKmdf.inf` include/needs (:44-45,48-49,53-54) +
`KmdfLibraryVersion = 1.15` (:78) via `WDFLDR.SYS` — no separate
KMDF coinstaller file ships. `LowerFilters=FingerTipS556A` (:58) is
the driver itself in the filter stack (HIDClass transport pattern),
not a coinstaller.

Verbatim INF key lines (`Drivers/Touch/FingerTipS556A.inf`, 93 lines,
UTF-16LE+BOM decoded; `logs/phase-touchstage-inventory.log`):

```
16: [Version]
17: Signature   = "$WINDOWS NT$"
18: Class       = HIDClass
19: ClassGuid   = {745A17A0-74D3-11D0-B6FE-00A0C90F57DA}
20: Provider    = %ProviderString%
21: DriverVer = 06/03/2025,13.26.59.980
22: CatalogFile = FingerTipS556A.cat
23: PnpLockdown = 1
26: DefaultDestDir = 13
32: FingerTipS556A.sys = 1
37: %ManufacturerString% = Microsoft, NTARM64.10.0...22000
39: [Microsoft.NTARM64.10.0...22000]
40: %DeviceDesc% = FingerTipS556A, ACPI\STFT556A
44: Include   = MsHidKmdf.inf
45: Needs     = MsHidKmdf.NT
54: Needs      = MsHidKmdf.NT.Services
55: AddService = FingerTipS556A, 0, FingerTipS556A_Service_Inst
58: HKR,, "LowerFilters", 0x00010008, "FingerTipS556A" ; FLG_ADDREG_TYPE_MULTI_SZ | FLG_ADDREG_APPEND
59: HKR,, "XRevert",      0x00010001, 0
60: HKR,, "YRevert",      0x00010001, 0
61: HKR,, "XYExchange",   0x00010001, 0
63: HKR,, "XMin",         0x00010001, 0
64: HKR,, "XMax",         0x00010001, 4095
65: HKR,, "YMin",         0x00010001, 0
66: HKR,, "YMax",         0x00010001, 4095
70: StartType     = 3
72: ServiceBinary = %13%\FingerTipS556A.sys
75: KmdfService = FingerTipS556A, FingerTipS556A_wdfsect
78: KmdfLibraryVersion = 1.15
83: FingerTipS556A.sys
88: ProviderString     = "map220v"
89: ManufacturerString = "STMicroelectronics"
```

- **Class = `HIDClass`** (`{745A17A0-74D3-11D0-B6FE-00A0C90F57DA}`, :18-19).
- **HardwareID:** `ACPI\STFT556A` (:40, Models section
  `Microsoft.NTARM64.10.0...22000` :39).
- **CatalogFile:** `FingerTipS556A.cat` (:22; on-disk lowercase, above).
- **Service binary:** `%13%\FingerTipS556A.sys` (:72).
- **DriverVer present** (`06/03/2025,13.26.59.980`, :21) — unlike tas,
  no build-lane edit needed. `PnpLockdown = 1` (:23) — keep trio
  co-located. **SignMode: absent** (0 hits). **SUBSYS: absent**
  (0 hits).

Repo-wide (288 files excl. `.git`): 23 `.inf`, 8 `.sys`, 23 `.cat`,
27 `.dll`, 16 `.bin`, **0 `.vcxproj`, 0 `.sln`, 0 `.c`, 0 `.h`,
0 `.cpp`** (`logs/phase-touchstage-inventory.log`). The touch driver
is a shipped binary pack, not a source project.

## 2. Build spec — none (prebuilt); WINDOWS-HOST-GUIDE delta (audit only)

Source-only build spec: **N/A — NEGATIVE.** No project files, no
README build instructions, no toolchain versions exist in the a52sxq
tree to quote (0 `.vcxproj`/`.sln`/build scripts in `Drivers/Touch/`
or repo-wide, §1). Nothing to compile; staging copies the trio
verbatim (§3a). Do not edit `WINDOWS-HOST-GUIDE.md` in this lane —
push later. Proposed delta lines for the guide (§2c new + §4 bullet),
recorded here only:

```markdown
### 2c. a52sxq FingerTipS556A touch (prebuilt, no build)
No build: Project-Aloha/windows_oem_samsung_a52sxq@da4c28f26ea886c66691537d0c432cd2377d2309
Ships Drivers/Touch/FingerTipS556A.{inf,sys} + fingertips556a.cat
(ARM64 PE 0xAA64, KMDF 1.15, Class HIDClass, binds ACPI\STFT556A).
Copy the trio verbatim to vendor/drivers/fingertips556a/ (§4);
DriverVer already set (06/03/2025,13.26.59.980) — edit nothing.
Catalog filename case: INF CatalogFile=FingerTipS556A.cat vs on-disk
fingertips556a.cat — keep shipped name, Windows is case-insensitive.
- touch: vendor/drivers/fingertips556a/ holding FingerTipS556A.inf +
  FingerTipS556A.sys + fingertips556a.cat (TOUCHSTAGE §3a; apply
  patches/stage-drivers-touchfix.patch before --verify).
```

Signing note (carried, not a build step): the shipped `.cat` was
made for the a52sxq pack; per TOUCHHUNT §4, regenerate/verify the
catalog signature for the target image per normal driver-staging
rules. Test-signing procedure is WINDOWS-HOST-GUIDE §3.

## 3. Staging + `--verify`

### 3a. Exact staging path

**`vendor/drivers/fingertips556a/`** containing exactly
`FingerTipS556A.inf` + `FingerTipS556A.sys` + `fingertips556a.cat`
(filenames verbatim from `Drivers/Touch/`; dir name lowercase).

Why forced (same consumer evidence as TASSTAGE §3a):

| Consumer | Evidence | Consequence for touch |
|---|---|---|
| `scripts/wim-stage.py inject` (:108-118,:126-143) | Package = `--drivers` root or any subdir **directly** containing ≥1 `.inf` (`p.suffix.lower()==".inf"` :117); whole dir `copytree`d to `FileRepository/<pkg-dir-name>/`. No HID/SUBSYS parsing (0 `SUBSYS` hits). | `vendor/drivers/fingertips556a/FingerTipS556A.inf` → package `fingertips556a` → `FileRepository/fingertips556a/`. Trio at `vendor/drivers/` root would make the root a package and swallow the Moorea tree — own subdir mandatory. |
| `scripts/make-production-image.py` via `--drivers-dir vendor/drivers` (WINDOWS-HOST-GUIDE §4) | Without `--drivers-dir`, builder self-runs stage-drivers (Moorea-only) and this package is **silently absent**. | Always pass `--drivers-dir vendor/drivers`. |
| `scripts/stage-drivers.py` staging | Stages **only** the Moorea pristine tree; never touches `vendor/drivers`. | Copy trio into `vendor/drivers/fingertips556a/` **after** the Moorea `cp -a`, never through stage-drivers staging. |
| `scripts/validate.py` / `build.sh` globs | Case-sensitive `*.inf` (posix). | Extension stays lowercase `.inf` (already verbatim). |

Copy commands (Linux staging host, from the clone at `da4c28f…`):

```sh
python3 scripts/stage-drivers.py --src tmp/phase-drivers2/moorea-pristine \
    --out tmp/phase-drivers2/staging --manifest out/driver-manifest.json
python3 scripts/stage-drivers.py --verify --out tmp/phase-drivers2/staging \
    --manifest out/driver-manifest.json        # VERIFY PASS (pre-touch)
mkdir -p vendor/drivers
cp -a tmp/phase-drivers2/staging/. vendor/drivers/
mkdir -p vendor/drivers/fingertips556a
cp -a <a52sxq-clone>/Drivers/Touch/FingerTipS556A.inf \
      <a52sxq-clone>/Drivers/Touch/FingerTipS556A.sys \
      <a52sxq-clone>/Drivers/Touch/fingertips556a.cat \
      vendor/drivers/fingertips556a/
# touchfix patched (§3b) before any --verify covering vendor/drivers:
python3 scripts/stage-drivers.py --verify --out vendor/drivers \
    --manifest out/driver-manifest.json        # EXTRA-IGNORED fingertips556a/FingerTipS556A.inf
python3 scripts/make-production-image.py --drivers-dir vendor/drivers …
```

### 3b. `--verify` verdict — EXTRA proven, one-line allowlist patch

Live `scripts/stage-drivers.py` sha256
`01e368c6a3d828f9f1d1786a7714f697eab9a90e32d7ef3d8f1fe438a2e1ece3`
already contains the taswimfix allowlist (:590-598, :605):

```python
if rel == "tas256X_win/tas256X_win.inf":
    ignored.append(rel)
...
print(f"  EXTRA-IGNORED {rel} (allowlisted tas256X_win)")
```

Fixture test (tmp only, `logs/phase-touchstage-verify-live.log`):
tmp drivers-dir = Moorea-manifest dummy INF (`qcomtest.inf`, hash/
size correct in a Moorea-only manifest) + stub copy
`fingertips556a/FingerTipS556A.inf` (verbatim clone INF). Live
`--verify` → **rc=1, `EXTRA fingertips556a/FingerTipS556A.inf`**.
Root cause = same invisibility as tas (TASSTAGE §3b): `HWID_RE`
(:87-89) requires `QCOM`+4hex/`VEN_QCOM&DEV_`, so `STFT556A` yields
no manifest entry and no checklist row — kept by staging, flagged
by verify. `wim-stage.py` is unaffected (no HWID parsing).

**Patch: `patches/stage-drivers-touchfix.patch`** — one-line change
based on the LIVE file (stacks after taswimfix, which is already
live; the patch does not re-add the tas line):

```diff
-            if rel == "tas256X_win/tas256X_win.inf":
+            if rel in ("tas256X_win/tas256X_win.inf", "fingertips556a/FingerTipS556A.inf"):
```

Apply-tested in tmp (`logs/phase-touchstage-patch.log`): `patch -p1`
rc=0 on a pristine copy of the live file; patched `--verify` on the
touch fixture **rc=0** (`EXTRA-IGNORED fingertips556a/FingerTipS556A.inf`,
`VERIFY PASS`); negative control (unknown `unknown.inf` added) still
**rc=1 `EXTRA unknown.inf`**; tas fixture still ignored rc=0. The
hardcoded `(allowlisted tas256X_win)` print label is unchanged —
deliberate 1-line minimalism; upgrade path if a third package lands:
generalize the label then, still exact-path only (ponytail comment
:590-594). No folder exception, no INF Models edit, no
`&SUBSYS_SEC07150` addition (would break the exact plain-HID bind).

## 4. Binding re-verify — INF vs merged8 TSC1

ACPI side: `acpi/merged8/a71-merged8.dsl:781-830` `Device (TSC1)` —
`Name (_HID, "STFT556A")` (:783), `Alias (\_SB.PSUB, _SUB)` (:784),
`_DEP {\_SB.GIO0, \_SB.I2C8, \_SB.PEP0}` (:785-790), `_CRS` (:791-817):
`I2cSerialBusV2 (0x0049, ControllerInitiated, 0x00061A80,
AddressingMode7Bit, "\\_SB.I2C8", ..., Exclusive)` (:795-798),
`GpioInt (Level, ActiveLow, Exclusive, PullUp, ... "\\_SB.GIO0" ...)
{ 0x0009 }` (:799-804), `GpioIo (Exclusive, PullDown, ... "\\_SB.GIO0"
...) { 0x0008 }` (:809-814). No `_CID` in the TSC1 segment.

| Expectation | ACPI (merged8 TSC1) | Driver/INF (FingerTipS556A @da4c28f) | Verdict |
|---|---|---|---|
| HardwareID | `_HID "STFT556A"` (:783) | `ACPI\STFT556A` (INF :40) | **Exact match**, char-for-char. No `_CID` needed/present. |
| Class | (ACPI has no class; HID device) | `Class = HIDClass` (:18) | Match — HIDClass SPB client. |
| Transport / SPB feeder | `_CRS` `I2cSerialBusV2` on `\_SB.I2C8` (:795-798) | `Include = MsHidKmdf.inf` / `Needs = MsHidKmdf.NT[.HW|.Services]` (:44-54); binary imports `ntoskrnl`+`WDFLDR.SYS`, contains `\Device\RESOURCE_HUB\` string | Match in shape: SPB/resource-hub client consumes the `_CRS` connection. INF carries **no** bus/addr lines (0 `I2c`/`SPB` hits) — addressing comes from PnP resources, not the INF. |
| I2C address / bus | `0x0049` 7-bit, 400 kHz (`0x00061A80`), `\_SB.I2C8` (:795-796) | INF: 0 hits for `0x49`; `.sys` strings: 0 `I2C` hits | **No mismatch provable statically** — driver reads the address from `_CRS`; nothing in INF/sys hardcodes a conflicting address/bus. Runtime probe is the only proof (TOUCHHUNT §4 ST part-variant caveat). |
| Interrupt | `GpioInt Level/ActiveLow/Exclusive/PullUp {0x0009}` on `\_SB.GIO0` (:799-804) | INF: 0 `Gpio` hits; `.sys`: 0 `GPIO` hits | No INF/sys hardcoded pin — consumed via resource hub. Shape matches SPB interrupt resource. Pin-9 value itself is ACPI/DT-sourced, unconfirmable from the package. |
| Reset | `GpioIo Exclusive/PullDown {0x0008}` (:809-814; ACTIVE_HIGH per DT, PullDown = deasserted idle) | INF: 0 `Gpio` hits; `.sys`: 0 `GPIO` hits | **UNKNOWN from package alone** — no static evidence the driver claims/honors the reset `GpioIo` (sister a52q/a52sxq ACPI omits reset entirely, merged8 :806-808 comment). Extra unconsumed resource is normally harmless; reset-sequencing proof needs device test. Listed as open mismatch-risk, not a proven mismatch. |
| KMDF version | — | `KmdfLibraryVersion = 1.15` (:78) | Inbox-satisfied; no coinstaller file (§1). |
| Catalog | — | `CatalogFile = FingerTipS556A.cat` (:22) vs on-disk `fingertips556a.cat` | **Case-only mismatch** (above). Stage verbatim; do not rename to satisfy Linux case-sensitivity — Windows treats them identical. |
| Orientation | — (panel-dependent) | `XRevert=YRevert=XYExchange=0`, `XMax/YMax=4095` (:59-66) | a52sxq defaults carried verbatim; A71 panel orientation is a device-test item, not a static bind mismatch. |
| SUBSYS | `_SUB` alias → `\_SB.PSUB="SEC07150"` | INF: 0 `SUBSYS` hits, plain HWID only | Plain binds (TOUCHHUNT §3 #2); adding `&SUBSYS_SEC07150` would break the exact match — do not add. |

Mismatch list (complete): (1) catalog filename case-only; (2) reset
`GpioIo` pin 8 consumption **unproven** from package statics (open
risk, device-test item); (3) orientation defaults unverified for A71
panel. No HID, class, transport, address, or interrupt contradiction
found in INF/sys statics.

## 5. Harness

`python3 scripts/test-touchstage.py` (stdlib only, mandatory PASS
post-cleanup):

- Clone mode (scratch clone present): decoded-INF tokens (Class
  HIDClass, `ACPI\STFT556A`, `CatalogFile = FingerTipS556A.cat`,
  `ServiceBinary = %13%\FingerTipS556A.sys`,
  `KmdfLibraryVersion = 1.15`, `PnpLockdown = 1`, `MsHidKmdf`,
  `LowerFilters`, DriverVer `06/03/2025,13.26.59.980`; no `SUBSYS`,
  no `SignMode`, no coinstaller tokens), trio inventory (exact 3
  files, sizes/sha256 @da4c28f), PE `Machine=0xAA64` via `struct`,
  0 source/project files repo-wide in `Drivers/Touch/` scope,
  stage-drivers `parse_hwids` invisibility replication (STFT556A →
  empty, hence EXTRA), merged8 TSC1 binding (HID/I2C8 `0x0049`/
  GpioInt 9/GpioIo 8/no `_CID`).
- Static mode (post-cleanup): same token classes from embedded INF
  excerpt + this audit + merged8 DSL + both staging scripts + the
  touchfix patch file.
- Seed: `--seed` flips `STFT556A` → `STFT9999` in a tmp INF copy
  under `tmp/phase-touchstage/` (clone INF if present, else embedded
  excerpt) → binding check FAIL → exit 1
  (`logs/phase-touchstage-seed.log`).

Recreate scratch (deleted at lane end):

```sh
mkdir -p tmp/phase-touchstage
git clone --depth 1 https://github.com/Project-Aloha/windows_oem_samsung_a52sxq tmp/phase-touchstage/a52sxq
git -C tmp/phase-touchstage/a52sxq checkout da4c28f26ea886c66691537d0c432cd2377d2309
python3 scripts/test-touchstage.py          # clone mode while clone present
python3 scripts/test-touchstage.py --seed   # expect FAIL/exit 1
```

## Evidence index

- Clone/HEAD: `logs/phase-touchstage-clone.log` (`da4c28f26ea886c66691537d0c432cd2377d2309`).
- Inventory/PE/INF verbatim: `logs/phase-touchstage-inventory.log`.
- Binding/imports/coinstaller: `logs/phase-touchstage-binding.log`.
- Verify EXTRA (live): `logs/phase-touchstage-verify-live.log` (rc=1).
- Touchfix patch apply-test: `logs/phase-touchstage-patch.log` (rc=0; patched rc=0; unknown-extra rc=1).
- Harness: `logs/phase-touchstage-{harness,seed,harness-postcleanup}.log`.
- Cleanup: `logs/phase-touchstage-cleanup.log` (scratch absent, verified).
