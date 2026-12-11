# USB DWC3 host DXE external source hunt (lane DS)

Host-only, no device. Context (read-only): `acpi/XHCI-AUDIT.md` (CX: no DWC3
host DXE in Mu tree; generic `XhciDxe` PCI-bound; stock
`XhciDxe`+`XhciPciEmulationDxe` pair used by 49 Snapdragon platforms absent
from checkout, `Binaries/` = a71 only; `UsbfnDwc3Dxe` gadget only; UiApp
patch positive), `acpi/FVINV-AUDIT.md` (weakest link = BDS input via
`A71KeysDxe` phone keys only), `scripts/test-xhci-dxe.py`, FV size numbers
from DE lane (`acpi/FVSIZE-AUDIT.md` + `patches/a71pkg-fv-reclaim.patch`).
Original Mu tree `/home/signalss/a71/uefi` read-only throughout.
Harness: `scripts/test-dwc3-hunt.py` → `logs/phase-dwc3-harness.log` (PASS
exit 0), `logs/phase-dwc3-seed.log` (FAIL exit 1, GUID byte flip),
`logs/phase-dwc3-hunt.log` (pre-cleanup candidate inventory).

## Verdict

**POSITIVE — usable stock pair found externally.** The Qcom
`XhciPciEmulationDxe` + `XhciDxe` pair exists as downloadable prebuilt
`.efi` in three git repos (table below), with identical FILE_GUIDs
(`BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1` /
`B7F50E91-A759-412C-ADE4-DCD03E7F7C28`, both `DXE_DRIVER`) and an
identical 13-GUID depex set. Primary candidate for SM7150: the Rennell
(SM7125/SC7180X) build in `edk2-porting/edk2-sm7150` `Dxe/all/` — the only
SM71xx-family-native binaries, in the org repo built for this SoC (its
README lists "USB (need extra power supply)" as an available function).
`patches/a71pkg-dwc3-host.patch` packages it a52q-style (stacked after
xhci-input). **Caveats, all device-test-arbiter:** (1) patch is text-only;
FD11 must vendor the `.efi`/`.inf`/`.depex` files (exact list in patch
header) or the build fails loud at INF resolution; (2) emulation toggles
DWC3 to host mode, contending with stock `UsbfnDwc3Dxe` gadget ownership
in the same FV; (3) Renegade's SM7125 port has this pair commented out
with no binaries — SM71xx host mode is not proven there. Until a device
run binds it, USB keyboard in UEFI remains impossible and phone-keys-only
input stands (BootManager navigable, UiApp usable — CX verdict unchanged).

## Search log (repo + commit + query + hits; harness-embedded constants)

