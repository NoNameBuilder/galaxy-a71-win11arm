# FUZZFIX18-AUDIT — strictness fixes + rerun for scripts/pit-parse.py

Lane FUZZFIX18, fix phase (same lane as `FUZZ18-AUDIT.md` — read that
first for contract, oracle, and the 69 pre-fix violations). Python-only,
`nice -n 10`, per-case 2s, no emulation/QEMU/builds/devices/heimdall.
Scratch only `tmp/phase-fuzzfix18/`, removed + verified absent at end.

## Shas (start/end)

```text
start d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572
end   b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930
```

Start sha = byte-identical to FUZZ1 parser sha. End sha computed live
this lane after fixes (`sha256sum scripts/pit-parse.py`); harness
`scripts/test-fuzzfix18.py` re-asserts live sha == end token above.

## Fixes (minimal, in `scripts/pit-parse.py`; final line numbers)

1. **Strict token edges — kills RC1 FALSE-GO (48 cases).** New
   `_bad_edge(text, m)` (lines 58-70): a numeric token touching
   `-`/`+`/`.` (adjacent, no space) or a non-ASCII alnum
   (`.isalnum()` on the neighbour char; ASCII alnum neighbours are
   impossible — TOKEN_RE is maximal) is skipped. Applied in
   `first_large_int` (line 78) and both `labelled_int` loops
   (lines 94, 106). So `-16384`, `+16384`, `16384.0`, `16384-5`,
   `.16384`, `16384５`, `é16384` → rc2; spaced values unaffected.
2. **Digit-length cap pre-int() — kills RC2 (16 cases).** `MAX_DIGITS=20`
   (line 36, ponytail comment); `token_value` (lines 46-55) now:
   ASCII-digit fast-path reject, strict `^([0-9][0-9,]*)([A-Za-z]*)$`
   (was `\d`, which is Unicode-aware), comma-strip, `len>20 → None`,
   then `int(digits)` (≤20 ASCII digits can never raise/max-limit).
   21+-digit and 100-leading-zero runs → rc2; 20-digit u64-max still GO;
   5000-digit/1 MB tokens rc2 fast (unchanged verdict, now by cap).
3. **Size/Count unchecked int() — kills RC3 Traceback (2 cases).**
   Branch (lines 89-98) now collects `(raw, token_value)` pairs with
   edge checks and returns `vals[1]` — the old
   `int(ints[1].replace(",", ""))` on raw `16384B` is gone.
   `512 / 16384B` → rc0 `raw_token=16384B parsed_int=16384`;
   `512 / 16384MB` likewise; swapped `16384 / 512` → rc0 512 (2nd-int rule).
4. **Bounded scan — kills RC4 TIMEOUT (3 cases).**
   `backward_labelled(lines, idx, limit=16)` (lines 130-132) mirrors
   `forward_size(limit=16)` — was unbounded-to-file-start O(n²).
   `find_boot` scans `text.splitlines()[:MAX_LINES]` with
   `MAX_LINES=100000` (lines 37, 142; overflow lines fail-closed rc2 —
   real dumps are tens of entries). Pass 2 no longer materializes
   `list(TOKEN_RE.finditer(line))` (lines 160-161, generator `next()`).
   `@lru_cache(maxsize=8192)` on `first_large_int`/`labelled_int`
   (lines 73, 83) collapses repeated-line lookahead work.
   Docstring contract updated (lines 21-25) to state edges/cap/bounds.

Diff: 1 file, +45/-15. No other files changed; parser rc contract
{0 GO, 2 BOOT-SIZE-NOT-FOUND} and output format unchanged.

## Rerun (same seed 20261230, same 304 cases)

`logs/phase-fuzzfix18-run2.log`: wall 29.3s (limit 45s), categories
identical, rc dist {0: 151, 2: 153}, `violations=0`,
`VERDICT NONE-FOUND violations=0`. (`cases=304` pre- and post-fix.)

Hostile spot timings post-fix (per-case 2s oracle): 10 MB `BOOT `-token
single line rc2 in 1.17s; 9.9 MB `Name: BOOT` lines rc2 in 1.22s;
1 MB `boot` lines rc2 in 0.74s. Pre-fix all three exceeded 2s (×900000
Name lines and 10 MB token line also exceeded 8s in probes).

Post-fix token verdicts (live spots): `Block Count: -16384` rc2,
`boot 16384.0` rc2, `boot +16384` rc2, `-5` labelled rc2 (first BOOT
malformed now falls through to a later BOOT entry: dup-first-float and
dup-first-neg fuzz cases now rc0 with second BOOT 32768).
Unchanged intended verdicts: underscore `16_384` → rc2
`BOOT-SIZE-NOT-FOUND` (matches fixed contract — strict regex token
validation; Python int() underscore acceptance is never used),
`0x4000` rc2, unicode digits rc2, `16,384`/`16384B`/`016384` rc0 16384,
labelled `0` rc0 0, duplicates first-resolvable-wins, CLI all rc2,
`-` stdin unsupported rc2.

## Baselines verbatim

Valid synthetic 16384 (base per FUZZ18 §Base):

```text
BOOT raw_token=16384 parsed_int=16384
BOOT_bytes=67108864        (16384 × 4096; live-recomputed this lane)
rc=0
```

Real junk (read-only, untouched this lane):

```text
tmp/phase-flash-pit.txt size=389 sha256=5288ab756353bcacc01b8d3742390ae637891cf1d8bca3cc30c094cf6784b45b
stdout='BOOT-SIZE-NOT-FOUND\n' stderr='BOOT-SIZE-NOT-FOUND\n' rc=2
```

Matches `PITGATE54-AUDIT.md` §1 exactly (389B rc2 `BOOT-SIZE-NOT-FOUND`
proof preserved post-fix).

Existing suites (quick, post-fix, logs this lane):

```text
scripts/test-pitparse.py    rc0 RESULT PASS: 0 failure(s), 37 checks   logs/phase-fuzzfix18-baseline-pitparse.log
scripts/test-flashkit1.py   rc0 RESULT PASS: 0 failure(s), 13 checks   logs/phase-fuzzfix18-baseline-flashkit1.log  (0.5s)
scripts/test-pitcapture1.py rc0 RESULT PASS: 0 failure(s), 27 checks   logs/phase-fuzzfix18-baseline-pitcapture1.log (0.7s)
```

FLASHKIT1/PITCAPTURE1 test files PASS post-fix (both <1s).

## Harness / seed / cleanup

`scripts/test-fuzzfix18.py` (stdlib, `nice -n 10`): live spots —
16384 GO with `BOOT_bytes=67108864` token (`67108864` in this audit),
junk 389B rc2, underscore-number verdict (`16_384` → rc2 matching fixed
contract), float/negative rc2, Size/Count suffix rc0 no-Traceback,
5000-digit rc2, repeated `Name: BOOT` ×5000 rc2 within 2s, audit-token
asserts for both audits, live parser sha == end sha token.
Scratch `tmp/phase-fuzzfix18/` self-cleaned every exit.
Seed `--seed`: copies this audit into scratch, flips token
`67108864` → `67108865` in the copy, token assert fails → FAIL rc1
(expected; production audit untouched). Post-cleanup rerun PASS rc0
with scratch absent before and after (`logs/phase-fuzzfix18-harness*.log`,
`logs/phase-fuzzfix18-cleanup.log`).

## Deliverables

`FUZZ18-AUDIT.md`, this file, fixed `scripts/pit-parse.py`,
`scripts/test-fuzzfix18.py`, `logs/phase-fuzzfix18-*.log`.
Scratch `tmp/phase-fuzzfix18/` absent at lane end (verified).
