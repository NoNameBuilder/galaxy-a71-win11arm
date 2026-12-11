# R08TRACE audit — HAKIOSDIFF R08 deep trace (PRE-DxeCore RED, FD3)

Host-only static + binary. No device ops, no Mu edits, no git ops.
Scratch only `tmp/phase-r08trace/` (deleted at end). Live tree
`/home/signalss/a71/uefi` read-only. Artifacts read-only:
`out/SILICIUM_UEFI-windows2.fd` (FD2/bisect, sha256 `0c30ac8a…82f`,
3145728 B, 71 desc), `out/SILICIUM_UEFI-windows5.fd` (FD3+ era artifact
used here: FD5 stack per `FDMEMMAP-AUDIT.md:31` =
`memmap-msa` → `memmap-fwregions` → `memmap-reserved` →
`memmap-reserved2` → `memmap-modem`, sha256 `b2aba292…f3a852`, 89 desc),
`out/SILICIUM_UEFI-windows10.fd` (FD10 corroboration, sha256
`11e99730…1dd`, 89 desc), `out/SILICIUM_UEFI-windows3.fd` (FD3 isolation:
R08+R09 co-bundled, sha256 `e5c80aaf…42954b2`, 75 desc).
Inputs: `acpi/ROWSTRIAGE-AUDIT.md` R08 row + suspect orders A/B,
`HAKIOSDIFF-AUDIT.md` row R08, `acpi/R0911TRACE-AUDIT.md` (joint-shrink
hypothesis, R09/R11 half), `acpi/R01TRACE-AUDIT.md` (format precedent),
`BISECT-PROTOCOL.md` classes A/B/C, `acpi/GAP529-AUDIT.md` §5 +
`acpi/GCD-AUDIT.md` + `acpi/SECPHIT-AUDIT.md` §3–§4 (margin models).
Logs: `logs/phase-r08trace-*.log`.

## 1. R08 identity (verbatim)

| | Verbatim |
|---|---|
| Pristine | `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:48` (live tree, byte-identical to pristine clone per HAKIOSDIFF): `{"DXE Heap", 0x97700000, 0x04500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},` — 71 descriptors (`gMemoryDescriptor[]` lines 22–108) |
| Our FD3 token | `patches/a71pkg-memmap-msa.patch:7,13–15`: pristine line deleted; emits `{"DXE Heap", 0x97700000, 0x03000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},` + `{"WLAN MSA", 0x9A700000, 0x00180000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},` + `{"DXE Heap Upper", 0x9A880000, 0x01380000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},` (71→73 desc) |

Class: **descriptor split/range** (HAKIOSDIFF row R08) — static data in
`gMemoryDescriptor[]`, no code/module/PCD change. Exact partition of
the pristine window (patch comment `:11–12`): head `0x3000000` +
WLAN `0x180000` + Upper `0x1380000` = `0x4500000`; window top
`0x9BC00000` unchanged. Named head shrinks `0x4500000 → 0x3000000`
(Δ `0x1500000`), bottom `0x97700000` unchanged. First FD: **FD3**
(co-bundled with R09 in the same FD3 build — no artifact exists with
pure R08 state; §3).

## 2. Timing mechanism — PRE-DxeCore, exact SEC/PEI path

R08 data is consumed once, in SEC, before any PHIT/HOB exists:

| # | Step (file:line) | R08 effect |
|---|---|---|
| 1 | `SecMain` `PlatformInitialize()` Sec.c:100 → `SerialPortInitialize()` :104 → `PrintFirmwareVersion()` :110 (WARN, suppressed on FD10 mask `0x80000040`) | predecessor context only; no descriptor read yet |
| 2 | **SEC heap lookup** `InitializeMemory()` called Sec.c:118 → `LocateMemoryRegionByName ("DXE Heap", …)` Sec.c:62, fallback `("DXE_Heap", …)` :63. Implementation `MemoryMapHelperLib/MemoryMapHelper.c:23` `AsciiStriCmp (RegionName, MemoryDescriptor[i].Name)` — full-string, case-insensitive, **first match wins** (:28 copy-out, :33 `EFI_NOT_FOUND`) | Pure R08: head name `DXE Heap` present at `0x97700000+0x3000000` → **FOUND, silent** (success path prints nothing). `DXE Heap Upper` cannot false-match (full-string compare, and head precedes it anyway) |
| 3 | Miss branch (not taken pure-R08): zero base+len check Sec.c:70–72 → `DEBUG (EFI_D_ERROR, "Failed to Locate \"DXE Heap\" Memory Region!\n")` :71 + return; SecMain returns :119–121 | direct-death path exists but R08 never triggers it standalone |
| 4 | `HobConstructor (base, found_len, base, base+found_len)` Sec.c:76 → PHIT `EfiMemoryBottom=0x97700000` (unchanged), `EfiMemoryTop=FreeTop=addr+len` | pure R08: top `0x9BC00000 → 0x9A700000` (Δ `0x1500000`); PHIT free range shrinks by same Δ |
| 5 | `MemoryPeim()` Sec.c:80 → `ValidateMemoryMap` MemoryInitPei.c:123 (overlap gate `:70–72` DEBUG + `:80 CpuDeadLoop()`) → `AddHob` per descriptor `:92–99`: `BuildResourceDescriptorHob` for every AddMem, `BuildMemoryAllocationHob (…, MemoryType)` for SYS_MEM | partition contiguous → gate passes. Pure R08 HOB delta vs pristine: +2 resource HOBs (WLAN+Upper) +1 allocation HOB (Upper Conv) = +144 B HOB list low-end; WLAN `MEM_RES`/`Reserv` gets resource HOB only, no allocation HOB |
| 6 | `BuildCpuHob` Sec.c:124, `PlatformPeim` :130, `ProcessLibraryConstructorList` :136, `DecompressFirstFv` :145, `LoadDxeCoreFromFv` :152 — FVMAIN dst / DxeCore image / MMU tables allocated **top-down inside the found PHIT segment** | smaller segment → less headroom over top-down consumers (modelled consumers ≈`0x9F5000` scale, SECPHIT §4; pure-R08 segment `0x3000000` clears them by >10×) |
| 7 | DxeCore entry → `DxeMain:275 CoreInitializeMemoryServices` → GCD prints + assert (FD10 `Gcd.c:2785–2791`; binary immediate `:2518`) → `:329–335 DxeMain: MemoryBaseAddress=…` → board dispatch AP1–AP8 at `:550` | R08 outcome already decided at step 2/4; GCD Length is downstream of PHIT free range (§4) |

What R08 touches, per surface:

- **FV**: nothing directly. Indirect only: FV decompress + DxeCore load
  (step 6) allocate inside the named segment, so pure-R08 segment
  shrink reduces their headroom (modelled still ample, §4).
- **HOB/PHIT**: yes — PHIT top (step 4) and +144 B HOB list (step 5).
- **Descriptor**: yes — the split itself (§1); +2 descriptors, +2
  resource HOBs, +1 Conv allocation HOB describing `DXE Heap Upper`
  *outside* the PHIT segment.
- **Debug routing**: **no**. Name preserved verbatim → lookup silent,
  no DEBUG line on the success path; the only R08-adjacent print is
  the step-3 failure literal R08 cannot trigger standalone. Debug
  channel identity is R01's linkage swap, not R08 data.

