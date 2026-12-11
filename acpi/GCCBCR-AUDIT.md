# GCCBCR audit — correct BCR/GDSC access path for UKE SM7150 PHY (host-only)

Lane GCCBCR. Scratch `tmp/phase-gccbcr/` only (clone deleted at lane end,
verified empty). No device touched. **No Windows build performed or
claimed: no MSVC/WDK on this Linux host.** Deliverables:
`patches/uke-gccbcr-fix.patch`, `scripts/test-gccbcr.py`, this file,
`logs/phase-gccbcr-*.log`. Stacking (fresh clone
`MuxYang/uke-woa-repository@7051f4a6b0376fd01fc9b2f9d90ec65c7d826060`):
port1 → port2 → gccbcr, each `git apply --check` + `git apply` rc=0
(`logs/phase-gccbcr-apply.log`; full stack 7 files +510/−40, gccbcr
alone 2 files +32/−11).

**Verdict: Option B — firmware-owned. The patch REMOVES the port2
BCR/GDSC defines.** There was never a poke to rewire: port2 added two
unused defines plus TODO comments. The defines are a wrong-address
trap (any future `UkeUfsRegWrite(Ext, 0x77000)` would hit PA
0x1DFB000, past the BAR), so they are deleted and replaced with the
verdict comment. No code path changes.

## 1. MMIO map inventory (driver post-port2, pre-gccbcr state)

Base source: **ACPI `_CRS` translation only.** `UkeUfsMapRange`
(`uke_ufs_storport.c:15-43`) scans `PORT_CONFIGURATION_INFORMATION`
access ranges and maps the first in-memory range with
`RangeLength >= UFS_QCOM_BAR_MIN_LEN (0x3000)` via the single
`StorPortGetDeviceBase` call in the driver (`storport.c:27-34`),
storing the sole `MmioBase/MmioLength` (`uke_ufs.h:95-96`; one
assignment site, `storport.c:36-37`). No fixed-PA constants are used
as map bases anywhere in uke-ufs. All register access goes through
the two unchecked wraps (`uke_ufs.h:136-142`):
`StorPortReadRegisterUlong(Ext, (PULONG)((PUCHAR)Ext->MmioBase + Offset))`
and the write twin — `MmioBase + Offset` with no bounds check.

| Access form | Sites (code lines, comments excluded) | Notes |
|---|---|---|
| `UkeUfsRegRead` | 55 (hwinit 43, storport 11, def 1 in `uke_ufs.h`) | raw grep incl. comments = 56 |
| `UkeUfsRegWrite` | 55 (hwinit 44, storport 10, def 1) | |
| `StorPortRead/WriteRegisterUlong` | 1 + 1 | only inside the two wraps above |
| `StorPortGetDeviceBase` | 1 | `UkeUfsMapRange`, first `_CRS` range ≥0x3000, then returns |
| `MmMapIoSpace*` / `READ_REGISTER_*` / `readl`/`writel` | **0 / 0 / 0** in uke-ufs | no second mapping of any kind |
| GCC-offset defines | 2 (pre-patch), **0 after this patch** | `uke_ufs_hw.h:132-133`, zero code references pre-patch (grep: header only) |

Offset ranges actually touched (all `MmioBase`-relative, all inside
the BAR guards `MmioLength >= UFS_SM7150_PHY_END_OFF 0x3DDC` /
`>= UFS_SM7150_ICE_END_OFF 0xD004`):

| Region | PA | Offset in BAR | Size / evidence | Driver use |
|---|---|---|---|---|
| UFS HC | 0x1D84000 | +0x0000 | DT `ufs_mem` reg size 0x3000 (sdmmagpie, below); BAR-min guard 0x3000 | CAP 0x00, HCE 0x34, SYS1CLK_1US 0xC0, CFG0 0xD8, CFG1 0xDC, HW_VERSION 0xE4, CCAP 0x100, UICCMD/UTRL/UTMR doorbells — all HC defines ≤0x3000 |
| QMPv3 PHY aperture | 0x1D87000 | +0x3000 | `ufsphy_mem` reg `<0x1d87000 0xddc>` | 63-entry calibrate table (literal offsets 0x300C–0x3DC4), SERDES_START +0x3C00, PCS_READY poll +0x3D60, Rate-B @+0x30F0 |
| ICE | 0x1D90000 | +0xC000 | DT second reg `<0x1d90000 0x8000>` (`ufs_ice`) | VERSION/FUSE/BIST/ADVANCED_CONTROL at +0xC000+0x8…0x1000 |
| **GCC BCR/GDSC target** | **0x177000 / 0x177004** | **+0x77000 (pre-patch define)** | GCC-relative: base 0x100000 + 0x77000 | **never accessed; offset exceeds the 0x14000 BAR** |

