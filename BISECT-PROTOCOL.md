# Device bisect + photo protocol — FD2 first, boot11 only if FD2 passes

Plain steps for the phone owner / main agent. Host-only document: this
file flashes nothing by itself. One flash at a time, photograph after
each flash, classify the outcome letter, then stop and report before
the next stage. Bisect order per `FDMEMMAP-AUDIT.md` (FD2 first,
boot11 only if FD2 passes DxeCore). Photo/flash steps consolidated
from `TEST-GUIDE.md` GUIDE2 §1–§3 and the flash pattern in
`FD10-REPORT.md`; line meanings per `acpi/DXESEQ-AUDIT.md` §4,
candidate texts per `acpi/ASSERTSCAN-AUDIT.md`, ranking per
`acpi/HOBSRC-AUDIT.md` §4.

## Artifacts (verify before any flash — stop on mismatch)

| Stage | File | Size | sha256 |
|---|---|---|---|
| 1 — FD2 bisect (test first) | `out/Mu-a71-boot-bisect.img` | 1517568 B | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` |
| 1.5 — pristine control (only if FD2 class A; **not a fix**) | `out/Mu-a71-boot-pristine.img` | 1488896 B | `d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7` |
| 1.5-S — seclog A1-branch (only if FD2 class A1; **branch asset only, not a fix**) | `out/Mu-a71-boot-seclog.img` | 1542144 B | `75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3` |
| 2 — boot11 (only if FD2 passes; **not a fix**) | `out/Mu-a71-boot11.img` | 1564672 B | `592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17` |
| 2-C — boot12 context (Stage 2 boot12 per ASSETS2 catalog; **not a fix**; context only — Stage 2 flash asset in this protocol remains boot11 above) | `out/Mu-a71-boot12.img` | 1564672 B | `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5` |
| 2-B — memmaprev outcome-B branch (only if FD2 class B; **asset only, not a fix**; 82 descriptors, R08+R09+R11 omitted) | `out/Mu-a71-boot-memmaprev.img` | 1564672 B | `731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4` |
| 2-B1a — r08rev B1-split R08-only (only after memmaprev (B1) pass photo; **asset only, not a fix**; flash gated on B1 photo only, first single-revert) | `out/Mu-a71-boot-r08rev.img` | 1564672 B | `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb` |
| 2-B1b — r11rev B1-split R11-only (only on B1 photo sequence after r08rev split; **asset only, not a fix**; flash gated on B1 photo sequence only, sequence-gated after r08rev split, before R09 (sequence R08→R11→R09), not immediate next flash) | `out/Mu-a71-boot-r11rev.img` | 1564672 B | `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b` |
| 2-B1c — r09rev B1-split R09-only (only on B1 photo sequence after r11rev split; **asset only, not a fix**; R09FD4 PASS — present, 87 desc, Heap 2/1, WLAN present; flash gated on B1 photo sequence only, flash-gated-on-B1-photo-sequence (R08→R11→R09), sequence-gated after r11rev, not immediate next flash) | `out/Mu-a71-boot-r09rev.img` | 1564672 B | `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` |
| 3-FD12 — boot12-fd12 canonical FD12 (Stage 3 late flash candidate; **asset only, not a fix**; FD12BUILD PASS — present, 89 desc, DXE Heap 0x9A917000+0x012E9000, embedded byte-equal; flash gated separately — explicit go-ahead + pit-parse BOOT size ≥ img size required, not immediate next flash) | `out/Mu-a71-boot12-fd12.img` | 1564672 B | `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` |
| 0 — current FD10 (context only, do not reflash for Stage 0) | `out/Mu-a71-boot10.img` | 1533952 B | `ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032` |

From the project root:

```bash
sha256sum out/Mu-a71-boot-bisect.img out/Mu-a71-boot-pristine.img out/Mu-a71-boot-seclog.img out/Mu-a71-boot11.img out/Mu-a71-boot-memmaprev.img
```

memmaprev row detail (`MEMMAPFD-AUDIT.md`): `out/Mu-a71-boot-memmaprev.img`
1564672 B, sha256 `731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4`,
82 descriptors (pristine 71 + R12 net +11; windows11 89 — R08+R09+R11
omitted, steps 206–208). Asset only, not a fix; flash gated on FD2
outcome-B photo (Stage 3 outcome-B branch below).

seclog row detail (`SECLOGFD-AUDIT.md`): `out/Mu-a71-boot-seclog.img`
1542144 B, sha256 `75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3`,
embedded FD `79db00735d6b34d4ea35e752cf710f84db3410450dafec3e0a48c00d495818ed`
3145728 B (canonical FD11 stack + step 1b seclog-restore after
windows-acpi, before mu-sister-sync). FrameBuffer glyph inner 0 vs
canon 43 — FB DEBUG gone. Branch asset only, not a fix; flash gated
on FD2 class A1 photo evidence (Stage 3 outcome-A/(A1) branch
below). Photo warning: GCD DEBUG lines vanish ≠ not reached —
absence proves SecLog routing, sec_log readout required instead.

Both hashes/sizes must match the table exactly (`BISECTREADY-AUDIT.md`
FLASH-READY for the bisect image; `BOOT11-AUDIT.md` FLASH-GATE:
boot11 artifact ready only, do not flash as a fix). If anything
differs, stop and report — do not flash.

## Safety — read before Stage 1

- **Model/battery/cable:** SM-A715F only (not SM-A716*), bootloader
  already unlocked (no unlock steps here), battery at least 50%,
  USB data cable (not charge-only) directly into the computer.
  Check `adb --version` and `heimdall version` answer first.
- **BOOT overwrite risk — stock AP present (`AP-PRESENT: YES`).** Every flash below is
  Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash.
  `heimdall flash --BOOT ...`: it overwrites the phone's BOOT
  partition. The exact-variant stock AP tarball that can restore
  stock BOOT,
  `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`
  (`TEST-GUIDE.md` GUIDE2 §3, `RECOVERYALT-AUDIT.md`), is **present
  locally now (5853721210 B)**. Until stock BOOT is restored from it, the phone may not boot
  Android after a bisect flash. The recovery partition is not
  touched by a `--BOOT` flash and Download Mode entry remains
  available, so you can always re-enter Download Mode for the next
  stage or a later stock restore — but do not start Stage 1 unless
  you accept the phone staying unbootable-to-Android until stock
  BOOT is restored from the AP file.
- **Pristine control flash (Stage 1.5) overwrites BOOT same as others; recovery path unchanged** (recovery partition untouched, Download Mode entry unchanged).
- **Stop conditions (stop, photograph, report — do not improvise):**
  sha256 mismatch; `heimdall detect` shows no device; flash command
  returns non-zero or no `BOOT upload successful`; Download Mode
  screen does not show SM-A715F; battery under 50%. Never flash the
  same image repeatedly hoping for a different result, and never
  flash `out/Mu-a71-boot9.img` in this protocol (known DXE Heap
  hang; it masks the DxeCore stage and has zero bisect value here).

### Readback note — heimdall cannot verify BOOT content

heimdall cannot read BOOT content: its action list
(`close-pc-screen, detect, download-pit, flash, help, info, print-pit, version`)
has no partition-content read — `print-pit`/`download-pit` give the PIT
table only (`READBACK-AUDIT.md` §1). Corruption check = prefix-compare of
an independently obtained readback vs the packed image (`READBACK-AUDIT.md`
§2 rank 1 `fastboot fetch` UNPROVEN, §3 compare spec); a successful flash
alone verifies no bytes.

## Photo rule (every stage — consolidated from GUIDE2 §1)

The firmware debug screen is 90 columns × 100 rows with **no
scrollback**: only the last ~100 printed rows are on screen, older
lines are erased. Photograph the **whole screen, top to bottom, in
focus, as soon as it freezes** — the last lines at the bottom matter
most. Then transcribe **all visible text lines** in your report,
hex values verbatim, last line first. A cropped bottom edge can
fake a missing ASSERT line; if the bottom line is cut off, note
that in the report.

Two exact FD10-binary candidate end states (match the photo's last
ASSERT line verbatim; `acpi/ASSERTSCAN-AUDIT.md`):

```
ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0
```

```
CoreInitializeMemoryServices:
BaseAddress - 0x<BASE> Length - 0x<LENGTH> MinimalMemorySizeNeeded - 0x<MINNEEDED>
ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded
```

What the intermediate lines prove (`acpi/DXESEQ-AUDIT.md` §2/§4):

- `MemoryProfileInit MemoryProfileContext - 0x...` visible ⇒ the
  `Gcd.c:2518` (FD10-tree `:2791`) assert **passed** and
  `CoreInitializeMemoryServices` returned. GCD priming may still hang.
- `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible ⇒
  **both** GCD stages passed (full GCD passed). This is the
  MemoryBaseAddress line; it is the earliest full-pass proof.
