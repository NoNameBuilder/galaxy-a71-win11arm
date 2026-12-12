# FUZZ27-AUDIT — mutational fuzz of check-acpi.py AML path (fresh seed, pre-fix)

VERDICT FUZZ27-VIOLATIONS-FOUND (2 violation groups: BOMB-1, LINK-1; fixed in FUZZFIX27, see FUZZFIX27-AUDIT.md)
seed=20261239
check-acpi.py_sha256_start=c7033f547f950b272eccb1b36b7f212162e19aee07817ca74849b136bebd304f
check-acpi.py_sha256_end=0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000
(FUZZFIX20-updated checker at start: start sha = FUZZFIX20-AUDIT.md end sha; no mid-lane concurrent edit observed — sha rechecked before fix and at end above.)

## Caps / method

- PYTHON-ONLY, LIGHT, `nice -n 10`, no emulation/QEMU, no EDK2 build (iasl -d of scratch .aml copies only, checker normal op).
- Deterministic RNG seed 20261239 (`random.Random(20261239)`, generation upfront).
- Per-case timeout 5s (killpg SIGKILL = HANG violation). Oracle: ≤5s; rc ∈ {0,1}; NO Traceback; NO temp leak (TMPDIR=scratch/tmpdir snapshot per case); valid controls rc0 `SUMMARY pass=74 fail=0 warn=38` every 25th (default args).
- Mutants: `--dts min.dts --stock-dts off`; controls/symlink: default args. Runner (scratch, deleted): `tmp/phase-fuzzfix27/run_fuzz27.py`. Machine load ~30 during runs (concurrent lanes) — wall times inflated ~2x, noted where relevant.
- Wall guard 44s skips sacrificial body-flip tail (j>=60); skipped tail run separately (`logs/phase-fuzzfix27-tail-pre.log`).

## Targets

- checker start sha above (c7033f54…, FUZZFIX20 end). iasl: `ASL+ Optimizing Compiler/Disassembler version 20251212` (`/usr/bin/iasl`).
- seed `acpi/merged9/a71-merged9.aml` size=16327 sha256=`801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc` (sig `DSDT`, length field 16327 @4 LE, revision 2 @8, checksum 0x71 @9).
- AML branch pre-fix (L766–788): suffix test on resolved path; `tempfile.mkdtemp(prefix="check-acpi-aml-")` + `atexit.register(shutil.rmtree, ..., ignore_errors=True)`; `subprocess.run([iasl_bin,"-d","-p",aml_td+"/out",str(dsl_path)], capture_output=True, text=True, errors="replace", timeout=4)`; rc≠0/missing out.dsl → clean `FAIL aml …` rc1; `dis.read_text(errors="ignore")`. FUZZFIX9 guards (timeout=4, errors="replace") verified present.

## Coverage (pre-fix main sequence)

- planned_total=167 mutants=160 controls=7; launched=136 skipped_sacrificial=40 wall_loop=63.8s (load ~30); skipped body flips j=60..99 then run in tail log: launched=40 violations=0. Total pre-fix launches 176.
- kind_dist main: bodyflip 60, trunc 15, lenlie 11, control 7, hdrflip 6, parallel 5 pairs (10 launches, all rc0, no collision/leak), sigflip 4, cksum 3, append 3, revlie 2, repheader 2, bomb 2, bombdup/empty/hdronly/missing/dir/fifo/symlink/unreadable/upper/zero1m/rand1m 1 each.
- A: length lies (0,1,36,37,100,16326,16328,0x100000,0x7FFFFFFF,0x80000000,0xFFFFFFFF), checksum 0/0xFF/flip, sig flips ×4, revision 0/255, 6 header flips, truncations at 15 lengths (0..16326), empty, header-only-36 len-fixed, appends 1B/16B/32B-random, 100 body flips (random offsets 36..16326, xor).
- B: all-zero 1MiB, random 1MiB, repeated header chunks ×28 len-fixed, full AML ×2 len-fixed, dup-name bomb 20000, unique-name bombs 10000/16000 (main) + 17000/18000 (minimized), missing, dir-as-aml, fifo-as-aml, symlink-to-valid (default rc0 74/0/38), chmod000 copy, upper `.AML`.
- Controls at #26/#52/#79/#104/#130/#156/#170 (planned slots): all rc0 `SUMMARY pass=74 fail=0 warn=38` pre-fix.
- Main-sequence oracle: violations_total=0 (no hang/traceback/rc/temp-leak in the 176 launches). Violations below found by minimized probes (default-args bomb, symlink routing) outside the min-dts main sequence.

