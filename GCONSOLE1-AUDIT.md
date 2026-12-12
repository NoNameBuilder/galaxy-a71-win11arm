# GCONSOLE1 audit — `GraphicsConsoleDxe` `PcdGet32(PcdVideo*)` usage context live

Lane GCONSOLE1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network. Python stdlib grep/read only, `nice -n 10`, ≤45s. Scratch only `tmp/phase-gconsole1/` (seed copy, self-cleaned + verified absent every run). Read-only trees (hash spot §5, harness re-hashes). Read first: `PCVID1-AUDIT.md` (§2 row 7 path `:417-418`, §3a downstream `:426/:430-450`, §5 `GC_SHA`), `DSCPCD1-AUDIT.md` (§1 DSC pin `4096/1080` `:116-117`, §2a DEC defaults `800/600`, §2c branch), `GOPMODE1-AUDIT.md` (§1 `GraphicsOutput.h` fields `:67/:71`, §3 live branch).

**VERDICT: GCONSOLE-PCDUSE-NAMED** — live lines match PCVID1 exactly (no drift): `GraphicsConsoleControllerDriverStart` reads the PCDs into locals `HorizontalResolution`/`VerticalResolution` at `:417-418` (§1). With DSC values `4096/1080` (both non-zero) the zero/highest-resolution branch is skipped; the `else` branch calls `CheckModeSupported(4096,1080)` (§2), which loops `QueryMode(0..MaxMode-1)` and breaks only on an exact `Info->HorizontalResolution==4096 && Info->VerticalResolution==1080` match, calling `SetMode(found)` inside the helper (or skipping `SetMode` if the device is already in that mode). No exact match → returned `EFI_UNSUPPORTED`, then caller fallback chain: retry `800x600`, then adopt the GOP's current `Mode->Info`/`Mode` (§2). Module present in FD17 (§4).

Machine tokens (harness re-counts live):
`FUNC=GraphicsConsoleControllerDriverStart FUNC_SIG=365-371 FUNC_END=596 PCD_H_LINE=417 PCD_V_LINE=418 LOCAL_H=375 LOCAL_V=376 ZERO_CHECK=426 DSC_H=4096 DSC_V=1080 DEC_H=800 DEC_V=600 CHECK_FN=696-751 CHECK_LOOP=713 CHECK_EXACT=721-722 CHECK_SETMODE=733 CHECK_UNSUP=745-746 START_SETMODE=495 FALLBACK_W=800 FALLBACK_H=600 FD17_GC_PRESENT=Y GC_SHA=9cf8b1a4e3f53930221034bbeda75b0249ec45801fcc6e0c1046a2cb4721655f DSC_SHA=ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53 DEC_SHA=e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31`

## 1. Using function live — `GraphicsConsoleControllerDriverStart` `:365-596`

Exact source path (from PCVID1 row 7, verified live — line MATCH, no drift):
`/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c`

Function span stated: signature `:365-371`, closing brace `:596` (`return Status;` `:595`). Core span quoted verbatim `:390-502` (init through the `SetMode` block; locals at `:375-376`, allocations/protocol-open `:392-415`, and text-mode init `:505-596` summarized after the quote):

