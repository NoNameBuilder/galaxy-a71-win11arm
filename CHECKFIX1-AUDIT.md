# CHECKFIX1-AUDIT — Moorea 0-parsed trailing-slash bug fix

VERDICT CHECKFIX1-FIXED
check-acpi.py_sha256=24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433
supersedes check-acpi.py_sha256=84da746233aa66fc75d04f85edb9ff8c9c8b16ab21f37eb65079c9ded3de0a82
Caps: LIGHT only, no emulation/QEMU, no EDK2 build. Python stdlib only,
`nice -n 10`, per-run ≤60s (never hit). Scratch only `tmp/phase-checkfix1/`,
removed and verified absent (§5).

Warning on delta context (CHECKREG1): its `moorea-fixed via merged9.dsl
74/0/47` baseline is the *buggy* count (0 Moorea tables parsed, 9 missing-table
WARNs + 1 no-parsed WARN over the 38-warn merged9.dsl base). It is not a
post-fix target; post-fix Moorea count is 88/0/39 (§3).

## 1. Repro (before fix) — all user dir forms break, not only trailing slash

CHECKREG1-AUDIT.md §3 last row / `logs/phase-checkreg1-moorea.log` ran
`--moorea .../acpi/moorea-fixed` (no user trailing slash) → rc0
`SUMMARY pass=74 fail=0 warn=47`, `WARN moorea no .dsl/.aml tables parsed`.
CHECKREG1 §4 (L82–86) named the cause: L660 trailing-slash prefix `td + "/"`
makes iasl write hidden `<td>/.dsl`. Live repro below confirms user-arg form
is irrelevant: internal prefix always ends in `/`.

Checker consumed Moorea layout (actual, on disk): explicit
`acpi/moorea-fixed/` = 7 `.aml` (APIC 724B, DBG2 348B, FACP 276B, FACS 64B,
GTDT 156B, IORT 1921B, PPTT 414B); default `tmp/phase-acpi-check/Silicium-ACPI/
Silicon/Qualcomm/Moorea` (L728–729 pre-fix) absent on disk. `moorea_tables`:
`<mdir>/Decompiled/*.dsl` if present (L650–652), else sorted `<mdir>/*.aml`
disassembled via iasl (L653–667). `Path(args.moorea)` / `Path(mdir)` already
normalize user trailing/double/`./` for `exists()`/`glob()`.

| Form (`--moorea` arg) | Before rc | Before parsed | Before SUMMARY | Wall s | Log |
|---|---|---|---|---|---|
| abs-noslash `/…/acpi/moorea-fixed` | 0 | 0 | `SUMMARY pass=74 fail=0 warn=47` | 2.000 | `logs/phase-checkfix1-before-abs-noslash.log` |
| abs-slash `/…/acpi/moorea-fixed/` | 0 | 0 | `SUMMARY pass=74 fail=0 warn=47` | 1.454 | `logs/phase-checkfix1-before-abs-slash.log` |
| `./` prefix `./acpi/moorea-fixed` | 0 | 0 | `SUMMARY pass=74 fail=0 warn=47` | 1.592 | `logs/phase-checkfix1-before-dot-rel.log` |
| relative `acpi/moorea-fixed` | 0 | 0 | `SUMMARY pass=74 fail=0 warn=47` | 1.716 | `logs/phase-checkfix1-before-rel-noslash.log` |
| double-slash `acpi//moorea-fixed` | 0 | 0 | `SUMMARY pass=74 fail=0 warn=47` | 1.951 | `logs/phase-checkfix1-before-rel-doubleslash.log` |
| `./`+slash `./acpi/moorea-fixed/` | 0 | 0 | `SUMMARY pass=74 fail=0 warn=47` | 1.898 | `logs/phase-checkfix1-before-dot-rel-slash.log` |

parsed = count of `PASS moorea-table … addrs=` lines
(`parsed_pass_moorea_table=0` in every before log; each also has
`no .dsl/.aml tables parsed`, rc0, no Traceback).

Direct iasl proof (scratch, `logs/phase-checkfix1-before-iasl-{trailslash,stem}.log`):
`-p <td>/` rc0 → files `['.dsl']`; `-p <td>/APIC` rc0 → files `['APIC.dsl']`.

### Root cause (pre-fix lines quoted)

- L660–661: `r = subprocess.run([iasl, "-d", "-p", td + "/", str(aml)], … timeout=10)`
- L664: `dsl = Path(td) / (aml.stem + ".dsl")`; L665 gates on `dsl.exists()`

iasl `-p` is an output *prefix*, not a directory: other sites pass a stem
(`aml_td + "/out"` → `out.dsl` L744/L749; `td + "/DSDT"` L827). `td + "/"`
has empty stem → iasl writes hidden `<td>/.dsl` (overwritten per table),
never `<stem>.dsl` → `out={}` → §7 only WARN, rc0. Silent success on 0 parsed.

## 2. Fix (2 sites, no other behavior change)

Prefix normalization at consumption site (match checker style of L744/L827):

```diff
-                r = subprocess.run([iasl, "-d", "-p", td + "/", str(aml)],
+                r = subprocess.run([iasl, "-d", "-p", td + "/" + aml.stem, str(aml)],
                                    capture_output=True, text=True, errors="replace", timeout=10)
```

