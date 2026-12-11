# SCMDIAG audit — ScmDxeLA PE32≠DXE_DEPEX diag (R09FD2+FD3), static evidence only

Lane SCMDIAG. Static diagnosis only: NO emulation/QEMU, NO builds/compiles, NO tool `--help` executions, NO scans of files >10MB (all reads python, `nice -n 10`, ≤60s each). Scratch only `tmp/phase-scmdiag/` (deleted at end, verified absent). No git ops except one read-only `git rev-parse HEAD` in in-tree Mu_Basecore (recorded §4). Fix spec only — NO fix applied, NO build.

Sources read: `R09FD3-AUDIT.md`, `R09FD2-AUDIT.md`, `GENFWDIAG-AUDIT.md`, `R08FD2-AUDIT.md`, `R11FD2-AUDIT.md`; `logs/phase-r09fd3-stop.log`, `logs/phase-r09fd2-stop.log`, `logs/phase-r09fd3-edk2diag.log`, `logs/phase-r09fd2-edk2diag.log`, `logs/phase-r09fd{2,3}-build.log`, `logs/phase-r08fd2-build.log`, `logs/phase-r11fd2-build.log` (evidence `logs/phase-scmdiag-collect.log`). Logs: `logs/phase-scmdiag-*.log`.

**HEADLINE: VERDICT-A-IN-TREE-GENFDS — in-tree BaseTools at `b4c49a7fbd6172980d61960cb5a8eea5832b1fae` (GenFds Python via `build.py`, not the GenFw C binary) is incompatible with the ScmDxeLA INF as-built; the same INF/binary succeeds on the absent config feed `mu_basecore-8f10084c` (R08/R11). INF DEPEX is PRESENT (`[Depex] TRUE`), so class (b) is ruled out; class (c) module-type/FDF mismatch is ruled out (rule found, plain INF line).**

## 1. Diag source — emitting step/tool, verbatim lines

Command lines as logged:

- R09FD2 attempt 2 (`logs/phase-r09fd2-build.log:2`): `cmd: timeout 1500 nice -n 10 env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE MU_EDK2_DIR=/home/signalss/a71/uefi/Mu_Basecore bash tmp/phase-r09fd2/fd-build-r09rev2.sh`
- R09FD3 MODE-B (`logs/phase-r09fd3-build.log:1`): `MODE-B invocation: MU_EDK2_DIR=/home/signalss/galaxy-a71-win11arm/tmp/phase-r09fd3/uefi/Mu_Basecore EDK_TOOLS_PATH=$MU_EDK2_DIR/BaseTools (script-exported) MAKEFLAGS=-j2 timeout1500 nice10 env-uMergedFD11_SCRATCH`
- Feed tokens: FD2 `EDK_TOOLS_PATH   = /home/signalss/a71/uefi/Mu_Basecore/BaseTools` (`phase-r09fd2-edk2diag.log:6`); FD3 `EDK_TOOLS_PATH   = /home/signalss/galaxy-a71-win11arm/tmp/phase-r09fd3/uefi/Mu_Basecore/BaseTools` (`phase-r09fd3-edk2diag.log:7`). Both in-tree `b4c49a7f…`.

Verbatim diag (FD3 `logs/phase-r09fd3-edk2diag.log:1598-1602`; FD2 identical at `phase-r09fd2-edk2diag.log:1597-1601`, also in both stop logs):

```
Trying to apply common rule RULE.COMMON.DXE_DRIVER.BINARY for INF Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf
Want To Find Rule Name is : RULE.COMMON.DXE_DRIVER.BINARY
Packing binaries from inf file : Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf
File Type 'PE32' of File ScmDxe.efi in Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same with file type 'DXE_DEPEX' from Rule in FDF
```

