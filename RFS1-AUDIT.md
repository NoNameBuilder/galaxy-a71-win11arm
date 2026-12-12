# RFS1 audit — FD2-only RFS/Modify strings in BdsDxe (orig/FD16 comparison)

Lane RFS1. LIGHT: no builds, no device/flash, no QEMU/network, no
disassemblers. Python stdlib strings only, `nice -n 10`, ≤30s/run.
Scratch only `tmp/phase-rfs1/` (deleted at end, verified absent).
Logs: `logs/phase-rfs1-*.log`. `out/*.img` read-only (img/FD/inner/PE
shas pinned in harness).

## Verdict

`RFS1-TOKENS-NAMED` — the FD2-only interior string
`%a: Failed to Modify RFS Protection! Status = %r` @PE `0x56808`
(`RFS` @`0x5681d`, `Modify` @`0x56816`, phrase @`0x5680c`) is the sole
`RFS`/`Modify` occurrence in FD2 BdsDxe (whole-PE ×1 each), paired with
`Rfs` ×2 in the same FD2+ linked Qcom family (`PrepareRfsProtection`
@`0x54ce0`, `ProtectRfsSharedArea` @`0x553f0`). Orig BdsDxe has
`RFS`/`Rfs`/`Modify`/`RemoteFile` ×0 whole-PE and its analogous cluster
@`0x55e60` lacks the string. `RemoteFile` ×0 in every FD; `FileSystem`
×2 in every FD (BdsDxe-core `ProcessFileSystem`/`FileSystemCallback`,
not RFS). FD16 (and FD17) carry the identical census to FD2: phrase ×1
@`0x56c64`, `RFS` @`0x56c75` — present, not FD2-unique. Source-paired:
`RfsProtection.c:93` is the literal, in `ProtectRfsSharedArea()` (`:38`)
after `ScmSipSysCall(…, HYP_MEM_PROTECT_ASSIGN, …)` (`:91`); failure is
DEBUG-only (falls through to `exit:`/`return Status`), called from BDS
entry (`PlatformBootManager.c:122`) before `RegisterEBSCallback()` —
not a BootOrder actor, no boot abort on this path.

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
> GUID_DEFINED DataOffset@+20, lines 363-380).
> (FD2BIN1-AUDIT.md:35-44)

FD16/FD17 spot uses the FD17BIN1-quoted variant of the same method:
outer FV at FD+0, inner FV LZMA `FORMAT_ALONE` decompress of the
FV_IMAGE GUID_DEFINED section, inner walk base 8, UI-name from 0x15
sections (FD17BIN1-AUDIT.md:45-48), with FD16/FD17 BdsDxe PE shas pinned
from SCM1 (orig 415744 B/`99f91cc5…ee2`, FD2 435200 B/`3c9e77fb…f894`,
FD16 437760 B/`ff25c031…bdff4c`, FD17 437760 B/`b07c33a0…f7f21`).

Walk logic (`embedded`/`fv_start`/`walk`/`inner_of`) reused from
`scripts/test-exitbs1.py` (itself from `scripts/test-scm1.py`) in
`scripts/test-rfs1.py`. BdsDxe `6D33944A-EC75-4855-A54D-809C75241F6C`
type 0x07. Printable runs = ascii `[\x20-\x7e]{4,}` file-order.

## Task 1 — census (ascii counts per FD, live actuals)

| token | orig | FD2 | FD16 | FD17 |
|---|---|---|---|---|
| `RFS` | 0 | **1** @`0x5681d` | **1** @`0x56c75` | 1 @`0x56c75` |
| `Rfs` | 0 | **2** @`0x54ce7`,`0x553f7` | **2** @`0x550e7`,`0x557f7` | 2 @`0x550e7`,`0x557f7` |
| `Modify` | 0 | **1** @`0x56816` | **1** @`0x56c6e` | 1 @`0x56c6e` |
| `RemoteFile` | 0 | 0 | 0 | 0 |
| `FileSystem` | 2 @`0x54407`,`0x54430` | 2 @`0x54d5f`,`0x54da8` | 2 @`0x5515f`,`0x551a8` | 2 @`0x5515f`,`0x551a8` |
| `Failed to Modify RFS Protection` | 0 | **1** @`0x5680c` | **1** @`0x56c64` | 1 @`0x56c64` |
| `ProtectRfsSharedArea` (context) | 0 | 1 @`0x553f0` | 1 @`0x557f0` | 1 @`0x557f0` |

`RFS` ×1,
`Modify` ×1 and `Rfs` ×2 in FD2/FD16/FD17 are one linked family: the
`RFS`/`Modify` hits sit inside the single Modify-RFS DEBUG run; the
`Rfs` hits are function-name fragments `PrepareRfsProtection`
(FD2 @`0x54ce0`, `Rfs` @+7) and `ProtectRfsSharedArea`
(FD2 @`0x553f0`, `Rfs` @+7). `FileSystem` ×2 all builds = BdsDxe-core
runs `ProcessFileSystem` (token @run+7) + `FileSystemCallback`,
present in orig too — not RFS-family. `RemoteFile` ×0 everywhere: no
such string exists in any BdsDxe PE.

**MATCH EXITBS1, no headline drift**: FD2 window `[0x567a4:0x56da4)`
29 runs live-measured; Modify-RFS run @`0x56808`, SCM-locate @`0x569a0`,
Call-EBS-Callback @`0x56a00` (EXITBS1-AUDIT.md:57-89). Orig cluster
SFS run @`0x55e60` live-present; all three FD2-only interior strings
×0 whole-PE in orig (EXITBS1 Task 3).

