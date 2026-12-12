# HEIMHELP-AUDIT — heimdall text-only help capture (no device)

## Verdict: help captured — print-pit output format NOT stated, parser NOT edited

Live text-only captures (`nice -n 10 timeout 30`, all rc0, stderr empty,
no device-connection tokens) prove the binary, the action syntax, and
the `print-pit` description — but state **no** partition-name/size/LBA
output fields. Real `print-pit` format therefore remains **UNKNOWN**
per `PITPARSE-AUDIT.md` / `PITPARSE2-AUDIT.md`, no `pit-parse.py` rule is
proven wrong, and `scripts/pit-parse.py` NOT edited. No `BISECT-PROTOCOL.md`
Stage 1 heimdall syntax mismatch found (two expected-output wordings and
the literal `--BOOT` token are simply absent/generic in help; spec table
in §4, protocol doc not edited here). No device commands were run: no
`detect`, `flash`, `print-pit` (device form), `download-pit`, or
`close-pc-screen` — only `version` and help variants
(`logs/phase-heimhelp-capture.log`, `logs/phase-heimhelp-checks.log`).

Sources read: `PITPARSE-AUDIT.md` (format UNKNOWN, parser rules),
`PITPARSE2-AUDIT.md` (6 synthetic variants, parser not edited),
`FLASHREADY2-AUDIT.md` (heimdall `/usr/bin/heimdall`, `v2.2.2`),
`BISECT-PROTOCOL.md` Stage 1 (lines 56, 81–82, 180, 187, 208),
`scripts/pit-parse.py`.

## 1. Binary path + version (verbatim)

- `command -v heimdall` → `/usr/bin/heimdall`
- `-rwxr-xr-x 1 root root 108736 Sep 29 2025 /usr/bin/heimdall` (`ls -l`)
- `nice -n 10 timeout 30 heimdall version` → rc0, stderr empty, stdout
  7 bytes, sha256 `f87b1fc2b0acd23d17ef9205c79eb0baa907c91f0dde323b14cc6266f7951b0d`:

```
v2.2.2
```

Matches `FLASHREADY2-AUDIT.md` (`/usr/bin/heimdall`, `v2.2.2`, rc0) exactly.

## 2. Help captures + stated print-pit format

| Invocation (`nice -n 10 timeout 30 …`) | rc | stdout bytes | stdout sha256 | stderr | Device tokens |
|---|---|---|---|---|---|
| `heimdall version` | 0 | 7 | `f87b1fc2…7951b0d` | empty | none |
| `heimdall --help` | 0 | 3485 | `4dd344dc…c0c0e` | empty | none |
| `heimdall help` | 0 | 3485 | `4dd344dc…c0c0e` | empty | none |
| `heimdall print-pit --help` | 0 | 674 | `6d02a12b…bb9fc9` | empty | none |
| `heimdall flash --help` (extra, for §4) | 0 | 1311 | `dfe8fa05…415f` | empty | none |

`--help` and `help` outputs are byte-identical (`cmp` rc0, same sha256).
No capture contains `Initialising connection`, `Detecting device`,
`Claiming interface`, or `Initialising protocol` (grep rc1, checks log) —
no invocation attempted a device connection, so none had to be aborted.

Per-action `--help` is **not** a recognised flag (verbatim first lines,
full text in Appendix B / capture log):

- `heimdall print-pit --help` → `Unknown argument: --help`, then the
  `print-pit` action block, rc0.
- `heimdall flash --help` → `Missing parameter for argument: --help`,
  then the `flash` action block, rc0 (`--help` parsed as a partition
  argument missing its filename).

### Format stated?: ABSENT

The only `print-pit` description given (top-level help and appendices
verbatim):

> Description: Prints the contents of a PIT file in a human readable format. If
>     a filename is not provided then Heimdall retrieves the PIT file from the
>     connected device. If --wait is used then Heimdall waits until a compatible
>     device is connected.