Preceding parse block (FD3 lines 1587-1596): `Begin parsing INF file : Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf`, `BaseName : ScmDxe`, `ModuleGuid : 2D7A83E3-E343-4FFB-9109-631F2EE11694`, `ModuleType : DXE_DRIVER`, then first `RULE.COMMON.DXE_DRIVER` pass, then the `.BINARY` pass above. Build then ends `- Failed -` / `BUILD_RC=1` (FD3 diag `DIAG_RC=1`) with no further module line.

Emitting code (bounded python walk of in-tree `Mu_Basecore/BaseTools/Source/Python`, ≤10MB files):

- `/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/Python/GenFds/FfsInfStatement.py:620`: `GenFdsGlobalVariable.VerboseLogger ('Trying to apply common rule %s for INF %s' % (RuleName, self.InfFileName))`
- `FfsInfStatement.py:519`: `GenFdsGlobalVariable.VerboseLogger( "Packing binaries from inf file : %s" %self.InfFileName)`
- `/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/Python/GenFds/Section.py:134`: `GenFdsGlobalVariable.VerboseLogger ("\nFile Type \'%s\' of File %s in %s is not same with file type \'%s\' from Rule in FDF" %(File.Type, File.File, FfsInf.InfFileName, FileType))`

Step verdict: **GenFds (python, invoked by EDK2 `build.py`) binary-packing for `RULE.COMMON.DXE_DRIVER.BINARY`** — after DSC meta-data processing (`FLASH_DEFINITION = None` in both diags), before compilation/FV generation. NOT the GenFw C binary, NOT GenFv. Caveat recorded: `Section.py:134` is a `VerboseLogger` per-type filter log inside `GetFileList` (called from `FfsInfStatement.__GenComplexFileSection__`); by itself it logs the *other*-type file while scanning `BinFileList` for the requested `DXE_DEPEX`. The fatal exit immediately follows it in both verbose diags (no `EdkLogger.error` line in either log) — so the incompatibility is localized to in-tree GenFds complex-section handling under that rule, downstream of that call. No build was run this lane to pinpoint the exact fatal line.

## 2. ScmDxe INF (ORIGINAL tree, read-only)

Method: audit-stated relative path `Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf` joined to workspace/packages roots; first hit = `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf` (382 B). No filename walk needed.

Full INF verbatim:

```
[Defines]
  INF_VERSION                    = 0x0001001B
  BASE_NAME                      = ScmDxe
  FILE_GUID                      = 2D7A83E3-E343-4FFB-9109-631F2EE11694
  MODULE_TYPE                    = DXE_DRIVER
  VERSION_STRING                 = 1.0
  ENTRY_POINT                    = EfiEntry

[Binaries.AARCH64]
  DXE_DEPEX|ScmDxe.depex|*
  PE32|ScmDxe.efi|*

[Depex]
  TRUE
```

Sections verbatim: `['Defines', 'Binaries.AARCH64', 'Depex']`. `[Depex]` section PRESENT with `TRUE`. Sibling binaries present in same dir: `ScmDxe.depex` 18 B, `ScmDxe.efi` 49152 B (sha256 prefix `0888b0f9b3876e4e`).

FDF/DSC context: `a71.fdf` (`/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.fdf`, 4596 B) and `a71.dsc` have ZERO `ScmDxe` tokens. Inclusion is plain `INF Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf` at `DXE.inc:7`, no `RuleOverride`. `MODULE_TYPE = DXE_DRIVER` matches the found rule `RULE.COMMON.DXE_DRIVER.BINARY`.

## 3. Successful-build contrast (R08/R11 vs R09)

Same INF/binary, different feed — the discriminating evidence:

| Build log token | R08FD2 | R11FD2 | R09FD2 / R09FD3 |
|---|---|---|---|
| ScmDxe pre-table line | `ScmDxe                 TzDxe/ScmDxeLA.inf           PE  49152 depex  18 0888b0f9b3876e4e` (line 387) | identical (line 380) | identical (FD2 line 381 / FD3 line 381) |
| `EDK_TOOLS_PATH` | `EDK_TOOLS_PATH   = /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools` (line 414) | identical config-feed token (line 407) | in-tree Mu_Basecore token (§1) |
| Result | `- Done -`, `BUILD_RC=0`, 3145728 B FD | `- Done -`, `BUILD_RC=0` | `- Failed -`, `BUILD_RC=1` at GenFds `.BINARY` packing |

