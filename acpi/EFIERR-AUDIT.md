# EFIERR-AUDIT — DxeMain `ASSERT_EFI_ERROR` sites 259/265/283/291/298 reachability (FD10, SM-A715F SM7150)

Host-only static source. No device, no Mu edits, no git. Snapshot-first:
`MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c` + callees copied to
`tmp/phase-efierr/snap/`, sha-identical to feed
(`logs/phase-efierr-snapshot.log`, `-snapshot2.log`), all lines below are feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` unless marked FD10.
Prior lanes: DXEASSERT §2/§5 (these five ranked paraphrase trap #2, binary-verified
screen string), FALSEASSERT §5 (shallow verdicts; this lane owns deep trace),
DXESEQ (order MemoryServices :275 < GcdServices :297 < MemProt register :475 <
dispatch :550; `MemoryBaseAddress=` print :329 = earliest full-GCD-pass proof),
GAP529 (GCD descriptors/lengths modelled clean), CHKSUM2 (FV `HeaderLength`
`0x48`×2), MEMPROT §2 (MemProt settings HOB absent on FD10).

## Verdict

**Reachable on FD10: 0 of 5.**
259/265/298 are dead by construction (callee returns `EFI_SUCCESS`
unconditionally; no input can make them return an error). 283/291 are
dead on modelled FD10 inputs (single pool-OOM condition / HOB-absent policy
gate respectively; §3). If a photo shows this screen text, `DxeMain.c(<line>)`
names the site and the line above it names the exact status code (§1) —
firing at any of the five falsifies the corresponding model premise, it does
not rescue a Length reading. Top (least-dead) candidate: **283**
`CoreInitializeHandleServices` — only site whose failure needs just one
modelled-clean input (post-:275 pool heap) to diverge, with no policy gate
and no preempting in-callee assert. Runner-up 291 needs two divergences.

## 1. Screen text (all five sites, identical except line number)

Macro chain (feed, quoted): `MdePkg/Include/Library/DebugLib.h:464-469`
`ASSERT_EFI_ERROR(StatusParameter)` → if `EFI_ERROR(StatusParameter)`:
`DEBUG ((DEBUG_ERROR, "\nASSERT_EFI_ERROR (Status = %r)\n", StatusParameter))`
(:468, **immediate predecessor line, always**) then
`_ASSERT (!EFI_ERROR (StatusParameter))` (:469);
`MdePkg/Include/Uefi/UefiBaseType.h:163` `#define EFI_ERROR(A)  RETURN_ERROR(A)`;
`MdePkg/Include/Base.h:1073` `#define RETURN_ERROR(StatusCode)  (((RETURN_STATUS)(StatusCode)) >= MAX_BIT)`;
`MdePkg/Include/AArch64/ProcessorBind.h:126` `#define MAX_BIT  0x8000000000000000ULL`;
`DebugLib.h:361,117` `_ASSERT` → `DebugAssert (__FILE_NAME__, DEBUG_LINE_NUMBER,
DEBUG_EXPRESSION_STRING(Expression))`, stringize `#Expression`;
screen fmt `MdePkg/Library/BaseDebugLibSerialPort/DebugLib.c:222`
`"ASSERT [%a] %a(%d): %a\n"`. Binary-verified literal (DXEASSERT §2):

```
ASSERT [DxeCore] DxeMain.c(259): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)
```

(likewise `DxeMain.c(265)`, `DxeMain.c(283)`, `DxeMain.c(291)`, `DxeMain.c(298)`). Gates: `MDEPKG_NDEBUG` not defined and
`DebugAssertEnabled()` (`DebugLib.h:466`) — FD10 PE contains the string, so
the live branch is :464-472, not the no-op :474-479. Out of scope: later
`ASSERT_EFI_ERROR` at DxeMain 357/363/369/378/465/494/518/531/534/540/581
(all after the :329 print; not this lane).

