# CHECKMOOREA1-AUDIT — sweep every Moorea .dsl set on disk, explicit-Moorea mode

VERDICT MOOREA-CLEAR
check-acpi.py_sha256=24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433
(unchanged; live sha matches CHECKFIX1-AUDIT.md pin, no checker edit — §4)
Caps: LIGHT only, no emulation/QEMU, no EDK2 build (checker iasl ops normal).
Python stdlib only, `nice -n 10`, per-run ≤60s (max 1.794s, never hit).
Scratch only `tmp/phase-checkmoorea1/`, removed and verified absent (§6).

Scope rule: project `acpi/` only (python `os.walk`) + any dir CHECKFIX1 used
(`acpi/moorea-fixed`, default `tmp/phase-acpi-check/.../Moorea`). `vendor/`
excluded per lane instruction. Corroboration: moorea/silicium-named dirs at
depth ≤3 excluding `vendor/`,`tmp/`,`.git` = only `./acpi/moorea-fixed`;
`Decompiled` dirs under `acpi/` = 0 (`logs/phase-checkmoorea1-inventory.log`).

## 1. Dir inventory (os.walk acpi/) + what checker mode accepts

Checker Moorea consumption (`scripts/check-acpi.py` L648–667, `--moorea` L717,
§7 L1261–1306): explicit flag is `--moorea DIR` (space form, `args.moorea is
not None` = explicit, L727); positional is the DSDT/AML input. `moorea_tables`:
`<mdir>/Decompiled/*.dsl` if present non-empty (L650–652), else sorted
`<mdir>/*.aml` disassembled via iasl `-p td + "/" + aml.stem` (L653–667, the
CHECKFIX1 L660 stem fix). Top-level `*.dsl` in `<mdir>` is NOT consumed.
EXPECTED_MOOREA_TABLES = FACP, APIC, IORT, GTDT, PPTT, CSRT, MCFG, DBG2, FACS.

| Dir | Top `*.aml` | Top `*.dsl` | AML+DSL bytes | Checker `--moorea` accepts? |
|---|---|---|---|---|
| `acpi/` | 0 | 11 (a71.dsl 22165B + 10 extra-*.dsl) | 54675 | no consumable files → explicit guard (§4) |
| `acpi/merged6` | 0 | 1 (150023B) | 150023 | no → guard |
| `acpi/merged7` | 0 | 1 (155793B) | 155793 | no → guard |
| `acpi/merged8` | 0 | 1 (161791B) | 161791 | no → guard |
| `acpi/merged9` | 1 (a71-merged9.aml 16327B) | 1 (161533B) | 177860 | yes, `.aml` glob (sig A71-MERGED9, not a Moorea sig) |
| `acpi/moorea-fixed` | 7 (APIC 724, DBG2 348, FACP 276, FACS 64, GTDT 156, IORT 1921, PPTT 414) | 0 | 3903 | yes, genuine Moorea set (7 expected sigs) |

CHECKFIX1 default dir absent on disk (`exists=False`, inventory log).
Only one genuine Moorea set exists on disk: `acpi/moorea-fixed`. No
`Decompiled/*.dsl` Moorea set exists anywhere under `acpi/`. All 6 candidate
dirs swept explicitly anyway (§2).

## 2. Per-dir runs (exact argv form, positional constant)

`nice -n 10 python3 scripts/check-acpi.py acpi/merged9/a71-merged9.dsl --moorea <DIR>`
(parsed = count of `PASS moorea-table ` lines; full stdout in per-dir logs)

| Dir | rc | Parsed | SUMMARY | Wall s | Log |
|---|---|---|---|---|---|
| `acpi` | 1 | 0 | `SUMMARY pass=74 fail=1 warn=46` | 1.477 | `logs/phase-checkmoorea1-acpi.log` |
| `acpi/merged6` | 1 | 0 | `SUMMARY pass=74 fail=1 warn=46` | 1.546 | `logs/phase-checkmoorea1-merged6.log` |
| `acpi/merged7` | 1 | 0 | `SUMMARY pass=74 fail=1 warn=46` | 1.637 | `logs/phase-checkmoorea1-merged7.log` |
| `acpi/merged8` | 1 | 0 | `SUMMARY pass=74 fail=1 warn=46` | 1.594 | `logs/phase-checkmoorea1-merged8.log` |
| `acpi/merged9` | 0 | 1 | `SUMMARY pass=75 fail=0 warn=46` | 1.704 | `logs/phase-checkmoorea1-merged9.log` |
| `acpi/moorea-fixed` | 0 | 7 | `SUMMARY pass=88 fail=0 warn=39` | 1.644 | `logs/phase-checkmoorea1-moorea-fixed.log` |
| scratch empty (neg. control) | 1 | 0 | `SUMMARY pass=74 fail=1 warn=46` | 1.794 | `logs/phase-checkmoorea1-empty-control.log` |

