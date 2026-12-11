# FD12SPEC2 audit — delta spec over FD12SPEC v1 for gone config feed (static, NO build)

Lane FD12SPEC2. Delta spec only: no build, no compile, no pack, no flash,
no QEMU/emulation, no git ops this lane. `FD12SPEC-AUDIT.md` (v1) unedited;
this file replaces/adds only the items in §§1–5 below, everything else in
v1 stands by reference (§6). Scratch only `tmp/phase-fd12spec2/`
(harness `--seed` tmp audit copy), deleted and verified absent at end.
Logs: `logs/phase-fd12spec2-*.log`.
Sources read: `FD12SPEC-AUDIT.md` (v1 §§1–5),
`GENFWDIAG-AUDIT.md` (config feed absent, in-tree GenFw, R08/R11
config-feed method, R09 attempt2 mixed-override ScmDxe diag),
`R09FD2-AUDIT.md` (STOP record tokens, sentinel/canonical-FD pins),
`ASSETS2-AUDIT.md` (13989396480B snapshot, R11FD2 7441920000 gate record),
`scripts/fd-build-windows11.sh` (lines 134–135 GenFw gate, 296–300
`EDK_TOOLS_PATH`/`PACKAGES_PATH` derivation). Every delta item carries
its SOURCE; a step with no source is out of spec.

**R09FD3 snapshot-or-absent (updated at lane end):** `R09FD3-AUDIT.md`
was ABSENT at this lane's first bounded exists check (sibling build
still running) and PRESENT by lane-end cleanup check, so its MODE
decision is imported verbatim here and supersedes §2 where they
conflict. Imported decision (R09FD3-AUDIT.md headline + §Feed mode
decision, verbatim excerpts):
"MODE-B consistent in-tree feed did NOT cure the ScmDxeLA failure";
config feed absent "forced MODE-B pure
in-tree"; "**MODE-B pure in-tree chosen** (config feed absent with
GenFw → MODE-A unavailable)"; "Mixed mode forbidden and not used";
STOP reason: "MODE-B pure in-tree feed still rejected by platform FDF
(ScmDxeLA PE32/DXE_DEPEX line above) — feed *consistency* (single
scratch copy, zero config-feed refs) does not cure it; the in-tree
commit `b4c49a7fbd6172980d61960cb5a8eea5832b1fae` itself mismatches,
unlike the absent config feed `mu_basecore-8f10084c` used by R08/R11",
which "refutes the mixing-only hypothesis for this symptom"; State:
"Next attempt requires the restored config feed `mu_basecore-8f10084c`
per GENFWDIAG fix spec §1 (coordinator-owned), not another in-tree
mode." Consequence for §2: MODE-B below is defined as attempted/tested
shape, but it is a known-negative branch — no FD12 lane may present
MODE-B as a cure for the ScmDxe GATE 9 token; if config feed is absent,
expected MODE-B outcome is STOP NEGATIVE (§3) and escalation is feed
restoration. Binding rule for any future FD12 build still applies:
re-check `R09FD3-AUDIT.md` before the run and import its MODE decision
verbatim.

**Live bounded snapshot this lane** (listdir/exists/exec-bit only, no
recursive scans, §§1 commands below): `/home/signalss/a71` names =
`artifacts, hakios, hakios-devices, tmp, uefi, xnu-12377-hakios,
xnu-12377-hakios-deps` (no `UniXNU`); config-feed GenFw ABSENT (whole
`/home/signalss/a71/UniXNU` gone, GENFWDIAG row 1a); in-tree GenFw
PRESENT exec at `/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw`
(GENFWDIAG row 2a); in-tree brotli `c/include` ABSENT (GENFWDIAG row 2d).
Snapshot branch therefore = MODE-B candidate (§2), config feed absent —
and R09FD3 PRE-GATE A recorded the identical listdir/GenFw-absent
result and chose MODE-B (imported above). No build was run in *this*
lane; the MODE-B execution evidence is R09FD3's (§3).

## 1. Feed pre-gate spec — NEW Gates 3A/3B (SOURCE: GENFWDIAG-AUDIT.md rows 1–2, fix spec §3; v1 §1 gate 3)

