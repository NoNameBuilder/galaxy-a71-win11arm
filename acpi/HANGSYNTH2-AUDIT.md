# HANGSYNTH2-AUDIT — hang ruled-out registry v2 + device decision tree v2 (host-only docs)

Scope: synthesis from audits ONLY. No new source/binary traces, no device
ops, no Mu edits, no builds, no git. Scratch only
`tmp/phase-hangsynth2/` (deleted at end). Logs `logs/phase-hangsynth2-*.log`.
Supersedes registry/matrix in `acpi/HANGSYNTH-AUDIT.md` (v1 LH-a..d + 17-row
matrix); v1 rows RO-01..10 are carried, split, or closed below by the
post-v1 lanes (FALSEASSERT, GCD2357, PAGEASSERT, FBSERIAL, CNTVCT, HOBPOOL,
CAP128, EFIERR, IMGATTR, PAGETBL).

## 0. Snapshot inventory (snapshot-or-absent, stated each)

| Input | Snapshot state |
|---|---|
| `acpi/HANGSYNTH-AUDIT.md` | PRESENT — v1 registry LH-a..d + matrix MX-A1..D3 (233 lines) |
| `acpi/FALSEASSERT-AUDIT.md` | PRESENT — 24 literal / 23 compiled FALSE, 22 early modelled-dead |
| `acpi/GCD2357-AUDIT.md` | PRESENT — Gcd2357 closed numerically, max end `0x1FCB00000` |
| `acpi/PAGEASSERT-AUDIT.md` | PRESENT — `:528` + Page.c:2171 twins modelled-unreachable |
| `acpi/FBSERIAL-AUDIT.md` | PRESENT — FB write path bounded, LH-d block closed modulo counter |
| `acpi/CNTVCT-AUDIT.md` | PRESENT — physical-counter poll, freeze = EL3-only residual |
| `acpi/HOBPOOL-AUDIT.md` | PRESENT — no pool overflow, joint margin `0x966088` |
| `acpi/CAP128-AUDIT.md` | PRESENT — cap is `#define` 128, FD10 89 (`Cap128`) |
| `acpi/EFIERR-AUDIT.md` | PRESENT — `ASSERT_EFI_ERROR` 0/5 reachable on FD10 |
| `acpi/HANDLEDB-AUDIT.md` | **ABSENT** at snapshot (checked twice this lane) — 283 verdict rests on EFIERR only |
| `acpi/IMGATTR-AUDIT.md` | PRESENT — `MemProt339` path modelled-unreachable (`EFIERR` absent in its snapshot header, now present) |
| `acpi/PAGETBL-AUDIT.md` | PRESENT — no page-table pool, 47 pages, `M_mmu` closed |
| `acpi/SECASSERT-AUDIT.md` | **ABSENT** at snapshot — SecMain rows rest on HANGSYNTH-v1/SECMAIN-cited evidence |
| `PRISTINEBUILD-AUDIT.md` | PRESENT — pristine FD sha `ad1800f0…`, image `d6fb941a…20923be7`, 71 desc |
| `BISECT-PROTOCOL.md` | PRESENT current (372 lines, GUIDE6 Stage 1.5 pristine branch A1/A2 folded in) |

Exact appendix fragments also taken verbatim from landed cited audits
CHKSUM2 (CheckSum118 screen line), SECMAIN, VALMEM, EXCHANDLER, ENVDXE —
audits only, no new traces.

## 1. Registry v2 (29 rows: DEAD 27, LIVE 2)

REGISTRY-V2-ROWS: 29 DEAD=27 LIVE=2

Hypothesis → verdict → audit → kill-evidence (one line each).
`DEAD` = modelled-unreachable on FD10 (firing verbatim falsifies the
model, §2(i)); `LIVE` = cannot be closed host-side.