R08/R11 audits state no `MU_EDK2_DIR=` override in their invocations (config feed via `config/a71.env`); GENFWDIAG rows 3a/3b record the same `EDK_TOOLS_PATH` tokens. Config-feed GenFw/GenFds size+sha: ABSENT in audits (no size/sha token stated anywhere in the named audits — recorded absent, not re-measurable, feed gone). Same INF: yes — all lanes rsync-copy the same original `/home/signalss/a71/uefi` tree; the `0888b0f9b3876e4e`/`depex 18` row is byte-identical across all four logs.

## 4. In-tree GenFw binary (python read, ≤10MB)

- `/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw` — exists, exec, **335744 B, sha256 prefix `2055ecdee465e3e4`** (full `2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd`). This is NOT the emitting tool (§1) — recorded as requested.
- Also present (GENFWDIAG parity): `BaseTools/Bin/Mu-Basetools_extdep/Linux-x86/GenFw` 349872 B sha256 prefix `d6738f9e1b7e28cf`; `BaseTools/BinWrappers/PosixLike/GenFw` 43 B wrapper.
- In-tree HEAD (read-only `git rev-parse HEAD` in `/home/signalss/a71/uefi/Mu_Basecore`, this lane): rc0 `b4c49a7fbd6172980d61960cb5a8eea5832b1fae`, matching GENFWDIAG.
- Config-feed GenFw `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/C/bin/GenFw`: **ABSENT** (GENFWDIAG + this lane §5, still absent at harness time despite the UniXNU repo reappearing mid-lane).

## 5. UniXNU restore source

Named audits only (`GENFWDIAG-AUDIT.md`, `R09FD3-AUDIT.md`, `R09FD2-AUDIT.md`, `R08FD2-AUDIT.md`, `R11FD2-AUDIT.md`), grep for `UniXNU|https?://|git clone|github.com`: **no clone URL / repo URL token anywhere**. Only path tokens: `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` and ancestor `/home/signalss/a71/UniXNU`. GENFWDIAG fix spec §1 says recreate from "the UniXNU feed source that produced `mu_basecore-8f10084c`" — source itself unnamed.

Bounded name check (this lane, `os.listdir` names only): at collect time `/home/signalss/a71` = `['artifacts', 'hakios', 'hakios-devices', 'tmp', 'uefi', 'xnu-12377-hakios', 'xnu-12377-hakios-deps']`, UniXNU* = `[]`; `/home/signalss` top level UniXNU* = `[]`. **Mid-lane change recorded:** at harness time `/home/signalss/a71/UniXNU` had reappeared (top names include `.git`, `unixnu`, `feeds.toml`, `profiles`, `scripts`; names only, no git ops in that tree this lane), but the config feed `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` and its GenFw remained ABSENT. Verdict unchanged: the R08/R11 feed binary is still not on host; a repo checkout without `out/feeds/` built output is not the restored feed.

## Verdict — root-cause class ranked

