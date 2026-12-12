# FUZZFIX36-AUDIT — fixes + rerun for FUZZ36 violations

Companion to `FUZZ36-AUDIT.md` (seed `20261248`, 236 cases, 54 false-rc0
violations pre-fix in 5 groups V1–V5). Same caps: PYTHON-ONLY, LIGHT,
`nice -n 10`, real `PHOTO-INTAKE.md` read-only, scratch only
`tmp/phase-fuzzfix36/`.

Shas:

- validator start =
  `32baaef4d5d02cbb5aadf65780f9d51f404b6241d9ca471456f506c9f150fe0f`,
  end (fixed) =
  `5ed9f29eb5c14461825aceb9b23ef876bd80cbfa8bf95ecdf3b3398f4d9305bb`
  (`logs/phase-fuzzfix36-sha-start.log` / `-sha-end.log`)
- real `PHOTO-INTAKE.md` start=end=
  `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`
  (driver `unchanged=True` both runs)

## Fixes (scripts/validate-photo-intake.py, minimal)

- Docstring L17–23: filled = label at template position + same-line
  value; outcome class = exactly one §3 A/B/C/D tick.
- Lines 38–40 (V2): `PLACEHOLDERS` += `t.b.d`, `--`, `–`, `xx`,
  `xxxx`, `x`, `n/a`, `na`, `n.a.`, `n.a`, `unknown`, `not-checked`,
  `unchecked`, `y/n`. Spec quote (FUZZ36-AUDIT): form demands content
  ("Fill one form", `____` slots, verbatim hex); `none` stays valid
  (ASSERT), bare `no` stays valid (§2 modes unchanged).
- Lines 42–48 + 52–79 (V1+V5): labels anchored at template positions
  — line-start (`_LS`, optional `-` bullet, leading blanks/BOM ok)
  for primary labels; template separators (`/ `, `; `, `— `) for
  second slots sharing a line (sha256 prefix, BOOT upload successful,
  blank lines before last line, bottom line cut off). All value
  captures `:\s*` → `:[ \t]*` (same line, so EOL blanks capture
  nothing/next-line text never leaks). Img-flashed terminator is now
  the mandatory same-line `/ sha256 prefix:` (dropped `|\n|$` alt
  that let an empty name swallow the rest of the line). Standalone
  criticals (c)/(e) stay searched anywhere per PHOTOVAL1 derivation,
  same-line value only. Legacy variants preserved: leading-space
  label rc0, tab after colon rc0.
- Lines 92–104 (V1/V2): `is_filled` += no-alphanumeric → not filled
  (`...`, `?`, `--`, `_`, `()`…); unresolved-choice regex
  `\byes/no\b` → `\byes(?:\s*/\s*|\s+or\s+)no\b` (spaced `yes / no`,
  `yes or no`).
- Lines 107–116 (V3): `ticked_ok()` — first §3 section only (heading
  `## 3.` / `**§3**` / `§3.`, to first §4 heading or EOF); filled iff
  exactly 1 line matches `^- \[[xX]\]\s*\([A-D]\)`. 0/2/4 ticks,
  outside-§3 ticks, non-A–D ticks all rc1.
- Lines 185–190 (V4): first form block wins — text truncated at the
  second `## 1.` heading before field checks. Blank-label and
  deleted-line incomplete first copies now rc1 named; complete-first
  and whole-duplicate stay rc0.
- Unchanged: FUZZFIX12 guards (stat regular-file, 2MiB/1024 caps rc2,
  `backslashreplace` stdout, strict UTF-8 rc2), all field reported
  names, coverage report, assert/noyes verbatim semantics, pair
  both-slots rule, case-sensitive labels (photo-ref excepted).

## Rerun (same seed 20261248)

`logs/phase-fuzzfix36-fuzz-after.log`: 236 cases, **0 violations**,
wall 11.8s, control rc0, real sha unchanged. Probe actuals unchanged
(sentence placeholders rc0, `none`-as-Date rc0, mid-line second tick
rc0, NUL-in-value rc0, BOM-mid-label rc0, leading-space/`-[x]` tick
rc1).