| Row | Hypothesis | Verdict | Audit | Kill-evidence |
|---|---|---|---|---|
| RO2-01 | Length×3 #1: `Gcd.c(2518)`/`(2791)` `Length >= MinimalMemorySizeNeeded` | DEAD | HANGSYNTH RO-01, GAP529/GCD cited | Modelled Length `0x966000–0x9C5730` vs Minimal `0x1D2000`, margin ≥`0x794000` |
| RO2-02 | Length×3 #2: `MemoryProtectionSupport.c(529)` `(*Length & 0xFFF) == 0` | DEAD | HANGSYNTH RO-02, PAGEASSERT §1 | Every gap operand page-aligned by construction/guard (MEMPROT3) |
| RO2-03 | Length×3 #3: `CheckSum.c(118)` `(Length & 0x1) == 0` | DEAD | HANGSYNTH RO-03, CHKSUM2 | Both FD FV HeaderLength `0x48` (×2, GenFv %8 construction), sha-pinned |
| RO2-04 | `CheckSum118` promoted to rank #1 (ASSERTSCAN round-2) | DEAD | HANGSYNTH RO-04, CHKSUM2 §4 | Fact conceded, inference rejected: GenFv+FD-integrity guard stronger; stays #3 |
| RO2-05 | `:529` splits leading `:650` / middle `:685` / tail `:721` each reachable | DEAD | HANGSYNTH RO-05, MEMPROT3 | All 3 refuted: leading GCD[0]=0 structural, tail `(1<<bits)` structural, middle iter≥2 callee-ALIGN_VALUE aligned |
| RO2-06 | `:528` `(*PhysicalStart & 0xFFF) == 0` fired on modelled FD10 | DEAD | PAGEASSERT §1, §4 | Operands are aligned endpoints or endpoint−aligned `RemainingLength`; no FD10 entry qualifies |
| RO2-07 | Page2171 merge-length expr `Page.c(2171)` (+twins 2170/2212/2245) | DEAD | PAGEASSERT §2, §4 | GCD-run conversion asserts; all boundaries aligned-set/page-splits, first Reserved run aligned, other branches absent FD10 |
| RO2-08 | `ASSERT(FALSE)` family ×23 compiled rescued a Length reading | DEAD | FALSEASSERT §1–3 | 24 literal/23 compiled, 22 early all modelled-dead (16 construction/enum/control, 7 input-dead); 0 reachable modelled |
| RO2-09 | `Gcd2357` overflow FALSE (top FALSE candidate) + sibling `:2475` | DEAD | GCD2357 §2, §4 | Max end `0x1FCB00000` (0/89 overflow), margin `0xFFFFFFFE034FFFFF` to MAX_UINT64; `:2475` same bound + branch unentered |
| RO2-10 | `ASSERT_EFI_ERROR` ×5 (DxeMain 259/265/283/291/298) | DEAD | EFIERR §3 | 0/5 reachable; 259/265/298 dead-construction (unconditional `EFI_SUCCESS`) |
| RO2-11 | `HandleDB283`: DxeMain(283) `CoreInitializeHandleServices` error | DEAD | EFIERR §3 (HANDLEDB ABSENT) | Sole path `OrderedCollectionInit` pool-OOM→`OUT_OF_RESOURCES`; needs post-`:275` heap divergence, heap modelled large |
| RO2-12 | IMGATTR / `MemProt339`: `SetUefiImageMemoryAttributes` fail→`MemoryProtection.c(339)` | DEAD | IMGATTR §2, §4 | Needs `CoreSetMemorySpaceAttributes` error; aligned, caps cover, GCD exists, OOM only; pre-CpuArch never calls (policy DO_NOT) |
| RO2-13 | SecMain silent post-heap deadloop presents as [DxeCore] Length | DEAD | HANGSYNTH RO-08 (SECMAIN cited) | 2 latent/0 reachable silent branches; every reachable stop prints ERROR/`[Sec]` ASSERT first; wrong module token |
| RO2-14 | ValidateMemoryMap overlap `CpuDeadLoop` explains FD10 hang | DEAD | HANGSYNTH RO-09 (VALMEM cited) | Exact recompute in-filter adjacent overlaps `[]` (4 stock pairs skipped <`0x80000000`); runs SEC pre-DxeCore |
| RO2-15 | Exception-handler dump is the "Length" paraphrase source | DEAD | HANGSYNTH RO-10, EXCHANDLER cited | `Length` 0 hits in handler/dump formats; dump ends `CpuExceptionHandlerLib.c(438): FALSE` |
| RO2-16 | FB-serial block: glyph/buffer/wrap fault in `SerialPortWrite` | DEAD | FBSERIAL §1, §2, §4 | No `while`, bounded loops, geometry fits (14,797,824 B spare), wrap clears at 9,000 chars; sole wait → RO2-17 |
| RO2-17 | CNTVCT freeze (`CNTPCT_EL0` poll, FD10-physical) hangs first newline | LIVE | CNTVCT §3, §4; FBSERIAL §4 | Slow≠hang (⅓ freq ≈1.8 s to AP9, bounded); freeze needs EL3 `CNTCR.EN=0`, 0 local writes, host-unprovable |
| RO2-18 | HOB pool overflow/shrink/wrap (SEC pool = DXE Heap segment) | DEAD | HOBPOOL §2, §4 | Demand Δ+1104 B only; list margin `0x12E79E8`, joint `0x966088`; overflow = `[Sec] Hob.c` assert, never silent/DxeCore-Length |
| RO2-19 | Descriptor cap128 binds FD10 (89 desc, sentinel) | DEAD | CAP128 §1, §3 | 89 < 128 (sentinel-safe ceiling 127, headroom 38); 129th would `[Sec] MemoryInitPei.c(50)` assert pre-fill |
| RO2-20 | Page-table pool exhaustion (symbolic `M_mmu`, LH-b) | DEAD | PAGETBL §1–§4 | No pool exists: per-table `AllocatePages(1)`, FD10 47p = `0x2F8D0` <4% PHIT free, margin ≥`0x794000`; `M_mmu` closed |
| RO2-21 | EnvDxe AP2 binary GCD mutator causes `:529` | DEAD | HANGSYNTH RO-07 (ENVDXE cited) | No `AddMemorySpace` call; RUNTIME `SetMemorySpaceAttributes` rejected unaligned pre-split (`Gcd.c:864-869`); page-safe only |
| RO2-22 | ArmCpuDxe attrs introduce unaligned boundary feeding `:529` | DEAD | HANGSYNTH RO-06, PAGEASSERT §2 | 136 GCD segs + 47 TT runs all 4K-aligned; no ArmCpuDxe boundary is a FillIn input; module lacks `:529` literal |
| RO2-23 | R01: SecLog-drop→FB routing causes Length hang (no Length path) | DEAD | HANGSYNTH LH-d, FBSERIAL, R01TRACE cited | Token identical FD2/FD10; `SerialPortWrite` touches pixels+cursor only, no GCD/Length path; internal stall → RO2-17 |
| RO2-24 | R08 scaffold/`+144B` direct PHIT/GCD-Length shrink fires | DEAD | HANGSYNTH LH-b (R08TRACE cited) | Zero direct FD10 shrink (WLAN carve below named bottom); standalone Length ≈`0x2A33000` still ≫Minimal |
| RO2-25 | R09 direct tail defect fires in FD10 binary | DEAD | HANGSYNTH LH-b (R0911TRACE cited) | FD10 tail = Conv `{DXE Heap,0x9A917000,0x12E9000}` (R18-folded); `0x3000000` head conversion inside ≥`0x794000` margin |
| RO2-26 | R11 IPA carves alone exhaust GCD Length | DEAD | HANGSYNTH LH-b (R0911TRACE cited) | R11 increment `0x17000` only, inside modelled margins |
| RO2-27 | R12 `reserved2` HOB growth (`+11 desc`) stalls GCD calc | DEAD | HANGSYNTH LH-b (R1214TRACE cited) | Sub-page at GCD calc (≈1104 B) vs `0x794000` margin |
| RO2-28 | R14 `LargeAddressLoad=TRUE` alters pre-GCD placement→hang | DEAD | HANGSYNTH LH-b (R1214TRACE cited) | Timing-exonerated pre-GCD; AP1–AP5 placement effect is post-calc (residual §2(iv) only) |
| RO2-29 | Live corruption / wrong bytes flashed (heimdall-unverifiable) | LIVE | HANGSYNTH LH-c (READBACK cited) | heimdall has no BOOT-content read; flashed==packed unverifiable host-side; no positive evidence, cannot close |