- A `:529` ASSERT on screen ⇒ GCD necessarily passed (the
  MemoryProtection notify is registered after both GCD stages and
  fires during CpuDxe dispatch).
- The `BaseAddress … Length … MinimalMemorySizeNeeded …` line alone
  proves nothing — it prints before the assert. Paired with the
  `Gcd.c(2791)` ASSERT it proves the opposite: hang at the GCD calc,
  MemoryProtection never registered.
- No new line at all after the SEC banner ⇒ window is only
  `Sec.c:62` → `Gcd.c:2512`; a photo alone cannot narrow it further.
- GCD DEBUG lines are visible because the SecLog override was dropped
  (R01 → FrameBufferSerialPortLib, FB routing; `acpi/R01TRACE-AUDIT.md`).
  If a future build restores the SecLog serial log, those lines vanish
  ≠ not reached — absence then proves a routing change, not a skipped
  stage (`SECLOG-AUDIT.md`).

## Stage 0 — photograph the current FD10 screen (before any power cycle)

Do this first, only if the phone is still showing the frozen FD10
assert screen from the boot10 flash.

1. Do not press Power, Volume, or any button. Do not unplug/replug
   anything the screen depends on. The text stays frozen because
   the firmware stopped there.
2. Photograph the whole screen per the Photo rule. Transcribe all
   visible lines, especially: which of the two candidate ASSERT
   texts is last (verbatim, with file and line number), whether
   `MemoryProfileInit MemoryProfileContext - 0x...` is present,
   whether `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...`
   is present, and the `BaseAddress/Length/MinimalMemorySizeNeeded`
   hex values if shown.