Arithmetic that decides it: BAR = 0x1D84000 + 0x14000 → ends
0x1D98000. `MmioBase + 0x77000` = **0x1DFB000** — 0x23000 past the
BAR end, and not GCC (0x177000 is *below* the BAR base). Vendor
"clocks" in this driver are not GCC pokes at all:
`UkeUfsConfigureVendorClocks` (`hwinit.c:479`) programs Unipro MIB
attrs (CORECLKCTRL etc.) via UIC DME commands through HC registers,
and SYS1CLK_1US is an HC register (0xC0). Port1 code is identical in
this respect: same single `_CRS` mapping, same wraps, no GCC access.

UFS0 `_CRS` from `acpi/merged7/a71-merged7.dsl:429-457` (verbatim):

```
Device (UFS0)
{
    Name (_DEP, Package (0x02) { \_SB.PEP0, \_SB.GIO0 })
    Name (_HID, "QCOM24A5")
    Alias (\_SB.PSUB, _SUB)
    Name (_UID, Zero)
    Name (_CCA, Zero)
    Method (_CRS, 0, NotSerialized)
    {
        Name (RBUF, ResourceTemplate ()
        {
            Memory32Fixed (ReadWrite, 0x01D84000, 0x00014000)
            Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
            { 297 }
            GpioIo (Exclusive, PullDown, 0x0000, 0x0000, IoRestrictionNone,
                "\\_SB.GIO0", 0x00, ResourceConsumer, ,)
            { 119 }
        })
        Return (RBUF)
    }
```

One memory range (0x01D84000, 0x14000), IRQ 297, GpioIo 119. No GCC
range (no 0x177000, no 0x100000) anywhere in the UFS0 block — harness
asserts this on the extracted segment.

## 2. GCC reachability in the tree

- **uke-ufs:** no GCC map/access ever (inventory above; port1 same).
  `GCC` tokens in the driver are comments + the two deleted defines.
- **SCM / timer macros:** no clock path. Tree-wide `ScmCall`/`qcom_scm`
  grep over `drivers/` finds one comment (`uke-qtee.c:693`, secure
  invoke ABI), no calls from uke-ufs; uke-ufs "timer" is the AHIT
  idle-timer register field only (`uke_ufs_hw.h:196`). Stock
  UFSDxe.efi *does* locate an SCM protocol (strings in the A71 binary,
  sha256 `064d4a6b…038778`, SDM7150LA_Core build) — for secure
  operations (RPMB/key strings), with no GCC PA immediates found in a
  disassembly grep for 0x177000-class constants; the LK-derived
  sibling `UfsDxe.c` PreSetup pokes only HC/vendor/PHY-iso regs.
- **uke-soc-arb protocol:** `UkeArbClkVoteByGccOffset`
  (`drivers/common/tier3_km/uke_km_arb_client.h:237-255`) accepts
  only APCS vote offsets 0x52008/0x52010/0x52020 (and SM7675
  0x152008-class) mapped to three vote domains — BCR (a reset) and
  GDSC (a power domain) are not expressible through it. Irrelevant
  anyway: ADR-003 (`soc_arb_if.h:10`, `uke_soc_arb.c:13`) — "uke-ufs
  NEVER depends on or calls uke-soc-arb.sys". Standalone by design,
  and `build.py` asserts imports == `['storport.sys']`.
- **ClockDxe runtime:** only mention is SM7675 CPU OPP state
  (`hw_db.json` live_clockdxe_mhz). No Windows-reachable clock
  protocol call exists in uke-ufs (storport-only imports).
- **KMDF fixed-PA precedents (exist, but do not transfer):**
  `uke-qup-uart` maps GCC pages at fixed `UKE_GCC_PHYS_BASE
  0x00100000` via `MmMapIoSpaceEx`; `uke-usb-phy` maps a GCC page
  and only *reads* GDSCR/clock-off status bits. Both are KMDF,
  non-boot, SM7675 drivers. uke-ufs is a StorPort boot/dump
  miniport with dump-mode paths; it has zero `MmMapIoSpace` sites
  and no precedent for mapping a non-`_CRS` PA.

## 3. Options A/B/C verdicts

**Option A — BCR/GDSC inside the HC/PHY BAR: FALSE.**
Moorea stock DT (`tmp/phase-drivers2/moorea-pristine/docs/DTs/sdmmagpie.dts.filled.txt`,
read-only reference):
`ufsphy_mem@1d87000` reg = `<0x1d87000 0xddc>`, reg-names = "phy_mem"
only; `ufshc_mem@1d84000` reg = `<0x1d84000 0x3000>, <0x1d90000 0x8000>`,
reg-names = "ufs_mem", "ufs_ice" — no BCR/GDSC region in either.
Instead: `resets = <&clock_gcc GCC_UFS_PHY_BCR>` (reset-name
"core_reset") on the HC node, and `clock_gcc: qcom,gcc@100000`
reg = `<0x100000 0x1f0000>`, `#reset-cells = <1>`; GDSC is its own
node `ufs_phy_gdsc: qcom,gdsc@177004`, reg = `<0x177004 0x4>`,
`qcom,poll-cfg-gdscr`, enabled in overlay. Mainline agrees with
port2's own citation (`gcc-sm7150.c:2672-2678,2914`): BCR/GDSC are
resets/power-domains *of the GCC regmap*, while the PHY's own reset
inside the HC is CFG1 bit1 — already driven by `UkeUfsSm7150PhyPowerUp`.

