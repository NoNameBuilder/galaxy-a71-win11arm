# FD11PREP audit — fd-build-windows11.sh prep (lane FD11PREP)

Host-only, dry-run only, no FD build, no device ops, no git ops.
Snapshot-first reads: `scripts/fd-build-windows10.sh` (full),
`FD10-REPORT.md`, `patches/a71pkg-dwc3-host.patch`,
`acpi/DWC3-AUDIT.md`, `acpi/MUPERFECT2-AUDIT.md`, `acpi/FD10FV-AUDIT.md`,
`config/a71.env` (var names only; values not copied into deliverables).
Mu tree `/home/signalss/a71/uefi` read-only (target files copied into
own scratch for dry-runs).

## Verdict

**Script READY (dry-run prep complete). Real FD11 build BLOCKED** on two
loud fail-clean gates, both deliberate:

1. **heap2-gate (GCD lane owns verdict):** `patches/memmap-heap2-fix.patch`
   ABSENT at script-write time → script exits 1 before any copy/build.
2. **DWC3 vendor gate:** the 5 vendor files are ABSENT in the Mu source
   tree at lane end → script would fail clean at the vendor check.
   Vendoring itself is out of this lane (see table below).

No full FD build was run (GCD assert fix pending, per tasking).

## Stack table (FD10 → FD11 delta)

Full FD11 order (`apply_patch` labels, script lines in
`logs/phase-fd11prep-verify.log`):

windows-acpi → mu-sister-sync → fv-trim-fix → moorea-fixed-acpi →
memmap-msa → memmap-fwregions → memmap-reserved → memmap-reserved2 →
gic-timer-fix → memmap-modem (non-fatal) → memmap-heap-fix →
memmap-heap2-fix (heap2-gate slot, fatal when present) → xhci-input →
dwc3-host (LAST Mu patch, fatal).

| Step | FD10 (`fd-build-windows10.sh`) | FD11 (`fd-build-windows11.sh`) | Delta |
|---|---|---|---|
| 1–9b (windows-acpi … memmap-heap-fix) | fatal applies + grep asserts (BootTimeOut\|3, LargeAddressLoad\|TRUE, GIC 19/16, DG DisplayReEnabler guard, `{"DXE Heap", 0x9A917000` descriptor) | **identical, kept verbatim** | none |
| 9c heap2 | — | `memmap-heap2-fix` fatal on `MemoryMapLib.c`, guarded `[ -f ]`, right after memmap-heap-fix | NEW slot (GCD) |
| 10 xhci-input | last Mu patch, fatal + UiApp grep | same apply/grep, now followed by dwc3-host | position note only |
| 11 dwc3-host | — | vendor check (5 files under `$UEFI`) then `a71pkg-dwc3-host.patch` fatal on `DXE.inc`; grep asserts both INF lines in `DXE.inc` + `APRIORI.inc` | NEW, LAST Mu patch |
| DSDT source | `MERGED7_DSDT` > `MERGED6_DSDT` > default `acpi/merged6/a71-merged6.dsl` | `MERGED8_DSDT` > `MERGED7_DSDT` > `MERGED6_DSDT` > same default (nested `${VAR:-…}` generalized minimally; variable name `MERGED6_DSL` kept from v10) | widened |
| Scratch | `FD10_SCRATCH` / `tmp/phase-fd10` | `FD11_SCRATCH` / `tmp/phase-fd11` (guard also allows `tmp/phase-fd11prep`) | renamed |
| Output | `out/SILICIUM_UEFI-windows10.fd` | `out/SILICIUM_UEFI-windows11.fd` | renamed |
| Fail-clean asserts | all present | **all kept** (patch-missing, DSDT-missing, moorea AMLs, env/tool checks, unsafe-scratch guards, every grep assert above) | none dropped |

## Heap2 gate logic (GCD verdict pending)

`patches/memmap-heap2-fix.patch` does **not** exist at script-write time
(verified: `ls` → No such file). Per tasking the safer fail-clean design
was chosen over warn-continue:

- **Pre-copy gate (before rsync/build):** if `$PATCH_HEAP2` is absent at
  runtime and `FD11_ALLOW_NO_HEAP2 != 1`, script prints
  `BLOCKED: heap2-gate: … (GCD verdict pending: build BLOCKED until
  heap2 patch lands; FD11_ALLOW_NO_HEAP2=1 enables dry testing only,
  never a real build)` and exits 1. Prominent header/gate comments say
  the same verbatim.
- **Guarded apply slot (step 9c):** `if [ -f "$PATCH_HEAP2" ]` →
  `apply_patch memmap-heap2-fix … fatal` immediately after
  memmap-heap-fix; else (override dry-testing only) a loud `WARN`
  line and continue. Target_rel is `MemoryMapLib.c` (same as heap-fix);
  `patch -p1` still applies whatever files the GCD patch actually
  touches, and a mismatch fails loud/fatal, never silently.
- **Override:** `FD11_ALLOW_NO_HEAP2=1` — dry testing only, stated in
  three places (header, gate fail message, WARN line). Never a real build.
- Harness proves the gate live: with heap2 absent and override cleared,
  the script exits 1 naming heap2-gate/GCD/override and creates no
  `$UEFI` copy (`logs/phase-fd11prep-harness.log`, PROBE lines).
  When the GCD patch lands, the harness probe auto-skips (a live run
  could otherwise proceed toward a real build) and token asserts still apply.

