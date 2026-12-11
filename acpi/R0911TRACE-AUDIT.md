# R0911TRACE audit — HAKIOSDIFF R09 + R11 deep trace (FD2-passes / path-B suspects)

Host-only static + binary. No device ops, no Mu edits, no git ops.
Scratch only `tmp/phase-r0911trace/` (deleted at end). Live tree
`/home/signalss/a71/uefi` read-only. Artifacts read-only:
`out/SILICIUM_UEFI-windows2.fd` (FD2), `out/SILICIUM_UEFI-windows10.fd`
(FD10), intermediates `windows3.fd` / `windows5.fd` for isolation.
Premise: BISECT-PROTOCOL outcome B — FD2 passes DxeCore lines
(`DxeMain: MemoryBaseAddress=…`), so suspects are FD3+ rows; first
suspects per HAKIOSDIFF-AUDIT are R09 + R11 residual shrink.
Sibling snapshot: at lane start no `acpi/R01TRACE*` audit and no
`scripts/test-r01trace.py` present (`tmp/phase-r01trace/` empty);
R01 not covered here. Next suspects (brief only, §6): R12, R14.
Logs: `logs/phase-r0911trace-*.log`.

## Identity (verbatim)

| Row | Pristine file:line / token | Our FD-era token (patch) | Class |
|---|---|---|---|
| **R09** `a71pkg-memmap-fwregions` (FD3) | `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:48` `{"DXE Heap", 0x97700000, 0x04500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},` (live tree :48 verbatim; post-R08 intermediate removed by patch: `{"DXE Heap", 0x97700000, 0x03000000, …Conv…}` + `{"WLAN MSA", 0x9A700000, 0x00180000, …Reserv…}` + `{"DXE Heap Upper", 0x9A880000, 0x01380000, …Conv…}`, 73 desc) | patch removes the `DXE Heap` line; adds `{"PIL CDSP Heap Tail", 0x97700000, 0x00800000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},` + `{"PIL ADSP", 0x97F00000, 0x02800000, …Reserv…}` + keeps `{"WLAN MSA", …}` + `{"PIL NPU", 0x9A880000, 0x00080000, …Reserv…}` + `{"DXE Heap Upper", 0x9A900000, 0x01300000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},` (73→75 desc; no descriptor named `DXE Heap`/`DXE_Heap` remains) | descriptor rename/range — **SEC name removal** |
| **R11** `a71pkg-memmap-reserved` (FD5) | post-R09 anchor (`patches/a71pkg-memmap-reserved.patch:7`): `{"DXE Heap Upper", 0x9A900000, 0x01300000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},` (75 desc, already no `DXE Heap`) | adds `{"PIL IPA FW", 0x9A900000, 0x00010000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},` + `{"PIL IPA GSI", 0x9A910000, 0x00005000, …Reserv…}` + `{"PIL GPU", 0x9A915000, 0x00002000, …Reserv…}` + tail `{"DXE Heap Upper", 0x9A917000, 0x012E9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},` (75→78 desc; name `DXE Heap Upper` preserved) | descriptor range/carve (head carve of Upper) |

Context dependency (must not be conflated): R11's tail becomes the
FD10 *named* segment only after R18 `patches/memmap-heap-fix.patch:14`
renames `DXE Heap Upper 0x9A917000+0x012E9000` → `DXE Heap`
(same addr/len/type, FD10-only). Neither R09 nor R11 is a code/module
change; both are static `gMemoryDescriptor[]` data in
`Library/MemoryMapLib/MemoryMapLib.c`, consumed in SEC (below).

## Timing — when it executes vs SEC heap line / GCD / AP1–8

Both rows are data, read at one point: SEC `InitializeMemory`.
Ordered chain (Sec.c live tree; DxeMain/Gcd.c FD10 lines per
DXESEQ-AUDIT; AP order per DXEPOST-AUDIT):

