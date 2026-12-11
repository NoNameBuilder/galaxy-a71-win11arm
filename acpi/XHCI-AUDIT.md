# USB XHCI + generated-input DXE gap audit (FVINV weakest link)

Host-only, no device. Lane CX (replacement parallel lane).
Context: `acpi/FVINV-AUDIT.md` (FD7 verdict: weakest link = BDS interactive
input; `UsbKbDxe` present, no XHCI/HCI driver in a71 or surya FV, no
`UiApp`, BootManagerMenu nav = `A71KeysDxe` phone keys only, ESP chain via
`MsBootPolicy`; `DisplayReEnablerDxe` missing → `patches/a71pkg-fv-trim.patch`).
Source tree (read-only): `/home/signalss/a71/uefi` (a71Pkg/suryaPkg DXE.inc +
APRIORI.inc, Mu_Basecore MdeModulePkg, Silicon QcomPkg/SamsungPkg, Binaries/).
Harness: `scripts/test-xhci-dxe.py` → `logs/phase-xhci-harness.log` (PASS
exit 0), `logs/phase-xhci-seed.log` (FAIL exit 1, UsbBusDxe stripped).

## Verdict

| Question | Answer |
|---|---|
| DWC3 host (XHCI) UEFI DXE exists in tree? | **No.** Generic EDK2 `XhciDxe` is present but PCI-bound (binds nothing on SM7150); the stock Qcom pair (`XhciDxe` + `XhciPciEmulationDxe`) used by 49 other Snapdragon platforms is **absent from this checkout** (Binaries/ = a71 only). Patch adds **no** Xhci module. |
| UiApp? | **Traced, packaged by patch (positive part).** EDK2-standard source present in tree, all runtime deps already in FD7 FV, phone keys emit exactly its navigation set. Two caveats: no BDS launcher hook found in tree (follow-up), FV size delta UNKNOWN pre-build. |
| USB keyboard in BDS? | **Still dead pre-boot.** `UsbKbDxe`+`UsbBusDxe` are packaged and ready, but no host-controller DXE binds the SM7150 DWC3, so nothing enumerates a keyboard. `A71KeysDxe` remains the only BDS input. Device test is arbiter for any future DWC3 DXE. |

## Module availability (paths in tree)