Guard — ADDED, explicit-only:

```diff
         tables = moorea_tables(moorea_dir, iasl)
-        if not tables:
+        if not tables and moorea_explicit:
+            emit("FAIL", "moorea-parsed-0", f"no .dsl/.aml tables parsed in {moorea_dir} (--moorea explicit)")
+        elif not tables:
             emit("WARN", "moorea", f"no .dsl/.aml tables parsed in {moorea_dir}")
```

(L660 stem, L661 `timeout=10`; guard L1266–1269 post-fix.)

Guard decision + contract change, quoted: old code emitted
`WARN moorea no .dsl/.aml tables parsed in {moorea_dir}` and returned rc0
(absent `--strict`) even for an explicit empty/unparseable dir. New code:
explicit `--moorea` (pre-fix L727 `moorea_explicit = args.moorea is not None`)
with 0 parsed → `FAIL moorea-parsed-0 …` rc1. Justification: mirrors existing
explicit-vs-default split in same block — explicit not-found is FAIL
`--moorea dir not found` (L1263) vs default-absent WARN (L1306). Scope is
explicit-only deliberately: default-absent stays WARN rc0 (baselines §3
unchanged), and a default dir that merely exists-but-empty also stays WARN;
only a user-asserted `--moorea DIR` now fails when it asserts nothing parsed.
Missing-table WARNs still emit after the FAIL (flow unchanged).

## 3. Verify (after fix)

All broken forms now parse == no-slash count: parsed=7, rc0,
`SUMMARY pass=88 fail=0 warn=39` for abs-noslash (1.790s), abs-slash (2.020s),
`./` (1.924s), relative (2.123s), double-slash (1.876s), `./`+slash (1.908s)
— `logs/phase-checkfix1-after-{abs-noslash,abs-slash,dot-rel,rel-noslash,
rel-doubleslash,dot-rel-slash}.log`. Delta vs before 74/0/47: +7
`PASS moorea-table` +7 `PASS moorea-namepath` (DBG2×2, IORT×5) = +14 pass;
−1 no-parsed WARN −7 missing WARNs (9→2: CSRT, MCFG absent on disk) = −8 warn.

Baselines unchanged (no `--moorea`; `logs/phase-checkfix1-verify-*.log`):

| Input | rc | SUMMARY | Wall s |
|---|---|---|---|
| merged9.dsl | 0 | `SUMMARY pass=74 fail=0 warn=38` | 1.708 |
| merged9.aml | 0 | `SUMMARY pass=74 fail=0 warn=38` | 1.947 |
| merged6.dsl | 0 | `SUMMARY pass=74 fail=0 warn=45` | 1.528 |
| merged7.dsl | 0 | `SUMMARY pass=74 fail=0 warn=45` | 1.763 |
| merged8.dsl | 0 | `SUMMARY pass=74 fail=0 warn=45` | 1.687 |

Timeout sites intact (FUZZFIX9, do not regress): L660–661 Moorea `timeout=10`;
L744–745 `.aml` disasm `-p aml_td + "/out"` `timeout=4`; L827–828 compile
`-p td + "/DSDT"` `timeout=4`. Timing spot: merged9.aml total checker wall
1.947s and repeat 1.589s (`verify-merged9aml{,-timing2}.log`), both <4s, rc0.

Class guards re-checked:

- Empty explicit dir → rc1 `FAIL moorea-parsed-0 no .dsl/.aml tables parsed
  in …/empty-moorea (--moorea explicit)`, `SUMMARY pass=74 fail=1 warn=46`,
  1.732s, no Traceback (`verify-empty-moorea-explicit.log`).
- Garbage `.aml` input → rc1 wall 0.086s `FAIL aml iasl -d could not disassemble AML input rc=255: Binary file does not contain a valid standard ACPI table`, no Traceback (`verify-garbage-aml.log`).
- FUZZ1 minimized (4371B, acpi#40 hex from FUZZ1-AUDIT.md) → rc1 wall 1.311s
  `FAIL dsl-int ? line1 Interrupt() oversize/invalid integer (4301 digits)
  skipped`, no Traceback (`verify-fuzz1-oversize.log`).

## 4. Harness / seed / cleanup

`scripts/test-checkfix1.py` (stdlib): validates audit tokens + live checker
sha; live trailing-slash Moorea run (`--moorea …/acpi/moorea-fixed/`)
parsed-count>0 (`PASS moorea-table` ==7) rc0 `88/0/39`; live merged9.dsl rc0
`74/0/38`; scratch self-cleaned and asserted absent.
- Normal: PASS rc0 (`logs/phase-checkfix1-harness.log`).
- Seed `--seed`: flips `SUMMARY pass=88 fail=0 warn=39` token in tmp copy
  under `tmp/phase-checkfix1/` → FAIL rc1 (`logs/phase-checkfix1-seed.log`).
- Post-cleanup rerun PASS (`logs/phase-checkfix1-harness-postclean.log`),
  seed FAIL again post-cleanup (`logs/phase-checkfix1-seed-postclean.log`),
  scratch removal verified absent (`logs/phase-checkfix1-cleanup-final.log`).

Tokens: parsed_before=0 parsed_after=7
max_wall_merged9aml_s=1.947 new_sha256=24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433