| # | Step | R09 | R11 |
|---|---|---|---|
| 1 | `PrintFirmwareVersion` Sec.c:46–49 (`Project Silicium for %a %a` / `Firmware Version %s …`, WARN — suppressed on FD10 ERROR+INFO mask) | predecessor context only | — |
| 2 | **SEC heap line** `Sec.c:117–118 → InitializeMemory:62–63` `LocateMemoryRegionByName ("DXE Heap", …)` then `("DXE_Heap", …)` (exact case-insensitive match over `gMemoryDescriptor[]`) | **hits here**: name gone → miss (pre-R18) | range here only as named-segment candidate: in FD3–FD9 builds lookup already misses (R09); in FD10 the R18-renamed R11 tail **is** the found descriptor |
| 3 | `Sec.c:70–72` miss → DEBUG_ERROR + return; `Sec.c:119–121` SecMain return. Success → `HobConstructor:76` PHIT `Bottom=found addr, Top=addr+len` (`Hob.c:91–94`), `MemoryPeim:80` descriptor→resource/alloc HOBs + overlap gate | direct stop here (FD9-proven); never reaches 4–10 | not reached as name failure; found segment sets PHIT bottom/top |
| 4 | `BuildCpuHob:124`, `PlatformPeim:130`, `DecompressFirstFv:145`, `LoadDxeCoreFromFv:152` — top-down allocs (FVMAIN ≈`0x8AC000`, DxeCore, MMU) inside PHIT segment | — | smaller segment → less headroom over top-down consumers |
| 5 | `DxeMain:275 CoreInitializeMemoryServices` → FD10 `Gcd.c:2785–2791` prints + `ASSERT Length >= MinimalMemorySizeNeeded` (Minimal `0x1D2000`); modelled FD10 Length ≈`0x966000–0x9C5730`, margin ≥`0x794000` (GCD-AUDIT); FD2/pristine ≈`0x3B83000` | residual: largest Conv→Reserv share of shrink (see §Binary) | residual: `0x17000` head carve only (`0x10000+0x5000+0x2000`), Upper start `0x9A900000→0x9A917000` |
| 6 | `DxeMain:277 MemoryProfileInit…` (proves step-5 assert passed) → `:297 CoreInitializeGcdServices` priming → `:329–335` **`DxeMain: MemoryBaseAddress=0x… MemoryLength=0x…`** (outcome-B proof line) | either row reaching here was SEC-FOUND + GCD-passed | same |
| 7 | `DxeMain:475` MemProt register (silent) → `:550 CoreDispatcher` → **AP1** PcdDxe, **AP2** EnvDxe, **AP3** ReportStatusCodeRouterRuntimeDxe, **AP4** StatusCodeHandlerRuntimeDxe, **AP5** RuntimeDxe, **AP6** ArmCpuDxe (MemProt notify fires inside its install → `:529` candidate), **AP7** ArmGicDxe, **AP8** MetronomeDxe | no AP driver can run before step 2/5 outcome decided those rows | same |

Timing verdicts:

- **R09 — earliest possible, direct mechanism proven but dead in FD10.**
  Standalone (FD3–FD9, pre-R18) it hangs before the SEC heap PHIT/HOB
  state exists — mechanism: exact-name miss at step 2 → return at
  step 3, so FD10-class builds *without* R18 cannot boot, while FD2
  (pristine name present) passes. In FD10 itself the binary proves
  the direct mechanism dead (renamed descriptor found, §Binary).
  Residual FD10 mechanism is only sizing: R09 converts heap-window
  head `0x97700000+0x800000` (CDSP) + `0x97F00000+0x2800000` (ADSP) +
  `0x9A880000+0x80000` (NPU) from Conv to Reserv and shifts Upper
  start `0x9A880000→0x9A900000`. All R09 bases/lengths page-aligned
  → cannot fire `:529` modelled; modelled GCD Length still clears
  Minimal by ≥`0x794000` → cannot alone fire `Gcd.c:2791` modelled.
- **R11 — same consumption point, sizing-only, tiny increment.**
  No name effect at step 2 in any era (preserves `DXE Heap Upper`;
  found-status unchanged pre-R18, found-as-tail post-R18). Mechanism
  for an FD10 Length hang *only via R18*: named segment =
  `0x9A917000+0x12E9000` instead of R09-state `0x9A900000+0x1300000`
  — a `0x17000` (23-page) shrink + start shift, two orders below the
  modelled GCD margin `0x794000`. Page-aligned throughout
  (`0x5000`/`0x2000` lens included) → modelled-unreachable for
  `:529`. Verdict: **not a standalone cause** of an FD2-passes/
  FD10-Length hang under the GCD model; it merely defines the final
  segment size jointly with R09 (+R08 head carve).

