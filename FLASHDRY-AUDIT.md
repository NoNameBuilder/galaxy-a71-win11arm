# FLASHDRY-AUDIT — FD2 flash-session command sequence completeness (static synthesis)

Lane FLASHDRY. Static text synthesis only: no emulation/QEMU, no builds,
no heimdall/adb execution by this lane. No source docs edited.

Sources read in full at audit time: `TEST-GUIDE.md` (pit step GUIDE20:
parser cmd + ≤BOOT gate lines, flash pattern), `PHONE-READY.md` (49 lines,
all steps), `BISECT-PROTOCOL.md` Stages 0–3 (commands verbatim),
`PITPARSE5-AUDIT.md` (junk rc2 contract).

Sibling snapshot (state snapshot only, not re-audited here):
`SAFETY1-AUDIT.md` present — census total 173 lines (TEST-GUIDE.md: 74,
PHONE-READY.md: 11, BISECT-PROTOCOL.md: 73, STOCK-READY.md: 5,
PHOTO-INTAKE.md: 10), verdicts SAFE-CONSISTENT: 155 / AMBIGUOUS: 18 /
CONTRADICTION: 0 (`SAFETY1-AUDIT.md:9-10`). Its ambiguities A-1..A-3
(TEST-GUIDE flashes before the PIT block) and A-8 (PHONE-READY gate after
the flash bullet) are cited below as snapshot placement facts only.

PITPARSE5 junk rc2 contract (parser unchanged): absent/unreadable →
`BOOT-SIZE-NOT-FOUND`, exit 2; exit 0 only when found
(`PITPARSE5-AUDIT.md:13-14`); real junk, empty, truncated, and
next-entry-leak fixtures all → rc2, no `parsed_int`, no leaked size
(`PITPARSE5-AUDIT.md:27-30`); consequence per Stage-1 gate: fall back to
eyeballing the raw file, no abort (`PITPARSE5-AUDIT.md:17-18,32-35`).

Steps found: 11

## Flash-session sequence table (FD2 bisect, required coverage)

Required coverage order: detect → print-pit (same session) → pit-parse →
BOOT-size ≤ gate → flash --BOOT bisect img → boot → photo intake.
Steps 1–3 are the documented prerequisites to that sequence.