| Module | Path in tree | In a71 DSC chain? | In a71 FDF chain? | In FD7 FV? | Verdict |
|---|---|---|---|---|---|
| Generic `XhciDxe` | `Mu_Basecore/MdeModulePkg/Bus/Pci/XhciDxe/XhciDxe.inf` (GUID `B7F50E91-A759-412C-ADE4-DCD03E7F7C28`, `UEFI_DRIVER`) | No (only standalone `MdeModulePkg.dsc:300`) | No | No | Source present, **wrong binding** (PCI, see below). Dead if packaged. |
| Generic `EhciDxe` / `UhciDxe` | `Mu_Basecore/MdeModulePkg/Bus/Pci/EhciDxe/EhciDxe.inf`, `.../UhciDxe/UhciDxe.inf` | No | No | No | Same PCI binding; DWC3 is an XHCI part anyway. No addition. |
| Stock `XhciDxe` + `XhciPciEmulationDxe` | `Binaries/<board\|generic>/QcomPkg/Drivers/XhciDxe/XhciDxe.inf` (+ pair) — **referenced by 49 platform DXE.inc files, absent in this checkout** (`find Binaries -iname "*xhci*"` = 0; `Binaries/` contains only `a71/`; `git ls-files Binaries` = 1 entry) | n/a (binary INF) | No (a71/surya) | No | The proven Snapdragon mechanism upstream, **not obtainable/buildable here**. No addition. |
| `UsbfnDwc3Dxe` | `Binaries/a71/QcomPkg/Drivers/UsbfnDwc3Dxe/UsbfnDwc3Dxe.inf` (stock, used by a71); source variant `Silicon/Samsung/SamsungPkg/Drivers/UsbfnDwc3Dxe/` (GUID `0BF8B0C9-…` ≠ stock FV GUID `94F8A6A7-…`, proves a71 does **not** build the SamsungPkg source) | via stock INF (FDF-only binary precedent) | Yes (DXE.inc + APRIORI.inc) | Yes (110942 B FFS) | **Device/gadget** (`gEfiUsbFunctionIoProtocolGuid`), not host. Already present; no change. |
| `UsbBusDxe` | `Mu_Basecore/MdeModulePkg/Bus/Usb/UsbBusDxe/UsbBusDxe.inf` (`240612B7-…`) | Yes (`SiliciumPkg.dsc.inc` USB section) | Yes (DXE.inc + APRIORI.inc) | Yes (106036 B) | Present, ready consumer (`gEfiUsb2HcProtocolGuid` TO_START). Harness dep anchor. |
| `UsbKbDxe` / `UsbMassStorageDxe` | `Mu_Basecore/MdeModulePkg/Bus/Usb/…` | Yes | Yes | Yes (89650 / 89156 B) | Present, starved: no HC driver produces Usb2Hc. |
| `UiApp` | `Mu_Basecore/MdeModulePkg/Application/UiApp/UiApp.inf` (GUID `462CAA21-7614-4503-836E-8AB6F4662331`, `UEFI_APPLICATION`) | **No** in a71 chain (only `MdeModulePkg.dsc:408` standalone); grep over Platforms/Silicon/SiliciumPkg DSC/FDF/DXE.inc = 0 | No | No | Source present + EDK2-standard → **patch adds it** (FDF INF + DSC component). |
| Qcom platform host DXE (`qcdwc3`, `Usb3Dxe`, Renesas-style) | — | — | — | — | **None found.** `find` over Silicon/SiliciumPkg for `*xhci*/*usbhost*/*usb3*` (excl. Build): only `UsbPwrEnablerDxe`/`UsbPwrCtrlDxe` (power, not HC), Usbfn device stack, generic PCI HC drivers above. |

## PCI-vs-platform binding analysis (why generic XhciDxe is dead here)

Generic `XhcDriverBindingSupported()` (`Mu_Basecore/MdeModulePkg/Bus/Pci/XhciDxe/Xhci.c:1730`):
opens `gEfiPciIoProtocolGuid` on the handle, reads `PCI_CLASSCODE_OFFSET`,
requires Base `PCI_CLASS_SERIAL` (0x0C), SubClass `PCI_CLASS_SERIAL_USB`
(0x03), ProgInterface `PCI_IF_XHCI` (0x30); produces
`gEfiUsb2HcProtocolGuid`; sole PCD `PcdDelayXhciHCReset` (dec default
2000). On SM7150 the DWC3 controller is a **platform MMIO device**, not
behind any DXE PCI host bridge: Windows ACPI `\_SB.URS0` (`acpi/a71.dsl:246`)
carries `_CRS Memory32Fixed(0x0A600000, 0x000FC100)` and child `USB0`
(xHCI host, IRQs `0xA5` dwc_usb3 SPI133 etc. — see `acpi/USB-SDC-AUDIT.md`).
No `PciIo` handle ever appears for it in DXE, so `Supported()` returns
`EFI_UNSUPPORTED` for every handle: packaging generic XhciDxe = dead
module bloat in FV (extra FFS bytes, zero binding).

How other Snapdragon EDK2 platforms expose USB in UEFI: **stock Qcom XBL
binaries**, not EDK2 source. 49 platform `DXE.inc` files in tree package
the pair immediately before `UsbBusDxe`, e.g. `Platforms/Samsung/a52qPkg`
(Rennell SM7125 — also DWC3-without-PCIe, so the same problem):
`INF Binaries/generic/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.inf`
then `INF Binaries/generic/QcomPkg/Drivers/XhciDxe/XhciDxe.inf` (a52q
DXE.inc:74-75; same pattern in r8q/qrd8550/OnePlus/Realme/Nothing/…).
Inference (binary absent here, cannot be read): the Emulation DXE
presents a fake PCI-IO facade over the DWC3 MMIO XHCI register space so
the stock XhciDxe's PCI class check passes. That pair + its MMIO/PHY
handling is the missing module in this checkout — a71/surya simply never
packaged it (SM7150 sisters agree; neither stock extraction nor
Binaries/a71 has any Xhci entry).

