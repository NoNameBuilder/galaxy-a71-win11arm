# HANGSYNTH4-AUDIT — hang ruled-out registry v4 delta update (host-only docs)

Scope: synthesis from audits ONLY. No new source/binary traces, no device
ops, no Mu edits, no builds, no git. Scratch only
`tmp/phase-hangsynth4/` (deleted at end). Logs `logs/phase-hangsynth4-*.log`.
Base: `acpi/HANGSYNTH3-AUDIT.md` (8 delta rows, 29 rows DEAD 27 LIVE 2,
4 residuals ranked unmodelled > EL3 freeze > corruption > joint memmap,
14-leaf tree). This file is a delta vs v3, not a full registry reprint:
no v3 verdict flips; counts carried unchanged. EXC2 effect: the
exception-trigger rows close as built (D4-01), and the unmodelled-photo
residual narrows to an exact discriminator (D4-02, §3).

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 9
LIVE-RESIDUALS-V4: 4
TREE-LEAVES: 14

## 0. Snapshot inventory (snapshot-or-absent, stated each)

| Input | Snapshot state |
|---|---|
| `acpi/HANGSYNTH3-AUDIT.md` | PRESENT — 8 delta rows, DEAD 27 LIVE 2, 4 residuals ranked, 14-leaf tree |
| `acpi/EXC2-AUDIT.md` | PRESENT — VBAR SEC `Sec.c:180`, SEC 1-line vs DXE 47-line handlers, §4 triggers dead |
| `acpi/BOOTMGR-AUDIT.md` | PRESENT — consumer runtime need absent-token UNKNOWN, producer PRESENT (RuntimeDxe AP5) |
| `ASSETS-AUDIT.md` | PRESENT — 11 imgs match recorded sha256+size, oversize flags > boot10 class |
| `R08FD-AUDIT.md` | PRESENT audit — build rc0 but FD discarded unverified; `out/Mu-a71-boot-r08rev.img` **ABSENT** (`out/` listing checked this lane) |
| `R09FD-AUDIT.md` | PRESENT audit — not built (depprobe only); `out/Mu-a71-boot-r09rev.img` **ABSENT** |
| `R11FD-AUDIT.md` | PRESENT audit — not built (gate only); `out/Mu-a71-boot-r11rev.img` **ABSENT** |
| `GUIDE10-AUDIT.md` | PRESENT — pit gate wired in `BISECT-PROTOCOL.md` Stage 1 step 4 |
| `GUIDE11-AUDIT.md` | PRESENT — assets table appended to `TEST-GUIDE.md` (`## Boot image assets`, gate line checked this lane) |
| `out/Mu-a71-boot-seclog.img` | PRESENT per ASSETS live table + `out/` listing this lane — supersedes v3 ABSENT snapshot; oversize flag applies (§4) |