| Step | Exact command / stop text (verbatim, file:line) | Source doc | Expected rc / output token | On-fail action (verbatim, or UNSPECIFIED) |
|---|---|---|---|---|
| 1. Stage 0 photo-or-skipped (before any power cycle) | "If the phone still shows the old FD10 assert screen, photograph it now, before rebooting. Do not power-cycle yet." (`PHONE-READY.md:9-10`); "If off already, write \"Stage 0 skipped — phone already off\", go step 1." (`PHONE-READY.md:15`); "write \"Stage 0 skipped — phone already off\" and go to Stage 1; do not reflash boot10/boot11 just to recreate Stage 0" (`BISECT-PROTOCOL.md:157-159`) | PHONE-READY.md; BISECT-PROTOCOL.md; TEST-GUIDE.md:432-438 | Photo of whole screen, or exact skipped string `Stage 0 skipped — phone already off` | "do not reflash boot10/boot11 just to recreate Stage 0" (`BISECT-PROTOCOL.md:158-159`); "Do not press Power, Volume, or any button." (`PHONE-READY.md:13`) |
| 2. SHA verify bisect img before flash | "## Artifacts (verify before any flash — stop on mismatch)" (`BISECT-PROTOCOL.md:13`); "`sha256sum out/Mu-a71-boot-bisect.img out/Mu-a71-boot-pristine.img out/Mu-a71-boot-seclog.img out/Mu-a71-boot11.img out/Mu-a71-boot-memmaprev.img`" (`BISECT-PROTOCOL.md:31`); "Verify the bisect sha/size (table above). Stop on mismatch." (`BISECT-PROTOCOL.md:168`); TEST-GUIDE list "`sha256sum out/Mu-a71-boot-bisect.img out/Mu-a71-boot-pristine.img out/Mu-a71-boot12.img`" (`TEST-GUIDE.md:444`) | BISECT-PROTOCOL.md; TEST-GUIDE.md:440-444. **Absent in PHONE-READY.md** (no `sha256sum` token in 49 lines) → USER-GAP U1 | Bisect sha256 `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82`, 1517568 B (`BISECT-PROTOCOL.md:17`; `TEST-GUIDE.md:621`) | "If anything differs, stop and report — do not flash." (`BISECT-PROTOCOL.md:52-53`); "(stop on mismatch)" (`TEST-GUIDE.md:441`) |
| 3. Power off, Download Mode, USB | "Power off phone fully. Hold Volume Down + Power until off." (`PHONE-READY.md:19`); "Download mode, from off. Hold Volume Down + Power until the warning screen — the blue Download Mode screen showing model SM-A715F. If another screen shows, stop and tell the agent." (`PHONE-READY.md:22-24`); "Continue only on the blue Download Mode screen showing model SM-A715F. If you land somewhere else (fastboot/black screen/other), stop and report." (`BISECT-PROTOCOL.md:178-180`) | PHONE-READY.md; BISECT-PROTOCOL.md:170-180; TEST-GUIDE.md:457 | Blue Download Mode screen showing `SM-A715F` | "stop and tell the agent" (`PHONE-READY.md:24`); "stop and report" (`BISECT-PROTOCOL.md:180`) |
| 4. Detect | "`heimdall detect`" (`PHONE-READY.md:28`; `TEST-GUIDE.md:445,503`; `BISECT-PROTOCOL.md:184`); "Continue only on a positive `heimdall detect` (stop if it does not detect the phone)." (`TEST-GUIDE.md:448-449`); "Continue only on a positive detect — stop if it does not detect the phone" (`BISECT-PROTOCOL.md:187-188`) | PHONE-READY.md; TEST-GUIDE.md; BISECT-PROTOCOL.md | Positive detect (exact stdout token string: UNSPECIFIED in all three docs; docs say only "positive detect") | "No positive `heimdall detect`: stop. Do not retry blindly." (`PHONE-READY.md:40`); "stop if it does not detect the phone" (`TEST-GUIDE.md:448-449`) |
| 5. print-pit (same session, before flash) | "Same session, before the flash: capture the read-only PIT dump" (`BISECT-PROTOCOL.md:188-189`); "(`heimdall print-pit > tmp/phase-flash-pit.txt`; same-session bonus per `READBACK-AUDIT.md` §4); it changes nothing on the phone. Send that file back with the report." (`BISECT-PROTOCOL.md:191-194`); "`heimdall print-pit > tmp/phase-flash-pit.txt`" (`TEST-GUIDE.md:504`; `PHONE-READY.md:29`); "Send that file back. It is read-only: it changes nothing on the phone." (`TEST-GUIDE.md:511`) | BISECT-PROTOCOL.md; TEST-GUIDE.md:502-511; PHONE-READY.md:29 | File `tmp/phase-flash-pit.txt` captured. rc / non-empty check for print-pit itself: **UNSPECIFIED in all flow docs** → GAP G2 | UNSPECIFIED for print-pit failure itself (downstream pit-parse rc2 fallback is BISECT step 6 only) |
| 6. pit-parse | "`python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`" (`BISECT-PROTOCOL.md:197`; `TEST-GUIDE.md:505`; `PHONE-READY.md:30`); "Parser is entry-aware: multi-entry output, BOOT one entry among many." (`TEST-GUIDE.md:508`); "Record its output line (`BOOT raw_token=... parsed_int=...` on success)." (`BISECT-PROTOCOL.md:204-205`) | BISECT-PROTOCOL.md; TEST-GUIDE.md; PHONE-READY.md (command only; success token + rc2 fallback absent → USER-GAP U2/U3) | Success: `BOOT raw_token=32768 parsed_int=32768` (example only, `BISECT-PROTOCOL.md:201`), rc 0. Junk/absent: `BOOT-SIZE-NOT-FOUND` exit 2 (`BISECT-PROTOCOL.md:205`; `PITPARSE5-AUDIT.md:13-14`) | "If it prints `BOOT-SIZE-NOT-FOUND` (exit 2): fallback — record the raw `tmp/phase-flash-pit.txt` file and eyeball the BOOT size line from it for the report (parser is format-tolerant, real print-pit format UNKNOWN — no abort)." (`BISECT-PROTOCOL.md:205-208`). TEST-GUIDE/PHONE-READY on-fail: UNSPECIFIED |
| 7. BOOT-size ≤ gate compare | "img size must be ≤ BOOT size else STOP — do not flash." (`BISECT-PROTOCOL.md:212`); "Gate: image size must be ≤ BOOT size else STOP — do not flash." (`TEST-GUIDE.md:509`); "img size must be ≤ BOOT size else STOP — do not flash." (`PHONE-READY.md:37`); bisect size "Stage 1 bisect: 1517568 B" (`BISECT-PROTOCOL.md:209-210`) | BISECT-PROTOCOL.md:208-212; TEST-GUIDE.md:509,639; PHONE-READY.md:37 (placed at step 5, after flash bullet `PHONE-READY.md:31` → USER-GAP U8) | `1517568` ≤ BOOT size from parse (or eyeballed fallback) | "else STOP — do not flash" (all three, verbatim above) |
| 8. Flash --BOOT bisect img | "`heimdall flash --BOOT out/Mu-a71-boot-bisect.img`" (`BISECT-PROTOCOL.md:216`; `TEST-GUIDE.md:462`; `PHONE-READY.md:31`); "Require rc 0 / `BOOT upload successful` (device reboots after, per the FD10 flash)." (`BISECT-PROTOCOL.md:219-220`) | BISECT-PROTOCOL.md; TEST-GUIDE.md (§1 block: command only, no rc require adjacent); PHONE-READY.md | rc 0 and token `BOOT upload successful` (`BISECT-PROTOCOL.md:219`; `PHONE-READY.md:38`) | "On any failure: stop, photograph whatever the phone shows, report the exact host output. Do not retry blindly." (`BISECT-PROTOCOL.md:220-222`); "Any heimdall error / non-zero / no `BOOT upload successful`: stop, photograph error text, send photo + exact error text." (`PHONE-READY.md:38-39`) |
| 9. Boot (device reboots, run to freeze/UI) | "device reboots after" (`BISECT-PROTOCOL.md:219-220`); "Let the phone boot and run to a freeze or UI." (`BISECT-PROTOCOL.md:223`); "Phone boots itself after flash." (`PHONE-READY.md:32`) | BISECT-PROTOCOL.md; PHONE-READY.md; TEST-GUIDE.md:487 (photo on freeze) | Freeze or UI screen. Explicit boot command token and wait timeout: **absent from all flow docs** (0 hits for `heimdall reboot` in TEST-GUIDE/PHONE-READY/BISECT-PROTOCOL) → GAP G1 | UNSPECIFIED (no quoted wait-timeout / no-boot-stop wording in any flow doc) |
| 10. Photo whole screen (+ transcribe/classify where stated) | "Photograph the whole screen, top to bottom, in focus, as soon as it freezes" (`BISECT-PROTOCOL.md:97-98`); "transcribe all visible lines" (`BISECT-PROTOCOL.md:99`); "photograph and classify the outcome (A)/(B)/(C) per `BISECT-PROTOCOL.md` Stage 1" (`TEST-GUIDE.md:458-459`); "photograph the FULL screen, top to bottom, all lines, no crop. Send the photo to the agent." (`PHONE-READY.md:33-34`) | BISECT-PROTOCOL.md (photo+transcribe+classify); TEST-GUIDE.md (photo+classify pointer); PHONE-READY.md (photo only; transcribe/classify absent → USER-GAP U5) | Whole screen top-to-bottom, no crop; bottom lines matter most (`BISECT-PROTOCOL.md:98`) | "A cropped bottom edge can fake a missing ASSERT line; if the bottom line is cut off, note that in the report." (`BISECT-PROTOCOL.md:100-102`); "Do not power off yet unless told." (`PHONE-READY.md:34`) |
| 11. Photo intake fill + send; stop/report | "Fill PHOTO-INTAKE.md (one form per flash + boot) and send it with the photo." (`TEST-GUIDE.md:430`; `PHONE-READY.md:35`); form: "Fill one form per flash + boot. Send the photo and this form." (`PHOTO-INTAKE.md:3`); "BOOT size from pit-parse: ____ (or NOT-FOUND: `BOOT-SIZE-NOT-FOUND`)" (`PHOTO-INTAKE.md:10`); "img size ≤ BOOT size checked: yes/no/not-checked — if no, STOP, do not flash" (`PHOTO-INTAKE.md:12`) | TEST-GUIDE.md; PHONE-READY.md. BISECT-PROTOCOL.md has report list instead (`BISECT-PROTOCOL.md:501-511`); no `Fill PHOTO-INTAKE` token there (variance note, not USER-GAP: present in PHONE-READY) | One filled form + photo sent per flash+boot; fields include img/sha-prefix, BOOT size or `BOOT-SIZE-NOT-FOUND`, heimdall rc (`PHOTO-INTAKE.md:9-12`) | Form-missing retry/stop: UNSPECIFIED. After photo: "power off with VolDn+Power for 10 s. Stop here and report" (`BISECT-PROTOCOL.md:248-250`); "hold Volume Down + Power ~10 s ... until power-off, then tell agent" (`PHONE-READY.md:41-42`) |