Predecessor context vs `MemoryBaseAddress=` (`DxeMain.c:329-335` DEBUG_INFO
`"%a: MemoryBaseAddress=0x%Lx MemoryLength=0x%Lx\n"`): **all five sites run
before :329, so none can fire once that line prints** — its presence refutes
all five. 259/265 additionally run before the GCD pair (`Gcd.c:2512-2513`
INFO `"CoreInitializeMemoryServices:\n"` + `"  BaseAddress - 0x%lx Length -
0x%lx MinimalMemorySizeNeeded - 0x%lx\n"`, inside :275) and before the
`MemoryProfileInit` INFO (:277 call): firing there shows no GCD pair above
the `ASSERT_EFI_ERROR (Status = %r)` line. 283/291/298 run after both (GCD
pair above, `MemoryProfileInit MemoryProfileContext - 0x%x` above) but
before :329. The parenthesised `%r` on the predecessor line renders the exact
code (`Out of Resources`, `Invalid Parameter`, `Aborted`, …) — photo must
capture it; it distinguishes the §3 error conditions below.

## 2. Order frame (DxeMain.c, feed)

259/265 (exception setup) < :275 `CoreInitializeMemoryServices` (no
`ASSERT_EFI_ERROR`; GCD calc + pool init) < :277 `MemoryProfileInit` <
283 HandleServices < 291 ImageServices (gated :290-292) < 298 GcdServices <
:320 `ProcessLibraryConstructorList` < :329 `MemoryBaseAddress=` print <
:475 MemProt register < :550 `CoreDispatcher` (DXESEQ §1–2).

## 3. Per-site deep trace