Standing note: RO2-24..28 verdicts are *modelled non-firing*
(individual + modelled-joint margins). The unmodelled joint-live-peak
interaction is NOT closed by them — it is residual §2(iv). Likewise
RO2-17/29 LIVE are the only registry rows a photo can promote directly;
§2(i) covers everything else a photo could show.

## 2. Live residuals ranked (4)

LIVE-RESIDUALS: 4

1. **(i) Photo text = something unmodelled — RANK 1.** Every modelled
   candidate above is DEAD except RO2-17/29 and §2(iv). A new screen
   text (not in Appendix A) names a new owner directly; a verbatim
   DEAD-registry line falsifies its kill premise and promotes
   (iii)/(iv). New screen text from the device is the only
   discriminator — host audits cannot rank what they have not seen.
2. **(ii) EL3 CNTVCR freeze (class C first-line-only form) — RANK 2.**
   FD10 polls `CNTPCT_EL0` (physical lib, CNTVCT-AUDIT §2; lane name
   generic). Hard freeze inside the first `'\n'` → `MicroSecondDelay`
   shows complete first line `CoreInitializeMemoryServices:` only, no
   `BaseAddress…`, no ASSERT (FBSERIAL §4 / CNTVCT §4). Requires EL3
   `CNTCR.EN=0` (0 local writes); slow counter is bounded seconds,
   not this form. A photographed ASSERT line exonerates it (same writer).