## Violations (2 groups) — verbatim, minimized

### BOMB-1: AML disasm-too-slow input finishes >5s (4s disasm budget + 2s §1 compile + scans)

Generator (simple): header `DSDT` + length=36+6n + rev2/cksum-fixed/QCOMM SDM7150 INTL, body = n× `NameOp(0x08)+NameSeg(unique base36 4-char)+ZeroOp(0x00)`. n=17000 → 102036B input, 374712B disassembly. iasl -d itself takes ~3.8s at n=17000 (superlinear name catalog; n=20000 measured 5.02s direct, n=50000 >20s) — just under the checker's 4s timeout, so disassembly succeeds and downstream §1 compile + DSL scans push total over 5s.

Minimized (logs/phase-fuzzfix27-minimize.log), default args:
1. `BOMB-1 bomb17000 default rc=1 dt=5.68 TB=False >5s=True` (repeat trials 5.74/5.82)
2. `BOMB-1 bomb18000 default rc=1 dt=6.10 TB=False >5s=True` (repeats 6.52/6.71)
3. n=16000 min-dts: dt=4.86 this run (4.76–5.48 across trials — load-sensitive near threshold; default-args reliably >5s).

Root cause: AML-branch `timeout=4` (L776 pre-fix) stacks with §1 iasl-compile `timeout=2` (FUZZFIX20) + DTS/DSL scans. Legit merged9 disasm wall 0.008s (CHECKREG1) — budget is ~500x legit need. rc stayed 1 clean (FAIL psub/pdc-irq on the name-only DSL), no Traceback, no leak — sole breach is the ≤5s oracle.

### LINK-1: `.aml` symlink to plain dir → Traceback (resolve() drops suffix, DSL read crashes)

1. `ln -s <scratch>/plaindir <scratch>/plaindirlink.aml` (target dir name has no `.aml` suffix).
2. Run checker on the symlink. Pre-fix: `dsl_path = Path(args.dsl).resolve()` → plain dir path; suffix≠`.aml` → DSL branch `dsl_path.read_text(errors="ignore")` (L790 pre-fix) raises `IsADirectoryError` uncaught → `Traceback (most recent call last): … line 1347 … line 790 …` rc1 dt=0.08 (minimize log TB=True).
3. Shared routing proven: user supplied a `.aml` path; only the resolved-target suffix was consulted. Same shape with symlink→fifo would block in DSL read (direct fifo-as-.dsl hang observed, out-of-lane DSL surface — not fixed here, see FUZZFIX27 scope note).

## Non-violations noted

- FIFO-1 (clean but slow): fifo-as-.aml pre-fix rc1 dt=4.10 `FAIL aml iasl -d failed to run … timed out after 4 seconds` — iasl blocks in open(fifo); oracle passed but 82% of budget burned. Same is_file guard as LINK-1 fixes (dt=0.08 post-fix).
- len0/append700 pre-fix: clean rc1 dt=4.38/4.11 via existing 4s timeout (FUZZ9 classes, no fresh hang >5s).
- iasl internal segfaults (bodyflip off16119 dt=1.19, off12849): checker clean rc1 `FAIL aml iasl -d could not disassemble … rc=-11`, no Traceback.
- Dir-as-.aml, missing, chmod000, truncations, zero/random 1MiB, repeated-header, dup-bomb: all clean rc1 ≤0.25s. Upper `.AML` valid rc0. Parallel pairs (5×2): all rc0, no temp collision (mkdtemp unique), final_tmpdir=[].
- Temp leaks: none in any non-killed run (atexit rmtree verified per case); killed-at-5s cases would leak by SIGKILL (FUZZ9 precedent, not counted).

## Limits

- Timing oracle is load-sensitive (load ~30): BOMB-1 min-dts dt straddles 5s; default-args dt=5.68–6.71 reliably >5s pre-fix and 2.09–2.13s post-fix.
- iasl 20251212 disasm cost on corrupt/large AML is version-specific. PYTHON-ONLY: process-level oracle only.
