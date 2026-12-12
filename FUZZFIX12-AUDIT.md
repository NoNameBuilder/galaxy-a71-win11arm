# FUZZFIX12-AUDIT — fixes + rerun for FUZZ12 violations

Companion to `FUZZ12-AUDIT.md` (seed `20261224`, 177 cases, 6 contract
violations pre-fix: V1/V2 regex-quadratic hangs, V3 `/dev/zero`
MemoryError traceback, V4 FIFO open hang, V5 surrogate-argv
UnicodeEncodeError traceback, V6 ASCII-locale UnicodeEncodeError
traceback). Same scope caps: PYTHON-ONLY, LIGHT, `nice -n 10`, real
`PHOTO-INTAKE.md` read-only, scratch only `tmp/phase-fuzzfix12/`.

Shas:

- validator start =
  `3d3de8fdd373430ec37f9c71cb7db9239e5f86286bc5b8fc3a81f92b6a5fa055`,
  end (fixed) =
  `32baaef4d5d02cbb5aadf65780f9d51f404b6241d9ca471456f506c9f150fe0f`
  (`logs/phase-fuzzfix12-sha-start.log` / `-sha-end.log`)
- real `PHOTO-INTAKE.md` start=end=
  `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`
  (fuzz driver hashes before/after all cases: `unchanged=True` both
  pre- and post-fix runs)

## Fixes (scripts/validate-photo-intake.py, minimal guards only)

- Lines 27–34: `from stat import S_ISREG` + caps with ponytail comment:
  `MAX_FILE_BYTES = 2*1024*1024`, `MAX_LINE_CHARS = 1024` (real intake
  ~4KiB, longest template line 259 chars). Docstring rc2 line updated
  to "missing/unreadable/oversize".
- Lines 121–124 (`main` entry): `sys.stdout.reconfigure(
  errors="backslashreplace")` in try/except — V5 (surrogate bytes in
  printed path) and V6 (≤/§ under ASCII stdout) now print escaped
  (`bad-\udcff\udcfe-name.md`, `\u2264`) instead of raising
  UnicodeEncodeError traceback. Normal UTF-8 output byte-identical.
- Lines 132–145: `path.stat()` before any open (FileNotFound→rc2 same
  message, other OSError→rc2 `INTAKE-ERROR: cannot read …`); non-regular
  → rc2 `INTAKE-ERROR: not a regular file:` (fixes V4 FIFO hang and V3
  `/dev/zero`; also directory/`/dev/null`/symlink-to-dir, previously
  rc2-via-IsADirectory or rc1 for `/dev/null`); `st_size > MAX` → rc2
  `INTAKE-ERROR: file too large:` (10MB cases: rc2 in ~0.04s).
- Lines 154–157: after decode, longest line > 1024 chars → rc2
  `INTAKE-ERROR: line too long:` (fixes V1/V2 quadratic regex hangs,
  which live in single >1MB lines under the file cap; rejected files
  get no field semantics at all — no silent truncation).
- Decode kept strict UTF-8 with existing explicit rc2 on
  UnicodeDecodeError (FUZZ12 case 118–123 etc. already contract-clean);
  no `errors=replace` switch needed.
- NOT changed (semantics debates, per lane instruction): placeholder
  set/rule (`N/A` filled, `TBD`-in-sentence filled, en-dash filled —
  see FUZZ12-AUDIT probe list), ≥1-tick rule (2 ticks rc0 matches
  PHOTOVAL1 "≥1 `[x]` box (tick-one)" derivation; "tick one" prose
  ambiguity noted there, not a contract breach), first-occurrence
  duplicate-label wins, case-sensitive labels (photo-ref excepted).

## Rerun (same seed 20261224)

`logs/phase-fuzzfix12-fuzz-after.log`: 177 cases, **0 violations**,
wall 8.6s, controls rc0, real sha unchanged. Post-fix spots
(`-probe-after-fixspots.log`): quad-pair rc2 0.05s "line too long
(1700000 chars > 1024)", quad-r08 rc2 0.04s, benign-10MB rc2 0.04s
"file too large (10003477 bytes > 2097152)", surrogate rc2 no
traceback, ASCII-locale rc1 complete 28-line output no traceback,
FIFO rc2 0.06s "not a regular file", `/dev/zero` rc2 0.06s,
`/dev/null` rc2.

rc before→after diffs are exactly the guard-affected cases
(`logs/phase-fuzzfix12-rcdiff.log`): 124 (10k-null single line→line
cap rc2), 136–142 (10MB/5MB size caps + quad line caps), 157
(`/dev/null` non-regular rc2), 158 (`/dev/zero` rc2), 174 (FIFO rc2),
176 (surrogate rc1-traceback→rc2). Case 177 (ASCII locale) stays rc1,
now with full 28 MISSING lines. All other 165 cases: identical rc
pre/post — semantics preserved on every accepted file.

## Baselines PHOTOVAL1 a–e (verbatim)

`scripts/test-photoval1.py` pre-fix (`logs/phase-fuzzfix12-baseline.log`,
rc0) and post-fix (`logs/phase-fuzzfix12-baseline-after.log`, rc0):
(a) real rc1 `INTAKE-INCOMPLETE` 28 MISSING, (b) synthetic complete
rc0 `INTAKE-COMPLETE`, (c) blank-ASSERT rc1×1 naming ASSERT,
(d) nonexistent rc2 `INTAKE-ERROR`, (e) TBD values rc1 naming
Date/time+ASSERT; audit-token checks PASS; `RESULT PASS` both runs.

## Harness

`scripts/test-fuzzfix12.py`: live spots — binary junk rc∈{1,2} no
Traceback, TBD-only rc1, synthetic complete rc0 — plus FUZZ12/FUZZFIX12
audit-token checks (INTAKE-INCOMPLETE / rc1 / `MISSING: Date/time` /
seed 20261224 / INTAKE-ERROR). `--seed` flips `INTAKE-INCOMPLETE` in a
tmp copy of FUZZ12-AUDIT.md → seeded check FAIL rc1, tmp left,
production untouched; after `rm -rf tmp/phase-fuzzfix12`, normal run
PASSes and self-cleans (tmp absent verified in-harness).
Logs: `logs/phase-fuzzfix12-harness-seed.log`,
`logs/phase-fuzzfix12-harness-postclean.log`.
