# README3 audit — README.md status refresh (lane README3)

Host-only docs edit, no device ops, no git ops. Scratch only
`tmp/phase-readme3/` (deleted at end, see Cleanup). Only existing
project file edited by this lane: `README.md` (surgical status
refresh; structure, headings order and links preserved). New files:
this audit, `scripts/test-readme3.py`, `logs/phase-readme3-*.log`.
Full unified diff: `logs/phase-readme3-diff.log` (5 hunks,
66 insertions / 19 deletions content lines; README 297 -> 344 lines).
Pre-edit copy sha256
`ad280111ce7b9668858020b2d3fa072be924e2243bc2fc42feeb4e5b2d416f26`;
post-edit sha256
`60618b13ffbf7158ccbfece95c20475b5b41789a82f3fdc9ba021a019bd6be4c`.

## Snapshot sources (read in full)

| Source | Fact taken into README |
|---|---|
| `acpi/GAP529-AUDIT.md` | All 3 Length asserts modelled-unreachable on FD10 (`:529` > `Gcd2518` > `CheckSum118`); hang then not any Length assert — paraphrase wrong or non-assert deadloop; residual = EnvDxe binary-only driver / corruption |
| `acpi/CHKSUM2-AUDIT.md` | `CheckSum.c(118)` unreachable: 2/2 FVs `HeaderLength 0x48`, %8 by GenFv construction, sha-pinned verbatim, no non-FD early source |
| `acpi/MEMPROT3-AUDIT.md` | All three `FillInMemoryMap` gap sites (`:650/:685/:721`) refuted for FD10 — code guards enforce page alignment before FillIn; no fix spec triggered |
| `acpi/CPUDXE-AUDIT.md` | ArmCpuDxe introduces no non-4K boundary on FD10 inputs; `:529` assert cannot originate in ArmCpuDxe; 10 non-assert Length strings, none fires normally |
| `BOOT12PACK-AUDIT.md` | `out/Mu-a71-boot12.img` 1564672 B, sha256 `81fbd008…982e3e5`; canonical-defaults repack of rebuilt FD, functionally same as boot11, **NOT a hang-fix**; flash gated on FD2 bisect + photo |
| `FD11BUILD2-AUDIT.md` | Canonical-defaults rebuild (no `MERGED8_DSDT`, no `FD11_ALLOW_NO_HEAP2` env overrides), new FD sha256 `b6444567…132a82`, 3145728 B, 8-byte inner diff only |
| `acpi/REPRO8-AUDIT.md` | 8-byte diff = first 8 B of PcdDxe PDB70 GUID (lld PDB build-id); PDB-GUID-only nondeterminism; 1-line stamp/strip fix spec, `SOURCE_DATE_EPOCH` alone cannot fix |
| `VERIFY3-AUDIT.md` | Live `stage-drivers.py` sha `db6c118e…645831` (audio+mcfg integrated); staged 109 INFs, `&SUBSYS_SEC07150` = 20 (SEC07150=20); `validate.py` drivers PASS, sole FAIL `iso-present` |
| `HAKIOSDIFF-AUDIT.md` | Pristine-vs-patch census = 20 rows (R01–R20); R01 (SerialPortLib override drop) is the only ≤FD2/early-flagged row; all-Length-dead caveat stands |
| `acpi/BDSWIN-AUDIT.md` | Windows discovery via MsBootPolicy "Internal Storage": tries `\EFI\BOOT\BOOTAA64.EFI` per non-USB FS volume; `bootmgfw.efi` path never a boot option; BootOrder emulated-RAM only, no persistence, rebuilt each temp boot |
| `ESPDEST-AUDIT.md` + `GUIDE4-AUDIT.md` | Minimal WinPE deploy is pe-only: ESP slice deployed nowhere (identical boot content already on `pe`); ESP partition only as rank-2 contingency |
| `BISECT-PROTOCOL.md` | FD2 first (download mode, photograph, classify A/B/C), boot11-class only if FD2 passes DxeCore; phone pending download mode for Stage 1 |
| `README2-AUDIT.md` + `scripts/test-readme2.py` / `test-readme-status.py` | Prior hunk style and token sets read first; all still-true tokens kept (see Preservation below), no harness edits needed |

## Sections changed (diff summary, 5 hunks)

| Hunk | Section | Change |
|---|---|---|
| 1 (`@@ -26,10 +26,18 @@`) | Device test status | ASSERTSCAN sentence gains README3 update: all 3 Length asserts modelled dead (GAP529/CHKSUM2/MEMPROT3/CPUDXE model `:529`/`Gcd2518`/`CheckSum118` unreachable), paraphrase likely wrong, EnvDxe/non-Length census pending (HAKIOSDIFF 20-row, R01 only early); photo step gains `BISECT-PROTOCOL.md` FD2-first pointer. "Hang cause unknown"/GCD NEGATIVE/2-candidate tokens kept; "(prime by elimination)" qualified "at that snapshot" |
| 2 (`@@ -40,11 +48,22 @@`) | Device test status (FD11/FD2) | Added FD11 canonical defaults (no env overrides) + FD `b6444567…132a82` + boot12 canonical repack `81fbd008…982e3e5` **NOT a fix** (`FD11BUILD2`/`BOOT12PACK`); FD2 line: `flash-ready` -> FLASH-READY + next-step FD2-first (phone pending download mode, photo needed). Prior boot11/FD11 shas (`592331d9…`, `5989059b…`) untouched |
| 3 (`@@ -66,17 +85,30 @@`) | Release v0.1.0-alpha status | Drivers: 17 -> 20 `&SUBSYS_SEC07150` (SEC07150=20, "was 17 before audio+mcfg"), vendor audio+mcfg integrated live `db6c118e…645831` (`VERIFY3`), `validate.py` sole FAIL `iso-present`; not-proven bullet gains Length-dead/paraphrase-wrong census-pending + Windows boot flow: MsBootPolicy BOOTAA64 fallback, no BootOrder persistence, pe-only deploy (`BDSWIN`/`ESPDEST`/`GUIDE4`). Release-asset line kept byte-identical |
| 4 (`@@ -116,10 +148,18 @@`) | Quickstart vendor paragraph | Same SEC07150=20 / `db6c118e…` / sole-FAIL update; new Build status sentences: FD11 canonical defaults (no env overrides), FD `b6444567…`, PDB-GUID-only nondeterminism (REPRO8 1-line spec), boot12 `81fbd008…` canonical-defaults only NOT a fix |
| 5 (`@@ -282,14 +322,21 @@`) | Closing (tail) verdict | FD10 hang gains Length-dead census-pending update; host-side line gains canonical FD `b6444567…`, boot12 `81fbd008…` NOT a fix, FD2 FLASH-READY, Moorea SEC07150=20 live `db6c118e…` sole FAIL `iso-present`, `BISECT-PROTOCOL.md` FD2-first/photo; final sentence: ISO remains the production blocker |