3. **(iii) Live corruption — RANK 3.** Truncated/offset/wrong-FD flash
   or live-state divergence from the modelled HOB/GCD/FV set. heimdall
   cannot read BOOT content (READBACK via HANGSYNTH LH-c), so
   flashed==packed is unverifiable with heimdall alone; all readback
   alternatives UNPROVEN on A715F at v1 snapshot. Promoted only by
   §2(i) firing a DEAD line or §2(iv) margin breach on photo hex.
4. **(iv) Joint memmap interaction outside modelled margins — RANK 4.**
   R08+R09+R11 executed jointly (R12/R14 context): per-consumer
   margins share the one segment, but live peak (FVMAIN dst + DxeCore
   image + MMU tables + LZMA scratch + pool-HOB symbol `S`) and GCD
   fragmentation counts are unmodelled live. Updates since v1:
   `M_mmu` is now closed (PAGETBL: 47p/`0x2F8D0`, margin ≥`0x794000`),
   HOBPOOL joint margin recomputed `0x966088` (≈GCD-lane `0x966000`),
   and the cap128 sentinel is DEAD at 89<127-safe (CAP128: 129th slot
   would assert `[Sec] MemoryInitPei.c(50)` before fill, never a
   DxeCore Length line). Live only as outside-margins interaction.

## 3. Decision tree v2 (FD2 → pristine → boot11/12)

TREE-LEAVES: 14

Entry (per BISECT-PROTOCOL current): flash FD2 first, photograph,
classify A/B/C by last line (Appendix A match). **B** (MemoryBaseAddress
line, full GCD passed) → Stage 2 boot11. **A** (same Length text as
FD10) → Stage 1.5 pristine control only. **C** (different text) →
leaf by exact text. `MemoryProfileInit`-only and Length-pair-only
lines prove nothing alone (DXESEQ via v1 §3; absence of the DEBUG
line in FD10 PE proves nothing — do not use as discriminator).

Internal nodes: FD2∈{A,B,C} → (A⇒pristine∈{A1,A2,different}) →
(B⇒boot11∈{D,D-later,D-different,passes}). boot12 in this tree =
the FD12 variant built from a D-leaf spec (specs only, no builds
this lane); there is no prebuilt boot12 artifact in the protocol.