3. Classify the Stage 0 photo with the line meanings above
   (`:529` ⇒ GCD passed; `Gcd.c(2791)` ⇒ GCD calc hang) and include
   it in the report. If the phone is already off, write
   "Stage 0 skipped — phone already off" and go to Stage 1; do not
   reflash boot10/boot11 just to recreate Stage 0.

## Stage 1 — FD2 bisect image (always first)

FD2 stack is `windows-acpi` → `moorea-fixed-acpi` only: no memmap
patch, 71 descriptors, pristine `DXE Heap 0x97700000+0x4500000`
(`FDMEMMAP-AUDIT.md` FD2 row, `BISECTREADY-AUDIT.md`). One flash
splits the pre-FD3 base stack from the FD3+ memmap window.

1. Verify the bisect sha/size (table above). Stop on mismatch.
   Confirm battery ≥50% and the BOOT-overwrite warning above.
2. Power the phone off: hold **Volume Down + Power (VolDn+Power)
   for 10 seconds** until it turns off / force-reboots
   (`TEST-GUIDE.md` hang recovery uses 10–20 s; 10 s minimum here).
3. Enter Samsung Download Mode:
   - Proven FD10 path: boot into recovery, connect USB, then run
     `adb reboot download` (`FD10-REPORT.md`: phone found in
     recovery via adb, then `adb reboot download`).
   - Buttons fallback (from powered-off): hold Volume Down + Power
     per the `TEST-GUIDE.md` Step 1 note. Continue only on the blue
     Download Mode screen showing model SM-A715F. If you land
     somewhere else (fastboot/black screen/other), stop and report.
4. From the project root, USB connected:

   ```bash
   heimdall detect
   ```

   Continue only on a positive detect — stop if it does not detect
   the phone (GUIDE2 §2 detect-first rule). **Same session, before
   the flash:** capture the read-only PIT dump and record the BOOT
   partition size line from its output for the report
   (`heimdall print-pit > tmp/phase-flash-pit.txt`; same-session
   bonus per `READBACK-AUDIT.md` §4); it changes nothing on the
   phone. Send that file back with the report. Then parse it and
   record the parser output line for the report:
   Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing `--- Entry #` lines before pit-parse. On rc≠0 or empty file: stop, report exact heimdall output, do not flash.

   ```bash
   python3 scripts/pit-parse.py tmp/phase-flash-pit.txt
   ```

   Upstream shape (`PITWEB-AUDIT.md`): multi-entry print-pit, each entry starts `--- Entry #N ---` boundary, `Partition Block Count:` before `Partition Name:`; BOOT one entry among many.
   Parser now entry-aware (fixed per PITWEB). Example only — PITWEB synthetic, not device value: `BOOT raw_token=32768 parsed_int=32768`.
   Local binary confirmed (`HEIMBIN-AUDIT.md`): `/usr/bin/heimdall` v2.2.2 contains `--- Entry #%d ---`, `Partition Block Count: %d` before `Partition Name: %s` (MATCHES-MASTER).
   Record BOOT size with its unit exactly as printed in the raw `tmp/phase-flash-pit.txt` BOOT entry; state the conversion used to bytes (if any) next to `parsed_int` before the ≤ compare. If unit is unclear, eyeball the raw BOOT size line and record both numbers; do not flash on an unstated conversion.

   Record its output line (`BOOT raw_token=... parsed_int=...` on
   success). If it prints `BOOT-SIZE-NOT-FOUND` (exit 2): fallback —
   record the raw `tmp/phase-flash-pit.txt` file and eyeball the BOOT
   size line from it for the report (parser is format-tolerant, real
   print-pit format UNKNOWN — no abort). **Compare:** record the
   chosen img size from the Artifacts table above (Stage 1 bisect:
   1517568 B; pristine 1488896 B, seclog 1542144 B, boot11/memmaprev
   1564672 B) against the BOOT size from the parse (or eyeballed
   fallback): img size must be ≤ BOOT size else STOP — do not flash.
5. Flash the bisect image (exact FD10-REPORT pattern, bisect file):

   Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).
   ```bash
   heimdall flash --BOOT out/Mu-a71-boot-bisect.img
   ```

   Require rc 0 / `BOOT upload successful` (device reboots after,
   per the FD10 flash). On any failure: stop, photograph whatever
   the phone shows, report the exact host output. Do not retry
   blindly.
   After `BOOT upload successful`, run no reboot command: the phone reboots itself. Wait for freeze or UI; if neither appears within <TIMEOUT TBD by protocol owner>, stop, photograph whatever is on screen, report 'no freeze/UI within timeout' + exact flash output. Do not unplug/replug before the photo unless told.
6. Let the phone boot and run to a freeze or UI. Photograph the
   whole screen immediately when it freezes (Photo rule) and
   transcribe all visible lines.
