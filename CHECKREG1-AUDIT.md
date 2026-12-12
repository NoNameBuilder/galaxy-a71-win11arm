# CHECKREG1-AUDIT — timeout-cut regression vs every legit table on disk

VERDICT CHECKREG-CLEAR
check-acpi.py_sha256=84da746233aa66fc75d04f85edb9ff8c9c8b16ab21f37eb65079c9ded3de0a82
(unchanged, no checker edit; FUZZFIX9-AUDIT.md pin matches live sha256sum)
Caps: LIGHT only, no emulation/QEMU, no EDK2 build. Python stdlib only,
`nice -n 10`, per-run wall recorded (runner cap 60s, never hit). Scratch only
`tmp/phase-checkreg1/`, removed and verified absent (§5).

## 1. Timeout sites regressed (quoted, scripts/check-acpi.py)

- L661 (Moorea disassembly, was 120s → 10s, FUZZFIX9 §3):
  `r = subprocess.run([iasl, "-d", "-p", td + "/", str(aml)], capture_output=True, text=True, errors="replace", timeout=10)` (L660–661), guarded `except (OSError, subprocess.TimeoutExpired): continue` (L662–663).
- L745 (`.aml` input disassembly, was 60s → 4s, FUZZFIX9 §1):
  `r = subprocess.run([iasl_bin, "-d", "-p", aml_td + "/out", str(dsl_path)], capture_output=True, text=True, errors="replace", timeout=4)` (L744–745), guarded → clean `FAIL aml iasl -d failed to run on ...` rc1 (L746–748).
- L828 (§1 iasl compile, was 300s → 4s, FUZZFIX9 §2):
  `r = subprocess.run([iasl, "-vw", "6035", "-p", td + "/DSDT", str(compile_path)], capture_output=True, text=True, errors="replace", timeout=4)` (L827–828), guarded → clean `FAIL iasl iasl compile failed to run within 4s on ...` (L830–831).

CLI (L708, L717–718): single positional DSL-or-AML path; multi-table Moorea
only via `--moorea DIR` (default `tmp/phase-acpi-check/.../Moorea`, absent on
disk → normal runs emit `WARN moorea Moorea dir absent ...`, L661 not reached).
There are no moorea `.dsl` files on disk to run individually; the on-disk
Moorea set is `acpi/moorea-fixed/` (7 `.aml`, below), exercised via `--moorea`.

## 2. Inputs on disk (presence + size, live)

| Path | Present | Size B | sha256 |
|---|---|---|---|
| `acpi/merged6/a71-merged6.dsl` | yes | 150023 | `428b5937c2ab305560e42d3512bdaffc411da2c9237eb7b1d0cfca12c3b142f8` |
| `acpi/merged7/a71-merged7.dsl` | yes | 155793 | `315e300a32274bef2fd99cb8179890c2b3933fb4822915fd4f827ea54e514f8c` |
| `acpi/merged8/a71-merged8.dsl` | yes | 161791 | `4109e684e25d4f231651739b20a1c625d8bd8737fc03b4eb548eb0c7f4aba4d4` |
| `acpi/merged9/a71-merged9.dsl` | yes | 161533 | `c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b` |
| `acpi/merged9/a71-merged9.aml` | yes | 16327 | `801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc` |
| `acpi/merged6/a71-merged6.aml`, `merged7/*.aml`, `merged8/*.aml` | **no** | — | — |
| `acpi/moorea-fixed/*.aml` | yes (7) | IORT 1921, APIC 724, PPTT 414, DBG2 348, FACP 276, GTDT 156, FACS 64 | — |

iasl: `ASL+ Optimizing Compiler/Disassembler version 20251212` (`/usr/bin/iasl`).

## 3. Live checker runs (`nice -n 10 python3 scripts/check-acpi.py <in>`, timed)

| Input | rc | Counts | Wall s | Log |
|---|---|---|---|---|
| merged6.dsl | 0 | `SUMMARY pass=74 fail=0 warn=45` | 1.672 | `logs/phase-checkreg1-merged6dsl.log` |
| merged7.dsl | 0 | `SUMMARY pass=74 fail=0 warn=45` | 1.839 | `logs/phase-checkreg1-merged7dsl.log` |
| merged8.dsl | 0 | `SUMMARY pass=74 fail=0 warn=45` | 1.588 | `logs/phase-checkreg1-merged8dsl.log` |
| merged9.dsl | 0 | `SUMMARY pass=74 fail=0 warn=38` | 1.511 | `logs/phase-checkreg1-merged9dsl.log` |
| merged9.aml #1 | 0 | `SUMMARY pass=74 fail=0 warn=38` | 1.701 | `logs/phase-checkreg1-merged9aml.log` |
| merged9.aml #2 | 0 | `SUMMARY pass=74 fail=0 warn=38` | 1.680 | `logs/phase-checkreg1-merged9aml-2.log` |
| merged9.aml #3 | 0 | `SUMMARY pass=74 fail=0 warn=38` | 1.754 | `logs/phase-checkreg1-merged9aml-3.log` |
| merged9.dsl + `--moorea acpi/moorea-fixed` (7 Moorea `.aml` via L661) | 0 | `SUMMARY pass=74 fail=0 warn=47` | 1.469 | `logs/phase-checkreg1-moorea.log` |