Variant specs named at leaves (spec list only — no builds, no patch
application this lane): `FD2S-SECL` (FD2 stack +
`a71pkg-seclog-restore.patch` + mandatory sec_log readout plan;
discriminator only, never pre-photo — destroys FB photo channel,
HANGSYNTH FX-01/05), `FD12-MM-R09R18` (fold R18 tail Conv into R09,
FX-02), `FD12-MM-R11OFF` (revert R11 IPA carves), `FD12-MM-R08OFF+R09R18`
(minus R08 scaffold, WLAN carve in fwregions, + R09 tail),
`FD12-MM-FULLREV` (R08+R09+R11 all off, pristine heap restore),
`FD12-MM-R12OFF` / `FD12-MM-R14OFF` (exclusion backups, FX-07),
`FD12-MP-FLOOR` (MemProt envelope floor, FX-04; only on verbatim
`:529` photo), `FD12-NODWC3` (drop dwc3-host Xhci pair, FX-08),
`READBACK-SPEC` (independent BOOT readback vs packed-image compare;
method UNPROVEN on A715F, spec only).

| Leaf | Path / last-line | Next action (leaf) |
|---|---|---|
| DT-01 | FD2=C frozen predecessor: `CoreInitializeMemoryServices:` only / partial glyph, no ASSERT | `FD2S-SECL` spec: seclog restore + sec_log readout bypasses FB writer; proceeds past GCD lines ⇒ §2(ii) confirmed, still frozen ⇒ not R01-internal |
| DT-02 | FD2=C exact Appendix-A ASSERT line (any DEAD-registry text verbatim) | `READBACK-SPEC` only; file line verbatim, no patch spec until readback/live discriminator resolves §2(i)/(iii) |
| DT-03 | FD2=C `Loading driver <GUID>` / `…at … <name>.efi` last | Named-driver lane spec (GUID→driver first); `FD12-NODWC3` only if last line names Xhci GUIDs |
| DT-04 | FD2=C SEC text: `Failed to Locate "DXE Heap"…` / `Failed to Configure MMU!` / `Failed to Decompress FV!` / `Failed to Load DXE Core!` / `[Sec] Hob.c` / `[Sec] MemoryInitPei.c(50)` / `[Sec] FwVol.c` | SEC-lane spec per exact text (lookup/MMU/FV/HOB-cap branches); no DxeCore or memmap patch justified |
| DT-05 | FD2=C `[EnvDxe]` text (Appendix F) | EnvDxe-lane spec owns; no memmap patch (RO2-21) |
| DT-06 | FD2=C exception dump (Appendix G) or no text after SEC banner | Exception lane: transcribe PC/ESR/FAR verbatim, no Length patch; no-text subcase ⇒ silent-window lane, `FD2S-SECL` only with sec_log plan attached |
| DT-07 | FD2=A → pristine A1 (passes, MemoryBaseAddress present) | `FD2S-SECL` spec first (R01/seclog-drop discriminator, ROWSTRIAGE outcome-A order); pristine base/build exonerated |
| DT-08 | FD2=A → pristine A2 (same hang text verbatim) | Outside-stack lane: pristine-base/build spec + `READBACK-SPEC`; photo text is prime evidence; no FD2/memmap/seclog patch justified |
| DT-09 | FD2=A → pristine different text | Appendix-A map: route to DT-01..DT-06 leaf by exact last line; do not force into A1/A2 |
| DT-10 | FD2=B → boot11 D (same Length text, same location as FD10) | Memmap-revert variant sequence (specs): `FD12-MM-R09R18` → `FD12-MM-R11OFF` → `FD12-MM-R08OFF+R09R18` → `FD12-MM-FULLREV`; backups `FD12-MM-R12OFF`, `FD12-MM-R14OFF`; `FD12-MP-FLOOR` only if last line is verbatim `:529` |
| DT-11 | FD2=B → boot11 D-later, last line names XhciDxe/XhciPciEmulation dispatch | `FD12-NODWC3` revert spec (drop Xhci pair from DXE.inc/APRIORI.inc); merged8 ACPI still later, not suspect here |
| DT-12 | FD2=B → boot11 D-later, other `Loading driver` last | Named-driver lane spec for that driver; no memmap/DWC3 patch without the name |
| DT-13 | FD2=B → boot11 D-different (different pre-DxeCore text/no text) | Appendix-A map: treat as C, route to DT-01..DT-06 by exact last line; do not call it D |
| DT-14 | FD2=B → boot11 passes DxeCore and DWC3 dispatch (no D hang) | boot12 = FD11-stack pack spec as-is (no FD12 patch); next-stage photo protocol, post-DxeCore/merged8 lane owns any later hang |