Order notes (snapshot, not new gaps): TEST-GUIDE presents the PIT block
(`TEST-GUIDE.md:492-511`) after the §1 flash commands
(`TEST-GUIDE.md:462,470,478`), while BISECT-PROTOCOL places
print-pit/parse/compare before its flash (`BISECT-PROTOCOL.md:188-216`)
and PHONE-READY lists detect→print-pit→parse→flash consecutively
(`PHONE-READY.md:28-31`). SAFETY1 A-1..A-3/A-8 record the same placement
facts (`SAFETY1-AUDIT.md:266,394`).

## GAP rows — step missing from ALL flow docs (proposed wording only, no doc edits)

| GAP | Missing step | Evidence of absence | Proposed spec wording (not applied) |
|---|---|---|---|
| G1 | Explicit boot command + boot-wait timeout after flash | Boot is descriptive only ("device reboots after" `BISECT-PROTOCOL.md:219-220`; "Phone boots itself after flash" `PHONE-READY.md:32`); `heimdall reboot`: 0 hits in TEST-GUIDE.md, PHONE-READY.md, BISECT-PROTOCOL.md; no wait duration quoted anywhere | "After `BOOT upload successful`, run no reboot command: the phone reboots itself. Wait for freeze or UI; if neither appears within <TIMEOUT TBD by protocol owner>, stop, photograph whatever is on screen, report 'no freeze/UI within timeout' + exact flash output. Do not unplug/replug before the photo unless told." |
| G2 | print-pit own rc/non-empty stop check before parse | No flow doc states a print-pit rc, file-non-empty, or `--- Entry #` presence check (TEST-GUIDE.md:504, PHONE-READY.md:29, BISECT-PROTOCOL.md:191 give the command only); BISECT shape note (`BISECT-PROTOCOL.md:200-202`) describes upstream format but is not a stop step | "Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing `--- Entry #` lines before pit-parse. On rc≠0 or empty file: stop, report exact heimdall output, do not flash." |
| G3 | Unit gloss for BOOT size in the ≤ compare | Flow docs compare img bytes (1517568 B, `BISECT-PROTOCOL.md:210`) against "the BOOT size from the parse" (`BISECT-PROTOCOL.md:211-212`) with no unit/conversion gloss for `parsed_int` (success token example `BISECT-PROTOCOL.md:201`); TEST-GUIDE gate (`TEST-GUIDE.md:509`) and PHONE-READY gate (`PHONE-READY.md:37`) likewise unstated | "Record BOOT size with its unit exactly as printed in the raw `tmp/phase-flash-pit.txt` BOOT entry; state the conversion used to bytes (if any) next to `parsed_int` before the ≤ compare. If unit is unclear, eyeball the raw BOOT size line and record both numbers; do not flash on an unstated conversion." |

