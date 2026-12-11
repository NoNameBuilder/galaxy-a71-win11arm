# CHKSUM-AUDIT — `CheckSum.c(118): (Length & 0x1) == 0` trace (FD10)

Host-only static+binary. No device ops, no git. Sources:
basecore feed `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`
(exact greps below), FD10 `out/SILICIUM_UEFI-windows10.fd` (targeted
string/FFS/FV parse, ASSERTSCAN methods; full dump
`logs/phase-chksum-scan.log`). Prior lanes cited, not recomputed:
HOBSRC (descriptor-only proof, contradiction ranking), ASSERTSCAN
(binary hit lists), MEMPROT (`:529` unreachable), GCD, HOBZERO,
BINSIZE. Scratch `tmp/phase-chksum/` deleted at end (§6).

## Verdict

**UNREACHABLE on FD10 inputs — weaker candidate than `:529`.**
The assert is real and its DxeCore call path runs every boot, but
its only DxeCore input is `EFI_FIRMWARE_VOLUME_HEADER.HeaderLength`,
which is `0x48` (72, even, 8-multiple) in both FV headers present
in FD10, and is a multiple of 8 by FV construction
(56 B fixed part + 8 B BlockMap entries, §2). Firing needs a
corrupt/non-FD10 FV header in memory — no modelled FD10 source
(HOB, FFS, PE image, GCD length) feeds this `Length` at all.
It does **not** resolve the `:529`-unreachable paradox; it tightens
it (one more textual twin eliminated). Conditional fix spec §5
(spec only, no patch — GCD/coordinator owns patches).

## 1. Source trail: every CheckSum Length-mask assert + callers

Grep `Length & 0x1` over the whole feed: **exactly one hit**.
Sibling masks in the same file (for completeness):

| Assert | Function | Wrapper | Caller(s) in feed firmware |
|---|---|---|---|
| `CheckSum.c:118 ASSERT ((Length & 0x1) == 0);` | `CalculateSum16` (`CheckSum.c:107-127`; siblings `:117 Buffer & 0x1`, `:119` overflow) | `CalculateCheckSum16:151-164` → `:158` | **sole .c caller: `FwVol/Ffs.c:98`** (below) |
| `CheckSum.c:198 ASSERT ((Length & 0x3) == 0);` | `CalculateSum32` (`:187-207`) | `CalculateCheckSum32:231-244` | `UefiCpuPkg/Library/MicrocodeLib/MicrocodeLib.c:254,295` (microcode blob sizes) — not in DxeCore binary (§3) |
| `CheckSum.c:278 ASSERT ((Length & 0x7) == 0);` | `CalculateSum64` (`:267-287`) | `CalculateCheckSum64:311-324` | none in feed |

Complete `CalculateSum16|CalculateCheckSum16` grep over feed
`MdePkg/**/*.c` + `MdeModulePkg/**/*.c` (harness-asserted, §6):
4 hits only — defs/wrapper in `CheckSum.c:107,151,158` and
`Ffs.c:98`. `CalculateCheckSum16` has **zero** callers in the
feed; DxeCore calls `CalculateSum16` directly. (Host-only
exceptions outside firmware: `BaseTools/.../FvLib.c:546`,
`CommonLib.c:336` — not in FD. FD10-tree-only
`MsWheaEarlyStorageLib.c:405` caller: no Whea module among the
95 inner FFS, absent from FD10 binary.) No occurrence in
`MdeModulePkg/Core/Dxe/**` itself (grep `Length & 0x` = 0): the
string enters DxeCore solely via linked BaseLib `CheckSum.o`.

Caller chain to DxeCore entry (each hop file:line, all in
`MdeModulePkg/Core/Dxe/` unless noted):