## Task 2 — FD2 ±128 B window around Modify-RFS hit; orig ×0

Centre = `RFS` token @`0x5681d`; window `[0x5679d:0x5689d)` = 5 ascii
runs ≥4 (first/last edge-truncated by the window):

```
0x5679d A 'ailed to Create a New FV Boot Option! Status = %r'      (trunc. left)
0x567d0 A '%a: Failed to Initialize Boot Load Option! Status = %r'
0x56808 A '%a: Failed to Modify RFS Protection! Status = %r'
0x56840 A '[KEP] Failed to Unprotect Winload .text Section! Status = %r'
0x56880 A '[KEP] Failed to Reprotect Win'                          (trunc. right)
```

Context read: neighbours are generic BDS DEBUG literals of the same
linked cluster (boot-option create/init before; KEP Winload
unprotect/reprotect after) — no other RFS-specific string in-window.
The RFS semantics come from outside the window: PE fragment
`ProtectRfsSharedArea` @`0x553f0` (FD2) and source
`RfsProtection.c:91-93` (`ScmSipSysCall` with `HYP_MEM_PROTECT_ASSIGN`,
then the Modify-RFS DEBUG on `EFI_ERROR`), function
`ProtectRfsSharedArea()` @`:38`.

**Orig same-token: ×0.** `Modify RFS`, `RFS`, `Rfs`, `Modify`,
`RemoteFile` all ×0 whole-PE in orig (harness-asserted), so no orig
window exists; orig analogous cluster @`0x55e60` lacks the string
(Task 1 MATCH row).

## Task 3 — FD16/FD17 spot (present)

FD16 BdsDxe: Modify-RFS phrase ×1 @`0x56c64`, `RFS` @`0x56c75`,
`Modify`/`Modify RFS` @`0x56c6e`, full run @`0x56c60` — **present**,
same census counts as FD2 (shift +0x458 vs FD2 phrase `0x5680c`).
FD17 identical offsets/counts (extra spot row; PE sha differs
elsewhere, RFS strings not).

## Boot-priority read

`DeviceBootManagerBdsEntry()` (`PlatformBootManager.c:119`) calls
`ProtectRfsSharedArea();` (`:122`) at BDS entry, before
`RegisterEBSCallback();` (`:125`, EXITBS1/SCM1 chain): synchronous
hypervisor memory-protection assign for the RFS shared area via SCM
(`RfsProtection.c:91`), i.e. entry-time setup, not BootOrder selection.
The Modify-RFS literal fires only when that SysCall returns error; the
handler then DEBUGs and falls through (`:93-105` `exit:`/`return
Status`), and the BDS-entry caller discards the return — failure
prints, boot continues. Orig a71 `DeviceBootManagerLib` links no such
consumer (all tokens ×0). FD16/FD17 keep the FD2 behaviour verbatim.

## UNRESOLVED / gaps

- Runtime reach: whether the `HYP_MEM_PROTECT_ASSIGN` SysCall ran /
  succeeded on hardware, and whether the `:93` DEBUG ever fired — no
  device log in scope, no disassembly (CAPS). Strings + source only.
- `RemoteFile` gap (named, not hidden): token ×0 in all four PEs — the
  filesystem is reached via SCM/hypervisor memprot strings, never via a
  `RemoteFile` API literal in BdsDxe; no further string evidence exists
  to chase within CAPS.
- `PrepareRfsProtection` constructor/init path (`RfsProtection.c:110+`,
  SCM locate `:118-120` — the EXITBS1/SCM1 dedup question) not chased
  beyond the `:93` line; out of RFS1 scope.

## Harness

`scripts/test-rfs1.py` (stdlib): live re-extraction of orig/FD2/FD16/
FD17 read-only — pinned img/FD/inner/BdsDxe-PE shas, FFS 92/94/97/97,
ascii census `RFS`/`Rfs`/`Modify`/`RemoteFile`/`FileSystem` with pinned
offsets per FD, EXITBS1 anchors (window 29 runs, Modify-RFS @`0x56808`,
SCM @`0x569a0`, Call-EBS @`0x56a00`, orig SFS @`0x55e60`, orig tokens
×0), FD2 ±128 B window `[0x5679d:0x5689d)` 5 exact runs, FD2 `Rfs` runs
@`0x54ce0`/`0x553f0`, FD16/FD17 phrase @`0x56c64`, `RfsProtection.c`
exact lines 38/91/93 + `PlatformBootManager.c:119/122`, audit tokens.
`--seed` flips the `R` of `RFS` in a tmp copy of FD2 inner FV
(`tmp/phase-rfs1/seed-inner.bin`, removed by harness) → pinned inner
sha FAIL rc1, production img untouched. Exit 0/1/2. Runs:
`logs/phase-rfs1-harness.log` (PASS rc0), `logs/phase-rfs1-seed.log`
(FAIL rc1), plus post-cleanup pair.

## Cleanup

Scratch `tmp/phase-rfs1/` deleted after runs and verified absent
(`logs/phase-rfs1-cleanup.log`); post-cleanup harness PASS
(`logs/phase-rfs1-harness-postclean.log`) + `--seed` FAIL rc1
(`logs/phase-rfs1-seed-postclean.log`); `out/` img shas unchanged
(harness pins).