| Rank | Class | Verdict |
|---|---|---|
| 1 | (a) in-tree GenFw/toolchain incompatible w/ ScmDxe INF as-built | **RULED IN (primary, refined)** — in-tree BaseTools `b4c49a7f…` GenFds python (`build.py` → `FfsInfStatement`/`Section.GetFileList`, §1), not the GenFw C binary, fails packing `RULE.COMMON.DXE_DRIVER.BINARY` for this INF; identical INF/binary (same `0888b0f9…` row) packs and builds rc0 on config feed `8f10084c` (R08/R11). MODE-B (FD3, single consistent in-tree copy) refutes mixing-only: consistency does not cure it. |
| 2 | (b) INF genuinely lacks DEPEX, config-feed GenFw tolerated/generated it | **RULED OUT as stated** — INF has `[Depex] TRUE` plus explicit `DXE_DEPEX\|ScmDxe.depex\|*` (§2); both files present (18 B / 49152 B). Nothing was generated by the feed. |
| 3 | (c) FDF/module-type mismatch | **RULED OUT** — `MODULE_TYPE = DXE_DRIVER` matches found rule `RULE.COMMON.DXE_DRIVER.BINARY`; plain `INF` line (`DXE.inc:7`), no RuleOverride; zero ScmDxe tokens in `a71.fdf`/`a71.dsc`. Residual note: default rule source is feed-side (`FLASH_DEFINITION = None`), which folds into class (a), not a platform FDF edit. |

## Fix spec options for coordinator (NOT applied, NO build)

1. **Restore UniXNU feed (preferred)** — exact source token does NOT exist in named audits (§5); coordinator must supply it from outside this evidence set. Recreate `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` with GenFw exec + `MdeModulePkg` + brotli `c/include` present, remove all `MU_EDK2_DIR` overrides (GENFWDIAG §1-§3 gates verbatim). This is the only option with a proven rc0 precedent (R08/R11).
2. **INF DEPEX patch in COPY only — NOT RECOMMENDED / not needed**: DEPEX is present (§2). No INF patch spec is warranted by evidence; any scratch-copy experiment (e.g. `[Binaries.AARCH64]` reorder) would be speculative and must never touch the original tree.
3. **Alternate GenFw binary — insufficient alone**: emitter is GenFds python, not GenFw (§1, §4). Swapping in the extdep GenFw (349872 B, `d6738f9e1b7e28cf`) does not address the GenFds failure. The meaningful alternate is the config-feed BaseTools *python* (option 1); patching in-tree `GenFds/Section.py` caller in a COPY is a coordinator-owned experiment requiring a build lane to validate — out of scope here.

## Harness

`scripts/test-scmdiag.py` (stdlib): asserts audit tokens (INF path `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf`, verdict token `VERDICT-A-IN-TREE-GENFDS`, exact diag line, INF `[Depex]`/`TRUE`/`MODULE_TYPE                    = DXE_DRIVER`, GenFw size+sha prefix `2055ecdee465e3e4`, R08/R11 config-feed `EDK_TOOLS_PATH` token, emitter `GenFds/Section.py:134`); live re-checks (INF sections+DEPEX, GenFw size+sha256, config feed+GenFw absent, UniXNU* `[]` in `/home/signalss` top dir, in-tree HEAD `b4c49a7fbd6172980d61960cb5a8eea5832b1fae`, both stop logs carry the exact diag line, all four build logs carry the identical ScmDxe pre-table row). Seed `--seed`: audit copied to `tmp/phase-scmdiag/seed-audit.md`, INF-path token flipped `ScmDxeLA.inf`→`ScmDxeLA.inx` in the copy, seeded verify must FAIL rc1; production audit untouched (sha before/after), seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-scmdiag.py` | PASS (rc0), pre-cleanup | `logs/phase-scmdiag-harness.log` |
| `python3 scripts/test-scmdiag.py --seed` | FAIL as required (rc1) | `logs/phase-scmdiag-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-scmdiag-harness-postclean.log` |
| post-cleanup `--seed` | FAIL as required (rc1) | `logs/phase-scmdiag-seed-postclean.log` |

## Cleanup

Scratch only `tmp/phase-scmdiag/` (collect scripts + seed copies); deleted entirely, verified absent (see `logs/phase-scmdiag-cleanup.log`), harness re-run PASS post-cleanup. Deliverables only: this audit, `scripts/test-scmdiag.py`, `logs/phase-scmdiag-*.log`. No builds, no QEMU, no tool `--help`, no project git ops, no fix applied.
