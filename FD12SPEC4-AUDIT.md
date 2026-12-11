# FD12SPEC4 audit — FD12SPEC2/3 gate tokens reconciled vs symlink-feed reality (STATIC spec only, NO build)

Lane FD12SPEC4. Static reconciliation only: no build, no compile, no pack,
no flash, no QEMU/emulation, no git ops (`.git/HEAD` file read only), no
edits to prior specs. `FD12SPEC-AUDIT.md`, `FD12SPEC2-AUDIT.md`,
`FD12SPEC3-AUDIT.md` unedited. Scratch only `tmp/phase-fd12spec4/`
(harness `--seed` tmp audit copy), deleted and verified absent at end.
Logs: `logs/phase-fd12spec4-*.log`. Python reads only (`nice -n 10`, ≤60s/run).
Sources read: `FD12SPEC2-AUDIT.md` (MODE-A pre-gates Gate 3A/3B, MODE tree,
Gate 8 mixed FORBIDDEN, Gate 9 STOP, 7A/7B sentinels, disk Gate 6-replaced),
`FD12SPEC3-AUDIT.md` (STOP v2 S1/S2/S3 any-match, Gate 3A-GenFds
presence-only), `FEEDRESTORE7-AUDIT.md` (symlink
`mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, HEAD
`cfb93724a06ff86ff5ba971413368a7809ee42a5`), `GENFW3-AUDIT.md` (GenFw
335784B exec ELF built by documented make, `GENFW_SIZE=335784`),
`GENFW2-AUDIT.md` (make spec, SCMDIAG class-a: GenFw swap insufficient,
feed GenFds must run), `RELEASE8-AUDIT.md` (chain tokens L1–L5), plus
`acpi/REPRO8-AUDIT.md` for the PcdDxe PDB-GUID accepted token (§3).
**No FD12 execution is specified as run here; §2 is words/literals only.**

**Live bounded snapshot this lane** (`logs/phase-fd12spec4-snapshot.log`,
listdir/single-path stat/file reads only): expected path
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`
`lexists=True islink=True readlink=mu_basecore-89034cbb`
`realpath=/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`
`isdir=True`; `.git/HEAD` via expected path =
`cfb93724a06ff86ff5ba971413368a7809ee42a5`; via expected path GenFw
335784 B exec present, `MdeModulePkg` present, brotli `c/include`
present, `FfsInfStatement.py` 56034 B, `Section.py` 6664 B present;
df free 8143691776 B at snapshot (volatile, §1 row 14).

**R09FD4 sibling snapshot-or-absent (state only):** `R09FD4-AUDIT.md`
ABSENT at this lane's snapshot check; `logs/phase-r09fd4-build.log`
present and growing between two bounded size reads this lane (0 B →
97978 B), `tmp/phase-r09fd4/` present, no r09/fd12-named file in
`out/` listdir. Read as: sibling build in flight, outcome not landed.
No MODE-A verdict is imported from it. Consequence: §2 copies
FD12SPEC2/3 only; the "R09FD4 method if landed" import does not fire.
If it lands before a real FD12 run, import its MODE decision verbatim
then (FD12SPEC2 binding rule) — until then its in-flight R09-only
shapes (descriptor splits, neutralized heap steps visible in sibling
logs) are NOT FD12 canonical and must not be copied into §2.

## 1. Token-by-token reconciliation — FD12SPEC2/3 gates vs symlink reality

Verdict key: `YES-SYMLINK` = exact-name path resolves through the
symlink and content present; `NAME-ONLY` = name matches, underlying
commit does not; `CONDITIONAL` = holds only if the build lane uses the
expected (non-canonicalized) path consistently (§1 risks); `UNPROVEN` =
needs a real MODE-A build log; `UNAFFECTED` = token lives outside the
feed, symlink does not change it. TOKENS-RECONCILED: 17.

| Row | FD12SPEC2/3 gate token | Satisfied-by-symlink? | Evidence quote (source) |
|---|---|---|---|
| 1 | Gate 3A feed root `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` present (`test -d` / `CONFIG_FEED_OK`) | **YES-SYMLINK** | "expected path now resolves (via relative symlink to `mu_basecore-89034cbb` at HEAD `cfb93724a06ff86ff5ba971413368a7809ee42a5`)" (FEEDRESTORE7 §STATE); live: `lexists=True islink=True readlink=mu_basecore-89034cbb isdir=True` (snapshot log) |
| 2 | Feed identity token `mu_basecore-8f10084c` as the R08/R11-proven commit (FD12SPEC2 §2 MODE-A, §3 escalation) | **NAME-ONLY — commit NOT equal** | "HEAD via symlink path == `cfb93724a06ff86ff5ba971413368a7809ee42a5` (`.git/HEAD` read via expected dir)" (FEEDRESTORE7 §VERIFY); R08/R11 precedent quoted on "config feed `mu_basecore-8f10084c`" (FD12SPEC2 §2 step 2, SCMDIAG class-a via FD12SPEC3 P5). No source states `cfb93724…` content == `8f10084c` content |
| 3 | Gate 3A GenFw exec: `BaseTools/Source/C/bin/GenFw` present with exec bit (`CONFIG_GENFW_EXEC_OK`) | **YES-SYMLINK** | "Via expected symlink path `.../mu_basecore-8f10084c/BaseTools/Source/C/bin/GenFw`: identical — exists=True, size 335784, exec=True, magic `7f454c46`, ELF" (GENFW3 §VERIFY); token `GENFW_SIZE=335784`; live snapshot: 335784 B via expected path |
| 4 | Gate 3A `MdeModulePkg` present (`CONFIG_MDE_OK`) | **YES-SYMLINK** | Live via expected path: `MdeModulePkg` exists=True (snapshot log); FEEDRESTORE7 Gate3A-via-expected context (found tree through symlink) |
| 5 | Gate 3A brotli `c/include` present (`CONFIG_BROTLI_OK`) | **YES-SYMLINK** | Live via expected path: `MdeModulePkg/Library/BrotliCustomDecompressLib/brotli/c/include` exists=True (snapshot log) |
| 6 | Gate 3A-GenFds (FD12SPEC3 §2): feed `FfsInfStatement.py` present + emitter strings `Trying to apply common rule`, `Packing binaries from inf file` (`FEED_GENFDS_FFS_OK`) | **YES-SYMLINK** (presence+strings only) | "`FfsInfStatement.py` (56034 B) `Trying to apply common rule` line 620, `Packing binaries from inf file` line 519" via expected path (FEEDRESTORE7 §VERIFY); live read this lane: lines 519/620 match (snapshot collect) |
| 7 | Gate 3A-GenFds: feed `Section.py` present + string `is not same with file type` (`FEED_GENFDS_SECTION_OK`) | **YES-SYMLINK** (presence+string only) | "`Section.py` (6664 B) `is not same with file type` line 134" via expected path (FEEDRESTORE7 §VERIFY); live read this lane: line 134 matches |
| 8 | Post-staging header token `EDK_TOOLS_PATH   = /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools` (FD12SPEC2 §2 step 2) | **CONDITIONAL** | Token shape itself is a passing-build token (FD12SPEC3 Table C C2, R08/R11 header). Holds only if `MU_EDK2_DIR` given to the script is the expected symlink path verbatim; if any layer canonicalizes (`realpath`/resolve/git worktree root), header prints `mu_basecore-89034cbb` instead — real-dir assumption, risk SR2 |
| 9 | `PACKAGES_PATH` must contain config feed, not in-tree path (FD12SPEC2 §2 step 2) | **CONDITIONAL** | Same path-identity condition as row 8; a canonicalized entry names the target dir, breaking the literal expected-path containment check while still naming the single chosen tree (SR2) |
| 10 | Gate 8 mixed FORBIDDEN: "`MU_EDK2_DIR` and `EDK_TOOLS_PATH` resolving to different roots … is STOP pre-copy"; "Both scratch copy / both config feed" only shape (FD12SPEC2 §2 step 4) | **CONDITIONAL** | Satisfiable-by-symlink iff both vars derive from the one expected path (script line 296 derivation `EDK_TOOLS_PATH="$MU_EDK2_DIR/BaseTools"`). String-prefix comparison wrongly flags mixed when one side is canonicalized to `89034cbb` and wrongly passes real mixing hidden by the alias; check must compare `realpath` of both roots (SR2) — FD12SPEC2/3 text assumes real dirs, flag |
| 11 | STOP v2 any-match S1/S2/S3 (FD12SPEC3 Table A; S1 exact: `File Type 'PE32' of File ScmDxe.efi in Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same with file type 'DXE_DEPEX' from Rule in FDF`) | **UNPROVEN** | No FD12 MODE-A build log exists (RELEASE8 §2: L5 `CHAIN-L5-FD12=ABSENT-PASS`, no FD12 build log). Rows 6–7 prove emitter pair present, FD12SPEC3 §2 limit verbatim: "Presence here proves the emitter pair exists in the chosen feed; it never proves the pair will pack `ScmDxeLA`" |
| 12 | Sentinel 7A in-tree HEAD `b4c49a7fbd6172980d61960cb5a8eea5832b1fae` (FD12SPEC2 §4) | **UNAFFECTED** | Token names `/home/signalss/a71/uefi/Mu_Basecore` (separate tree), unchanged by feeds symlink; GENFW3 sentinel re-verify (in-tree GenFw sha `2055ecdee465e3e4…`) is the companion live token |
| 13 | Sentinel 7B canonical FD sha256 `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`, 3145728 B before/after (FD12SPEC2 §4) | **UNAFFECTED** | Names project `out/SILICIUM_UEFI-windows11.fd`; symlink does not touch it |
| 14 | Disk Gate 6-replaced: fresh free ≥ `7441920000` B pre-copy (FD12SPEC2 §5) | **UNAFFECTED** (live recheck still binding) | Snapshot this lane: df free 8143691776 B ≥ 7441920000 PASS-at-snapshot only; FD12SPEC2: checked "on a fresh reading at build time, never from the 13989396480 snapshot" |
| 15 | Gate 3B MODE-B eligibility: in-tree GenFw exec + in-tree `MdeModulePkg` (FD12SPEC2 §1) | **UNAFFECTED** (eligibility yes; MODE-B still known-negative) | In-tree paths untouched by symlink; FD12SPEC2 §2 step 3 imported verdict stands: MODE-B executed by R09FD3, STOP NEGATIVE at Gate 9, "not a cure and not a retry path" |
| 16 | FD verify + pack tokens: 3145728 B, `**89**` descriptors, heap name `DXE Heap 0x9A917000+0x012E9000`, pack name `out/Mu-a71-boot12-fd12.img`, collision sha `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5` (FD12SPEC2 §6 via v1) | **UNPROVEN** (downstream of row 11) | All require a produced FD; none is fed by the symlink itself. Collision/pack tokens unaffected as literals (`scripts/pack-bootimg.py`, header v1, gzip `mtime=0`) |
| 17 | RELEASE8 chain tokens L1–L5 (`CHAIN-L1-FEED-NAME=PRESENT-SYMLINK`, `CHAIN-L2-GENFW-BINARY=PRESENT`, `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK`, L4/L5 absent) | **MIXED**: L1–L3 YES-SYMLINK, L4/L5 UNPROVEN | "`READINESS-CHAIN: BLOCKED-L4` — L1 name resolves by symlink, L2 GenFw binary linked by the sibling GENFW3 make …, L3 content reachable at the expected path through that symlink; L4 R09 retry ABSENT-BUILD is still the next blocker" (RELEASE8 §2); R09FD4 still ABSENT at this lane snapshot (header block) |

Count check: YES-SYMLINK outright rows 1,3,4,5,6,7 (6); NAME-ONLY row 2 (1);
CONDITIONAL rows 8,9,10 (3); UNPROVEN rows 11,16 (2); UNAFFECTED rows
12,13,14,15 (4); MIXED row 17 (1). Total 17.

### Symlink-semantics risk list (tokens assuming REAL dir — FD12SPEC2/3 flags)

- **SR1 Write-through.** Token assumption: expected feed dir is a real
  dir owned by its name; writes under it stay in that tree. Reality:
  any write via `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/...`
  writes into real tree `mu_basecore-89034cbb` (e.g. GENFW3 make ran in
  the target `BaseTools/Source/C` and its `bin/GenFw` is visible via
  both names). A future build/tool writing `Build/`, `Conf/*.txt`,
  objects, or `.git` state via the expected path mutates the found
  clone, not an `8f10084c` tree — dirty-tree / provenance risk.
  Mitigation is procedural (build writes go to tmp-copy scratch per
  FD12SPEC v1 §2; record feed tree state before/after), not a token fix.
- **SR2 Path canonicalization (rows 8–10).** `test -d`/`test -x` follow
  the symlink, so FD12SPEC2 §1 shell checks pass identically — but any
  `realpath`/`Path.resolve()`/tool-side canonicalization prints
  `mu_basecore-89034cbb`, breaking literal header-token and
  single-root string checks, or masking a genuinely mixed setup.
  Gate 8 must compare canonical roots (`realpath(MU_EDK2_DIR)` ==
  `realpath(EDK_TOOLS_PATH/..)`), extra to the literal spec text.
- **SR3 Name/commit split (row 2).** 46 files/90 lines hardcode the
  `8f10084c` path (FEEDDECIDE census via FEEDRESTORE7) — the symlink
  keeps them valid, but every such path now silently means commit
  `cfb93724a06ff86ff5ba971413368a7809ee42a5`, not `8f10084c`. R08/R11
  rc0 precedent was on the real config feed; its transfer to
  `cfb93724…` is extrapolation (GENFW2 §4: same GenFds line numbers
  519/620/134 in found tree, different commit). Unproven until build.
- **SR4 Symlink fragility.** Relative target `mu_basecore-89034cbb`
  (FEEDRESTORE7: "`os.readlink` == `mu_basecore-89034cbb`") is portable
  only inside the feeds dir; sibling feed-cleanup/disk lanes
  (TMPRM/DISKGUARD context in GENFW3 G4) can delete/retarget either
  entry. `test -d` alone cannot distinguish real dir from symlink —
  §2 B1 adds explicit `lexists`/`islink`/`readlink` checks.
- **SR5 Wrapper/`..` resolution.** GENFW2 §2 wrapper fallback
  (`GenericShellWrapper` lines 7–15: `$EDK_TOOLS_PATH/Source/C/bin`
  elif `$dir/../../Source/C/bin/$cmd`) — `..` after a symlinked dir
  component resolves per-OS rules that can differ from lexical
  expectation. Live GenFw reaches via both paths (GENFW3), but the
  build lane must not assume lexical `..` == expected-tree parent.
- **SR6 `.git` via symlink.** `git -C <expected>` works (GENFW3 G1 rc0)
  and `.git/HEAD` reads `cfb93724…` via expected path, but git
  worktree discovery canonicalizes to the realpath; any `$UEFI`-side
  `git -C` in the canonical script runs in the tmp copy (FD12SPEC2
  §6, script line 159 rsync excludes `.git`), so feed-side git state
  must not be relied on for build provenance (row 2 stands on the
  HEAD file read).

## 2. FD12 invocation sequence spec (words/literals only — NO execution)

Copied from FD12SPEC2/3 (+ FD12SPEC v1 via FD12SPEC2 §6). R09FD4 not
landed (header block): no R09FD4 method imported.

**Step B1 — symlink identity pre-gate (NEW, this spec; closes SR4 gap in
FD12SPEC2 §1):**

```bash
python3 -c "import os; print(sorted(os.listdir('/home/signalss/a71')))"
python3 -c "import os; p='/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c'; print(os.path.lexists(p), os.path.islink(p), os.readlink(p) if os.path.islink(p) else None, os.path.realpath(p))"
python3 -c "print(open('/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/.git/HEAD').read().strip())"
```

Pass: `lexists=True`, `islink=True`,
readlink target token `mu_basecore-89034cbb`, realpath ends
`/mu_basecore-89034cbb`, HEAD ==
`cfb93724a06ff86ff5ba971413368a7809ee42a5`. Any other target/HEAD:
STOP NEGATIVE pre-copy (present-but-different feed is not a silent
MODE-B switch, FD12SPEC2 §2 step 1). Record HEAD as
name≠commit (row 2), never as `8f10084c` restored.

**Step B2 — Gate 3A feed pre-gate, exact FD12SPEC2 §1 lines:**

```bash
test -d /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c && echo CONFIG_FEED_OK || echo CONFIG_FEED_FAIL
test -x /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/C/bin/GenFw && echo CONFIG_GENFW_EXEC_OK || echo CONFIG_GENFW_EXEC_FAIL
test -d /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/MdeModulePkg && echo CONFIG_MDE_OK || echo CONFIG_MDE_FAIL
test -d /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/MdeModulePkg/Library/BrotliCustomDecompressLib/brotli/c/include && echo CONFIG_BROTLI_OK || echo CONFIG_BROTLI_FAIL
```

Plus GenFw size token recheck (words): size via expected path ==
335784, exec bit set, ELF magic `7f454c46` — read-only stat/magic, no
GenFw execution (GENFW3 §VERIFY form). Then MODE-A branch per
FD12SPEC2 §2 step 2 (no `MU_EDK2_DIR=` override; add `-u MU_EDK2_DIR
-u EDK_TOOLS_PATH -u PACKAGES_PATH -u UNIXNU_PACKAGES`); MODE-B /
present-but-broken STOP branches unchanged (FD12SPEC2 §2 steps 1,3,5);
Gate 8 mixed FORBIDDEN with SR2 canonical-root comparison added.

**Step B3 — Gate 3A-GenFds presence-only, exact FD12SPEC3 §2 lines:**
`FEED_GENFDS_FFS_OK` / `FEED_GENFDS_SECTION_OK` test lines,
`head -n 20` on both feed GenFds files, and the three `grep -n`
emitter-string lines (`Trying to apply common rule`,
`Packing binaries from inf file`, `is not same with file type`) —
copied verbatim from FD12SPEC3 §2. Pass = both files present + all
three strings found; feed line numbers recorded, not pinned to
519/620/134. Absent string/file with feed root present = STOP
NEGATIVE pre-copy. Presence-only limit stands (FD12SPEC3 §2).

**Step B4 — unchanged pre-gates (FD12SPEC2 §§4–6, v1 via reference):**
script sha pin `f047066b…5695e`, patches 14/14 (two excluded patches
never applied), DWC3 vendor 5/5, merged8 DSL pins, Gate 7 10-file
sentinel table + 7A in-tree HEAD
`b4c49a7fbd6172980d61960cb5a8eea5832b1fae` + 7B canonical FD
`b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`
3145728 B before copy, disk fresh ≥ `7441920000` B (never from
snapshot). Any fail = STOP pre-copy.

**Step B5 — build, caps literal (FD12SPEC v1 §2 via FD12SPEC2 §6):**
tmp copy only under scratch `tmp/phase-fd12/`; only three allowed
tmp-copy edits (SCRATCH re-guard, EDK2 `-n 2` cap, FD output
`out-fd/SILICIUM_UEFI-fd12.fd`); `bash -n` before running; canonical
defaults (no `MERGED8_DSDT`/`MERGED7_DSDT`/`MERGED6_DSDT` override, no
`FD11_ALLOW_NO_HEAP2`, heap-fix tokens script lines 221–222 verbatim).
Caps:

```
export MAKEFLAGS=-j2
timeout 1500 nice -n 10 env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT \
  -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE \
  -u MU_EDK2_DIR -u EDK_TOOLS_PATH -u PACKAGES_PATH -u UNIXNU_PACKAGES \
  bash tmp/phase-fd12/fd-build-fd12.sh > logs/phase-fd12-build.log 2>&1
```

(MODE-A feed `-u` additions per FD12SPEC2 §2 step 2.) Post-staging
header check per rows 8–10 with SR2 canonical-root comparison: single
chosen root (expected path or its realpath, both recorded) for the
feed portion; in-tree path in `PACKAGES_PATH` feed portion = Gate 8
STOP. No higher parallelism anywhere (`-j2`/`-n 2`/`nice -n 10`).

**Step B6 — STOP v2 scan (FD12SPEC3 §1, binding):** case-sensitive
exact-substring scan of the FD12 EDK2 build log and any verbose diag
log captured by the lane for Table A any-match:
S1 `File Type 'PE32' of File ScmDxe.efi in Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same with file type 'DXE_DEPEX' from Rule in FDF`;
S2 `Trying to apply common rule RULE.COMMON.DXE_DRIVER.BINARY for INF Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf`;
S3 `Packing binaries from inf file : Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf`.
Any-match = STOP NEGATIVE (no FD/img claim, verify+pack NOT RUN,
canonical-FD sentinel-after re-sha, lane ends, no retry improvisation,
no FDF/INF/`ScmDxeLA` edits, no mixed swap). Table B/C tokens
(`VERDICT-A-IN-TREE-GENFDS`, `Want To Find Rule Name is : RULE.COMMON.DXE_DRIVER.BINARY`,
header tokens) are provenance/context, NOT STOP triggers.

**Step B7 — FD verify (v1 §3 via FD12SPEC2 §6, literals):** size
exactly 3145728 B; sha256 record-and-pin (no pre-pinned FD12 sha);
descriptor counts **89** both methods — (a) source regex 8-field
descriptor tokens in built-tree `MemoryMapLib.c` == 89, (b) FD parse
stride 0x48 from `SEC DEBUG/LOG` at `0xc070`, Name[32]+Addr/Len u64
== 89; raw strings `DXE Heap\0` 2 / `DXE Heap Upper` 0; inner parsed
`DXE Heap 0x9A917000+0x012E9000` (heap name exact `DXE Heap` at
0x9A917000, Conv — the script line 222 token); `WLAN MSA` raw 1 /
inner 1. Canonical-FD sentinel-after re-sha must still equal 7B.

**Step B8 — pack (v1 §4 via FD12SPEC2 §6, literals):**
`scripts/pack-bootimg.py` header v1 gzip `mtime=0`, only
`--fd`/`--out`/`--work-dir` names change:

```
python3 scripts/pack-bootimg.py \
  --fd tmp/phase-fd12/out-fd/SILICIUM_UEFI-fd12.fd \
  --out out/Mu-a71-boot12-fd12.img \
  --work-dir tmp/phase-fd12/work-pack
```

If `out/Mu-a71-boot12-fd12.img` already exists at build time: STOP,
pick new distinct name; never overwrite `out/Mu-a71-boot12.img`
(sha256 `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5`).
Pack-verify: header `ANDROID!` v1; gzip decompresses to EOF mtime 0;
plain 3146192 B = BootShim 464 B byte-equal + FD **byte-equal**
(embedded==FD check: embedded FD tail `cmp` vs B7 pinned sha);
embedded raw `WLAN MSA` 1 / `DXE Heap\0` 2 / `DXE Heap Upper` 0.
Flash gate unchanged (§5 v1): not part of build, explicit user
go-ahead + pit-parse BOOT size ≥ img size, `BOOT-SIZE-NOT-FOUND` = STOP.

## 3. Open risks ranked

1. **R1 GenFds class-a unproven + commit transfer (rows 2,11).**
   Highest. Feed GenFds presence/strings at `cfb93724…` (rows 6–7)
   do not prove it packs `ScmDxeLA`; SCMDIAG class (a) verdict is on
   in-tree GenFds `b4c49a7f…`, and the R08/R11 rc0 precedent is the
   real `8f10084c` feed, not this symlink target. Only a real MODE-A
   build log with no S1/S2/S3 match closes it. GenFw 335784B exec
   (row 3) clears only the script gate/bare-name lookup (GENFW2 §4,
   GENFW3 §STATE) — GenFw swap/production is not the class-a fix.
2. **R2 Symlink write-through (SR1).** Any build-phase write via the
   expected path lands in real `mu_basecore-89034cbb`, mutating the
   found clone (dirty state, `bin/` artifacts already landed there by
   GENFW3). Build writes must stay in tmp-copy scratch (B5); feed
   state recorded before/after; a polluted feed tree invalidates
   row 2 provenance for the next lane.
3. **R3 Canonicalization false mixed/false pass (SR2, rows 8–10).**
   Literal FD12SPEC2 header/single-root checks assume real dirs.
   Canonicalized paths break the literal token or hide mixing.
   Closed procedurally by B1+B5 canonical-root comparison; remains
   a live trap for any check copied without it.
4. **R4 PcdDxe PDB GUID non-determinism — accepted token.** REPRO8:
   exactly 8 differing bytes, "first 8 bytes of the PE32 CodeView
   PDB70 GUID (lld PDB build-id: xxHash64 of the PDB contents, LE)",
   inner FV otherwise byte-identical, raw FD differs by 1057976 B
   solely by LZMA cascade. Accepted FD12 token: record-and-pin sha
   (B7) is the identity claim for this build; a future rebuild sha
   differing only by that 8 B PcdDxe GUID field is NOT a failure and
   NOT a STOP by itself (`SOURCE_DATE_EPOCH` alone cannot fix it;
   1-line stamp/strip fix spec exists in REPRO8, not in FD12 spec).
   Do not pin a pre-build FD12 sha.
5. **R5 R09FD4 in-flight import hazard (header block).** Audit
   ABSENT, build log growing at snapshot. Its R09-only method must
   not leak into FD12 canonical (89-desc/heap-fix literals in B7);
   when it lands, its MODE-A PASS/FAIL verdict changes row 11
   evidence and must be imported verbatim before any FD12 run.
6. **R6 Disk volatility (row 14).** Snapshot 8143691776 B ≥ 7441920000
   but df moved ~0.75 GB between this lane's two reads (sibling
   activity; DISKGUARD2 volatile margin). B4 fresh recheck binding;
   no reliance on this snapshot.
