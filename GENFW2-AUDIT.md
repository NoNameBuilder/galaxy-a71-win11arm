# GENFW2 audit — GenFw binary production gap in feed, static spec only

GENFW2_VERDICT=GENFW-PRODUCIBLE-SPEC-RECORDED

Lane GENFW2. Static spec only: NO builds/compiles, NO execution of GenFw
or any tool, NO emulation/QEMU, no git ops. Python reads only
(`nice -n 10`, ≤60s/run, files ≤512KB; feed directories = listdir names
only, named feed files read bounded). Scratch only
`tmp/phase-genfw2/` (deleted at end, verified absent). Logs:
`logs/phase-genfw2-*.log`. Sources: `FEEDHASH-AUDIT.md`,
`SCMDIAG-AUDIT.md`, `GENFWDIAG-AUDIT.md`, `FEEDRESTORE4-AUDIT.md`,
`FEEDRESTORE5-AUDIT.md`; live feed
`FEED=/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`
(`logs/phase-genfw2-collect.log`, `-collect2.log`, `-collect3.log`).

**Headline: feed `Source/C/bin/GenFw` ABSENT now (no `bin/` dir at all),
but GenFw C source + both Makefiles present, and the documented Unix
`make` chain produces exactly `Source/C/bin/GenFw`. Producing it clears
only the project script gate; it does NOT fix the SCMDIAG class-(a)
GenFds-python failure (emitter is GenFds via `build.py`, not GenFw).**

## 0. Live census (this lane, snapshot)

- Feeds dir names (9): `mu_basecore-89034cbb` present;
  `mu_basecore-8f10084c` ABSENT — live snapshot unchanged from
  FEEDRESTORE5 (collect log lines 2-5: expected dir, its
  `BaseTools/Source/C/bin/GenFw`, wrapper all `exists=False`).
  FEEDRESTORE5 sibling verdict was `STOP-NEGATIVE-FETCH-RC1` (fetch rc1,
  8f dir never created); no mid-lane landing observed at collect time.
- Found feed `BaseTools/Source/C/bin`: ABSENT (no `bin/` dir, no `libs/`
  in the 19-name `Source/C` listing either).
  `BaseTools/Source/C/bin/GenFw` ABSENT.
- `BaseTools/Source/C/GenFw` PRESENT, 13 names:
  `Elf32Convert.c, Elf32Convert.h, Elf64Convert.c, Elf64Convert.h,
  ElfConvert.c, ElfConvert.h, GNUmakefile, GenFw.c, GenFw.h, Makefile,
  elf32.h, elf64.h, elf_common.h` — both makefiles present:
  `Makefile` 421 B (Windows), `GNUmakefile` 538 B (GNU/Linux).
- `BaseTools/BinWrappers/PosixLike/GenFw` PRESENT exec, 43 B
  (`#!/usr/bin/env bash` + `. GenericShellWrapper`); wrapper dir 33 names.
- `BaseTools/Bin` (5 names: `GccLto, GnuNoteBti.bin,
  basetoolsbin_ext_dep.yaml, iasl_ext_dep.yaml, nasm_ext_dep.yaml`):
  no `Mu-Basetools_extdep/`, no GenFw file — contrast in-tree extdep
  GenFw (SCMDIAG §4).
- Scripts/build infra: `<feed>/scripts` ABSENT, `<feed>/BaseTools/scripts`
  (lowercase) ABSENT; `BaseTools` top names include `Scripts` (capital)
  and `Source/Python/build` has 4 names (`BuildReport.py, __init__.py,
  build.py, buildoptions.py`). Contents of capital `Scripts` not listed
  (names cap) — UNRESOLVED, not needed below.

## 1. R08 era: was feed GenFw binary present then?

**PRESENT (existence/gate), size+sha UNRECORDED-IN-AUDITS.**

- GENFWDIAG-AUDIT.md:5: "The config feed existed and passed the GenFw
  gate at PREFLIGHT and in the R08/R11 builds".
- GENFWDIAG row 4 (line 20): PREFLIGHT check 3c `MU_EDK2_DIR` dir +
  `MdeModulePkg` + `BaseTools/Source/C/bin/GenFw` file passed
  (`PREFLIGHT-AUDIT.md:49`, `test-preflight.py:107-112`).
