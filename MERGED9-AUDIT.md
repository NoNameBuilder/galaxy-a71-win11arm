# MERGED9 audit — `patches/merged8-fixes.patch` integrated as merged9

Lane MERGED9: real integration (not another report). LIGHT only: NO EMULATION/QEMU, NO EDK2 build. Python stdlib only, `nice -n 10`, ≤60s/run. Scratch only `tmp/phase-merged9/`, cleaned and verified absent (§6). Merged8 originals never modified.

DIFF_HUNKS 3
AML_DIFF_CHANGED_LINES 18
AML_DIFF_HUNKS 4
AML_DIFF_DELETIONS 15
AML_DIFF_ADDITIONS 3
AML_EXTRA_DIFFS 0
**Verdict: merged9 created in `acpi/merged9/`, patch applied rc0, diff = exactly the 3 ACCFIX1 fixes (3 deletions, 0 additions). Checker on merged9: rc0 `SUMMARY pass=74 fail=0 warn=38` / `RESULT PASS` (equals ACCFIX1 patched 74/0/38; merged8 before was 74/0/45). AML compiled rc0: 16327B sha256 `801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc` — identical to ACCFIX1 patched regen. AML-level disassembly proof (§4A): only header (length/checksum/filename) + D1/D2/D3 regions differ, extra diffs 0.**

## 1. Files created (exact paths)

Project naming pattern (merged6/7/8 all `acpi/mergedN/a71-mergedN.dsl`, only `.dsl` present in those folders; no `.aml` in `acpi/merged8/` on disk):

| File | Size | sha256 |
|---|---|---|
| `acpi/merged8/a71-merged8.dsl` (source, untouched) | 161791 | `4109e684e25d4f231651739b20a1c625d8bd8737fc03b4eb548eb0c7f4aba4d4` |
| `acpi/merged9/a71-merged9.dsl` (new) | 161533 | `c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b` |
| `acpi/merged9/a71-merged9.aml` (new, compiled §4) | 16327 | `801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc` |
| `MERGED9-AUDIT.md` (this file) | — | — |
| `scripts/test-merged9.py` (harness §5) | — | — |
| `logs/phase-merged9-*.log` | — | patch, DSL diff, iasl (merged9 + merged8-regen + dis8/dis9), AML disdiff, checker (.dsl + .aml), harness, seed, cleanup |

Method (patch paths in `patches/merged8-fixes.patch` sha256 `4ad0b0854ee54999d592e3ee5471dfb8af6059220fbc60e374a47e619b61872f` name `a/acpi/merged8/a71-merged8.dsl`, so applied to a scratch staged copy at that path, then installed under the merged9 name — content identical either way, fallback exact-line-edit NOT needed):

```
cp acpi/merged8/a71-merged8.dsl tmp/phase-merged9/tree/acpi/merged8/a71-merged8.dsl
patch -p1 -d tmp/phase-merged9/tree -i patches/merged8-fixes.patch   # rc0, logs/phase-merged9-patch.log
cp tmp/phase-merged9/tree/acpi/merged8/a71-merged8.dsl acpi/merged9/a71-merged9.dsl
```

## 2. Diff merged8 vs merged9 — exactly 3 hunks, 3 deletions, 0 additions (`logs/phase-merged9-diff.log`, python `difflib` assert hunks==3)

```diff
@@ -1495,7 +1495,6 @@
                     Memory32Fixed (ReadWrite, 0x18800000, 0x00800000)
-                    Memory32Fixed (ReadWrite, 0x0C250000, 0x00000010)
                     Memory32Fixed (ReadWrite, 0x9A700000, 0x00180000)
@@ -2953,7 +2952,6 @@
                 Memory32Fixed (ReadWrite, 0x06064000, 0x00015000)
-                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, ) { 0x000000C7 }
             })
@@ -3013,7 +3011,6 @@
                 Memory32Fixed (ReadWrite, 0x09600000, 0x00050000)
-                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, ) { 0x00000266 }
             })
```