## 1. Delta table vs v3

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v3; D4 delta rows are status rows and add no v3
registry row, so carried counts above do not change.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D4-01 | EXC2 §4 exception triggers: corrupt instruction / FB data-abort / MMU-off fetch | — | DEAD | exception-trigger rows close, all dead as built: corrupt instr host FD integrity proven, no device host evidence; FB stores dead FD10 (frame inside 24 MiB, margin 14797824 B); MMU-off is entry state, identity tables, enable last (EXC2 §4) |
| D4-02 | EXC2 effect on residual (i) unmodelled photo text | RANK 1 | RANK 1-NARROWED | `Exception at` vs ASSERT-`Length` discriminator (EXC2 §3 rule): `Exception at 0x…` ⇒ handler; `ASSERT [` + `Length` ⇒ plain assert; bare SEC 1-line is not a truncated DXE dump (DXE carries `\n\n` + `0x%016lx` padding + ≥46 more lines) |
| D4-03 | EXC2 VBAR install windows + pre-install window | — | MODELLED | Two handlers, three VBAR writes: SEC `Sec.c:180` before `SecMain`, DxeCore `DxeMain.c:258` before GCD, ArmCpuDxe AP6 takeover; before `Sec.c:180` no FD10 VBAR write, FB serial not yet initialised, stale XBL VBAR only — silent, no FD10 handler text possible (EXC2 §1, §2a) |
| D4-04 | BOOTMGR Windows-loader runtime-services need | — | NO-OP | No hang effect: consumer side absent-token UNKNOWN (0 `SetVirtualAddressMap`/`RuntimeServices`/`ConvertPointer`/`GetTime` ascii+utf16le in ESP and pe), producer side PRESENT (EFIRT RuntimeDxe AP5, SVAM implemented); absent strings ≠ non-use via SystemTable offsets; post-ExitBootServices runtime matter, not a pre-DxeCore hang row (BOOTMGR §1–§3) |
| D4-05 | ASSETS live catalog, 11 imgs | — | NO-CHANGE | 11 imgs match recorded sha256+size live, no mismatches; oversize flags > 1533952 B boot10 proven-fit class: boot11/boot12/memmaprev 1564672 B, seclog 1542144 B — fit NOT claimed, BOOT size UNKNOWN pending same-session print-pit; host integrity only, no device readback verdict change (ASSETS §1–§3) |
| D4-06 | GUIDE10 pit gate (`BISECT-PROTOCOL.md`) | — | NO-CHANGE | Stage 1 step 4 now runs `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` then gate `img size must be ≤ BOOT size else STOP`; `BOOT-SIZE-NOT-FOUND` exit 2 falls back to raw capture + eyeball, real print-pit format UNKNOWN; execution gate only, no leaf/verdict change (GUIDE10) |
| D4-07 | GUIDE11 assets table in `TEST-GUIDE.md` | — | NO-CHANGE | `## Boot image assets` at EOF: 10 rows verbatim from ASSETS §4 (seclog/memmaprev/boot12/boot11 ⚠ oversize > 1533952 B, footnote fit not claimed) + gate pointer line `image size must be ≤ BOOT size else STOP` citing BISECT-PROTOCOL; docs table only, no leaf/verdict change (GUIDE11) |
| D4-08 | R08FD variant asset (B1-split memmaprev) | SPEC-ONLY | ABSENT | R08FD asset absent: build rc0 (`BUILD_RC=0`, scratch FD 3145728 B sha `4fdf97c3…6010`) but FD discarded with scratch, unverified, not packed; `out/Mu-a71-boot-r08rev.img` absent; ABORTED-BY-USER, NOT a fix, flash gate unchanged (R08FD) |
| D4-09 | R09FD / R11FD variant assets | SPEC-ONLY | ABSENT | R09FD asset absent (no build completed, sentinel + depprobe only, img absent); R11FD asset absent (no build/pack/harness, gate log only, img absent); both ABORTED-BY-USER, NOT a fix / no asset produced, specs only (R09FD, R11FD) |

Notes: D4-01/D4-03 answer the v4 EXC2 question — §4 closes the three
trigger candidates and §1/§2a model both handler windows, so an
exception photo would now falsify host-built premises rather than name
an unmodelled ABORT path. D4-02 is the only residual wording that
changes: rank 1 stays, its discriminator set gets exact (SEC 1-line,
DXE 47-line, plain ASSERT). D4-04 is a no-op for hang: BOOTMGR decides
nothing about any pre-DxeCore freeze form. D4-05–D4-07 change no
verdict: ASSETS/GUIDE10/GUIDE11 only re-prove host image identity and
wire the flash-time pit gate. D4-08/D4-09: memmaprev variant lineage
past MEMMAPFD remains spec-or-absent; no R08/R09/R11 img exists to
supersede any v3 leaf asset.

## 2. Live residuals v4 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V4: 4 — order CONFIRMED same as v3 §2. EXC2 narrows only
residual (i)'s discriminator; BOOTMGR/ASSETS/GUIDE10/GUIDE11 promote no
new candidate; R08/R09/R11 add no asset and no margin evidence.

1. **(i) Unmodelled photo text — RANK 1.** Narrowed by EXC2 §3: SEC
   1-line vs DXE 47-line vs plain ASSERT-`Length` are now exact
   discriminators, but a verbatim text outside the appendix is still
   the only discriminator host audits cannot supply; an `Exception at`
   photo would falsify D4-01 and promote (iii).
2. **(ii) EL3 CNTVCR freeze — RANK 2.** Unchanged: EXC2's pre-`Sec.c:180`
   window has no timer dependency and no VBAR write, but the
   first-`'\n'` hard-freeze form still needs EL3 `CNTCR.EN=0`,
   host-unprovable either way.
3. **(iii) Live corruption — RANK 3.** Unchanged: EXC2 §4 + ASSETS prove
   host-built FD/img integrity only; flashed-vs-packed device readback
   remains unproven, so a corrupt-instruction exception still needs
   live corruption to fire.
4. **(iv) Joint memmap interaction outside modelled margins — RANK 4.**
   Unchanged: R08/R09/R11 memmaprev variants are absent/not built and
   ASSETS flags memmaprev oversize with fit unclaimed; the live joint
   peak outside modelled margins remains the only open form.

## 3. Photo-match quick-ref ADDITIONS (from EXC2, verbatim)

Add these exact texts to the v3 §3 appendix list (v3 lines carried
unchanged). SEC handler runs from `Sec.c:180` until `DxeMain.c:258`;
DXE handler after that. One line each:

```
Synchronous Exception at 0x%llx
ASSERT [DxeCore] CpuExceptionHandlerLib.c(438): FALSE
```

- SEC-era exception (EXC2 §2a, `ArchSec.c:20-46`): format verbatim
  `"Synchronous Exception at 0x%llx\n"` (`:22`; variants
  `"IRQ Exception at 0x%llx\n"`, `"FIQ Exception at 0x%llx\n"`,
  `"SError/Abort Exception at 0x%llx\n"`). Screen form: 1 line,
  `Synchronous Exception at 0x…`, then `SerialPortWrite` → `CpuDeadLoop`
  freeze. No leading blank lines, no `0x%016lx` padding, no registers,
  no ESR/FAR, no ASSERT, no recovery.
- DXE-era exception (EXC2 §2b): header verbatim
  `"\n\n%a Exception at 0x%016lx\n"` (`CpuExceptionHandlerLib.c:307`;
  `%a` ∈ {Synchronous, IRQ, FIQ, SError}, addr = ELR) — screen first
  content line `(blank)(blank)Synchronous Exception at 0x%016lx`.
  Then 47 fixed content lines total: header 1 + fault PC 1 + GP
  X0–X28/FP/LR 8 + SIMD V0–V31 16 + SP/ELR/SPSR/FPSR/ESR/FAR block 2 +
  ESR decode 1 + cause 0–1 + stack header 1 + stack 16. Ends
  `LogToConsole` → `ASSERT (FALSE);` (`CpuExceptionHandlerLib.c(438)`)
  → `CpuDeadLoop ()`, last line verbatim
  `ASSERT [DxeCore|ArmCpuDxe] CpuExceptionHandlerLib.c(438): FALSE`
  (`[ArmCpuDxe]` post-AP6). `Length` appears nowhere in the handler.
  Recursive variant ends `Recursive exception occurred while dumping the CPU state`.
- Discriminator (EXC2 §3 rule): `Exception at 0x…` ⇒ handler;
  `ASSERT [` + `Length` ⇒ plain assert, word `Length` only in the
  plain-assert row (e.g. `ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded`).
  A bare SEC line with nothing after is SEC-era, not a DXE dump
  truncated — the DXE header carries `\n\n` + zero-padding and ≥46
  more lines follow.

## 4. Decision tree v4 (unchanged; seclog asset now present host-side)

TREE-LEAVES: 14 — tree unchanged from v3 §4 (DT-01..DT-14 carried, no leaf
added/removed/reworded). Snapshot facts only:

- Entry executable: FLASH-READY bisect img re-matched live by ASSETS
  (§1 D4-05); v3 entry gate (flash FD2 bisect img first, photograph,
  classify A/B/C) unchanged. No leaf change.
- SECLOGFD variant asset now present: `out/Mu-a71-boot-seclog.img`
  PRESENT this lane (1542144 B, ASSETS live sha match), superseding
  the v3 ABSENT snapshot — so `FD2S-SECL` leaves DT-01/DT-07 have a
  host-side asset at last, still ⚠ oversize (> 1533952 B class, fit
  NOT claimed until same-session print-pit). Leaf wording unchanged.
- GUIDE10/GUIDE11 enter only as execution references: BISECT-PROTOCOL
  Stage 1 pit gate + TEST-GUIDE `## Boot image assets` table above the
  tree entry; nothing in the tree cites a GUIDE10/GUIDE11 verdict.
- R08/R09/R11 variants: imgs absent (D4-08/D4-09), so no variant leaf
  asset exists to add; R-lines stay out of the tree.

## 5. Harness / seed / logs

- `scripts/test-hangsynth4.py` (stdlib only): delta-row count vs
  `DELTA-ROWS` token + sequential D4 numbering, old/new verdict pairs per
  row, delta tokens (`CpuExceptionHandlerLib.c(438)`, `R08FD asset absent`,
  `Sec.c:180`, `Synchronous Exception at 0x%llx`, 47 content lines,
  `Exception at` vs ASSERT-`Length` discriminator, exception-trigger rows
  close, absent-token UNKNOWN, 11 imgs match, oversize flags, pit gate,
  `Boot image assets`), residual count + rank order, tree token + seclog
  PRESENT token, both exact §3 lines.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth4/`, flips first
  verdict token `| DEAD |` → `| LIVE |`, seeded verify must FAIL rc1
  (verdict-pair mismatch); production audit untouched.
- Cleanup: `tmp/phase-hangsynth4/` removed; harness re-run PASS post-cleanup.
  Logs: `logs/phase-hangsynth4-*.log`.