| # | Repo / source | Commit / scope | Query | Hits |
|---|---|---|---|---|
| 1 | gh api org listing | edk2-porting, 2026-12-11 | `GET /orgs/edk2-porting/repos?per_page=100` | 22 repos |
| 2 | gh code search | index | `XhciDwc3Dxe` | 8 hits, 2 repos — Intel Moorefield only |
| 3 | gh code search | index | `QcomUsb3Dxe` | 0 hits |
| 4 | gh code search | index | `Dwc3Dxe org:edk2-porting` | 36 (edk2-msm fdf.inc files) |
| 5 | gh code search | index | `XhciDxe org:edk2-porting` | 48 |
| 6 | gh code search | index | `XhciPciEmulationDxe` | 1644 (Project-Aloha per-device INFs dominate) |
| 7 | gh code search | index | `repo:edk2-porting/edk2-msm XhciPciEmulation` | 16 |
| 8 | gh code search | index | `repo:.../edk2-sm7150 xhci` (+2 queries) | rate-limited, logged |
| 9 | edk2-porting/edk2-msm | `e1952621f419f8db60ed28271264e1b5184c571d` | clone ls-tree + fdf grep | `EFI_Binaries` submodule `d097b8a8…`; sm8250/sm8150/sdm845 active, sm7125 commented, sm7150/surya absent |
| 10 | edk2-porting/edk2-msm-binary | pinned `d097b8a8bf3641e5e0c8b36ef1ac9d7cc1a0bd94`, main `1e0b95c06737…` | ls-tree grep xhci | 16 files / 5 SoC sets both revisions; sm7125 = 0, sm7150 = 0 |
| 11 | edk2-porting/edk2-sm7150 | `b8c0f5665c678ca695ccc11f53c4891d585d8e1c` | ls-tree grep xhci\|dwc3 | 13 paths; `Dxe/all` Rennell pair + `Dxe/usb` (= sdm845 hashes) pair |
| 12 | Project-Aloha/mu_aloha_platforms | `14ef986c8dd29dd82ef3067a1ebaa9cdd02450c1` | ls-tree grep xhci | 125 paths; per-device Binaries `.efi`+INF in git (Kona mtp8250 checked out) |
| 13 | Project-Silicium/Mu-Silicium | `08427148f2f344615b0106922aefdfaea6f1269c` | ls-tree grep xhci | 0 in main tree; `Binaries` = submodule `f878f9911485…` (160000), not in git |
| 14 | liliumbeta/Mu-Qcom (websearch surfacing) | `7b51bdd13b694ca71df61782140683ac30362772` | ls-tree grep xhci | 0; `Binaries` submodule `30a3c6c7…` |
| 15 | RenegadeProject/edk2-msm | api probe | exists? | 404 — org is `edk2-porting/edk2-msm` |
| 16 | Project-Silicium/{SiliciumPkg,mu-snapdragon-main} | ls-remote | exists? | 404 both (guessed names) |
| 17 | local Mu tree (read-only) | checkout | `grep -rl XhciPciEmulationDxe Platforms --include=DXE.inc` | **49 files** (9 `Binaries/generic` + 40 per-board); `find Binaries -iname *xhci*` = 0 |
| 18 | MID-PC/edk2-intel-mid | `735b6baf47be24b57677d33ce3c0de712f53a68d` | raw `XhciDwc3Dxe.inf/.c` | 1 source candidate (Intel Moorefield) |
| 19 | websearch | 2026-12-11 | Robotix22 MU-Qcom / Silicium forks | `liliumbeta/Mu-Qcom`, `mat-777/Mu-Qcom` surfaced; liliumbeta cloned (#14) |

**49-platform claim (CX audit) — resolved:** verified locally, 49
`DXE.inc` files reference the pair: 9 via `Binaries/generic/…`
(incl. Samsung a52q, SM7125 Rennell — the DWC3-without-PCIe sister
closest to SM7150) and 40 via per-board `Binaries/<board>/…`. The
`Binaries/` tree itself is a git submodule in upstream Mu-Silicium
(`f878f991…`) and Mu-Qcom forks — its contents (incl. `generic/`) are
**not downloadable from git**; this checkout's submodule content is
a71-only. Downloadable equivalents of the same stock modules are the
three repos in the candidate table.

## Candidates

| Candidate | Source (repo @ commit, path) | Emulation .efi | XhciDxe .efi | Verdict |
|---|---|---|---|---|
| **Rennell pair (PRIMARY)** | edk2-porting/edk2-sm7150 @`b8c0f566…`, `Dxe/all/` | 40960 B `2b6b7290…` | 98304 B `63cc92a0…` | **USABLE (FD11 vendoring + device test).** Only SM71xx-family build (BOOT.XF.3.1.1-00014-SC7180XWZB-1, RennellWP_Core); repo targets SM7150 and claims USB works. No `.inf`/`.depex` in repo — templates from Mu-Aloha Kona (below). |
| Kona pair | Project-Aloha/mu_aloha_platforms @`14ef986c…`, `KonaPkg/Device/qcom-mtp8250/Binaries/…` | 45056 B `3454ff01…` | 94208 B `ec97362e…` | USABLE fallback 1. Same GUIDs/depex, INF files ready-made (UEFIReader autogenerated, `DXE_DRIVER`). SM8250 base class `0xA600000` = SM7150. |
| Renegade sm8250 pair | edk2-porting/edk2-msm-binary @`d097b8a8…` (pinned submodule), `Drivers/sm8250/` | 45056 B `8d0a59fe…` | 94208 B `43a63682…` | USABLE fallback 2. Proven active in Renegade sm8250 FDF. Same sizes as Kona (different build hashes). |
| sm8150 WP pair | edk2-msm-binary @`d097b8a8…`, `Drivers/sm8150/WP_Binaries/` | 49152 B `856172c0…` | 98304 B `b0c9bf0f…` | Fallback 3. Has `Supported()` core# check; BOOT.XF.3.0.1 SC8180X build. |
| sm7325 pair | edk2-msm-binary @`d097b8a8…`, `Drivers/sm7325/` | 45056 B `fa5962ff…` | 94208 B `488818e4…` | Fallback 4 (sm8350-boot build per strings). |
| sdm845 pair | edk2-msm-binary @`d097b8a8…` + edk2-sm7150 `Dxe/usb|use/usb` (identical hashes) | 36864 B `d833027a…` | 90112 B `4eb32cb5…` | Fallback 5. Oldest build (SDM845WP); edk2-sm7150's own `Dxe/usb` copies are these verbatim. |
| msm8998 pair | edk2-msm-binary @`d097b8a8…`, `Drivers/msm8998/` | 40960 B `698ade6e…` | 98304 B `ada48df9…` | Rejected (MSM8998-era, DWC3 base differs). |
| Intel `XhciDwc3Dxe` (source) | MID-PC/edk2-intel-mid @`735b6baf…`, `Silicon/Intel/MoorefieldPkg/Drivers/XhciDwc3Dxe/` | — (source, BSD-2-Clause-Patent) | — | **Not usable as-is.** `DXE_DRIVER` GUID `3F1A5C72-…`, registers a NonDiscoverable xHCI device for generic XhciDxe via `PcdDwc3Base` — validated *pattern*, but PHY/VBUS code is Moorefield PMIC (`ScuIpcLib`, SMB1357 charger, UTMI/ULPI) + IntelPkg deps. Port = rewrite, not vendoring. |
| Generic EDK2 `XhciDxe` | in Mu tree (CX) | — | — | Dead here (PCI-bound, CX §PCI-vs-platform). Unchanged. |

## Compatibility (primary pair, host evidence)

| Aspect | Finding |
|---|---|
| Module type / GUIDs | Both `DXE_DRIVER` (PE subsystem 11 harness-asserted; INF `MODULE_TYPE` parsed). Emulation `BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1`, XhciDxe `B7F50E91-A759-412C-ADE4-DCD03E7F7C28` (= generic XhciDxe GUID; Renegade FDF uses same FILE GUIDs). |
| Protocols | Emulation **consumes** Qcom USB Config protocol; **produces** a fake PCI root-bridge/IO facade + DevicePath. Stock XhciDxe consumes that PciIo (class 0x0C/0x03/0x30 check passes against the facade) and produces `gEfiUsb2HcProtocolGuid` for existing `UsbBusDxe`→`UsbKbDxe`. |
| Discovery / base | **Not hardcoded, no PCD.** Emulation strings (all variants): "Unable to open USB Config Protocol" / "configure USB in host mode" / "get core type" / "get core base address". a71 stock `UsbConfigDxe` (in FV) exports exactly `UsbConfigGetCoreBaseAddr`, `UsbConfigConfigUsb`, `UsbConfigToggleMode`, `UsbConfigGetCoreNum` — so SM7150's DWC3 base (`0xA600000`, URS0 `_CRS` per CX) is supplied by a71's own driver, not baked into the borrowed binary. Depex: emulation's 13 GUIDs ⊆ a71 `UsbfnDwc3Dxe.depex` set (harness: 13/13 overlap; incl. `gEfiVariableWriteArchProtocolGuid` `6441F818…`, DriverBinding `18A031AB…`). |
| PHY / clocks | Via UsbConfig (host-mode toggle) + already-present `ClockDxe`/`UsbPwrCtrlDxe`. XBL leaves QUSB2/USB3 PHYs usable (device mode works today). No BootShim change expected; unproven for host mode on device. |
| Debts / conflicts | Host toggle vs `UsbfnDwc3Dxe` gadget ownership (CX spec §2) — UFP recovery may lose USB; ESP/UFS boot unaffected. VBUS: edk2-sm7150 README "need extra power supply" — OTG host VBUS sourcing on a71 unproven. |
| License | Repos carry BSD-2-Clause (edk2-msm, Mu-Aloha, Mu-Silicium; edk2-sm7150 has no LICENSE file) but the `.efi` blobs are Qcom stock XBL extracts — same proprietary-blob status as the 42 stock drivers already in the a71 FV (extract-stock precedent). No new license category introduced. |

## Renegade mechanism (edk2-porting/edk2-msm @`e1952621…`)

Renegade does **not** use a DWC3 MMIO DXE driver. It packages the same
stock pair as raw FDF `FILE DRIVER = <GUID> { SECTION PE32 = …; SECTION
UI = … }` blocks pointing into the `Platform/EFI_Binaries` submodule
(= edk2-msm-binary repo, pinned `d097b8a8…`): active on sm8250, sm8150
(WP_Binaries), sdm845, sm7325, msm8998 — i.e. **PCI-emulation over the
DWC3 XHCI register space, base obtained via USB Config protocol**
(mechanism identical across all builds; sm8150/msm8998 add a
`Supported()` core-type print). Two negative data points for SM71xx:
sm7125's pair is **commented out** in `dxe.fdf.inc` (GUIDs
`beb12bee…`/`b7f50e91…` present, sections disabled) and no sm7125
binaries exist in either pinned or HEAD (`1e0b95c…`) binary-repo
revisions; `Platform/Xiaomi/sm7150/surya.fdf.inc` packages only
UsbConfig/UsbPwrCtrl/UsbfnDwc3 — **Renegade SM7150 also has no USB
host**. The SM7150 USB claim comes solely from the separate
edk2-sm7150 repo (Rennell `Dxe/all` pair, README "USB (need extra
power supply)").