Heap-window arithmetic (exact partition, top `0x9BC00000` both eras):
FD2 single `DXE Heap 0x97700000+0x4500000`; FD10 eight segments
CDSP Tail `0x97700000+0x800000` → ADSP `0x97F00000+0x2800000` →
WLAN MSA `0x9A700000+0x180000` → NPU `0x9A880000+0x80000` →
IPA FW `0x9A900000+0x10000` → IPA GSI `0x9A910000+0x5000` →
GPU `0x9A915000+0x2000` → `DXE Heap` (R11 tail)
`0x9A917000+0x12E9000` → `0x9BC00000`.

## Binary evidence — windows2.fd vs windows10.fd

Scope: raw counts whole-FD + parsed outer-SEC descriptor array
(stride `0x48` = Name[32]+Addr+Len+…; array starts `SEC DEBUG/LOG`
@`0xc070` both FDs). Inner-FV (LZMA) copies are compressed → not
raw-counted; the outer SEC copy is the one `LocateMemoryRegionByName`
reads in SEC. Harness `scripts/test-r0911trace.py` asserts all rows
live (`logs/phase-r0911trace-descriptor.log` is the discovery parse).

| Token / descriptor | FD2 `windows2.fd` (`0c30ac8a…`, 71 desc) | FD10 `windows10.fd` (`11e99730…`, 89 desc) | Verdict |
|---|---|---|---|
| `DXE Heap` descriptor (parsed) | present @`0xc340` `0x97700000+0x4500000` AddMem/SYS_MEM/Conv | present @`0xc850` `0x9A917000+0x12E9000` AddMem/SYS_MEM/Conv | **diverged** — found both eras, range is R11 tail in FD10 |
| `DXE Heap\0` raw count | 2 (lookup lit. @`0xa810` + descriptor @`0xc340`) | 2 (lookup @`0xa810` + descriptor @`0xc850`) | diverged behind equal count |
| `DXE Heap Upper` raw / parsed | absent (0) | absent (0; renamed by R18) | absent both endpoints; present intermediate (below) |
| R09: `PIL CDSP Heap Tail` / `PIL ADSP` / `PIL NPU` | absent (all 0) | present 1 each, parsed Reserv @`0xc658`/`0xc6a0`/`0xc730` | present FD10 only |
| R11: `PIL IPA FW` / `PIL IPA GSI` / `PIL GPU` | absent (all 0) | present 1 each, parsed Reserv @`0xc778`/`0xc7c0`/`0xc808` | present FD10 only |
| `WLAN MSA` (R08 context) | absent | present @`0xc6e8` `0x9A700000+0x180000` | present FD10 only |
| `Failed to Locate "DXE Heap" Memory Region!` literal | present 1 @`0xb420` | present 1 @`0xb420` | present both (string presence ≠ firing; governed by parsed found-status) |
| SEC descriptor array | 71 entries `0xc070…0xd420` | 89 entries `0xc070…0xd930` | diverged (+18: R09+R11+R12 net) |

Intermediate isolation (harness-asserted, same parse):

| FD | `DXE Heap` parsed | `DXE Heap Upper` parsed | IPA tokens |
|---|---|---|---|
| FD3 (R09, pre-R11) | **absent** (raw `DXE Heap\0`=1, lookup only) | present @`0xc460` `0x9A900000+0x1300000` | absent |
| FD5 (R09+R11, pre-R18) | **absent** (raw =1) | present @`0xc850` `0x9A917000+0x12E9000` | present 1 each |

→ R09 alone removes the name; R11 alone shifts Upper start/len
and adds IPA carves; R18 alone restores the name onto R11's tail.

## Predicted screen text if fired (+ predecessor)

