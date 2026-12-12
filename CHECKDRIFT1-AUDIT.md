# CHECKDRIFT1-AUDIT — ACPI checker count drift (16/0/255 vs 77/0/42)

Lane CHECKDRIFT1. Bugless priority, no fix this lane. LIGHT: no builds, no device/flash, no QEMU/network. Python stdlib read/grep + read-only checker runs only (checker compiles its input in its own tempdir; repo trees untouched, hash-spot unchanged). Scratch only `tmp/phase-checkdrift1/`, removed and verified absent (§6).

Verdict: CHECKDRIFT-EXPLAINED. The three numbers are `SUMMARY pass=<PASS-emit count> fail=<FAIL-emit count> warn=<WARN-emit count>`. 77/0/42 (FD18SPEC1 expectation) was produced by the same script family against a DTS input set that included `/home/signalss/a71-mainline/linux-mainline/.../sm7150.dtsi` + `sm7150-samsung-a71.dts`. That tree is absent now, so the script's `exists()`-filtered default DTS list collapses to the overlay-r07 file alone (`reg_bases=245 spi=193` -> `reg_bases=66 spi=0`), and almost every DTS-match PASS becomes a WARN. Patched-vs-baseline delta under today's inputs is exactly the gpu-v2 patch: +7 `addr-unmatched` WARN (7 new Memory32Fixed) +1 `irq-unmatched` WARN (new Interrupt 0x14C) = +8 warn, pass/fail unchanged. G5 fail=0/rc0 holds in both eras; only the pass/warn counts drifted.

## 1. Checker script (live)

- Path: `scripts/check-acpi.py`
- Live sha256: `0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000`
- Size: 63925 bytes, 1368 lines.
- Invocation (FD18SPEC1 §G5, GMU harness form; FD18BUILD1 §ACPI used same form on scratch patched DSL and repo baseline DSL, logs `logs/phase-fd18build1-checker.log` / `logs/phase-fd18build1-checker-baseline.log`): `nice -n 10 python3 scripts/check-acpi.py <patched scratch DSL>` — positional DSL only, all other inputs auto-defaulted.
- Note on script version: the checker sha has changed across lanes (ACCFIX1-era pin `6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057`, ACCFIX1-AUDIT.md:10; later pins `24ef4fed…`, now `0212bd01…`). The drift below is fully explained by the DTS input collapse (§2) with the current script; a script-change contribution is not separately quantifiable while the linux-mainline tree is absent, and is not needed to explain the magnitude (category arithmetic closes exactly, §3).

## 2. What the three numbers mean (script lines)

- `:56` `counts = {"PASS": 0, "FAIL": 0, "WARN": 0}`
- `:59-61` `def emit(status, check, msg): counts[status] += 1; print(f"{status} {check} {msg}")` — every check result line increments exactly one counter.
- `:1355` `print(f"SUMMARY pass={counts['PASS']} fail={counts['FAIL']} warn={counts['WARN']}")`
- `:1356-1358` `bad = counts["FAIL"] > 0 or (args.strict and counts["WARN"] > 0)`; `RESULT PASS/FAIL`; return 1 iff bad. So rc0 <=> fail=0 (without `--strict`, `:750`). WARN never fails the gate; PASS count is whatever matched.

Categories emitting into the counters (current script, line refs): `iasl` PASS/WARN/FAIL `:890-897` (compile errors FAIL, warnings FAIL, remarks WARN); `duplicate` `:902-904`; `overlap`/`overlap-reserved`/`reserved-ok` `:933-957` (reserved-ok PASS requires a parsed DT reserved-memory node, `:944/:947`); `addr-dts` PASS exact reg base `:963`, WARN inside-range-not-base `:965`; `addr-unmatched` WARN `:967`; `irq-unmatched` WARN per DSL Interrupt not in DTS `:981`; `pdc-irq` PASS `:1000` / WARN no pdc-ranges `:988`; `irq-trigger` PASS `:1090` / WARN SKIP unmapped `:1036/:1045`; `cls-format` `:1104`; `irq-complete` PASS `:1291` / WARN SKIP `:1226/:1240/:1271`; `psub` `:1297-1306`; `moorea*` `:1308-1353` (absent default Moorea dir = single WARN `:1353`).

