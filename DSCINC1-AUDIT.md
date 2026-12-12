# DSCINC1 audit — SiliciumPkg.dsc.inc Video PCD precedence vs a71.dsc (include order, final values)

Lane DSCINC1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network. Python stdlib grep/read only, `nice -n 10`, ≤30s harness. Scratch only `tmp/phase-dscinc1/` (seed copy, self-cleaned + verified absent every run). Read-only trees (hash spot §5, harness re-hashes; no writes outside deliverables + scratch). Read first: `DECDEF1-AUDIT.md` (DEC defaults Video `800/600`, `SiliciumPkg.dsc.inc:108-109` sets `0/0`, §2 caveat), `DSCPCD1-AUDIT.md` (§1 `a71.dsc` block 85-118, Video pin `:116-117` = `4096/1080`, §2a dsc.inc defaults, §5 hakios slice shape), `SIMPLEFB1-AUDIT.md` (§1 `a71.dsc:26` flag, §2 DSC/FDF structure).

**VERDICT: DSCINC-PRECEDENCE-NAMED** — `a71.dsc:35` `!include` is **before** the 85-118 block (not between, not after), and it transitively expands `SiliciumPkg.dsc.inc:108-109` (`0/0`) long before `a71.dsc:116-117` (`4096/1080`). No `!if` guard on any link of the include chain or around the dsc.inc Video lines. Final Video values (last-wins DSC spec rule, §3): `4096/1080`.

Machine tokens (harness re-counts live):
`VIDEOH_DEC=800 VIDEOV_DEC=600 VIDEOH_INC=0 VIDEOV_INC=0 VIDEOH_DSC=4096 VIDEOV_DSC=1080 FINAL_VIDEOH=4096 FINAL_VIDEOV=1080 A71_INC_LINE=35 MOOREA_INC_LINE=25 QCOM_INC_LINE=10 SIL_VIDEOH_LINE=108 SIL_VIDEOV_LINE=109 DSC_VIDEOH_LINE=116 DSC_VIDEOV_LINE=117 INC_SHA=8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132 MOOREA_SHA=6c068ce30cc3d3afabd5c2ff65804b1c4a439512ff0128f954d975b009a371cc QCOM_SHA=57986ebaec6204ffe1c9d226591c5395acbfb7caad849116f0ca703e393972da DSC_SHA=ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53 MDE_DEC_SHA=e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31`

## 1. SiliciumPkg.dsc.inc lines 95-125 — live verbatim

Path (exact): `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc`

Verbatim `:95-125` (leading spaces as in file):

```
  # Graphics
  #
  gSiliciumPkgTokenSpaceGuid.PcdFrameBufferDelay|10000          # In Microseconds

  #
  # Input
  #
  gEfiMdeModulePkgTokenSpaceGuid.PcdConInConnectOnDemand|TRUE

[PcdsDynamicExDefault]
  gMsGraphicsPkgTokenSpaceGuid.PcdPostBackgroundColoringSkipCount|0

[PcdsDynamicDefault]
  gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|0
  gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|0

[PcdsFeatureFlag]
  gEfiMdePkgTokenSpaceGuid.PcdComponentNameDisable|TRUE
  gEfiMdePkgTokenSpaceGuid.PcdDriverDiagnosticsDisable|TRUE
  gEfiMdePkgTokenSpaceGuid.PcdComponentName2Disable|TRUE
  gEfiMdePkgTokenSpaceGuid.PcdDriverDiagnostics2Disable|TRUE

  gEfiMdeModulePkgTokenSpaceGuid.PcdConOutGopSupport|TRUE
  gEfiMdeModulePkgTokenSpaceGuid.PcdSupportUpdateCapsuleReset|TRUE
  gEfiMdeModulePkgTokenSpaceGuid.PcdInstallAcpiSdtProtocol|TRUE

  gEmbeddedTokenSpaceGuid.PcdPrePiProduceMemoryTypeInformationHob|TRUE

!include SiliciumPkg/SecureBoot-Keys.inc
!include MdePkg/MdeLibs.dsc.inc

```

Key lines: section header `:107` `[PcdsDynamicDefault]`; Video setters `:108` `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|0` and `:109` `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|0` (both stripped-exact, harness-asserted); next section `:111` `[PcdsFeatureFlag]`. No conditional directive (`!if`/`!else`/`!endif`) appears in `:104-110` (harness-asserted). The two nested includes at `:123-124` sit **after** the Video lines within the same file, so they expand after `0/0` but still inside the transitive include from `a71.dsc:35` — both set no Video PCD (§2), so neither intervenes.

