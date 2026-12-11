# DXESEQ-AUDIT — SEC→DxeCore hang window (FD10, SM-A715F SM7150)

Host-only static audit. No device ops, no git ops, no binary string scan
(ASSERTSCAN sibling lane owns that; this lane owns source sequence + FV
module order). Sources read-only; Silicium copies snapshotted to
`tmp/phase-dxeseq/snap/` first (deleted at lane end).
Prior lanes read: `acpi/MEMPROT-AUDIT.md` (chain
DxeMain:235→CoreInitializeMemoryProtection:475→CpuDxe notify→
InitializePageAttributes→…:529; policy OFF path still runs),
`acpi/GCD-AUDIT.md` (negative: no modelled GCD Length assert),
`acpi/DEBUGCAP-AUDIT.md` (FB 90×100, no scrollback, DEBUG_INFO visible),
`acpi/SECPHIT-AUDIT.md` (SEC PHIT/HOB state), `FD10-REPORT.md`.

Line numbers are Basecore feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` (cited "feed")
unless marked FD10. Verified: feed `DxeMain.c` is byte-identical to the
FD10 tree copy (`tmp/phase-fd10/uefi/Mu_Basecore/.../DxeMain.c`), so
DxeMain lines below are the FD10 lines. `Gcd.c` differs: FD10-tree lines
are feed+273 (prints :2785/:2786, assert :2791). SEC is the
`/home/signalss/a71/uefi` snapshot (`Sec.c` copied verbatim, hash-checked).

## Verdict

**CpuDxe MemoryProtection notify is registered AFTER both GCD stages and
fires even later, during dispatch:**
`CoreInitializeMemoryServices` (DxeMain:275, contains the GCD
length calculation + assert) `<` `CoreInitializeGcdServices` (:297, GCD
priming) `<` `CoreInitializeMemoryProtection` (:475, register only) `<`
`CoreDispatcher` (:550) → CpuDxe installs CpuArch → notify fires → :529.
So a screen `ASSERT [DxeCore] MemoryProtectionSupport.c(529):
(*Length & 0xFFF) == 0` proves GCD passed; a screen
`ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded`
proves the notify was never reached. The two are discriminated by the
printed lines in §2/§4. Between successful SEC DXE-Heap lookup and the
GCD prints there is **no visible line at all** on FD10 (all WARN/GCD/
DISPATCH-level prints are masked out, §1) — a photo showing nothing new
after SEC cannot narrow the window further than "Sec.c:62 → Gcd.c:2512".

## 1. Ordered init sequence, SEC entry → first driver dispatch

Visibility rule (DEBUGCAP §1): FD10 `PcdDebugPrintErrorLevel|0x80000040`
= ERROR(0x80000000)+INFO(0x40) only. A `DEBUG()` line prints iff its
level overlaps that mask. Pure WARN/GCD/LOAD/DISPATCH/EVENT/VERBOSE
lines below are marked *suppressed* on FD10. SEC uses the same
`BaseDebugLibSerialPort` (`SiliciumPkg.dsc.inc:162-163` DEBUG branch),
so the same mask applies in SEC.

### 1a. SEC / PEI (`SiliciumPkg/Sec/Sec.c`, uefi snapshot)

| # | Step file:line | Visible DEBUG line (exact literal) |
|---|---|---|
| S1 | `SecEntry` Sec.c:158-183 (cache invalidate, vector table) | none (assert only: vector alignment :177) |
| S2 | `PlatformInitialize()` Sec.c:100; `SerialPortInitialize()` :104 | none in Sec.c |
| S3 | `PrintFirmwareVersion()` :110 → Sec.c:46-49 | *suppressed* (WARN): `"\n"`, `"Project Silicium for %a %a\n"`, `"Firmware Version %s Build at %a on %a\n"` |
| S4 | `InitializeDebugAgent(POSTMEM_SEC)` :113 | none |
| S5 | `InitializeMemory()` :118 → locate heap Sec.c:62-63 `LocateMemoryRegionByName ("DXE Heap", …)` / `("DXE_Heap", …)` | **success: silent — no "DXE Heap" success line exists in source.** Failure only: ERROR `"Failed to Locate \"DXE Heap\" Memory Region!\n"` (:71), then SecMain returns (:119-121) |
| S6 | `HobConstructor(...)` :76; `MemoryPeim(...)` :80 (`MemoryInitPei.c`) | *suppressed* (WARN) `"MMU In\r"` (MemoryInitPei.c:117, no newline); ERROR only on failure: `"\"%a\" (0x%llx) and \"%a\" (0x%llx) Overlap!\n"` (:71, then `CpuDeadLoop()` :80), `"Failed to Configure MMU! Status = %r\n"` (:148) |
| S7 | `BuildStackHob` Sec.c:86; `BuildCpuHob (ArmGetPhysicalAddressBits(), …)` :124; `SetBootMode` :127; `PlatformPeim()` :130 (ERROR-only lines PlatformPei.c:41/:56/:90); library constructors :136; `BuildGuidDataHob(&gSiliciumEntryArgHobGuid,…)` :142 | none on success |
| S8 | `DecompressFirstFv()` Sec.c:145 | failure only: ERROR `"Failed to Decompress FV! Status = %r\n"` (:147) |
| S9 | `LoadDxeCoreFromFv (NULL, 0)` Sec.c:152 → jump to DxeMain | failure only: ERROR `"Failed to Load DXE Core! Status = %r\n"` (:154) |

Window S5-success → GCD prints (below) is completely silent on FD10
except the suppressed S3/S6 lines. Any SEC hang in S6–S9 shows at most
its ERROR line; a hang with no ERROR line is indistinguishable from
success-in-progress on a photo.

### 1b. DxeCore entry → GCD calc (`DxeMain.c` / `Gcd.c`, feed)

| # | Step file:line | Visible DEBUG line |
|---|---|---|
| D1 | `DxeMain` :235; vector HOB lookup :253 | none |
| D2 | `InitializeCpuExceptionHandlers (VectorInfoList)` :258; `InitializeSeparateExceptionStacks (NULL, NULL)` :264; `InitializeDebugAgent (DEBUG_AGENT_INIT_DXE_CORE, HobStart, NULL)` :270 | none (asserts only) |
| D3 | `CoreInitializeMemoryServices (&HobStart, &MemoryBaseAddress, &MemoryLength)` :275 → `Gcd.c:2241` | inside, in order: `CoreInitializePool()` :2275 silent; *suppressed* WARN `"No Memory Type Information HOB found, S4 resume will likely fail\n"` (:2308, only if MemTypeInfo HOB missing); Minimal calc :2319; PHIT-resource search :2325-2415 (asserts :2357/:2475 `FALSE` overflow, :2420 `Found`); then the first visible DXE lines: **INFO `"CoreInitializeMemoryServices:\n"` (Gcd.c:2512; FD10 :2785)** and **INFO `"  BaseAddress - 0x%lx Length - 0x%lx MinimalMemorySizeNeeded - 0x%lx\n"` (:2513; FD10 :2786)** — leading spaces skipped by FB writer (DEBUGCAP §2), line may wrap at 90 cols; then `ASSERT (Length >= MinimalMemorySizeNeeded)` (:2518; FD10 :2791), then `CoreAddMemoryDescriptor` :2548 |

### 1c. GCD priming → post-GCD prints (`DxeMain.c`)

| # | Step file:line | Visible DEBUG line |
|---|---|---|
| D4 | `MemoryProfileInit (HobStart)` DxeMain:277 → `Mem/MemoryProfileRecord.c:622` | INFO `"MemoryProfileInit MemoryProfileContext - 0x%x\n"` — proves :2518 passed and MemoryServices returned; does **not** yet prove priming (D5) |
| D5 | `CoreInitializeHandleServices` :282; `CoreInitializeImageServices` :288 (EFI_NOT_READY tolerated if gCpu absent, :289-292); `CoreInitializeGcdServices (&HobStart, MemoryBaseAddress, MemoryLength)` :297 → `Gcd.c:2576` (CpuHob assert :2614, pool asserts :2626/:2642, raw resource-HOB priming :2654+) | none visible: `CoreDumpGcdMemorySpaceMap/IoSpaceMap` (Gcd.c:2634/:2649) are pure DEBUG_GCD (0x100000) → *suppressed* |
| D6 | ST/RT `AllocateRuntimeCopyPool` DxeMain:304/:307 (asserts); `ProcessLibraryConstructorList` :320 | none from DxeMain itself |
| D7 | DEBUG_INFO print DxeMain:329-335 | INFO `"%a: MemoryBaseAddress=0x%Lx MemoryLength=0x%Lx\n"` (`__func__` = `DxeMain`) — **earliest line proving full GCD init passed** (after D5 priming + D6 constructors) |
| D8 | config tables :356/:362/:368 (+conditional :377); `CoreInitializeDebugImageInfoTable` :394 | none |
| D9 | :401 INFO\|LOAD `"HOBLIST address in DXE = 0x%p\n"`; DEBUG_CODE HOB dump :403-459 (code-enabled per property mask 0x2F) | INFO\|LOAD lines: `"Memory Allocation 0x%08x 0x%0lx - 0x%0lx\n"` (:410, ×19 FD10 alloc HOBs), `"FV Hob            0x%0lx - 0x%0lx\n"` (:422), `"FV2 Hob           0x%0lx - 0x%0lx\n"` (:429) + `"                  %g - %g\n"` (:435), `"FV3 Hob           0x%0lx - 0x%0lx - 0x%x - 0x%x\n"` (:442) + indented `"%g - %g"` (:451) |

### 1d. Silent middle → dispatcher init (`DxeMain.c`)

| # | Step file:line | Visible DEBUG line |
|---|---|---|
| D10 | `CoreInitializeEventServices` :464 (its prints DEBUG_EVENT → suppressed); `InitializeDebugAgent(…_LATE)` :470; `MemoryProfileInstallProtocol` :472; `CoreInitializeMemoryAttributesTable` :474 (prints DEBUG_VERBOSE → suppressed) | indirect INFO only: any protocol install prints `"InstallProtocolInterface: %g %p\n"` (`Hand/Handle.c:461`) |
| D11 | `CoreInitializeMemoryProtection` :475 → `Misc/MemoryProtection.c:1386` | **none on success.** Register only: `CoreCreateEvent(EVT_NOTIFY_SIGNAL, TPL_CALLBACK-1, MemoryProtectionCpuArchProtocolNotify,…)` (:1416-1422), `CoreRegisterProtocolNotify (&gEfiCpuArchProtocolGuid, …)` (:1428-1432). The callback's own INFO `"MemoryProtectionCpuArchProtocolNotify:\n"` (:1117) is inside the MU_CHANGE comment block :1116-1129 → never prints. ERROR lines :1448/:1460 only if the *other* (MemoryAttribute) notify registration fails |
| D12 | vector-handoff config table :481-495; Decompress install `CoreInstallMultipleProtocolInterfaces` :512 (→ Handle:461 INFO line); `CoreNotifyOnProtocolInstallation` :525 → `DxeProtocolNotify.c:248` (arch events TPL_CALLBACK :221-227, fills `gCpu` :143-145) | INFO install line for Decompress protocol only |
| D13 | `FwVolBlockDriverInit` :530; `FwVolDriverInit` :533; `InitializeSectionExtraction` :539; `CoreInitializeDispatcher` :545 | ERROR-only (e.g. FwVol.c:463/:511 FFS3 notices); dispatcher schedule prints are DEBUG_DISPATCH (0x80) → suppressed |

### 1e. First driver dispatch (`CoreDispatcher`, DxeMain:550)

Per scheduled driver, in order (`Dispatcher/Dispatcher.c`, `Image/Image.c`):

1. INFO `"Loading driver %g\n"` (Dispatcher.c:455; `%g` = driver FileName GUID) — before `CoreLoadImage` (:456).
2. INFO|LOAD `"Loading driver at 0x%11p EntryPoint=0x%11p "` + `"%a"` (PDB base name) + `"\n"` (Image.c:868-913) — during load, before start.
3. `CoreStartImage` (Dispatcher.c:520) runs the entry point; each protocol the driver installs prints INFO `"InstallProtocolInterface: %g %p\n"` (Handle.c:461).

After the queue drains: `CoreDisplayMissingArchProtocols` (:556 →
ERROR `"\n%a Arch Protocol not present!!\n"`, DxeProtocolNotify.c:273,
only for missing arch protocols), `CoreDisplayDiscoveredNotDispatched`
(:564), `CoreAllEfiServicesAvailable` assert (:570-581), then
`gBds->Entry (gBds)` (:594). No driver runs before step 1.

## 2. Notify vs GCD order — proof and discrimination

Registration order (source positions, harness-asserted §5):
DxeMain:275 MemoryServices (GCD calc, Gcd.c:2512-2518) **<** :297
GcdServices (priming, Gcd.c:2576+) **<** :475 MemoryProtection register
(MemoryProtection.c:1416-1432) **<** :525 arch-notify register **<**
:550 CoreDispatcher.

Firing order: the MemProt callback is a protocol notify on
`gEfiCpuArchProtocolGuid` only. It fires synchronously inside CpuDxe's
entry at `ArmPkg/Drivers/CpuDxe/CpuDxe.c:431-442`
(`InstallMultipleProtocolInterfaces (&CpuHandle,
&gEfiCpuArchProtocolGuid, &mCpu, …)`; Handle.c:461 INFO line prints
first). Notify TPL order guarantees the core's own arch callback
(TPL_CALLBACK, DxeProtocolNotify.c:221-227, registered :525) sets
`gCpu` before the MemProt callback (TPL_CALLBACK−1,
MemoryProtection.c:1418) executes; the `gCpu == NULL` gate (:1131)
passes and `InitializePageAttributesForMemoryProtectionPolicy()`
(:1135) runs unconditionally — policy OFF (HOB absent ⇒ all-zero,
MEMPROT §2) does not gate it. It then reaches
`GetOverlappingMemorySpaceRegion` :529 via FillInMemoryMap gaps
(MEMPROT §1). No other path calls :529.

Which printed lines prove GCD passed (in increasing strength):

- `"BaseAddress - 0x… Length - 0x… MinimalMemorySizeNeeded - 0x…"`
  alone proves **nothing** about passing — it prints *before* the
  :2518 assert. Paired with `ASSERT [DxeCore] Gcd.c(2791): Length >=
  MinimalMemorySizeNeeded` it proves the opposite (hang at :2518,
  MemProt register :475 never executed, CpuDxe never dispatched).
- `"MemoryProfileInit MemoryProfileContext - 0x%x"` (D4) proves
  :2518 passed + MemoryServices returned. Priming (:297, silent
  DEBUG_GCD dumps) may still be the hang.
- `"DxeMain: MemoryBaseAddress=0x… MemoryLength=0x…"` (D7) proves
  **both** GCD stages + ST/RT allocation + library constructors.
  This is the earliest full-GCD-pass proof line.
- A :529 ASSERT on screen therefore necessarily has the D7 line (and
  D3 pair) above it — only ~<50 visible rows separate GCD prints from
  CpuDxe dispatch (D3×2 + D4 + D7 + D9≈24 + a few install/driver lines),
  well inside the 100-row FB before its clear-restart (DEBUGCAP §2).
  If the D7/GCD lines are absent but :529 shows, the frame was cropped
  or cleared — the code order cannot be inverted.

## 3. FV module order (FD10) — physical vs dispatch

Parsed live from `out/SILICIUM_UEFI-windows10.fd` with the
`test-fd10fv.py` walk (LZMA inner FVMAIN, 95 FFS; full list
`logs/phase-dxeseq-fvorder.log`). **Physical FFS order ≠ dispatch
order:** `FwVolDriverInit` discovers drivers in FFS order onto the
discovered list; the APRIORI file schedules its drivers first (in
APRIORI.inc order); `CoreDispatcher` drains the scheduled queue FIFO,
then DEPEX-satisfied rounds in discovered order.

Physical first 10 FFS (index: UI name, size):
#0 `FC510EE7-…` APRIORI RAW file 1164 B (no UI section) ·
#1 `DxeCore` 216112 · #2 `PcdDxe` 91426 · #3 `ArmCpuDxe` 97356
(= CpuDxe) · #4 `RuntimeDxe` 75854 · #5 `SecurityStubDxe` 93272 ·
#6 `ScmDxe` 49222 · #7 `TzDxe` 61508 · #8 `WatchdogTimer` 73316 ·
#9 `CapsuleRuntimeDxe` 75372.

Dispatch (APRIORI) first 10 (FD10 `APRIORI.inc`; DxeCore entry is
self/already running):
1 `PcdDxe` (FFS#2) · 2 `EnvDxe` (#24) · 3
`ReportStatusCodeRouterRuntimeDxe` (#10) · 4
`StatusCodeHandlerRuntimeDxe` (#11) · 5 `RuntimeDxe` (#4) ·
**6 `ArmCpuDxe`/CpuDxe (#3) ← MemProt notify fires in its entry** ·
7 `ArmGicDxe` (#25) · 8 `MetronomeDxe` (#17) · 9 `ArmTimerDxe`
(#26) · 10 `SmemDxe` (#28) · …

Which could hang/assert with "Length" text, before/after DxeMain init:

| Stage | Candidate | Why |
|---|---|---|
| Before any dispatch (DxeMain init proper) | DxeCore-internal only: `Gcd.c:2791` (FD10) `Length >= MinimalMemorySizeNeeded` | No driver has run; the only modelled Length-word assert reachable here (GCD lane; `Length != 0` at Gcd.c:463/:633 absent from FD10 binary) |
| Pre-CpuDxe dispatch (PcdDxe, EnvDxe, ReportStatusCodeRouter, StatusCodeHandler, RuntimeDxe) | own asserts under their own base names; no Length-value candidate | GCD lane found no Length-word value assert in adjacent modules (only CpuDxe `Mmu.c:544` pointer-null form). Cannot produce `ASSERT [DxeCore] … Length` — that base name requires the asserting code to execute inside DxeCore |
| CpuDxe entry (dispatch #6) | (a) own `[ArmCpuDxe]` asserts incl. Mmu.c:544; (b) **via install at CpuDxe.c:435 → DxeCore MemProt notify → `MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0`** | (b) is the *only* dispatch-stage path matching "ASSERT [DxeCore] mentioning Length". Screen neighbours: `Loading driver B8D9777E-…` (Dispatcher:455), `Loading driver at …` (Image:869), `InstallProtocolInterface: <CpuArch GUID> …` (Handle:461) |
| Post-CpuDxe (ArmGicDxe, MetronomeDxe, ArmTimerDxe, SmemDxe, …, BdsDxe) | hangs/asserts under their own names | MemProt notify already fired-and-passed (policy 0 ⇒ image step Done at MemoryProtection.c:1144-1147); DxeCore-service asserts they trigger (e.g. Page.c) are Start/merge-length forms per GCD lane, not a bare `Length` expression |

## 4. Photo-match table (top rows decide fastest)

FB is 90×100, no scrollback: >100 rows back is cleared, not scrolled
(DEBUGCAP §2). Photograph the full frame, bottom last-line first.

| # | Last visible line(s) on photo | Hang window = next step |
|---|---|---|
| 1 | `Failed to Locate "DXE Heap" Memory Region!` | Sec.c:71 → return; MemoryPeim/DxeCore never reached (FD9 rename mode; modelled absent FD10) |
| 2 | `CoreInitializeMemoryServices:` + `BaseAddress - 0x… Length - 0x… MinimalMemorySizeNeeded - 0x…` + `ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded` | Deadloop at Gcd.c:2518 (FD10 :2791). Photo values settle it: modelled Length ≈ `0x966000–0x9C5730` vs Minimal `0x1D2000` (GCD lane); MemProt never registered |
| 3 | GCD pair (row 2) with **no** ASSERT line in frame | Between Gcd.c:2513 and :2518 there is only the assert — almost certainly cropped bottom; re-photo full frame before concluding |
| 4 | `MemoryProfileInit MemoryProfileContext - 0x…` (and nothing after) | :2518 passed. Window: Handle/Image init DxeMain:282/:288 or GCD priming :297 (silent; DEBUG_GCD dumps suppressed) |
| 5 | `DxeMain: MemoryBaseAddress=0x… MemoryLength=0x…` (and nothing after) | **Full GCD passed.** Window: silent D8–D13 (config tables, HOB dump, Event, MemProt register, FwVol/Dispatcher init) up to first `Loading driver` |
| 6 | `HOBLIST address in DXE = 0x…` / `Memory Allocation …` / `FV Hob …` last | Inside/just after DEBUG_CODE HOB dump D9 (loop has no hang point — likely cropped frame) → next window is D10–D13 silent middle |
| 7 | `Loading driver <GUID>` last (no `Loading driver at …`) | `CoreLoadImage` for that GUID (Dispatcher.c:456) — GUID names the driver (§3; `B8D9777E-…` = CpuDxe) |
| 8 | `Loading driver at 0x… EntryPoint=0x… <name>.efi` last | `CoreStartImage` entry (Dispatcher.c:520) running `<name>`, hung before its first protocol install |
| 9 | `InstallProtocolInterface: <CpuArch GUID> …` then `ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0` | MemProt notify fired synchronously in CpuDxe install; GCD necessarily passed (rows 2/5 lines above). Window = FillInMemoryMap gap (:650/:685/:721) — MEMPROT lane modelled unreachable; live GCD/EFI state differed from model |
| 10 | `Loading driver … ArmGicDxe/TimerDxe/…` or install lines for other GUIDs last | Post-CpuDxe dispatch hang in that driver; row-9 path already passed |

No visible line at all after the SEC banner ⇒ window Sec.c:62 →
Gcd.c:2512 (all silent §1a–1b steps D1–D3 pre-print); photo alone
cannot narrow it — only an assert/ERROR line appearing would.

## 5. Harness / seed / logs

- `scripts/test-dxeseq.py` — stdlib, writes nothing. Parses live feed
  `DxeMain.c` (embedded fallback labelled, `--fallback` forces it):
  21-token ordered DxeMain sequence (:258→:594 incl. the two visible
  print literals), key live line asserts (:275/:277/:297/:475/:525/
  :550), GCD-vs-memprot order assert
  (MemoryServices < GcdServices < MemoryProtectionRegister <
  CoreDispatcher), MemoryProfileInit-before-priming and
  GcdServices-before-D7-print asserts.
  - PASS live: `logs/phase-dxeseq-harness.log` (rc=0)
  - PASS fallback: `logs/phase-dxeseq-fallback.log` (rc=0)
  - Seed FAIL rc=1: literal tmp copy with `CoreInitializeMemoryProtection ();`
    swapped before `CoreInitializeMemoryServices`, run via `--dxemain-c`
    (`logs/phase-dxeseq-seed.log`; `--seed-swap` in-memory equivalent
    also FAILs rc=1, verified).
- FV order evidence (test-fd10fv walk on FD10, read-only):
  `logs/phase-dxeseq-fvorder.log` (95 FFS, physical first-25 + full list).
- Cleanup: `logs/phase-dxeseq-cleanup.log` (scratch `tmp/phase-dxeseq/`
  removed, harness re-run PASS after cleanup).
