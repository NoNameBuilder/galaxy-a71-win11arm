# FUZZ36-AUDIT — deep fuzz of scripts/validate-photo-intake.py (pre-fix)

Scope: PYTHON-ONLY, LIGHT, `nice -n 10`, fuzz wall ≤45s, per-case 2s.
No emulation/QEMU, no builds/devices. Real `PHOTO-INTAKE.md` READ-ONLY
(hash before/after below); all synthetic intakes in scratch
`tmp/phase-fuzzfix36/` (removed+verified absent, see FUZZFIX36-AUDIT).
Logs `logs/phase-fuzzfix36-*.log`. Companion fixes in
`FUZZFIX36-AUDIT.md`.

Start shas (`logs/phase-fuzzfix36-sha-start.log`):

- validator start =
  `32baaef4d5d02cbb5aadf65780f9d51f404b6241d9ca471456f506c9f150fe0f`
  (FUZZFIX12 end state)
- real `PHOTO-INTAKE.md` start=end=
  `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`
  (driver hashes before/after all cases: `unchanged=True` pre and post)

## Spec truth (28 fields)

Source PHOTO-INTAKE.md structure (current headers/labels):
§1 flash record L7–12 = Date/time, Img flashed (name), sha256 prefix,
BOOT size from pit-parse, heimdall rc, BOOT upload successful,
img size ≤ BOOT size checked (×7); §2 screen transcription L14–20 =
Exact first line, Exact last line, Any line with ASSERT,
MemoryBaseAddress= line, Exception at line, Screen blank or frozen,
blank lines before last line (×7); §3 L23–28 = "Outcome class — tick
one" A/B/C/D boxes (×1 group); footer L36–37 = Photo taken whole top
to bottom, bottom line cut off, Transcribed all visible lines (×3);
§5 L41–48 = A2, A1a, A1b, B1, B2, R08-split, R11-split, R09-split
next-step records (×8). That is 26 label fields PLUS 2 outcome-critical
fields with no label in the file (validator docstring L8–15, PHOTOVAL1
derivation): (c) `DXE Heap` line seen, (e) photo file ref. Total 28,
reported names verbatim in the deletion table below.

Content-required spec quotes: L3 "Fill one form per flash + boot";
L5 "Copy hex values verbatim"; template slots are `____` blanks and
unresolved `yes/no` choices (L8–20, L36–37, L41–48); §3 heading L23
"Outcome class — tick one". PHOTOVAL1 placeholder derivation: empty,
`____`/3+ underscores, unresolved `yes/no`, and single-value all-token
placeholders {TBD, TODO, T.B.D., —, -, ____, pending, xxx} count as
not filled; bare `none` is a valid ASSERT answer, bare `no` valid for
MemoryBaseAddress=/Exception-at. FUZZ36 verdict: a value consisting
solely of a non-content token (incl. N/A family, t.b.d. w/o final dot,
`--`, en-dash, punctuation-only, `_`/`__`, `xx`/`xxxx`/`x`, `unknown`,
`not-checked`, `y/n`, spaced `yes / no`) is an incomplete intake —
the form demands content in that slot. Embedded-in-sentence
placeholders are probes (see below), per the all-token rule.

## Method

Deterministic RNG seed `20261248`. 236 cases: control-complete 1,
28-field deletion matrix 56 (each field blanked `____` and emptied
EOL, one at a time), line deletions 4, whitespace-only 5, pair
group-2 blanks 5, placeholder pool 33 (Date/time, expect rc1 named) +
4 on other fields, sentence/`none` probes 4, §3 tick cases 12,
duplicates 5, heading/label-format 11, label-in-value substring 2,
hostile text 17, CLI/path 15, `LC_ALL=C` subset 2, random mutations
60. Per case timeout 2s. Complete-synthetic control built line-by-line
mirroring PHOTO-INTAKE.md label positions with unique per-field
values (DXE Heap + Photo file ref lines appended after §5, as in the
PHOTOVAL1 recipe); control verdict rc0 `INTAKE-COMPLETE` (case 1).
Real-file baseline live: rc1 `INTAKE-INCOMPLETE`, 28/28 `MISSING:`
lines, first line `MISSING: Date/time`, coverage (c) label-absent —
expected pre-photo state, unchanged.