moorea-fixed detail (verbatim from log): `PASS moorea-table APIC addrs=9
dsl=0 dts=9 unmatched=0 reserved_hits=0`, DBG2/FACP/FACS/GTDT/IORT/PPTT all
`reserved_hits=0`, plus 7 `PASS moorea-namepath` (DBG2 \_SB.UARD, \_SB.URS0;
IORT \_SB.GPU0, \_SB.SDC2, \_SB.UFS0, \_SB.URS0, \_SB.URS0.USB0). Only warns
in §7: `WARN moorea-table CSRT missing…`, `WARN moorea-table MCFG
missing…` (known absent on disk, CHECKFIX1 §3). Baseline spot (§5): no
`--moorea`, `SUMMARY pass=74 fail=0 warn=38` rc0 still.

## 3. Parsed vs files reconciliation

| Dir | Checker-consumable files | Parsed | Raw top `*.dsl` | Delta named |
|---|---|---|---|---|
| `acpi` | 0 (0 Decompiled-dsl + 0 aml) | 0 | 11 | parsed == consumable; 11 top `.dsl` ignored by design (L650–654) |
| `acpi/merged6` | 0 | 0 | 1 | same; single DSDT `.dsl` ignored |
| `acpi/merged7` | 0 | 0 | 1 | same |
| `acpi/merged8` | 0 | 0 | 1 | same |
| `acpi/merged9` | 1 aml | 1 | 1 | parsed == aml files; top `.dsl` ignored (parsed source is the `.aml`, sig A71-MERGED9) |
| `acpi/moorea-fixed` | 7 aml | 7 | 0 | parsed == files, no delta |
| scratch empty | 0 | 0 | 0 | parsed == files |

## 4. Fails analysis (fail>0 discrimination, no edit)

First (only) FAIL line per fail>0 run, verbatim:

- `FAIL moorea-parsed-0 no .dsl/.aml tables parsed in acpi (--moorea explicit)`
- `FAIL moorea-parsed-0 no .dsl/.aml tables parsed in acpi/merged6 (--moorea explicit)` (merged7/merged8 identical modulo dir)
- `FAIL moorea-parsed-0 no .dsl/.aml tables parsed in tmp/phase-checkmoorea1/empty-moorea (--moorea explicit)` (negative control, expected)

Discrimination: checker guard-by-design, NOT ACPI defect, NOT checker bug.
L1266–1269 (CHECKFIX1): explicit `--moorea` with 0 parsed → FAIL rc1. The
four dirs have no checker-consumable Moorea files (no `Decompiled/*.dsl`,
no top `*.aml`); their top-level `.dsl` are A71 DSDT/single-table files,
not Moorea common-table sets, and L650–654 never promised to consume
top-level `.dsl` (contract unchanged since CHECKREG1/CHECKFIX1). Passing
them as `--moorea` is misuse of the mode; guard correctly refuses silent
0-parsed success — exactly the CHECKFIX1 contract. Empty control proves
guard fires independent of dir contents. No false-positive on valid Moorea
syntax: the genuine Moorea set parses 7/7 files rc0 fail=0. No other FAIL
lines in any run; no Traceback in any run (grep count 0, all logs).
merged9-as-Moorea rc0 is generic `.aml` acceptance (parsed sig not in
EXPECTED set → 9 missing WARNs, by design), not a Moorea-clean bill for
that dir. Verdict basis: sole genuine Moorea set MOOREA-CLEAR; non-Moorea
guard FAILs named above, no checker fix in this lane, sha unchanged
24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433.

## 5. Baseline spot (default mode unaffected)

`nice -n 10 python3 scripts/check-acpi.py acpi/merged9/a71-merged9.dsl`
(no `--moorea`) → rc0, `SUMMARY pass=74 fail=0 warn=38`, 1.560s,
`logs/phase-checkmoorea1-baseline-merged9dsl.log`. Matches CHECKFIX1
74/0/38 baseline; default-absent Moorea dir stays WARN rc0.

## 6. Harness / seed / cleanup

`scripts/test-checkmoorea1.py` (stdlib): validates this audit's tokens +
live checker sha + per-dir log needles; live re-run of smallest (only
genuine) Moorea dir `acpi/moorea-fixed` asserting parsed-count token
(parsed=7, rc0, `SUMMARY pass=88 fail=0 warn=39`); live empty-dir guard
rc1 `FAIL moorea-parsed-0` in scratch; scratch self-cleaned and asserted
absent.
- Normal: PASS rc0 (`logs/phase-checkmoorea1-harness.log`).
- Seed `--seed`: flips `SUMMARY pass=88 fail=0 warn=39` count token in tmp
  copy under `tmp/phase-checkmoorea1/` → FAIL rc1
  (`logs/phase-checkmoorea1-seed.log`).
- Post-cleanup rerun PASS (`logs/phase-checkmoorea1-harness-postclean.log`),
  seed FAIL again post-cleanup (`logs/phase-checkmoorea1-seed-postclean.log`),
  scratch removal verified absent (`logs/phase-checkmoorea1-cleanup-final.log`).

Tokens: dirs_swept=6 parsed_moorea_fixed=7 parsed_merged9dir=1
parsed_acpi=0 parsed_merged6=0 parsed_merged7=0 parsed_merged8=0 parsed_empty=0
max_wall_s=1.794 new_sha256=24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433