Preserved untouched: all headings/structure, Safety, Verdict, Exact
target, Boot model, Phase 2/3 status (dated history), Layout,
Host-side quick check body, Release-asset sha line, and every
pre-existing link/file mention except the superseded counts above.

## Preservation / superseded-token notes

- `scripts/test-readme-status.py` and `scripts/test-readme2.py`
  unmodified and **both PASS** post-edit (below), so no requested
  edit had to be stopped for a harness conflict.
- Still-true historical tokens kept verbatim: boot11 full sha
  `592331d9…`, prior FD11 prefix `5989059b`, `Hang cause unknown`,
  `GCD-AUDIT.md` NEGATIVE + "no memmap patch justified",
  `ASSERTSCAN-AUDIT.md` candidates `MemoryProtectionSupport.c:529` /
  `Gcd.c:2791`, `DXE Heap`, FD9/FD8 lines, validator merged8 74/0.
  The "prime by elimination" ranking is now qualified as the
  prior snapshot ranking, superseded by the Length-dead update in
  the same paragraph.
- SEC count 17 is superseded by 20: updated to 20 everywhere it
  was a current-status count, with "(was 17 before audio+mcfg
  integration)" retaining the historical token once in the Release
  bullet. No old harness asserts 17.
- Boot12/FD/stage shas never share a line with the Release asset
  `Mu-a71-boot.img`, so the release-sha cross-check is unaffected.

## Harness results

New `scripts/test-readme3.py` (stdlib only; 44 token checks:
Length-dead line + GAP529/CHKSUM2/MEMPROT3/CPUDXE + paraphrase-wrong
+ EnvDxe census + HAKIOSDIFF R01, boot12 `81fbd008` prefix/full +
NOT-a-fix, FD2 FLASH-READY + BISECT-PROTOCOL + pending-download-mode
+ photo-needed, SEC07150=20 + `db6c118e` prefix/full +
audio+mcfg-integrated-live + VERIFY3 + 109 INFs + sole-FAIL
iso-present, FD11 canonical-defaults + no-env-overrides + FD
`b6444567` prefix/full + PDB-GUID-only + REPRO8-1-line,
MsBootPolicy BOOTAA64 fallback + BDSWIN + no-BootOrder-persistence
+ pe-only deploy + ESPDEST/GUIDE4, ISO production blocker,
regressions Hang-cause-unknown/boot11/FD11-old/DXE-Heap):

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-readme3.py` | **PASS rc0**, 44/44 | `logs/phase-readme3-harness.log` |
| `--seed` (boot12 sha `81fbd008` stripped in `tmp/phase-readme3/seed/` copy, self-cleaned) | **FAIL rc1**, exactly 2 boot12-sha asserts (prefix + full) | `logs/phase-readme3-seed.log` |
| post-cleanup PASS / seed | **PASS rc0 / FAIL rc1** (same) | `logs/phase-readme3-harness-postclean.log`, `logs/phase-readme3-seed-postclean.log` |
| final PASS (after second scratch deletion) | **PASS rc0** | `logs/phase-readme3-harness-final.log` |

Existing harnesses (unmodified):

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-readme-status.py` (pre-edit) | **PASS rc0** | `logs/phase-readme3-existing-status-pre.log` |
| `python3 scripts/test-readme2.py` (pre-edit) | **PASS rc0** | `logs/phase-readme3-existing-readme2-pre.log` |
| `python3 scripts/test-readme-status.py` (post-edit) | **PASS rc0** | `logs/phase-readme3-existing-status.log` |
| `python3 scripts/test-readme2.py` (post-edit) | **PASS rc0** | `logs/phase-readme3-existing-readme2.log` |
| both, post-cleanup | **PASS rc0 / PASS rc0** | `logs/phase-readme3-existing-status-postclean.log`, `logs/phase-readme3-existing-readme2-postclean.log` |

## Cleanup

- `tmp/phase-readme3/` (pre-edit README copy + seed subdir) deleted;
  verified absent (`logs/phase-readme3-cleanup.log`). Post-cleanup
  and final harness/seed/existing runs above re-verified after
  deletion; plain harness runs recreate no scratch.
- Logs: `logs/phase-readme3-{snapshot,diff,existing-status,existing-readme2,existing-status-pre,existing-readme2-pre,harness,seed,harness-postclean,seed-postclean,existing-status-postclean,existing-readme2-postclean,harness-final,cleanup}.log`.
- Deliverables: `README.md` (edited), this audit,
  `scripts/test-readme3.py`, `logs/phase-readme3-*.log`. No device
  ops, no git ops.