Auto-default inputs (the drift mechanism):

- `:716-720` `default_dts(root)`: candidates are `linux-mainline/.../qcom/sm7150.dtsi`, `sm7150-samsung-a71.dts`, `sm7150-samsung-a715f.dts`, then linux-android overlay-r07; returns `[p for p in cands if p.exists()]`.
- `:723-734` `default_stock_dts(root)`: linux-android `sdmmagpie*.dtsi` (still present today, 502 nodes — same as old logs).
- `:740-746` arg help: `--dts` default "auto-located mainline + overlay r07"; `:748-749` `--moorea` default `tmp/phase-acpi-check/.../Moorea` (absent in both eras: old and new logs both end with the single `WARN moorea Moorea dir absent`, not a cause).
- Live today: `/home/signalss/a71-mainline/linux-mainline/` does not exist (`ls` fails; only `linux-android` remains under `a71-mainline/`), so `default_dts` returns overlay-r07 only.

## 3. Arithmetic

### 3a. Old era (merged9 baseline 74/0/38, gpu-v2 77/0/42) vs today (baseline 16/0/247, patched 16/0/255)

Old logs (`logs/phase-merged9-checker.log`, `logs/phase-gmuoverlap1-v2.log`) INFO: 3 DTS inputs (sm7150.dtsi + sm7150-samsung-a71.dts + overlay-r07), `reg_bases=245 spi=193`, `pdc_ranges=[(0,480,94),...]`, `nodes=2092 with_irqs=89`, `reserved_nodes=30`; stock-dts 502 nodes (same today). Today logs INFO: 1 DTS input (overlay-r07 only), `reg_bases=66 spi=0 ppi=[]`, `pdc_ranges=[]`, `nodes=1217 with_irqs=17`, `reserved_nodes=10`.

Per-category counts recomputed from the stored logs (old baseline -> today baseline):

| category | old 74/0/38 | today 16/0/247 | delta | mechanism (script line) |
|---|---|---|---|---|
| addr-dts PASS | 28 | 3 | -25 | exact-base match needs mainline reg bases (`:963`); 245->66 bases |
| addr-dts WARN | 2 | 0 | -2 | inside-range cases gone with the tree |
| addr-unmatched WARN | 7 | 34 | +27 | no reg base in collapsed pool (`:967`) |
| irq-complete PASS | 19 | 8 | -11 | stock-dts still supplies 8 (`:1291`); mainline-mapped devices now SKIP (`:1226/:1240`) |
| irq-complete WARN | 11 | 22 | +11 | same SKIPs |
| irq-trigger PASS | 17 | 0 | -17 | PASS needs MMIO-mapped DT node (`:1090`); tree gone -> SKIP WARN (`:1036`) |
| irq-trigger WARN | 13 | 30 | +17 | |
| irq-unmatched WARN | 2 | 157 | +155 | spi pool 193 -> 0; log line `WARN irq-dts 0/157 DSL Interrupt() numbers matched in DTS` (`:981`) |
| pdc-irq PASS | 3 | 0 | -3 | pdc_ranges empty (`:988` WARN x1) |
| pdc-irq WARN | 0 | 1 | +1 | |
| reserved-ok PASS | 2 | 0 | -2 | DT reserved nodes 30 -> 10, QWLN/QSM exact/inside matches gone (`:944/:947`) |
| all other categories | identical | identical | 0 | iasl 1P/1W, duplicate 1P, overlap 1P, cls-format 1P, psub 1P, moorea 1W, irq-dts 1W |

Closure: PASS delta -25-11-17-3-2 = -58 (74 -> 16 ✓). WARN delta -2+27+11+17+155+1 = +209 (38 -> 247 ✓). FAIL 0 both eras ✓.