No partition name/size/LBA field format stated: in the `print-pit`
block alone, counts are 0 for `Name:`, `Partition Name`, `Block Count`,
`Block Size`, `Entry`, `LBA`, `size`, and `partition name`
(`logs/phase-heimhelp-checks.log`). In the full top-level help, `Name:`,
`Partition Name`, `Block Count`, `Block Size`, `LBA`, and `Entry`
output-field tokens are likewise all 0. The only nearby tokens are
flash-argument tokens, not print-pit output fields:

- `[--<partition name> <filename> ...]` (flash Arguments)
- `Partition names (or identifiers) can be obtained by executing the print-pit action.`
- `--skip-size-check` / `not verify that files fit in the specified partition`

So: no field order, no labels, no units (bytes vs sectors/blocks), no
LBA wording is stated anywhere in help. Format remains **UNKNOWN**.
The `--file <filename>` argument (print from a PIT file instead of a
device) is also documented with no sample format or field list.

## 3. Cross-check vs `scripts/pit-parse.py` expectations

Parser rules per `PITPARSE-AUDIT.md` §Parser rules (priority 1 exact
`Name: BOOT` / `Partition Name: BOOT` + `Block Count:` /
`Partition Block Size/Count:` / size labels, `Block Size:` excluded,
`Entry #` boundaries; priority 2 standalone `boot` token, `BOOT_0` /
`BOOTLOADER` excluded, large-int ≥1000; bytes-vs-sectors undecided):

| Parser expectation | Help evidence | Verdict |
|---|---|---|
| `Name: BOOT` / `Partition Name: BOOT` exact field (pass 1) | `Name:` and `Partition Name` occur 0 times in all help | Unproven, not disproven — retained as tolerant priority 1 |
| `Block Count:` any-value, `Partition Block Size/Count:` 2nd int | `Block Count` 0 hits in all help | No proof either way — unchanged |
| `Block Size:` (512) never a partition size | `Block Size` 0 hits in all help | Unchanged |
| `Entry #` block boundaries | `Entry` 0 hits in all help | Unchanged |
| Standalone `boot` token; `BOOT_0`/`BOOTLOADER` never match | No `BOOT`, `boot`, `BOOT_0`, or `BOOTLOADER` token in help; only generic "Partition names … can be obtained by executing the print-pit action" (flash) | Exclusion heuristic unproven and undisproven — unchanged |
| Large-int ≥1000 separates sizes from ids/512; units undecided | No size/sectors/LBA units stated for print-pit output | Unchanged |
| Input = captured print-pit stdout text file | `Prints the contents of a PIT file…` + no `--file` ⇒ retrieves from connected device — consistent with Stage 1 `heimdall print-pit > tmp/phase-flash-pit.txt` | Consistent, adds no field rule |

**Bug-fix decision: no rule proven wrong → `scripts/pit-parse.py` NOT
edited** (sha256 `7d40fdb3fdbf4d4db5e28c12c8045a280b1a3b3f6ca9ccba086ea51eedc518f3`
before and after; re-verified in cleanup log). Help's silence cannot
falsify a tolerant scanner built precisely because the format is
UNKNOWN. Since the parser is untouched, the conditional
`test-pitparse.py` gate is not triggered; it was still run as a
regression (`logs/phase-heimhelp-pitparse.log`, rc recorded there).

## 4. `BISECT-PROTOCOL.md` Stage 1 heimdall commands vs help verbatim

Protocol doc NOT edited in this lane (spec only, table below).
Help quotes are verbatim from Appendix A.

