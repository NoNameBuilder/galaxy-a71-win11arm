# FALSEASSERT-AUDIT — DxeCore `ASSERT(FALSE)` early-reachable census (FD10, SM-A715F SM7150)

Host-only static source. No device, no Mu edits, no git. Snapshot-first:
`MdeModulePkg/Core/Dxe/**` (49 files, 1.3 MB) copied to
`tmp/phase-falseassert/snap/Dxe`, sha-identical to feed
(`logs/phase-falseassert-snapshot.log`), all greps below on snapshot==feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`.
Prior lanes: DXEASSERT (non-Length census, `((BOOLEAN)(0==1))` ranked #1
paraphrase trap), HANGSYNTH (LH-a paraphrase-wrong = live #1 hypothesis),
GAP529 (3 Length asserts modelled-unreachable), DXESEQ (init order, FD10
DEBUG mask `0x80000040`=ERROR+INFO only, `MemoryBaseAddress` print =
DxeMain:329, earliest full-GCD-pass proof). Feed lines below; binary
immediates verified by DXEASSERT match feed for checked FALSE sites
(Gcd 2357/2475, Tpl 66/105, MemProtSupport 1954/1971).

## Verdict

**24 literal `ASSERT (FALSE)` sites in Dxe/**, 23 compiled** (1 inside
`/*…*/`). **22 compiled sites have earliest call in early window**
(13 before the DxeMain:329 `MemoryBaseAddress` print, 9 more in
329→AP1–8 dispatch). **Every early site is modelled-dead on FD10** —
most by construction (fixed enum/constant/policy/control-flow, cannot
fire even with corrupt HOB/GCD/FV inputs), the rest input-dead
(descriptor/FV/DEPEX values modelled clean). Least-dead, top FALSE-family
candidate: **`Gcd.c(2357)`** overflow in `CoreInitializeMemoryServices`
— earliest FALSE in boot, dead only by descriptor *values*. If photo
shows `((BOOLEAN)(0==1))`, `File.c(line)` names the owner; any in-tree
line firing falsifies the input model (live corruption, HANGSYNTH LH-c),
not a modelled FD10 path. LH-a (paraphrase wrong) stands as hang
hypothesis; this lane adds: no FALSE site rescues a Length reading.

## 1. Census — all 24 literal sites (file:line / function / trigger / FD10 verdict)

| # | Site | Enclosing function | Fires iff (1-line) | FD10 verdict (evidence) |
|---|---|---|---|---|
| 1 | `Dispatcher/Dependency.c:267` | `CoreIsSchedulable` | BEFORE/AFTER opcode at DEPEX pos>0 in evaluator switch | **dead-input**: preprocess flags only pos0 (`Dependency.c:170-177`); FD10 DEPEX GenFv-built, BEFORE/AFTER legal only at pos0 |
| 2 | `Dispatcher/Dispatcher.c:1281` | `CoreFwVolEventProtocolNotify` | `CoreHandleProtocol(FvHandle,&FV2)` errors or FV==NULL | **dead-construction**: FV handles made by `FwVolDriverInit` install FV2 by construction (DxeMain:530-534) |
| 3 | `Dispatcher/Dispatcher.c:1363` | `CoreFwVolEventProtocolNotify` | FV_IMAGE file has SMM_DEPEX section (`ReadSection` ok) | **dead-input**: FD10 inner FVMAIN 95-FFS census (DXESEQ fvorder) has no FV_IMAGE/SMM entry |
| 4 | `DxeMain/DxeMain.c:599` | `DxeMain` | `gBds->Entry` (:594) returns | post-window, §2 count-only |
| 5 | `Event/Tpl.c:66` | `CoreRaiseTpl` | `OldTpl > NewTpl` | **dead-nesting**: core raises paired (Handle:650/708, locks Library:43/93); needs unbalanced/corrupt `gEfiCurrentTpl` — no FD10 input |
| 6 | `Event/Tpl.c:105` | `CoreRestoreTpl` | `NewTpl > OldTpl` | **dead-nesting**: paired restore (`Handle:708`, `Image:1945`); same as #5 |
| 7 | `Gcd/Gcd.c:778` | `CoreConvertSpace` | `Operation` has neither MEM(0x20) nor IO(0x40) bit | **dead-construction**: all 8 callers pass `GCD_*_OPERATION` constants (`Gcd.h:15-28`; sites Gcd:1433-1990) |
| 8 | `Gcd/Gcd.c:1193` | `CoreAllocateSpace` | same neither-bit `Operation` | **dead-construction**: sole wrappers pass MEMORY/IO-op constants (:1481/:1936) |
| 9 | `Gcd/Gcd.c:2357` | `CoreInitializeMemoryServices` | tested SysMem resource HOB: `PhysicalStart > MAX_UINT64−ResourceLength` (PHIT search) | **dead-input, top candidate**: FD10 descriptors start+len ≪ MAX (HOBZERO/GAP529 §3, all ≤4G-scale) |
| 10 | `Gcd/Gcd.c:2475` | `CoreInitializeMemoryServices` | same overflow, fallback search under `Length<Minimal` (:2428) | **dead-input+branch**: modelled Length 0x966000–0x9C5730 vs Minimal 0x1D2000, margin ≥0x794000 (GAP529 RO-01) ⇒ branch unentered |
| 11 | `Image/Image.c:1954` | `CoreExit` | `LongJump(JumpContext,-1)` (:1949) returns | **dead-controlflow**: LongJump never returns absent context corruption; AP1–8 entries do not Exit |
| 12 | `Mem/MemoryProfileRecord.c:1153` | `GetMemoryProfileAllocInfoFromAddress` | `switch(BasicAction)` default (not AllocPages/AllocPool) | **dead-enum**: only callers pass those 2 constants (:1219/1222/1249/1252) |
| 13 | `Mem/MemoryProfileRecord.c:1225` | `CoreUpdateProfileFree` | default (not FreePages/FreePool) | **dead-enum**: called only :1415/:1421 with Free actions; mask :1390 |
| 14 | `Mem/MemoryProfileRecord.c:1255` | `CoreUpdateProfileFree` | same, 2nd driver loop switch | **dead-enum**: same as #13 |
| 15 | `Mem/MemoryProfileRecord.c:1424` | `CoreUpdateProfile` | default (not 4 profile actions) | **dead-enum**: wrappers fixed (`Page:1420/1591`, `Pool:277/606`); protocol passthrough :1794 has no bad-enum FD10 caller |
| 16 | `Mem/Page.c:1788` | `CoreMemoryMapSanityCheck` | map entry overlapping special bin not contained in it | **dead-input**: FD10 bins page-multiple, entries contained by GCD merge (GAP529 §3); DEBUG_CODE-only call (:2315-2317) |
| 17 | `Mem/Page.c:1803` | `CoreMemoryMapSanityCheck` | contained entry type ≠ bin type | **dead-input**: same bin construction ⇒ type matches (GAP529 §3) |
| 18 | `Misc/MemoryProtection.c:464` | `GetMemoryProtectionSectionAlignment` | `MemoryType==EfiRuntimeServicesData` | **dead-enum**: `ImageCodeType` only Loader/BS/RTCode (`Image:637-651`, default unsupported; DxeCore template BSCode `Image:51`) |
| 19 | `Misc/MemoryProtection.c:473` | `GetMemoryProtectionSectionAlignment` | `EfiACPIReclaimMemory` or default | **dead-enum**: same 3 produced values all handled cases (:458-470) |
| 20 | `Misc/MemoryProtection.c:516` | `ProtectUefiImage` (old body) | unknown policy (commented code) | **NOT COMPILED**: inside `/*` :501 … `*/` :565 block |
| 21 | `Misc/MemoryProtection.c:582` | `ProtectUefiImage` | policy ∉ {DO_NOT, PROTECT_IF_ALIGNED, PROTECT_ELSE_RAISE} | **dead-enum**: `GetUefiImageProtectionPolicy` returns only those (:179-239; `FALSE`=DO_NOT :201) |
| 22 | `Misc/MemoryProtectionSupport.c:1954` | `MapLegacyBiosMemoryRWX` | `SafeUint64Add(Base,Length)` fails (overflow) | **dead-invariant**: GCD partitions `[0,2^bits)` (GAP529 §2), descriptor end ≤2^bits ≪ MAX |
| 23 | `Misc/MemoryProtectionSupport.c:1971` | `MapLegacyBiosMemoryRWX` | `SafeUint64Sub(end,Start)` fails (underflow) | **dead-invariant**: descriptor from `CoreGetMemorySpaceDescriptor(Start)` contains Start by definition |
| 24 | `SectionExtraction/CoreSectionExtraction.c:292` | `IsValidSectionStream` | section sizes never sum exactly to stream length (overshoot/zero-size) | **dead-input**: GenFv streams partition exactly; FD10 FV sha-modelled clean (CHKSUM2, headers 0x48×2) |

Scope boundary (not in the 24): linked-lib FALSE sites inside the
DxeCore binary but outside `Core/Dxe/**` — `MemoryProtectionHobLib/
DxeMemoryProtectionHobLib.c:285` constructor (runs `DxeMain:320`
`ProcessLibraryConstructorList`, W0; needs MemProt HOB version≠current;
FD10 HOB absent modelled ⇒ dead, DXEASSERT §3) and
`CpuExceptionHandlerLib.c:438` exception-dump FALSE (EXCHANDLER).
DxeCore-linked per `DxeMain.inf:102` / exception lib in INF libraries.

## 2. Early-path filter (counts)

Windows by DxeMain order (DXESEQ): **W0** = entry→`MemoryBaseAddress`
print :329 (strict "before discriminator"); **W1** = :329→AP1–8
dispatch complete (`CoreDispatcher` :550, CpuDxe=AP6 notify). Sites
counted once, by earliest call.

| Window | Count | Sites (earliest-call membership) |
|---|---|---|
| W0 (≤:329) | **13** | Gcd:2357, Gcd:2475 (via :275); Gcd:778 (via Protect→SetAttrs), Gcd:1193 (via priming allocs :2751+); Tpl:66/105 (via protocol/lock raises in ImageServices install :237/:650); MemProf:1153/1225/1255/1424 (via pool/page wrappers during :275–320 allocs); MemProt:464/473/582 (via `ProtectUefiImage` at ImageServices :279, DxeMain:288 — FD10 policy DO_NOT returns :577 before :593 alignment call, so call-graph-only) |
| W1 (:329→AP8) | **9** | Dependency:267 (dispatcher rounds), Dispatcher:1281/1363 (FwVol notify at dispatcher init :545), Image:1954 (driver Exit during AP start), Page:1788/1803 (MemProt notify `CoreGetMemoryMap` at AP6), Section:292 (section streams loading AP drivers), MemProtSupport:1954/1971 (only via `ActivateCompatibilityMode`←`Image:674` APPLICATION-noNX load — AP1–8 are BS/RT drivers) |
| **Early total (compiled)** | **22** | W0 13 + W1 9 (all §1 verdicts dead on FD10) |
| Post-window | **1** | `DxeMain.c:599` (BDS return, after all dispatch) — count-only here |
| Literal, not compiled | **1** | `MemoryProtection.c:516` (comment block) |
| **Literal total** | **24** | compiled 23 = early 22 + post 1 |

## 3. Reachability vs FD10 inputs (summary)

Dead-by-construction/enum/control-flow (input-independent): #2, #5, #6,
#7, #8, #11, #12–15, #18, #19, #21, #22, #23 = 16 sites. Dead-by-input
values (descriptor GCD / HOB / FV modelled): #1 DEPEX, #3 FV_IMAGE,
#9/#10 resource HOBs, #16/#17 bins, #24 section stream = 7 sites.
**Reachable modelled on FD10: 0 of 22.** Any `((BOOLEAN)(0==1))` photo
line inside this census falsifies its input/construction premise
(live-state divergence, HANGSYNTH LH-c); none is promoted by descriptor
patch knowledge — FD10 GCD/HOB/FV inputs are exactly the modelled-clean
ones (GAP529/HOBZERO/CHKSUM2).

## 4. Screen text + predecessor DEBUG per family

Macro chain (feed, quoted): `MdePkg/Include/Base.h:306`
`#define FALSE ((BOOLEAN)(0==1))`; `MdePkg/Include/Library/DebugLib.h:405-413`
`ASSERT(Expression)` → `_ASSERT(Expression)` (argument macro-expanded
before substitution, so FALSE expands first); `DebugLib.h:361,117`
`_ASSERT` → `DebugAssert(__FILE_NAME__, DEBUG_LINE_NUMBER,
DEBUG_EXPRESSION_STRING(Expression))`, `#define DEBUG_EXPRESSION_STRING(Expression) #Expression`;
screen fmt `MdePkg/Library/BaseDebugLibSerialPort/DebugLib.c:222`
`"ASSERT [%a] %a(%d): %a\n"`. Hence literal screen:
`ASSERT [DxeCore] Gcd.c(2357): ((BOOLEAN)(0==1))` (no "FALSE", no "Length").

| Family | Predecessor DEBUG line (FD10 visibility) |
|---|---|
| Gcd:2357/2475 | none — silent window SEC→GCD pair (:2512-13 print *after* loop); WARN :2308 suppressed |
| Tpl:66 / :105 | ERROR `FATAL ERROR - RaiseTpl with OldTpl(0x%x) > NewTpl(0x%x)` / `…RestoreTpl…` — **visible**, immediately above ASSERT |
| Gcd:778/1193 | none immediate (branch-local DEBUG_GCD suppressed; ERROR+INFO mask) |
| MemProf:1153/1225/1255/1424 | none (bare switch defaults) |
| MemProt:464/473/582/516 | INFO entry pair `ProtectUefiImage - 0x%x` + `0x%016lx - 0x%016lx` (:566-567) **visible** on every load incl. DxeCore; pair-without-ASSERT = passed |
| Dependency:267 | DEBUG_DISPATCH `RESULT = FALSE (Unexpected BEFORE or AFTER opcode)` — **suppressed**; last visible = Loading/install lines |
| Dispatcher:1281/1363 | none immediate (comment only); DEBUG_DISPATCH suppressed |
| Image:1954 | DEBUG_CODE ERROR `Error: Image at %11p start failed: %r` (:1902) only if `Image->Status` error |
| Page:1788 / :1803 | ERROR `%a: Memory Map entry (Type %d, Start 0x%lx, End 0x%lx) does not fit within special memory type bin…` / `…type does not match special memory type bin…` — **visible** |
| MemProtSupport:1954/1971 | ERROR `%a - Memory space descriptor has UINT64 overflowing/underflowing address…` — **visible**; `ActivateCompatibilityMode` ERROR (:2040) above that |
| Section:292 | none (caller returns INVALID_PARAMETER silently) |
| ASSERT_EFI_ERROR family (§5) | ERROR `\nASSERT_EFI_ERROR (Status = %r)\n` (`DebugLib.h:468`) immediately above screen ASSERT — visible |

## 5. `ASSERT_EFI_ERROR` DxeMain sites 259/265/283/291/298

Screen text (all five): `!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)`
(`RETURN_ERROR`=`Base.h:1073` `>= MAX_BIT`), preceded by the §4
`ASSERT_EFI_ERROR (Status = %r)` ERROR line. Discriminator split:
259/265 run **before** GCD calc (:275) — firing there shows *no* GCD
pair above; 283/291/298 run **after** GCD calc (pair :2512-13 +
`MemoryProfileInit` line above) but **before** `MemoryBaseAddress`
(:329) — none can fire once :329 prints.

| Site | Call | Fires iff | FD10 verdict |
|---|---|---|---|
| `DxeMain.c:259` | `InitializeCpuExceptionHandlers(VectorInfoList)` (GUID HOB :253) | lib returns error | **dead-construction**: AArch64 lib ignores VectorInfo, returns SUCCESS unconditionally (`CpuExceptionHandlerLib.c:460-485`); its own align ASSERT :474 is different text |
| `DxeMain.c:265` | `InitializeSeparateExceptionStacks(NULL,NULL)` | lib returns error | **dead-construction**: AArch64 stub returns SUCCESS (`:548-554`) |
| `DxeMain.c:283` | `CoreInitializeHandleServices()` | `OrderedCollectionInit==NULL` → OUT_OF_RESOURCES (`Handle:93-97`) | **dead-modelled**: only pool-OOM on post-:275 heap; FD10 heap modelled large |
| `DxeMain.c:291` | `CoreInitializeImageServices(HobStart)`, gated `Status!=EFI_NOT_READY` (:289-292) | returns non-NOT_READY error: `ProtectUefiImage(DxeCore)` status (`Image:279-285`) fails, e.g. CreateImagePropertiesRecord under RAISE_ERROR policy | **dead-modelled**: FD10 MemProt HOB absent ⇒ policy DO_NOT (:219-239 zero-settings path) ⇒ SUCCESS; internal `Image:243/264/274` asserts preempt other failures |
| `DxeMain.c:298` | `CoreInitializeGcdServices(...)` (:297) | function returns error | **dead-construction**: returns SUCCESS unconditionally (`Gcd:2919`); every early OOR return (:2615/2627/2642/2887) is preceded by an in-function ASSERT (:2614/:2626/:2641/:2886) that deadloops first |

## 6. Ranked FALSE-family candidates (if photo = `((BOOLEAN)(0==1))`)

1. **`Gcd.c(2357)`** — earliest FALSE, silent predecessor, dead only by
   descriptor values; firing ⇒ live HOB diverged from model.
2. **`Dependency.c(267)`** — FV DEPEX malformed; fires mid-dispatch
   (AP window), last visible Loading/install line.
3. **`CoreSectionExtraction.c(292)` / `Dispatcher.c(1363)`** — malformed
   FV section/FV_IMAGE inputs.
4. **`Page.c(1788/1803)`** — bin mismatch; would carry its own ERROR
   predecessor line (photo must show it — absence refutes).
5. Construction-dead rest (#2,#5–8,#11–15,#18,#19,#21–23) — firing
   implies internal-state corruption, not modelled inputs.
Out-of-census linked-lib lines (HobLib.c:285 constructor,
CpuExceptionHandlerLib.c:438) rank with #1 by earliness if photo line
matches those files.

## 7. Harness / seed / logs

- `scripts/test-falseassert.py` (stdlib only): snapshot==feed census
  recount = exact 24 (file,line) list, :516 comment-block check,
  DxeMain order tokens (259/265 < 275 < 283/291/298 < 329 < 550),
  macro-chain quotes (§4), trigger tokens (overflow×2, FATAL×2, bin
  ERROR×2, legacy-bios ERROR×2, entry INFO pair, GCD op constants,
  profile-enum wrappers, ImageCodeType template, AArch64 SUCCESS stubs),
  audit tokens (24/22/13/9, top candidate `Gcd.c:2357`).
  PASS: `logs/phase-falseassert-test.log` rc=0 (re-run post-cleanup).
- Seed `--seed`: copies `Gcd.c` to `tmp/phase-falseassert/seed/`, flips
  first FALSE token → `ASSERT (TRUE)`, focused recount expects 2 sites,
  gets 1 ⇒ FAIL rc=1: `logs/phase-falseassert-seed.log`; feed file
  sha asserted unchanged.
- Logs: `logs/phase-falseassert-snapshot.log`, `-census-raw.log`,
  `-funcs.log`, `-callers.log`, `-test.log`, `-seed.log`,
  `-harness-postclean.log`, `-cleanup.log`.
- Cleanup: `tmp/phase-falseassert/` removed after (§7 logs kept).