```
390:   ModeNumber = 0;
391: 
392:   //
393:   // Initialize the Graphics Console device instance
394:   //
395:   Private = AllocateCopyPool (
396:               sizeof (GRAPHICS_CONSOLE_DEV),
397:               &mGraphicsConsoleDevTemplate
398:               );
399:   if (Private == NULL) {
400:     return EFI_OUT_OF_RESOURCES;
401:   }
402: 
403:   Private->SimpleTextOutput.Mode = &(Private->SimpleTextOutputMode);
404: 
405:   Status = gBS->OpenProtocol (
406:                   Controller,
407:                   &gEfiGraphicsOutputProtocolGuid,
408:                   (VOID **)&Private->GraphicsOutput,
409:                   This->DriverBindingHandle,
410:                   Controller,
411:                   EFI_OPEN_PROTOCOL_BY_DRIVER
412:                   );
413:   if (EFI_ERROR (Status)) {
414:     goto Error;
415:   }
416: 
417:   HorizontalResolution = PcdGet32 (PcdVideoHorizontalResolution);
418:   VerticalResolution   = PcdGet32 (PcdVideoVerticalResolution);
419: 
420:   if (Private->GraphicsOutput != NULL) {
421:     //
422:     // The console is build on top of Graphics Output Protocol, find the mode number
423:     // for the user-defined mode; if there are multiple video devices,
424:     // graphic console driver will set all the video devices to the same mode.
425:     //
426:     if ((HorizontalResolution == 0x0) || (VerticalResolution == 0x0)) {
427:       //
428:       // Find the highest resolution which GOP supports.
429:       //
430:       MaxMode = Private->GraphicsOutput->Mode->MaxMode;
431: 
432:       for (ModeIndex = 0; (UINTN)ModeIndex < MaxMode; ModeIndex++) {
433:         Status = Private->GraphicsOutput->QueryMode (
434:                                             Private->GraphicsOutput,
435:                                             ModeIndex,
436:                                             &SizeOfInfo,
437:                                             &Info
438:                                             );
439:         if (!EFI_ERROR (Status)) {
440:           if ((Info->HorizontalResolution > HorizontalResolution) ||
441:               ((Info->HorizontalResolution == HorizontalResolution) && (Info->VerticalResolution > VerticalResolution)))
442:           {
443:             HorizontalResolution = Info->HorizontalResolution;
444:             VerticalResolution   = Info->VerticalResolution;
445:             ModeNumber           = ModeIndex;
446:           }
447: 
448:           FreePool (Info);
449:         }
450:       }
451: 
452:       if ((HorizontalResolution == 0x0) || (VerticalResolution == 0x0)) {
453:         Status = EFI_UNSUPPORTED;
454:         goto Error;
455:       }
456:     } else {
457:       //
458:       // Use user-defined resolution
459:       //
460:       Status = CheckModeSupported (
461:                  Private->GraphicsOutput,
462:                  HorizontalResolution,
463:                  VerticalResolution,
464:                  &ModeNumber
465:                  );
466:       if (EFI_ERROR (Status)) {
467:         //
468:         // if not supporting current mode, try 800x600 which is required by UEFI/EFI spec
469:         //
470:         HorizontalResolution = 800;
471:         VerticalResolution   = 600;
472:         Status               = CheckModeSupported (
473:                                  Private->GraphicsOutput,
474:                                  HorizontalResolution,
475:                                  VerticalResolution,
476:                                  &ModeNumber
477:                                  );
478:         Mode = Private->GraphicsOutput->Mode;
479:         if (EFI_ERROR (Status) && (Mode->MaxMode != 0)) {
480:           //
481:           // If set default mode failed or device doesn't support default mode, then get the current mode information
482:           //
483:           HorizontalResolution = Mode->Info->HorizontalResolution;
484:           VerticalResolution   = Mode->Info->VerticalResolution;
485:           ModeNumber           = Mode->Mode;
486:         }
487:       }
488:     }
489: 
490:     if (EFI_ERROR (Status) || (ModeNumber != Private->GraphicsOutput->Mode->Mode)) {
491:       //
492:       // Current graphics mode is not set or is not set to the mode which we have found,
493:       // set the new graphic mode.
494:       //
495:       Status = Private->GraphicsOutput->SetMode (Private->GraphicsOutput, ModeNumber);
496:       if (EFI_ERROR (Status)) {
497:         //
498:         // The mode set operation failed
499:         //
500:         goto Error;
501:       }
502:     }
```

Line numbers in the quote above are live file line numbers (PCVID1 row 7 verbatim at `:417-418`, MATCH, harness-asserted individually in §6).