7. Record exactly one Stage 1 outcome class:
   - **(A) Same Length assert text as FD10** — last line is either
     `ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0`
     or `ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded`
     (record which, plus the BaseAddress/Length hex values if
     shown). Cause: **pre-FD3** — fault is in the FD2 base stack
     (`windows-acpi`/`moorea-fixed-acpi`/merged DSDT) or the
     pristine base itself, not the memmap patches.
   - **(B) Passes DxeCore lines** — the photo shows
     `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...`
     transcribed (full GCD passed; `MemoryProfileInit ...` above
     it confirms the assert passed), and boot proceeds past
     DxeCore init. Cause window: **FD3+ fwregions/memmap path**
     (first memmap change is FD3; FD5 in the ranked FD2/FD5/FD8/FD9/
     FD10/FD11 table). `MemoryProfileInit` alone with nothing
     after it is **not** (B) — that is outcome (C), priming window.
   - **(C) Different hang text** — record verbatim: transcribe every
     visible line and name the last line exactly (e.g.
     `Failed to Locate "DXE Heap" Memory Region!`, a
     `Loading driver <GUID>` line, another module's ASSERT, or
     "no text after SEC banner"). Do not force it into (A) or (B);
     Stage 3 maps (C) by its last line.
8. After the photo, power off with VolDn+Power for 10 s. **Stop
   here and report** (photo + transcription + outcome letter +
   exact flash output), except: on outcome (A) continue to
   Stage 1.5 (pristine control) below before reporting. Do not
   continue to Stage 2 unless the outcome is (B) — Stage 2 gate
   unchanged by Stage 1.5.

## Stage 1.5 — pristine control (ONLY if Stage 1 outcome is (A))

Gate: flash the pristine control **only if FD2 class A** (same hang
text as FD10). Purpose here is discrimination only, not a fix
(`PRISTINEBUILD-AUDIT.md`: pristine hakios control FD sha256
`ad1800f0a052f72f994a5410308a1f13b42e3b608007ad4b4750f5b367ad8b5e`,
3145728 B, 71 descriptors, no patches applied; image sha256
`d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7`,
1488896 B). It separates pristine-base/build-environment failure
from FD2-era patch-stack failure. Stage 2 gate unchanged: boot11
still only if FD2 passes (Stage 1 outcome (B)); this branch does
not unlock Stage 2.

1. Verify the pristine sha/size (table above; sha256 prefix
   `d6fb941a`). Stop on mismatch. Confirm battery ≥50% and the
   BOOT-overwrite warning above (Stage 1.5 overwrites BOOT same
   as others; recovery path unchanged).
2. Power off (VolDn+Power, 10 s). Enter Download Mode exactly as
   Stage 1 step 3 (`adb reboot download` from recovery, or the
   buttons fallback onto the blue SM-A715F Download screen).
3. `heimdall detect` — continue only on a positive detect.
4. Flash the pristine control (exact `FLASHREADY-AUDIT.md` pattern,
   from the project root):

   Gate: pristine img 1488896 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).
   ```bash
   heimdall flash --BOOT out/Mu-a71-boot-pristine.img
   ```

   Require rc 0 / `BOOT upload successful`. On failure: stop,
   photograph, report exact output. Do not retry blindly.
5. Boot, photograph the whole screen when it freezes, transcribe
   all visible lines (Photo rule; last lines matter most).
6. Record exactly one pristine outcome class:
   - **(A1) Pristine passes DxeCore lines** — the photo shows
     `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...`
     transcribed (full GCD passed). Cause: **in the FD2-era
     stack** — `windows-acpi` patch / R01 SerialPortLib
     (SecLog override) drop first per `acpi/ROWSTRIAGE-AUDIT.md`
     outcome-A order; pristine base exonerated.
   - **(A2) Pristine same hang text** — last line is either
     candidate ASSERT verbatim (record which, plus the
     BaseAddress/Length hex values if shown). Cause:
     **outside-stack** — pristine hakios itself hangs there;
     the photo text is new prime evidence, and all
     FD10-modelled-dead audits apply to pristine too
     (`acpi/GAP529-AUDIT.md` residuals).
   - Different hang text — record verbatim; map by last line in
     Stage 3 as outcome (C), do not force it into (A1)/(A2).
7. Power off (VolDn+Power, 10 s). Stop and report with the class
   letter (A1/A2). Do not flash boot11 under this branch.

## Stage 2 — boot11 image (ONLY if Stage 1 outcome is (B))

Gate: flash boot11 **only if FD2 passes DxeCore** (Stage 1 class
(B) with the MemoryBaseAddress line). On (A) or (C), stop after
Stage 1 and report — boot11 is expected to show the same assert and
is not a fix (`BOOT11-AUDIT.md` FLASH-GATE; `FDMEMMAP-AUDIT.md`
order row 2). Purpose here is discrimination only: FD11 = FD10
memmap stack + `dwc3-host` pair + merged8 DSDT. The DWC3 DXE
drivers (`XhciDxe`, `XhciPciEmulation`) dispatch after DxeCore init
and merged8 ACPI is read even later (by `AcpiTableDxe`, a DXE
driver), so neither can cause a pre-DxeCore hang — the hang text
location discriminates.