Oracle (contract quoted from FUZZ12/FUZZFIX12): rc ∈ {0 complete,
1 missing-list, 2 refuse}, ≤2s, NO Traceback (incl. ASCII-locale
subset), NO false rc0 on any single-field deletion, real intake
verdict unchanged rc1. Caps from FUZZFIX12 stand: regular-file stat,
2MiB size cap rc2, 1024-char line cap rc2.

Pre-fix run (`logs/phase-fuzzfix36-fuzz-before.log`): 236 cases,
**54 violations**, wall 8.0s, real sha unchanged. Zero timeouts, zero
Tracebacks, zero rc∉{0,1,2} — every violation is a false rc0
(`INTAKE-COMPLETE`) on an incomplete intake.

## Violations (54, grouped; fixes in FUZZFIX36-AUDIT.md)

- V1 EOL-BLANK-CROSSLINES (19 cases: del-eol ×12, ws ×5, case 129,
  case 140). Minimized repro: complete synthetic with Date/time value
  deleted (`- Date/time: \n- Img flashed ...`) → pre-fix rc0. Cause:
  label patterns used `:\s*([^\n]+)`; `\s*` crosses the newline, so an
  emptied slot captures the NEXT line's text and counts filled. EOL
  rc0 fields (pre-fix): Date/time (3), Img flashed (5), sha256 prefix
  (7), Exact first line (17), Exact last line (19), blank lines before
  last line (29), bottom line cut off (35), Transcribed (37),
  R08/R11/R09 record (49/51/53), DXE Heap (55). Whitespace-only EOL
  values rc0 identically (62–66). Value-on-next-line rc0 (140, the
  same mechanism as a deliberate case). The other 16 EOL fields rc1'd
  pre-fix only by regex luck (space captured as the value).
- V2 PLACEHOLDER-PASS (27 cases: Date/time pool cases 72–77, 81, 82,
  84, 85, 88–93, 97–104; other-field cases 109–111). Minimized repro:
  complete synthetic with Date/time = `N/A` → pre-fix rc0. Accepted
  as filled pre-fix: `N/A`/`n/a`/`NA`/`na`/`n.a.`/`n.a` (72–77),
  `T.B.D`/`t.b.d` w/o trailing dot (81–82; the dotted form rc1'd only
  via the whole-value check), `--` (84), en-dash `–` (85), `__`/`_`
  (88–89), `...`/`..`/`?`/`???` punctuation-only (90–93; token strip
  empties them, whole-value check misses), `xx`/`xxxx` (97–98), `x`
  (104), `unknown` (99), `not-checked` (100; template's own unresolved
  choice for the img-size slot), `y/n` (101), `yes / no` (102),
  `yes or no` (103; the `yes/no` regex required no spaces). Also
  `N/A` for Exact last line (109), R08 record (110), `--` for sha256
  prefix (111) all rc0 pre-fix.
- V3 TICK-NOT-ONE (5 cases: 114, 115, 117, 118, 119). Minimized
  repro: complete synthetic with §3 boxes A and B both `- [x]` →
  pre-fix rc0. Cause: tick rule was ≥1 `^- \[[xX]\]` anywhere in the
  file. Also rc0 pre-fix: 4 ticks (115), tick only outside §3 — stray
  `- [x]` line before §1 (117) and fake `- [x] (A)` box in §4 (118) —
  and ticked non-box `- [x] (Z)` in §3 (119). Contradicts §3 heading
  "Outcome class — tick one" + A/B/C/D box list (L23–28). 0 ticks rc1
  correctly pre-fix (case 113/61).