D1 LLC IRQ614 deletion (`{ 0x00000266 }`), D2 BAME IRQ199 deletion (`{ 0x000000C7 }`), D3 QWLN `0x0C250000` window deletion — per ACCFIX1-AUDIT.md §1–2. No other DSL change.

## 3. Checker (invocation replicated from ACCFIX1 §3 / `scripts/test-accfix1.py`: positional DSL arg, `scripts/check-acpi.py:703-716`)

`nice -n 10 python3 scripts/check-acpi.py acpi/merged9/a71-merged9.dsl` → **rc0 `SUMMARY pass=74 fail=0 warn=38` `RESULT PASS`** (`logs/phase-merged9-checker.log`). Actual equals ACCFIX1 patched expectation exactly.

## 4. AML (iasl present: `/usr/bin/iasl`, ASL+ version 20251212)

In scratch: `nice -n 10 iasl -vw 6035 -p a71-merged9 a71-merged9.dsl` → **rc0, `acpi/merged9/a71-merged9.aml` 16327B sha256 `801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc`** (`logs/phase-merged9-iasl.log`). `-vw 6035` = same suppression checker/ACCFIX1 use (pre-existing TAS256X Error 6035, unrelated, untouched). Size+sha match ACCFIX1 patched regen (16357→16327B vs merged8). Scratch AML copy removed at cleanup; final copy in `acpi/merged9/`.

## 4A. AML-PROOF — disassembly diff (only the 3 fixes changed AML bytes)

No `merged8.aml` exists on disk in `acpi/merged8/` (only `.dsl`), so the merged8 side was regenerated in scratch from the untouched `acpi/merged8/a71-merged8.dsl`: `iasl -vw 6035 -p a71-merged8 a71-merged8.dsl` rc0 → 16357B sha256 `76b4f20fedc3b950a08fdddec544acc7397a7f6a841b3471f7a0dcd66dc9e68b`, exactly ACCFIX1's recorded shipped merged8 AML — identity chain for the 8-side. Merged9 side is the delivered `acpi/merged9/a71-merged9.aml` (§4). Both disassembled in scratch with `iasl -d` (rc0 both, `logs/phase-merged9-iasl-dis8.log`, `logs/phase-merged9-iasl-dis9.log`; regen log `logs/phase-merged9-iasl-merged8-regen.log`), then python `difflib` diff of the disassemblies (`logs/phase-merged9-aml-disdiff.log`): 4861 vs 4849 lines, **AML_DIFF_HUNKS 4, AML_DIFF_DELETIONS 15, AML_DIFF_ADDITIONS 3, AML_DIFF_CHANGED_LINES 18**. Every changed line is accounted for below; **AML_EXTRA_DIFFS 0** (any unclassified diff line would be a named FAIL — none found).

| Hunk | Region | merged8 disassembly lines (deleted, `-`) | merged9 disassembly lines (added, `+` / kept) | Classification |
|---|---|---|---|---|
| 1 `@@ -5,13 +5,13 @@` | disassembler header comment | `Disassembly of a71-merged8.aml`; `Length 0x00003FE5 (16357)`; `Checksum 0x03` | `Disassembly of a71-merged9.aml`; `Length 0x00003FC7 (16327)`; `Checksum 0x71` | filename artifact + table Length/Checksum (see byte table below) — not a device diff |
| 2 `@@ -2012,10 +2012,6 @@` | QWLN `_CRS` | `)`; `Memory32Fixed (ReadWrite,`; `0x0C250000, // Address Base`; `0x00000010, // Address Length` (4 lines) | kept: `0x18800000/0x00800000` and `0x9A700000/0x00180000` windows | **D3** QWLN window2 deletion. The leading `- )` is `difflib` alignment: disassembler emits one `)` per `Memory32Fixed`, removing the middle entry deletes its 4-line entry |
| 3 `@@ -4311,10 +4307,6 @@` | BAME `_CRS` | `Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )`; `{`; `0x000000C7,`; `}` (4 lines) | kept: `Memory32Fixed … 0x06064000/0x00015000` | **D2** BAME IRQ199 deletion |
| 4 `@@ -4399,10 +4391,6 @@` | LLC `_CRS` | `Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, )`; `{`; `0x00000266,`; `}` (4 lines) | kept: `Memory32Fixed … 0x09600000/0x00050000` | **D1** LLC IRQ614 deletion |

