# ROWSTRIAGE audit — remaining HAKIOSDIFF rows timing triage (R02,R05–R08,R10,R13,R15–R17,R19,R20)

Host-only static. No device ops, no Mu edits, no git ops. Scratch only
`tmp/phase-rowstriage/` (deleted at end). Sources: `HAKIOSDIFF-AUDIT.md`
(20-row delta table, verbatim), `FD10-REPORT.md` stack,
`FD2-REPORT.md` stack steps 3–6, patch bodies in `patches/`, sibling
audits `acpi/DXESEQ-AUDIT.md` (SEC→dispatch order), `acpi/DXEPOST-AUDIT.md`
(APRIORI order FD11), `FDMEMMAP-AUDIT.md` (classes), `acpi/GAP529-AUDIT.md`
§4–§5 residuals. Tiny read-only tokens from `/home/signalss/a71/uefi`
snapshot (module-type INFs, `Sec.c`, `TimerDxe.c`, `DeviceBootManagerLib`).
Sibling snapshot: `acpi/R0911TRACE-AUDIT.md` present at lane start and used
(R09/R11 already triaged there; referenced below only as context);
`acpi/R01TRACE-AUDIT.md` absent at lane start and still absent at inventory
(`logs/phase-rowstriage-inventory.log`; `scripts/test-r01trace.py` appeared
during this lane — parallel R01 lane in flight, not relied on here).
Logs: `logs/phase-rowstriage-*.log`.

Timing classes: `PRE-DxeCore` = consumed/executed in SEC/PEI before
DxeCore entry (`DxeMain:275` memory-services init); `DxeCore-init` =
inside DxeMain before `CoreDispatcher` (`DxeMain:550`, DXESEQ §1b–1d);
`AP-dispatch` = driver entry run by CoreDispatcher (APRIORI queue first,
then DEPEX rounds, DXEPOST); `post-DxeCore Woods/Windows` = BDS-phase /
on-demand application / OS-loader era after dispatch drains. No-op rows
carry their would-be class suffixed `(no-op)` and are never early-capable
(capable = nonzero effect at that point).

## Timing table (12 rows)

