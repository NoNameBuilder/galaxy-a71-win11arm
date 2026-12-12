# FLASHREHEARSE1-AUDIT — end-to-end BOOT flash-chain rehearsal (stubbed, dry-run)

Caps compliance: Python stdlib only (`scripts/rehearse-flash.py`,
`scripts/test-flashrehearse1.py`), subprocesses under `nice -n 10`, each
rehearsal run well under 60s, NO EMULATION/QEMU, NO builds, NO real heimdall
execution: a stub `heimdall` built in scratch `workdir/bin/` is FIRST in PATH
for every leg and logs every invocation (`CALL kind=<print-pit|detect|flash|other>
args=...`) to `workdir/stub.log`; stub `flash` is logged distinctively
(`kind=flash`, exits 99, prints `STUB-FLASH-CALLED`) and was never called —
**stub flash calls total = 0**. Scratch only `tmp/phase-flashrehearse1/`,
removed post-run and verified absent (`exists=False` in both harness logs;
final `ls` confirms). No `--execute` is ever passed, so the flash script's
dry-run default executes nothing by construction.

## Live shas (actual, lane start)

- `scripts/capture-pit.sh` =
  `549380df3cf77c5909463a4841ac230f739e6c3db5f7d40aba5730f4375d454b`
  — matches the expected post-FUZZFIX5 value exactly.
- `scripts/flash-a71-boot.sh` =
  `c4f85c21698e4d3ca6ae92434818d6f4a11687bbf17ad763644100991ae22f16`
- `scripts/pit-parse.py` =
  `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`
- `out/Mu-a71-boot15-fd15.img` =
  `d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed`,
  size 1564672 (read-only input; sha unchanged after every run).

## Contracts read (exact CLIs followed, none invented)

- `scripts/capture-pit.sh [--out FILE] [--img FILE]`: captures PATH-resolved
  `heimdall print-pit`, parses via `pit-parse.py`, applies
  `BOOT_bytes = parsed_int * 4096`; rc0 `PIT-GO`, rc2 `PIT-STOP` (parser),
  rc3 too-small/img-missing, rc4 heimdall failure.
- `scripts/flash-a71-boot.sh <boot.img> [--pit FILE] [--execute]
  [--allow-unknown-sha]`: dry-run default prints `heimdall flash --BOOT <img>`
  and executes NOTHING; PIT gate rc2 → refuse rc2; size gate rc1; known-sha
  gate rc1. Rehearsal calls it as `flash-a71-boot.sh <IMG> --pit <pit.txt>`
  (no `--execute`, no `--allow-unknown-sha`).
- `scripts/pit-parse.py` contract: success prints
  `BOOT raw_token=<tok> parsed_int=<value>` then BOOT line(s), exit 0;
  absent → `BOOT-SIZE-NOT-FOUND`, exit 2; parser does NO multiplication
  (`BOOT_bytes = parsed_int × 4096` in the scripts).

Known-sha table actually in `flash-a71-boot.sh` (14 entries; full expected
values in the script): bisect `c4ff708b…5fbcd5c82`, pristine `d6fb941a…20923be7`,
seclog `75bfa64c…dd979e3`, boot10 `ccc3478c…3a2abc032`, boot11 `592331d9…594d2db8e94c17`,
boot12 `81fbd008…581fcb6a274982e3e5`, boot12-fd12 `5b82dc20…d8ae5db15`,
**boot13-fd13 `704d003cf7feb28baba9137b7f0622a360a0791ba3faae7637764590a5b369be`**,
**boot14-fd14 `f648208b3a8d3ebebef13dc915da9d1ec3399240dd5b4e46d5c7421ddeb0cd51`**,
**boot15-fd15 `d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed`**
(the leg-3 image), memmaprev `731d8033…28077fe01d4`, r08rev `7518706f…3f1868bb`,
r11rev `cacbb7ad…038e110aab4b`, r09rev `10cd638f…f43b7699dd0d`.

## Stub

Built in `workdir/bin/heimdall` (bash, chmod 755) only if absent — a
pre-existing stub in the workdir is reused verbatim (seed mechanism, below);
a fresh workdir always gets the canonical stub. `print-pit` → canned valid
dump (298B) with one BOOT entry, `Block Count: 16384` (token occurs once);
`detect` → rc0; `flash` → distinctive log line + exit 99; anything else →
exit 99. `REHEARSAL-PASS` prints this run's stub deltas.

## Chain legs (actual rc / outputs / stub deltas, live run)

