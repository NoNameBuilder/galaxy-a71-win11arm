# XHCI1 audit — FD17-only APRIORI pair (XhciPciEmulation + XhciDxe) across orig/FD2/FD16/FD17

Lane XHCI1. LIGHT: no builds, no device/flash, no QEMU. Python stdlib
only, `nice -n 10`, ≤45s/run. Scratch only `tmp/phase-xhci1/` (deleted
at end, verified absent). Logs: `logs/phase-xhci1-*.log`.
`out/*.img` read-only (hash spot-checked in harness in-run).

## Verdict

`XHCI-PAIR-NAMED` — pair **ABSENT orig/FD2, PRESENT FD16+FD17 byte-identical**
(both FFS and PE). APRIORI1's "FD17-only" is vs orig/FD2 only (it never
checked FD16): FD16 also carries the pair at APRIORI idx53-54, so FD17
introduced nothing here vs FD16. Attribution = R20 `a71pkg-dwc3-host`
(FD11-era step, carried into FD16/FD17 builds). `UNKNOWN=0`.

## Method (FD2BIN1/FD17BIN1 reused, quoted)

> Extraction method (quoted from MEMMAP1/MEMMAPFD2/FD17DESC1):
> Android boot header v1, kernel size at img+8, kernel at offset 2048,
> gzip via `zlib.decompressobj(31)` stopping at gzip EOF; plain =
> 464 B BootShim + 3145728 B FD; unused tail 388050 B (DTB) both sides.
> (FD17BIN1-AUDIT.md:22-25, FD2BIN1-AUDIT.md:20-23)

> Primary: FV/FFS header parse (stdlib), structures quoted from tree
> headers in FD2BIN1-AUDIT.md: `PiFirmwareVolume.h:87-150`
> (`EFI_FIRMWARE_VOLUME_HEADER`: FvLength@+0x20, Signature@+0x28=`_FVH`,
> HeaderLength@+0x30, ExtHeaderOffset@+0x34; ext-header size @+16) and
> `PiFirmwareFile.h:108-133` (`EFI_FFS_FILE_HEADER` 24 B: GUID,
> Type@+0x12, Size[3]@+0x14; types SEC=0x03, DXE_CORE=0x05, DRIVER=0x07,
> APPLICATION=0x09, FV_IMAGE=0x0B, FREEFORM=0x02) plus section types
> (PE32=0x10, TE=0x12, DXE_DEPEX=0x13, USER_INTERFACE=0x15, RAW=0x19;
> GUID_DEFINED DataOffset@+20). Walk follows FD2BIN1 harness
> (`scripts/test-fd2bin1.py`: outer FV at FD+0, inner FV LZMA
> `FORMAT_ALONE` decompress of the FV_IMAGE GUID_DEFINED section, inner
> walk base 8, UI-name from 0x15 sections).
> (FD17BIN1-AUDIT.md:37-48)

APRIORI GUID list: FD2BIN1/APRIORI1 method — single RAW section (0x19)
payload split in 16 B chunks, each `uuid.UUID(bytes_le=chunk)` upper-case
(APRIORI1-AUDIT.md:44-46). Harness `scripts/test-xhci1.py` reuses
`test-fd17bin1.py` walk + `test-apriori1.py` parse verbatim (logic).

GUID→module mapping (cross-check vs APRIORI1-AUDIT.md:85,95 and patch
header `patches/a71pkg-dwc3-host.patch:9-11`):

| GUID (full) | UI name (0x15) | APRIORI1 idx (FD17) |
|---|---|---|
| `BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1` | XhciPciEmulation | 53 |
| `B7F50E91-A759-412C-ADE4-DCD03E7F7C28` | XhciDxe | 54 |

Live matches exactly; no other FFS carries these GUIDs or names on any side.

## Task 1 — presence/size/sha per FD (live actuals govern)

| side | img sha256 (size) | inner len/sha, modules | XhciPciEmulation `BEB12BEE…` | XhciDxe `B7F50E91…` |
|---|---|---|---|---|
| orig `out/Mu-hakios-orig.img` | `82aad9fb…07188` (1488896) | 6664200 / `665ba6c7…d8a6`, 92 | **ABSENT** (no GUID, no name, APRIORI 71 no-idx) | **ABSENT** |
| FD2 `out/Mu-a71-boot-bisect.img` | `c4ff708b…5c82` (1517568) | 8896520 / `3e985b62…179c9c`, 94 | **ABSENT** (APRIORI 71) | **ABSENT** |
| FD16 `out/Mu-a71-boot16-fd16.img` | `daf48e92…398a` (1564672) | 9232392 / `a6a29c24…c270`, 97 | **PRESENT** inner idx63, type 0x07, FFS 41266 B off 5214400 | **PRESENT** inner idx64, type 0x07, FFS 98352 B off 5255672 |
| FD17 `out/Mu-hakios-fd17.img` | `f155fde3…2d56` (1564672) | 9232392 / `060d51b0…fbcbc`, 97 | **PRESENT** inner idx63, type 0x07, FFS 41266 B off 5214368 | **PRESENT** inner idx64, type 0x07, FFS 98352 B off 5255640 |