| Row | Identity (1-line, from HAKIOSDIFF row) | First FD | Timing class | Evidence token | Early-capable? |
|---|---|---|---|---|---|
| R02 | `a71pkg-windows-acpi` DSC DeviceBootManagerLib drop (`a71.dsc:143`) | FD2 | post-DxeCore Woods/Windows (BDS boot-order) | live `DeviceBootManagerLib.inf:14` `LIBRARY_CLASS = DeviceBootManagerLib|DXE_DRIVER`; `DeviceBootManagerLib.c:5-8` "PlatformBootManagerBeforeConsole … last chance … before BDS enumerates boot options"; HAKIOSDIFF "BDS boot-order, post-DxeCore" | No |
| R05 | `a71pkg-windows-acpi` FDF ACPI uncomment AcpiTableDxe/AcpiPlatformDxe (`a71.fdf:97-99`) | FD2 | AP-dispatch (DEPEX round) | `AcpiTableDxe.inf:18` + `AcpiPlatformDxe.inf:14` both `MODULE_TYPE = DXE_DRIVER`; DXEPOST non-APRIORI remainder FV84 `AcpiTableDxe` / FV85 `AcpiPlatform` (dispatch after APRIORI queue drains); patch `a71.fdf` INF lines | No (execution) |
| R06 | `a71pkg-moorea-fixed-acpi` (+AML copy/delete) CSRT/MCFG drop | FD2 | AP-dispatch (via AcpiTableDxe install) | `patches/a71pkg-moorea-fixed-acpi.patch:7,13` removes `ASL|Moorea/CSRT.aml` / `ASL|Moorea/MCFG.aml` from `AcpiTables.inf` (`MODULE_TYPE = USER_DEFINED`, windows-acpi patch:72 — payload, not code); installed by AcpiTableDxe per FDMEMMAP §Sequence proof | No |
| R07 | merged DSDT copy (`acpi/merged/a71-merged.dsl`→iasl) | FD2 | AP-dispatch (via AcpiTableDxe install) | `FD2-REPORT.md:35-36` iasl merged → `Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml`; `AcpiTables.inf` `ASL|DSDT.aml` (USER_DEFINED payload, windows-acpi patch:76); same AcpiTableDxe install point as R06 | No |
| R08 | `a71pkg-memmap-msa` DXE Heap split + WLAN MSA Reserv + DXE Heap Upper Conv (71→73) | FD3 | **PRE-DxeCore — RED FLAG** | patch target `MemoryMapLib.c` keeps `{"DXE Heap", 0x97700000, 0x03000000, …Conv…}` (patch:13); consumed in SEC `InitializeMemory` at `Sec.c:62` `LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);` before PHIT/HOB build (DXESEQ §1a S5–S6) | **YES — FD3, outside ≤FD2 claim scope** |
| R10 | `a71pkg-memmap-modem` comment-only negative (89→89) | FD3+ | PRE-DxeCore (would-be, no-op) | `patches/a71pkg-memmap-modem.patch:7-12` every added line is `//` comment; HAKIOSDIFF "comment-only negative; zero descriptor bytes" | No (zero effect) |
| R13 | `a71pkg-gic-timer-fix` adds `PcdArmArchTimerVirtIntrNum\|19`, `PcdArmArchTimerHypIntrNum\|16` | FD6 tmp / FD7+ | AP-dispatch | patch `a71.dsc` PCD lines 15–16; sole consumer `TimerDxe.c:391-392` `PcdGet32 (PcdArmArchTimerVirtIntrNum/HypIntrNum)` in TimerDxe (`MODULE_TYPE = DXE_DRIVER`, AP9 per DXEPOST — after `DxeMain:275` GCD) | No |
| R15 | `a71pkg-fv-trim` adds DisplayReEnablerDxe INF to DXE.inc + APRIORI.inc (FD9 only, 72288 B) | FD9 | AP-dispatch (APRIORI, after DisplayDxe) | live `DisplayReEnablerDxe.inf:4-5` `FILE_GUID = BB137A47-96F3-4A7B-BFA3-BDBFF9678076`, `MODULE_TYPE = DXE_DRIVER`; patch adds INF to both `Include/DXE.inc` and `Include/APRIORI.inc` — APRIORI scheduling still runs only at `CoreDispatcher` (DXESEQ §1e), post-GCD | No |
| R16 | `a71pkg-fv-trim-fix` comment-only omission of DisplayReEnablerDxe (zero INF) | FD10+ | AP-dispatch (would-be, no-op) | patch header "comment-only documented omission, zero INF lines added"; every added line is `#` comment; net vs pristine = module absent in FD10/FD11 FV | No (module absent) |
| R17 | `a71pkg-xhci-input` adds UiApp INF (DXE.inc + DSC [Components], 136288 B) | FD9+ | post-DxeCore Woods/Windows (BDS on-demand app, inert) | live `UiApp.inf:13-14` `FILE_GUID = 462CAA21-7614-4503-836E-8AB6F4662331`, `MODULE_TYPE = UEFI_APPLICATION`; patch: "NOT added to APRIORI.inc: UiApp is UEFI_APPLICATION (dispatched on demand)", no BDS launcher hook | No (execution; FV-size side effect only) |
| R19 | `memmap-heap2-fix` comment-only NEGATIVE, absent at FD11 build | FD11 slot | PRE-DxeCore (would-be, no-op) | `patches/memmap-heap2-fix.patch:12-17` every added line is `//` comment, descriptor line unchanged; HAKIOSDIFF "absent at FD11 build (`FD11_ALLOW_NO_HEAP2=1`)" | No (zero effect, absent) |
| R20 | `a71pkg-dwc3-host` adds XhciPciEmulationDxe + XhciDxe to DXE.inc + APRIORI.inc | FD11 | AP-dispatch (AP53/AP54 in FD11) | patch header `XhciPciEmulationDxe (FILE_GUID BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1, DXE_DRIVER)` + `XhciDxe (B7F50E91-A759-412C-ADE4-DCD03E7F7C28, DXE_DRIVER)`; DXEPOST FD11 APRIORI AP53/AP54 | No (FD11-only; cannot cause FD10) |

No row of the twelve is `DxeCore-init`: every code-bearing row is either
SEC-consumed data (R08, and would-be R10/R19), a dispatcher-run driver
(R05, R13-via-TimerDxe, R15, R20), a payload installed by such a driver
(R06, R07, via R05), or a BDS/on-demand application-phase item (R02, R17).

## Completeness check — "only R01 early-capable" ≤FD2

Claim (HAKIOSDIFF §Bisect mapping outcome A + Task 4): of the ≤FD2 rows,
only R01 (SerialPortLib override drop) is early-capable.

- Comparator (out of scope, re-verified this lane): R01's lib is
  `MODULE_TYPE = BASE`, `LIBRARY_CLASS = SerialPortLib`
  (live `SecLogSerialPortLib.inf:11,13`), linked into SEC itself —
  `Sec.c:104` `SerialPortInitialize()` in `SecEntry` before
  `InitializeMemory()` (DXESEQ §1a S2 before S5). PRE-capable stands.
- In-scope ≤FD2 rows classed here — R02, R05, R06, R07 — are all
  AP-dispatch or post-DxeCore by execution (table above). **No other
  ≤FD2 PRE-execution-capable row found; the claim stands as stated.**
- Absolute scope (all 12 rows): exactly one other RED flag — **R08**
  (FD3, PRE-DxeCore SEC-consumed descriptor data, nonzero effect:
  named heap shrinks to `0x97700000+0x03000000`, lookup still FOUND).
  R08 is outside the ≤FD2 claim, so it does not falsify it. R10/R19
  target the same SEC-consumed table but are comment-only (R19 also
  absent at build) — not capable.