Frozen-predecessor subcase at any C leaf whose last complete line is
a DEBUG predecessor with no ASSERT: DT-01 owns it (only branch naming
the FB/CNTVCT residual, §2(ii)).

## 4. Appendix A — exact screen-text quick reference (photo matching sheet)

Verbatim from audits, deduped. `<…>` = rendered value. Match
file(line) + expression exactly; partial/cropped bottom line = note
it in the report (BISECT photo rule). Pattern lines are stated as
patterns in their source audits.

**A. Length trio**

```
ASSERT [DxeCore] Gcd.c(2518): Length >= MinimalMemorySizeNeeded
ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded
ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0
ASSERT [DxeCore] CheckSum.c(118): (Length & 0x1) == 0
```

(`(2518)` feed / `(2791)` FD10-tree numbering of the same site —
BISECT-PROTOCOL photo rule; CHKSUM2 table for all three forms.)

**B. `:528` + Page.c GCD-run conversion (PAGEASSERT §3, PE-verified)**

```
ASSERT [DxeCore] MemoryProtectionSupport.c(528): (*PhysicalStart & 0xFFF) == 0
ASSERT [DxeCore] Page.c(2170): (MergeGcdMapEntry.BaseAddress & 0xFFF) == 0
ASSERT [DxeCore] Page.c(2171): ((MergeGcdMapEntry.EndAddress - MergeGcdMapEntry.BaseAddress + 1) & 0xFFF) == 0
ASSERT [DxeCore] Page.c(2212): (MergeGcdMapEntry.BaseAddress & 0xFFF) == 0
ASSERT [DxeCore] Page.c(2213): ((MergeGcdMapEntry.EndAddress - MergeGcdMapEntry.BaseAddress + 1) & 0xFFF) == 0
ASSERT [DxeCore] Page.c(2245): (MergeGcdMapEntry.BaseAddress & 0xFFF) == 0
ASSERT [DxeCore] Page.c(2246): ((MergeGcdMapEntry.EndAddress - MergeGcdMapEntry.BaseAddress + 1) & 0xFFF) == 0
```

**C. FALSE family (FALSEASSERT §4 pattern + census file(line)s)**

```
ASSERT [DxeCore] <File>.c(<line>): ((BOOLEAN)(0==1))
ASSERT [DxeCore] Gcd.c(2357): ((BOOLEAN)(0==1))
```

Compiled sites (23): `Dependency.c(267)`, `Dispatcher.c(1281)`,
`Dispatcher.c(1363)`, `DxeMain.c(599)`, `Tpl.c(66)`, `Tpl.c(105)`,
`Gcd.c(778)`, `Gcd.c(1193)`, `Gcd.c(2357)`, `Gcd.c(2475)`,
`Image.c(1954)`, `MemoryProfileRecord.c(1153)`,
`MemoryProfileRecord.c(1225)`, `MemoryProfileRecord.c(1255)`,
`MemoryProfileRecord.c(1424)`, `Page.c(1788)`, `Page.c(1803)`,
`MemoryProtection.c(464)`, `MemoryProtection.c(473)`,
`MemoryProtection.c(582)`, `MemoryProtectionSupport.c(1954)`,
`MemoryProtectionSupport.c(1971)`, `CoreSectionExtraction.c(292)`.
Out-of-census linked-lib: `DxeMemoryProtectionHobLib.c(285)`,
`CpuExceptionHandlerLib.c(438): FALSE` (Appendix G). Not compiled:
`MemoryProtection.c(516)` (comment block — cannot appear).

**D. `ASSERT_EFI_ERROR` family (EFIERR §1, IMGATTR §4; predecessor always)**