## USER-GAP rows — present in a source doc, absent in PHONE-READY.md (user-facing flow)

| USER-GAP | Step present elsewhere | PHONE-READY.md state | Proposed PHONE-READY wording (not applied) |
|---|---|---|---|
| U1 | SHA verify bisect before flash: "`sha256sum out/Mu-a71-boot-bisect.img ...`" (`BISECT-PROTOCOL.md:31`), "Stop on mismatch" (`BISECT-PROTOCOL.md:168`), TEST-GUIDE (`TEST-GUIDE.md:441,444`) | Absent: no `sha256sum` token in PHONE-READY.md (49 lines); agent list starts at detect (`PHONE-READY.md:28`) | Agent step before detect: "`sha256sum out/Mu-a71-boot-bisect.img` — must match `c4ff708b…5c82` (1517568 B) else STOP, do not flash." |
| U2 | pit-parse rc2 fallback: "If it prints `BOOT-SIZE-NOT-FOUND` (exit 2): fallback — record the raw … and eyeball the BOOT size line … (no abort)" (`BISECT-PROTOCOL.md:205-208`); contract `PITPARSE5-AUDIT.md:13-18` | Absent: no `BOOT-SIZE-NOT-FOUND`, exit-2, or eyeball token in PHONE-READY.md; STOP rules cover gate/error/detect only (`PHONE-READY.md:37-40`) | "pit-parse `BOOT-SIZE-NOT-FOUND` (exit 2) is not a flash stop by itself: agent records raw pit file, eyeballs BOOT size line, then applies the ≤ gate." |
| U3 | Parser success token record: "Record its output line (`BOOT raw_token=... parsed_int=...` on success)" (`BISECT-PROTOCOL.md:204-205`) | Absent: PHONE-READY.md:30 gives the command with no expected output token | "Agent records pit-parse line `BOOT raw_token=… parsed_int=…` (or `BOOT-SIZE-NOT-FOUND`) and sends it with the pit file." |
| U4 | Same-session qualifier: "Same session, before the flash" (`BISECT-PROTOCOL.md:188`); "Same-session print-pit at flash time decides." (`TEST-GUIDE.md:637`) | Absent as wording: PHONE-READY.md:28-31 lists the four commands consecutively with no "same session" text | Add to step 3: "same session, before the flash — do not reuse an old pit file from an earlier session." |
| U5 | Transcribe + classify: "transcribe all visible lines" (`BISECT-PROTOCOL.md:99`), outcome classes (`BISECT-PROTOCOL.md:226-247`), "classify the outcome (A)/(B)/(C)" (`TEST-GUIDE.md:458-459`) | Absent: PHONE-READY.md:32-35 says photograph + fill form only; no transcribe/classify/outcome token | "Agent transcribes all visible lines (hex verbatim, last line first) and records outcome class (A)/(B)/(C) on the form." |
| U6 | Download via recovery: "`adb reboot download` (`FD10-REPORT.md`: phone found in recovery via adb, then `adb reboot download`)" (`BISECT-PROTOCOL.md:174-176`) | Absent: PHONE-READY.md:19-24 gives buttons path only (stop-and-tell mitigation at :24) | "Alt entry (agent): from recovery `adb reboot download`, then continue only on the blue SM-A715F Download screen." |
| U7 | Tool sanity check: "Check `adb --version` and `heimdall version` answer first." (`BISECT-PROTOCOL.md:60`) | Absent: no `heimdall version` / `adb --version` token in PHONE-READY.md | Agent pre-step: "`adb --version` and `heimdall version` must answer before detect; on failure stop and report." |
| U8 | Gate placement before flash bullet: BISECT compare precedes flash (`BISECT-PROTOCOL.md:208-216`); SAFETY1 A-8 snapshot (`SAFETY1-AUDIT.md:394`) | Present but misplaced: gate at `PHONE-READY.md:37` (step 5) after flash bullet (`PHONE-READY.md:31`) and boot step heading (`PHONE-READY.md:32`) | Duplicate/move into step 3 immediately before the flash bullet: "agent checks pit-parse BOOT size: bisect img ≤ BOOT size else STOP — do not flash (see step 5)." |

## Direct answers

- SHA verify for bisect img before flash — present anywhere? **Yes.**
  BISECT-PROTOCOL.md:31 command (includes bisect img first), :168
  "Verify the bisect sha/size (table above). Stop on mismatch.", table
  value :17; TEST-GUIDE.md:441,444. Absent in PHONE-READY.md → U1.
- rc2 token contract: `BOOT-SIZE-NOT-FOUND` exit 2
  (`BISECT-PROTOCOL.md:205`; `PITPARSE5-AUDIT.md:13-14,27-30`), fallback
  eyeball/no-abort in BISECT only → U2.
- Steps found: 11 (above). GAP rows: 3 (G1–G3). USER-GAP rows: 8 (U1–U8).