## 2. Include order — `a71.dsc` (feed + hakios) vs PCD block 85-118

`a71.dsc` has exactly one `!include` (only non-comment hit for `SiliciumPkg.dsc.inc` in a71Pkg is the comment prose at `:46`/`:100`, DSCPCD1/DECDEF1). The direct include is to MooreaPkg, **not** directly to SiliciumPkg; Silicium arrives transitively two hops down. Both `a71.dsc` copies are byte-identical (§5), so line numbers below hold for feed and hakios alike.

| Order | File : line | Line verbatim (stripped) | Position vs 85-118 block |
|---|---|---|---|
| 1 | `a71.dsc:35` (feed + hakios) | `!include MooreaPkg/MooreaPkg.dsc.inc` | **before** (35 < 85) |
| 2 | `MooreaPkg.dsc.inc:25` (feed tree only, §5) | `!include QcomPkg/QcomPkg.dsc.inc` | inside hop 1 expansion |
| 3 | `QcomPkg.dsc.inc:10` (feed tree only) | `!include SiliciumPkg/SiliciumPkg.dsc.inc` | inside hop 2 expansion |
| 4 | `SiliciumPkg.dsc.inc:108-109` under `:107` `[PcdsDynamicDefault]` | `…PcdVideoHorizontalResolution\|0` / `…PcdVideoVerticalResolution\|0` | setter inside hop 3 |
| 4b | `SiliciumPkg.dsc.inc:123-124`; `QcomPkg.dsc.inc:12-54`; `MooreaPkg.dsc.inc:27-83` | nested includes `SiliciumPkg/SecureBoot-Keys.inc`, `MdePkg/MdeLibs.dsc.inc`; remainders | after `0/0`, **no Video setter** (count 0 each, harness-asserted; `MdeLibs.dsc.inc` resolved at `Mu_Basecore/MdePkg/MdeLibs.dsc.inc`) |
| 5 | `a71.dsc:37` `[PcdsFixedAtBuild]`, `:97` `[PcdsDynamicDefault]` | resumes after hop 1 returns | block start |
| 6 | `a71.dsc:116-117` (block 85-118) | `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution\|4096` / `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution\|1080` | **last setter** |

Verbatim pin (`a71.dsc:116-117`):

```
  gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096
  gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|1080
```

Full feed-chain paths:

- hop 1 target: `/home/signalss/a71/uefi/Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc:25`
- hop 2 target: `/home/signalss/a71/uefi/Silicon/Qualcomm/QcomPkg/QcomPkg.dsc.inc:10`
- hop 3 target: `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:108-109`

So relative to the `a71.dsc` PCD block: the (single) include line is at `:35`, i.e. **50 lines before** block start `:85` and **81 lines before** the Video pin `:116`; the dsc.inc `0/0` setters are taken during expansion of `:35`, hence also before `:85-118` in processing order. There is no include between `:85` and `:118` and none after `:117` in `a71.dsc`.

Hakios note: hakios `a71.dsc` is byte-identical (§5) with the same `:35` include, but the hakios nested uefi tree (`…/hakios/…/uefi/`: `Binaries`/`Platforms`/`Resources`/`patches` only) carries no Moorea/Qcom/Silicium copies — the chain files exist only in the feed uefi tree (DSCPCD1 §5 shape; harness asserts absence in hakios). Precedence is therefore named on the feed tree's completed chain, applied to both copies via byte-identity.

Guards: `a71.dsc` has zero conditional directives (no `!if` anywhere); `QcomPkg.dsc.inc` has zero; `MooreaPkg.dsc.inc:25` is unconditional (its only `!if` is `:63` `!if $(SOC_TYPE) == 0`, after the include, governing SMBIOS strings `:64-72`, no Video); `SiliciumPkg.dsc.inc` nearest conditionals are `:68-76` (`!if $(TARGET) == DEBUG` … `!endif`, closed before `:104`) and `:139` (after `:125`) — none encloses `:107-109` or the `:35/:25/:10` include lines (harness-asserted for files/windows quoted).

## 3. Final-value rule basis + final values

