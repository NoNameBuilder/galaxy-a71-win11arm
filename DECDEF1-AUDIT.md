# DECDEF1 audit — DEC default values for 5 framebuffer PCDs (live re-read vs DSCPCD1)

Lane DECDEF1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network. Python stdlib grep/read only, `nice -n 10`, ≤30s harness. Scratch only `tmp/phase-decdef1/` (seed copy, self-cleaned + verified absent every run). Read-only trees (hash spot §4, harness re-hashes; no writes outside deliverables + scratch). Read first: `DSCPCD1-AUDIT.md` (§1 DSC block 85-118, §2a DEC definitions for all 5), `PCVID1-AUDIT.md` (§2 row 1 DEC-def lines, §4 DEC GUID/token quote), `PCDGUID1-AUDIT.md` (§1 shared token-space GUID per PCD, bytes ×0 control).

**VERDICT: DECDEF-VALUES-NAMED** — drift: **NO DRIFT / MATCH** vs DSCPCD1 on all 5 DEC definition paths+lines (§1). DEC defaults (no DSC setter at all): FrameBuffer trio `0/0/0`, VideoH `800`, VideoV `600` (§2). DSC overrides in `a71.dsc:88-90,116-117`: `1080/2400/32` and `4096/1080`. Caveat §2: removing only the `a71.dsc` Video pin but retaining `SiliciumPkg.dsc.inc` would leave Video `0/0`, not the DEC `800/600`.

Machine tokens (harness re-counts live):
`FBW_DEC=0 FBH_DEC=0 FBD_DEC=0 VIDEOH_DEC=800 VIDEOV_DEC=600 FBW_DSC=1080 FBH_DSC=2400 FBD_DSC=32 VIDEOH_DSC=4096 VIDEOV_DSC=1080 VIDEOH_INC=0 VIDEOV_INC=0 SIL_DEC_SHA=e1d346b8cd55a305e3b4ef3cb3f63471489c674b4343185d615474d5890a99a4 MDE_DEC_SHA=e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31 DSC_SHA=ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53 INC_SHA=8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132`

## 1. Per-PCD DEC definition — live re-read, MATCH DSCPCD1 §2a (no drift)

All 5 are single-line definitions: token-space GUID prefix, `|default|type|token` on one physical line — no two-line form exists for any of the 5. Leading two spaces in file omitted in the trimmed quotes below; harness asserts exact stripped lines.

| PCD | DSCPCD1 quoted DEC path:line | Live line verbatim (stripped) | Governing DEC section (live) |
|---|---|---|---|
| `PcdFrameBufferWidth` | `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dec:39` | `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferWidth\|0\|UINT32\|0x0000A000` | `:35` `[PcdsFixedAtBuild]` |
| `PcdFrameBufferHeight` | `…/SiliciumPkg.dec:40` | `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferHeight\|0\|UINT32\|0x0000A001` | `:35` `[PcdsFixedAtBuild]` |
| `PcdFrameBufferColorDepth` | `…/SiliciumPkg.dec:41` | `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferColorDepth\|0\|UINT8\|0x0000A002` | `:35` `[PcdsFixedAtBuild]` |
| `PcdVideoHorizontalResolution` | `/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/MdeModulePkg.dec:1986` | `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution\|800\|UINT32\|0x40000009` | `:1972` `[PcdsPatchableInModule, PcdsDynamic, PcdsDynamicEx]` |
| `PcdVideoVerticalResolution` | `…/MdeModulePkg.dec:1991` | `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution\|600\|UINT32\|0x4000000a` | `:1972` `[PcdsPatchableInModule, PcdsDynamic, PcdsDynamicEx]` |

Drift headline: **MATCH — 5/5 paths, line numbers, and bytes identical to DSCPCD1 §2a quotes** (PCVID1 §2 row 1 agrees on `:1986/:1991` values). Each name has exactly one non-comment DEC definition line in its file (harness-asserted; Video names also appear once each on the `:1994` comment line, PCVID1 row 2 — not a definition).

## 2. Default value per PCD — DEC default → DSC override

Numeric literal = second `|`-field of the DEC line (§1). DSC override = value after `|` in the live `a71.dsc:85-118` spot-check (feed + hakios byte-identical, DSCPCD1 §1/§4; harness re-reads `:88-90` under `[PcdsFixedAtBuild]` `:37` and `:116-117` under `[PcdsDynamicDefault]` `:97`).

| PCD | DEC default (compile-in if no DSC setter at all) | DEC type / token | DSC override (`a71.dsc`) | Branch (DSCPCD1 §2c) |
|---|---|---|---|---|
| `PcdFrameBufferWidth` (`:88`) | **0** | `UINT32` / `0x0000A000` | 1080 | dead (`!else` SimpleFbDxe) |
| `PcdFrameBufferHeight` (`:89`) | **0** | `UINT32` / `0x0000A001` | 2400 | dead |
| `PcdFrameBufferColorDepth` (`:90`) | **0** | `UINT8` / `0x0000A002` | 32 | dead |
| `PcdVideoHorizontalResolution` (`:116`) | **800** | `UINT32` / `0x40000009` | 4096 | live (GraphicsConsole pin) |
| `PcdVideoVerticalResolution` (`:117`) | **600** | `UINT32` / `0x4000000a` | 1080 | live |

Answer to "what compiles in if DSC not applied": with no DSC setter anywhere, the DEC defaults above are the compile-in values — FrameBuffer trio all-zero (dead SimpleFb would build a 0×0×0 mode), Video `800×600` (the stock text-setup-friendly default, cf. `MdeModulePkg.dec:1993-1998` comment).