## Consequence for BDS input

With the pair vendored and binding on device: emulation toggles DWC3
host → stock XhciDxe binds the facade → `UsbBusDxe` enumerates →
`UsbKbDxe` works in BDS/UiApp. **Without a successful device run none
of that is proven** — host evidence covers module identity, mechanism,
depex satisfiability in the a71 FV, and size fit only. Until then the
CX/FVINV verdict stands: USB keyboard in UEFI is impossible,
`A71KeysDxe` phone keys are the only BDS input (BootManagerMenu
navigable, UiApp usable once its launcher lands), automatic ESP boot
unaffected.

## Patch + FD11 integration

`patches/a71pkg-dwc3-host.patch` (POSITIVE, text-only): +2 INF lines in
`DXE.inc` and +2 in `APRIORI.inc` after `UsbfnDwc3Dxe`, before
`UsbBusDxe` — byte-for-byte the a52qPkg placement (DXE.inc:74-75,
APRIORI.inc:65-66) with a71-local `Binaries/a71/…` paths. Stacked after
`patches/a71pkg-xhci-input.patch` (after `a71pkg-fv-trim.patch`); anchors
disjoint from both. No PCDs needed. Harness rc0 on pristine tmp copies
(the fv-trim/xhci-input patch files are currently absent from
`patches/` — harness logs this and applies on pristine; re-run with
them present to prove the full stack).

