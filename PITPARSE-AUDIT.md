# PITPARSE-AUDIT — heimdall print-pit BOOT-size parser (host-only, fixture-based)

## Verdict: real print-pit format UNKNOWN — tolerant line-scan parser built

No real `heimdall print-pit` output sample exists anywhere in this repo.
`scripts/pit-parse.py` is therefore a documented tolerant line-scan
(stdlib only), built for flash-time capture prep: it extracts the BOOT
partition size token from `tmp/phase-flash-pit.txt` once a real dump is
captured in the same session before flashing (`BISECT-PROTOCOL.md`
Stage 1 step 4; `FLASHREADY2-AUDIT.md`: heimdall `/usr/bin/heimdall`
`v2.2.2`). No device ops, no heimdall device commands in this lane
(version/help text only).

## Format evidence hunt (task 1)

Grep over `*.md`/`*.txt`/`*.py`/`*.log` for `print-pit`, `Entry #`,
`Partition Name`, `PIT information`, `Block Count:` (`logs/phase-pitparse-hunt.log`):

- `print-pit` hits are all instructions/references (capture command
  `heimdall print-pit > tmp/phase-flash-pit.txt`, action lists, audits
  stating it was NOT run). No output sample.
- `Entry #` / `Partition Name` / `Block Count:` hits exist only in
  `PIT-AUDIT.md` §"Parser spec" and `scripts/test-pit.py` — and both
  label that shape an invented fixture: `PIT-AUDIT.md` "embeds a fixture
  PIT in print-pit text shape; its block counts are invented";
  `test-pit.py` "FIXTURE ONLY -- invented block counts ... NOT device
  data". That is a spec for a synthetic fixture, not recorded evidence
  of real heimdall output order/format.
- `heimdall print-pit --help` (text-only) gives only: "Prints the
  contents of a PIT file in a human readable format" + arguments
  (`--file`, `--verbose`, ...). No sample format.

Conclusion: **format UNKNOWN**. The `Name:` → `Block Size:` →
`Block Count:` order in the synthetic fixture above may or may not
match real heimdall v2.2.2 output, so the parser must not depend on it.

The one verbatim dump-like file in repo is the failed-connection log
(negative fixture, `tmp/phase-flash-pit.txt`, 389 B, sha256
`5288ab756353bcacc01b8d3742390ae637891cf1d8bca3cc30c094cf6784b45b`,
per `PIT-AUDIT.md`; re-verified this lane in hunt log):

```
Heimdall v2.2.2

Copyright (c) 2010-2017 Benjamin Dobell, Glass Echidna https://glassechidna.com.au
Copyright (c) 2021-2024 Henrik Grimler
This software is provided free of charge. Copying and redistribution is encouraged.

Initialising connection...
Detecting device...
Claiming interface...
Initialising protocol...
ERROR: Protocol initialisation failed!

Releasing device interface...

```

0 PIT entries, no BOOT size — parser must exit 2 on it, never invent one.

## Parser rules (`scripts/pit-parse.py`)

Input: one txt path argument. Read as bytes, decoded `errors="replace"`
(binary junk can never crash it; missing/unreadable file → exit 2).

Priority order (tolerant line-scan):

1. **Exact name-field match**: line matching `Name: BOOT` or
   `Partition Name: BOOT` (case-insensitive, whole value token).
   Size = first large-int token after the name on that line; else a
   labelled size line in following lines until the next `Entry #`/`Name:`:
   `Block Count:` (any value), `Partition Block Size/Count: <bs> / <bc>`
   (2nd int), or a `size`/`bytes`/`sectors` label; else first large-int
   there. `Block Size:` (512) is explicitly never a partition size.
   Last resort: labelled count earlier in the same `Entry #` block
   (covers dumps that print the count before the name).
2. **Standalone token match**: any other line containing standalone
   token `boot`, case-insensitive. Tokens split on non-alnum/underscore,
   so `BOOT_0`, `boot_1`, `BOOTLOADER` never match (exact-token rule).
   Size = first large-int token after the `boot` token on the same line
   (a bare `boot` line may use a labelled/large int within the next
   3 lines, stopping at another partition/`Entry`/`Name:` line).

Large-int = digit/comma token (optional letter suffix kept in the raw
token) with value ≥ 1000; labelled `Block Count` accepts any value.
This separates sizes from identifiers and the 512 block size.
Bytes-vs-sectors is **not** decided by the parser: it prints the raw
token + parsed int + verbatim line(s) so the flash-time reader records
what heimdall actually printed.

Success output (exit 0):

```
BOOT raw_token=32768 parsed_int=32768
BOOT line: Name: BOOT
BOOT size_line: Block Count: 32768
```

Absent (exit 2): `BOOT-SIZE-NOT-FOUND` (stdout + stderr), no traceback.

## Fixtures (SYNTHETIC, in `tmp/phase-pitparse/` at test time)

Partition names BOOT/RECOVERY/SYSTEM/USERDATA from `PIT-AUDIT.md`;
all sizes invented, labelled SYNTHETIC, never quoted as device data:

| Fixture | Content | Expected |
|---|---|---|
| `synthetic-multi.txt` | Entry-block shape with decoys first: `BOOTLOADER` 99999999, `BOOT_0` 88888888, then `BOOT` `Block Count: 32768`, RECOVERY/SYSTEM/USERDATA rows | rc0, `raw_token=32768 parsed_int=32768`, decoy sizes absent |
| `synthetic-single.txt` | `BOOT 16777216` single-line row | rc0, `parsed_int=16777216`, line verbatim |
| `synthetic-lower.txt` | `boot 32,768 bytes` | rc0, raw `32,768` → 32768 |
| `binary-junk.bin` | `\xff\xfe\x00` junk around `Name: BOOT` + `Block Count: 32768` | rc0, no traceback |
| `negative-failed.log` | byte copy of `tmp/phase-flash-pit.txt` (else embedded verbatim text) | rc2 `BOOT-SIZE-NOT-FOUND` |

## Harness (`scripts/test-pitparse.py`, stdlib subprocess)

Writes the fixtures above into `tmp/phase-pitparse/`, runs
`scripts/pit-parse.py` via subprocess on each (plus the live
`tmp/phase-flash-pit.txt` directly and a missing-file case), asserts
rc/raw token/parsed int/verbatim lines/audit tokens, then deletes
`tmp/phase-pitparse/`.

- Default: PASS rc0, 37/37 (`logs/phase-pitparse-harness.log`).
- Seed `--seed`: exact `Name: BOOT` renamed to `Name: BOOT_0` in the
  tmp synthetic copy → parser rc2 → found-assert FAILs → exit 1
  (expected); parser + live dump hashes unchanged
  (`logs/phase-pitparse-seed.log`).
- Post-cleanup: PASS rc0 37/37 with `tmp/phase-pitparse/` absent before
  the run (`logs/phase-pitparse-harness-postclean.log`); harness
  removes its own scratch on every exit, so the dir stays absent.

## Deliverables / cleanup

- `scripts/pit-parse.py`, `scripts/test-pitparse.py`, this audit,
  `logs/phase-pitparse-*.log`. No other files added.
- Scratch `tmp/phase-pitparse/` deleted at lane end (verified in
  `logs/phase-pitparse-cleanup.log`); pre-existing
  `tmp/phase-flash-pit.txt` untouched.