Rest of function (`:505-596`, summarized, not quoted): `DEBUG` prints `GraphicsConsole video resolution %d x %d` (`:505` live); `InitializeGraphicsConsoleTextMode(H,V,ModeNumber,…)` `:510-516`; failure → `goto Error`; sets `SimpleTextOutputMode.MaxMode`, picks `PreferMode` from `PcdConOutColumn`/`PcdConOutRow` (`:531-532` live) or largest columns/rows; `InstallMultipleProtocolInterfaces` for `SimpleTextOut` `:560-565`; `Error:` label `:567` closes GOP / frees buffers / returns `Status` `:595-596`.

## 2. Mode-match logic — what happens with `4096`/`1080`

DSC values (`a71.dsc:116-117`, DSCPCD1 §1): `PcdVideoHorizontalResolution|4096`, `PcdVideoVerticalResolution|1080` — both non-zero, so live path is the `else` ("Use user-defined resolution") branch, **not** the `:426` zero/highest branch. The zero branch (quoted §1) is the fallback only when a PCD is `0` (e.g. `SiliciumPkg.dsc.inc` default `0|0`, PCVID1 row 6): it scans `QueryMode(0..MaxMode-1)` keeping the strictly greatest `Info->HorizontalResolution` (tie-break greater `Info->VerticalResolution`), adopts winner into the locals/`ModeNumber`, and `goto Error` with `EFI_UNSUPPORTED` if still zero. With the a71 pin this branch is dead — **display priority: exact-match branch wins whenever both PCDs are non-zero.**

### 2a. `CheckModeSupported(GraphicsOutput, 4096, 1080, &ModeNumber)` — `:696-751` (full function quoted)

```
696: EFI_STATUS
697: CheckModeSupported (
698:   EFI_GRAPHICS_OUTPUT_PROTOCOL  *GraphicsOutput,
699:   IN  UINT32                    HorizontalResolution,
700:   IN  UINT32                    VerticalResolution,
701:   OUT UINT32                    *CurrentModeNumber
702:   )
703: {
704:   UINT32                                ModeNumber;
705:   EFI_STATUS                            Status;
706:   UINTN                                 SizeOfInfo;
707:   EFI_GRAPHICS_OUTPUT_MODE_INFORMATION  *Info;
708:   UINT32                                MaxMode;
709:
710:   Status  = EFI_SUCCESS;
711:   MaxMode = GraphicsOutput->Mode->MaxMode;
712:
713:   for (ModeNumber = 0; ModeNumber < MaxMode; ModeNumber++) {
714:     Status = GraphicsOutput->QueryMode (
715:                                GraphicsOutput,
716:                                ModeNumber,
717:                                &SizeOfInfo,
718:                                &Info
719:                                );
720:     if (!EFI_ERROR (Status)) {
721:       if ((Info->HorizontalResolution == HorizontalResolution) &&
722:           (Info->VerticalResolution == VerticalResolution))
723:       {
724:         if ((GraphicsOutput->Mode->Info->HorizontalResolution == HorizontalResolution) &&
725:             (GraphicsOutput->Mode->Info->VerticalResolution == VerticalResolution))
726:         {
727:           //
728:           // If video device has been set to this mode, we do not need to SetMode again
729:           //
730:           FreePool (Info);
731:           break;
732:         } else {
733:           Status = GraphicsOutput->SetMode (GraphicsOutput, ModeNumber);
734:           if (!EFI_ERROR (Status)) {
735:             FreePool (Info);
736:             break;
737:           }
738:         }
739:       }
740:
741:       FreePool (Info);
742:     }
743:   }
744:
745:   if (ModeNumber == GraphicsOutput->Mode->MaxMode) {
746:     Status = EFI_UNSUPPORTED;
747:   }
748:
749:   *CurrentModeNumber = ModeNumber;
750:   return Status;
751: }
```