Old-era gpu-v2 delta (same script/DTS inputs, GMUOVERLAP1): baseline 74/0/38 -> v2 77/0/42 = PASS +3 (addr-dts PASS 28 -> 31: the 3 split-GMU fragments exact-match mainline reg bases), WARN +4 (addr-dts WARN +3, addr-unmatched +1), FAIL 0. Source: GMUOVERLAP1-AUDIT.md:11 `pass=77 fail=0 warn=42 RESULT PASS`, :57 `Baseline merged9: ... checker 74/0/38`, :62 v2 row `77/0/42 PASS`; FD18SPEC1-AUDIT.md:110-116 carries these into the G5 gate (`expect exactly 77/0/42, rc0`, invocation `nice -n 10 python3 scripts/check-acpi.py <patched scratch DSL>`). MERGED9-AUDIT.md:11/:55 is the 74/0/38 origin (`SUMMARY pass=74 fail=0 warn=38`, equals ACCFIX1 patched; merged8 before was 74/0/45). So 77/0/42 is a same-checker-family, different-DTS-input-set expectation — not a different checker: FD18BUILD1:59 records it as "baseline also 16/0/247 today vs GMU-era 74/0/38".

### 3b. Today patched vs baseline: +8 warn (16/0/255 vs 16/0/247)

gpu-v2 patch (`patches/merged10-gpu0-crs-v2.patch`, `@@ -1036,6 +1036,14 @@`, +8/-0) adds inside GPU0 `_CRS`: 7x Memory32Fixed (KGSL `0x05000000+0x3F010`, GMU fragments `0x05060000+0x2D000`, `0x0508EC00+0x1200`, `0x05099000+0x6000`, PDC `0x0B290000+0xFFFF`, RSCC `0x05090000+0x9000`, GPUCC `0x0508D000+0x1C00`) + 1x Interrupt `{0x0000014C}` (ACPI-332, SPI 300). Under today's collapsed DTS pools none match, so (FD18 logs, category recount):

- `addr-unmatched` WARN 34 -> 41 (+7): MON0 lines 1039, 1041-1046 `NOT found in any DTS reg base` (`:967`).
- `irq-unmatched` WARN 157 -> 158 (+1): `MON0 line1040 ACPI-332 (SPI 300) not in any DTS interrupts/interrupts-extended` (`:981`); summary line becomes `0/158`.
- GPU0 `irq-trigger`/`irq-complete` SKIP lines change text (`ACPI=[115]` -> `ACPI=[115, 332]`, MMIO list grows) but stay 1 WARN each — no count change.
- `overlap` stays PASS (`0 overlaps among 44 Memory32Fixed`, was 37: +7 windows, still non-overlapping) — the substantive gpu-v2 property (no GMU/GPUCC/RSCC overlap, rechecked by `cls-format` PASS on GPU0) is preserved.
- Net: pass 16 -> 16, fail 0 -> 0, warn 247 -> 255 (+8). FD18BUILD1:58 verbatim: "patched-vs-baseline delta is +8 warn, 0 pass/fail change except GPU0 cls-format PASS preserved (GMU tokens present in both)". FD18BUILD1:56-57 actuals: patched `SUMMARY pass=16 fail=0 warn=255` rc0, baseline `SUMMARY pass=16 fail=0 warn=247` rc0. FD18PREP1-AUDIT.md:46-50 G5 note records the same verbatim ("G5 FAIL counts only ... checker drift, fail=0 preserved").

## 4. Live invocation spot (this lane, read-only, ≤45s/run)

Patched DSL from FD18BUILD1 scratch (`tmp/phase-fd18build1/`) no longer exists (scratch deleted, verified absent this lane). Material to reconstruct it byte-identically is host-side: repo baseline DSL + gpu-v2 patch. Reconstructed in scratch only (`tmp/phase-checkdrift1/tree/acpi/merged9/a71-merged9.dsl`, patch rc0), sha256 `92f0bd22941d82b1e6e20f59ace960b432609541d88c1961c02658ec7298abd4` — identical to FD18BUILD1:53 recorded patched sha. Repo DSL untouched (`c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b`, size 161533).

