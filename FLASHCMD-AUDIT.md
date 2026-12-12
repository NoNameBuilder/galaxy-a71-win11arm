# FLASHCMD-AUDIT — heimdall flash syntax cross-check (text-only, no device)

## Verdict: generic-only match — no mismatch proven, docs not edited

Live text-only captures (`nice -n 10 timeout 30 heimdall flash --help` and
`heimdall help flash`, both rc0, stderr empty, no device-connection tokens;
`logs/phase-flashcmd-capture.log`) show the generic flash syntax only.
Every `heimdall flash --BOOT ...` command string in `BISECT-PROTOCOL.md`,
`PHONE-READY.md`, and `TEST-GUIDE.md` §1 matches that generic form
(`--<partition name> <filename>` with `BOOT` as the partition-name
instance): verdict **generic-only** for every row below, **no mismatch**
proven. The literal `--BOOT` is help-literal absent (0 hits in all live
help outputs) yet device-proven by prior flashes (§4) — both facts stand,
no contradiction. `v2.2.2` live (`heimdall version` rc0). No device
commands were run: no `flash` with a file, no `detect`, no `print-pit`
(device form) — only `version` and help text invocations. Docs NOT edited
this lane.

Sources read: `HEIMHELP-AUDIT.md` (v`2.2.2`, `--help`==`help`,
`print-pit --help` = `Unknown argument`, literal `BOOT` absent from help,
protocol syntax generic-match), `BISECT-PROTOCOL.md` flash steps verbatim,
`PHONE-READY.md` flash wording, `TEST-GUIDE.md` flash section (2026-12
update §1–§2 + troubleshooting `--BOOT` prose).

## 1. Live text-only captures (this lane)

| Invocation (`nice -n 10 timeout 30 …`) | rc | stdout bytes | stdout sha256 | stderr | Device tokens |
|---|---|---|---|---|---|
| `heimdall flash --help` | 0 | 1311 | `dfe8fa050765619ddfc7da5f482221b9b3f59fb96ec43a93570a2bc8cc3c415f` | empty | none |
| `heimdall help flash` | 0 | 3485 | `4dd344dc17cd14c32f75b046f79f1bcea2c9a64f73921cd86f6a7b35824f0c0e` | empty | none |
| `heimdall help` (compare) | 0 | 3485 | `4dd344dc17cd14c32f75b046f79f1bcea2c9a64f73921cd86f6a7b35824f0c0e` | empty | none |
| `heimdall version` (token check) | 0 | 7 | same as `HEIMHELP-AUDIT.md` §1 | empty | none |

- `heimdall flash --help` → first line `Missing parameter for argument: --help`,
  then the `flash` action block, rc0 (`--help` parsed as a partition
  argument missing its filename). This is the flash-help token as found
  live. It is **not** `Unknown argument: --help` — that token belongs to
  `heimdall print-pit --help` (HEIMHELP §2) and must not be attributed to
  `flash`.
- `heimdall help flash` → identical top-level help, byte-identical to
  `heimdall help` (`cmp` rc0, same sha256 above), rc0. No `Unknown argument`
  record; per-action help pages do not exist (READBACK §1 same finding).
- No capture contains `Initialising connection`, `Detecting device`,
  `Claiming interface`, or `Initialising protocol` (grep rc1,
  `logs/phase-flashcmd-capture.log`) — no invocation attempted a device
  connection, so none had to be aborted.
- `--BOOT` count in live outputs: `flash --help` 0, `help flash` 0,
  top-level `help` 0. `BOOT` count likewise 0 in `flash --help` and top help.

Full verbatim outputs: `logs/phase-flashcmd-capture.log` (both invocations);
Appendix A below reproduces `heimdall flash --help` verbatim.

## 2. Generic flash syntax tokens (verbatim, from top-level help in HEIMHELP Appendix A)

Partition-arg form and file-arg form are the same token pair
`--<partition name> <filename>` (resp. identifier):

```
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
```

No literal partition name (`BOOT` included) is enumerated anywhere in help —
expected for a generic placeholder; the name is supplied at flash time.

## 3. Cross-check: every heimdall flash command string in the 3 docs vs help syntax

Occurrences: `BISECT-PROTOCOL.md` 7 `heimdall flash` (2 ellipsis + 5 concrete),
`PHONE-READY.md` 1, `TEST-GUIDE.md` 5 — 13 occurrences, 8 unique strings.
`--BOOT token count in BISECT-PROTOCOL.md = 8` (lines 58, 65, 208, 272, 319,
384, 434, 523; line 65 is the prose token `` `--BOOT` flash ``, the other 7
are in `heimdall flash` strings).

| Doc : line(s) | Exact command string | vs help generic syntax | Verdict |
|---|---|---|---|
| BISECT L58, L523 | `heimdall flash --BOOT ...` | Matches `[--<partition name> <filename> ...]` form with `...` filename placeholder; descriptive pattern, not a runnable literal | generic-only |
| BISECT L208; PHONE L31; TEST L461 | `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` | `--BOOT` = `<partition name>` instance, file = `<filename>`; literal `BOOT` not in help | generic-only |
| BISECT L272; TEST L469 | `heimdall flash --BOOT out/Mu-a71-boot-pristine.img` | same generic form | generic-only |
| BISECT L319 | `heimdall flash --BOOT out/Mu-a71-boot11.img` | same generic form (Stage 2 gated on FD2 class B in both docs) | generic-only |
| TEST L436 (do-not-run prohibition) | `heimdall flash --BOOT out/Mu-a71-boot11.img` | same string/syntax; TEST context is `Do not run … to reproduce the frozen screen` | generic-only |
| TEST L435 (do-not-run prohibition) | `heimdall flash --BOOT out/Mu-a71-boot10.img` | same generic form; prohibition context as above | generic-only |
| BISECT L384 | `heimdall flash --BOOT out/Mu-a71-boot-memmaprev.img` | same generic form | generic-only |
| BISECT L434 | `heimdall flash --BOOT out/Mu-a71-boot-seclog.img` | same generic form | generic-only |
| TEST L477 | `heimdall flash --BOOT out/Mu-a71-boot12.img` | same generic form (Stage 2 boot12-only-on-B; BISECT Stage 2 still names boot11 — equivalence note in TEST L480–484, not a syntax mismatch) | generic-only |

