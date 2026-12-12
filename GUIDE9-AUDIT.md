# GUIDE9 audit — BISECT-PROTOCOL.md memmaprev (B) + seclog (A1) branches

Lane GUIDE9. Host-only docs edit: only `BISECT-PROTOCOL.md` edited,
plus this audit, `scripts/test-guide9.py`, `logs/phase-guide9-*.log`.
No device ops, no git ops. Scratch only `tmp/phase-guide9/` (seed
copy, self-removed; absent at end, verified below).

Inputs (snapshot-or-absent, stated each):

| Input | State |
|---|---|
| `MEMMAPFD-AUDIT.md` | PRESENT — memmaprev img 1564672 B sha `731d8033…fe01d4`, FD `266fd748…3702` 3145728 B, 82 descriptors (vs 89/71), R08/R09/R11 steps 206–208 omitted, heap-fix deviation |
| `SECLOGFD-AUDIT.md` | PRESENT (landed mid-lane, update integrated) — seclog img 1542144 B sha `75bfa64c…979e3`, FD `79db0073…95818ed` 3145728 B, step 1b seclog-restore after windows-acpi, glyph inner 0 vs canon 43 |
| `SECLOG-AUDIT.md` | PRESENT — photo warning: GCD lines vanish ≠ not reached, sec_log readout required |
| `acpi/HANGSYNTH2-AUDIT.md` | PRESENT — DT-10 FULLREV leaf, R12/R14OFF backups |
| `acpi/HANGSYNTH3-AUDIT.md` | PRESENT — tree unchanged DT-01..DT-14, DT-07 `FD2S-SECL` leaf; its snapshot marked seclog img ABSENT (superseded by SECLOGFD landing) |
| `out/Mu-a71-boot-memmaprev.img` | PRESENT — live sha/size re-verified by harness |
| `out/Mu-a71-boot-seclog.img` | PRESENT — live sha/size re-verified by harness |

## Edit mapping (BISECT-PROTOCOL.md only)

| Brief edit | Protocol location | Content |
|---|---|---|
| 1. Artifacts row memmaprev | Artifacts table stage 2-B row + detail paragraph + `sha256sum` line | 1564672 B, sha `731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4` verbatim, 82 descriptors (71+R12 net +11; windows11 89 — R08+R09+R11 omitted, steps 206–208) |
| 2. Stage 3 outcome-B branch | `### Stage 3 outcome-B branch — memmaprev (FULLREV…)` + table rows (B1)/(B2) | Exact `heimdall flash --BOOT out/Mu-a71-boot-memmaprev.img` from project root, photo-all-lines step; (B1) passes → memmap delta R08/R09/R11 joint cause confirmed, next single-revert splits spec; (B2) same hang → cause in R12/R14 or later-stack, pointer `acpi/HANGSYNTH2-AUDIT.md` DT-10 (`FD12-MM-R12OFF`/`FD12-MM-R14OFF`); deviation wording: heap-fix/heap2 literal impossible once R08+R09+R11 omitted, pristine descriptor `{"DXE Heap", 0x97700000, 0x04500000, …}` semantic kept, heap2 comment-only |
| 3. Stage 1.5 unchanged | Stage 1.5 section verified, no edit | Gate still outcome-A only (`only if FD2 class A`); `test-guide6.py` PASS (below) |
| 4. Asset-not-fix memmaprev | Artifacts row + branch gate line | "Asset only, not a fix; flash gated on FD2 outcome-B photo" |
| Update: artifacts row seclog | Artifacts table stage 1.5-S row + detail paragraph + `sha256sum` line | 1542144 B, sha `75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3`, FD `79db0073…95818ed`, step 1b after windows-acpi/before mu-sister-sync, glyph inner 0 vs canon 43 (FB DEBUG gone) |
| Update: Stage 3 outcome-A/(A1) branch | `### Stage 3 outcome-A/(A1) branch — seclog (FD2S-SECL asset)` + table rows (A1a)/(A1b) | Exact `heimdall flash --BOOT out/Mu-a71-boot-seclog.img` from project root + photo step (+ sec_log `/proc/last_kmsg` readout, GCD vanish ≠ not reached warning); (A1a) seclog passes DxeCore → R01 FB-routing was the hang; (A1b) seclog same hang → cause beyond R01, next per `acpi/HANGSYNTH3-AUDIT.md` tree (DT-07, residuals (i)–(iv)) |
| Update: asset-not-fix seclog | Artifacts row + branch gate | Branch asset only, not a fix; kills FB diagnostics; gated FD2 class A1 |

Also: report-back outcome list gains (A1a)/(A1b)/(B1)/(B2); Sources
list gains `MEMMAPFD-AUDIT.md`, `SECLOGFD-AUDIT.md`,
`acpi/HANGSYNTH3-AUDIT.md`. Different-text handling in both new
branches maps to outcome (C) by last line, per existing protocol
pattern. No other sections edited.

## Harness

`scripts/test-guide9.py` (stdlib): doc tokens (both img full shas +
prefixes `731d8033`/`75bfa64c`, sizes, 82 descriptors, R08+R09+R11
omitted, both exact heimdall cmds, (B1)/(B2)/(A1a)/(A1b) with cause
phrases, heap deviation tokens, glyph 0-vs-43, step 1b, asset/fix +
gate lines, Stage 1.5 unchanged tokens), source tokens vs
`MEMMAPFD-AUDIT.md`/`SECLOGFD-AUDIT.md`/HANGSYNTH2/HANGSYNTH3, live
sha256+size of both imgs. Seed strips `(B1)` → `(Z1)` in a
`tmp/phase-guide9/` copy → FAIL rc1 expected, production untouched,
seed copy removed (scratch self-cleaned).

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-bisectproto.py` (existing) | PASS rc0, 52/52 | `logs/phase-guide9-old-bisect.log` |
| `python3 scripts/test-guide6.py` (existing) | PASS rc0, 40/40 | `logs/phase-guide9-old-guide6.log` |
| `python3 scripts/test-guide9.py` | PASS rc0, 69/69 | `logs/phase-guide9-harness.log` |
| `python3 scripts/test-guide9.py --seed` | FAIL rc1 as required (2 B1-token fails) | `logs/phase-guide9-seed.log` |
| post-cleanup `python3 scripts/test-guide9.py` | PASS rc0, 69/69 | `logs/phase-guide9-harness-postclean.log` |

## Cleanup

Scratch only `tmp/phase-guide9/`; seed copy removed by harness
self-clean, directory absent verified (`logs/phase-guide9-cleanup.log`),
harness re-run PASS post-cleanup. No other paths written besides
`BISECT-PROTOCOL.md`, this audit, `scripts/test-guide9.py`, and
`logs/phase-guide9-*.log`.