- V4 DUP-ANYWINS (1 case: 127). Minimized repro: incomplete first
  copy (Date/time line deleted) + complete second copy appended →
  pre-fix rc0. Per-field first-occurrence search rescues a deleted
  (label-absent) first copy from the duplicate. Blank-label first
  copies correctly rc1 (125; first-wins), complete-first rc0 (126),
  whole-file duplicate rc0 (128).
- V5 SUBSTR-LABEL (2 cases: 141, 142). Minimized repro: Date/time line
  deleted, trailing line `note Date/time: 2026-12-12 10:00` appended
  → pre-fix rc0 (unanchored `re.search` finds the label inside other
  text). Same when the string appears as the Exact-first-line value
  (142).

28-deletion matrix, pre-fix (blank = value→`____`, eol = value→empty;
each must rc1 naming the field — post-fix column in FUZZFIX36-AUDIT):

| # | Field | blank | eol |
|---|---|---|---|
| 1–28 | all 28 fields (Date/time … Photo file ref, order as FUZZFIX36 table) | rc1 ×28 named | rc0 ×12 (V1 list above), rc1 ×16 |

## Probes (actuals recorded, NOT violations)

- Sentence-embedded placeholders filled pre+post: `TBD tomorrow
  maybe`, `pending review by noon`, `N/A for now` rc0 (105–107);
  bare `none` as Date/time rc0 (108 — `none` is a valid ASSERT answer
  per PHOTOVAL1 and the checker is field-agnostic for it).
- Tick forms: `- [x](A)` no space rc0; `[X]` rc0; second tick
  mid-line after box A text rc0 (116, box lines are line-anchored);
  leading-space tick and `-[x]` rc1 (122–123).
- Duplicates: blank-first rc1 first-wins (125), complete-first rc0
  (126), whole-duplicate rc0 (128).
- Headings/labels: trailing-space headings rc0 (130), bold `**§1**`
  rc0 (131), bold `**§3**` rc0 (132), §3 heading case variant rc0
  (133) — headings are not required fields. `DATE/TIME:`/`date/time:`
  rc1 named (134–135, labels case-sensitive), bolded label
  `**Date/time**:` rc1 (136), space before colon rc1 (137);
  leading-space label rc0 (138), tab after colon rc0 (139).
- Pair fields: each group-2 blank rc1 named (67–71).
- Hostile: 3MiB rc2 (143), 1025-char line rc2 (144), exactly-1024
  comment line rc0 (145), short NUL file rc1 (146), NUL inside a value
  rc0 (147, valid UTF-8 text), CRLF complete rc0 (148), CR-only
  complete rc0 (149 — `read_text` universal-newline translation),
  BOM at start rc0 (150), BOM mid-label-line rc0 (151), no trailing
  newline rc0 (152), latin-1/invalid/truncated/surrogate-pass bytes
  rc2 (153–156), empty/newline-only rc1 (157–158), emoji value rc0.
- CLI: no-arg default = real rc1 28-missing; dir rc2; FIFO rc2 ≤2s
  (stat refuses before open); symlink→real rc1 (stat follows symlink,
  target regular — follow is the actual, rc identical to real file);
  symlink→complete rc0; symlink→dir/dangling/loop rc2; `/dev/null`,
  `/dev/zero` rc2 (non-regular); extra arg rc2; nonexistent rc2;
  `-` rc2; space-in-name rc0; relative path rc0. `LC_ALL=C` subset:
  complete rc0, incomplete rc1 named, no Traceback (175–176).
- Random mutations (60): all rc∈{0,1,2}, no Traceback, ≤2s.

## Baselines (verbatim tokens)

Real `PHOTO-INTAKE.md`: rc1 `INTAKE-INCOMPLETE`, 28 `MISSING:` lines
starting `MISSING: Date/time`, ending `MISSING: Photo file ref
[critical (e), no file label]` (`logs/phase-fuzzfix36-real-after.log`
post-fix, identical pre-fix). Complete-synthetic control: rc0
`INTAKE-COMPLETE`, no MISSING (case 1, both runs).
