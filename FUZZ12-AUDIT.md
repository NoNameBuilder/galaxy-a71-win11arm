# FUZZ12-AUDIT — fuzz of scripts/validate-photo-intake.py (pre-fix)

Scope: PYTHON-ONLY, LIGHT, `nice -n 10`, no QEMU/builds/devices.
Real `PHOTO-INTAKE.md` read-only (hash proof below); all mutations on
scratch copies in `tmp/phase-fuzzfix12/` (removed+verified absent, see
FUZZFIX12-AUDIT). Logs `logs/phase-fuzzfix12-*.log`.

Start shas (pre-fix, `logs/phase-fuzzfix12-sha-start.log`):

- `scripts/validate-photo-intake.py` =
  `3d3de8fdd373430ec37f9c71cb7db9239e5f86286bc5b8fc3a81f92b6a5fa055`
- `PHOTO-INTAKE.md` =
  `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`

## Method

Deterministic RNG seed `20261224`. 177 cases total (170 generated + 7
synthetic-complete controls at positions 25/50/75/100/125/150/175, each
must rc0): value 70, structural 31, tick 12, encoding 14, size 10,
probe 6, path 27, control 7. Per case: timeout 2s, child
`RLIMIT_AS` 768MiB, subprocess cwd repo root. Oracle (contract only):
rc ∈ {0,1,2}, no `Traceback`, ≤2s, controls rc0, real-file sha
unchanged. Run wall pre-fix 18.8s (`logs/phase-fuzzfix12-fuzz-before.log`).
Semantics probes are recorded, NOT oracle violations (see below).

Corpus: real intake text (read-only) + PHOTOVAL1 synthetic-complete
recipe (`____`→`SAMPLE-VALUE`, choices→`yes`, §3 A ticked, appended
`DXE Heap`/`Photo file ref` lines). Value mutations replace one field
value with a pool spanning empty/whitespace-only, placeholder variants
(case combos, `T.B.D.`, `—`, `–`, `-`, `____`, `pending`, `xxx`, `N/A`
variants), and gaming values (`TBD` inside a sentence). Structural:
duplicate labels, label case/renaming, CRLF/CR/LF mixes, no final
newline, BOM, unicode/emoji, deletions, reversed/duplicated files.
Size: empty→10MB, crafted single-line repeats. Path: dirs, symlinks
(real/complete/dir/dangling/loop), FIFO, `/dev/null`, `/dev/zero`,
relative/`./`/`../` forms, space/newline filenames, surrogate-bytes
argv, ASCII-locale stdout, usage arities.

## Violations found (6, contract breaches only)

All 6 minimized repros are deterministic constructions from the fuzz
driver (regenerate by writing the bytes shown, then
`python3 scripts/validate-photo-intake.py <file>`):

- V1 (case 139, timeout >2s, also >3s in probe): file =
  `("A2 pristine same-hang: yes — junk " * 50000) + "\n"`
  (1,800,001 bytes, one 1,700,000-char line, no marker). Pair-field
  regex `([^\n—]+?) —.*?candidate ASSERT verbatim:` backtracks per
  dash/label occurrence — quadratic hang. Fixed by line cap (FUZZFIX12).
- V2 (case 140, timeout >2s): file =
  `("R08-split next-step blah " * 50000) + "\n"` (1,250,001 bytes, one
  line, no `record:`). `.*?record:` retries per prefix occurrence —
  quadratic hang. Same fix.
- V3 (case 158, Traceback): `PATH=/dev/zero` — unbounded `read_text`
  → `MemoryError` traceback under the 768MiB child rlimit (unbounded
  hang/OOM without). No regularity/size bound pre-fix.
- V4 (case 174, timeout >2s): `PATH=<fifo with no writer>` — blocks in
  `open()` inside `read_text` forever.
- V5 (case 176, Traceback, rc1): argv bytes `b"bad-\xff\xfe-name.md"`
  (nonexistent) — `print(f"...{path}")` raises
  `UnicodeEncodeError: surrogates not allowed` (line 125 pre-fix).
- V6 (case 177, Traceback, rc1): `LC_ALL=C PYTHONCOERCECLOCALE=0
  PYTHONUTF8=0 python3 scripts/validate-photo-intake.py` (real file) —
  printing `MISSING: img size ≤ BOOT size checked` raises
  `UnicodeEncodeError: 'ascii' codec can't encode '\u2264'` after 6
  MISSING lines (line 137 pre-fix).