Match semantics stated from lines (no nearest/first-capable fallback inside the helper):

- **Exact match required:** break condition is `Info->HorizontalResolution == HorizontalResolution && Info->VerticalResolution == VerticalResolution` (`:721-722`) against the GOPMODE1 fields `GraphicsOutput.h:67` `HorizontalResolution` / `:71` `VerticalResolution`. No `<`/`>`/nearest comparison in this helper.
- **Loop:** `for (ModeNumber = 0; ModeNumber < MaxMode; ModeNumber++)` `:713`, `MaxMode = GraphicsOutput->Mode->MaxMode` `:711`; each iteration `QueryMode(ModeNumber, &SizeOfInfo, &Info)` `:714-719`, `FreePool(Info)` on every non-break path `:730/:735/:741`.
- **SetMode inside helper:** on exact match, if the device's current `Mode->Info` already equals the target (`:724-725`) → `break` with no `SetMode` (comment `:728`); else `Status = GraphicsOutput->SetMode (GraphicsOutput, ModeNumber);` `:733`, break only if `!EFI_ERROR(Status)` `:734-737`. If that inner `SetMode` fails, the loop *continues* scanning later modes (no break) — a failed exact-mode `SetMode` therefore does not immediately return error from this helper.
- **No match:** loop exhausts, `ModeNumber == MaxMode` `:745` → `Status = EFI_UNSUPPORTED` `:746`; `*CurrentModeNumber = ModeNumber` (= `MaxMode`) `:749`. (With the stock DisplayDxe `MaxMode==0xFFFFFFFF` quirk named in DSCPCD1 §1 comment, no-match would iterate ~4B times; a match at mode 0 breaks on iteration 0.)
- Caller guard after the helper returns success for a *different* index than current: `:490` `if (EFI_ERROR (Status) || (ModeNumber != Private->GraphicsOutput->Mode->Mode))` → `Status = Private->GraphicsOutput->SetMode (Private->GraphicsOutput, ModeNumber);` `:495` (live). In the normal exact-match path the helper has already set the mode (or it was already current), so this re-`SetMode` is skipped (`Status` success and `ModeNumber == Mode->Mode`); it fires on the fallback paths below where `Status` is still `EFI_ERROR`.

### 2b. Fallback chain when `4096x1080` is not found (caller, `:465-487` live)

Quoted in §1; stated step order:

1. `CheckModeSupported(GOP, 4096, 1080, &ModeNumber)` → `EFI_ERROR` (`:466`).
2. Hardcoded retry: `HorizontalResolution = 800;` / `VerticalResolution = 600;` (`:470-471`) + `CheckModeSupported(GOP, 800, 600, &ModeNumber)` (`:472-477`) — comment `:467` "try 800x600 which is required by UEFI/EFI spec".
3. If step 2 also `EFI_ERROR` and `Mode->MaxMode != 0` (`:479`): adopt the GOP's *current* mode verbatim — `HorizontalResolution = Mode->Info->HorizontalResolution;` `:483`, `VerticalResolution = Mode->Info->VerticalResolution;` `:484`, `ModeNumber = Mode->Mode;` `:485` (comment `:480`).
4. Then `:490` guard: `Status` is still the step-2 error, so `SetMode(ModeNumber)` `:495` is attempted even in step 3 (re-setting the current mode); failure → `goto Error` `:500`. If step 2 succeeded, step 3 is skipped and `Status`/`ModeNumber` are the `800x600` result.

So the fallback order is: `4096x1080` exact → `800x600` exact → GOP current mode. There is **no** nearest-resolution, largest-common, or first-mode fallback in the non-zero branch (contrast the zero branch §2 preamble, which does pick the highest supported).

## 3. Setters (from PCVID1 quotes only, no recount)

