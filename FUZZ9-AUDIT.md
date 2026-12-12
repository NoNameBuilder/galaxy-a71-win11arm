# FUZZ9-AUDIT — mutational fuzz of check-acpi.py `.aml` path (pre-fix)

VERDICT FUZZ9-VIOLATIONS-FOUND (8 violations: 4 hangs, 4 tracebacks; fixed in FUZZFIX9, see FUZZFIX9-AUDIT.md)

## Caps / method

- PYTHON-ONLY mutation fuzz, LIGHT, `nice -n 10`, no emulation/QEMU/Wine/unicorn/AFL/syzkaller, no builds (iasl disassembly only).
- Deterministic RNG seed 20261220 (`random.Random(20261220)`, generation fully upfront so pre/post-fix runs identical).
- Per-case harness timeout 5s (killpg SIGKILL on timeout = HANG violation). Oracle: terminate ≤5s, rc ∈ {0,1}, NO Traceback, temp-leak spot-check per case.
- Wall guard 44s: sacrificial fast-fail tail cases skipped after guard; full-pipeline group, hang case, and PATH batch never skipped.
- Mutants invoked with minimal scratch DTS (`--dts min.dts --stock-dts off`, FUZZ1 precedent); controls use default args.
- Runner (scratch, deleted at cleanup): `tmp/phase-fuzz9/run_fuzz9.py`. Logs: `logs/phase-fuzz9-run.log`.

## Targets

- checker `scripts/check-acpi.py` sha256 (pre-fix) = `b66dba1d50bfdf9751d57c2bb1ba4b5c1b570757e61108947c1a28589796744f`
- seed `acpi/merged9/a71-merged9.aml` size=16327 sha256=`801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc` (sig `DSDT`, length field 16327, revision 2 @8, checksum 0x71 @9)
- `acpi/merged9/a71-merged9.dsl` size=161533 sha256=`c7941fae…435b` (text-as-aml seed); `acpi/merged8/a71-merged8.dsl` size=161791 sha256=`4109e684…4d4`
- `acpi/merged8/a71-merged8.aml`: ABSENT on disk (merged8/ contains only the .dsl) — stated here per spec; merged8.dsl used as text-as-aml seed instead.
- iasl: `ASL+ Optimizing Compiler/Disassembler version 20251212` (`/usr/bin/iasl`). Legit `iasl -d` ~0.01s, legit compile ~0.07s.

## Coverage (pre-fix run)

- planned: mutations=127 controls=6 path_cases=11 planned_total=144
- launched=136 skipped_tail=8 wall_loop=45.2s; rc_dist={'1': 105, '0': 27, 'None': 4}
- kind_dist first run: garbage 12, trunc 41, hdrflip 12, lenlie 16, control 6, zerofill 3, textaml 5, siglie 4, sigflip 4, truncfixlen 2, extconfuse 3, bodyflip 6, cksumlie 1, bodymulti 2, zerospan 2, append 3, cksumflip 1, revlie 2, stubhang 1, noiasl 10
- Mutation classes: truncations (0..16326B), signature flips/lies, length-field lies (0,1,35,36,37,100,512,16325,16326,16328,0x100000,0x400024,0x7FFFFFFF,0x80000000,0xFFFFFFFE,0xFFFFFFFF), checksum byte flips/zero, revision 0/255, header byte flips, body single/8-byte flips, zero spans 100@1000/1000@5000, append garbage 1/16/700B, random garbage, zero-fill, text-as-.aml (plain text, merged9.dsl, merged8.dsl, oversize-int 4301/5000-digit DSL text), AML-bytes-as-.dsl/.bak, upper-case .AML, trunc-with-fixed-length-field.
- PATH batch: 10 no-iasl cases (empty stub PATH; inputs valid/trunc512/garbage57/cksumflip/bodyflip1000/append16/text/lenhuge/rev255/zero1024) all clean rc1 `FAIL aml iasl not found on PATH; cannot disassemble .aml input (install acpica-tools)`. In-run stub case was invalid (stub `sleep 30` not found on stub-only PATH → rc127 instant); a corrected stub (`exec /usr/bin/sleep 30`) demonstrated the real pre-fix hang separately (below).
- Controls: valid merged9.aml copy at cases #20/#40/#60/#80/#100/#120, all rc0 `SUMMARY pass=74 fail=0 warn=38` pre-fix (controls healthy; violations mutant-only).
- Checksum/revision lies and most body flips disassemble and flow through full pipeline (rc0 or clean rc1) — no violation. Oversize-int text-as-.aml clean rc1 (iasl -d rejects).

## Violations (8) — verbatim, minimized

### Group HANG-1: `iasl -d` loops on length-field lies / fixed-length truncation (checker timeout 60s > harness 5s)

Cases: #025 lenlie `length=0` (rc=None dt=5.06 HANG,TEMP-LEAKx1), #103 lenlie `length=512` (rc=None dt=5.03), #046 truncfixlen `trunc@12000 lenfield=12000` (rc=None dt=5.02; nondeterministic — sometimes segfaults rc=-11 fast, sometimes loops).

