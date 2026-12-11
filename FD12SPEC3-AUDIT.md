# FD12SPEC3 audit — delta over FD12SPEC2: STOP rule v2 with SCMDIAG GenFds tokens (static, NO build)

Lane FD12SPEC3. Delta spec only: no build, no compile, no pack, no flash,
no QEMU/emulation, no git ops this lane. `FD12SPEC-AUDIT.md` (v1) and
`FD12SPEC2-AUDIT.md` unedited; this file replaces/adds only §§1–2 below,
everything else in FD12SPEC2 stands by reference (§4). Scratch only
`tmp/phase-fd12spec3/` (harness `--seed` tmp audit copy), deleted and
verified absent at end. Logs: `logs/phase-fd12spec3-*.log`.
Sources read: `FD12SPEC2-AUDIT.md` (MODE-A/B tree §2, Gate 9 STOP rule
`ScmDxe` PE32≠DXE_DEPEX + escalate-restore §3, unchanged-by-reference §6),
`SCMDIAG-AUDIT.md` (diag emitter: GenFds python via `build.py`,
`FfsInfStatement.py:519/620`, `Section.py:134`; INF DEPEX PRESENT;
class (a) in-tree GenFds `b4c49a7f…` incompatible; GenFw swap
insufficient), `logs/phase-r09fd3-edk2diag.log`,
`logs/phase-r09fd3-stop.log`, `logs/phase-r09fd2-edk2diag.log`,
`logs/phase-r09fd2-stop.log` (relevant diag lines quoted in §1).

**FEEDRESTORE sibling snapshot-or-absent (state only):**
`FEEDRESTORE-AUDIT.md` PRESENT at this lane's read. Its recorded state
(quoted, not re-derived this lane): verdict token
`FEEDRESTORE_VERDICT=STOP-NEGATIVE-FETCH-RC1-FEED-ABSENT`
(FEEDRESTORE-AUDIT.md:3); "Clone restored ≠ feed restored ≠ builds
approved. Feed is FEED_ABSENT; MODE-A remains unavailable."
(FEEDRESTORE-AUDIT.md State). Consequence stated here only: at that
snapshot the config feed `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`
was absent, so §2's feed GenFds header/version check is unverifiable
statically (honest limit §2). No FEEDRESTORE step is imported or
altered by this delta; FD12SPEC2 §3 escalation stands (§4).

## 1. STOP rule v2 — Gate 9 refined with GenFds emitter tokens (SOURCE: SCMDIAG-AUDIT.md §1 + verdict table; logs above)

Match semantics (binding): the STOP set is S1–S3 in Table A. Search is
case-sensitive exact-substring match in the FD12 lane's EDK2 build log
and any verbose diag log captured by the lane (the r09fd2/r09fd3
evidence logs are the verbose `edk2diag` reruns, SCMDIAG §1).
Any-match = STOP NEGATIVE: one match of any one of S1, S2, S3 in either
mode is STOP NEGATIVE (FD12SPEC2 §3 action stands: no FD/img claim,
verify+pack NOT RUN, canonical-FD sentinel-after re-sha, exact log
lines recorded, lane ends; no retry improvisation, no
FDF/INF/`ScmDxeLA` rule edits, no feed reconstruction, no mixed-feed
swap, no re-pin). Tables B/C tokens are provenance/context only and
are NOT build-log STOP triggers (Table C states the exclusions and
why); matching them in an audit or a build-log header is not, alone,
a STOP.

### Table A — STOP tokens (any-match = STOP NEGATIVE)