FD16 img/FD/inner pins match FD17BIN1-AUDIT.md:29-30,60-62 exactly;
orig/FD2 match FD2BIN1-AUDIT.md:27-28,62-65. BootShim sha
`3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd` all sides.

Module detail (FD16 = FD17, byte-identical FFS+PE; offsets differ −32 B
in FD17 from earlier-module size deltas, content identical):

| module | FFS size / sha256 | sections | PE (0x10) len / sha256 @peoff 0xe58 |
|---|---|---|---|
| XhciPciEmulation | 41266 B / `4a1902155ae0c667be307da679f19ff086ffb86b00c2b71bcbee7bf8599fd45c` | [0x13 DEPEX 234 B, 0x10 PE32 40960 B, 0x15 UI 34 B] | 40960 B / `2b6b7290b9ddadd6c8c7e62a4e238ec445e37d992d31ca3a6f8743aaf8918ba6` |
| XhciDxe | 98352 B / `af3d11165a86f247c5576d72c7a8da63590e58bee428c3ea17e31a4291dd6ccb` | [0x10 PE32 98304 B, 0x15 UI 16 B] | 98304 B / `63cc92a03b6274ea7f0afa21b5eb7c16d7d252fa4cf15fff8c59b613c95b2b95` |

Size naming: FD17BIN1's "XhciDxe 98352 B, XhciPciEmulation 41266 B"
(FD17BIN1-AUDIT.md:67) = **FFS sizes**; embedded PE32 sections are
98304/40960 B (patch header `a71pkg-dwc3-host.patch:16-17`:
`XhciDxe.efi 98304 B sha256 63cc92a0…, XhciPciEmulation.efi 40960 B
sha256 2b6b7290…` — live PE shas match prefixes exactly).

APRIORI: orig 71 / FD2 71 / FD16 **73** / FD17 **73**; pair at idx53-54
(FD16 and FD17, between UsbfnDwc3Dxe idx52 and UsbBusDxe — live-checked
FD17 per APRIORI1:95-96, FD16 same live here). FD16-era pair presence is
corroborated by FD17BIN1 (97/97 GUID sets identical, Xhci pair in the
52 identical prebuilt-PE set, FD17BIN1-AUDIT.md:63-69,135-136).

## Task 2 — DWC3/USB-host tokens in XhciDxe PE (ASCII census)

FD17 XhciDxe PE32 (98304 B) vs FD16 counterpart: **byte-identical →
census identical**. Case-sensitive + case-insensitive substring counts:

| token | FD17 XhciDxe PE | FD16 XhciDxe PE |
|---|---|---|
| `dwc3` | 0 | 0 |
| `DWC3` | 0 | 0 |
| `usb` (lowercased bytes) | 19 | 19 |
| `USB` | 8 | 8 |
| `xhci` (lowercased bytes) | 21 | 21 |
| `Xhci` | 17 | 17 |
| `XHCI` | 1 | 1 |

Headline: `dwc3=0` in XhciDxe PE — no DWC3-named init string there; the
driver is generic xHCI (USB host-controller strings only). ASCII ≥4
strings matching dwc3/xhci/usb (case-insens.): 32 total, first 15 quoted:

1. `XhciDxe`
2. `Xhci.c`
3. `%a:%d ASSERT: (!(XHC_REG_BIT_IS_SET (Xhc, XHC_USBSTS_OFFSET, XHC_USBSTS_CNR)))`
4. `/local/mnt/workspace/CRMBuilds/BOOT.XF.3.1.1-00014-SC7180XWZB-1_20210623_055902/b/HY11_CompileTest/boot_images/QcomPkg/Drivers/XhciDxe/Xhci.c`
5. `%a:%d ASSERT: (Index < Xhc->UsbDevContext[SlotId].DevDesc.NumConfigurations)`
6. `XHCI: Don't support multi-TT feature for Hub now. (force to disable MTT)`
7. `XhcCreateUsbHc: BulkPollTimer creation failed with status %r`
8. `XhcCreateUsbHc: ControlPollTimer creation failed with status %r`
9. `XhcDriverBindingStart: failed to create USB2_HC`
10. `%a:%d ASSERT: (XhcIsHalt (Xhc))`
11. `XhcDriverBindingStart: failed to install USB2_HC Protocol`
12. `XhcDriverBindingStart: failed to install USB Port test Protocol`
13. `XhcDriverBindingStart: failed to locate UsbConfig protocol`
14. `XhcDriverBindingStop: failed to uninstall QcomUsbPortTestProtocol`
15. `/local/mnt/workspace/CRMBuilds/BOOT.XF.3.1.1-00014-SC7180XWZB-1_20210623_055902/b/HY11_CompileTest/boot_images/QcomPkg/Drivers/XhciDxe/XhciReg.c`

