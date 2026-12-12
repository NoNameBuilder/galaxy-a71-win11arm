# FUZZ18-AUDIT — fresh-seed fuzz of scripts/pit-parse.py (pre-fix report)

Lane FUZZFIX18, fuzz phase. Python-only synthetic text files in scratch;
NO emulation/QEMU, NO builds/devices/heimdall. `nice -n 10`, per-case
timeout 2s, fuzz wall 26.2s (limit 45s). Scratch only
`tmp/phase-fuzzfix18/`, removed at lane end (verified absent; harness
`scripts/test-fuzzfix18.py` re-proves). Deterministic RNG seed 20261230
(fresh; FUZZ1 used 20261212, not reused). Fixes are in
`FUZZFIX18-AUDIT.md`; this file records the pre-fix findings verbatim.

## Live sha at start (state)

`scripts/pit-parse.py` sha256 at lane start (6666 B):

```text
d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572
```

Byte-identical to the FUZZ1 sha (`FUZZ1-AUDIT.md`: parser unchanged since
FUZZ1 at that sha) — so this lane re-fuzzes exactly the FUZZ1 parser with
a fresh seed and a semantic (FALSE-GO) oracle FUZZ1 did not have.

## Contract quoted (parser docstring pre-fix, lines 9-23)

```text
  1. Exact name-field line: `Name: BOOT` / `Partition Name: BOOT`
     (case-insensitive value, whole token). Size = first large-int token
     after the name on the same line, else a labelled Block Count /
     Partition Block Size/Count (2nd int) / size line in following lines
     until next Entry/Name, else first large-int there; last-resort
     labelled count earlier in same Entry block.
  2. Else any line with standalone token `boot` (case-insensitive;
     tokens split on non-alnum/underscore, so `boot_0`, `bootloader`
     never match) + first large-int token after it on same line.
Large-int: pure digit/comma token (optional letter suffix kept in raw
token) with value >= 1000. Labelled Block Count accepts any value.
Success prints raw token, parsed int, boot line verbatim.
Absent/unreadable: `BOOT-SIZE-NOT-FOUND`, exit 2. Binary junk safe.
Exit: 0 found, 2 not found.
```