| Protocol Stage 1 command (line) | Help verbatim evidence | Verdict |
|---|---|---|
| `heimdall version` (line 56, pre-check) | `Action: version` / `Description: Displays the version number of this binary.` — no arguments | MATCH — live rc0, `v2.2.2` |
| `heimdall detect` (line 180; also lines 72, 267, 315, 380, 430) | `Action: detect` / `Arguments: [--wait] [--verbose] [--stdout-errors] [--usb-log-level <none/error/warning/debug>]` / `Indicates whether or not a download mode device can be detected.` — all args optional, bare form valid | MATCH (syntax) — positive-detect output wording ABSENT from help (no output text stated); protocol's "continue only on positive detect" rule is not falsified, just help-unverifiable |
| `heimdall print-pit > tmp/phase-flash-pit.txt` (line 187) | `Action: print-pit` / `[--file <filename>] [--verbose] …` all optional / `If a filename is not provided then Heimdall retrieves the PIT file from the connected device.` | MATCH — bare form is the device form Stage 1 intends; output field format ABSENT (§2), parser fallback in protocol step 4 stands |
| `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` (line 208; same pattern lines 272, 319, 384, 434) | `Action: flash` / `[--<partition name> <filename> ...]` / `Partition names (or identifiers) can be obtained by executing the print-pit action.` | MATCH (generic syntax) — literal `--BOOT` is a `<partition name>` instance, **not enumerated in help** (expected: partition-specific). Help alone does not prove the `BOOT` spelling/case; same-session print-pit capture owns that. Expected `BOOT upload successful` (line 211) ABSENT from help (0 hits) — FD10-pattern expectation, not help-verifiable, not contradicted |
| Action list line 81–82: `close-pc-screen, detect, download-pit, flash, help, info, print-pit, version` | Top help `Action:` lines in order: close-pc-screen, detect, download-pit, flash, help, info, print-pit, version | MATCH — same 8 actions, same order |
| Per-action `--help` (not used by protocol) | `heimdall print-pit --help` → `Unknown argument: --help`; `heimdall flash --help` → `Missing parameter for argument: --help` (both rc0, action block follows) | NOTE only — `--help` after an action is not a flag; rely on top-level `heimdall help` / `heimdall --help` (identical) |

No Stage 1 heimdall *syntax* mismatch exists. The two ABSENT items
(detect success wording, `BOOT upload successful`) are expected-output
wordings sourced from the FD10 flash pattern, not from help; the
generic `--BOOT` placeholder is the only item the help cannot confirm
literally. None of these is fixable from help text, and the protocol
doc was not edited here.

## 5. Harness (`scripts/test-heimhelp.py`, stdlib subprocess)

- Default: asserts audit + capture-log tokens (`v2.2.2`,
  `/usr/bin/heimdall`, `print-pit` token in help capture record,
  verbatim help phrases, format-ABSENT statement, parser-NOT-edited
  statement, §4 command strings), then live re-runs
  `heimdall version`, `heimdall help`, and `heimdall print-pit --help`
  help-only (`nice -n 10 timeout 30`) asserting rc0/tokens and no
  device-connection strings. Result: PASS rc0, 40/40
  (`logs/phase-heimhelp-harness.log`).
- Seed `--seed`: copies this audit to `tmp/phase-heimhelp/` scratch,
  flips `v2.2.2` → `v9.9.9-seed` in the copy, runs the audit-token
  asserts against the copy → FAIL rc1 expected; production audit +
  parser hashes asserted unchanged. Scratch self-cleans every exit.
  Result: FAIL rc1 expected — `v2.2.2` token missing in flipped copy,
  4 checks (`logs/phase-heimhelp-seed.log`); production audit + parser
  hashes unchanged, seed scratch cleaned.
- Parser regression (parser untouched, run anyway):
  `nice -n 10 python3 scripts/test-pitparse.py` →
  PASS rc0, 37/37 (`logs/phase-heimhelp-pitparse.log`).
- Post-cleanup (scratch absent before run): default PASS rc0 40/40
  (`logs/phase-heimhelp-harness-postclean.log`); seed FAIL rc1 expected
  (`logs/phase-heimhelp-seed-postclean.log`), scratch cleaned again.

## 6. Deliverables / cleanup

- Deliverables: this audit (`HEIMHELP-AUDIT.md`),
  `scripts/test-heimhelp.py`, `logs/phase-heimhelp-*.log`.
  `scripts/pit-parse.py` NOT edited (not a deliverable change).
  `BISECT-PROTOCOL.md` NOT edited.
- Scratch `tmp/phase-heimhelp/` deleted at lane end, verified absent
  in `logs/phase-heimhelp-cleanup.log` (with parser sha256 re-check).
