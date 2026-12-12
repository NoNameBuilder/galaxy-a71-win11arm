# FUZZFIX27-AUDIT — fixes for FUZZ27 violations in check-acpi.py (AML branch only)

VERDICT FUZZFIX27-FIXED
seed=20261239
check-acpi.py_sha256_start=c7033f547f950b272eccb1b36b7f212162e19aee07817ca74849b136bebd304f
check-acpi.py_sha256_end=0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000
(start = FUZZFIX20-updated sha; 24ef4fed… superseded by FUZZFIX20. No mid-lane concurrent edit; sha rechecked pre-fix, post-fix, at end — identical end sha.)
logs=logs/phase-fuzzfix27-run.log logs/phase-fuzzfix27-tail-pre.log logs/phase-fuzzfix27-minimize.log logs/phase-fuzzfix27-minimize-post.log logs/phase-fuzzfix27-rerun.log logs/phase-fuzzfix27-baselines.log
(`git diff --stat`: +18/-2, 3 hunks, all inside the `.aml` input branch L766–798. `.dsl` branch untouched.)

## Fixes (scripts/check-acpi.py, AML branch only)

1. LINK-1 routing — L766: `aml_input` now also true when the user-supplied arg ends `.aml` (case-insensitive), not only the resolved path: `dsl_path.suffix.lower() == ".aml" or (args.dsl and Path(args.dsl).suffix.lower() == ".aml")`. Symlink `x.aml`→plain-dir/fifo now enters the AML branch instead of the DSL `read_text` crash/hang.
2. Regular-file + size guards (pre-tempdir, L772–782): `FAIL aml AML input not a regular file: …` rc1 when `not dsl_path.is_file()` (FIFO/dir/device — FIFO dt 4.10s→0.08s); stat OSError → clean `FAIL aml … cannot be stat'ed`; `aml_size > 4*1024*1024` → clean `FAIL aml AML input oversize (… > 4194304)`. Legit max on disk 16327B (250x headroom).
3. BOMB-1 budget — L789: AML `iasl -d` timeout 4→2 (`timeout=2`), `ponytail:` comment added. Legit disasm 0.008s (CHECKREG1) = 250x headroom; stacks under §1 compile timeout=2 (FUZZFIX20 precedent) within the 5s harness.
4. Disassembly size guard — L794–797: successful `out.dsl` >4MiB → clean `FAIL aml AML disassembly oversize (…)`, before read. Legit disassembly 169508B (24x headroom).
5. Verified unchanged: `errors="replace"` on AML subprocess (L789) — FUZZ9 TRACEBACK class stays fixed; temp cleanup via `atexit.register(shutil.rmtree, aml_td, ignore_errors=True)` (L784) — per-case TMPDIR leak checks in both runs: final_tmpdir=[].

## Rerun (same seed 20261239, same runner generation)

logs/phase-fuzzfix27-rerun.log: planned_total=167 launched=174 skipped_sacrificial=2 wall_loop=45.4s
rc_dist={'1': 95, '0': 79}
violations_total=0
VERDICT violations=0 CLEAN

- Former BOMB-1: bomb17000/18000 default dt=2.09/2.13 (pre 5.68/6.10), bomb16000 min dt=2.20 (logs/phase-fuzzfix27-minimize-post.log).
- LINK-1: symlink-to-plaindir rc1 dt=0.08 `FAIL aml AML input not a regular file`, no Traceback; symlink-to-valid default rc0 `SUMMARY pass=74 fail=0 warn=38`.
- FIFO: dt=0.10 instant regular-file FAIL. len0/append700: dt=2.17/2.13 clean timeout FAIL.
- Controls every 25th + parallel pairs: all rc0 74/0/38 (controls), pairs rc0/rc0, temp-residue none. Pre-fix total launches 176 (136 main + 40 tail) violations only via minimized BOMB-1/LINK-1 groups.

## Baselines preserved (logs/phase-fuzzfix27-baselines.log)

- merged9.aml default: rc0 SUMMARY pass=74 fail=0 warn=38
- merged9.dsl default: rc0 SUMMARY pass=74 fail=0 warn=38
- merged6/merged7/merged8.dsl default: rc0 SUMMARY pass=74 fail=0 warn=45 each
- Moorea explicit (acpi/moorea-fixed, parsed=7 tables, --moorea): rc0 SUMMARY pass=88 fail=0 warn=39
- merged9 .aml sha256=801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc size=16327 (unchanged)
- iasl: ASL+ Optimizing Compiler/Disassembler version 20251212

## Scope notes

- DSL branch byte-untouched (diff confines to AML branch + its routing condition). Direct `.dsl` fifo/dir inputs still hit the pre-existing DSL read (hang/traceback) — DSL lane surface, FUZZFIX20-lane territory, not this lane; only `.aml`-supplied paths rerouted here.
- Caps >4MiB are project-scale guards (repo max AML 16327B); raise if a legit table ever approaches them.
- Harness: scripts/test-fuzzfix27.py (live truncated-.aml clean rc1 ≤5s no Traceback + fifo instant + valid merged9.aml rc0 74/0/38 + TMPDIR residue assert; --seed flip FAIL rc1; post-cleanup PASS).
