# DEPEX1 audit — DisplayDxe DEPEX +2 publisher-less GUIDs (FD2BIN1 UNKNOWN)

Lane DEPEX1. LIGHT: no builds, no device/flash, no QEMU/network. Python stdlib
grep/parse only, `nice -n 10`. Scratch only `tmp/phase-depex1/` (deleted at
end; see Cleanup). Logs: `logs/phase-depex1-*.log`. Trees/FDs read-only.

## Verdict

`DEPEX-ATTRIBUTED` — both GUIDs `NO-PRODUCER-IN-SCOPE`,
effect class `NO-DISPATCH-EFFECT-APRIORI-BYPASS`, origin
`PREEXISTING-UNPUBLISHED` (stock 9-GUID depex; not R01). Overrides FD2BIN1
row-3 inference ("never dispatched"): static DxeCore code + live parse of
both FDs show DisplayDxe is APRIORI-scheduled in orig and FD2 alike, so its
DEPEX is never evaluated as a dispatch gate in either FD.

## Baseline (FD2BIN1-AUDIT.md row 3 + Task 3, quoted)

> PE byte-identical (323584 B); DEPEX 126->162 B, +2 PUSH GUIDs
> `A966CC4F-EE6C-424D-A762-8ED3B5A4A501`,
> `47861DFF-556F-4269-9B28-062EC3ECB30D` | dispatch gate: publisher-less
> ordering deps => never dispatched in FD2 (UNKNOWN, see Task 3)

`scripts/test-fd2bin1.py:44` pins the same pair as `DEPEX_ADDED`; its check at
`:240` asserts PE identical, DEPEX 126->162, added set == these 2 GUIDs.
FD2 inner-FV inventory: 94 FFS (orig 92), no PEI modules.

## Task 1 — GUID producer search (text scope + binary corroboration)

Scope (extensions `.inf .dec .fdf .dsc .inc .c .h .cpp .hpp .depex`, skips
`.git`/`Build`; variants searched case-insensitively: full GUID, braced,
and first-field fragment `a966cc4f`/`47861dff` to catch C-initializer form):

| root | files scanned | `A966CC4F…A501` text hits | `47861DFF…B30D` text hits |
|---|---|---|---|
| hakios-tree `/home/signalss/a71/hakios-devices/a71/uefi` | 102 | 0 | 0 |
| Mu-Silicium feed `/home/signalss/a71/uefi` (incl. `Mu_Basecore`) | 11282 | 0 | 0 |

Binary corroboration (this lane): `bytes_le` scan over all `.efi`+`.depex`
under both trees' `Binaries/` (80 files each side): 0 hits for each GUID,
each side — including `DisplayDxe.efi` itself. Inherited publisher scan
(hakios-devices `a71/docs/verification.md:6243-6247`, commit `e35986c8`):

> Publisher scan (bytes_le over all 42 `Binaries/a71` .efi, over 305 built
> Build .ffs/.efi/.depex files, and text grep over uefi+feed INF/DEC/H):
> `A966CC4F-EE6C-424D-A762-8ED3B5A4A501` and
> `47861DFF-556F-4269-9B28-062EC3ECB30D` occur ONLY in DisplayDxe's own FFS
> DEPEX section. No publisher anywhere in our build

Per-GUID verdict: `A966CC4F-EE6C-424D-A762-8ED3B5A4A501`
`NO-PRODUCER-IN-SCOPE`; `47861DFF-556F-4269-9B28-062EC3ECB30D`
`NO-PRODUCER-IN-SCOPE`.

Stock-depex provenance (live git, hakios-devices): `e35986c8^` depex is
162 B sha256 `1160a8a2f29f1ca18fa4b8384384536925bac48301e59f7235e43b0aff451b62`,
decodes 9 PUSH + 8 AND + END, both GUIDs present (`bytes_le` offsets 69, 86);
`e35986c8` depex is 126 B sha256
`c0ddd232d91c06b28271166b6bb19cf313a94d89e9d3c74718abfbe73c342672`, neither
present. Both live trees' `DisplayDxe.depex` = the 126 B rewritten form
(same sha). FD2's 162 B depex = the stock pre-fix form.

## Task 2 — Consumer check: would DxeCore stall on DisplayDxe in FD2?