| ID | Exact log substring | Quoted from (source file) |
|---|---|---|
| S1 | `File Type 'PE32' of File ScmDxe.efi in Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same with file type 'DXE_DEPEX' from Rule in FDF` | `logs/phase-r09fd3-edk2diag.log:1602`; `logs/phase-r09fd2-edk2diag.log:1601`; also `logs/phase-r09fd3-stop.log:31`, `logs/phase-r09fd2-stop.log:46`; SCMDIAG-AUDIT.md §1 diag block; FD12SPEC2 §3 Gate 9 token (unchanged core) |
| S2 | `Trying to apply common rule RULE.COMMON.DXE_DRIVER.BINARY for INF Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf` | `logs/phase-r09fd3-edk2diag.log:1598`; `logs/phase-r09fd2-edk2diag.log:1597`; `logs/phase-r09fd3-stop.log:27`, `logs/phase-r09fd2-stop.log:42`; SCMDIAG-AUDIT.md §1. Emitter (Table B P2): the `:620` format string with `%s`=`RULE.COMMON.DXE_DRIVER.BINARY`, `%s`=this INF |
| S3 | `Packing binaries from inf file : Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf` | `logs/phase-r09fd3-edk2diag.log:1600`; `logs/phase-r09fd2-edk2diag.log:1599`; `logs/phase-r09fd3-stop.log:29`, `logs/phase-r09fd2-stop.log:44`; SCMDIAG-AUDIT.md §1. Emitter (Table B P3): the `:519` format string |

S1 is the FD12SPEC2 Gate 9 core token, byte-identical in both diag
logs; S2/S3 are the two immediately preceding GenFds verbose lines for
the same INF in the same diag blocks (`Want To Find Rule Name is :
RULE.COMMON.DXE_DRIVER.BINARY` at `logs/phase-r09fd3-edk2diag.log:1599` /
`logs/phase-r09fd2-edk2diag.log:1598` is context echo, Table C).

### Table B — Emitter provenance tokens (audit-quoted; NOT searched in build logs)

| ID | Token (verbatim) | Quoted from (source file) |
|---|---|---|
| P1 | `GenFds Python via \`build.py\``, not the GenFw C binary — headline token `VERDICT-A-IN-TREE-GENFDS` at in-tree BaseTools `b4c49a7fbd6172980d61960cb5a8eea5832b1fae`; step verdict: "**GenFds (python, invoked by EDK2 `build.py`) binary-packing for `RULE.COMMON.DXE_DRIVER.BINARY`** … NOT the GenFw C binary, NOT GenFv." Tool path/name is GenFds (python), invoked by `build.py`. | SCMDIAG-AUDIT.md headline + §1 step verdict |
| P2 | `/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/Python/GenFds/FfsInfStatement.py:620`: `GenFdsGlobalVariable.VerboseLogger ('Trying to apply common rule %s for INF %s' % (RuleName, self.InfFileName))` | SCMDIAG-AUDIT.md §1 (emitting code, in-tree `Mu_Basecore/BaseTools/Source/Python`) |
| P3 | `FfsInfStatement.py:519`: `GenFdsGlobalVariable.VerboseLogger( "Packing binaries from inf file : %s" %self.InfFileName)` (same file/directory as P2; SCMDIAG cites the bare `:519` form) | SCMDIAG-AUDIT.md §1 |
| P4 | `/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/Python/GenFds/Section.py:134`: `GenFdsGlobalVariable.VerboseLogger ("\nFile Type \'%s\' of File %s in %s is not same with file type \'%s\' from Rule in FDF" %(File.Type, File.File, FfsInf.InfFileName, FileType))` — this format string, substituted, is S1. Recorded caveat (verbatim sense): `Section.py:134` is a `VerboseLogger` per-type filter log inside `GetFileList`; the fatal exit immediately follows it in both verbose diags (no `EdkLogger.error` line in either log); incompatibility is "localized to in-tree GenFds complex-section handling under that rule, downstream of that call". P4 is provenance for S1, not a claim that line 134 itself exits. | SCMDIAG-AUDIT.md §1 + caveat paragraph |
| P5 | Class (a) ruled in: "in-tree BaseTools `b4c49a7f…` GenFds python (`build.py` → `FfsInfStatement`/`Section.GetFileList`, §1), not the GenFw C binary, fails packing `RULE.COMMON.DXE_DRIVER.BINARY` for this INF; identical INF/binary (same `0888b0f9…` row) packs and builds rc0 on config feed `8f10084c` (R08/R11)" | SCMDIAG-AUDIT.md verdict table, class (a) |

In-tree paths above name the `b4c49a7f…` tree that emitted the diag;
they are provenance, not the MODE-A feed paths (§2 gives the feed
analogues). No `FfsInfStatement.py:519` / `Section.py:134` substring
appears in the r09fd2/r09fd3 logs: P2–P4 occur only as SCMDIAG-quoted
source locations, S1–S3 are their logged emissions.