```
ASSERT_EFI_ERROR (Status = <rendered code, e.g. Out of Resources>)
ASSERT [DxeCore] DxeMain.c(259): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)
ASSERT [DxeCore] DxeMain.c(265): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)
ASSERT [DxeCore] DxeMain.c(283): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)
ASSERT [DxeCore] DxeMain.c(291): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)
ASSERT [DxeCore] DxeMain.c(298): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)
SetUefiImageMemoryAttributes failed on <addr> of length <len> with attributes <attr> - <Status>
ASSERT [DxeCore] MemoryProtection.c(339): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)
```

Same ASSERT_EFI_ERROR expression at `MemoryProtection.c(279)` /
`(317)` / `(357)` (IMGATTR siblings; `(339)` line distinguishes).
Predecessor pairs: `ProtectUefiImage - 0x<ptr>` +
`  - 0x<base> - 0x<size>`; `Loading driver <GUID>` /
`Loading driver at 0x<base> EntryPoint=0x<entry> <name>.efi` above them.

**E. SEC-stage texts (HOBPOOL §3, CAP128 §1, PAGETBL §4, SECMAIN/VALMEM)**

```
ASSERT [Sec] Hob.c(170): Hob != NULL
ASSERT [Sec] MemoryInitPei.c(50): MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT
Failed to Locate "DXE Heap" Memory Region!
Failed to Configure MMU! Status = <EFI_OUT_OF_RESOURCES string>
Failed to Decompress FV!
Failed to Load DXE Core!
ASSERT [Sec] FwVol.c(222): FALSE
ASSERT [Sec] FwVol.c(517): SectionLength != 0
```

(`Hob.c` other builders substitute their line: 484/536/607/642/687/
746/787/867, same `Hob != NULL` expression — HOBPOOL §3.)

**F. EnvDxe texts (ENVDXE via HANGSYNTH LH-a)**

```
ASSERT [EnvDxe] EnvDxe.c(1272): InfoBlkPtr != ((void *) 0)
ASSERT [EnvDxe] EnvDxe.c(635): 0x9FF8C000ULL == MemRegion.MemBase
ASSERT [EnvDxe] EnvDxe.c(430): !EFI_ERROR (Status)
```

**G. Exception dump (EXCHANDLER via HANGSYNTH MX-C7)**

```
Synchronous Exception at 0x<PC>
SError/Abort Exception at 0x<PC>
Recursive exception occurred while dumping the CPU state
ASSERT [DxeCore] CpuExceptionHandlerLib.c(438): FALSE
ASSERT [ArmCpuDxe] CpuExceptionHandlerLib.c(438): FALSE
```

**H. Non-ASSERT photo states (match by absence, DT-01/DT-06 owners)**

```
CoreInitializeMemoryServices:
  BaseAddress - 0x<BASE> Length - 0x<LENGTH> MinimalMemorySizeNeeded - 0x<MINNEEDED>
DxeMain: MemoryBaseAddress=0x<BASE> MemoryLength=0x<LENGTH>
Loading driver <GUID>
(no text after SEC banner)
```

First-line-only (`CoreInitializeMemoryServices:` with nothing after)
is the §2(ii) CNTVCT-frozen form; the two-line pair alone proves
nothing (prints before the `:2518` assert); `MemoryBaseAddress=`
proves full GCD passed and refutes all of Appendix D.

## 5. Harness / seed / logs

- `scripts/test-hangsynth2.py` (stdlib only): registry row count
  (`RO2-` rows vs `REGISTRY-V2-ROWS` token, DEAD/LIVE split), candidate
  names (`R01`, `Gcd2357`, `Cap128`, `MemProt339`), snapshot tokens
  (HANDLEDB/SECASSERT ABSENT), `LIVE-RESIDUALS: 4`, tree leaves
  (`DT-` rows vs `TREE-LEAVES` token), variant spec names, appendix
  exact lines (Length trio, `:528`, Page2171, Gcd2357, Cap128, 339).
  Logs: `logs/phase-hangsynth2-test.log`, `-seed.log`,
  `-harness-postclean.log`, `-cleanup.log`.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth2/`, flips
  first verdict token `| DEAD |` → `| LIVE |`, seeded verify must
  FAIL rc1 (DEAD/LIVE split mismatch); production audit untouched.
- Cleanup: `tmp/phase-hangsynth2/` removed; harness re-run PASS
  post-cleanup.