1. Verify the boot11 sha/size (table above). Stop on mismatch.
2. Power off (VolDn+Power, 10 s). Enter Download Mode exactly as
   Stage 1 step 3 (`adb reboot download` from recovery, or the
   buttons fallback onto the blue SM-A715F Download screen).
3. `heimdall detect` — continue only on a positive detect.
4. Flash boot11:

   Gate: boot11 img 1564672 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).
   ```bash
   heimdall flash --BOOT out/Mu-a71-boot11.img
   ```

   Require rc 0 / `BOOT upload successful`. On failure: stop,
   photograph, report exact output.
5. Boot, photograph the whole screen when it freezes, transcribe
   all visible lines (last lines matter most).
6. Record the Stage 2 outcome class:
   - **(D) Same Length assert at the same location as FD10** —
     either candidate text verbatim, with the same preceding
     lines (`BaseAddress …` pair for `Gcd.c(2791)`, or
     MemoryBaseAddress/MemoryProfileInit lines above `:529`).
     Meaning: the FD11 delta (DWC3 pair, merged8) did **not**
     cause the FD10 hang; it is post-DxeCore for ACPI and the DWC3
     DXE drivers dispatch later, so a pre-DxeCore hang here
     exonerates them for this hang. Suspects remain the FD3+
     memmap window (Stage 3).
   - **(D-later) Passes DxeCore, hangs/fails later** — MemoryBaseAddress
     line present, then a later last line (e.g. a
     `Loading driver …` line naming XhciDxe/XhciPciEmulation, or
     post-DxeCore driver text). Only now is a DWC3-dispatch suspect
     live; the last `Loading driver` GUID/name discriminates.
     Record it verbatim.
   - **(D-different) Different pre-DxeCore text / no text** —
     record verbatim and map by last line in Stage 3 as outcome
     (C); do not call it (D).
7. Power off (VolDn+Power, 10 s). Stop and report with the class
   letter. Do not flash anything further under this protocol.

## Stage 3 — decision table (outcome → next investigation lane)

Send the photo + transcription + outcome letter to the main agent;
the next lane is chosen from this table. Audits named are the
evidence owners, not new guesses.

### Stage 3 outcome-B branch — memmaprev (FULLREV, DT-10 last memmap leaf)

Gate: flash memmaprev **only if FD2 outcome-B photo** (Stage 1 class
(B): `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` present).
memmaprev is an asset only, not a fix; flash gated on FD2 outcome-B
photo (`MEMMAPFD-AUDIT.md`; `acpi/HANGSYNTH2-AUDIT.md` DT-10 sequence
`FD2=B → boot11 D` → memmap-revert variants, FULLREV last). Stage 1.5
pristine gate unchanged: outcome-A only, this branch does not unlock
or alter it.

Deviation note (`MEMMAPFD-AUDIT.md`): heap-fix/heap2 literal
application is impossible once R08+R09+R11 are omitted (heap-fix
anchors on R11 output `{"PIL IPA …"}`/`{"DXE Heap Upper", …}`, heap2
on the heap-fix comment/`{"DXE Heap", …}`; both fail rc1 in the
minus-3 dep-probe). Semantic kept instead: untouched pristine
descriptor `{"DXE Heap", 0x97700000, 0x04500000, …Conv…}` satisfies
the SEC `LocateMemoryRegionByName` lookup; heap2 is comment-only
(zero descriptor bytes). This is the HANGSYNTH2 FULLREV spec wording
("pristine heap restore"), not literal R18/R19 patch application.

1. Verify the memmaprev sha/size (table above; sha256 prefix
   `731d8033`). Stop on mismatch. Confirm battery ≥50% and the
   BOOT-overwrite warning above.
2. Power off (VolDn+Power, 10 s). Enter Download Mode exactly as
   Stage 1 step 3 (`adb reboot download` from recovery, or the
   buttons fallback onto the blue SM-A715F Download screen).
3. `heimdall detect` — continue only on a positive detect.
4. Flash memmaprev (from the project root):

   Gate: memmaprev img 1564672 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).
   ```bash
   heimdall flash --BOOT out/Mu-a71-boot-memmaprev.img
   ```

   Require rc 0 / `BOOT upload successful`. On failure: stop,
   photograph, report exact output. Do not retry blindly.
5. Boot, photograph the whole screen when it freezes, transcribe
   all visible lines (Photo rule; last lines matter most).
6. Record exactly one memmaprev outcome class:
   - **(B1) memmaprev passes DxeCore lines** — the photo shows
     `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...`
     transcribed. Meaning: memmap delta R08/R09/R11 joint cause
     confirmed (all three omitted ⇒ pass). Next: single-revert
     splits spec (host lane; DT-10 order `FD12-MM-R09R18` →
     `FD12-MM-R11OFF` → `FD12-MM-R08OFF+R09R18`).
   - **(B2) memmaprev same hang text** — last line is either
     candidate ASSERT verbatim (record which, plus
     BaseAddress/Length hex values if shown). Meaning: cause in
     R12/R14 or later-stack (R08/R09/R11 jointly exonerated).
     Pointer: `acpi/HANGSYNTH2-AUDIT.md` DT-10 tree — backups
     `FD12-MM-R12OFF` / `FD12-MM-R14OFF` next.
   - Different hang text — record verbatim; map by last line in
     the table below as outcome (C), do not force it into (B1)/(B2).