Run before any copy/patch, both modes. Bounded checks only (single
`listdir`, fixed-path exists/exec), exact lines:

```bash
python3 -c "import os; print(sorted(os.listdir('/home/signalss/a71')))"
test -d /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c && echo CONFIG_FEED_OK || echo CONFIG_FEED_FAIL
test -x /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/C/bin/GenFw && echo CONFIG_GENFW_EXEC_OK || echo CONFIG_GENFW_EXEC_FAIL
test -d /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/MdeModulePkg && echo CONFIG_MDE_OK || echo CONFIG_MDE_FAIL
test -d /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/MdeModulePkg/Library/BrotliCustomDecompressLib/brotli/c/include && echo CONFIG_BROTLI_OK || echo CONFIG_BROTLI_FAIL
test -x /home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw && echo INTREE_GENFW_EXEC_OK || echo INTREE_GENFW_EXEC_FAIL
test -d /home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg && echo INTREE_MDE_OK || echo INTREE_MDE_FAIL
python3 -c "import os,stat; p='/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw'; print(os.path.isfile(p), bool(os.stat(p).st_mode & 0o111) if os.path.exists(p) else False)"
```

Python equivalents (same bounded checks, for harness-style rechecks):

```python
import os
print(sorted(os.listdir("/home/signalss/a71")))
for p in ("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/C/bin/GenFw",
          "/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw"):
    print(p, os.path.exists(p))
```