Resource regions: 12 deleted lines (4 per fix) + 0 added. Header region: 3 deleted / 3 added. 12+3=15 deletions, 3 additions, 18 changed lines total.

Header byte diff (ACPI table header, `iasl` recomputes Length+Checksum on compile, same `-vw 6035` invocation as §4):

| Offset | Field | merged8.aml | merged9.aml |
|---|---|---|---|
| 0–3 | Signature | `DSDT` | `DSDT` (unchanged) |
| 4–7 | Length (LE u32) | `0x3FE5` = 16357 | `0x3FC7` = 16327 (−30 B = removed encodings) |
| 8 | Revision | `0x02` | `0x02` (unchanged) |
| 9 | Checksum | `0x03` | `0x71` (recomputed; both tables `sum(bytes) % 256 == 0`) |

All other header bytes (OEM ID `QCOMM `, OEM Table ID `SDM7150 `, OEM Revision, Creator ID/Revision — disassembly header lines) are identical in the diff (context lines only).

Checker on the `.aml` path: `scripts/check-acpi.py` main input is **DSL-only** — positional arg help `DSL path` (`:704`), input resolved/read as text (`:721-726`), then compiled as ASL source via `iasl -vw 6035 -p <td>/DSDT <input>` (`:797`); its only `.aml` disassembly is internal Moorea-table parsing (`:647-662`), not the main input. Run anyway for the record: `nice -n 10 python3 scripts/check-acpi.py acpi/merged9/a71-merged9.aml` → **rc1 `SUMMARY pass=4 fail=4 warn=2` `RESULT FAIL`** (`logs/phase-merged9-checker-aml.log`) — the expected artifact of feeding binary AML to a DSL checker, not a merged9 defect. The supported `.dsl` path remains rc0 74/0/38 (§3). Verdict AML-PROOF-UNAVAILABLE was NOT taken: iasl is present and both disassembly diff and header bytes above are live evidence, with the `.dsl` diff (§2) as corroboration.

## 5. Harness / seed

`scripts/test-merged9.py` (stdlib, `nice -n 10`, ≤60s): asserts merged8 untouched (sha vs ACCFIX1-recorded `4109e684…4d4` + spot tokens present), merged9 `.dsl` fix tokens absent/kept present + size/sha, merged9 `.aml` size/sha, DSL diff hunks==3 (3 del / 0 add), audit tokens (`DIFF_HUNKS 3`, `AML_DIFF_CHANGED_LINES 18`, `SUMMARY pass=74 fail=0 warn=38`, AML sha, D1/D2/D3), live AML proof (regen merged8 AML in scratch → sha `76b4f20f…68b`, disassemble both with `iasl -d`, python diff asserting changed-lines==18 / hunks==4 / 15 del / 3 add, every deleted line classified into header or D1/D2/D3, header checksum/length bytes as §4A), and live checker rc0 on merged9. Scratch `tmp/phase-merged9/` self-cleaned (including on failure paths).
- Normal: PASS rc0 (`logs/phase-merged9-harness.log`).
- Seed `--seed`: flips count tokens `AML_DIFF_CHANGED_LINES 18`→`19` (and `DIFF_HUNKS 3`→`4`) in tmp copy, token check FAIL rc1 (`logs/phase-merged9-seed.log`); post-cleanup rerun PASS + seed FAIL again (`logs/phase-merged9-harness-postclean.log`, `logs/phase-merged9-seed-postclean.log`), then scratch removal verified absent (`logs/phase-merged9-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

## 6. Cleanup / FD14 note

Scratch `tmp/phase-merged9/` removed and verified absent. Merged8 originals untouched (sha unchanged before/after, §1). No EDK2 build, no emulation.

FD14 note: merged9 replaces merged8 in the stack — switching the fd-build script default from `acpi/merged8/a71-merged8.dsl` to `acpi/merged9/a71-merged9.dsl` is the FD14SPEC lane's job. This lane did NOT edit any fd-build script.