DisplayDxe.inf (`Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.inf`,
identical both trees): `DXE_DEPEX|DisplayDxe.depex|*` under
`[Binaries.AARCH64]`, `FILE_GUID = 4138022F-06C7-4F79-9C94-7E33B511A4E7`.
Packaged via `DXE.inc:67` and `APRIORI.inc:82`, both under
`!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1` (`a71.dsc:26` = 1).

DEPEX semantics if evaluated (Mu_Basecore `MdeModulePkg/Core/Dxe/Dispatcher/
Dependency.c`): `EFI_DEP_PUSH` (`:285`) does
`Status = CoreLocateProtocol (&DriverGuid, NULL, &Interface);` (`:292`),
`PUSH GUID(%g) = FALSE` on error (`:295`); the 9-PUSH/8-AND postfix ANDs all
terms, END returns the AND. `Dispatcher.c:556-557`: only `Dependent` drivers
are tested via `CoreIsSchedulable`. So absent APRIORI, an unpublished PUSH
term would gate DisplayDxe forever.

Actual FD2 path — APRIORI bypass (both FDs): live parse (FD2BIN1 extraction
method) of inner FV in both `out/` images: APRIORI file
`FC510EE7-FFDC-11D4-BD41-0080C73C8881` present orig and FD2 (1164 B, RAW
1136 B = 71 GUIDs), DisplayDxe GUID `4138022F-…` in the list both sides.
`MdePkg/Include/Guid/Apriori.h`: "list of FV filenames that the DXE
dispatcher will schedule regardless of the dependency grammar".
`Dispatcher.c:1434-1441`: APRIORI entry sets `DriverEntry->Dependent = FALSE;`
`DriverEntry->Scheduled = TRUE;`, `RESULT = TRUE (Apriori)` — DEPEX never
evaluated. DisplayDxe's first opcode is PUSH (no SOR/BEFORE/AFTER), so no
other gate applies.

Entry effect of the 2 GUIDs: none claimed beyond ordering — `DisplayDxe.efi`
contains neither GUID (`verification.md:6254-6257`: "the two missing ones are
ordering-only DEPEX deps, never LocateProtocol'd by DisplayDxe code"; this
lane's binary scan confirms 0 hits in the shipped `.efi`).

Effect class (both GUIDs): `NO-DISPATCH-EFFECT-APRIORI-BYPASS` — no stall,
no dispatch difference orig-vs-FD2 from this delta. This contradicts the
FD2BIN1 row-3/verif inference "never dispatched"; the DEVICE fact (no GOP)
is not re-litigated here — if DisplayDxe entry fails, it fails inside entry
for other reasons, not at the DEPEX gate.

## Task 3 — Origin hypothesis (evidence only)

Orig FD baseline 126 B / 7 GUIDs (rewritten hakios depex, `e35986c8`:
"Rewrite the depex with the 7 GUIDs that have publishers here; stock .efi
untouched"); FD2 162 B / 9 GUIDs (stock depex). Publishers exist in full
stock FVs but not in the shipped `Binaries/a71` set
(`verification.md:6248-6250`). Classification:
`PREEXISTING-UNPUBLISHED` — the GUIDs predate both FDs in the stock depex;
FD2 differs from orig only by build source selection (stock Mu `Binaries`
depex vs hakios-rewritten depex installed by `install-uefi-platform.py`).
Not R01: R01 is the SerialPortLib→FrameBufferSerialPortLib library swap;
DisplayDxe PE is byte-identical, so no relinkage touched this FFS.

## Harness

`scripts/test-depex1.py` (stdlib): live re-grep of both trees (asserts
scanned counts 102 / 11282 and 0 text+depex-binary hits per GUID), live
`DisplayDxe.depex` 126 B pins both trees, git `e35986c8^`/`e35986c8` depex
162/126 B pins with both GUIDs in stock only, DxeCore/APRIORI code tokens in
Mu_Basecore, APRIORI file + DisplayDxe GUID presence in both FD images,
FD2BIN1 baseline tokens, this audit's verdict tokens. `--seed`: flips one
GUID char in a tmp copy of this audit (`tmp/phase-depex1/seed-AUDIT.md`,
deleted by harness) → FAIL rc1, production audit untouched. Exit 0/1/2.

## Cleanup

Scratch `tmp/phase-depex1/` deleted after runs and verified absent;
post-cleanup harness PASS, seed FAIL rc1 (see `logs/phase-depex1-*.log`).
