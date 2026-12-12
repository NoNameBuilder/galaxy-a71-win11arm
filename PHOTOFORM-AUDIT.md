# PHOTOFORM-AUDIT — photo intake form source mapping (host-only docs)

Scope: new `PHOTO-INTAKE.md` (≤50 lines) + this audit + harness only.
No QEMU, no builds, no device ops, no git. Scratch only
`tmp/phase-photoform/` (deleted at end). Logs `logs/phase-photoform-*.log`.
Read: `acpi/HANGSYNTH4-AUDIT.md` (residuals v4, 14-leaf tree DT-01..14,
photo quick-ref §3), `acpi/EXC2-AUDIT.md` (SEC 1-line vs DXE 47-line dump,
§3 discriminators), `BISECT-PROTOCOL.md` (Stage 1/2 outcome classes,
Stage 3 next lanes), `PHONE-READY.md` (photo step wording),
`ASSETS-AUDIT.md` §4 (assets table rows).

## Source mapping — each form field → source doc verbatim

| Form field (§) | Source doc | Verbatim source text |
|---|---|---|
| One form per flash+boot (§head) | `BISECT-PROTOCOL.md` intro | "One flash at a time, photograph after each flash, classify the outcome letter" |
| Photo whole top-to-bottom (§head) | `PHONE-READY.md` First check | "Photograph the **whole screen, top to bottom**, in focus, all lines, no crop. Bottom lines matter most." |
| Date/time (§1) | task spec (fill-in header) | no source phrase; blank fill-in only, no wording invented |
| Img flashed name+sha-prefix (§1) | `ASSETS-AUDIT.md` §4 | "\| `out/Mu-a71-boot-bisect.img` \| 1517568 B \| `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` \|" |
| BOOT size pit-parse / NOT-FOUND (§1) | `BISECT-PROTOCOL.md` Stage 1 step 4 | "Record its output line (`BOOT raw_token=... parsed_int=...` on success). If it prints `BOOT-SIZE-NOT-FOUND` (exit 2): fallback —" |
| heimdall rc (§1) | `BISECT-PROTOCOL.md` Stage 1 step 5 | "Require rc 0 / `BOOT upload successful`" |
| img size ≤ BOOT else STOP (§1) | `PHONE-READY.md` STOP rules | "img size must be ≤ BOOT size else STOP — do not flash." |
| Exact first/last line, transcribe all (§2) | `BISECT-PROTOCOL.md` Photo rule | "Then transcribe **all visible text lines** in your report, hex values verbatim, last line first." |
| Any ASSERT line (§2) | `BISECT-PROTOCOL.md` Photo rule | "`ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0`" ; "`ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded`" |
| `MemoryBaseAddress=` yes/no+verbatim (§2) | `BISECT-PROTOCOL.md` Photo rule | "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible ⇒ **both** GCD stages passed (full GCD passed)." |
| `Exception at` yes/no+verbatim (§2) | `acpi/EXC2-AUDIT.md` §3 | SEC: "`Synchronous Exception at 0x%llx`" — "Nothing. One line, then `CpuDeadLoop` freeze. No registers, no ASSERT." DXE first: "`Synchronous Exception at 0x%016lx`" |
| SEC 1-line vs DXE 47-line hint (§2) | `acpi/EXC2-AUDIT.md` §2b; `acpi/HANGSYNTH4-AUDIT.md` §3 | "47 fixed content lines total" (HANGSYNTH4) ; DXE "last line verbatim `ASSERT [DxeCore\|ArmCpuDxe] CpuExceptionHandlerLib.c(438): FALSE`" |
| Exception discriminator (§2 hint) | `acpi/HANGSYNTH4-AUDIT.md` §3 | "`Exception at 0x…` ⇒ handler; `ASSERT [` + `Length` ⇒ plain assert" |
| Blank/frozen yes/no (§2) | `acpi/EXC2-AUDIT.md` §3; `BISECT-PROTOCOL.md` Stage 0 | DXE: "*(blank)(blank)*`Synchronous Exception at 0x%016lx`" ; "The text stays frozen because the firmware stopped there." |
| Class (A) checkbox (§3) | `BISECT-PROTOCOL.md` Stage 1 step 7 | "**(A) Same Length assert text as FD10**" — "last line is either" the `:529` or `Gcd.c(2791)` candidate ASSERT |
| Class (B) checkbox (§3) | `BISECT-PROTOCOL.md` Stage 1 step 7 | "**(B) Passes DxeCore lines**" — "the photo shows `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` transcribed (full GCD passed" |
| Class (C) checkbox (§3) | `BISECT-PROTOCOL.md` Stage 1 step 7 | "**(C) Different hang text**" — "record verbatim: transcribe every visible line and name the last line exactly" ; "Do not force it into (A) or (B)" |
| Class (D) checkbox (§3) | `BISECT-PROTOCOL.md` Stage 2 step 6 | "**(D) Same Length assert at the same location as FD10**" — "either candidate text verbatim, with the same preceding lines" |
| D = Stage 2 only (§3 note) | `BISECT-PROTOCOL.md` Stage 2 heading | "## Stage 2 — boot11 image (ONLY if Stage 1 outcome is (B))" |
| Next step (A) (§4) | `BISECT-PROTOCOL.md` Stage 1.5 gate | "Gate: flash the pristine control **only if FD2 class A** (same hang text as FD10)." |
| Next step (B) (§4) | `BISECT-PROTOCOL.md` Stage 2 gate | "Gate: flash boot11 **only if FD2 passes DxeCore** (Stage 1 class (B) with the MemoryBaseAddress line)." |
| Next step (C) (§4) | `BISECT-PROTOCOL.md` Stage 1 step 7 / Stage 3 | "Stage 3 maps (C) by its last line." ; Stage 3 table rows keyed by last line (e.g. `(C) \`MemoryProfileInit …\` last, nothing after`) |
| Next step (D) (§4) | `BISECT-PROTOCOL.md` Stage 2 step 6 / Stage 3 (D) row | "the FD11 delta (DWC3 pair, merged8) did **not** cause the FD10 hang" ; "Suspects remain the FD3+ memmap window (Stage 3)." |
| Bottom cut off note (§foot) | `BISECT-PROTOCOL.md` Photo rule | "A cropped bottom edge can fake a missing ASSERT line; if the bottom line is cut off, note that in the report." |
| Residual context, no new class (§2/§4) | `acpi/HANGSYNTH4-AUDIT.md` §2–§4 | "LIVE-RESIDUALS-V4: 4", "TREE-LEAVES: 14", tree "DT-01..DT-14 carried" unchanged; photo text outside appendix is residual (i) discriminator |