7. **R7 Symlink retarget/deletion (SR4).** Relative symlink +
   sibling feed-cleanup lanes: B1 recheck (lexists/islink/readlink/
   HEAD) at build time is the only guard; a retargeted link passes
   FD12SPEC2 §1 `test -d` checks silently without B1.

## Harness / cleanup (this spec lane)

`scripts/test-fd12spec4.py` (stdlib, bounded reads only): audit tokens
(335784 token incl. `GENFW_SIZE=335784`, readlink target token
`mu_basecore-89034cbb`, HEAD `cfb93724a06ff86ff5ba971413368a7809ee42a5`,
S1/S2/S3 exact substrings, `STOP NEGATIVE`, `VERDICT-A-IN-TREE-GENFDS`,
`FEED_GENFDS_FFS_OK`/`FEED_GENFDS_SECTION_OK`, the 17-row count token,
SR1–SR7 / R1–R7 tokens, B1–B8 step tokens, `7441920000`, `**89**`,
3145728, `0x48`, `0xc070`, `0x9A917000`, pack name + collision sha,
PcdDxe PDB GUID accepted token, R09FD4 snapshot-or-absent wording);
live checks (symlink lexists/islink/readlink/realpath/isdir, HEAD via
`.git/HEAD` file, GenFw via expected path size 335784 + exec + ELF
magic ≤4KB, GenFds files present + emitter strings, `MdeModulePkg` +
brotli present, disk ≥7441920000 printed/asserted live; R09FD4 state
printed snapshot-or-absent without asserting absent, so a sibling
landing does not false-fail the harness). `--seed`: flip `335784` →
`335785` in a tmp audit copy under `tmp/phase-fd12spec4/`; seeded
verify must FAIL rc1, production audit untouched (sha before/after),
seed copy + scratch dir removed by the harness.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-fd12spec4.py` | PASS rc0 | `logs/phase-fd12spec4-harness.log` |
| `nice -n 10 python3 scripts/test-fd12spec4.py --seed` | FAIL rc1 expected | `logs/phase-fd12spec4-seed.log` |
| post-cleanup harness | PASS rc0 | `logs/phase-fd12spec4-harness-postclean.log` |
| post-cleanup `--seed` | FAIL rc1 expected | `logs/phase-fd12spec4-seed-postclean.log` |

Cleanup: `tmp/phase-fd12spec4/` deleted, verified absent
(`logs/phase-fd12spec4-cleanup.log`). Deliverables only: this audit,
`scripts/test-fd12spec4.py`, `logs/phase-fd12spec4-*.log`. No build run.