- R08 build-log token quoted in GENFWDIAG:17 / SCMDIAG:70:
  `EDK_TOOLS_PATH   = /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools`
  (R08 build log line 414); R11 identical token (line 407,
  GENFWDIAG:18). No `MU_EDK2_DIR=` override in either invocation, so the
  script gate (below) checked that same feed path.
- GenFw path token per era beyond `EDK_TOOLS_PATH`: the gate path
  `$MU_EDK2_DIR/BaseTools/Source/C/bin/GenFw` (`fd-build-windows11.sh:135`,
  GENFWDIAG row 1b). R08FD2/R11FD2 audit .md files themselves contain
  zero `EDK_TOOLS_PATH`/`GenFw` hits (collect log) — tokens live in the
  build logs as quoted above.
- SCMDIAG:73: "Config-feed GenFw/GenFds size+sha: ABSENT in audits (no
  size/sha token stated anywhere in the named audits)". So: present-then
  is proven by gate/log tokens; any size/sha for the R08 feed binary is
  UNRECORDED-IN-AUDITS. Current found-dir absence (§0) is the post-fetch
  state of a fresh clone (FEEDRESTORE4/5), not evidence about R08.

## 2. How EDK2 build locates GenFw (feed quotes, file+line)

Canonical target everywhere: `$EDK_TOOLS_PATH/Source/C/bin/GenFw`,
reached by bare name `GenFw` on `PATH`.

- `BaseTools/Conf/tools_def.template:1501-1504`:
  ```
  # GenFw tool definitions
  *_*_*_GENFW_PATH                   = GenFw
  *_*_*_GENFW_FLAGS                  =
  ```
  (bare name, no path; file 106487 B, `Conf/tools_def.txt` absent in
  feed — project script copies templates at staging,
  `fd-build-windows11.sh:272`:
  `cp "$MU_EDK2_DIR/BaseTools/Conf/$n.template" "$CONF/$n.txt"`).
- `BaseTools/Conf/build_rule.template:288` (and 455, 471, …):
  `"$(GENFW)" -e $(MODULE_TYPE) -o …` — expands the bare `GENFW_PATH`.
- `BaseTools/Source/Python/build/build.py:99-100`:
  `# EDK_TOOLS_PATH      The directory contains all tools needed by the build`
  / `# PATH                $(EDK_TOOLS_PATH)/Bin/<sys> must be set in PATH`;
  `:145` stores `EDK_TOOLS_PATH` in GlobalData, `:834` prints it;
  `:1551-1552,1557-1558`: `LaunchCommand(["GenFw", "--rebase", …])` /
  `["GenFw", "--address", …]` — bare name again.
- Project wiring `scripts/fd-build-windows11.sh:296`:
  `export EDK_TOOLS_PATH="$MU_EDK2_DIR/BaseTools"`; `:300`:
  `export PATH="$MU_EDK2_DIR/BaseTools/BinWrappers/PosixLike:$MU_EDK2_DIR/BaseTools/Source/C/bin:$PATH"`;
  gate `:135`: `[ -f "$MU_EDK2_DIR/BaseTools/Source/C/bin/GenFw" ] || fail "GenFw missing under $MU_EDK2_DIR (build BaseTools first)"`.
- Wrapper fallback `BaseTools/BinWrappers/PosixLike/GenericShellWrapper:7-15`:
  if `$EDK_TOOLS_PATH/Source/C/bin` exists, `exec "$EDK_TOOLS_PATH/Source/C/bin/$cmd"`
  (line 11), elif `$dir/../../Source/C/bin/$cmd` (line 15), else
  `Unable to find the real '$cmd' to run` (line 17). The present 43 B
  wrapper therefore dead-ends to the same absent `bin/GenFw`.

UNRESOLVED list: none for the locate mechanism. (Capital-`Scripts`
contents §0 not needed for it.)

## 3. Production spec (documented quotes; NO execution this lane)

Documented Unix entry points, verbatim from feed:

- `BaseTools/ReadMe.rst:39-40`: "To build on Unix-like operating
  systems, you only need to type ``make`` in the base directory of the
  project." Packages `:45-48`: "On Ubuntu, the following command should
  install all the necessary build packages to build all the C
  BaseTools:: sudo apt install build-essential uuid-dev".
- `BaseTools/GNUmakefile:2` "GNU/Linux makefile for Base Tools project
  build.", `:8` `all: subdirs`, `:12-13` `SOURCE_SUBDIRS := …Source/C
  Source/Python…`, `:19` `$(MAKE) -C $@`.
- `BaseTools/Source/C/GNUmakefile:3` "GNU/Linux makefile for C tools
  build.", `:21` `all: makerootdir subdirs`, `:32` `GenFw \` in
  `APPLICATIONS`, `:44-45` `$(APPLICATIONS): $(LIBRARIES) $(MAKEROOT)/bin`
  (Common lib is a prerequisite), `:52-54` `$(MAKE) -C $@`.
- `BaseTools/Source/C/GenFw/GNUmakefile:2` "GNU/Linux makefile for
  'GenFw' module build.", `:9` `APPNAME = GenFw`, `:11`
  `OBJECTS = GenFw.o ElfConvert.o Elf32Convert.o Elf64Convert.o`, `:13`
  `include $(MAKEROOT)/Makefiles/app.makefile`, `:20-22` Linux adds
  `LIBS += -luuid` (hence the uuid-dev package above).
- Output rule `BaseTools/Source/C/Makefiles/app.makefile:12`
  `APPLICATION = $(MAKEROOT)/bin/$(APPNAME)`, `:15` `all: $(MAKEROOT)/bin
  $(APPLICATION)`, `:18` linker `-o $(APPLICATION) … -L$(MAKEROOT)/libs`.

Derived exact steps for a future build lane (instantiations of the
quotes above, NOT run here), in feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`:

1. Ensure packages per ReadMe quote (`build-essential uuid-dev` on
   Ubuntu; host gcc/make presence NOT checked this lane — UNRESOLVED).
2. Full documented chain: `make` in `<feed>/BaseTools` (ReadMe:39-40;
   GNU make selects `GNUmakefile` there), or the narrower equivalent
   `make` in `<feed>/BaseTools/Source/C` (GNUmakefile:21 builds Common
   lib + all APPLICATIONS incl. GenFw:32). Building only in
   `Source/C/GenFw` first is NOT sufficient: GenFw links `-lCommon`
   (GNUmakefile:15) and `APPLICATIONS` depend on `$(LIBRARIES)`
   (Source/C/GNUmakefile:44-45), so Common must build first.
3. Expected output: `<feed>/BaseTools/Source/C/bin/GenFw`
   (app.makefile:12). The Windows files (`BaseTools/Makefile:9`
   `!ERROR "BASE_TOOLS_PATH is not set! Please run toolsetup.bat first!"`,
   `Source/C/GenFw/Makefile:2` "Windows makefile") are not this lane.

Verify tokens (static checks only, no GenFw execution): file exists at
the output path AND exec bit set — FEEDHASH Gate 3A quotes "its
`BaseTools/Source/C/bin/GenFw` present with exec bit"; project gate
`fd-build-windows11.sh:135` checks `-f` only. Harness §6 re-checks
exists+exec+size>0. Expected size UNRECORDED for a feed-produced binary
(in-tree 335744 B `2055ecdee465e3e4` is a different commit `b4c49a7f…`;
extdep 349872 B is a packaged copy — neither is the feed expectation).

Disk/time unknowns: no build-time or output-size estimate in the feed
docs read; host gcc/make/uuid presence unchecked (no-exec caps).
Disk stat only (collect2): `free=7690309632` B on the feed filesystem
at collect time; output `bin/` + `libs/` trees do not exist yet, sized
UNKNOWN until a build lane runs.

## 4. Interaction with SCMDIAG class-(a) — GenFw fix ≠ build fix

