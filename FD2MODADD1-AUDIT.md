# FD2MODADD1 audit — the +2 modules FD2 (94 inner) vs orig (92): named

Lane FD2MODADD1. LIGHT: no builds, no device/flash, no QEMU. Python
stdlib only, `nice -n 10`, ≤30s/run. Scratch only
`tmp/phase-fd2modadd1/` (deleted at end, verified absent). Logs:
`logs/phase-fd2modadd1-*.log`. `out/*.img` read-only (hash pinned in
harness before/after seed).

## Verdict

`FD2MODADD-NAMED` — **headline correction to the task premise: net +2
is gross +3/−1, not two added modules.** FD2-only = 3 ACPI modules
(AcpiTables, AcpiTableDxe, AcpiPlatform); orig-only = 1 (HakiShim).
All three added modules are ACPI-class by name and source INF — no
display/console/GOP/input token in any name — so none is a display-path
suspect by class; the display-relevant FD2 delta remains DisplayDxe's
DEPEX change on a *common* module (FD2BIN1 row 3), alongside the
SEC/DxeCore relink. UNKNOWN=0 for identity/presence/attribution.

## Method (FD2BIN1 reused, quoted)

> Extraction method (quoted from MEMMAP1/MEMMAPFD2 audits): Android boot
> header v1, kernel size at img+8, kernel at offset 2048, gzip via
> `zlib.decompressobj(31)` stopping at gzip EOF; plain = 464 B BootShim +
> 3145728 B FD; unused tail 388050 B (DTB) both sides.
> (FD2BIN1-AUDIT.md:20-23)

> Primary: FV/FFS header parse (stdlib), structures quoted from tree
> headers: `PiFirmwareVolume.h:87-150` (`EFI_FIRMWARE_VOLUME_HEADER`:
> FvLength@+0x20, Signature@+0x28=`_FVH`, HeaderLength@+0x30,
> ExtHeaderOffset@+0x34; ext-header size @+16) and
> `PiFirmwareFile.h:108-133` (`EFI_FFS_FILE_HEADER` 24 B: GUID,
> Type@+0x12, Size[3]@+0x14; types SEC=0x03, DXE_CORE=0x05, DRIVER=0x07,
> APPLICATION=0x09, FV_IMAGE=0x0B, FREEFORM=0x02) plus section types
> (PE32=0x10, TE=0x12, DXE_DEPEX=0x13, USER_INTERFACE=0x15, RAW=0x19;
> GUID_DEFINED DataOffset@+20, lines 363-380). Walk pattern follows
> prior project scripts `test-rtc513uefi.py` (inner-FV walk + LZMA
> `FORMAT_ALONE` decompress) and `test-secassert.py` (outer-FV
> first-FFS/SEC-TE walk).
> (FD2BIN1-AUDIT.md:35-44)

Walk logic reused verbatim from `scripts/test-fd2bin1.py`
(`embedded`/`fv_start`/`walk`/`inner_of`/`depex_guids`) in
`scripts/test-fd2modadd1.py`. Live re-extraction MATCHes every
FD2BIN1 audit token (img/FD/inner shas, 92/94, GUID diffs, sizes
71778/96338/15310/55348): no mismatch headline on identities.

## Task 1 — only-FD2 / only-orig modules exact (live actuals)

FD2BIN1 baseline (quoted, FD2BIN1-AUDIT.md:71-74,89-91):

> FD2-only 3 (`7E374E25-8E01-4FEE-87F2-390C23C606CD` AcpiTables,
> `9622E42C-8E38-4A08-9E8F-54F784652F6B` AcpiTableDxe,
> `CB933912-DF8F-4305-B1F9-7B44FA11395C` AcpiPlatform); common 91