Non-command `--BOOT` prose (not command strings, not cross-checked as
syntax): BISECT L65 `` `--BOOT` flash ``; PHONE L45 `` `--BOOT` flash ``;
TEST L352/L353/L356/L449 `` `--BOOT` flash `` mentions in troubleshooting/
overwrite warnings. Expected-output wording `BOOT upload successful`
(BISECT L73/L211/L275/L322/L387/L437; PHONE L37) is absent from help
(HEIMHELP §4, 0 hits) — FD10-pattern expectation, not help-verifiable,
not contradicted.

**No syntax mismatch exists in any of the 13 occurrences.** All concrete
commands are exact instances of the generic `[--<partition name> <filename> ...]`
form; the only help-unverifiable element is the literal partition spelling
`BOOT`, owned by the device evidence in §4.

## 4. Literal `--BOOT` proof status (both facts, no contradiction invented)

- **Help-literal absent:** `--BOOT` occurs 0 times in live `heimdall flash --help`,
  `heimdall help flash`, and top-level `heimdall help` output (this lane,
  §1; HEIMHELP §2/§4 previously). Help therefore does not, by itself, prove
  the `BOOT` spelling/case.
- **Device-proven by prior flashes (verbatim from audits):**
  - `FD10-REPORT.md` Device section: "`heimdall flash --BOOT out/Mu-a71-boot10.img` rc=0 (`BOOT upload successful`, device rebooting)"
  - `READBACK-AUDIT.md` L18–19: "FD10 was flashed `heimdall flash --BOOT out/Mu-a71-boot10.img` rc=0, `BOOT upload successful` (`FD10-REPORT.md` Device section)."
  - `PIT-AUDIT.md` §BOOT fit: "Heimdall flash of boot9/boot10 already succeeded on device (project history)"
  - `HEIMHELP-AUDIT.md` §4: literal `--BOOT` is a `<partition name>` instance, "not enumerated in help (expected: partition-specific). Help alone does not prove the `BOOT` spelling/case; same-session print-pit capture owns that."

Both statements hold together: help gives the generic placeholder form
place (`[--<partition name> <filename> ...]`, "Partition names … can be
obtained by executing the print-pit action"), and the prior boot9/boot10
device flashes (FD10 explicit rc=0) prove `BOOT` is the correct instance
on this phone. Help-absence ≠ disproof; device success ≠ help enumeration.

## 5. Spec-only fix list

Mismatch proven: **none** — so no doc fix is specified and **no doc was
edited this lane** (`BISECT-PROTOCOL.md`, `PHONE-READY.md`, `TEST-GUIDE.md`
unchanged). Optional future clarification (not a mismatch fix, not applied):
a one-line note in the flash steps that help shows only the generic
`--<partition name> <filename>` form and `BOOT` comes from the same-session
`print-pit` capture / FD10-proven pattern (§4). Add only if a future lane
is tasked to edit docs.

## 6. Harness (`scripts/test-flashcmd.py`, stdlib subprocess)

- Default: asserts audit tokens (`v2.2.2`, `Missing parameter for argument: --help`
  flash-help token as found, `Unknown argument: --help` print-pit distinction,
  generic syntax tokens, all 8 unique command strings, `--BOOT` count 8 statement,
  §4 proof quotes), capture-log tokens, per-doc generic-form regex over every
  `heimdall flash --BOOT …` string, live `--BOOT` count in BISECT-PROTOCOL == 8,
  then live text-only `heimdall version` / `heimdall flash --help` /
  `heimdall help flash` / `heimdall help` (`nice -n 10 timeout 30`) asserting
  rc0/tokens, `help flash` byte-identical to `help`, help-literal `--BOOT`/`BOOT`
  absent, and no device-connection strings. Result: PASS rc0, 60/60
  (`logs/phase-flashcmd-harness.log`).
- Seed `--seed`: copies this audit to `tmp/phase-flashcmd/` scratch, flips
  `v2.2.2` → `v9.9.9-seed` in the copy, audit-token asserts → FAIL rc1 expected;
  production audit hash asserted unchanged. Scratch self-cleans every exit.
  Result: FAIL rc1 expected — `v2.2.2` token missing in flipped copy
  (`logs/phase-flashcmd-seed.log`).
- Post-cleanup reruns (scratch absent before run): default PASS rc0 and seed
  FAIL rc1 expected, recorded in `logs/phase-flashcmd-harness-postclean.log`
  and `logs/phase-flashcmd-seed-postclean.log`.

## 7. Deliverables / cleanup

- Deliverables: this audit (`FLASHCMD-AUDIT.md`), `scripts/test-flashcmd.py`,
  `logs/phase-flashcmd-*.log`. Docs cross-checked NOT edited.
- Scratch `tmp/phase-flashcmd/` deleted at lane end, verified absent in
  `logs/phase-flashcmd-cleanup.log`.
- Logs: `logs/phase-flashcmd-capture.log` (verbatim live captures + checks),
  harness/seed/post-clean, cleanup logs.

## Appendix A — `heimdall flash --help` verbatim (text-only, no device)

```
Missing parameter for argument: --help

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
```