| Site | Call expression (verbatim, DxeMain.c) | Service called | Error conditions (return codes possible) | FD10 input evidence — why success expected | Predecessor / `MemoryBaseAddress=` | Verdict |
|---|---|---|---|---|---|---|
| 259 | `Status = InitializeCpuExceptionHandlers (VectorInfoList);` (:258) | AArch64 `CpuExceptionHandlerLib` (`UefiCpuPkg/Library/CpuExceptionHandlerLib/AArch64/CpuExceptionHandlerLib.c:460-485`, the `[Sources.AARCH64]` instance in `DxeCpuExceptionHandlerLib.inf`, `CpuExceptionHandlerLib` class consumed by `DxeMain.inf`) | Doc header (:452-455) names `EFI_INVALID_PARAMETER`/`EFI_UNSUPPORTED` generically; **this implementation has one return: `EFI_SUCCESS` (:484)**. Body never reads `VectorInfo` (signature only), so even a malformed vector HOB (`GetNextGuidHob` :253) cannot error it. Its own failure mode is the distinct align `ASSERT` (:474), different screen text/file | Construction, input-independent: unconditional success; vector HOB presence/alignment (modelled present, DXESEQ) is irrelevant | `ASSERT_EFI_ERROR (Status = %r)` line only; no GCD pair, no `MemoryBaseAddress=` yet | **NO — dead-construction** |
| 265 | `Status = InitializeSeparateExceptionStacks (NULL, NULL);` (:264) | Same AArch64 lib (:548-554) | Doc names `EFI_UNSUPPORTED`/`EFI_BUFFER_TOO_SMALL` generically; **body is `return EFI_SUCCESS;` (:553) only**, ignores both args | Construction, input-independent: no input exists | Same as 259 | **NO — dead-construction** |
| 283 | `Status = CoreInitializeHandleServices ();` (:282) | `CoreInitializeHandleServices` (`Hand/Handle.c:89-100`) → `OrderedCollectionInit (PointerCompare, PointerCompare)` (`MdePkg/Library/BaseOrderedCollectionRedBlackTreeLib/BaseOrderedCollectionRedBlackTreeLib.c:109-130`) | **Only** `EFI_OUT_OF_RESOURCES` (:96), iff `gOrderedHandleList == NULL`, iff `OrderedCollectionInit`'s sole `AllocatePool (sizeof *Tree)` (:116-119) returns NULL. Comparators are non-NULL constants; no other failure path in either function | Post-:275 pool heap is live (pool init inside `CoreInitializeMemoryServices`); backing region modelled `Length 0x966000–0x9C5730` vs `Minimal 0x1D2000`, margin ≥`0x794000` (GAP529) — one small pool alloc cannot OOM without heap-model falsification. Protocol DB empty is irrelevant here (this call creates the DB root) | GCD pair + `MemoryProfileInit` INFO above; no `MemoryBaseAddress=` yet | **NO — dead-modelled (top candidate)** |
| 291 | `Status = CoreInitializeImageServices (HobStart);` (:288), gated `if (Status != EFI_NOT_READY) { ASSERT_EFI_ERROR (Status); }` (:290-292, MU_CHANGE :289) | `CoreInitializeImageServices` (`Image/Image.c:187-286`) → final `Status = ProtectUefiImage (&Image->Info, Image->LoadedImageDevicePath);` (:279), NOT_READY converted to SUCCESS (:282), `return Status;` (:285) | DxeMain:291 fires iff `ProtectUefiImage` returns error ≠NOT_READY. Live body (`Misc/MemoryProtection.c:491-639`): `EFI_INVALID_PARAMETER` only via dead `ASSERT(FALSE)` default (:582-583, policy enum fixed); `EFI_OUT_OF_RESOURCES` (:589) if `AllocateZeroPool` NULL, or `CreateImagePropertiesRecord` (`ImagePropertiesRecordLib.c:1015-`: `INVALID_PARAMETER` bad PE sig :1070/overlap :1153, `ABORTED` alignment :1089, `OUT_OF_RESOURCES` :1128) — and only propagated when policy is `PROTECT_ELSE_RAISE_ERROR` (:629-635 rescues `PROTECT_IF_ALIGNED_ELSE_ALLOW` to SUCCESS). All other ImageServices failures **preempt inside** : `ASSERT (DxeCoreHob.Raw != NULL)` (:215), `ASSERT_EFI_ERROR` after install/event/register (:243/:264/:274), `MemoryProtection.c:606` after `OrderedInsertUint64Comparison` (:599) | FD10 MemProt settings HOB absent (MEMPROT §2) ⇒ `GetDxeMemoryProtectionSettings()` returns NULL (`MemoryProtectionSupport.c:1844-1851`; its version check :1846 also NULLs a bad-version HOB), so the HOB-policy early return (`MemoryProtection.c:221-228`) is not taken; fallthrough `GetProtectionPolicyFromImageType(IMAGE_FROM_FV)` reads `gDxeMps` — zero BSS, HobLib constructor not yet run (runs :320) — `ProtectImageFromFv==0` ⇒ `DO_NOT_PROTECT` (:155-165) ⇒ `EFI_SUCCESS` (:571-577). (`IsEnhancedMemoryProtectionActive()` is TRUE here — init TRUE `MemoryProtectionSupport.c:24`, cleared only by `ActivateCompatibilityMode` via `Image.c:674`, not reached — but the zero-settings path still yields DO_NOT.) Protocol DB: HandleServices init at :282, DB empty for the first `CoreInstallProtocolInterface` (else :243 preempts); DxeCore alloc-module HOB present by PEI construction (else :215 preempts); `ImageCodeType=EfiBootServicesCode` template (`Image.c:51`) takes the handled alignment case (`MemoryProtection.c:467-469`), no `:473` FALSE. DxeCore PE itself is a valid signed image (CreateImagePropertiesRecord :1070 modelled-clean) | GCD pair + `MemoryProfileInit` INFO above; no `MemoryBaseAddress=` yet. Visible intra-call predecessor if policy path were live: INFO pair `ProtectUefiImage - 0x%x` / `  - 0x%016lx - 0x%016lx` (`MemoryProtection.c:566-567`) | **NO — dead-modelled** |
| 298 | `Status = CoreInitializeGcdServices (&HobStart, MemoryBaseAddress, MemoryLength);` (:297) | `CoreInitializeGcdServices` (`Gcd/Gcd.c:2576-2920`) | **Unconditional `return EFI_SUCCESS;` (:2919)**. The only error returns — `EFI_OUT_OF_RESOURCES` at :2615/:2627/:2642/:2887 — are each immediately preceded by a deadlooping assert (`ASSERT (CpuHob != NULL)` :2614, `ASSERT (Entry != NULL)` :2626/:2641, `ASSERT (NewHobList != NULL)` :2886), so they never reach the caller. Interior `Status` from `CoreInternalAddMemorySpace`/`CoreAddIoSpace`/`CoreAllocateMemorySpace`/`CoreGetMemorySpaceDescriptor` (:2724-2914) is overwritten/discarded, never returned; `CoreGetMemorySpaceMap` failure preempts at `ASSERT (Status == EFI_SUCCESS)` (:2829) | Construction, input-independent. (Modelled inputs also clean: GCD entries/lengths per GAP529, FV HOBs `HeaderLength 0x48`×2 per CHKSUM2 — but moot: even a failing interior FV alloc at :2813-2821 is discarded and SUCCESS returned) | GCD pair + `MemoryProfileInit` INFO above; no `MemoryBaseAddress=` yet | **NO — dead-construction** |

