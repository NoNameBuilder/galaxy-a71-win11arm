# FUZZ40-AUDIT — capture-pit.sh vs pit-parse.py agreement fuzz (fresh seed)

Lane FUZZFIX40, fuzz phase (fix phase in `FUZZFIX40-AUDIT.md`). Stub
`heimdall` first in PATH (`print-pit` canned payloads, calls logged,
flash-kind 0), `nice -n 10`, per-case 2s, no emulation/QEMU/builds/
devices/real heimdall. Scratch only `tmp/phase-fuzzfix40/` (removed at
lane end). Deterministic seed 20261252.

## Script identity (live, start of lane)

```text
scripts/capture-pit.sh  9a3c57d92fee12897b2ebc256ec9156daeaa15feac136cafae7f67f5eacae376
scripts/pit-parse.py    b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930
```

Capture delegates parsing to `pit-parse.py` exit code (failed-capture
probe and gate parse), so agreement was expected by construction —
except capture's own downstream handling of `parsed_int`
(multiplication, gate compare, stdout capture), which is where both
bug classes below live. Parser strict rules relied on (FUZZFIX18,
`scripts/pit-parse.py:35-39,46-70,111-112,130-132,142`): token regex
`[A-Za-z0-9_][A-Za-z0-9_,]*` with strict `^([0-9][0-9,]*)([A-Za-z]*)$`
validation, digit cap `MAX_DIGITS=20` checked pre-`int()`, `_bad_edge`
skips tokens touching `-`/`+`/`.`/non-ASCII-alnum, 16-line
forward/backward windows, 100k line bound.

## Run (pre-fix)

`logs/phase-fuzzfix40-fuzz.log`:

```text
fuzz40_cases=167 classA=121 classB=32 classC=14 seed=20261252
stub_flash_calls_total=0 stub_printpit_calls_total=137
violations_total=14 violation_cases=11 violations_by_kind={'A-diverge': 3, 'A-bytes-mismatch': 9, 'bash-dump': 2}
rc_dist={0: 67, 1: 28, 2: 54, 3: 5, 4: 13} timeouts=0 img_changed_cases=0
max_dur=0.379 wall_s=25.1
VERDICT VIOLATIONS-FOUND
```

Oracle: per-case ≤2s (max 0.379s), no timeouts, img sentinel unchanged
in all 167 cases, stub flash calls 0, no bash dumps except B1 below.
Agreement model for class A (stub rc0, img 4096B): parser rc2 →
capture rc2; parser rc0 → capture rc0 iff `parsed_int*4096 >= 4096`
else rc3 TOO-SMALL (documented contract rc; rc3 occurs legitimately
only for parser-found tiny values, 2 cases post-fix); empty rc0 dump →
rc4. Printed `BOOT_bytes` must equal exact `parsed_int*4096`.

## Agreement matrix (class A, 121 cases: 76 targeted + 45 seeded RNG)

| Dump form | parser | capture pre-fix | capture post-fix |
|---|---|---|---|
| valid 16384 (name-field, same-line, forward, comma, leading zeros ≤20 chars, suffix B/MB, Size/Count incl. suffix/swapped, CRLF, no trailing newline) | 0 | 0 PIT-GO, bytes exact | 0 PIT-GO (agree) |
| underscore `16_384` (same-line/labelled/name), hex `0x4000`, float `16384.0`, `+16384`/`-16384` attached (same-line/labelled), 21-digit, 500-digit, `.16384`, `16384-5`, fullwidth/é-adjacent digits, 21-char leading-zeros | 2 | 2 PIT-STOP | 2 PIT-STOP (agree) |
| spaced `- 16384`, trailing `16384.`, trailing comma, `16384MB` | 0 | 0 PIT-GO | 0 PIT-GO (agree) |
| 20-digit u64max `18446744073709551615`, `10000000000000000000`, 19×9, `10000000000000000`, labelled u64max, RNG big values (9 cases) | 0 | **3 cases rc3 PIT-STOP-TOO-SMALL (DIVERGE); all 9 printed wrapped `BOOT_bytes`** | 0 PIT-GO, bytes exact (agree) |
| labelled `0` / `1` / `999`; unlabelled `999` | 0 / 0 / 0 / 2 | 3 / 0 / 0 / 2 | same (agree) |
| dup BOOT small-then-big (2000 first), big-then-small, float/underscore/negative-labelled first then valid second | 0 (first resolvable wins) | 0 | 0 (agree) |
| offset-16 labelled/large forward, backward-16; offset-17 same rows; backward-17 | 0 / 2 | 0 / 2 | same (agree) |
| truncated (`BOO`, name-only EOF, `boot 163`), `BOOT_0`, `BOOTLOADER`, junk-389-like | 2 | 2 | 2 (agree) |
| NUL byte in valid/boot line (2 cases) | 0 | 0 PIT-GO but **bash warning dump on stderr** | 0 PIT-GO clean (agree) |
| non-UTF8 bytes valid line; `parsed_int=999` injection in boot line | 0 | 0, correct first-line `parsed_int` | 0 (agree) |
| empty dump (stub rc0) | 2 on file | 4 | 4 (STOP both) |

