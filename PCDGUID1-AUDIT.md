# PCDGUID1 audit — `PcdVideoHorizontal/VerticalResolution` token-space GUID bytes in FD17 GraphicsConsoleDxe PE

Lane PCDGUID1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network, no disassemblers — Python stdlib byte search only, `nice -n 10`, ≤30s harness. Scratch only `tmp/phase-pcdguid1/` (seed copy, self-cleaned + verified absent every run). Read-only `out/` + trees (hash spot §4, harness re-hashes; no writes outside deliverables + scratch). Read first: `DSCPCD1-AUDIT.md` (§1 DSC block, §2a DEC definitions for all 5 PCDs), `PCVID1-AUDIT.md` (reader `GraphicsConsole.c:417-418` `PcdGet32`, DisplayDxe name-token ×0, DEC GUID/token quote §4), `FD17BIN1-AUDIT.md` (GraphicsConsoleDxe module row in FD17 inner FV).

**VERDICT: PCDGUID-ABSENT** — per module: FD17 `GraphicsConsoleDxe` PE contains 0 bytes_le occurrences of the `gEfiMdeModulePkgTokenSpaceGuid` pattern shared by `PcdVideoHorizontalResolution`/`PcdVideoVerticalResolution`, and 0 of the Silicium control pattern (§2). Tree `DisplayDxe.efi` likewise 0/0 (§3). Absence basis: no per-PCD GUID exists in DEC (one token-space GUID + per-PCD token numbers, §1); DynamicDefault consumers resolve the token space via the PcdDxe database, whose module *does* carry the pattern (positive control §3) — GUID absence in the consumer PE does not contradict the source reader `PcdGet32` at `:417-418` (PCVID1 §3a).

Machine tokens (harness re-counts live):
`GC_FFS=88134 GC_PE=88064 GC_PE_SHA=7c050fe967e91ec8942804ae5cab74c8f391e0705101a3e4e9c80b98d013b335 GC_GUID=CCCB0C28-4B24-11D5-9A5A-0090273FC14D GC_MDE_LE=0 GC_MDE_BE=0 GC_SIL_LE=0 GC_SIL_BE=0 GC_FFS_MDE_LE=0 DISP_SIZE=323584 DISP_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6 DISP_MDE_LE=0 DISP_SIL_LE=0 INNER_MDE_LE=3 INNER_SIL_LE=1 IMG_SHA=f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56 FD_SHA=1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c INNER_SHA=060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc`

## 1. Patterns — DEC GUID strings, mixed-endian UEFI encoding

Method stated: UEFI GUID in memory = first three fields (UINT32, UINT16, UINT16) little-endian, remaining 8 bytes verbatim — Python `uuid.UUID(s).bytes_le`. Big-endian (`bytes`/text order) searched as encoding control only.

DEC definitions (live quoted; DSCPCD1 §2a lines, GUID values from the `[Guids]` block they name):

| PCD | DEC line quoted | Token-space GUID (DEC `[Guids]`) | bytes_le pattern (hex) |
|---|---|---|---|
| `PcdVideoHorizontalResolution` (DSC `a71.dsc:116`, 4096) | `…/MdeModulePkg/MdeModulePkg.dec:1986` `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution\|800\|UINT32\|0x40000009` | `MdeModulePkg.dec:261` `gEfiMdeModulePkgTokenSpaceGuid = { 0xA1AFF049, 0xFDEB, 0x442a, { 0xB3, 0x20, 0x13, 0xAB, 0x4C, 0xB7, 0x2B, 0xBC }}` → `A1AFF049-FDEB-442A-B320-13AB4CB72BBC` | `49f0afa1ebfd2a44b32013ab4cb72bbc` |
| `PcdVideoVerticalResolution` (DSC `a71.dsc:117`, 1080) | `…/MdeModulePkg.dec:1991` `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution\|600\|UINT32\|0x4000000a` | same token-space GUID as above | same `49f0afa1…2bbc` |
| control `PcdFrameBufferWidth` (DSC `a71.dsc:88`, 1080) | `…/SiliciumPkg/SiliciumPkg.dec:39` `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferWidth\|0\|UINT32\|0x0000A000` | `SiliciumPkg.dec:11` `gSiliciumPkgTokenSpaceGuid = { 0x055720A6, 0xA739, 0x0047, { 0xBE, 0xC1, 0x67, 0xFC, 0x38, 0x34, 0x54, 0x53 } }` → `055720A6-A739-0047-BEC1-67FC38345453` | `a620570539a74700bec167fc38345453` |

Load-bearing correction to the lane premise: **H and V have no distinct GUIDs.** DEC defines one token-space GUID per package plus a per-PCD token number (`0x40000009` vs `0x4000000a`). "Both names separately" therefore yields two table rows over one identical byte pattern (harness searches it under both labels); a GUID-only census cannot attribute a hit to H vs V, and here there are no hits to attribute. Source reader (PCVID1 §3a): `GraphicsConsole.c:417-418` `HorizontalResolution = PcdGet32 (PcdVideoHorizontalResolution);` / `VerticalResolution = PcdGet32 (PcdVideoVerticalResolution);` under `[PcdsDynamicDefault]` (`a71.dsc:97,116-117`, DSCPCD1 §1) — a dynamic-PCD access resolved through the PCD database, not a GUID literal in the consumer.

## 2. FD17 GraphicsConsoleDxe PE — counts 0/0

Extraction (FD17BIN1 method, quoted): Android boot header v1, kernel size at img+8, kernel at offset 2048, gzip via `zlib.decompressobj(31)` stopping at gzip EOF; plain = 464 B BootShim + 3145728 B FD; inner FV = LZMA `FORMAT_ALONE` decompress of the FV_IMAGE GUID_DEFINED section (`9E21FD93-9C72-4C15-8C4B-E77F1DB2D792`), FFS walk base 8, UI-name from 0x15 sections (FD17BIN1 §Task 2 / `scripts/test-fd17bin1.py`).