### Reachable-plausible runner-up detail (291 preemptions)

Any 291-adjacent failure actually screens as its preempting site, not
`DxeMain.c(291)`: missing DxeCore HOB → `Image.c(215)`; install/event/register
failure → `Image.c(243/264/274)` (all three also print their own
`ASSERT_EFI_ERROR (Status = %r)` predecessor); bad policy enum →
`MemoryProtection.c(582)` `((BOOLEAN)(0==1))`; insert failure →
`MemoryProtection.c(606)`. Only the narrow `ProtectUefiImage` return path
(alloc-NULL :589 or record-create error :595 under `PROTECT_ELSE_RAISE_ERROR`)
can surface at `DxeMain.c(291)` — requiring an FD10-absent MemProt HOB with
`ProtectImageFromFv=1, RaiseErrorIfProtectionFails=1` (`MemoryProtection.c:222-224`)
**and** a subsequent alloc/PE failure. Two model falsifications; hence
runner-up, not top.

### FD12-relevant next step (spec only, top candidate 283)

Failing service if live: `CoreInitializeHandleServices` →
`OrderedCollectionInit` → `AllocatePool(sizeof *Tree)==NULL` →
`EFI_OUT_OF_RESOURCES` (`Handle.c:93-96`), screen predecessor renders
`Out of Resources`. FD12 spec-only step: treat a `DxeMain.c(283)` photo as
heap-model falsification — first verify the live GCD pair values
(`Length` vs `MinimalMemorySizeNeeded` margin) and pool-heap sizing in
`CoreInitializeMemoryServices` from the same photo, before touching
HandleServices or widening any heap; no blind size patch. (Generic to all
five: capture the `%r` predecessor line — it names the exact code.)

## 4. Harness / seed / logs

- `scripts/test-efierr.py` (stdlib only, source tokens): DxeMain exact site
  lines 259/265/283/291/298 + call/gate lines, :275<:297<:329<:475<:550
  order, macro-chain tokens (§1), callee tokens (AArch64 SUCCESS tails +
  :474 align, INF AARCH64 source, Handle/OrderedCollection OOM path,
  Image :215/:243/:264/:274/:279/:282 + template :51, MemProt policy
  :155-165/:205/:219-224/:571-577/:582/:589/:595/:606/:638, settings NULL
  :1844-1851, Gcd return/preempt pairs :2614-2919), GCD-pair predecessor
  tokens, audit verdict tokens. PASS: `logs/phase-efierr-test.log` rc=0
  (re-run post-cleanup).
- Seed `--seed`: copies `DxeMain.c` to `tmp/phase-efierr/seed/`, inserts one
  line at top (shifts every site line-number token +1), focused verify must
  FAIL rc=1: `logs/phase-efierr-seed.log`; feed sha asserted unchanged.
- Logs: `logs/phase-efierr-snapshot.log`, `-snapshot2.log`, `-stacks-loc.log`,
  `-callees-raw.log`, `-macro-raw.log`, `-bodies.log`, `-protect*.log`,
  `-memprot-policy.log`, `-policy-fv.log`, `-enhanced.log`, `-getsettings.log`,
  `-settings-body.log`, `-align.log`, `-imagetemplate.log`,
  `-createprops*.log`, `-ordered*.log`, `-returns.log`, `-test.log`,
  `-seed.log`, `-harness-postclean.log`, `-cleanup.log`.
- Cleanup: `tmp/phase-efierr/` removed after (§4 logs kept).