Intermediate-layer caveat (live, DSCPCD1 §2a / PCVID1 row 6): `SiliciumPkg.dsc.inc:108-109` sets `…PcdVideoHorizontalResolution|0` / `…PcdVideoVerticalResolution|0` under `[PcdsDynamicDefault]` (`:107`), and `a71.dsc:116-117` overrides those. So in the real a71 include chain there are three layers — DEC `800/600` → dsc.inc `0/0` → a71.dsc `4096/1080` — and deleting only the a71.dsc pin yields `0/0` (GraphicsConsole highest-resolution branch), not `800/600`. The FrameBuffer trio has no dsc.inc setter (count 0 each, harness-asserted), so DEC `0` stands directly under the a71.dsc setters for that trio.

## 3. Token-space + PCD class

Video PCDs (shared GUID token, PCDGUID1 §1 — H/V distinguished only by token number, no per-PCD GUID):

- DEC `[Guids]` section header: `/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/MdeModulePkg.dec:253` `[Guids]`
- Shared token-space GUID definition, `:261` (preceded by `:259` `## MdeModule package token space guid`, `:260` `# Include/Guid/MdeModulePkgTokenSpace.h`): `gEfiMdeModulePkgTokenSpaceGuid       = { 0xA1AFF049, 0xFDEB, 0x442a, { 0xB3, 0x20, 0x13, 0xAB, 0x4C, 0xB7, 0x2B, 0xBC }}` → `A1AFF049-FDEB-442A-B320-13AB4CB72BBC`.
- PCD class section governing `:1986/:1991`: `:1972` `[PcdsPatchableInModule, PcdsDynamic, PcdsDynamicEx]`. No `FixedAtBuild` class and no `PcdFlexible*` token appears in either Video definition line or in that governing section header.

FrameBuffer PCDs (for completeness, same shape):

- `[Guids]` header: `…/SiliciumPkg.dec:10`; GUID definition `:11`: `gSiliciumPkgTokenSpaceGuid          = { 0x055720A6, 0xA739, 0x0047, { 0xBE, 0xC1, 0x67, 0xFC, 0x38, 0x34, 0x54, 0x53 } }` → `055720A6-A739-0047-BEC1-67FC38345453` (PCDGUID1 §1 control).
- PCD class section governing `:39-41`: `:35` `[PcdsFixedAtBuild]` — `FixedAtBuild` present here (DEC class matches the DSC `[PcdsFixedAtBuild]` `:37` governing `a71.dsc:88-90`). No `PcdFlexible*` token in the trio definition lines.

Class-token summary: `FixedAtBuild` = FrameBuffer trio only (DEC `:35`); Video pair = Patchable/Dynamic/DynamicEx (DEC `:1972`), instantiated in DSC as `[PcdsDynamicDefault]` (`a71.dsc:97`). `PcdFlexible*` token: absent from all 5 definition lines and both governing DEC section headers.

## 4. Hash spot (read-only trees, harness re-hashes)

| File | Size | sha256 |
|---|---|---|
| `…/SiliciumPkg/SiliciumPkg.dec` | 4488 | `e1d346b8cd55a305e3b4ef3cb3f63471489c674b4343185d615474d5890a99a4` |
| `…/MdeModulePkg/MdeModulePkg.dec` | 156367 | `e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31` |
| `…/Platforms/Samsung/a71Pkg/a71.dsc` (feed) | 5712 | `ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53` |
| `…/a71Pkg/a71.dsc` (hakios) | 5712 | identical bytes to feed — **byte-identical: YES** |
| `…/SiliciumPkg/SiliciumPkg.dsc.inc` | 20259 | `8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132` |

DEC hashes match DSCPCD1 §4 / PCDGUID1 §4 exactly — independent corroboration of the no-drift headline.

## 5. Gaps / residuals (none blocks value naming)

- The three-layer Video chain (DEC `800/600` → dsc.inc `0/0` → a71.dsc `4096/1080`, §2) means "DEC default" answers the no-DSC-at-all question only; it is not the value obtained by removing the a71.dsc pin alone. Both readings are named above so neither is silently substituted for the other.
- Hakios-nested uefi tree carries no DEC copies (DSCPCD1 §5); DEC quotes are feed-tree only, DSC spot-check lines are byte-identical in both trees (§4).
- `UINT8` DEC type for `PcdFrameBufferColorDepth` vs `FixedPcdGet32` consumer (DSCPCD1 §2a note) is a type-width observation, not a default-value gap — default `0` reads identically either way.

## 6. Harness

`scripts/test-decdef1.py` (stdlib only, ≤30s): live re-read asserts exact DEC definition lines `:39-41`/`:1986/:1991` + parsed numeric defaults `0/0/0/800/600` + types/tokens, governing sections (`SiliciumPkg.dec:35`, `MdeModulePkg.dec:1972`/`:253`), token-space GUID lines (`:11`/`:261`) + absence of `PcdFlexible`/`FixedAtBuild` on Video lines, unique non-comment definition count per PCD, DSC spot-check `a71.dsc:88-90/:116-117` + headers `:37/:97` in both copies (byte-identical), dsc.inc `:107-109` `0/0` + FrameBuffer counts 0 in dsc.inc, §4 hashes, audit machine tokens. `--seed` flips `DECDEF-VALUES-NAMED`→`DECDEF-SEEDFLIP` in a scratch copy under `tmp/phase-decdef1/` → token check FAIL rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-decdef1-harness.log`, `logs/phase-decdef1-seed.log`, `logs/phase-decdef1-harness-postclean.log`.