8 checker runs, all rc0, counts exactly as expected (merged6/7/8 74/0/45,
merged9 DSL+AML 74/0/38); no timeout, no `FAIL ... failed to run`, no Traceback
in any run. Moorea run additionally: `WARN moorea no .dsl/.aml tables parsed`
(+9 warns vs 38) — see §4 note; still rc0, fail=0.

Tokens:
- max_wall_checker_s=1.839 (merged7.dsl, total wall incl. Python/DTS parsing outside any subprocess timeout)
- max_wall_merged9aml_s=1.754 (max of #1–#3)
- max_wall_site745_s=0.008
- max_wall_site828_s=0.022
- max_wall_site661_s=0.002

## 4. Headroom per timeout site

Per-site wall = direct `iasl` run with the checker's exact argv form for that
site (scratch `-p` prefixes only, sources untouched), `logs/phase-checkreg1-iasl-timing.log`:

| Site | Budget | Legit wall (max) | % of budget | Headroom | ≤50% of budget? |
|---|---|---|---|---|---|
| L745 `iasl -d` merged9.aml | 4s | 0.008s rc0 | 0.20% | 3.992s (500×) | yes (250× under the 2.0s line) |
| L828 `iasl -vw 6035` compile, merged6/7/8/9.dsl | 4s | 0.022s rc0 (merged8; 0.014–0.016 others) | 0.55% | 3.978s (182×) | yes |
| L661 `iasl -d` moorea-fixed ×7 (largest IORT.aml 1921B) | 10s each | 0.002s rc0 each | 0.02% | 9.998s (5000×) | yes |

Verdict basis: every legit table rc0, and every site's legit subprocess wall
≤0.55% of its budget (≤50% required) — CHECKREG-CLEAR, no timeout raise, no
checker edit. Even under the stricter (incorrect) reading comparing *total*
checker wall to a single 4s budget, max total 1.839s < 2.0s (50% line); the
1.5–1.8s totals are dominated by checker Python/DTS parsing, not by any timed
subprocess (which sum to ≤0.03s).

Non-timeout observation (named, not edited — different bug, out of lane scope):
the Moorea `--moorea` run parses 0 tables (`WARN moorea no .dsl/.aml tables
parsed`) because L660's trailing-slash prefix `td + "/"` makes iasl write a
hidden `<td>/.dsl` instead of `<stem>.dsl` (confirmed live in scratch;
pre-existing, noted in CHECKAML1-AUDIT.md §1 as untouched/out-of-scope).
L661's subprocess still ran legitimately (rc0, 0.002s/table above) and the
run is rc0/fail=0, so this is not a timeout false-fail; fixing it would be a
separate lane (it changes Moorea warn/pass counts).

## 5. Harness / seed / cleanup

`scripts/test-checkreg1.py` (stdlib): validates this audit's tokens + live
checker sha; checks per-run logs (rc/wall/SUMMARY); live re-measures merged9
`.dsl` and merged9 `.aml` once each (rc0, `74/0/38`, no Traceback, wall
printed vs audit `max_wall_merged9aml_s` token); scratch self-cleaned and
asserted absent.
- Normal: PASS rc0 (`logs/phase-checkreg1-harness.log`).
- Seed `--seed`: flips the `SUMMARY pass=74 fail=0 warn=38` count token in a
  tmp copy under `tmp/phase-checkreg1/` → FAIL rc1 (`logs/phase-checkreg1-seed.log`).
- Post-cleanup rerun PASS (`logs/phase-checkreg1-harness-postclean.log`),
  seed FAIL again post-cleanup (`logs/phase-checkreg1-seed-postclean.log`),
  scratch removal verified absent (`logs/phase-checkreg1-cleanup-final.log`).

No checker fix: CHECKREG-CLEAR proven above. No EDK2 build, no emulation.