28-deletion matrix post-fix — every field, both methods, rc1 named:

| # | Field | blank | eol |
|---|---|---|---|
| 1 | Date/time | 1 | 1 |
| 2 | Img flashed (name) | 1 | 1 |
| 3 | sha256 prefix | 1 | 1 |
| 4 | BOOT size from pit-parse | 1 | 1 |
| 5 | heimdall rc | 1 | 1 |
| 6 | BOOT upload successful | 1 | 1 |
| 7 | img size ≤ BOOT size checked | 1 | 1 |
| 8 | Exact first line | 1 | 1 |
| 9 | Exact last line | 1 | 1 |
| 10 | Any line with ASSERT | 1 | 1 |
| 11 | MemoryBaseAddress= line | 1 | 1 |
| 12 | Exception at line | 1 | 1 |
| 13 | Screen blank or frozen | 1 | 1 |
| 14 | blank lines before last line | 1 | 1 |
| 15 | Outcome class ticked (§3 A/B/C/D) | 1 | 1 |
| 16 | Photo taken whole top to bottom | 1 | 1 |
| 17 | bottom line cut off | 1 | 1 |
| 18 | Transcribed all visible lines | 1 | 1 |
| 19 | A2 pristine same-hang | 1 | 1 |
| 20 | A1a seclog pass | 1 | 1 |
| 21 | A1b seclog same-hang | 1 | 1 |
| 22 | B1 memmaprev pass | 1 | 1 |
| 23 | B2 memmaprev same-hang | 1 | 1 |
| 24 | R08-split next-step record | 1 | 1 |
| 25 | R11-split next-step record | 1 | 1 |
| 26 | R09-split next-step record | 1 | 1 |
| 27 | DXE Heap line seen? [critical (c), no file label] | 1 | 1 |
| 28 | Photo file ref [critical (e), no file label] | 1 | 1 |

## Baselines (verbatim)

- Real `PHOTO-INTAKE.md` post-fix: rc1 `INTAKE-INCOMPLETE`, 28/28
  `MISSING:` (`logs/phase-fuzzfix36-real-after.log`) — identical to
  pre-fix/start state; `MISSING: Date/time` first line quoted in
  FUZZ36-AUDIT.
- PHOTOVAL1 harness post-fix (`logs/phase-fuzzfix36-baseline-photoval1.log`):
  RESULT PASS rc0 — (a) real rc1 28, (b) template-recipe complete rc0,
  (c) blank-ASSERT rc1×1, (d) nonexistent rc2, (e) TBD rc1 named.
- FUZZFIX12 harness post-fix (`logs/phase-fuzzfix36-baseline-fuzzfix12harness.log`):
  RESULT PASS rc0 — binary junk rc∈{1,2}, TBD rc1, complete rc0,
  audit tokens. Template-position anchoring keeps both recipes green.

## Harness

`scripts/test-fuzzfix36.py`: live spots — template-recipe complete
rc0 `INTAKE-COMPLETE`; single-field EOL deletion rc1 named
`MISSING: Date/time`; real intake rc1 + 28 MISSING + `INTAKE-INCOMPLETE`;
no Traceback; FUZZ36/FUZZFIX36 audit-token checks (seed `20261248`,
`INTAKE-COMPLETE`, `MISSING: Date/time`, `INTAKE-ERROR`). `--seed`
flips `INTAKE-INCOMPLETE` in a tmp copy of FUZZ36-AUDIT.md → seeded
check FAIL rc1, tmp left in place, production audits untouched.
Normal mode creates then removes `tmp/phase-fuzzfix36/` in `finally`,
verifies absent, prints `RESULT PASS`. Logs:
`logs/phase-fuzzfix36-harness-seed.log`,
`logs/phase-fuzzfix36-harness-postclean.log`.
