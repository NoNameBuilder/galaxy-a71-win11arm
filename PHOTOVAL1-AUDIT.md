# PHOTOVAL1-AUDIT — scripts/validate-photo-intake.py

Scope: host-only completeness check for `PHOTO-INTAKE.md`. LIGHT only:
stdlib Python, no QEMU/builds/device ops. Real `PHOTO-INTAKE.md` never
modified (read-only); synthetic copies only in `tmp/phase-photoval1/`
(harness-created, removed+verified absent). Logs
`logs/phase-photoval1-*.log`.

CLI: `validate-photo-intake.py [PATH]`. Default PATH resolution: repo
root relative to script parent — `Path(__file__).resolve().parent.parent
/ "PHOTO-INTAKE.md"` (script lives in `scripts/`, root is its parent).

rc contract: rc0 `INTAKE-COMPLETE` (all required filled); rc1
`INTAKE-INCOMPLETE` + one `MISSING: <field>` line each, no traceback;
rc2 `INTAKE-ERROR` (missing file / unreadable / bad usage), no traceback.

## Sources read

- `PHOTO-INTAKE.md` (48 lines, current): §1 flash record, §2 screen
  transcription, §3 tick-one classes A–D, §4 next-step instructions,
  footer photo/transcribed lines, §5 stage-3 sub-branches. Current
  filled state: 0 of 28 required slots filled (all template blanks).
- `BISECT-PROTOCOL.md` Photo rule + Stages 0–3: whole screen top to
  bottom, last lines matter, transcribe all visible lines hex verbatim;
  discriminators `MemoryBaseAddress=`, candidate ASSERT file:line
  (`MemoryProtectionSupport.c(529)` / `Gcd.c(2791)`), `DXE Heap` fail line.
- `OUTCOME-AUDIT.md` R01–R27: every row keys off §1 img flashed, §2
  first/last/ASSERT/`MemoryBaseAddress=`/`Exception at`/frozen, footer
  bottom-cut-off/transcribed-all. Heap-line and assert file:line are
  row discriminators (R03/R07/R14/R23).
- `TEST-GUIDE.md` GUIDE2 §1 ("Fill PHOTO-INTAKE.md … and send it with
  the photo") + GUIDECUR1 DEVICE SESSION step 7 (photograph ALL text
  whole screen last-lines-first before any power cycle, transcribe
  every visible line verbatim). The validator enforces that duty's form.

## Field derivation (28 required)

Derivation, honest: 26 fields come from `PHOTO-INTAKE.md`'s own labels
below. Outcome-critical five map as: (a) image flashed → field 2;
(b) exact text/assert verbatim → fields 9+10; (c) `DXE Heap` line seen?
→ NO label exists in the file (string `DXE Heap` occurs 0 times), so it
is required as a standalone critical check (field 27), searched anywhere
in the file; (d) `MemoryBaseAddress=` line → field 11; (e) photo taken
Y/N → field 16 (file label), but the file-ref half has NO label, so it
is required as standalone critical check (field 28). GCD
`BaseAddress/Length/MinimalMemorySizeNeeded` first line likewise has no
dedicated label; it is covered only if transcribed inside fields 8–10
(noted gap, not a separate required field).

| # | Required field (reported name) | Source |
|---|---|---|
| 1 | Date/time | §1 label |
| 2 | Img flashed (name) | §1 label — critical (a) |
| 3 | sha256 prefix | §1 label (same line, 2nd slot) |
| 4 | BOOT size from pit-parse | §1 label |
| 5 | heimdall rc | §1 label |
| 6 | BOOT upload successful | §1 label (same line, 2nd slot) |
| 7 | img size ≤ BOOT size checked | §1 label |
| 8 | Exact first line | §2 label |
| 9 | Exact last line | §2 label — critical (b) |
| 10 | Any line with ASSERT | §2 label — critical (b); bare `none` counts filled |
| 11 | MemoryBaseAddress= line | §2 label — critical (d); bare `no` counts filled |
| 12 | Exception at line | §2 label; bare `no` counts filled |
| 13 | Screen blank or frozen | §2 label (choice) |
| 14 | blank lines before last line | §2 label (choice, 2nd slot same line) |
| 15 | Outcome class ticked (§3 A/B/C/D) | §3 group: ≥1 `[x]` box (tick-one) |
| 16 | Photo taken whole top to bottom | footer label — critical (e) Y/N half |
| 17 | bottom line cut off | footer label (choice, 2nd slot same line) |
| 18 | Transcribed all visible lines | footer label (choice) |
| 19 | A2 pristine same-hang | §5: choice + ASSERT-verbatim slots both filled |
| 20 | A1a seclog pass | §5: choice + sec_log-present slots both filled |
| 21 | A1b seclog same-hang | §5: choice + verbatim+sec_log slot both filled |
| 22 | B1 memmaprev pass | §5: choice + present slot both filled |
| 23 | B2 memmaprev same-hang | §5: choice + verbatim slot both filled |
| 24 | R08-split next-step record | §5 `record:` slot |
| 25 | R11-split next-step record | §5 `record:` slot |
| 26 | R09-split next-step record | §5 `record:` slot |
| 27 | DXE Heap line seen? [critical (c), no file label] | standalone critical check |
| 28 | Photo file ref [critical (e), no file label] | standalone critical check |