## UiApp verdict

- **Present in tree:** `Mu_Basecore/MdeModulePkg/Application/UiApp/UiApp.inf`
  source-buildable (`UEFI_APPLICATION`). No platform in tree packages it
  (grep = 0); a71/surya boot via `BdsDxe` + `MsBootPolicy` +
  `BootManagerMenuApp` (FVINV chain) — UiApp is an EDK2-standard addition,
  not sister-confirmed.
- **Deps already in FD7 FV:** `HiiDatabase`, `ConSplitterDxe`,
  `GraphicsConsoleDxe`, `BdsDxe` — and `SetupBrowserDxe` (162438 B,
  currently orphaned per FVINV bloat list; UiApp is its consumer).
- **Input:** `A71KeysDxe` (`A71KeysCore.c:14-16`) maps Power→Enter (CR),
  VolDown→`SCAN_DOWN`, VolUp→`SCAN_UP` — exactly UiApp/SetupBrowser
  navigation. Usable with phone keys alone.
- **Buildability:** FDF INF alone is *not* enough for a source module
  (fv-trim precedent differs: DisplayReEnablerDxe was already a DSC
  component). UiApp is in no a71-chain DSC, so the patch adds the
  `SiliciumPkg.dsc.inc` [Components] line next to `BootManagerMenuApp`
  (shared-file precedent; FDF packaging stays a71-local in DXE.inc).
  **Not** added to APRIORI.inc: applications dispatch on demand;
  `BootManagerMenuApp` is likewise absent from APRIORI.inc.
- **Launcher gap (residual):** no in-tree path launches UiApp — Mu
  `BdsDxe/BdsEntry.c` has no FrontPage handling, `UefiBootManagerLib`
  registers only BootManagerMenuApp (`BmRegisterBootManagerMenu`,
  `PcdBootManagerMenuFile`), QcomPkg `PlatformBootManagerLib` has no
  UiApp/FrontPage reference. Packaged UiApp is therefore inert until an
  FD9 follow-up registers a hotkey/boot option. Patch lands packaging;
  launcher is explicitly out of FDF scope.
- **Size:** UNKNOWN pre-build. No `UiApp.efi` build artifact exists in
  tree (`Build/a71Pkg/{RELEASE,DEBUG}_CLANGPDB/AARCH64/` has neighbors:
  `BootManagerMenuApp.efi` 66048 B, `SetupBrowser.efi` 75264 B,
  `UsbBusDxe.efi` 20992 B, `UsbKbDxe.efi` 15872 B — RELEASE artifacts,
  not FD7 DEBUG FFS sizes). FD7 compressed headroom is 1549400 B
  (FVINV), so UiApp fits by inspection; exact delta only at rebuild.
  Harness prints UNKNOWN, invents nothing.

## Patch: patches/a71pkg-xhci-input.patch

Stacked **after** `patches/a71pkg-fv-trim.patch` (which is after
`patches/a71pkg-windows-acpi.patch`). Contents (UiApp-only positive,
Xhci negative — full citations in patch header):

- `Platforms/Samsung/a71Pkg/Include/DXE.inc`: + `INF
  MdeModulePkg/Application/UiApp/UiApp.inf` after BdsDxe (hunk anchors
  disjoint from fv-trim's DisplayDxe block; applies at offset +4 after
  fv-trim, harness rc0).
- `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc`: + UiApp
  [Components] line after BootManagerMenuApp (required to build the
  source module; untouched by windows-acpi/fv-trim).
- APRIORI.inc: **no hunk** (application precedent, above).
- NEGATIVE: no generic XhciDxe/EhciDxe/UhciDxe (PCI-bound, dead),
  no stock Xhci pair (absent from checkout), no Usbfn change.

DisplayReEnabler stack recap: fv-trim adds
`INF QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf` to
DXE.inc + APRIORI.inc inside `USE_CUSTOM_DISPLAY_DRIVER==1` (sister
surya packaging; already a DSC component via `QcomPkg.dsc.inc:54`).
This lane's patch does not touch that block; harness asserts
DisplayReEnabler present in both final .inc parses after stacking.