Entry-parse mechanics (pre-fix code): `TOKEN_RE=[A-Za-z0-9_][A-Za-z0-9_,]*`
splits lines on every other char (`-`, `+`, `.`, `/`, whitespace, all
non-ASCII). `token_value` pre-fix: `^(\d[\d,]*)([A-Za-z]*)$` then
`int(group1.replace(",",""))` inside try/except ValueError — so the
4300-digit guard was already caught there (FUZZ1 finding), but see
root causes below. Factor rule: the parser reads NO factor/multiplier
and performs NO conversion (`PITPARSE-AUDIT.md`: "Bytes-vs-sectors is
not decided by the parser"); the `Partition Block Size/Count: <bs> / <bc>`
label returns the 2nd int positionally. The ×4096 factor lives only in
the flash gate (below).

rc contract (`FUZZ1-AUDIT.md` §Targets, `PITGATE54-AUDIT.md` §1):
rc0 GO prints `BOOT raw_token={raw_tok} parsed_int={value}`; rc2 prints
`BOOT-SIZE-NOT-FOUND` (stdout+stderr), no `parsed_int`. Real junk proof
(`PITGATE54-AUDIT.md` §1-2): `tmp/phase-flash-pit.txt` 389 B, sha256
`5288ab756353bcacc01b8d3742390ae637891cf1d8bca3cc30c094cf6784b45b`,
parser rc2 `BOOT-SIZE-NOT-FOUND` — re-verified this lane (FUZZFIX18 §3).

## Flash-gate consumption quoted (`scripts/flash-a71-boot.sh`)

```bash
# PIT parser contract (scripts/pit-parse.py, quoted): success prints
#   BOOT raw_token=<tok> parsed_int=<value>
# applies BOOT_bytes = parsed_int * 4096 (block count x 4096 B, history:
# Gate: image size must be <= BOOT_bytes else STOP — do not flash.
PIT_OUT="$(python3 "$ROOT/scripts/pit-parse.py" "$PIT_FILE" 2>&1)"
if [ "$PIT_RC" -ne 0 ]; then echo "REFUSE rc2: PIT gate failed ..."; exit 2; fi
PARSED_INT="$(printf '%s\n' "$PIT_OUT" | sed -n 's/.*parsed_int=\([0-9][0-9]*\).*/\1/p' | head -n 1)"
BOOT_BYTES=$((PARSED_INT * 4096))
if [ "$IMG_SIZE" -gt "$BOOT_BYTES" ]; then echo "REFUSE rc1: oversize ..."; exit 1; fi
```

So parser rc0 is a GO input to `BOOT_bytes = parsed_int × 4096`:
a FALSE-GO parsed_int from a malformed token directly corrupts the
flash size gate. That is the oracle this lane adds over FUZZ1.

## Base dump source (stated)

Valid synthetic base built in the fuzz script from the fixture shape in
`scripts/test-pit.py` `EMBEDDED_FIXTURE` (`Entry #n` / `Name:` /
`Block Size: 512` / `Block Count:` / `Partition Block Size/Count:` —
invented fixture, per `PITPARSE-AUDIT.md` "format UNKNOWN... documented
tolerant line-scan"), with BOOT `Block Count: 16384` (the task baseline:
16384 × 4096 = 67108864). No real print-pit sample exists in repo.

## Method / counts

304 cases (`cases=304`): BASELINE 2 (valid 16384; real 389 B junk),
A-well 84 (21 well-formed values × 4 templates: labelled Block Count /
same-line `Name: BOOT <v>` / standalone `boot <v>` / Size-Count 2nd int),
A-malformed 108 (27 malformed tokens × 4 templates), A-structure 20
(duplicates, decoys, count-before-name, entry-count lies, missing BOOT,
lowercase, swapped Size/Count, bare-boot rules), A-truncate 8,
B-hostile 16 (empty, NUL, all-bytes, BOM, CRLF/CR mixes, binary,
1 MB/5000-digit tokens, 10 MB repeated BOOT tokens single-line,
9.9 MB `Name: BOOT` lines, 1 MB `boot` lines, 100 KB random binary),
A-random 60 (seeded byte-flip/truncate/insert/digit-lie/delete of base),
C-cli 6 (missing arg, extra arg, nonexistent, dir-as-file, `-`, `--help`).

Values probed (A): 0, 1, 999, 1000, correct 16384, 2^31-1, 2^32-1, 2^32,
2^64-1, 19/20/21/30/100-digit runs, 100 leading zeros + 16384, `-5`,
`-16384`, `+16384`, `0x4000`/`0X4000`, `16384.0`, `16384.5`, `.16384`,
`16384-5`, `16384+5`, `16_384`, `16384e3`, `1e5`, fullwidth `１６３８４`,
Arabic-Indic digits, `16384５`, `16384é`, `é16384`, `16,384`, `16,,384`,
`16384,`, `16384B`, `16384MB`, leading zeros `016384`, empty.

Oracle per case: terminates ≤2s; rc ∈ {0, 2}; no `Traceback` in stderr;
rc0 only if parsed_int comes from a clean-boundary well-formed token
(raw matches `^[0-9][0-9,]*[A-Za-z]*$`, ≤20 digits, int consistent, and
the occurrence in the printed BOOT/size line is not touching `-`/`+`/`.`
or a non-ASCII alnum) — violation kind FALSE-GO. Structured cases also
checked against a construction oracle (expected rc/value per template;
labelled templates accept any value, unlabelled need ≥1000, duplicates
pick first resolvable BOOT per Pass-1 order).

Pre-fix result (`logs/phase-fuzzfix18-run1.log`): wall 26.2s,
rc dist {0: 211, 1: 2, 2: 88, timeout: 3}, `violations=69`.

## Python int()-acceptance scrutiny (pre-fix verdicts, all probed live)

| Token class | Example | Pre-fix | Intended per quoted contract |
|---|---|---|---|
| negative | `boot -16384`, `Block Count: -16384` | rc0 parsed 16384 (labelled `-5` → 5) | malformed — sign dropped by tokenizer |
| float | `boot 16384.0`, `16,384.0` | rc0 parsed 16384 | malformed — fraction dropped |
| plus sign | `boot +16384` | rc0 parsed 16384 | malformed token |
| range/adjacent | `16384-5`, `16384+5`, `.16384` | rc0 parsed 16384 | malformed token |
| non-ASCII adjacent | `16384５`, `16384é`, `é16384` | rc0 parsed 16384 | malformed token |
| hex | `0x4000` | rc2 | refused (letters-then-digits token fails) |
| underscore | `16_384` | rc2 | refused (token_value regex — NOT Python int() semantics; `int("16_384")` would accept, parser never reaches it) |
| unicode digits | `１６３８４`, Arabic-Indic | rc2 | refused (`TOKEN_RE` is ASCII-only; pre-fix `\d` unreachable) |
| scientific | `16384e3`, `1e5` | rc2 | refused |
| comma forms | `16,384`, `16,,384`, `16384,` | rc0 16384 | intended (digit/comma token) |
| letter suffix | `16384B`, `16384MB` | rc0 16384, except Size/Count path crashes (root cause 3) | intended per docstring |
| leading zeros | `016384`, `00016384` | rc0 16384 | well-formed digits |
| huge digits | 21–4300 digits | rc0 (absurd count GO) | lie — no bound in pre-fix contract |
| huge digits | 5000 digits, 1 MB digit token | rc2 clean, no traceback | ValueError caught in token_value (FUZZ1) |

## Violations — 4 root causes, 69 cases

### RC1 FALSE-GO boundary blindness (48 cases; kinds FALSE-GO + EXPECT-MISMATCH)

`TOKEN_RE` splits on `-`, `+`, `.` and non-ASCII, so the digit run is
extracted as a clean token and the sign/fraction/glyph is silently
dropped. Minimized repros (exact inputs, pre-fix rc0 parsed_int=16384):

```text
boot -16384
boot 16384.0
Entry #0
Name: BOOT
Block Count: -16384
Entry #0
Name: BOOT
Block Count: -5        -> rc0 parsed_int=5 (labelled accepts any value)
Entry #0
Name: BOOT
Block Count: 16384.0
Entry #1  (dup-first-float case: second BOOT 32768 never reached)
Name: BOOT
Block Count: 32768
```

48 cases = 11 boundary tokens × 4 templates (44) + `16,384.0` × 4
templates + dup-first-float + dup-first-neg. Flash impact example:
`Block Count: -16384` → gate computes BOOT_bytes=67108864 from a
negative count printed in the dump.

### RC2 FALSE-GO unbounded digit runs (16 cases)

Well-formed digit strings of 21, 30, 100 digits and 100-leading-zero
forms GO with absurd parsed_int (e.g. `boot ` + 30×`9` → rc0
parsed_int=999999999999999999999999999999), 4 templates × 4 forms.
Pre-fix contract had no upper bound; PIT block counts are u32-sized,
so >20 digits is a lie token. (≥4301-digit runs already rc2 clean via
the FUZZ1-caught ValueError; 1 MB digit token rc2.)

### RC3 Traceback: unchecked int() on Size/Count suffix (2 cases, kind BADRC+TRACEBACK)

Minimized repro (exact input, pre-fix rc1):

```text
Entry #0
Name: BOOT
Partition Block Size/Count: 512 / 16384B
```

```text
  File "scripts/pit-parse.py", line 66, in labelled_int
    return ints[1], int(ints[1].replace(",", ""))
ValueError: invalid literal for int() with base 10: '16384B'
```

`token_value` accepted `16384B` (documented letter suffix) but the
Size/Count branch re-converted the raw token with bare `int()`. Same
for `16384MB`. Flash gate sees parser rc1 (≠0) → refuses rc2 there,
so fail-closed downstream, but parser contract {0,2} is violated.

### RC4 TIMEOUT quadratic/unbounded scan (3 cases)

- `Name: BOOT\n` × 5000: >3s probe timeout (×900000 in fuzz: killed at 2s).
  Cause: `backward_labelled` scanned to start-of-file per BOOT-name
  line — O(n²) regex work.
- `BOOT ` × 2,000,000 (10 MB, one line): 3.22s probe (fuzz killed at 2s).
  Cause: Pass 2 materialized `list(TOKEN_RE.finditer(line))` (2M match
  objects) plus a full second token scan.
- `boot\n` × 250,000 (1 MB): fuzz killed at 2s (200k-line probe 2.81s).
  Cause: unbounded line scan with repeated lookahead regex work.

## Non-violations / stated behaviours (probed, by-design or fail-closed)

- Duplicates: first resolvable BOOT wins (Pass-1 file order):
  small-then-big → 1000; big-then-small → 99999; first BOOT without
  size → second BOOT's count. No ambiguity rc — stated rule, matched.
- Decoys `BOOTLOADER`/`BOOT_0` before BOOT → BOOT value (exact-token rule).
- `boot`/`Boot` lowercase → GO (case-insensitive, intended).
- Entry-count header ignored entirely (`Entry count: 9999`/`0` + valid
  BOOT → rc0); parser never reads it — stated, not a violation.
- Labelled `Block Count: 0` → rc0 parsed_int=0 per "accepts any value";
  flash gate then refuses oversize rc1 (BOOT_bytes=0) — fail-closed.
- Count-before-name in same Entry block → GO (documented last-resort);
  count in previous Entry block does not bleed (ENTRY_RE stop) → rc2.
- Truncated mid-number labelled (`Block Count: 163`) → rc0 163
  (labelled-any-value rule); unlabelled truncated `<1000` → rc2.
- CLI: missing/extra args, nonexistent, dir-as-file, `--help` → all
  rc2 `BOOT-SIZE-NOT-FOUND`, no traceback. `-` stdin form NOT supported
  (tries to open file `-`) → rc2; stated.
- Empty/NUL/binary/BOM/CRLF/CR/no-trailing-newline: no crash; BOM/CRLF/
  CR valid dumps → rc0 16384; empty/NUL-only → rc2.
- A-random 60 seeded mutations: 0 violations (generic oracle).

## Deliverables (fuzz phase)

This audit, `logs/phase-fuzzfix18-run1.log`. Fixes + rerun in
`FUZZFIX18-AUDIT.md`. Harness `scripts/test-fuzzfix18.py`.