1. `DxeMain()` (`DxeMain/DxeMain.c:235`): `FwVolBlockDriverInit`
   (`:530`) iterates FV HOBs (`FwVolBlock/FwVolBlock.c:626-647`),
   `ProduceFVBProtocolOnBuffer` installs FVB protocol
   (`:646`, install `:582-589`); `FwVolDriverInit` (`:533`)
   registers `NotifyFwVolBlock` for FVB (`FwVol/FwVol.c:717-723`);
   `CoreInitializeDispatcher` (`:545`, registers
   `CoreFwVolEventProtocolNotify` for FV2, `Dispatcher.c:1464-1470`);
   `CoreDispatcher` (`:550`).
2. Per FVB handle: `NotifyFwVolBlock` (`FwVol.c:579`) →
   `GetFwVolHeader` (`:629`; def `:175-242`: signature check
   `:201`, FS-GUID check `:209`, `AllocatePool(HeaderLength)`
   `:218`, reads rest of header `:231-233` — **no HeaderLength
   sanity check anywhere**) → `VerifyFvHeaderChecksum` (`:636`,
   `continue` on FALSE `:637-639`).
3. Per FV2 handle: `CoreFwVolEventProtocolNotify` (`:1213`) →
   `FvIsBeingProcessed` (`:1267`; def `:694`) → `GetFwVolHeader`
   (`:723`) → `VerifyFvHeaderChecksum` (`:726`).
4. `VerifyFvHeaderChecksum` (`FwVol/Ffs.c:91-105`):
   `Checksum = CalculateSum16 ((UINT16 *)FvHeader, FvHeader->HeaderLength);` (`:98`)
   → `CalculateSum16` (`CheckSum.c:107`) → **`:118` assert**.
   Failure mode intended by design: checksum ≠ 0 → FALSE → FV
   skipped. The assert pre-empts that only for odd `HeaderLength`.

## 2. Inputs: what feeds `Length`, odd reachable?

| Candidate feeder | Feeds `:118`? | FD10 values (cited/measured) |
|---|---|---|
| **FV `HeaderLength` (actual)** | **yes — only feeder** | outer FV @fd 0x0: `0x48`, `FvLength 0x300000`; inner FVMAIN @blob 0x8: `0x48`, `FvLength 0x8ac000` (harness §6). Only two `_FVH` headers in fd/blob (×1 each). Struct (`MdePkg/Include/Pi/PiFirmwareVolume.h:101-150`): 56 B fixed part + `EFI_FV_BLOCK_MAP_ENTRY` 8 B each (`:90-96`, `:149`) ⇒ well-formed `HeaderLength` = 56+8k, always 8-multiple (FD10: 56+16, one block entry + terminator) |
| HOB sizes (Resource/Alloc `Length`) | no path (sole caller above) | 89 descriptors all 4K-aligned, min `0x1000` (HOBZERO §1); `CreateHob` 8-aligns appended HOB lengths (HOBSRC §2). Irrelevant here even if odd: never passed to Sum16. (HOB *header+payload* 8-alignment is thus true but moot.) |
| FV/FFS file lengths | no | 95 inner FFS; file-data checksum uses `CalculateCheckSum8` (`Ffs.c:203,205`, Sum8 has no parity assert, `CheckSum.c:42` overflow only). FFS sizes are not parity-constrained (1/95 odd in scan) — and still never reach Sum16 |
| PE image sizes | no | DxeCore `SizeOfImage 0x94000` even (GCD-AUDIT, `PrePiLib.c:81`); other PE sizes arbitrary, but DxeMain/PeCoff path contains no Sum16 call (grep §1) |
| GCD lengths (`MinimalMemorySizeNeeded 0x1D2000` BINSIZE; modelled Length `0x966000` GCD) | no | different `Length` variable/namespace; even anyway; never passed to Sum16 |

Odd reachable? **No on FD10.** Requires (a) `HeaderLength` bytes
corrupted in memory after SEC decompression/copy (`GetFwVolHeader`
checks signature+FS-GUID first, so corruption must spare those
32 B and hit only `HeaderLength`/`Checksum` — then assert fires
instead of the designed checksum-FALSE skip), or (b) a
non-FD10 FV (capsule/external FVB) presented at runtime — post-
dispatch timing, not the early hang phase. No descriptor/HOB/
image patch can change this input: it is static FD bytes.