Not required (instruction text, no slot): §4 next-step lines, §2
"1-line `Exception at` only…" note, §3 instruction prose.

## Placeholder set (counts as not filled)

Empty/whitespace; any value containing a `____` (3+ underscore) blank;
unresolved `yes/no` (incl. `yes/no/not-checked`) choice; single-value
all-token placeholders (case-insensitive, punctuation-stripped):
`TBD`, `TODO`, `T.B.D.`, `—`, `-`, `____`, `pending`, `xxx`.
`none` is NOT a placeholder (valid ASSERT answer); bare `no` is NOT a
placeholder for fields 11–12.

Known strictness: §5 sub-branch fields 19–26 are always required even
when the ticked class doesn't reach that branch (conservative for a
one-form-per-flash intake; loosen if the form later marks them
conditional). Fields 11–12's template wording (`no / yes verbatim: ____`)
forces a verbatim-slot fill even for a bare `no` answer unless the
`no / yes verbatim:` prefix is replaced by plain `no` — validator
accepts the plain-`no` form.

## Real-file verdict (current, pre-photo)

Live run, default path: **rc1 INTAKE-INCOMPLETE**, 28/28 missing — the
expected correct result for the blank template, not a tool failure.
Quoted live output (`MISSING:` lines):

```
MISSING: Date/time
MISSING: Img flashed (name)
MISSING: sha256 prefix
MISSING: BOOT size from pit-parse
MISSING: heimdall rc
MISSING: BOOT upload successful
MISSING: img size ≤ BOOT size checked
MISSING: Exact first line
MISSING: Exact last line
MISSING: Any line with ASSERT
MISSING: MemoryBaseAddress= line
MISSING: Exception at line
MISSING: Screen blank or frozen
MISSING: blank lines before last line
MISSING: Outcome class ticked (§3 A/B/C/D)
MISSING: Photo taken whole top to bottom
MISSING: bottom line cut off
MISSING: Transcribed all visible lines
MISSING: A2 pristine same-hang
MISSING: A1a seclog pass
MISSING: A1b seclog same-hang
MISSING: B1 memmaprev pass
MISSING: B2 memmaprev same-hang
MISSING: R08-split next-step record
MISSING: R11-split next-step record
MISSING: R09-split next-step record
MISSING: DXE Heap line seen? [critical (c), no file label]
MISSING: Photo file ref [critical (e), no file label]
```

Coverage line live: `(a)=label-present; (b)=label-present;
(c)=label-absent; (d)=label-present; (e)=label-present` (e) Y/N label
present, file-ref label absent — fields 16/28 split that honestly.

## Tests a–e (actual, via scripts/test-photoval1.py live runs)

- (a) real `PHOTO-INTAKE.md`: rc1, `INTAKE-INCOMPLETE`, 28 MISSING, no traceback. PASS (expected incomplete).
- (b) synthetic complete copy (all `____`→`SAMPLE-VALUE`, choices→`yes`,
  §3 A ticked, plus the 2 critical-extra lines `- DXE Heap line seen: no`
  / `- Photo file ref: IMG_0001.jpg` that the template lacks): rc0,
  `INTAKE-COMPLETE`, no MISSING.
- (c) complete copy with ASSERT slot re-blanked (`verbatim: ____`):
  rc1, exactly 1 MISSING naming `Any line with ASSERT`.
- (d) nonexistent path: rc2, `INTAKE-ERROR`, no traceback.
- (e) complete copy with `SAMPLE-VALUE`→`TBD`: rc1, TBD counts missing
  (checked: `Date/time`, `Any line with ASSERT` named MISSING).

## Harness / seed / cleanup

- `scripts/test-photoval1.py` (stdlib only): live runs (a)–(e) against
  the real validator + audit-token match (`INTAKE-INCOMPLETE` + `rc1` +
  `MISSING: Date/time` quoted in this audit vs live real-file verdict).
  Normal mode creates `tmp/phase-photoval1/`, removes it in `finally`,
  verifies absent, prints `RESULT PASS`.
- Seed `--seed`: copies this audit to `tmp/phase-photoval1/`, flips
  every `INTAKE-INCOMPLETE` token in the tmp copy; seeded audit check
  must FAIL rc1, tmp left in place, production audit untouched.
  Post-cleanup (rm tmp dir) normal run PASSes again.
- Logs: `logs/phase-photoval1-*.log`. Deliverables only: this audit,
  `scripts/validate-photo-intake.py`, `scripts/test-photoval1.py`,
  `logs/phase-photoval1-*.log`. Real `PHOTO-INTAKE.md` untouched.