Module row (live): `GraphicsConsoleDxe`, GUID `CCCB0C28-4B24-11D5-9A5A-0090273FC14D`, type 0x07 (DRIVER), FFS 88134 B, PE32 section 88064 B, PE sha256 `7c050fe967e91ec8942804ae5cab74c8f391e0705101a3e4e9c80b98d013b335` (machine tokens).

| Pattern (searched separately) | GC PE32 (88064 B) count | Offsets | GC FFS raw (88134 B) count |
|---|---|---|---|
| `PcdVideoHorizontalResolution` → Mde bytes_le `49f0afa1…` | 0 | [] | 0 |
| `PcdVideoVerticalResolution` → Mde bytes_le `49f0afa1…` (identical pattern) | 0 | [] | 0 |
| control `PcdFrameBufferWidth` → Silicium bytes_le `a6205705…` | 0 | [] | 0 |
| Mde bytes_be `a1aff049…` (encoding control) | 0 | [] | 0 |
| Silicium bytes_be `055720a6…` (encoding control) | 0 | [] | 0 |

## 3. DisplayDxe.efi control + positive controls (method discriminates)

Tree file `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`, 323584 B, sha256 `d4c6d9b0…c1dde6` (machine tokens; FD17 PE byte-identical, harness-asserted — FD17BIN1 row 3). Same two GUID patterns (bytes_le): **Mde 0 (offsets []), Silicium 0 (offsets [])** — GUID-presence counterpart to PCVID1 §4 name-token ×0 (ASCII and UTF-16LE): DisplayDxe neither names nor GUID-references either token space.

Positive controls (same byte-search method, FD17 inner FV 9232392 B): Mde bytes_le = **3** hits at inner offsets `0x35224` (PcdDxe RAW section +0xa8), `0x3e600` (PcdDxe PE +0x9390), `0x1f3234` (HiiDatabase PE +0x1e448); Silicium bytes_le = **1** at `0x68ef34` (SmBiosTableDxe PE +0x3c48). Bytes_be counts in the whole inner FV: Mde 0, Silicium 0. So the encoding/pattern construction finds a token-space GUID wherever a module embeds one (notably PcdDxe, the database that resolves dynamic PCDs at runtime), and the 0 counts in GraphicsConsoleDxe/DisplayDxe are genuine absences, not a pattern bug. Control expectation also holds: GraphicsConsoleDxe consumes only `PcdVideo*` (DSCPCD1 §2b: VideoH/V=2, FrameBuffer trio=0 in its tree), so Silicium-GUID 0 there is the expected negative.

## 4. Hash spot (read-only `out/` + trees, harness re-hashes)

| File | Size | sha256 |
|---|---|---|
| `out/Mu-hakios-fd17.img` | 1564672 | `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56` |
| embedded FD (/BootShim 464 B `33465060…ce4bfd`) | 3145728 | `1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c` |
| inner FV (LZMA-decompressed) | 9232392 | `060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc` |
| `…/MdeModulePkg/MdeModulePkg.dec` | 156367 | `e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31` |
| `…/SiliciumPkg/SiliciumPkg.dec` | 4488 | `e1d346b8cd55a305e3b4ef3cb3f63471489c674b4343185d615474d5890a99a4` |
| tree `DisplayDxe.efi` | 323584 | `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` |
| FD17 `GraphicsConsoleDxe` PE (extract above) | 88064 | `7c050fe967e91ec8942804ae5cab74c8f391e0705101a3e4e9c80b98d013b335` |

## 5. Gaps / residuals

- GUID absence in a consumer PE cannot, by itself, prove/disprove a dynamic-PCD runtime read (PCVID1 §4 caveat applies equally): `PcdGet32(PcdVideo*)` compiles to a database index+token lookup via PcdLib/PcdDxe; neither the token-space GUID nor (checked in probe, not relied on) the DEC token literals need appear in GraphicsConsoleDxe. The named source reader (PCVID1 §3a) remains the evidence for the read; this lane only establishes the GUID bytes are not embedded in either PE.
- H-vs-V attribution from GUID bytes alone is impossible by construction (§1, shared token space); per-PCD separation would need token/database-offset analysis of the PcdDxe database section — out of scope (no disassemblers per caps).
- hakios-nested tree carries no DEC copies (DSCPCD1 §5); DEC GUID quotes are feed-tree only, DSC setters byte-identical both trees.

## 6. Harness

`scripts/test-pcdguid1.py` (stdlib only, ≤30s): live re-extracts FD17 (img/FD/inner/BootShim shas pinned), re-parses DEC GUID lines `:261/:11` + PCD lines `:1986/:1991/:39` and rebuilds bytes_le patterns, asserts GraphicsConsoleDxe row (GUID/type/FFS 88134/PE 88064/sha), FD17 DisplayDxe PE == tree file, per-pattern counts/offsets in GC PE + GC FFS raw + DisplayDxe (H and V searched as separate labels over the shared pattern), positive controls (inner 3/1, PcdDxe PE @0x9390, HiiDatabase @0x1e448, SmBiosTableDxe @0x3c48, bytes_be 0/0), §4 hashes, audit machine tokens. `--seed` flips `PCDGUID-ABSENT`→`PCDGUID-SEEDFLIP` in a scratch copy under `tmp/phase-pcdguid1/` → token check FAIL rc1 (expected); scratch self-cleaned + verified absent every run (normal run asserts absence). Logs: `logs/phase-pcdguid1-harness.log`, `logs/phase-pcdguid1-seed.log`, `logs/phase-pcdguid1-harness-postclean.log` (+ probe logs).