## 3. Module attribution + exact screen text

Targeted blob search (harness §6, scan log): `(Length & 0x1) == 0`
blob count **2**, both attributed by inner FFS walk:

| Module (UI name) | FFS GUID | Blob off (FFS+) | FFS size | String off (FFS+) |
|---|---|---|---|---|
| **DxeCore** | `D6A2CB7F-6A18-4E2F-B43B-9920A733700A` | 0x510 | 216112 | blob `0x1e36c` (+0x1de5c), ×1 in module |
| PILDxe | `1D317734-4083-47C6-83EA-E3A42F2A6BFF` | 0x617de0 | 106566 | blob `0x62ae03` (+0x13023), ×1 |

DxeCore context tokens (±): `(*Length & 0xFFF) == 0` @0x1e314 +
`((UINTN)Buffer & 0x1) == 0` @0x1e34c immediately before the
target; file literal `CheckSum.c` ×1 @0x1de6c. Siblings
`(Length & 0x3) == 0` / `(Length & 0x7) == 0`: blob ×1 each,
**PILDxe only** (DxeCore ×0 — Sum32/64 unlinked there).
`CheckSum.c` literal also in 6 other modules (Sum8/Crc linked,
Sum16 string absent, scan log).

Screen text (DEBUGCAP `ASSERT [%a] %a(%d): %a` format; binary
expression drops one paren pair vs source):

```
ASSERT [DxeCore] CheckSum.c(118): (Length & 0x1) == 0
```

PILDxe copy would print `[PILDxe]` instead — a prebuilt binary
driver (`Binaries/a71/QcomPkg/Drivers/PILDxe/PILDxe.inf`, no
source in feed tree; feeder untraceable from given sources,
dispatch ≠ DxeCore early init). It cannot match a "`[DxeCore]`"
paraphrase; noted for completeness only.

## 4. The 8 non-prime DxeCore strings (ASSERTSCAN §2) — reachable on FD10?

| # | String (blob off) | Reachable FD10? |
|---|---|---|
| 1 | `(Length & 0x1) == 0` (0x1e36c) | **No** — §2: sole feeder FV `HeaderLength` = 0x48 both FVs |
| 2 | `(Length - 1) <= (… - (UINTN)SourceBuffer)` (0x1e4f4) | No — CopyMem/CompareMem overflow wrapper; needs near-`MAX_ADDRESS` wrap, no modelled call |
| 3 | `(Length - 1) <= (… - (UINTN)Buffer)` (0x1e534) | No — Scan/Set/ZeroMem wrapper overflow form; no wrap on FD10 buffers |
| 4 | `(((Length) & ((sizeof (Value)) - 1U)) == 0U)` (0x1e5d4) | No — Scan/SetMem16/32/64 element-alignment wrapper; API-contract lengths, no modelled early path |
| 5 | `Length <= (… - (UINTN)Buffer + 1)` (0x1e6e4) | No — ZeroMem-wrapper overflow form; no wrap |
| 6 | `Length <= (… - ((UINTN)Buffer) + 1)` (0x1e75c) | No — overflow form (incl. `CalculateSum16:119` itself, right after `:118`); `HeaderLength` 72 at low DRAM, no wrap |
| 7 | `(Length - 1) <= (… - (UINTN)DestinationBuffer)` (0x218ac) | No — CopyMem/CompareMem wrapper overflow form; no wrap |
| 8 | `(AsciiStrnLenS (Format, …PcdMaximumAsciiStringLength…) <= …)` (0x21b5c) | No — SafeString/PrintLib format-length guard; format strings bounded by PCD/API contract |

## 5. Verdict ranked vs `:529` paradox + conditional fix spec

**Weaker than `:529` (prime by elimination, HOBSRC §4), stronger
than boilerplate-7.** Ranking unchanged: `:529` > `Gcd.c:2791` >
`CheckSum.c:118` > boilerplate.