| side | UI name | GUID | type | inner idx/off | FFS size / sha256 | PE32 (0x10) len / sha256 | DEPEX (0x13) |
|---|---|---|---|---|---|---|---|
| FD2-only | AcpiTableDxe | `9622E42C-8E38-4A08-9E8F-54F784652F6B` | 0x07 DRIVER | 81 / 6622024 | 96338 / `28c5c04f4d5d1571c9cd084adf457155878b7381ff536aaa1de377081a3ab0b6` | 96256 / `9a74611fc74ba00baa86ffabea9f944671d557f4b3aee099d142d1861da05711` | 18 B (below) |
| FD2-only | AcpiPlatform | `CB933912-DF8F-4305-B1F9-7B44FA11395C` | 0x07 DRIVER | 82 / 6718368 | 71778 / `44b04cb5e6b5f9492ea15ffd08e674216d31ddb6801f708502186c82960ff7ed` | 71680 / `d6a541cb8f23b2eb2bd3f6142379459a4eeb48c1714dc93213cc7c4e4c3b4d9a` | 36 B (below) |
| FD2-only | AcpiTables | `7E374E25-8E01-4FEE-87F2-390C23C606CD` | 0x02 FREEFORM | 83 / 6790152 | 15310 / `1e8067edecd47348efc42d96205fc25799c3011232649da3f2e87ea0229ea065` | — (9 RAW ASL payloads, FD2BIN1 row 7) | none → MODULE-ONLY |
| orig-only | HakiShim | `64478724-56DA-44F8-A2D8-0ADCE48D4F4D` | 0x09 APPLICATION | 78 / 4711464 | 55348 / `77b28ec8b9fc27aba70136ba27ff35e940bfabeb59672f7e1aa2647e76aea122` | 55296 / `89a57af6cc24a405196deea56e6eb7a607ddb45802925ff728ee71bf85333c45` | none → MODULE-ONLY |