Minimized (#025, ≤10 steps):
1. Copy `acpi/merged9/a71-merged9.aml` (16327B).
2. Set length field at offset 4 to 0 (`struct.pack_into("<I", b, 4, 0)`); leave all other bytes.
3. Run: `nice -n 10 python3 scripts/check-acpi.py case025.aml --dts min.dts --stock-dts off`
4. Result pre-fix: no output past `INFO input aml=...`, harness kills at 5s (HANG). Direct `iasl -d` also >6s.
5. Mutant hex first 256B:
`4453445400000000027151434f4d4d2053444d373135302003000000494e544c121225201082fa035f53425f08505355420d5345433037313530000853564d4a0bffff5b824f0950455030085f4849440d51434f4d3134313900085f4349440d504e503044383000140b5f53554200a4505355421440065f435253000852425546114e040a4a89060011011a02000089060011011c02000089060011011b02000089060011011d0200008906000101250000008906000301a50100008906000101400000008906000101410000007900a45242554614084745505400a40108524f5354005b8244054142445f085f44455012060150455030085f4849440d5143`
Note: bytes shown are the shared merged9 prefix with the mutated length field at offset 4 (`00000000` above; #046 `e02e0000` = 12000, file truncated to 12000B).

### Group HANG-2: trailing garbage ≥64B beyond length field hangs `iasl -d`

Case: #084 append `append700B G` (rc=None dt=5.03 HANG,TEMP-LEAKx1).

Minimized (bracket steps recorded in log):
1. Copy merged9.aml; append 16B `G` → `iasl -d` rc0 dt=0.01 (no hang).
2. Append 64B `G` (length field unchanged 16327) → `iasl -d` TIMEOUT3 dt=3.02 (hang onset ≤64B).
3. Append 700B `G` → checker HANG at harness 5s pre-fix.
4. Mutation: append 700B 0x47 at offset 16327; len field unchanged 16327.
5. Mutant hex first 256B:
`44534454c73f0000027151434f4d4d2053444d373135302003000000494e544c121225201082fa035f53425f08505355420d5345433037313530000853564d4a0bffff5b824f0950455030085f4849440d51434f4d3134313900085f4349440d504e503044383000140b5f53554200a4505355421440065f435253000852425546114e040a4a89060011011a02000089060011011c02000089060011011b02000089060011011d0200008906000101250000008906000301a50100008906000101400000008906000101410000007900a45242554614084745505400a40108524f5354005b8244054142445f085f44455012060150455030085f4849440d5143`

### Group HANG-3 (contract): hanging `iasl` stub — checker internal timeout 60s

Pre-fix demo (corrected stub): PATH stub `iasl` = `#!/bin/sh\nexec /usr/bin/sleep 30`, valid merged9.aml, `timeout -k 1 6` → rc=124 (killed; checker still inside its 60s `iasl -d` timeout). Leak: `/tmp/check-acpi-aml-*` dir left behind on SIGKILL (atexit cleanup cannot run under SIGKILL — expected, not a checker fault; runner recorded + cleaned).

### Group TRACEBACK-1: non-UTF-8 `iasl` output crashes decode (no `errors=` guard)

Cases: #054 lenlie `length=36`, #055 `length=1`, #056 `length=35`, #115 `length=37` (all rc=1 dt≈0.1–0.2 tb=True viol=TRACEBACK).

Minimized (#054):
1. Copy merged9.aml; set length field offset 4 = 36.
2. Run checker (mutant args). Verbatim stderr head:
`Traceback (most recent call last): File "/home/signalss/galaxy-a71-win11arm/scripts/check-acpi.py", line 741, in main r = subprocess.run([iasl_bin, "-d", ...]) ... UnicodeDecodeError: 'utf-8' codec can't decode byte 0x82 in position 239: invalid start byte`
3. Root cause: `subprocess.run(..., text=True, timeout=60)` without `errors="replace"`; decode happens inside `communicate()` before the `except (OSError, TimeoutExpired)` handler can fire. rc was still 1 (unhandled exception exit) but oracle requires NO Traceback.
4. Mutant hex first 256B (length field `24000000`):
`4453445424000000027151434f4d4d2053444d373135302003000000494e544c121225201082fa035f53425f08505355420d5345433037313530000853564d4a0bffff5b824f0950455030085f4849440d51434f4d3134313900085f4349440d504e503044383000140b5f53554200a4505355421440065f435253000852425546114e040a4a89060011011a02000089060011011c02000089060011011b02000089060011011d0200008906000101250000008906000301a50100008906000101400000008906000101410000007900a45242554614084745505400a40108524f5354005b8244054142445f085f44455012060150455030085f4849440d5143`

### Non-violations noted

- TEMP-LEAK flags attach only to HANG cases (SIGKILL prevents atexit cleanup); no checker-write outside scratch temp observed otherwise (`SCRATCH-SPOT` before/after confined to scratch; temp_new=0 after runner cleanup).
- rc contract held (only 0/1/None-on-harness-kill). No rc∉{0,1} cases.

## Limits

- iasl version 20251212; `iasl -d` behavior on corrupt length/trailing garbage is version-specific (loop vs segfault nondeterminism observed on #046).
- Wall guard skipped 8 sacrificial fast-tail cases pre-fix; all violation-class cases launched.
- PYTHON-ONLY: no coverage/AST instrumentation; oracle is process-level (hang/rc/traceback/leak) only.