| Row | Exact literal | Predecessor DEBUG / AP-driver line (photo-match) | Reachability in FD10 |
|---|---|---|---|
| **R09 direct** | `Failed to Locate "DXE Heap" Memory Region!` (Sec.c:71, ERROR — visible under `0x80000040`) | SEC banner only (`PrintFirmwareVersion` Sec.c:46–49; WARN suppressed on FD10 mask, FD9 photo showed the DXE-Heap console line). **No** `DxeMain: MemoryBaseAddress`, **no** `Loading driver …` AP1–AP8 line can precede — SecMain returns at Sec.c:119–121. Photo-match: DXESEQ row 1. | **Dead in FD10**: parsed `DXE Heap` descriptor present (§Binary). If photographed on FD10, contradicts binary — transcribe verbatim (BISECT outcome C), do not relabel. |
| **R11** (only via R18 segment) | `ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded` (FD10 line; feed `:2518`) | `CoreInitializeMemoryServices:` + `BaseAddress - 0x<BASE> Length - 0x<LENGTH> MinimalMemorySizeNeeded - 0x<MIN>` (Gcd.c:2785–2786) immediately above; **no AP-driver line precedes** (AP1 `Loading driver <PcdDxe GUID>` dispatches only at DxeMain:550, after GCD calc :275). Modelled LENGTH ≈`0x966000` vs Minimal `0x1D2000`. | Modelled-unreachable by `0x17000`-increment argument (§Timing); a photographed LENGTH < `0x1D2000` falsifies the GCD model, not R11 alone. |
| Joint residual alternative (`:529`, neither row's descriptor) | `ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0` | `DxeMain: MemoryBaseAddress=…` above, then AP6: `Loading driver B8D9777E-…` + `Loading driver at 0x… EntryPoint=0x…` + `InstallProtocolInterface: <CpuArch GUID> …` (notify fires inside ArmCpuDxe install) | Modelled-unreachable: every R09/R11 base/length `% 0x1000 == 0` (harness-asserted); GCD necessarily passed if shown (GAP529: all three Length asserts modelled-dead — paraphrase/non-assert deadloop remains outside this table). |

## Fix sketch (1-line spec each, no patch)

- **R09:** in `a71pkg-memmap-fwregions.patch`, emit the remaining Conv tail as `{"DXE Heap", 0x9A900000, 0x01300000, …Conv…}` (fold the R18 rename into R09; keep CDSP/ADSP/WLAN/NPU Reserv carves and the exact partition) so every FD3+ build is SEC-FOUND and R11/R12 isolate cleanly.
- **R11:** in `a71pkg-memmap-reserved.patch`, emit the tail as `{"DXE Heap", 0x9A917000, 0x012E9000, …Conv…}` in-patch (fold R18), or for exclusion bisect rebuild the FD5 stack minus R11 (named `0x9A900000+0x01300000`) to test the `0x17000` delta — do not drop the IPA Reserv carves in production (Windows PIL-claim protection).

## §6 Next suspects (brief mention only)

- **R12** `memmap-reserved2` (FD5): +11 descriptors splitting
  `DRAM Above Kernel`/`DRAM Above Payload` around 6 Reserv carves;
  named heap segment itself unchanged, HOB list +1104 B vs pristine.
  Next only if photo Length values exonerate the R09+R11 shrink —
  magnitude is two orders below the modelled margin in any case.
- **R14** `mu-sister-sync` (FD9): pristine overrides
  `PcdPlatformBootTimeOut|0` + `PcdImageLargeAddressLoad|FALSE`
  removed → defaults `3` / `TRUE`; LargeAddressLoad is the only
  MED DxeCore image-placement change in the stack, with no proven
  Length link. Suspect only via placement, after R12.

## Harness

`scripts/test-r0911trace.py` (stdlib): FD2/FD10 sha+size, raw token
counts, SEC descriptor-array parse (counts 71/89, `DXE Heap`
offsets/ranges/types, R09/R11 Reserv descriptors verbatim, heap
window exact partition to `0x9BC00000`, page alignment), FD3/FD5
intermediate isolation when present, patch-body + pristine
`MemoryMapLib.c:48` + live `Sec.c:62/71` token asserts.
Seed: `--seed` copies windows10.fd to
`tmp/phase-r0911trace/seed-windows10.fd`, flips parsed descriptor
name byte @`0xc850` `DXE Heap`→`DXE Heaq`, seeded verify must FAIL
rc1, production FD untouched, seed removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-r0911trace.py` | PASS (rc0), pre-cleanup | `logs/phase-r0911trace-harness.log` |
| `python3 scripts/test-r0911trace.py --seed` | FAIL as required (rc1) | `logs/phase-r0911trace-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-r0911trace-harness-postclean.log` |

Evidence logs: `logs/phase-r0911trace-inventory.log` (raw counts +
shas + sibling snapshot), `logs/phase-r0911trace-descriptor.log`
(full descriptor parse FD2/FD3/FD5/FD10), harness/seed/postclean +
`logs/phase-r0911trace-cleanup.log`.

## Cleanup

Scratch only `tmp/phase-r0911trace/`; deleted before finish,
verified empty/absent (`logs/phase-r0911trace-cleanup.log`), harness
re-run PASS post-cleanup. No other paths written besides this audit,
`scripts/test-r0911trace.py`, and `logs/phase-r0911trace-*.log`.
