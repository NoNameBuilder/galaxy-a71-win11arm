# PITCAPTURE1-AUDIT — same-session PIT capture gate (`scripts/capture-pit.sh`)

Lane PITCAPTURE1. LIGHT only: NO EMULATION/QEMU ever, NO builds, stub
tests use fake `heimdall` in scratch PATH only; the one LIVE section
below is read-only (`heimdall detect` + existing-dump parse) per
redirect — no flash, no device writes. Python stdlib only in harness
(`nice -n 10`, ≤60s/run). Scratch ONLY `tmp/phase-pitcapture1/`,
removed and verified absent at end.

Sources read: `scripts/pit-parse.py` (output contract),
`scripts/flash-a71-boot.sh` (shared gate logic — not diverged),
`PITGATE54-AUDIT.md` (current dump 389B junk), `BISECT-PROTOCOL.md`
Stage-1 gate.

## Verdict

`scripts/capture-pit.sh` shipped; stub tests (a)–(d) pass (below).
LIVE: NOT-IN-DOWNLOAD — `detect_rc=1`, so the script was NOT run
against the device, `tmp/phase-flash-pit.txt` is untouched 389B junk,
live parse rc2. Verdict STOP for bisect (1517568 B) and boot12
(1564672 B): `BOOT_bytes` unknown (no `parsed_int`).
Gate: image size must be ≤ BOOT size else STOP — do not flash.

## 1. Spec compliance — `capture-pit.sh [--out FILE] [--img FILE]`

Defaults: `--out` = `tmp/phase-flash-pit.txt` (project-root anchored,
same default file as `scripts/flash-a71-boot.sh` `--pit` default),
`--img` = `out/Mu-a71-boot-bisect.img`.

1. Capture: runs `heimdall print-pit` (PATH-resolved, plain command
   name) capturing stdout+stderr to the out file. Overwrite
   behaviour, stated plainly: ALWAYS fresh capture, no
   refuse-on-existing — a same-session dump MUST replace the stale
   389B junk at the default path. Before overwriting it stats the
   old size; after capture it prints both sizes every run:
   `pit_capture out=<FILE> old_size=<n> new_size=<n> heimdall_rc=<n>`.
2. Parse: runs `python3 scripts/pit-parse.py <out>` (parser contract
   quoted in the script header, same as `flash-a71-boot.sh`):
   success prints `BOOT raw_token=<tok> parsed_int=<value>` + BOOT
   line(s), exit 0; absent/unreadable prints `BOOT-SIZE-NOT-FOUND`,
   exit 2. Parser performs NO multiplication. On parser rc2 the
   script prints the parser output verbatim, then `PIT-STOP rc2`,
   exit 2. On rc0 it quotes `BOOT_bytes=parsed_int*4096=<n>`
   (`BOOT_bytes = parsed_int × 4096`), extracting `parsed_int` only —
   identical gate logic to `flash-a71-boot.sh`.
3. Size gate: `BOOT_bytes ≥ img size` →
   `PIT-GO BOOT_bytes=<n> img=<n>`, exit 0; else
   `PIT-STOP-TOO-SMALL BOOT_bytes=<n> img=<n>`, exit 3.
4. Heimdall failure: missing / rc!=0 / no output (new_size=0) →
   `PIT-STOP-HEIMDALL rc=<n> out=<FILE> old_size=<n> new_size=<n>`,
   exit 4. The redirect creates/truncates the dump file first, so
   the file is still written for diagnosis in every failure case.
   NEVER auto-flashes: the script contains no flash invocation
   (harness static-checks `flash --BOOT` absent).

Extra guard (not in tests a–d): img missing/unstatable after a
passing parse → `PIT-STOP-IMG-MISSING ...`, exit 3.

### Parser-accepted format (source: `scripts/pit-parse.py`)

Format source is the parser itself + upstream shape recorded in
`BISECT-PROTOCOL.md` Stage 1 (`--- Entry #N ---` boundary,
`Partition Block Count:` before `Partition Name:`; real heimdall
v2.2.2 binary strings confirmed there). Parser rules that accept
the stub (b) payload: Pass 1 exact name-field match
(`Partition Name: BOOT`, whole token, `BOOT_0`/bootloader excluded);
if no large-int (≥1000) follows on the name line, it takes a
labelled `Partition Block Count:` line in the following lines until
the next Entry/Name, else a labelled count earlier in the same
Entry block (backward search). Labelled counts accept any value.
Stub (b) payload (67 B):

```text
--- Entry #1 ---
Partition Block Count: 16384
Partition Name: BOOT
```

## 2. Stub tests a–d (actual outputs, fake heimdall in scratch PATH)

Driver: `scripts/test-pitcapture1.py` (see §4). Manual pre-harness
runs of the same stubs produced these verbatim lines; the harness
re-runs a–d live and asserts the same rcs/tokens (logs §4).

test (a) — stub prints junk 389B-like (exact live-dump bytes:
`Heimdall v2.2.2` … `ERROR: Protocol initialisation failed!`), rc0,
out pre-seeded 111 B:

```text
pit_capture out=tmp/phase-pitcapture1/cap-a.txt old_size=111 new_size=389 heimdall_rc=0
BOOT-SIZE-NOT-FOUND
BOOT-SIZE-NOT-FOUND
PIT-STOP rc2
rc=2
```

test (b) — stub prints minimal valid PIT above (BOOT block count
16384, rc0) against real `out/Mu-a71-boot-bisect.img` (1517568 B):

```text
pit_capture out=tmp/phase-pitcapture1/cap-b.txt old_size=0 new_size=67 heimdall_rc=0
BOOT raw_token=16384 parsed_int=16384
BOOT line: Partition Name: BOOT
BOOT size_line: Partition Block Count: 16384
BOOT_bytes=parsed_int*4096=67108864
PIT-GO BOOT_bytes=67108864 img=1517568
rc=0
```