## Mismatches / scope notes

- Wording mismatches: none found for A–D titles, `MemoryBaseAddress=`,
  `Exception at`, pit-parse NOT-FOUND, or rc/`BOOT upload successful`
  tokens (harness-checked verbatim substrings).
- Scope limit (by task spec, not a wording error): the protocol also
  defines branch-stage sub-classes (A1/A2 pristine, B1/B2 memmaprev,
  D-later/D-different, A1a/A1b seclog). The form carries A–D only per
  task; branch photos still record verbatim last line (§2/§3-C) and the
  main agent maps sub-cases in Stage 3. No sub-class is relabelled A–D
  as a new invention; D carries the Stage 2 qualifier above.
- `Exception at` is not an outcome class: SEC 1-line vs DXE 47-line is
  a transcription discriminator (§2 hint, EXC2 §3 / HANGSYNTH4 §3);
  such a photo ticks (C) Different hang text unless a candidate
  Length ASSERT is also the last line.

## Harness / seed / logs

- `scripts/test-photoform.py` (stdlib only): tokens `MemoryBaseAddress=`,
  `Exception at`, `ASSERT`, `BOOT-SIZE-NOT-FOUND`, `pit-parse`,
  `heimdall rc`, `Img flashed`, `sha-prefix`, first/last-line fields,
  `blank or frozen`, gate line; all 4 class titles + checkboxes exactly
  A-D in order; line count ≤50.
- Seed `--seed`: copies form to `tmp/phase-photoform/`, strips class C
  title token `(C) Different hang text`, seeded verify must FAIL rc1;
  production form untouched.
- Cleanup: `tmp/phase-photoform/` removed and verified absent;
  harness re-run PASS post-cleanup. Logs: `logs/phase-photoform-*.log`.