Parser-side verdicts on the FUZZ18 false-GO corpus forms were verified
directly (`logs/phase-fuzzfix40-verify.log`): underscore/hex/float/
plus/minus/21-digit/offset-17/truncated all parser rc2; valid, 20-digit
u64max, offset-16, duplicates (first wins: 2000 then 16384 → 2000) all
parser rc0. **No parser-side spec violation found** — every divergence
is capture-side downstream handling, fixed in `FUZZFIX40-AUDIT.md`.
No `pit-parse.py` edit (that lane is FUZZFIX18, sha unchanged).

## Minimized repros (pre-fix, stub rc0, scratch img 4096B)

```text
boot 18446744073709551615     parser rc0 parsed_int=18446744073709551615
  capture rc3 PIT-STOP-TOO-SMALL BOOT_bytes=parsed_int*4096=-4096
boot 2251799813685248         parser rc0
  capture rc3 BOOT_bytes=parsed_int*4096=-9223372036854775808
boot 9999999999999999999      parser rc0
  capture rc0 PIT-GO BOOT_bytes=8228156364795408384 (wrapped; exact 40959999999999999995904)
boot 16384 \x00junk           parser rc0
  capture rc0 PIT-GO + stderr: scripts/capture-pit.sh: line 181: warning: command substitution: ignored null byte in input
```

Root causes: (1) bash `BOOT_BYTES=$((PARSED_INT * 4096))` and
`[ -ge ]` are int64 — parser-legal ≤20-digit counts wrap (negative or
wrapped-positive), so capture can PIT-STOP a parser rc0 huge dump and
prints a false `BOOT_bytes` even when it PIT-GOs; (2) parser output was
captured via `PIT_OUT="$(python3 pit-parse.py ...)"` — the verbatim
BOOT line may contain NULs, so bash emits the command-substitution
warning to stderr.

## Class B — collision/path (32 cases, all pre-fix clean)

Same-file refuses rc1 with stub never called and img+out preserved:
identical path, `./`, `sub/../`, symlinked dir, hardlink, hardlink-via-
symlinked-dir, out-symlink→img (abs/rel/chain), img-symlink→out,
symlink-dir+`..` physical trick, img-via-symlink-dir mirror,
double-slash, both-missing same path (not created), same dir path.
Fresh variant: out broken symlink → missing img path refuses rc1 and
the img is **not** created (`b17 rc=1 img_after=absent`). Legit
distinct via symlinked parent dir and broken symlink to existing-dir
target both PIT-GO rc0 and install through the link. Invalid OUT
rc1 clean: trailing slash (valid PIT preserved), dir, FIFO (no hang),
symlink loop, broken-symlink parent missing, basename 300, empty
out/img. Parent-is-file → rc4 clean. Existing valid PIT out is
overwritten only on rc0 install (policy), preserved on every refuse.

## Class C — stub behaviors (14 cases, all pre-fix clean)

rc0-empty and rc1-empty → rc4 empty installed; rc0 junk → rc2
installed; rc1 junk → rc4 installed; rc1/rc2/rc127 partial-valid →
rc4, previous dump preserved (or absent); stub absent → rc4 with
diagnosis dump installed (baseline (c) shape); >10MB rc0 (valid at
start or end) → rc4 cap, previous dump preserved, parser never sees
oversize body; exactly 1048576B valid → rc0 installed; 1048577B →
rc4 preserved; stderr junk + valid stdout rc0 (merged capture) → rc0.

## Verdict

`VERDICT VIOLATIONS-FOUND` pre-fix: 14 entries / 11 cases, two
capture-side bug classes (int64 overflow, NUL bash warning). Zero
parser-agreement violations in the unsafe direction (capture never
PIT-GO on a parser rc2 dump; underscore corpus form is rc2 both
sides). Fixes + same-seed rerun in `FUZZFIX40-AUDIT.md`.