test (c) — heimdall absent: PATH = scratch `bin-absent/` dir empty
of heimdall (symlinks to `python3 stat mkdir dirname sed head`
only, `/usr/bin` excluded so real `/usr/bin/heimdall` is
unresolved):

```text
pit_capture out=tmp/phase-pitcapture1/cap-c.txt old_size=0 new_size=61 heimdall_rc=127
PIT-STOP-HEIMDALL rc=127 out=tmp/phase-pitcapture1/cap-c.txt old_size=0 new_size=61
rc=4
```

Dump file still written (bash `command not found` diagnostic;
manual run new_size=61, harness run new_size=96 — path-length
dependent, both > 0).

test (d) — stub rc1, empty output:

```text
pit_capture out=tmp/phase-pitcapture1/cap-d.txt old_size=0 new_size=0 heimdall_rc=1
PIT-STOP-HEIMDALL rc=1 out=tmp/phase-pitcapture1/cap-d.txt old_size=0 new_size=0
rc=4
```

Dump file still written (empty).

Extra manual check (spec step 3, not in a–d): stub BOOT count 100 →
`BOOT_bytes=parsed_int*4096=409600`, `PIT-STOP-TOO-SMALL
BOOT_bytes=409600 img=1517568`, rc=3.

## 3. LIVE section (read-only, redirect-authorized)

Log: `logs/phase-pitcapture1-live.log`. No flash, no device writes.

- Before: `tmp/phase-flash-pit.txt size=389`,
  sha256 `5288ab756353bcacc01b8d3742390ae637891cf1d8bca3cc30c094cf6784b45b`.
- `timeout 30 heimdall detect` → `ERROR: Failed to detect
  compatible download-mode device.`, `detect_rc=1`.
- Verdict token: NOT-IN-DOWNLOAD. Per live-attempt rules
  (detect rc!=0): `scripts/capture-pit.sh` was NOT run live
  (capture rc: not run — detect gate), and
  `tmp/phase-flash-pit.txt` was NOT overwritten with a failure log;
  the 389B junk is kept as-is.
- After: `tmp/phase-flash-pit.txt size=389`, sha256
  `5288ab756353bcacc01b8d3742390ae637891cf1d8bca3cc30c094cf6784b45b`
  (unchanged).
- Parse: `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` →
  stdout+stderr `BOOT-SIZE-NOT-FOUND`, `live-parse-rc=2`. No
  `parsed_int`, `BOOT_bytes` unknown.
- PIT verdict: STOP for bisect 1517568 B and STOP for boot12
  1564672 B (`out/Mu-a71-boot12.img` / `out/Mu-a71-boot12-fd12.img`,
  both 1564672 B) — unknown BOOT size cannot clear either img.
  (Stub test (b) arithmetic `16384 × 4096 = 67108864` is a stub
  value, must be replaced by a measured same-session dump before
  any GO; measured-dump-governs.)

Disclosure: during manual stub setup one scratch-path probe ran
real `heimdall print-pit` to a scratch file (rc1, same
device-absent error); read-only, scratch deleted, live dump
untouched. All other heimdall runs in tests a–d were scratch stubs.

## 4. Harness / seed / cleanup

- `scripts/test-pitcapture1.py` (stdlib only, `nice -n 10` ≤60s):
  static checks (no flash invocation, PATH-resolved print-pit,
  defaults, gate tokens) + LIVE stub tests (a)–(d) in scratch with
  fake heimdall (a: junk 389B exit rc2 `PIT-STOP rc2`; b: valid
  16384 → `PIT-GO BOOT_bytes=67108864 img=1517568` rc0; c: absent
  PATH dir → `PIT-STOP-HEIMDALL rc=127` rc4, dump written; d: rc1
  empty → `PIT-STOP-HEIMDALL rc=1` rc4) + live-state assert:
  parses the existing live dump (no heimdall run in harness) and
  asserts its parser rc equals audit `live-parse-rc=2`; on the
  NOT-IN-DOWNLOAD path asserts junk rc2 `BOOT-SIZE-NOT-FOUND`,
  size=389, sha token match. Scratch `tmp/phase-pitcapture1/`
  self-cleaned every exit.
- Seed `--seed`: flips `67108864` → `67108865` in a scratch copy of
  this audit; audit-token asserts on the copy must FAIL rc1
  (expected), production audit untouched (sha-checked).
- Logs: `logs/phase-pitcapture1-live.log`,
  `logs/phase-pitcapture1-harness.log` (PASS rc0),
  `logs/phase-pitcapture1-seed.log` (FAIL rc1 expected), plus
  post-cleanup reruns `logs/phase-pitcapture1-harness-postclean.log`,
  `logs/phase-pitcapture1-seed-postclean.log` and
  `logs/phase-pitcapture1-cleanup.log` (scratch absent).

## 5. Next Download-mode session — exact usage (2 commands)

Precondition: phone in Download Mode, same session, USB connected.
Run from project root. Step 1 captures a FRESH same-session dump
(always overwrites `tmp/phase-flash-pit.txt`, prints old/new sizes)
and applies the PIT-GO/STOP gate for the bisect image; only proceed
to step 2 on `PIT-GO` (exit 0). Step 2 is the sanctioned flash
script in its default dry-run mode (prints the exact heimdall
command, executes nothing):

```bash
bash scripts/capture-pit.sh
bash scripts/flash-a71-boot.sh out/Mu-a71-boot-bisect.img
```

Deliverables only: this audit (`PITCAPTURE1-AUDIT.md`),
`scripts/capture-pit.sh`, `scripts/test-pitcapture1.py`,
`logs/phase-pitcapture1-*.log`.