Timing verdict: **PRE-DxeCore RED-flag correct, mechanism = sizing
only standalone.** R08 is the sole nonzero-effect row besides R01
consumed before DxeCore entry (ROWSTRIAGE §Completeness), but unlike
R09 (name removal → proven FD9 hang) its name survives: SEC-FOUND,
PHIT shrinks `0x1500000`, boot proceeds (FDMEMMAP: "HIGH
(non-failing)"). Its danger is only joint (§4).

## 3. Binary evidence — windows2.fd vs windows5.fd (+ windows10/3)

Scope: raw counts whole-FD + parsed outer-SEC descriptor array
(stride `0x48`, array starts `SEC DEBUG/LOG` in both FDs; harness
`scripts/test-r08trace.py` asserts every cell live;
`logs/phase-r08trace-inventory.log` is the discovery parse,
`logs/phase-r08trace-allfds.log` sweeps all `windows*.fd`).

| Token / descriptor | FD2 `windows2.fd` (`0c30ac8a…`, 71 desc) | FD5 `windows5.fd` (`b2aba292…`, 89 desc) | FD10 `windows10.fd` (`11e99730…`, 89 desc) | Verdict |
|---|---|---|---|---|
| `WLAN MSA` (R08 token) | absent (raw 0) | present @`0xc6e8` `0x9A700000+0x180000` Reserv (`res=5 mem=0`) | present @`0xc6e8`, identical addr/len | **present FD3+ only** — R08's only token surviving verbatim into FD10 |
| `DXE Heap` head pure-R08 `0x97700000+0x3000000` | absent (pristine `+0x4500000` @`0xc340` instead) | absent | absent | **absent in every artifact** — pure-R08 state never built (§1) |
| `DXE Heap Upper` pure-R08 `0x9A880000+0x1380000` | absent | absent (R11-shifted tail `0x9A917000+0x12E9000` @`0xc850`) | absent (R18 rename) | **absent in every artifact** — shifted by R09 at first build |
| `DXE Heap` named (parsed) | present pristine `0x97700000+0x4500000` Conv | absent (raw `DXE Heap\0`=1, lookup literal only) | present R18 tail `0x9A917000+0x12E9000` Conv @`0xc850` | diverged; FD5 absence is R09, not R08 |
| `Failed to Locate "DXE Heap" Memory Region!` literal | present 1 @`0xb420` | present 1 @`0xb420` | present 1 @`0xb420` | present all (string presence ≠ firing; governed by parsed found-status) |
| SEC descriptor count | 71 | 89 (71→73 R08 →75 R09 →78 R11 →89 R12) | 89 | diverged (+18 net stack) |

FD3 isolation (`windows3.fd`, R08+R09 co-bundled, harness-asserted):
75 desc; `WLAN MSA` present @`0xc3d0` `0x9A700000+0x180000` Reserv;
`DXE Heap Upper` already R09-shifted `0x9A900000+0x1300000` @`0xc460`;
no parsed `DXE Heap` (raw count 1, lookup only); R09 tokens
`PIL CDSP Heap Tail`/`PIL ADSP` present. → R08 entered at FD3 attached
to R09; its head/Upper tokens were overwritten before any artifact
was frozen. All-FD sweep (`windows*.fd`): WLAN token identical
`0x9A700000+0x180000` in FD3–FD11; pure-R08 ranges in none.

## 4. Joint-shrink interaction with R09+R11 (GAP529 margins)

FD10 named segment `DXE Heap 0x9A917000+0x12E9000` (R18 rename of the
R11 tail) vs pristine `0x4500000`: total shrink `0x3217000` decomposes
exactly as R09 head conversion `0x3000000` (the *entire* pure-R08 head
re-carved `PIL CDSP Heap Tail 0x800000` + `PIL ADSP 0x2800000`
Reserv) + R08 WLAN carve `0x180000` + R09 NPU carve `0x80000` + R11
IPA carves `0x17000` (harness-asserted). The GAP529-modelled margins —
PHIT free `0x9F5000` (SECPHIT) / GCD Length `0x966000` vs Minimal
`0x1D2000`, margin ≥`0x794000` (GCD-AUDIT, re-stated GAP529 §5) — are
computed **inside the named segment only**, and in the FD10 joint
composition the WLAN MSA carve sits *below* the named bottom
`0x9A917000`, so R08 contributes **zero direct PHIT-free/GCD-Length
shrink in FD10**; its sole FD10 margin footprint is the +144 B HOB
list growth at the segment low end (plus descriptor count). Standalone,
pure R08 would shrink the PHIT segment by `0x1500000` vs pristine
(GCD-model Length ≈`0x3B83000−0x1500000` ≈`0x2A33000`, still
≈`0x2831000` above Minimal) — i.e. R08 alone consumes none of the
modelled margin to failure either. The FD10 margin erosion vs
pristine (GCD margin `0x39B1000 → 0x794000`) is R09's head conversion
+ name death and R11's tail definition executed on R08's partition
scaffold; R08 is the scaffold, not the shrink. A photographed FD10
Length below the model therefore falsifies the GCD model (live-state
divergence, GAP529 §4 residuals), not R08 sizing.

## 5. Predicted screen literal if fired + fix sketch

| Variant | Last screen line (exact) | Predecessor lines | Reachability |
|---|---|---|---|
| R08 direct (SEC lookup miss) | `Failed to Locate "DXE Heap" Memory Region!` (Sec.c:71, ERROR — visible under mask `0x80000040`) | SEC banner only (`PrintFirmwareVersion` Sec.c:46–49); **no** `DxeMain: MemoryBaseAddress`, **no** AP-driver line can precede (SecMain returns :119–121) | **Impossible pure-R08**: head name present (§2 step 2, binary §3). Fires only post-R09 pre-R18 (FD3–FD9 mode, proven FD9) — if photographed on an R08-inclusive-but-R09-free build it contradicts the patch; transcribe verbatim (outcome C) |
| R08 sizing (GCD Length) | `ASSERT [DxeCore] Gcd.c(2518): Length >= MinimalMemorySizeNeeded` (binary immediate; FD10-tree `:2791`) | `CoreInitializeMemoryServices:` + `  BaseAddress - 0x<BASE> Length - 0x<LENGTH> MinimalMemorySizeNeeded - 0x<MIN>` (Gcd.c:2785–2786) immediately above; no AP line precedes (dispatch :550) | Modelled-unreachable standalone (Length ≈`0x2A33000` vs Minimal `0x1D2000`, §4); unreachable jointly per GAP529 (all Length asserts modelled-dead) |

Fix sketch (1-line spec, no patch — coordinator owns patches): for
exclusion bisect, rebuild the FD3 stack **minus `a71pkg-memmap-msa`**
(re-anchor `memmap-fwregions` on the pristine `0x97700000+0x4500000`
head and carve `WLAN MSA 0x9A700000+0x180000` Reserv inside the
fwregions patch) so the named segment stays pristine-length until
R09 and R08's `0x1500000` head shrink is isolated; production
name-preservation belongs to the R09 fold prescribed in
`acpi/R0911TRACE-AUDIT.md` §Fix.

## 6. Harness

`scripts/test-r08trace.py` (stdlib): FD2/FD3/FD5/FD10 sha256+size pins,
raw token counts, SEC descriptor-array parse (counts 71/75/89/89,
pristine heap @`0xc340`, WLAN @`0xc3d0`/`0xc6e8` verbatim Reserv,
Upper shifts, pure-R08 head/Upper absent in every artifact), partition
+ shrink arithmetic (`0x3000000+0x180000+0x1380000==0x4500000`, FD10
decomposition, `0x966000−0x1D2000==0x794000`, page alignment),
patch-body tokens, pristine `MemoryMapLib.c:48`, live `Sec.c:62/63/71`
+ `:118/:145/:152` call tokens, `MemoryMapHelper.c:23` compare,
`MemoryInitPei.c:93/98` HOB-build tokens.
Seed `--seed`: copies `windows5.fd` to
`tmp/phase-r08trace/seed-windows5.fd`, flips parsed descriptor name
byte @`0xc6e8` `WLAN MSA`→`WLAN MSq`, seeded verify must FAIL rc1
(sha + raw count + parsed token), production FD untouched, seed
copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-r08trace.py` | PASS (rc0, 78 asserts), pre-cleanup | `logs/phase-r08trace-harness.log` |
| `python3 scripts/test-r08trace.py --seed` | FAIL as required (rc1) | `logs/phase-r08trace-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-r08trace-harness-postclean.log` |

Evidence logs: `logs/phase-r08trace-inventory.log` (FD2/FD3/FD5/FD10
parsed descriptors + shas), `logs/phase-r08trace-allfds.log` (all
`windows*.fd` sweep), harness/seed/postclean +
`logs/phase-r08trace-cleanup.log`.

## Cleanup

Scratch only `tmp/phase-r08trace/`; deleted before finish, verified
absent (`logs/phase-r08trace-cleanup.log`), harness re-run PASS
post-cleanup. No other paths written besides this audit,
`scripts/test-r08trace.py`, and `logs/phase-r08trace-*.log`.