DWC3-host glue sits in the *emulation* PE (also `dwc3=0` there): census
`usb` lower=3, `xhci` lower=10, key quoted string
`XhcPciEmulationDriverBindingStart: Unable to configure USB in host mode, Status =  (0x%x)`
(+ `Unable to open USB Config Protocol…`), consistent with patch header
"opens the Qcom USB Config protocol, toggles the DWC3 to host mode"
(`a71pkg-dwc3-host.patch:26-29`) — mechanism via protocol, not a DWC3
string literal in either PE.

## Task 3 — attribution (R20, quoted)

HAKIOSDIFF-AUDIT.md R20 row (verbatim, line 63):

> | R20 | FD11 | `a71pkg-dwc3-host` | `DXE.inc`/`APRIORI.inc` UsbfnDwc3Dxe anchor | adds `XhciPciEmulationDxe.inf` + `XhciDxe.inf` to DXE.inc + APRIORI.inc | drivers added; **excluded post-hang** (FD11 only, cannot cause FD10) |

Patch content (`patches/a71pkg-dwc3-host.patch:60-62,71-72`):

> `+  INF Binaries/a71/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.inf`
> `+  INF Binaries/a71/QcomPkg/Drivers/XhciDxe/XhciDxe.inf`
> (in both `DXE.inc` and `APRIORI.inc`, after UsbfnDwc3Dxe, before UsbBusDxe — live idx53-54 insertion point)

FD17 build mapping (FD17HAKIOS1-AUDIT.md:66,69,85,94-95):

> | dwc3-host (`patches/a71pkg-dwc3-host.patch`) | `DXE.inc`, `APRIORI.inc` | APPLIES |
> | DWC3 vendor step (`vendor/dwc3-host/Binaries/`) | `uefi/Binaries/a71/QcomPkg/Drivers/XhciDxe`, `XhciPciEmulationDxe` | APPLIES (5 files byte-equal) |
> DWC3 vendor 5 files byte-equal after copy (XhciDxe.efi sha prefix `63cc92a0…`, XhciPciEmulationDxe.efi `2b6b7290…`)

FD16 build (FD16BUILD-AUDIT.md:31, quoted): patch order
`heap-fix, heap2-fix, el3-cnt-enable, xhci-input, dwc3-host` (dwc3-host
last, applied) — hence FD16 already carries the pair byte-identical to
FD17 (FD17BIN1:135-136 `xhci-input + dwc3-host + DWC3 vendor step ->
XhciDxe + XhciPciEmulation **byte-identical**`).

Absence basis (orig/FD2): both predate R20 (orig is pristine hakios;
FD2 = R01–R07 only per FD2BIN1/HAKIOSDIFF, none touches DXE/APRIORI Xhci
lines); live module counts 92/94 and APRIORI 71/71 with zero GUID/name
hits confirm. **Correction to task phrasing:** there is no FD16-era
absence — absence is orig/FD2-era (pre-R20); FD16 is the first of the
four FDs here that carries the pair, via the same R20 step.

Boot-priority read (static only): pair is DXE_DRIVER (0x07), APRIORI-
scheduled (Dependent=FALSE bypass per APRIORI1) idx53-54 in FD16/FD17
only — i.e. dispatched early-DXE (pre-UsbBusDxe) whenever present; in
orig/FD2 no such modules exist to schedule. No device claim made. `UNKNOWN=0`.

## Harness

`scripts/test-xhci1.py` (stdlib only): live re-extraction/re-parse of all
4 imgs read-only — pinned img/FD/inner shas+sizes, module counts
92/94/97/97, pair ABSENT orig/FD2 (GUID+name+APRIORI), PRESENT
FD16/FD17 (inner idx63/64, type 0x07, FFS 41266/98352 B + shas, PE
40960/98304 B + shas peoff 0xe58, APRIORI idx53-54, FD16≡FD17 bytes),
XhciDxe PE census (dwc3=0 DWC3=0 usb_lo=19 USB=8 xhci_lo=21 Xhci=17
XHCI=1, FD16≡FD17), emu census, audit tokens, in-run img hash stability.
`--seed`: flips `B7F50E91…` token in tmp audit copy
(`tmp/phase-xhci1/seed-AUDIT.md`, removed by harness) → FAIL rc1,
production audit untouched. Exit 0/1/2. Logs:
`logs/phase-xhci1-harness.log` / `-seed.log` (+ post-cleanup pair).

## Cleanup

Scratch `tmp/phase-xhci1/` deleted after runs and verified absent
(`logs/phase-xhci1-cleanup.log`); post-cleanup harness PASS + `--seed`
FAIL rc1 (`logs/phase-xhci1-harness-postcleanup.log`,
`logs/phase-xhci1-seed-postcleanup.log`); `out/` img shas unchanged
(harness in-run stability + probe log pins).
