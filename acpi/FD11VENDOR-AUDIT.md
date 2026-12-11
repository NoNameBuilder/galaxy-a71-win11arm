# FD11VENDOR audit — DWC3 vendor staging integrated into fd-build-windows11.sh (lane FD11VENDOR)

Host-only, no device ops, no FD build (GCD/heap2 gate untouched), no git ops.
Sources read: `acpi/DWC3VENDOR-AUDIT.md` (staging→`$UEFI` mapping 1:1, cp
spec, 5 verified files + refill commits), `FD11PREP-AUDIT.md`,
`scripts/fd-build-windows11.sh` (full, pre-edit 281 lines),
`scripts/extract-stock-drivers.py`, `scripts/test-dwc3vendor.py`.

## Verdict

**Integrated.** `scripts/fd-build-windows11.sh` now stages the 5 DWC3
vendor files itself from `vendor/dwc3-host/Binaries/` — manual vendoring
into `MU_SILICIUM_SRC` no longer required. Real FD11 build still BLOCKED
by the heap2 gate (GCD lane), unchanged by this lane.

## Diff summary (surgical, script 281 → 306 lines, net +25)

| Edit | Lines (post-edit) | Change |
|---|---|---|
| Header comment | 37–44 | DWC3 vendoring now described as staged (`$FD11_VENDOR_DWC3`), pre-copy checked + `cp -a` post-extract + re-checked under `$UEFI`; GUID lines kept |
| Env override | 96–98 | `FD11_VENDOR_DWC3="${FD11_VENDOR_DWC3:-$ROOT/vendor/dwc3-host/Binaries}"` after `config/a71.env` sourcing + `MERGED6_DSL` — same pattern as script's other `${VAR:-default}` envs (exported/config values win) |
| Pre-copy fail-clean check | 135–146 | `DWC3_VENDOR_REFILL` spec var; `[ -d "$FD11_VENDOR_DWC3" ]` + 5-file `[ -f "$FD11_VENDOR_DWC3/$v" ]` loop (`a71/QcomPkg/Drivers/{XhciDxe,XhciPciEmulationDxe}/…`), `fail()`-style messages naming missing path + refill spec |
| Step-11 comment + loop move | 232–236 | `$UEFI` 5-file loop removed from step 11, comment updated (text patch + INF greps at 237–241 untouched, still LAST Mu patch after xhci-input) |
| Copy + post-copy check | 269–282 | `cp -a "$FD11_VENDOR_DWC3"/. "$UEFI/Binaries/"` (L274) after extract-stock (L267), before BootShim/build (L296); 5-file `[ -f "$UEFI/$v" ]` re-check loop incl. `XhciDxe.efi`, fail names missing file + staging + refill spec |

Refill spec (in both fail messages, from DWC3VENDOR-AUDIT):
`edk2-porting/edk2-sm7150@b8c0f5665c678ca695ccc11f53c4891d585d8e1c` Rennell
`Dxe/all` .efi pair (`XhciDxe.efi`, `XhciPciEmulation.efi`→
`XhciPciEmulationDxe.efi`) + `Project-Aloha/mu_aloha_platforms@14ef986c…`
Kona qcom-mtp8250 .inf/.depex.

## Placement rationale

- **Pre-copy check at L135–146** (after heap2 gate + all patch/env/tool
  checks, before the `rsync` fresh copy): fail-clean — a bad staging tree
  aborts before any copy/patch/build work, matching the script's other
  pre-copy `fail` checks.
- **cp at L274, after `extract-stock-drivers.py` (L267), before BootShim
  make + edk2 `build` (L296):** extract-stock writes no `Xhci*` files
  (its `DRIVERS` table has no Xhci entry — verified), so ordering vs it
  is overwrite-safe either way; `cp -a` after it is idempotent and lands
  the files in `$UEFI/Binaries/` immediately before they're consumed.
  Note: DWC3VENDOR-AUDIT's advisory cp spot (after `rsync` L136) was not
  used — lane spec fixes cp after extract-stock; staging tree contains
  only the 5 Xhci files, so whole-tree `cp -a …/.` overwrites nothing else.
- **Step-11 `$UEFI` loop moved post-cp (not kept in place):** the old
  loop sat at L219–226, *before* extract-stock — with cp placed after
  extract-stock per spec, that loop would fail before cp ever ran
  (files only arrive via MU_SILICIUM_SRC in the old flow). Moving the
  identical 5-file loop to post-cp keeps the same check, now verifying
  the copied files. The dwc3 text patch (`apply_patch dwc3-host` L237 +
  4 INF grep asserts L238–241) never needed the binaries present, so it
  stays at step 11 after xhci-input, untouched.

## Gate interplay with heap2 (GCD)

- heap2 gate (L101–106 + guarded apply slot step 9c) **byte-untouched**
  and still first: absent `patches/memmap-heap2-fix.patch` (without
  `FD11_ALLOW_NO_HEAP2=1`) exits 1 before the vendor check, any copy, or
  build. Vendor staging check (L138) runs only after the gate passes —
  GCD verdict keeps priority, dry-testing override semantics unchanged.
- No FD build run in this lane (GCD gate); post-GCD sequence unchanged:
  heap2 patch lands → gate opens → this script stages vendor files →
  builds `out/SILICIUM_UEFI-windows11.fd`.

## Verification (host-only)

| Check | Result | Log |
|---|---|---|
| `bash -n scripts/fd-build-windows11.sh` | rc0 | `logs/phase-fd11vendor-bashn.log` |
| Harness `scripts/test-fd11vendor.py` (token order extract<cp<build, env token, staging+post-copy check tokens, refill commits, heap2-before-vendor order, dwc3-after-xhci, bash -n, live vendor sha256×5) | **PASS rc0** | `logs/phase-fd11vendor-harness.log` |
| Harness `--seed` (cp line removed in tmp copy `tmp/phase-fd11vendor/seed/`) | **FAIL rc1**, order assert (+ dependent post-copy assert), seed dir self-removed | `logs/phase-fd11vendor-seed.log` |
| Harness post-cleanup re-run | PASS rc0 | `logs/phase-fd11vendor-harness-postclean.log` |

Live vendor check embedded sha256 (DWC3VENDOR audit): XhciDxe.efi
`63cc92a0…` 98304 B, XhciPciEmulationDxe.efi `2b6b7290…` 40960 B, infs/
depex per audit table — harness falls back to audit-table strings if the
vendor tree is ever cleaned (explicit DEGRADED mode).

## Deliverables / cleanup

- `scripts/fd-build-windows11.sh` (edited, +25 net lines)
- `acpi/FD11VENDOR-AUDIT.md` (this file)
- `scripts/test-fd11vendor.py` (stdlib harness; PASS / seed-FAIL above)
- `logs/phase-fd11vendor-*.log` (bashn, harness, seed, harness-postclean,
  cleanup)
- Scratch `tmp/phase-fd11vendor/` deleted at lane end (verified in
  `logs/phase-fd11vendor-cleanup.log`); harness normal mode creates no
  scratch, `--seed` removes its own seed dir.