Why weaker despite a literally-executed early path (strongest
pro-CheckSum point: `VerifyFvHeaderChecksum` runs at
`DxeMain:530-550`, before CpuDxe dispatch that reaches `:529` —
execution is unconditional every boot):

1. **Input is static bytes, not live state.** `:529`'s input is a
   runtime GCD-gap difference with theoretical envelope sources
   outside the modelled HOBs (MEMPROT §3 caveat) — its paradox
   retains an unknown-state escape. CheckSum's input is two
   measured constants (`0x48`/`0x48`, §2) plus an 8-multiple
   by-construction proof. Fire ⇒ surgical corruption of exactly
   the `HeaderLength` field (signature/GUID spared), for which
   no mechanism is evidenced on FD10.
2. **No modelled variable can move it.** Descriptors (all
   page-aligned), HOBs (8-aligned), FFS/PE sizes (unaligned but
   unconnected), GCD lengths (different variable) — every
   quantity prior lanes modelled is disconnected from `:118`
   by the sole-caller grep (§1). `:529` at least shares its
   input domain (GCD map) with the modelled quantities.
3. **Textual rank already third** (HOBSRC §4.1 sub-ranking):
   exact-paraphrase prime is `:529`; `0x1` vs `0xFFF` glyph
   confusion is possible at 10×32 px but `CheckSum.c(118)` vs
   `MemoryProtectionSupport.c(529)` is a large token difference.

So: **not reachable; paradox unresolved by this lane.** A photo
showing `CheckSum.c(118)` would falsify the static-FD assumption
(corrupt FV header in memory / wrong FV presented), not revive
a descriptor patch.

**Conditional fix spec (only if a photo ever proves `:118`
firing; GCD/coordinator owns any patch — none delivered):**
validate before use in `GetFwVolHeader` (`FwVol.c:218`, before
`AllocatePool`) or at `VerifyFvHeaderChecksum` head
(`Ffs.c:98`): reject when
`HeaderLength < sizeof(EFI_FIRMWARE_VOLUME_HEADER) ||
(HeaderLength & 0x1) != 0 || HeaderLength > FvLength`
→ return FALSE/`EFI_INVALID_PARAMETER` (existing FV-skip paths
`FwVol.c:636-639`, `Dispatcher.c:726` then apply). Do **not**
round/mask the length (changes checksum semantics). On FD10
inputs (`0x48` < `0x300000`/`0x8ac000`) this guard never triggers.

## 6. Harness / seed / logs

- `scripts/test-chksum.py` — stdlib only. Source: `CheckSum.c`
  `:118/:198/:278` exact lines, Sum16/wrapper, `Ffs.c:98`, full
  feed caller grep (4 hits), chain tokens. Binary (targeted
  finds only): FD size/sha, inner FFS 95, DxeCore/PILDxe FFS
  GUID/off/size, target×2 @exact offsets, context tokens
  (`(*Length & 0xFFF)`, `Buffer & 0x1`, `CheckSum.c`), siblings
  ×0 in DxeCore, 8 boilerplate ×1 each in DxeCore, both FV
  headers `HeaderLength 0x48` even, `_FVH` ×1 per layer.
  Absent basecore → labelled FALLBACK (binary checks stand).
- PASS post-cleanup: `logs/phase-chksum-test.log` (rc=0,
  regenerated after scratch deletion).
- Seed: `--seed` zeroes `(Length & 0x1) == 0` bytes at blob
  0x1e36c in `tmp/phase-chksum/seed.fd` inner blob, recompresses
  FORMAT_ALONE, splices back (GUIDED/FFS sizes patched) →
  sha/count asserts FAIL rc=1 (`logs/phase-chksum-seed.log`).
- `logs/phase-chksum-scan.log` — targeted scan with ±120 B
  contexts + module attribution (method §3).
- Cleanup: `logs/phase-chksum-cleanup.log` (scratch removed,
  harness re-run PASS).