Non-violations near the edge (pre-fix, contract held): benign 10MB
Date/time value rc0 in 1.00s; 10MB single line rc1 0.51s; 5MB pair
group1 rc0 0.32s; many-lines quad variant (630 × 3000-char lines)
rc1 in 1.62s.

## Semantics actually implemented (probes, unchanged by fix)

Placeholder rule (`is_filled`, PHOTOVAL1 spec): missing iff value empty
after strip, contains 3+ underscores, contains word `yes/no`, every
whitespace token (punctuation-stripped, lowercased) is in
{TBD, TODO, T.B.D., —, -, ____, pending, xxx}, or the whole lowercased
value is in that set. Actuals observed:

- `N/A` → filled (rc0; probe case 143). `n/a`/`NA`/`n.a.` likewise not
  placeholders. Gaming hole documented, NOT changed (spec'd set).
- `TBD tomorrow maybe` → filled (rc0; 144). `pending review by noon`
  → filled (rc0; 145). Single-token/all-token rule only.
- En-dash `–` alone → filled (rc0; 146); only em-dash `—` is a
  placeholder. `T.B.D.` alone → missing (rc1, `MISSING: Date/time`; 148).
- Bare `no` for MemoryBaseAddress → filled (rc0; 147).
- Duplicate labels: first occurrence wins. Blank-first duplicate →
  rc1 naming only that field (73; ASSERT variant 76 rc1); filled-first
  with blank appended → rc0 (74).
- Labels are case-sensitive except photo-file-ref: lowercase
  `date/time:`/`DATE/TIME:`/renamed/trailing-space → field missing
  (77/78/79/101 rc1); lowercase `dxe heap…` and colon-less `DXE Heap`
  → field 27 missing (80/81 rc1); lowercase `photo file ref:` → filled
  rc0 (82, `(?i)` pattern). Leading spaces before a label, tab after
  colon → filled (83/84 rc0). Value on next line after `Label:` →
  filled (85 rc0, `\s*` crosses the newline).
- Newlines/BOM: complete file with CRLF (89), CR-only (91), mixed
  (90/105), doubled lines (94), no final newline (92), extra final
  newlines (93), UTF-8 BOM (95), BOM+CRLF (96), duplicated whole file
  (98), reversed lines (99) → all rc0.
- §3 ticks: regex `^- \[[xX]\]` anywhere in file, ≥1 counts (PHOTOVAL1
  derivation: "≥1 `[x]` box (tick-one)"). 0 ticks → rc1 tick-field only
  (106). 2 ticks → rc0 (107), 4 ticks → rc0 (108), `[X]` → rc0 (109),
  tick outside §3 only → rc0 (110), tick in a §4 line only → rc0 (116),
  `- [x](A)` no space after bracket → rc0 (114). Leading-space tick,
  `* [x]`, `-[x]`, `[x]` mid-value → tick field missing rc1
  (111/112/113/115). Two ticks rc0 does NOT contradict the PHOTOVAL1
  spec quote above (≥1); it contradicts only the form's "tick one"
  prose — ambiguity noted, semantics left as spec'd (no fix).
- Encoding: invalid UTF-8 in a value, latin-1 `0xe9`, UTF-16LE/BE,
  UTF-32, all-bytes 0–255 file, truncated/overlong UTF-8, random
  bytes, `0xff`×100000 → rc2 `INTAKE-ERROR` (118–123, 128–133) — i.e.
  pre-fix decode was strict with explicit rc2, no traceback. Nulls-only
  file → rc1 (124, valid UTF-8, all missing). Control chars/emoji/
  CJK values in a complete file → rc0 (126/127/134).
- Paths: symlink→real → rc1 28×`MISSING:` identical to real file (160,
  quoted token `INTAKE-INCOMPLETE` rc1 `MISSING: Date/time` for the
  blank template); symlink→complete rc0 (161); directory/symlink-loop/
  to-dir/dangling/long-component/trailing-slash-on-file(→rc0, OS
  resolves) /empty/`-`/`.`/`..`/`/`/usage-arities all rc∈{2} except
  noted, no traceback (149–173). Relative, `./`, `../`, space-name,
  newline-name paths to a complete copy → rc0 (165–169).

Real-file verdict throughout (blank template): rc1 `INTAKE-INCOMPLETE`,
28 `MISSING:` lines — correct expected state, not a failure.

## Fixes / rerun

Contract fixes (minimal guards) + same-seed rerun (0 violations) +
PHOTOVAL1 a–e baselines are in `FUZZFIX12-AUDIT.md`. Semantics above
were intentionally not changed.

Real-file sha proof: before =
`3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`,
after all 177 pre-fix cases identical (`unchanged=True` in fuzz log).