Gate 3A (config feed, decides MODE-A eligibility): feed root
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` present AND
its `BaseTools/Source/C/bin/GenFw` present with exec bit AND
`MdeModulePkg` present AND brotli `c/include` present (GENFWDIAG fix
spec §3 asserts the same four pre-copy shapes, at the config feed).
Gate 3B (in-tree, decides MODE-B eligibility): in-tree GenFw path
`/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw`
present with exec bit AND in-tree `MdeModulePkg` present. The in-tree
brotli gap (empty `brotli/`, `c/include` ABSENT, GENFWDIAG row 2d) is a
recorded known risk for MODE-B, not a 3B pass/fail item; it must not be
"fixed" by borrowing dirs from any other feed (that is mixed, §2).

## 2. MODE decision tree — Gate 3 replaced, Gate 8 added (SOURCE: GENFWDIAG-AUDIT.md rows 3–5 + fix spec; R09FD2-AUDIT.md Build deviations; script lines 134–135, 296–300)

Step 1. Run §1. If config feed root is present but any other 3A item
fails (GenFw exec, `MdeModulePkg`, brotli include): STOP NEGATIVE
pre-copy. A present-but-broken config feed is not a silent MODE-B
switch (GENFWDIAG fix spec §3: substituting another feed without
coordinator approval is not a retry path); escalate per §3.
Step 2. If all 3A items pass: MODE-A (config feed present, the proven
R08/R11 method, GENFWDIAG rows 3a–3b). Invocation shape: no
`MU_EDK2_DIR=` override, and `-u MU_EDK2_DIR -u EDK_TOOLS_PATH
-u PACKAGES_PATH -u UNIXNU_PACKAGES` added to the v1 §2 `env -u` list
so `config/a71.env` supplies the feed and script line 296 derives
`EDK_TOOLS_PATH="$MU_EDK2_DIR/BaseTools"` (config-feed root). Post-
staging check: build-log header token
`EDK_TOOLS_PATH   = /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools`
must appear, and `PACKAGES_PATH` must contain the config feed and not
the in-tree path (GENFWDIAG fix spec §3).
Step 3. If config feed root is absent (whole `UniXNU` gone) and all 3B
items pass: MODE-B (pure in-tree copy) — imported R09FD3 shape: the
canonical script's whole-tree rsync (line 159) copies SRC
`/home/signalss/a71/uefi/` to scratch `$UEFI`, and both variables point
at the scratch in-tree feed inside that copy:
`MU_EDK2_DIR+EDK_TOOLS_PATH both scratch copy` with
`MU_EDK2_DIR=$SCRATCH/uefi/Mu_Basecore` (FD12 scratch per v1 §2:
`tmp/phase-fd12/uefi/Mu_Basecore`; R09FD3 token verbatim:
`MU_EDK2_DIR=$PWD/tmp/phase-r09fd3/uefi/Mu_Basecore`) and
`EDK_TOOLS_PATH="$MU_EDK2_DIR/BaseTools"` via unchanged script line
296; invocation adds `-u EDK_TOOLS_PATH -u PACKAGES_PATH
-u UNIXNU_PACKAGES` and sets only that `MU_EDK2_DIR`. Pointing
`MU_EDK2_DIR` at the live in-tree path is not MODE-B (R09FD2 attempt 2
shape). Imported verdict: this exact MODE-B shape was executed by
R09FD3 and STOPped NEGATIVE at Gate 9 (§3) — defined here for shape
completeness, known-negative, not a cure and not a retry path (§3
escalation only).
Step 4. Mixed FORBIDDEN in both modes (new Gate 8): `MU_EDK2_DIR` and
`EDK_TOOLS_PATH` resolving to different roots, one root being the
config feed and the other the in-tree/scratch copy, or `PACKAGES_PATH`/
`UNIXNU_PACKAGES` injecting the non-chosen feed, is STOP pre-copy.
"Both scratch copy / both config feed" is the only allowed shape;
post-staging build-log header tokens (`EDK_TOOLS_PATH`, `PACKAGES_PATH`)
must name the single chosen root for the feed portion.
Step 5. If §1 selects neither mode (e.g. in-tree GenFw exec fails while
config feed absent): STOP NEGATIVE pre-copy, nothing copied/applied.

v1 gate-number mapping (v1 `FD12SPEC-AUDIT.md` §1, gates 1–7):

| v1 gate | FD12SPEC2 status |
|---|---|
| 1 script sha, 2 patches 14/14, 4 DWC3 5/5, 5 merged8 DSL | unchanged (§6) |
| 3 env names + path existence | **replaced** by Gate 3A/3B feed pre-gate (§1) + MODE tree (§2); non-feed env items unchanged (§6) |
| 6 disk ≥ 989855744 B | **replaced** by fresh df ≥ 7441920000 pre-copy (§5) |
| 7 sentinels (10-file table) | unchanged table (§6) **extended** by §4 tokens (Gate 7A/7B) |
| — | **added** Gate 8 mixed-feed consistency (§2 step 4), Gate 9 ScmDxe STOP (§3) |

## 3. ScmDxe STOP rule — NEW Gate 9 (SOURCE: GENFWDIAG-AUDIT.md row 5; R09FD2-AUDIT.md Build/STOP reason)

Exact diag token (verbatim, `logs/phase-r09fd2-stop.log:46` /
`logs/phase-r09fd2-edk2diag.log:1601` per GENFWDIAG row 5; same line in
R09FD2-AUDIT.md Build): `File Type 'PE32' of File ScmDxe.efi in Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same with file type 'DXE_DEPEX' from Rule in FDF`
(short form used in both audits: `ScmDxeLA` PE32/DXE_DEPEX, `ScmDxe`).

Rule: if this token appears in any FD12 EDK2 build log (either mode;
observed under R09FD2 attempt2 in-tree substitution and repeated
verbatim under R09FD3's consistent MODE-B scratch feed —
`logs/phase-r09fd3-edk2diag.log:1598-1602`, `BUILD_RC=1` — refuting the
mixing-only hypothesis, R09FD3 STOP reason), then
action = **STOP NEGATIVE**. No FD/img claim, verify+pack NOT RUN
(R09FD2 Verify/Pack shape), canonical-FD sentinel-after re-sha (§4),
exact log lines recorded, lane ends. No retry improvisation in the
same lane: no FDF/INF/`ScmDxeLA` rule edits, no feed reconstruction, no
mixed-feed swap, no re-pin (R09FD2 STOP reason; GENFWDIAG fix spec §4:
no platform edits for ScmDxe).

Escalation spec (coordinator/main agent, outside the build lane):
restore the UniXNU feed from its repo — name only, per GENFWDIAG fix
spec §1: the UniXNU feed source that produced `mu_basecore-8f10084c`,
restored at `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`
with GenFw built/executable, `MdeModulePkg` and brotli `c/include`
present. No clone/fetch steps are specified or invented in this spec.
After restoration, re-run §1; expected branch is MODE-A (§2 step 2).
R09FD3 imported close (verbatim): "Next attempt requires the restored
config feed `mu_basecore-8f10084c` per GENFWDIAG fix spec §1
(coordinator-owned), not another in-tree mode."

## 4. Sentinel updates — Gate 7 extended, 7A/7B (SOURCE: GENFWDIAG-AUDIT.md rows 2c/5; R09FD2-AUDIT.md G1 + sentinel-after)

| # | Sentinel | Token / rule |
|---|---|---|
| 7A | In-tree Mu_Basecore HEAD (`/home/signalss/a71/uefi/Mu_Basecore`, `.git` present there) | `b4c49a7fbd6172980d61960cb5a8eea5832b1fae` — GENFWDIAG row 2c verbatim context: "`git rev-parse HEAD` = `b4c49a7fbd6172980d61960cb5a8eea5832b1fae` (`.git` present in-tree; re-verified this lane, record only)", verdict "In-tree HEAD `b4c49a7f…` ≠ feed `8f10084c`"; also R09FD2 Build ("In-tree Mu_Basecore HEAD is `b4c49a7fbd6172980d61960cb5a8eea5832b1fae` ≠ feed `mu_basecore-8f10084c`") and R09FD3 PRE-GATE A/G1 (same HEAD token, rc0, matching GENFWDIAG). Record before copy; any change vs this token before a MODE-B copy = STOP, re-diagnose. |
| 7B | Canonical FD untouched (`out/SILICIUM_UEFI-windows11.fd`, v1 §2 canonical name) | sha256 `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`, 3145728 B, identical before and after build (R09FD2 G1 "canonical FD `b6444567…132a82` 3145728 B noted before" and sentinel-after "canonical FD untouched `b6444567…132a82` 3145728 B before and after"; re-verified live by bounded read-only sha this lane, same value). Any change = STOP. |

The v1 Gate 7 10-file sentinel table itself is unchanged (§6).

## 5. Disk re-gate — Gate 6 replaced (SOURCE: ASSETS2-AUDIT.md live-free table; R11FD2-AUDIT.md gate record via ASSETS2)

ASSETS2 snapshot (record only, not a live reading): free
**13989396480** B (`df -B1` / harness `DF_FREE` at its snapshot;
R09FD2 G3 cites the same snapshot figures as record-only). Binding
FD12SPEC2 line, both modes, **pre-copy**: fresh free space ≥
**7441920000** B (the R11FD2 gate record, ASSETS2 §1), checked on a
fresh reading at build time, never from the 13989396480 snapshot:

```bash
df -B1 /home/signalss/galaxy-a71-win11arm
python3 -c "import os; s=os.statvfs('/home/signalss/galaxy-a71-win11arm'); print(s.f_bavail*s.f_frsize)"
```

Available column (or python product) < 7441920000 = STOP, free space
first, no copy. Corroboration: R09FD3 G3 fresh gate 10099458048 B
statvfs (`df -B1` Available 10099449856 B) ≥ 7441920000 PASS under that
same line. This replaces v1 gate 6's 989855744 B as the binding
minimum (989855744 remains v1 historical text only; passing it alone
no longer passes Gate 6).

## 6. Unchanged v1 items (by reference to FD12SPEC-AUDIT.md, unedited)

- v1 §1 gates 1, 2, 4, 5 and the non-feed half of gate 3 (env names
  only, script sha pin `f047066b…5695e`, patches 14/14 with the two
  excluded patches, DWC3 vendor 5/5, merged8 DSL pins).
- v1 §1 gate 7 10-file sentinel table (paths + pinned shas), extended
  only by §4 above.
- v1 §2 tmp-copy method + J2: scratch `tmp/phase-fd12/`, copy-semantics
  proof (script lines 159/166), the three allowed tmp-copy edits
  (SCRATCH re-guard, EDK2 `-n 2` cap, FD output
  `out-fd/SILICIUM_UEFI-fd12.fd`), `bash -n` before running,
  canonical-defaults assertions (no `MERGED8_DSDT`/`MERGED7_DSDT`/
  `MERGED6_DSDT` override, no `FD11_ALLOW_NO_HEAP2`, heap-fix tokens
  lines 221–222), J2 command block (`MAKEFLAGS=-j2`, `timeout 1500`,
  `nice -n 10`, `env -u …` list — §2 above adds only the four feed-var
  `-u` names and the MODE-B `MU_EDK2_DIR=<scratch-copy>` token).
- v1 §3 FD verify: size exactly 3145728 B, record-and-pin sha method,
  descriptor counts **89** both methods (source regex; FD parse stride
  0x48 from `SEC DEBUG/LOG` at `0xc070`), raw strings `DXE Heap\0` 2 /
  `DXE Heap Upper` 0, inner parsed `DXE Heap 0x9A917000+0x012E9000`,
  `WLAN MSA` raw 1 / inner 1.
- v1 §4 BOOT12PACK pack steps: `scripts/pack-bootimg.py`, header v1,
  gzip `mtime=0`, only `--fd`/`--out`/`--work-dir` names change;
  distinct output name **`out/Mu-a71-boot12-fd12.img`**; collision
  handling unchanged — `out/Mu-a71-boot12.img` already used by
  BOOT12PACK (img sha256
  `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5`),
  never overwrite it, and if `out/Mu-a71-boot12-fd12.img` already
  exists at build time STOP and pick a new distinct name; pack-verify
  lines (header, gzip EOF/mtime, BootShim 464 B byte-equal, embedded
  FD byte-equal, embedded WLAN/Heap counts) as in v1 §4.
- v1 §5 flash gate: not part of the build, explicit user go-ahead +
  pit-parse BOOT size ≥ img size, `BOOT-SIZE-NOT-FOUND` = STOP, never
  invented.

## Harness / cleanup (this spec lane)

`scripts/test-fd12spec2.py` (stdlib, bounded reads only): audit tokens
(`MODE-B`, `MODE-A`, in-tree GenFw path
`/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw`,
`ScmDxe` + exact PE32/DXE_DEPEX diag token, `STOP NEGATIVE`,
`mu_basecore-8f10084c`, `mixed FORBIDDEN`, `MU_EDK2_DIR`,
`EDK_TOOLS_PATH`, in-tree HEAD sha full token
`b4c49a7fbd6172980d61960cb5a8eea5832b1fae`,
canonical FD sha full token
`b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`, disk 13989396480 /
7441920000 / replaced 989855744, boot12 collision sha
`81fbd008…`, distinct pack name, R09FD3 imported MODE decision
verbatim excerpts + known-negative MODE-B close),
live bounded checks (single `listdir` of `/home/signalss/a71`, in-tree
GenFw exists+exec). `--seed`: flip `MODE-B` → `MODE-A` in a tmp audit
copy under `tmp/phase-fd12spec2/`; seeded verify must FAIL rc1,
production audit untouched (sha before/after), seed copy + scratch
dir removed by the harness.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-fd12spec2.py` | PASS rc0 | `logs/phase-fd12spec2-harness.log` |
| `nice -n 10 python3 scripts/test-fd12spec2.py --seed` | FAIL rc1 expected | `logs/phase-fd12spec2-seed.log` |
| post-cleanup harness | PASS rc0 | `logs/phase-fd12spec2-harness-postclean.log` |
| post-cleanup `--seed` | FAIL rc1 expected | `logs/phase-fd12spec2-seed-postclean.log` |

Cleanup: `tmp/phase-fd12spec2/` deleted, verified absent
(`logs/phase-fd12spec2-cleanup.log`). Deliverables only: this audit,
`scripts/test-fd12spec2.py`, `logs/phase-fd12spec2-*.log`. No build run.