- Amber placement caveat (not RED): R03/R05/R06/R07 and every other
  FV-content row change FVMAIN size, which SEC consumes at
  `DecompressFirstFv()` (`Sec.c:145`) / `LoadDxeCoreFromFv` (`:152`,
  DXESEQ S8–S9) before DxeCore entry. FDMEMMAP classes `windows-acpi`
  "NONE for SEC heap; MED-small FV" on exactly this effect. Counted
  here as a placement side effect, not PRE execution; it is carried
  into the suspect orders below at low rank. If "early-capable" is
  ever redefined to include FV placement, the ≤FD2 claim needs that
  qualifier — under the execution definition HAKIOSDIFF used, it holds.

## Updated suspect order — outcome A (FD2 fails same text, class A)

Suspects are ≤FD2 by construction (FD2 passes ⇒ outcome B instead).

1. **R01** SerialPortLib drop — sole PRE-capable ≤FD2 patch row (above).
2. **Outside the patch stack** — pristine-base / build-environment delta
   (stage-0 pristine build unavailable, `BISECT-AUDIT.md`) or GAP529 §4
   residuals (EnvDxe binary-only driver, arbitrary corruption) /
   paraphrase-error or non-assert deadloop (GAP529 §5). Promoted above
   rows 3–4 because triage timing-exonerates all of them for a
   DxeCore-init-window hang.
3. **R05 + R07 + R06** (completeness only) — AP-dispatch execution;
   retained solely for the amber FV-placement side effect at SEC
   decompress. R06/R07 have no independent timing (payloads via R05).
4. **R02, R03/R04** — post-DxeCore (BDS boot-order lib / dropped
   `UEFI_APPLICATION` HakiShim, BDS-launched). Timing-exonerated.

## Updated suspect order — outcome B (FD2 passes DxeCore lines, class B)

FD2 passing exonerates the whole ≤FD2 stack as a sufficient cause
(R02, R05, R06, R07 included). Window = FD3+.

1. **R09+R11 joint residual shrink** (context rows, triaged in
   `acpi/R0911TRACE-AUDIT.md`: direct mechanism dead in FD10 via R18
   rename; modelled-unreachable standalone, margin ≥`0x794000`) —
   still rank 1 by class/elimination, now explicitly **with R08 joint**:
   the FD10 named segment `DXE Heap 0x9A917000+0x12E9000` is the joint
   product of R08 (FD3 head split) + R09 + R11. R08 alone is
   PRE-capable but SEC-FOUND and modelled-aligned (HAKIOSDIFF/FDMEMMAP
   "HIGH (non-failing)"); it cannot be ranked above the joint shrink.
2. **R12** `memmap-reserved2` HOB growth (+11 descriptors, +1104 B HOB
   list) — context row, HIGH/tiny (FDMEMMAP rank 2; R0911TRACE §6).
3. **R14** `mu-sister-sync` `PcdImageLargeAddressLoad=TRUE` — context
   row, only MED DxeCore-placement change (FD9+; FDMEMMAP rank 3).
4. **FV-size side effects: R17** (UiApp present in FD10, inert
   application) **+ R16** (DisplayReEnabler removal delta vs FD9);
   **R15** itself is absent in FD10 (net of R16) — module timing
   exonerated, only its size delta remains.
5. Exonerated by triage in this branch: R10, R19 (no-op/absent), R13
   (consumers at AP9, GCD already passed), R20 (FD11-only), R02/R05/
   R06/R07 (≤FD2 stack passed).

## Harness

`scripts/test-rowstriage.py` (stdlib only): asserts the 12 HAKIOSDIFF
rows verbatim (patch names + first-FD tokens), parses this audit's
timing table and compares every row's class cell against an embedded
expected table, checks evidence tokens in patch bodies and live-tree
snapshot INFs/`Sec.c`/`TimerDxe.c`/`DeviceBootManagerLib` files, and
re-derives the red-flag set (PRE + nonzero effect = {R08}; ≤FD2
PRE-capable among R02/R05/R06/R07 = none). Seed: `--seed` copies this
audit to `tmp/phase-rowstriage/audit-seed.md`, flips the row-ID token
`| R08 |` → `| R88 |`, seeded verify must FAIL rc1, production audit
untouched (sha256 before/after), seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-rowstriage.py` | PASS (rc0), pre-cleanup | `logs/phase-rowstriage-harness.log` |
| `python3 scripts/test-rowstriage.py --seed` | FAIL as required (rc1) | `logs/phase-rowstriage-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-rowstriage-harness-postclean.log` |

## Cleanup

Scratch only `tmp/phase-rowstriage/`; deleted before finish, verified
absent (`logs/phase-rowstriage-cleanup.log`), harness re-run PASS
post-cleanup. No other paths written besides this audit,
`scripts/test-rowstriage.py`, and `logs/phase-rowstriage-*.log`.