Identities pinned: orig img `82aad9fb…07188` (1488896 B) / FD
`b908c665…e721` / inner 6664200 B `665ba6c7…d8a6`, 92 FFS;
FD2 img `c4ff708b…5c82` (1517568 B) / FD `0c30ac8a…c82f` / inner
8896520 B `3e985b62…179c9c`, 94 FFS. Common GUIDs = 91. Only-orig
count = **1** (not 0 — actuals govern over the task's "expect 0?").

## Task 2 — attribution + display-path relevance (by boot priority)

R01 row (HAKIOSDIFF-AUDIT.md:44, verbatim):

> | R01 | FD2 | `a71pkg-windows-acpi` DSC SerialPortLib drop | `a71.dsc:133` `SerialPortLib\|a71Pkg/Library/SecLogSerialPortLib/…` | override removed; SiliciumPkg default applies (patch comment) | library override dropped (not an FFS module); early-capable debug lib |

R01 adds no FFS module. Presence attribution of the added modules is
R03/R05/R06/R07, PE-content relink carries the R01 signature:

| module | presence step (HAKIOSDIFF quoted) | R01 signature in PE (live) | display-path relevance class |
|---|---|---|---|
| AcpiTableDxe | R05 (:48): "`a71.fdf:97-99` `#INF …AcpiTableDxe`, `#INF …AcpiPlatformDxe`, `#INF RuleOverride = ACPITABLE` \| all three uncommented \| DXE drivers added, post-DxeCore-init dispatch" | `DXE Heap\x00` ×1 + `ArmArchTimerLib.c` ×1 in FFS (FD2BIN1:89 "both also carry `DXE Heap` record (R01-linked)") | ACPI — source located: `Mu_Basecore/MdeModulePkg/Universal/Acpi/AcpiTableDxe/AcpiTableDxe.inf:2` "#  ACPI Table Protocol Driver", `:18` `MODULE_TYPE = DXE_DRIVER`. No display/console/GOP/input token. |
| AcpiPlatform | R05 (same row :48) | `DXE Heap\x00` ×1 + `ArmArchTimerLib.c` ×1 | ACPI — source located: `Mu_Basecore/MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatformDxe.inf:2` "#  Sample ACPI Platform Driver", `:11` `BASE_NAME = AcpiPlatform`, `:14` `MODULE_TYPE = DXE_DRIVER`. No display token. |
| AcpiTables | R03 (:46) "`a71/AcpiTables.inf` enabled" + R06 (:49) CSRT/MCFG ASL lines removed + R07 (:50) merged DSDT copy | none (no PE; counts 0/0) | ACPI payload — patch-created INF (`patches/a71pkg-windows-acpi.patch:65-72`: `Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf`, `FILE_GUID = 7E374E25-…`, `MODULE_TYPE = USER_DEFINED`); that path is absent in the live tree (a71 dir not present), class from patch+name. 9 RAW ASL tables (FD2BIN1 row 7). No display token. |
| HakiShim (orig-only) | removed by R03 (:46) component + R04 (:47) "`INF a71Pkg/Application/HakiShim/HakiShim.inf` \| INF line removed (comment only)"; HAKIOSDIFF:97 "the only true pristine-only FFS module dropped at/before FD2" | n/a (orig PE; `DXE Heap` ×0) | loader app, BDS-launched — source located: `Platforms/Samsung/a71Pkg/Application/HakiShim/HakiShim.inf:2` "#  Copy the HakiOS payload to its reserved address and start the loader.", `:12` `MODULE_TYPE = UEFI_APPLICATION`. No display token. |

Boot-priority read: the two added DXE_DRIVERs dispatch via DEPEX
(post-DxeCore, R05 class note), AcpiTables is FREEFORM data read by
AcpiPlatform (`AcpiPlatformDxe.inf:43` `PcdAcpiTableStorageFile`),
HakiShim is a BDS APPLICATION. None is SEC/PEI/DXE_CORE, none is
display-class. Static class only — no runtime/device claim.

## Task 3 — DEPEX / APRIORI

APRIORI1-AUDIT.md:10-14 (quoted): orig and FD2 APRIORI lists are
"byte-identical (71 GUIDs, same order)"; `:83-86` only-orig/only-FD2
APRIORI sets are both empty. Live cross-check here: APRIORI FFS
`FC510EE7-FFDC-11D4-BD41-0080C73C8881` 1164 B sha
`405231cc2c7fa5e7bd43dfe9f54d6c7baf4e89ec986efe46d266fac45db61e28`
both sides, 71 GUIDs, identical lists; none of
`9622E42C…`/`CB933912…`/`7E374E25…`/`64478724…` present either side
— added modules are excluded from APRIORI scheduling (DEPEX-gated).

DEPEX presence: FD2BIN1-AUDIT inventories no DEPEX for the added
modules (only DisplayDxe row 3), so from FD2BIN1 audit data alone the
class token is MODULE-ONLY for all. Live same-walk section parse
(this lane, FD2BIN1 `walk`+`depex_guids`):
AcpiTableDxe DEPEX-PRESENT 18 B sha
`0022af439073edb110be200c19f758b076f4c818405aa7254cbe64cf48498a99`,
one PUSH `13A3F0F6-264A-3EF0-F2E0-DEC512342F34` + END;
AcpiPlatform DEPEX-PRESENT 36 B sha
`616d136f42a097c5ac0b2cc8e187e832011ad6433b07da03c9e6e6729bb7e9cc`,
PUSH `FFE06BDD-6107-46A6-7BB2-5A9C7EC5275C` + PUSH
`13A3F0F6-264A-3EF0-F2E0-DEC512342F34` + END (consistent with
`AcpiPlatformDxe.inf:38-46` consuming AcpiTable + FirmwareVolume2
protocols, `[Depex] gEfiAcpiTableProtocolGuid`);
AcpiTables/HakiShim have no 0x13 section → MODULE-ONLY.

XHCI distinctness (XHCI1-AUDIT.md:10-14): pair `BEB12BEE…`
XhciPciEmulation + `B7F50E91…` XhciDxe is "ABSENT orig/FD2, PRESENT
FD16+FD17" via R20 `a71pkg-dwc3-host` — live harness confirms zero
XHCI GUIDs/names in orig and FD2 inner FVs. The XHCI pair is **not**
the +2 net delta (different GUIDs, different FD era).

## Harness

`scripts/test-fd2modadd1.py` (stdlib): live re-extraction/re-parse
read-only — pinned img/FD/inner shas, counts 92/94, only-FD2 set (3)
+ only-orig set (1) + common=91, per-module name/type/size/FFS-sha/
PE/DEPEX pins, R01 `DXE Heap` counts (1/1/0, HakiShim 0), APRIORI 71
identical + added GUIDs absent, XHCI pair absent both, audit tokens.
`--seed`: flips one PE byte of AcpiPlatform in a tmp copy of FD2
inner FV (`tmp/phase-fd2modadd1/seed-inner.bin`, removed by harness)
→ pinned FFS sha FAIL rc1, production img untouched. Exit 0/1/2.
Runs: `logs/phase-fd2modadd1-harness.log` (PASS rc0),
`logs/phase-fd2modadd1-seed.log` (FAIL rc1).

## Cleanup

Scratch `tmp/phase-fd2modadd1/` deleted after runs and verified
absent (`logs/phase-fd2modadd1-cleanup.log`); post-cleanup harness
PASS (`logs/phase-fd2modadd1-harness-postclean.log`) + `--seed` FAIL
rc1 (`logs/phase-fd2modadd1-seed-postclean.log`); `out/` img shas
unchanged (harness pins + seed untouched check).