7. Power off (VolDn+Power, 10 s). Stop and report with the class
   letter (B1/B2). Do not flash anything further under this branch.

### Stage 3 outcome-A/(A1) branch — seclog (FD2S-SECL asset)

Gate: flash seclog **only if FD2 class A1** (Stage 1.5 outcome (A1):
pristine passes DxeCore where FD2 hangs) — or an FD10 photo showing
FB-only DEBUG (`SECLOGFD-AUDIT.md` STATE). Branch asset only, not a
fix; kills FB diagnostics. Stage 1.5 pristine gate unchanged:
outcome-A only, this branch runs after (A1), never instead of it.

Photo warning (`SECLOG-AUDIT.md` §4, `SECLOGFD-AUDIT.md` STATE): with
the SecLog restore, DEBUG reroutes FrameBufferSerialPortLib →
SecLogSerialPortLib — screen shows only non-DEBUG ASSERT/console
output, GCD DEBUG lines disappear, and absence of GCD lines on a
photo ≠ GCD not reached. sec_log (`/proc/last_kmsg`) readout is
required instead; an ASSERT text still displays and discriminates.

1. Verify the seclog sha/size (table above; sha256 prefix
   `75bfa64c`). Stop on mismatch. Confirm battery ≥50% and the
   BOOT-overwrite warning above.
2. Power off (VolDn+Power, 10 s). Enter Download Mode exactly as
   Stage 1 step 3 (`adb reboot download` from recovery, or the
   buttons fallback onto the blue SM-A715F Download screen).
3. `heimdall detect` — continue only on a positive detect.
4. Flash seclog (from the project root):

   Gate: seclog img 1542144 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).
   ```bash
   heimdall flash --BOOT out/Mu-a71-boot-seclog.img
   ```

   Require rc 0 / `BOOT upload successful`. On failure: stop,
   photograph, report exact output. Do not retry blindly.
5. Boot, photograph the whole screen when it freezes, transcribe
   all visible lines (Photo rule; last lines matter most). Record
   GCD-line absence as routing evidence only, never as not-reached;
   obtain the sec_log readout (`/proc/last_kmsg`) for the report.
6. Record exactly one seclog outcome class:
   - **(A1a) seclog passes DxeCore** — no candidate ASSERT on
     screen and boot proceeds past DxeCore init (confirm via
     sec_log: `DxeMain: MemoryBaseAddress=…` present). Meaning:
     R01 FB-routing was the hang (FrameBufferSerialPortLib DEBUG
     writer removed by the SecLog restore).
   - **(A1b) seclog same hang text** — either candidate ASSERT
     verbatim on screen (record which, plus sec_log lines).
     Meaning: cause beyond R01. Next per HANGSYNTH3 tree
     (`acpi/HANGSYNTH3-AUDIT.md`, tree unchanged DT-01..DT-14;
     DT-07 `FD2S-SECL` leaf here, residuals ranked (i)–(iv)).
   - Different hang text — record verbatim (+ sec_log); map by
     last line in the table below as outcome (C), do not force
     it into (A1a)/(A1b).
7. Power off (VolDn+Power, 10 s). Stop and report with the class
   letter (A1a/A1b) plus photo transcription and sec_log readout.
   Do not flash anything further under this branch.