- Logs: `logs/phase-heimhelp-capture.log` (byte-verbatim capture
  record), `logs/phase-heimhelp-checks.log` (token/diff checks),
  harness/seed/post-clean, pitparse regression, cleanup logs.

## Appendix A — top-level help verbatim (`heimdall --help` == `heimdall help`)

```
Usage: heimdall <action> <action arguments>

Action: close-pc-screen
Arguments: [--verbose] [--no-reboot] [--resume] [--stdout-errors]
           [--usb-log-level <none/error/warning/debug>]
Description: Attempts to get rid off the "connect phone to PC" screen.
Note: --no-reboot causes the device to remain in download mode after the action
      is completed. If you wish to perform another action whilst remaining in
      download mode, then the following action must specify the --resume flag.

Action: detect
Arguments: [--wait] [--verbose] [--stdout-errors]
           [--usb-log-level <none/error/warning/debug>]
Description: Indicates whether or not a download mode device can be detected.
             Returns instantly per default, or waits until device is found
             when --wait argument is used.

Action: download-pit
Arguments: --output <filename> [--verbose] [--no-reboot] [--stdout-errors]
    [--wait] [--usb-log-level <none/error/warning/debug>]
Description: Downloads the connected device's PIT file to the specified
    output file. If --wait is used Heimdall waits until a compatible device is
    connected.
Note: --no-reboot causes the device to remain in download mode after the action
      is completed. If you wish to perform another action whilst remaining in
      download mode, then the following action must specify the --resume flag.

Action: flash
Arguments:
    [--<partition name> <filename> ...]
    [--<partition identifier> <filename> ...]
    [--pit <filename>] [--verbose] [--no-reboot] [--resume] [--stdout-errors]
    [--usb-log-level <none/error/warning/debug>] [--skip-size-check] [--wait]
  or:
    --repartition --pit <filename> [--<partition name> <filename> ...]
    [--<partition identifier> <filename> ...] [--verbose] [--no-reboot]
    [--resume] [--stdout-errors] [--usb-log-level <none/error/warning/debug>]
    [--tflash] [--skip-size-check] [--wait]
Description: Flashes one or more firmware files to your phone. Partition names
    (or identifiers) can be obtained by executing the print-pit action.
    With --wait Heimdall waits until a compatible device is connected.
    T-Flash mode allows to flash the inserted SD-card instead of the internal MMC.
    Use --skip-size-check to not verify that files fit in the specified partition.
Note: --no-reboot causes the device to remain in download mode after the action
      is completed. If you wish to perform another action whilst remaining in
      download mode, then the following action must specify the --resume flag.
WARNING: If you're repartitioning it's strongly recommended you specify
        all files at your disposal.

Action: help
Description: Displays this dialogue.

Action: info
Description: Displays information about Heimdall.

Action: print-pit
Arguments: [--file <filename>] [--verbose] [--no-reboot] [--stdout-errors]
    [--usb-log-level <none/error/warning/debug>] [--wait]
Description: Prints the contents of a PIT file in a human readable format. If
    a filename is not provided then Heimdall retrieves the PIT file from the 
    connected device. If --wait is used then Heimdall waits until a compatible
    device is connected.
Note: --no-reboot causes the device to remain in download mode after the action
      is completed. If you wish to perform another action whilst remaining in
      download mode, then the following action must specify the --resume flag.

Action: version
Description: Displays the version number of this binary.
```

## Appendix B — `heimdall print-pit --help` verbatim (text-only, no device)

```
Unknown argument: --help

Action: print-pit
Arguments: [--file <filename>] [--verbose] [--no-reboot] [--stdout-errors]
    [--usb-log-level <none/error/warning/debug>] [--wait]
Description: Prints the contents of a PIT file in a human readable format. If
    a filename is not provided then Heimdall retrieves the PIT file from the 
    connected device. If --wait is used then Heimdall waits until a compatible
    device is connected.
Note: --no-reboot causes the device to remain in download mode after the action
      is completed. If you wish to perform another action whilst remaining in
      download mode, then the following action must specify the --resume flag.
```