Live results today (`logs/phase-checkdrift1-live-baseline.log`, `logs/phase-checkdrift1-live-patched.log`, `logs/phase-checkdrift1-patch.log`):

- Baseline: `nice -n 10 timeout 40 python3 scripts/check-acpi.py acpi/merged9/a71-merged9.dsl` -> rc0, `SUMMARY pass=16 fail=0 warn=247`, `RESULT PASS`. INFO confirms collapsed inputs: overlay-r07 only, `reg_bases=66 spi=0`, `pdc_ranges=[]`, `nodes=1217 with_irqs=17`, stock-dts present.
- Patched (reconstructed): same invocation on scratch patched DSL -> rc0, `SUMMARY pass=16 fail=0 warn=255`, `RESULT PASS`; MON0 addr-unmatched lines 1039/1041-1046 + irq-unmatched ACPI-332 present as in FD18 log.

Both live runs reproduce FD18BUILD1 actuals exactly. NO-RUN items: no `--moorea` variant run (FD18BUILD1:58 already records 35/7/276 rc1 with scratch Moorea — worse, not spec form); no AML-input run (checker DSL/AML path `:739/:766` not needed; patched AML not material host-side outside the FD18 img).

## 5. Harness

`scripts/test-checkdrift1.py` (stdlib only, text re-reads, no checker/iasl run inside):

- Asserts live checker sha256/size/lines; script lines 56/59-61/716-720/1355-1358 tokens; linux-mainline tree absent; FD18BUILD1 tokens (`pass=16 fail=0 warn=255`, baseline `warn=247`, patched DSL sha `92f0bd…`); FD18SPEC1 G5 derivation tokens (74/0/38, 77/0/42); GMUOVERLAP1 baseline/v2 tokens; category arithmetic recomputed from stored FD18 + merged9 + GMU logs (deltas in §3); this audit's tokens.
- Seed `--seed`: flips `warn=255` -> `warn=254` in a scratch copy of this audit under `tmp/phase-checkdrift1/seed/`; token check FAILs, rc1; scratch removed by the seed run itself.
- Results: normal PASS rc0 (`logs/phase-checkdrift1-harness.log`), seed FAIL rc1 (`logs/phase-checkdrift1-seed.log`), post-cleanup PASS rc0 (`logs/phase-checkdrift1-harness-postclean.log`).

## 6. Cleanup / hash spot

Scratch `tmp/phase-checkdrift1/` (reconstructed patched DSL tree only; live logs written to `logs/phase-checkdrift1-*.log`) removed; verified absent (post-cleanup harness PASS needs no scratch). Hash spot before/after: `scripts/check-acpi.py` and `acpi/merged9/a71-merged9.dsl` shas unchanged (values §1/§4). No fix applied anywhere (bugless priority): restoring counts would require restoring `/home/signalss/a71-mainline/linux-mainline/` DTS tree or pinning `--dts` inputs explicitly — out of scope this lane.

## Verdict

CHECKDRIFT-EXPLAINED. Category meanings: pass/fail/warn = counts of PASS/FAIL/WARN emit lines (`check-acpi.py:56/:59-61/:1355`). Arithmetic: today baseline 16/0/247 = old 74/0/38 with mainline-DTS matches converted to WARN (-58 pass, +209 warn, category table §3a); patched +8 warn = 7 new Memory32Fixed `addr-unmatched` + 1 new Interrupt `irq-unmatched` (§3b). Spec 77/0/42 source: GMUOVERLAP1 v2 run under the full sm7150 DTS set, carried into FD18SPEC1 G5 — same checker family, different (now-absent) DTS input set. fail=0/rc0 preserved in every run, old and new.