| Outcome | What it proves | Next lane (audit file) | Suspect / next step |
|---|---|---|---|
| Stage 0 / (A) with `Gcd.c(2791)` last | GCD calc assert fired; MemoryProtection never registered (`acpi/DXESEQ-AUDIT.md` row 2) | `acpi/GCD-AUDIT.md` + `FDMEMMAP-AUDIT.md` reading | Photo Length vs Minimal hex decides: Length < `0x1D2000` falsifies the GCD model. On FD2 (A) the fault is pre-FD3 base/pristine (`BISECT-AUDIT.md`: stage-0 pristine build unavailable) |
| Stage 0 / (A) with `MemoryProtectionSupport.c(529)` last | GCD passed necessarily; notify fired in CpuDxe dispatch (`acpi/DXESEQ-AUDIT.md` row 9) | `acpi/MEMPROT-AUDIT.md`, `acpi/HOBSRC-AUDIT.md` §4 ranking #1/#2 | Descriptor-only HOB source stands (`acpi/HOBSRC-AUDIT.md` verdict); unaligned-Length source outside the descriptor table is the MEMPROT lane's hunt. Photo file:line settles paraphrase-vs-real |
| (B) FD2 passes (MemoryBaseAddress line) | Fault entered after FD2: FD3+ memmap window (`acpi/ROWSTRIAGE-AUDIT.md` outcome-B order) | `acpi/ROWSTRIAGE-AUDIT.md`, `acpi/R0911TRACE-AUDIT.md`, `FDMEMMAP-AUDIT.md`; then Stage 2 | B order: 1) **R08+R09+R11 joint** residual shrink (R09+R11 rank 1, explicitly with R08 joint — FD10 `DXE Heap 0x9A917000+0x12E9000`), 2) R12 `memmap-reserved2` HOB growth (HIGH, tiny), 3) R14 `mu-sister-sync` LargeAddressLoad (MED), 4) R17+R16 FV-size side effects; exonerated: R10/R19 no-op, R13 AP9, R20 FD11-only, whole ≤FD2 stack. No existing artifact covers FD3–FD8 at the DxeCore stage (boot9 masks it) — next step is a fresh FD5- or FD8-stack boot image build (host lane, not this protocol) |
| (B1) memmaprev passes (MemoryBaseAddress line) | R08+R09+R11 omitted ⇒ passes: memmap delta R08/R09/R11 joint cause confirmed | `MEMMAPFD-AUDIT.md`, `acpi/HANGSYNTH2-AUDIT.md` DT-10 | Next: single-revert splits spec (DT-10 order `FD12-MM-R09R18` → `FD12-MM-R11OFF` → `FD12-MM-R08OFF+R09R18`, host lane); memmaprev was asset only, not a fix |
| (B2) memmaprev same hang text | R08/R09/R11 jointly exonerated; cause in R12/R14 or later-stack | `acpi/HANGSYNTH2-AUDIT.md` DT-10 tree, `MEMMAPFD-AUDIT.md` | Backups `FD12-MM-R12OFF` / `FD12-MM-R14OFF` per DT-10; heap-fix/heap2 literal impossible once R08+R09+R11 omitted, pristine descriptor semantic kept (`MEMMAPFD-AUDIT.md` deviation) |
| (A) any — suspect order | FD2 fails same text: fault is ≤FD2 (`acpi/ROWSTRIAGE-AUDIT.md` outcome-A order); discriminated by Stage 1.5 pristine control `(A1)`/`(A2)` below | `acpi/ROWSTRIAGE-AUDIT.md`, `acpi/R01TRACE-AUDIT.md`, `PRISTINEBUILD-AUDIT.md` | First run Stage 1.5. A order: 1) **R01-first** — R01 SerialPortLib (SecLog override) drop, sole PRE-capable ≤FD2 patch row (mechanism-weak per R01TRACE §4), 2) outside the patch stack (pristine-base/build delta; GAP529 residuals), 3) R05+R07+R06 FV-placement only, 4) R02, R03/R04 timing-exonerated |
| (A1) pristine passes DxeCore lines (MemoryBaseAddress) | Pristine base passes where FD2 hangs: cause in FD2-era stack, `windows-acpi` patch / R01 seclog-drop first per ROWSTRIAGE outcome-A order | `acpi/ROWSTRIAGE-AUDIT.md`, `acpi/R01TRACE-AUDIT.md`, `PRISTINEBUILD-AUDIT.md` | Single out the R01 SerialPortLib (SecLog override) drop first; pristine base/build exonerated |
| (A1a) seclog passes DxeCore (no ASSERT; sec_log MemoryBaseAddress) | R01 FB-routing was the hang: SecLog restore removes the FrameBufferSerialPortLib DEBUG writer | `SECLOGFD-AUDIT.md`, `SECLOG-AUDIT.md`, `acpi/R01TRACE-AUDIT.md` | Branch asset only, not a fix (FB diagnostics killed); GCD lines vanish ≠ not reached — sec_log readout discriminates |
| (A1b) seclog same hang text (candidate ASSERT verbatim) | Cause beyond R01: hang persists with SecLog routing restored | `acpi/HANGSYNTH3-AUDIT.md` tree (DT-07 executed), `SECLOGFD-AUDIT.md` | Next per HANGSYNTH3 tree residuals (i)–(iv) ranked; ASSERT text + sec_log lines are the discriminators |
| (A2) pristine same hang text | **Outside-stack**: pristine hakios itself hangs there; photo text = new prime evidence; all FD10-modelled-dead audits apply to pristine too | `acpi/GAP529-AUDIT.md`, `PRISTINEBUILD-AUDIT.md` | Pristine-base/build-environment lane; GAP529 residuals (EnvDxe binary-only driver, arbitrary corruption, paraphrase-error/non-assert deadloop) are the prime suspects — do not re-rank FD10-modelled-dead mechanisms |
| (C) `Failed to Locate "DXE Heap" Memory Region!` last | SEC lookup failed; DxeCore never reached (`acpi/DXESEQ-AUDIT.md` row 1) | `acpi/HANG-AUDIT.md`, `FD9-REPORT.md` cause | `memmap-fwregions` rename mode (FD9-proven). Unexpected on FD2 — report verbatim, do not reflash |
| (C) `MemoryProfileInit …` last, nothing after | `:2518` passed; hang in silent Handle/Image init or GCD priming (`acpi/DXESEQ-AUDIT.md` row 4) | `acpi/DXESEQ-AUDIT.md` §1c D4/D5, GCD priming lane | Priming (`CoreInitializeGcdServices`, silent DEBUG_GCD dumps suppressed on FD10) |
| (C) `DxeMain: MemoryBaseAddress=…` last, nothing after | Full GCD passed; hang in silent D8–D13 middle (`acpi/DXESEQ-AUDIT.md` row 5) | `acpi/DXESEQ-AUDIT.md` §1c–1d | Config tables/HOB dump/Event/MemProt-register/FwVol/Dispatcher init, before first driver load |
| (C) `Loading driver <GUID>` / `Loading driver at … <name>.efi` last | Hang in `CoreLoadImage` for that GUID / in that driver's entry (`acpi/DXESEQ-AUDIT.md` rows 7–8) | `acpi/DXESEQ-AUDIT.md` §3 FV order (GUID → driver name) | Name the driver from the GUID (`B8D9777E-…` = CpuDxe per audit); that driver's lane owns it |
| (C) Other-module ASSERT / deadloop, no DxeCore text | Ranked misread hypotheses (`acpi/HOBSRC-AUDIT.md` §4: #1 misread assert line, #2 non-assert deadloop, #3 wrong-module attribution) | `acpi/ASSERTSCAN-AUDIT.md` candidate list + `acpi/HOBSRC-AUDIT.md` §4 | Exact module token in the photo discriminates; no descriptor patch is justified by any of the three |
| (C) No text after SEC banner | Window only `Sec.c:62` → `Gcd.c:2512`, all silent (`acpi/DXESEQ-AUDIT.md` §4 end) | `acpi/SECPHIT-AUDIT.md` | SEC MMU/FV-decompress/DxeCore-load window; photo alone cannot narrow it |
| (D) boot11 repeats FD10 assert, same location | DWC3 pair + merged8 exonerated for the pre-DxeCore hang (both post-DxeCore) | `BOOT11-AUDIT.md`, `FDMEMMAP-AUDIT.md`, `acpi/ROWSTRIAGE-AUDIT.md` | Back to FD3+ suspects in outcome-B order (row (B): R08+R09+R11 joint first); boot11 was never a fix |
| (D-later) boot11 passes DxeCore, hangs at/after DWC3 dispatch | DWC3 DXE dispatch is now a live suspect; merged8 ACPI still later | `FD11IASL-AUDIT.md` (DWC3 pair in FV), `acpi/DXESEQ-AUDIT.md` §3 | Last `Loading driver` line names the dispatch stage; DWC3/FV lane owns it |
| (D-different) | Treat as (C) by last line | Rows (C) above | Record verbatim; do not relabel as (D) |

## After the protocol — recovery and report

1. Final state: BOOT contains the last flashed custom image
   (bisect, pristine control, or boot11). Android will not boot normally until stock
   BOOT is restored from the exact AP file named in Safety
   (`TEST-GUIDE.md` GUIDE2 §3 download spec). Recovery remains
   reachable and Download Mode remains the entry point; nothing in
   this protocol touches recovery.
2. Power off with VolDn+Power for 10 s when done photographing.
   Do not lock the bootloader. Do not flash boot9.
3. Report back, per stage reached:
   - outcome class letter ((A) / (A1) / (A1a) / (A1b) / (A2) / (B) /
     (B1) / (B2) / (C) / (D) / (D-later) / (D-different)), Stage 0
     result or "skipped — already off" (seclog branch: add sec_log
     readout; GCD absence = routing, ≠ not reached);
   - the full-screen photo(s) plus a transcription of **all**
     visible lines, hex values verbatim, last line first;
   - exact host outputs: `sha256sum` lines, `heimdall detect`
     output, flash command output/rc;
   - how Download Mode was entered (adb from recovery vs buttons),
     battery %, exact model string from the Download screen.

Sources consolidated: `FDMEMMAP-AUDIT.md` (order, FD2-first,
boot11-only-if-FD2-passes, ranked suspects), `MEMMAPFD-AUDIT.md`
(memmaprev sha/size, 82 descriptors, R08+R09+R11 omitted steps
206–208, heap-fix deviation), `SECLOGFD-AUDIT.md` (seclog sha/size,
FD step 1b, glyph inner 0 vs canon 43, photo warning),
`acpi/HANGSYNTH2-AUDIT.md` DT-10 (FULLREV leaf, R12/R14 backups),
`acpi/HANGSYNTH3-AUDIT.md` tree (DT-07 seclog leaf, residuals),
`PRISTINEBUILD-AUDIT.md`
(pristine control FD/image sha+size, Stage 1.5 gate),
`acpi/ROWSTRIAGE-AUDIT.md` outcome-A order (R01 > outside-stack),
`acpi/GAP529-AUDIT.md` (residuals for (A2)), `BISECTREADY-AUDIT.md`
(bisect sha/size, FLASH-READY), `BOOT11-AUDIT.md` (boot11 sha/size,
not a fix), `acpi/DXESEQ-AUDIT.md` (MemoryProfileInit assert-passed,
DxeMain MemoryBaseAddress full-GCD-passed, `:529` ⇒ GCD passed,
photo-match rows), `acpi/ASSERTSCAN-AUDIT.md` (two candidate screen
texts), `acpi/HOBSRC-AUDIT.md` (descriptor-only verdict, §4
ranking), `TEST-GUIDE.md` GUIDE2 (photo rule, detect-first flash,
PIT capture, AP filename), `FD10-REPORT.md`
Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash.
(`adb reboot download` → `heimdall flash --BOOT ...` pattern,
`BOOT upload successful`).