FD11 steps: (1) vendor the 5 files listed in the patch header
(Rennell `.efi` pair + Kona INF/depex templates) into
`Binaries/a71/QcomPkg/Drivers/{XhciDxe,XhciPciEmulationDxe}/`;
(2) add dwc3-host as fatal patch step after xhci-input in the FD11
build script, grep-assert both IN INF lines in DXE.inc/APRIORI.inc;
(3) build — FVMAIN auto-sizes (`NumBlocks=0`, DE lane): pair adds
139264 B uncompressed PE worst-case against FD9 FVMAIN_COMPACT free
1533952 B (FD8: 1548728 B); no reclaim needed (DE verdict: reclaim
NO-OP, do not remove SetupBrowser — UiApp consumes it); compressed
delta UNKNOWN pre-build; (4) device test is arbiter — if Rennell pair
does not bind, retry fallbacks in table order (Kona → Renegade sm8250
→ sm8150WP) before declaring SM7150 host impossible; watch for
UsbConfig core-type rejection and UsbfnDwc3Dxe mode contention.

## Files

- `patches/a71pkg-dwc3-host.patch` — POSITIVE pair packaging (DXE.inc + APRIORI.inc), FD11 vendoring list in header
- `scripts/test-dwc3-hunt.py` — stdlib harness: search-log constants, binary/PE/GUID/depex/size asserts, tmp-clone re-creation on demand, patch rc0; `--seed` GUID byte flip → FAIL exit 1
- `logs/phase-dwc3-hunt.log`, `logs/phase-dwc3-harness.log` (PASS), `logs/phase-dwc3-seed.log` (FAIL)
- `acpi/DWC3-AUDIT.md` — this file

Scratch `tmp/phase-dwc3/` (5 clones: edk2-msm, edk2-msm-binary,
edk2-sm7150, mu-aloha, mu-silicium/mu-qcom-lilium probes) removed at
lane end; harness re-clones sparse on demand. Mu source tree untouched.