### Table C — Context / excluded tokens (alone ≠ STOP; do not STOP on these)

| ID | Token (verbatim) | Why excluded / source |
|---|---|---|
| C1 | `Want To Find Rule Name is : RULE.COMMON.DXE_DRIVER.BINARY` | Rule-name echo immediately before S3 in both diag blocks (`logs/phase-r09fd3-edk2diag.log:1599`, `logs/phase-r09fd2-edk2diag.log:1598`); same echo form appears for every other module in the same logs (e.g. `RULE.COMMON.SEC`). Corroborates sequence S2→S3→S1; not a STOP token. |
| C2 | `EDK_TOOLS_PATH   = /home/signalss/a71/uefi/Mu_Basecore/BaseTools` (R09FD2, in-tree) and `EDK_TOOLS_PATH   = /home/signalss/galaxy-a71-win11arm/tmp/phase-r09fd3/uefi/Mu_Basecore/BaseTools` (R09FD3 MODE-B scratch) | Feed/tool-root header identifying which BaseTools ran (SCMDIAG §1 feed tokens, citing `phase-r09fd2-edk2diag.log:6` / `phase-r09fd3-edk2diag.log:7`). Alone ≠ STOP: the successful config-feed header `EDK_TOOLS_PATH   = /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools` (SCMDIAG §3, R08/R11) is the same token shape on a passing build. |
| C3 | `ScmDxe                 TzDxe/ScmDxeLA.inf           PE  49152 depex  18 0888b0f9b3876e4e` (pre-table row); parse block `Begin parsing INF file : Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf`, `BaseName : ScmDxe`, `ModuleType : DXE_DRIVER` | Identical pre-table row in R08FD2/R11FD2 successful builds and in R09FD2/R09FD3 failures (SCMDIAG §3 table; `logs/phase-r09fd3-build.log:381`, `logs/phase-r09fd2-build.log:381`). ScmDxe module token (`ScmDxeLA`, `BaseName : ScmDxe`) proves same INF/binary, never failure by itself. STOP only via Table A. |

## 2. MODE-A pre-gate addition — Gate 3A-GenFds (NEW; SOURCE: SCMDIAG-AUDIT.md §1 emitter paths, feed analogue of FD12SPEC2 §1/§2 Gate 3A)