Per PCVID1 §2 row 9 / §3b: `GraphicsConsoleHelperLib` (`feed/Common/Mu/PcBdsPkg/Library/GraphicsConsoleHelperLib/GraphicsConsoleHelper.c:271,273`) contains `Status = PcdSet32S (PcdVideoHorizontalResolution, NewHorizontalResolution);` / `… (PcdVideoVerticalResolution, NewVerticalResolution);` — same `PcdSet32S` publish pattern as the other four PCVID1 setter sites (`BootManagerUiLib`, `BootMaintenanceManagerUiLib`, `UiApp/FrontPage`, `BootManagerMenuApp`). Semantics per PCVID1 §3b quote: BDS/UI code publishes a new requested resolution into the Dynamic PCDs "to Inform GraphicsConsole to change video resolution"; values flow `New*Resolution → PCD → GraphicsConsole PcdGet32` at `:417-418`. No setter site reads the PCD or fills a GOP struct (PCVID1 §3b). Not recounted here (task cap: PCVID1 quotes only).

## 4. Module presence in FD17 FD inventory

**Present: Y.** `FD17BIN1-AUDIT.md` §Task2/3 row 4 (line 83) lists `GraphicsConsoleDxe` by name among the "43 other source-built PE modules (…, Fat, GraphicsConsoleDxe, HiiDatabase, …)" and states for that row: "FFS sizes equal except SetupBrowser 162950->162438 B (row 5); DEPEX/UI/RAW sections all byte-identical, only PE32 section differs" — i.e. `GraphicsConsoleDxe`'s FFS size is equal FD17↔FD16 (its individual byte size is not quoted in FD17BIN1; no size invented here). FD17BIN1 §Task2: 97 inner FFS both sides, GUID sets/order identical, 45 changed / 52 identical — `GraphicsConsoleDxe` is in the changed set only via build-path (PDB/RSDS/SafeString) per row 4 class "build-path-only". Packaging corroboration (PCVID1 §3a): `DXE.inc:24` / `APRIORI.inc:96` include `GraphicsConsoleDxe.inf` unconditionally.

## 5. Hash spot (read-only trees, harness re-hashes)

| File | Size | sha256 |
|---|---|---|
| `feed/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c` | 60678 | `9cf8b1a4e3f53930221034bbeda75b0249ec45801fcc6e0c1046a2cb4721655f` |
| `feed/Platforms/Samsung/a71Pkg/a71.dsc` | 5712 | `ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53` |
| `feed/Mu_Basecore/MdeModulePkg/MdeModulePkg.dec` | 156367 | `e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31` |

All three identical to PCVID1 §5 / DSCPCD1 §4 tokens — source trees unchanged (no drift). `GraphicsOutput.h` fields cited from GOPMODE1 §1 (`:67`/`:71`); harness does not re-hash it (out of this lane's spot set).

## 6. Harness

`scripts/test-gconsole1.py` (stdlib only, ≤30s): live re-read asserts §1/§2 token lines by live line number (`:375-376` locals, `:417-418` PCD gets, `:426` zero check, `:430/:432/:433/:440-441/:443-445` zero-branch loop, `:452-453` unsupported, `:460/:470-471/:472/:479/:483-485` fallback chain, `:490/:495` caller `SetMode`; `CheckModeSupported` `:697/:711/:713/:714/:721-722/:724-725/:733/:745-746/:749`), DSC pin `:116-117`, DEC defaults `1986/1991`, `GraphicsOutput.h:67/:71` field lines, FD17BIN1 row-4 `GraphicsConsoleDxe` presence + FFS-equal token, §5 hashes, audit machine tokens + verdict. `--seed` flips `GCONSOLE-PCDUSE-NAMED`→`GCONSOLE-SEEDFLIP` in a scratch copy under `tmp/phase-gconsole1/` → token check FAILs, rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-gconsole1-harness.log`, `logs/phase-gconsole1-seed.log`, `logs/phase-gconsole1-harness-postclean.log`.