SCMDIAG verdict (`VERDICT-A-IN-TREE-GENFDS`, SCMDIAG:7): "in-tree
BaseTools at `b4c49a7f…` (GenFds Python via `build.py`, not the GenFw C
binary) is incompatible with the ScmDxeLA INF as-built". Emitter tokens:
`FfsInfStatement.py:620` `Trying to apply common rule…`, `:519`
`Packing binaries from inf file…`, `Section.py:134` `…is not same with
file type…` (SCMDIAG §1) — a GenFds complex-section failure under
`RULE.COMMON.DXE_DRIVER.BINARY`, before compilation/FV generation.

- SCMDIAG Fix option 3 (:100): "**Alternate GenFw binary — insufficient alone**:
  emitter is GenFds python, not GenFw (§1, §4). Swapping in
  the extdep GenFw (349872 B, `d6738f9e1b7e28cf`) does not address the
  GenFds failure."
- Feed GenFds presence (FEEDRESTORE4:177-184, re-verified live this
  lane): in FOUND `mu_basecore-89034cbb`, `FfsInfStatement.py` present
  56034 B with tokens at lines 519/620, `Section.py` present 6664 B
  line 134 — same line numbers as the in-tree copies, different commit
  (`cfb93724…` vs `b4c49a7f…`). Presence in found dir only; Gate 3A at
  expected `8f10084c` still NOT satisfied (dir absent).
- Therefore: producing feed `bin/GenFw` (§3) clears only the script
  gate (`fd-build-windows11.sh:135`) and the bare-name `GenFw` lookups
  (§2). A build must still run with the FEED as `EDK_TOOLS_PATH`
  (script :296) so `build.py` imports the feed GenFds python — the
  component with the R08/R11 rc0 precedent on the same ScmDxe INF
  (SCMDIAG §3 table). In-tree BaseTools + swapped/produced GenFw keeps
  the class-(a) failure. Repoint/symlink/8f-restore choice remains the
  coordinator decision from FEEDHASH §5; §3 alone does not settle it.

## 5. Harness

`scripts/test-genfw2.py` (stdlib, python reads ≤512KB, feed dirs =
listdir names only): audit tokens (Makefile-path token as found
`Source/C/GenFw/GNUmakefile` + `Source/C/GenFw/Makefile`, in-tree
token `2055ecdee465e3e4`, `VERDICT-A-IN-TREE-GENFDS`, §2/§3 quotes);
live re-checks (found feed `bin/GenFw` ABSENT + `bin` ABSENT, 8f dir
ABSENT, `Source/C/GenFw` names contain `Makefile`/`GNUmakefile`/
`GenFw.c`, wrapper present exec 43 B, tools_def `GENFW_PATH` line,
build.py `LaunchCommand(["GenFw"` line, fd-build gate + PATH lines,
feed GenFds tokens/lines 519/620/134, in-tree GenFw size 335744 +
sha256 prefix `2055ecdee465e3e4`). `--seed`: audit copied to
`tmp/phase-genfw2/seed-audit.md`, Makefile-path token
`Source/C/GenFw/GNUmakefile` → `Source/C/GenFwX/GNUmakefile` in the copy, seeded
verify must FAIL rc1; production audit untouched (sha before/after),
seed copy removed.

| Run | Result | Log |
|---|---|---|
| collect ×3 | rc0 | `logs/phase-genfw2-collect*.log` |
| `nice -n 10 python3 scripts/test-genfw2.py` | PASS rc0 | `logs/phase-genfw2-harness.log` |
| `nice -n 10 python3 scripts/test-genfw2.py --seed` | FAIL rc1 expected | `logs/phase-genfw2-seed.log` |
| post-cleanup harness | PASS rc0 | `logs/phase-genfw2-harness-postclean.log` |
| post-cleanup `--seed` | FAIL rc1 expected | `logs/phase-genfw2-seed-postclean.log` |

Note: harness pins the current ABSENT feed-bin state; after a §3 build
lane produces `bin/GenFw`, the §0/§6 bin-absent expectations must be
updated in the same change.

## Cleanup

Scratch only `tmp/phase-genfw2/` (collect scripts + seed copies);
deleted entirely, verified absent (`logs/phase-genfw2-cleanup.log`).
Deliverables only: this audit, `scripts/test-genfw2.py`,
`logs/phase-genfw2-*.log`. No builds, no tool execution, no QEMU,
no git ops, no config edits, nothing written under any feed.