Addition to FD12SPEC2 §1 Gate 3A (its four checks unchanged, §4): a
MODE-A candidate must also carry the GenFds python pair that emits
Table A. Feed paths (config-feed root
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`):

- `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds/FfsInfStatement.py`
- `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds/Section.py`

Exact read-only check lines (text reads only — never import, execute,
or run GenFds/`build.py`/any feed tool):

```bash
test -f /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds/FfsInfStatement.py && echo FEED_GENFDS_FFS_OK || echo FEED_GENFDS_FFS_FAIL
test -f /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds/Section.py && echo FEED_GENFDS_SECTION_OK || echo FEED_GENFDS_SECTION_FAIL
head -n 20 /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds/FfsInfStatement.py
head -n 20 /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds/Section.py
grep -n "Trying to apply common rule" /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds/FfsInfStatement.py || echo FEED_GENFDS_FFS_RULE_NOT_FOUND
grep -n "Packing binaries from inf file" /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds/FfsInfStatement.py || echo FEED_GENFDS_FFS_PACK_NOT_FOUND
grep -n "is not same with file type" /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds/Section.py || echo FEED_GENFDS_SECTION_TOKEN_NOT_FOUND
```

Python equivalent (same bounded text reads, no execution):

```python
import pathlib
for name in ("FfsInfStatement.py", "Section.py"):
    p = pathlib.Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds") / name
    print(name, p.is_file())
    if p.is_file():
        text = p.read_text(errors="ignore")
        print("\n".join(text.splitlines()[:20]))
        for needle in ("Trying to apply common rule", "Packing binaries from inf file", "is not same with file type"):
            for i, line in enumerate(text.splitlines(), 1):
                if needle in line:
                    print(name, i, needle)
```

Pass condition (MODE-A eligibility, alongside FD12SPEC2 Gate 3A):
both feed GenFds files present AND all three emitter format strings
found by the `grep -n` lines above (`Trying to apply common rule` +
`Packing binaries from inf file` in `FfsInfStatement.py`, `is not same
with file type` in `Section.py`: the §1 P2/P3/P4 format strings).
Record the feed line numbers observed; do NOT require them to equal
the in-tree numbers (`FfsInfStatement.py:519`, `FfsInfStatement.py:620`,
`Section.py:134` are `b4c49a7f…` locations, P2–P4 — feed line numbers
are not stated in any source read this lane and must not be pinned
here). If the feed root is present but either GenFds file or any
emitter string is absent: STOP NEGATIVE pre-copy, per FD12SPEC2 §2
step 1 (present-but-broken config feed is not a silent MODE-B switch;
escalate per FD12SPEC2 §3). If the feed root is wholly absent, the
FD12SPEC2 §2 MODE tree applies unchanged (§4) and this gate is
MODE-A-ineligible by definition, not a pass.

Version/header-token limit (honest): no header/version token for
either GenFds file is quoted in SCMDIAG-AUDIT.md or FD12SPEC2-AUDIT.md,
and at the FEEDRESTORE snapshot (header block) the feed itself is
absent, so a feed version token is unverifiable statically this lane.
Therefore this check is presence-only + emitter-string presence,
beside the `head -n 20` lines above, which the build lane records
verbatim if a header token appears — if a future restored feed's
first lines state a version token, the build lane records it and the
coordinator pins it then; this spec invents no token. The
compatibility guard remains the build-time STOP rule v2 (§1): a
present-but-incompatible feed GenFds is caught by any-match S1–S3,
not by this pre-gate. Presence here proves the emitter pair exists in
the chosen feed; it never proves the pair will pack `ScmDxeLA`.

## 3. Explicit non-fixes (SOURCE: SCMDIAG-AUDIT.md verdict table + fix spec; FD12SPEC2 §2 Gate 8)

- **NF1 INF DEPEX patch: NO.** DEPEX is PRESENT: INF
  `[Depex]` section with `TRUE`, plus explicit
  `DXE_DEPEX|ScmDxe.depex|*` in `[Binaries.AARCH64]`, both files
  present (SCMDIAG §2). Class (b) "RULED OUT as stated" (SCMDIAG
  verdict table). Fix spec verbatim: "**INF DEPEX patch in COPY only
  — NOT RECOMMENDED / not needed**: DEPEX is present (§2)." No INF
  patch is specified by this delta.
- **NF2 GenFw swap: NO (insufficient).** The emitter is GenFds python
  via `build.py`, not the GenFw C binary (Table B P1; SCMDIAG §1,
  §4). Fix spec verbatim: "**Alternate GenFw binary — insufficient alone** … Swapping in the extdep GenFw (349872 B, `d6738f9e1b7e28cf`)
  does not address the GenFds failure." Recorded non-emitter token:
  in-tree GenFw `/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw`
  335744 B sha256 prefix `2055ecdee465e3e4` (SCMDIAG §4) — swapping
  any GenFw binary is not a fix path here.
- **NF3 Mixed feed: NO.** `MU_EDK2_DIR` and `EDK_TOOLS_PATH` resolving
  to different roots, or borrowing GenFds/GenFw/package dirs from the
  non-chosen feed, is mixed FORBIDDEN (FD12SPEC2 §2 step 4, Gate 8:
  "Both scratch copy / both config feed" is the only allowed shape).
  SCMDIAG class (a): "MODE-B (FD3, single consistent in-tree copy)
  refutes mixing-only: consistency does not cure it" — mixed mode is
  neither the cause demonstrated nor a permitted cure.
- **NF4 (recorded ruled-out, no edit):** FDF/module-type mismatch
  edit NO — class (c) "RULED OUT": `MODULE_TYPE = DXE_DRIVER` matches
  `RULE.COMMON.DXE_DRIVER.BINARY`, plain `INF` line at `DXE.inc:7`,
  no RuleOverride (SCMDIAG verdict table + §2). No FDF/INF rule edit
  is specified.

## 4. Unchanged items by reference (FD12SPEC2-AUDIT.md unedited; v1 via its §6)

- MODE tree: FD12SPEC2 §1 Gate 3A/3B + §2 steps 1–5 (MODE-A config
  feed, MODE-B pure in-tree scratch copy known-negative branch,
  Gate 8 mixed FORBIDDEN) stand; §2 above only adds the GenFds pair
  to MODE-A eligibility. Gate 9 action + escalate-restore text
  (FD12SPEC2 §3) stands; only the token set expands (§1 here).
- Sentinels/disk: FD12SPEC2 §4 (7A in-tree HEAD
  `b4c49a7fbd6172980d61960cb5a8eea5832b1fae`, 7B canonical FD sha256
  `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`
  3145728 B) and §5 disk gate (fresh ≥ 7441920000 B pre-copy;
  13989396480 B snapshot record-only; v1 989855744 B replaced) stand.
  v1 gates 1, 2, 4, 5, non-feed half of gate 3, Gate 7 10-file table,
  §2 tmp-copy method/J2, and §5 flash gate stand via FD12SPEC2 §6.
- FD verify (v1 §3 via FD12SPEC2 §6): size exactly 3145728 B,
  descriptor counts **89** both methods (source regex; FD parse
  stride 0x48 from `SEC DEBUG/LOG` at `0xc070`), raw `DXE Heap\0` 2 /
  `DXE Heap Upper` 0, inner `DXE Heap 0x9A917000+0x012E9000`,
  `WLAN MSA` raw 1 / inner 1 — unchanged.
- Pack (v1 §4 via FD12SPEC2 §6): `scripts/pack-bootimg.py`, header v1,
  gzip `mtime=0`, only `--fd`/`--out`/`--work-dir` names change;
  distinct output name **`out/Mu-a71-boot12-fd12.img`**; collision
  handling unchanged — `out/Mu-a71-boot12.img` already used by
  BOOT12PACK (img sha256
  `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5`),
  never overwrite it, and if `out/Mu-a71-boot12-fd12.img` already
  exists at build time STOP and pick a new distinct name; pack-verify
  lines as in v1 §4 — unchanged.

## Harness / cleanup (this spec lane)

`scripts/test-fd12spec3.py` (stdlib, bounded reads of audits/logs
only, no tool execution): audit tokens (`FfsInfStatement.py:519`,
`FfsInfStatement.py:620`, `Section.py:134` + the P4 `Section.py`
format-string token `is not same with file type \'%s\'`, S1/S2/S3
exact substrings, `VERDICT-A-IN-TREE-GENFDS`, `STOP NEGATIVE`,
Any-match semantics, feed GenFds paths + `FEED_GENFDS_FFS_OK` /
`FEED_GENFDS_SECTION_OK` + presence-only limit, NF1–NF3 non-fixes,
`b4c49a7fbd6172980d61960cb5a8eea5832b1fae`, `mu_basecore-8f10084c`,
unchanged `out/Mu-a71-boot12-fd12.img` / collision sha / `**89**` /
`pack-bootimg.py`, FEEDRESTORE snapshot tokens); live log checks
(S1/S2/S3 present in both `phase-r09fd{2,3}-edk2diag.log` diags and
S1 in both stop logs). `--seed`: flip `FfsInfStatement` →
`FfsInfStatementX` in a tmp audit copy under `tmp/phase-fd12spec3/`;
seeded verify must FAIL rc1 (the `FfsInfStatement.py` tokens break),
production audit untouched (sha before/after), seed copy + scratch
dir removed by the harness.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-fd12spec3.py` | PASS rc0 | `logs/phase-fd12spec3-harness.log` |
| `nice -n 10 python3 scripts/test-fd12spec3.py --seed` | FAIL rc1 expected | `logs/phase-fd12spec3-seed.log` |
| post-cleanup harness | PASS rc0 | `logs/phase-fd12spec3-harness-postclean.log` |
| post-cleanup `--seed` | FAIL rc1 expected | `logs/phase-fd12spec3-seed-postclean.log` |

Cleanup: `tmp/phase-fd12spec3/` deleted, verified absent
(`logs/phase-fd12spec3-cleanup.log`). Deliverables only: this audit,
`scripts/test-fd12spec3.py`, `logs/phase-fd12spec3-*.log`. No build run.