FD9 integration order: FD8 stack (`scripts/fd-build-windows8.sh`:
windows-acpi → moorea-fixed-acpi → memmap series → gic-timer) **+
fv-trim → xhci-input** as fatal patch steps (grep-assert UiApp INF in
DXE.inc + DSC line after apply, DisplayReEnabler as in fv-trim lane).
No build run in this lane; FD9 rebuild is the size/build arbiter.

## Exact missing-module spec (a DWC3 host DXE for SM7150)

What a real host DXE must provide (none of it exists in tree):

1. **Binding:** platform-MMIO driver (no PciIo): claim DWC3 at
   `0x0A600000` len `0xFC100` (URS0 `_CRS`), XHCI capability/op regs at
   DWC3 base (host mode), DWC3 global regs at +0xC100 (`Dwc3.h` in
   SamsungPkg tree has the register map — device-side driver already
   programs GCTL/GUSB2PHYCFG/GUSB3PIPECTL from the same base).
2. **Mode switch:** set `GCTL.PRTCAP` = HOST (value 1) — conflicts with
   stock `UsbfnDwc3Dxe` device mode in same FV; integration must decide
   ownership (UFP recovery vs host keyboard cannot both own DWC3).
3. **Clocks/PHY:** reuse present stock `ClockDxe` + `UsbPwrCtrlDxe`
   (XBL already leaves QUSB2/USB3 PHYs usable for device mode; host
   needs same PHY + SS phy reset sequencing in-driver). No evidence
   BootShim must change; unproven on device.
4. **Protocol:** produce `gEfiUsb2HcProtocolGuid` so existing
   `UsbBusDxe` enumerates; `UsbKbDxe` then works unchanged. Polling
   suffices initially (SPI133 `dwc_usb3` IRQ available from USB0 _CRS).
5. **Alternative:** fetch upstream stock pair
   (`Binaries/generic/…/XhciPciEmulationDxe` + `XhciDxe`) from full
   Silicium tree (absent in this a71-only checkout), package like
   a52q/pkg DXE.inc:74-75, and device-test whether the emulation
   facade understands SM7150 DWC3 (Rennell precedent only).

## Residual

USB keyboard in BDS still needs a controller DXE actually working on
SM7150 DWC3 — host evidence cannot prove it binds, enumerates, or
survives `UsbBusDxe` enumeration; **device test is arbiter**. Until
then: BootManagerMenu nav = `A71KeysDxe` phone keys (adequate for
UiApp once its launcher follow-up lands), automatic ESP boot via
MsBootPolicy unaffected. UiApp packaging without launcher = inert
(downside capped at FV bytes); Xhci packaging without DWC3 binding =
pure bloat (rejected).

## Files

- `patches/a71pkg-xhci-input.patch` — UiApp-only (DXE.inc + DSC.inc), Xhci negative
- `scripts/test-xhci-dxe.py` — stdlib harness (PASS / seed FAIL)
- `logs/phase-xhci-harness.log`, `logs/phase-xhci-seed.log`
- `acpi/XHCI-AUDIT.md` — this file

Harness asserts: fv-trim→xhci rc0 on pristine tmp copies (DXE.inc,
APRIORI.inc, SiliciumPkg.dsc.inc); UiApp present / XhciDxe +
XhciPciEmulationDxe absent / DisplayReEnabler present / UsbBus+UsbKb
present in final DXE parse; UiApp absent from APRIORI, DisplayReEnabler
present; dep asserts (Xhci⇒UsbBus vacuous-negative, UsbKb⇒UsbBus live);
added INF path exists in source tree (`Mu_Basecore/…`); UiApp size
UNKNOWN (no artifact). Seed strips UsbBusDxe line → UsbKb dep FAIL,
exit 1.

Scratch `tmp/phase-xhci/` removed at lane end; harness re-creates its
tmp patch-test copies on demand. Source tree untouched (read-only).