Rule basis (flagged): **DSC spec-rule, not a tree quote** — in EDK II DSC processing, `!include` is textual inlining at the include point and a later PCD assignment to the same token-space PCD in the same section overrides an earlier one (last-wins). No line in any tree file states this rule; it is applied here to the observed order (§2). In-tree corroboration of the *pattern* (not the rule): `a71.dsc:46-52` comment says `SiliciumPkg.dsc.inc sets 3` for `PcdPlatformBootTimeOut` (`SiliciumPkg.dsc.inc:89` `…|3`) and then sets `…|0` at `a71.dsc:52` after the `:35` include — same post-include override shape as Video; and `a71.dsc:100` calls `0/0` the `(SiliciumPkg.dsc.inc default)` that the `:116-117` pin replaces.

| Layer | Source line | H | V |
|---|---|---|---|
| DEC default | `MdeModulePkg.dec:1986` / `:1991` (DECDEF1 §1) | 800 | 600 |
| dsc.inc setter | `SiliciumPkg.dsc.inc:108-109` under `[PcdsDynamicDefault]` `:107` | 0 | 0 |
| a71.dsc setter | `a71.dsc:116-117` under `[PcdsDynamicDefault]` `:97` | 4096 | 1080 |
| **Final (last-wins)** | — | **4096** | **1080** |

Deleting only the `a71.dsc:116-117` pin would leave `0/0` (DECDEF1 §2 caveat), because the dsc.inc setter is in the processing stream before it. DEC `800/600` is the no-DSC-setter-at-all value only.

## 4. Gaps / residuals

- Last-wins is a spec-rule application (§3), not tree-quoted; a build-log/AutoGen `Pcd` dump would be independent confirmation but is out of scope (no builds, caps).
- Hakios slice lacks the chain files (§2): precedence rests on feed-tree chain + byte-identical `a71.dsc`; if hakios installs a different Moorea/Qcom/Silicium set at packaging time it is outside both trees read here.
- `SecureBoot-Keys.inc`/`MdeLibs.dsc.inc` Video-absence is a count-0 grep result in the resolved feed files (§2/§5); a future edit adding a Video setter there would sit between `0/0` and `4096/1080` and still lose to `:116-117`.

## 5. Hash spot (read-only trees, harness re-hashes)

| File | Size | sha256 |
|---|---|---|
| `…/SiliciumPkg/SiliciumPkg.dsc.inc` | 20259 | `8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132` |
| `…/MooreaPkg/MooreaPkg.dsc.inc` | 2144 | `6c068ce30cc3d3afabd5c2ff65804b1c4a439512ff0128f954d975b009a371cc` |
| `…/QcomPkg/QcomPkg.dsc.inc` | 1705 | `57986ebaec6204ffe1c9d226591c5395acbfb7caad849116f0ca703e393972da` |
| `…/a71Pkg/a71.dsc` (feed) | 5712 | `ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53` |
| `…/a71Pkg/a71.dsc` (hakios) | 5712 | identical bytes to feed — **byte-identical: YES** |
| `…/MdeModulePkg/MdeModulePkg.dec` | 156367 | `e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31` |

INC/DSC/MDE_DEC hashes match DECDEF1 §4 exactly — independent corroboration of no drift in the files carrying the three Video layers.

## 6. Harness

`scripts/test-dscinc1.py` (stdlib only, ≤30s): live re-read asserts Silicium `:95-125` key lines (`:104/:107/:108-109/:111/:123-124`, no conditional in `:104-110`), chain lines (`a71.dsc:35` feed+hakios, `MooreaPkg.dsc.inc:25`, `QcomPkg.dsc.inc:10`, sole `!include` per file, zero conditionals in `a71.dsc`/`QcomPkg.dsc.inc`), order `35 < 85 < 116` and `a71.dsc:97/:116-117` pin, DEC `:1986/:1991` `800/600`, Video count 0 in Moorea/Qcom/SecureBoot-Keys/MdeLibs and 1 in Silicium, hakios chain files absent, §5 hashes, audit machine tokens. `--seed` flips `DSCINC-PRECEDENCE-NAMED`→`DSCINC-SEEDFLIP` in a scratch copy under `tmp/phase-dscinc1/` → FAIL rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-dscinc1-harness.log`, `logs/phase-dscinc1-seed.log`, `logs/phase-dscinc1-harness-postclean.log`.