## DWC3 vendor requirement (5 files, checked under `$UEFI`)

Text patch only (`patches/a71pkg-dwc3-host.patch`, +2 INF lines each in
`DXE.inc`/`APRIORI.inc` after `UsbfnDwc3Dxe`, before `UsbBusDxe`).
Script loops over these exact paths (from the patch header) after the
`rsync` copy and **before** the dwc3 apply/build; any missing file →
`BLOCKED: dwc3-host vendor file missing under $UEFI: …` exit 1.
This lane did **not** vendor binaries.

| # | Required path under `$UEFI` (= under `Binaries/a71/…` in MU_SILICIUM_SRC) | Source |
|---|---|---|
| 1 | `Binaries/a71/QcomPkg/Drivers/XhciDxe/XhciDxe.inf` | Mu-Aloha Kona INF template |
| 2 | `Binaries/a71/QcomPkg/Drivers/XhciDxe/XhciDxe.efi` | edk2-sm7150 Rennell `.efi` |
| 3 | `Binaries/a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.inf` | Mu-Aloha Kona INF template |
| 4 | `Binaries/a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.efi` | edk2-sm7150 Rennell `.efi` |
| 5 | `Binaries/a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.depex` | Mu-Aloha Kona depex template |

Vendor source (acpi/DWC3-AUDIT.md): primary = edk2-porting/edk2-sm7150
@`b8c0f566…` Rennell SM7125 `Dxe/all/` `.efi` pair (XhciDxe 98304 B,
XhciPciEmulation 40960 B) + Project-Aloha/mu_aloha_platforms
@`14ef986c…` Kona qcom-mtp8250 INF/depex (same GUIDs).
GUIDs: XhciPciEmulationDxe `BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1`,
XhciDxe `B7F50E91-A759-412C-ADE4-DCD03E7F7C28` (both DXE_DRIVER).
Fallbacks if Rennell pair fails on device: Kona pair → Renegade
sm8250 pair → sm8150 WP pair (DWC3-AUDIT order). At lane end all 5
paths are ABSENT in `/home/signalss/a71/uefi` (checked) — expected.

Headroom (acpi/FD10FV-AUDIT.md): FVMAIN_COMPACT free 1534496 B;
DWC3 pair worst case 139264 B uncompressed → **1395232 B spare**.
No reclaim needed.

## Dry-run results (no build)

| Check | Result | Log |
|---|---|---|
| `bash -n scripts/fd-build-windows11.sh` | rc0 | `logs/phase-fd11prep-verify.log` |
| shellcheck | **absent** on this host (`command -v shellcheck` empty) — noted, not gating | same |
| Patch-order extraction (`grep apply_patch`) | 14 steps in FD11 order above, dwc3-host last | same |
| dwc3 dry-run, pristine tmp copy (`DXE.inc`/`APRIORI.inc` from Mu tree) | **rc0** | `logs/phase-fd11prep-dryrun.log` |
| dwc3 dry-run, stacked on tmp copy (fv-trim-fix → xhci-input applied first, script order) | **rc0** (DXE.inc hunk offset 2) | same |
| heap2 dry-run | **ABSENT — expected-gate**, not a lane failure | same |
| Harness `scripts/test-fd11prep.py` | **PASS rc0** (token order, bash -n, vendor tokens, GUIDs, DSDT precedence, live heap2-gate probe exit1 pre-copy) | `logs/phase-fd11prep-harness.log` |
| Harness `--seed` (swap xhci/dwc3 order in tmp copy) | **FAIL rc1**, exactly 2 asserts (token order, dwc3-after-xhci) | `logs/phase-fd11prep-seed.log` |
| Harness post-cleanup re-run | PASS rc0 (run after `tmp/phase-fd11prep/` deletion; harness recreates+self-cleans its workdir) | `logs/phase-fd11prep-harness-postclean.log` |

DSDT note: `acpi/merged8/a71-merged8.dsl`, merged7 and merged6 DSLs all
present at lane end; script default remains merged6, merged8 honored
only when `MERGED8_DSDT` is set (per spec).

## Ready / blocked verdict for post-GCD build

**BLOCKED until GCD lands, then vendor, then build.** Post-GCD sequence:
(1) GCD delivers `patches/memmap-heap2-fix.patch` (gate auto-opens,
step 9c applies it fatal); (2) vendor the 5 files above into
`MU_SILICIUM_SRC` `Binaries/a71/QcomPkg/Drivers/{XhciDxe,XhciPciEmulationDxe}/`;
(3) normal run (no `FD11_ALLOW_NO_HEAP2`) builds
`out/SILICIUM_UEFI-windows11.fd`; (4) device test is arbiter for DWC3
host binding vs `UsbfnDwc3Dxe` contention (DWC3-AUDIT caveats stand).

## Deliverables / cleanup

- `scripts/fd-build-windows11.sh` (executable, 755 like windows10)
- `scripts/test-fd11prep.py` (stdlib harness; PASS / seed-FAIL above)
- `FD11PREP-AUDIT.md` (this file)
- `logs/phase-fd11prep-*.log` (dryrun, verify, harness, seed,
  harness-postclean, cleanup)
- Scratch `tmp/phase-fd11prep/` deleted at lane end (verified empty/absent
  in `logs/phase-fd11prep-cleanup.log`); harness re-runs recreate only
  their own workdir transiently and remove it.