**Option B — firmware-owned, miniport cannot reach, remove defines:
VERDICT.** Linux reaches BCR/GDSC only because the GCC *clock/reset
driver* owns them (DT `<&clock_gcc>`, GDSC power-domain) — a
different-driver ownership model, mirrored by the downstream
`ufs_qcom_power_up_sequence` (port2-cited `ufs-qcom.c:268-315`)
containing no BCR/GDSC poke: assert CFG1 soft-reset, calibrate,
deassert, serdes-start, PCS poll. In the UEFI/Windows boot path the
owner is firmware: XBL/UFSDxe must run the UFS HC+PHY (clocks on,
GDSC powered) before Windows can load from UFS at all, and port2
already assumes exactly this handoff for clocks/rails
(pre-patch `hwinit.c:760-762` "UFSDxe handoff assumed for
clocks/rails"; rails "PMIC/UFSDxe-owned" `hw.h:112-113`). uke's
`StopController` sets HCE=0 (HC-internal); nothing in the Windows
path collapses the GDSC. The miniport as built has no legal path:
single `_CRS` base, no GCC resource, no `MmMapIoSpace`, ADR-003
bars soc-arb, no SCM/clock protocol. Hence: delete the defines.

**Option C — correct PA via existing ioremap: REJECTED (premise
fails).** The driver "already does" no ioremap for another region
(0 `MmMapIoSpace` sites; sole map is `StorPortGetDeviceBase` over
`_CRS` ranges). Correct-PA poking would still need all three
UKEFIX §2 items, none of which exists today: (a) a GCC
`Memory32Fixed` (0x177000) resource in UFS0 `_CRS` (merged7 has
none — DSDT lane, out of scope here), (b) second-base plumbing in
`UkeUfsMapRange` + extension, (c) a sourced BCR/GDSC bit/poll
sequence (tree has offsets only — no GDSC status bit/poll reg
anywhere). If the firmware-handoff assumption ever fails on device
(PCS poll times out with clocks off), C-via-(a)+(b)+(c) is the
documented future path; it is not provable from this tree today.

## 4. Patch rationale

`patches/uke-gccbcr-fix.patch` (stacked port1→port2→gccbcr):
deletes `UFS_SM7150_GCC_UFS_PHY_BCR_OFF 0x77000u` /
`_GDSC_OFF 0x77004u` from `uke_ufs_hw.h`, replaces the three
TODO-register comment sites (`hw.h` ×2 regions, `hwinit.c` ×2) with
the verdict-B explanation (GCC-relative PA 0x177000/0x177004,
wrong-peripheral arithmetic 0x1DFB000, single-base/ADR-003/no-
protocol evidence, future (a)+(b)+(c) requirements). Behavior
unchanged: the defines had zero code references. Note on stacking
with `uke-wiring-fix.patch`: wiring's BCR comment hunk edits the
same `hw.h` comment block — apply gccbcr after port2 as specified
here (its comment supersedes wiring's NEGATIVE note); if wiring is
applied first, that one hunk needs a rebase.

## Harness

`python3 scripts/test-gccbcr.py` (stdlib):

- Live (clone present): `logs/phase-gccbcr-harness.log` → **PASS
  16/16** (defines removed, verdict tokens ×2 files, no RegWrite
  0x77000 in code, unchecked wrap, inventory counts
  RegRead/RegWrite 55/55 code sites, `StorPortGetDeviceBase`==1,
  `MmMapIoSpace`==0, `MmioBase` mapping assignments==1 in storport.c,
  PhyPowerUp def+call, PhyCal==63, vendor-clocks-via-UIC,
  ADR-003 token, merged7 UFS0 quote + no-GCC-range).
- Seed (`--seed`, reintroduces flipped define `0x77001u` in a tmp
  copy of hw.h): `logs/phase-gccbcr-seed.log` → **FAIL 15/16,
  exit 1** (`BCR/GDSC-defines-removed` only).
- Post-cleanup static (clone deleted; patch/audit/DSL tokens):
  `logs/phase-gccbcr-static.log` → PASS (see log; mode stated in
  output).

Recreate scratch (deleted at lane end, verified empty):
```sh
mkdir -p tmp/phase-gccbcr
git clone --depth 1 https://github.com/MuxYang/uke-woa-repository tmp/phase-gccbcr/uke
git -C tmp/phase-gccbcr/uke checkout 7051f4a6b0376fd01fc9b2f9d90ec65c7d826060
git -C tmp/phase-gccbcr/uke apply $PWD/patches/uke-ufs-sm7150-port.patch
git -C tmp/phase-gccbcr/uke apply $PWD/patches/uke-ufs-sm7150-port2.patch
git -C tmp/phase-gccbcr/uke apply $PWD/patches/uke-gccbcr-fix.patch
```