| leg | step | rc | actual output (key lines) | Δprint-pit | Δdetect | Δflash |
|-----|------|----|---------------------------|-----------|--------|--------|
| 1 | stub `detect` probe | 0 | stub rc0, `kind=detect` logged | 0 | 1 | 0 |
| 2 | `capture-pit.sh --out workdir/pit.txt --img <IMG>` (stub PATH-front) | 0 | `BOOT raw_token=16384 parsed_int=16384`; `BOOT_bytes=parsed_int*4096=67108864`; `PIT-GO BOOT_bytes=67108864 img=1564672` | 1 | 0 | 0 |
| 3 | `flash-a71-boot.sh <IMG> --pit workdir/pit.txt` (dry-run) | 0 | `sha_gate=KNOWN MATCH expected=d2966e8f…8f8eaed`; `heimdall flash --BOOT <IMG>` printed with IMG path; `dry-run: nothing executed` | 0 | 0 | 0 |
| 4 | junk PIT (389B text) → flash dry-run | 2 | `BOOT-SIZE-NOT-FOUND`; `REFUSE rc2: PIT gate failed (parser rc=2, BOOT size unknown)`; `STOP — do not flash.` (flash's actual wording; `PIT-STOP` is capture-pit's token) | 0 | 0 | 0 |
| 5 | flipped-byte copy `Mu-a71-boot15-fd15-flipped.img` (byte 0 XOR 0xFF, sha `727395c3…cdf7b2b70`) → flash dry-run | 1 | `REFUSE rc1: unknown sha (basename not in known table): Mu-a71-boot15-fd15-flipped.img sha256=727395c3… (use --allow-unknown-sha to override)` | 0 | 0 | 0 |

Final line: `REHEARSAL-PASS legs=5 stub_printpit=1 stub_detect=1 stub_flash=0
stub_other=0`. Leg 5 renames the copy (`-flipped` suffix, basename not in the
table), so its actual refusal is the script's literal `unknown sha` branch;
keeping the known basename would instead hit `sha mismatch` rc1 — both rc1,
stated here so the leg is not misread.

Refusal legs (harness default, outside the 5 chain legs): workdir outside
project `tmp/` → rc1 `REFUSE rc1: workdir must be under project tmp/ …`,
nothing created; missing `--img` → rc1 `REFUSE rc1: image not found: …`,
clean, no Traceback.

## Harness + seed

- `scripts/test-flashrehearse1.py` (default): live rehearsal in scratch →
  `REHEARSAL-PASS`, stub.log totals print-pit 1 / detect 1 / **flash 0**;
  outside-tmp refusal rc1; missing-img rc1 clean; img + rehearse script shas
  unchanged. **RESULT PASS, 16 checks**
  (`logs/phase-flashrehearse1-harness.log`; reproduced post-cleanup in
  `logs/phase-flashrehearse1-harness-postclean.log`, again PASS 16 checks).
- `--seed`: after a PASS live run, flips the single BOOT token
  `16384 → 16385` in the scratch stub copy (`workdir/bin/heimdall`) and
  reruns rehearsal on the **same** workdir. Mechanism: the rehearsal reuses a
  pre-existing stub verbatim (builds only if absent), so the seeded stub
  serves the flipped count → capture reports `BOOT_bytes=67112960`
  (= 16385×4096) → leg2 assertion (`BOOT_bytes=67108864`) fires →
  `REHEARSAL-FAIL leg2 …` **rc1** (harness `--seed` exits 1, expected);
  cumulative stub flash still 0
  (`logs/phase-flashrehearse1-seed.log`). Post-cleanup default run PASSes.
- Direct live rehearsal: `logs/phase-flashrehearse1-rehearsal.log` (rc0,
  `REHEARSAL-PASS`, stub flash 0).

## Limits

Stub ≠ device: canned PIT uses the invented fixture shape from
`scripts/test-pit.py` (no real `print-pit` sample exists in this repo, per
`pit-parse.py` docstring); `16384` is the contract's history value, not a
measured device partition. Dry-run never execs heimdall, so the real flash
upload path (`--execute` + `PITGO=1`) is deliberately untested here — the
stub's `kind=flash` exit-99 trap proves only that rehearsal never reaches it.
Leg 4's junk is a synthetic 389B failed-connection-style text, not a device
capture.

## Deliverables

`FLASHREHEARSE1-AUDIT.md` (this file), `scripts/rehearse-flash.py`,
`scripts/test-flashrehearse1.py`, `logs/phase-flashrehearse1-rehearsal.log`,
`logs/phase-flashrehearse1-harness.log`,
`logs/phase-flashrehearse1-seed.log`,
`logs/phase-flashrehearse1-harness-postclean.log`.
Scratch `tmp/phase-flashrehearse1/` removed and verified absent.
