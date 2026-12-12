# SPLITSPEC audit — single-revert split variant specs (B1 next-step prep)

Lane SPLITSPEC. Host-only spec from audits/scripts only. **NO builds run,
NO device ops, no git ops.** Build commands below are spec only, listed
NOT run. Scratch only `tmp/phase-splitspec/` (deleted at end, verified
absent). Gate: these variants are flashed only after BISECT-PROTOCOL
Stage 3 outcome-B1 (memmaprev FULLREV passes DxeCore); prep only here.
Logs: `logs/phase-splitspec-*.log`.

Inputs (all read): `MEMMAPFD-AUDIT.md` (R08/R09/R11 → steps 206–208,
heap-fix literal rc1 R11-anchored, pristine-descriptor semantic kept,
82-desc FULLREV), `BISECT-PROTOCOL.md` Stage 3 B1 (single-revert splits
next, DT-10 order), `HAKIOSDIFF-AUDIT.md` rows R08/R09/R11 (root file;
brief path `acpi/HAKIOSDIFF-AUDIT.md` does not exist),
`acpi/R08TRACE-AUDIT.md`, `acpi/R0911TRACE-AUDIT.md` (per-R effects and
deltas), `acpi/ROWSTRIAGE-AUDIT.md` (R08 PRE-DxeCore-RED row),
`SECLOGFD-AUDIT.md` + `MEMMAPFD-AUDIT.md` (tmp script copy method),
`scripts/fd-build-windows11.sh` steps 200–215 verbatim (quoted below),
patch bodies `patches/a71pkg-memmap-{msa,fwregions,reserved,reserved2}.patch`,
`patches/memmap-heap-fix.patch`, `patches/memmap-heap2-fix.patch`.

## Step map (verbatim fd-build lines 206–208, 209, 221–222, 228)

```
206: apply_patch memmap-msa "$PATCH_MSA" "$MEMMAP_C_REL" fatal
207: apply_patch memmap-fwregions "$PATCH_FW" "$MEMMAP_C_REL" fatal
208: apply_patch memmap-reserved "$PATCH_RES" "$MEMMAP_C_REL" fatal
209: apply_patch memmap-reserved2 "$PATCH_RES2" "$MEMMAP_C_REL" fatal
221: apply_patch memmap-heap-fix "$PATCH_HEAP" "$MEMMAP_C_REL" fatal
222: grep -q '{"DXE Heap", 0x9A917000' "$UEFI/$MEMMAP_C_REL" || fail "memmap-heap-fix: exact DXE Heap descriptor missing in MemoryMapLib.c"
228: if [ -f "$PATCH_HEAP2" ]; then
229:   apply_patch memmap-heap2-fix "$PATCH_HEAP2" "$MEMMAP_C_REL" fatal
```

| Row | Patch file | fd-build step | Delta (R0911TRACE) |
|---|---|---|---|
| R08 | `a71pkg-memmap-msa.patch` | 206 memmap-msa | 71→73, +2 |
| R09 | `a71pkg-memmap-fwregions.patch` | 207 memmap-fwregions | 73→75, +2 |
| R11 | `a71pkg-memmap-reserved.patch` | 208 memmap-reserved | 75→78, +3 |
| R12 (kept all variants) | `a71pkg-memmap-reserved2.patch` | 209 memmap-reserved2 | 78→89, +11 |
| R18 (heap-fix) | `memmap-heap-fix.patch` | 221 memmap-heap-fix | 89→89, rename only |

Arithmetic recompute: pristine 71 +2+2+3+11 = 89 canonical.
FULLREV (MEMMAPFD, 206+207+208 omitted): 89−2−2−3 = 82 ✔ controls.

## Dependency probe — literal single omission is NOT buildable as-is

Patch replay on tmp copies of pristine `MemoryMapLib.c` under scratch
(not a build; `logs/phase-splitspec-depprobe.log`):

| Sequence | Literal result |
|---|---|
| canonical control | all rc0, 89 desc |
| omit only 206 (R08) | 207 fwregions **rc1** (anchors R08 comment/head/`0x9A880` Upper), 208 rc1, heap-fix rc1, heap2 rc1; 209 rc0 |
| omit only 207 (R09) | 208 reserved **rc1** (anchors R09 ADSP/NPU/`0x9A900` Upper), heap-fix rc1, heap2 rc1; 209 rc0 |
| omit only 208 (R11) | 206/207/209 rc0 (86 desc); heap-fix **rc1** (anchors R11 IPA lines + `0x9A917000` tail), heap2 rc1 |
| omit 206–208 (FULLREV control) | 209 rc0 (82 desc); heap-fix/heap2 rc1 (MEMMAPFD deviation, replicated) |

Consequence: each variant spec below = omit the named `apply_patch`
step in a tmp script copy **plus** a tmp-only re-anchored patch for the
next step in the anchor chain (coordinator/build-lane owned, scratch
only, never `patches/`), plus heap-fix handling per MEMMAPFD deviation
(neutralize literal step + semantic rename/kept descriptor + substituted
grep asserts). Descriptor targets below are partition-exact emissions.

## 1. Variant specs (single-revert: revert one, keep other two effects)

Count column: brief arithmetic `89 − delta` / partition-exact semantic
count. They differ only for V-R08only (interaction term, see note).

| Variant | Omit step | Keep steps (effects) | Heap-fix handling | Count brief / partition | WLAN MSA | Heap tokens |
|---|---|---|---|---|---|---|
| V-R08only | omit 206 | 207, 208 (re-anchored), 209 | literal applies | 87 brief / 88 partition | absent | Heap 2/0 |
| V-R09only | omit 207 | 206, 208 (re-anchored), 209 | literal impossible, head semantic | 87 brief / 87 partition | present | Heap 2/1 |
| V-R11only | omit 208 | 206, 207, 209 (all literal) | literal impossible, rename semantic | 86 brief / 86 partition | present | Heap 2/0 |

Heap tokens = raw FD counts `DXE Heap\0` / `DXE Heap Upper`
(brief target Heap 2/0 all; V-R09only exception proven below).

### V-R08only — omit step 206 only

- Omit: line 206 `memmap-msa`. Keep effects of 207+208 via tmp-only
  re-anchored patches (literal 207 rc1 on pristine, probe above):
  fwregions-minus-msa emits on pristine heap `0x97700000+0x4500000`:
  `PIL CDSP Heap Tail 0x97700000+0x00800000` Reserv +
  `PIL ADSP 0x97F00000+0x02980000` Reserv (canonical len `0x02800000`
  + `0x00180000` WLAN slot absorbed, ends `0x9A880000`) +
  `PIL NPU 0x9A880000+0x00080000` Reserv +
  `DXE Heap Upper 0x9A900000+0x01300000` Conv.
  reserved-minus-msa then emits canonical R11 carves (IPA FW/GSI/GPU +
  tail `0x9A917000+0x012E9000`, addresses unchanged).
- Heap-fix: **literal applies** (221 rc0 expected: IPA + `0x9A917000`
  tail context intact after re-anchored 208; line-222 grep unchanged).
  heap2 literal (229) also applies. Pristine-descriptor semantic NOT
  needed. Evidence: heap-fix patch anchors only on R11 output
  (`memmap-heap-fix.patch:4-7`), preserved here; cf. MEMMAPFD rc1 only
  when R11 itself is omitted.
- Count: brief 89−2 = **87**; partition-exact **88**. Discrepancy:
  R08 delta +2 counts head/Upper split, but R09 removes the head
  anyway (interaction −1); removing WLAN descriptor alone from the
  canonical 8-segment heap window (CDSP/ADSP/WLAN/NPU/IPA×3/tail)
  gives 7 segments → 71+6+11 = 88. Count 87 unattainable without also
  dropping a second descriptor (e.g. NPU), which would conflate R09 —
  rejected. Build gate must assert 88, not 87.
- Strings: `WLAN MSA` **absent** (0); `DXE Heap\0` 2 / `DXE Heap Upper`
  0 (Heap 2/0); PIL CDSP/ADSP/NPU/IPA present; parsed tail
  `DXE Heap 0x9A917000+0x012E9000` Conv.

### V-R09only — omit step 207 only

- Omit: line 207 `memmap-fwregions`. Keep 206 literal; 208 literal rc1
  (probe) → tmp-only reserved-minus-fwregions emits on R08 Upper
  `0x9A880000+0x01380000`: `PIL IPA FW 0x9A880000+0x00010000` +
  `PIL IPA GSI 0x9A890000+0x00005000` + `PIL GPU 0x9A895000+0x00002000`
  + tail `DXE Heap Upper 0x9A897000+0x012F9000` (IPA/tail addresses
  −`0x80000` vs canonical, NPU slot absorbed at FW start; all lengths
  preserved, partition exact to `0x9BC00000`).
- Heap-fix: **literal impossible** (rc1 probe; anchors canonical
  `0x9A917000` tail + IPA lines at canonical addresses). Semantic:
  neutralize 221 + heap2 block 228–232 in tmp copy (MEMMAPFD method);
  SEC-FOUND kept by untouched R08 head descriptor
  `DXE Heap 0x97700000+0x03000000` Conv (first match wins, Sec.c:62).
  This is the pristine-descriptor analog (named Conv descriptor kept,
  not pristine-length). Substitute greps: head present, CDSP/ADSP/NPU
  absent. Alternative (rename tail too) rejected: gives raw Heap 3/0
  (lookup + head + tail) and SEC still finds head first.
- Count: brief = partition = 89−2 = **87** (heap window 6 segments
  head/WLAN/IPA-FW/IPA-GSI/GPU/tail replacing pristine 1: 71+5+11).
- Strings: `WLAN MSA` **present** (1, `0x9A700000+0x180000` Reserv);
  `DXE Heap\0` 2 (lookup + R08 head — Heap half of brief 2/0 met) /
  `DXE Heap Upper` **1** (tail kept; both halves of 2/0 cannot hold
  simultaneously here — renormalizing tail breaks the other half,
  proven above). CDSP/ADSP/NPU absent; IPA present (shifted addrs).

### V-R11only — omit step 208 only

- Omit: line 208 `memmap-reserved`. Keep 206+207+209 **all literal**
  (probe rc0 through 209, 86 desc before heap steps). No re-anchored
  memmap patch needed.
- Heap-fix: **literal impossible** (rc1 probe; anchors R11 IPA lines +
  `{"DXE Heap Upper", 0x9A917000…}`). Semantic (MEMMAPFD deviation
  form): replace step 221 in tmp copy with rename of existing tail
  `DXE Heap Upper 0x9A900000+0x01300000` → `DXE Heap` (same addr/len/
  type), line-222 grep address updated `0x9A917000`→`0x9A900000`;
  neutralize heap2 block 228–232 (comment-only, rc1 anchor, zero
  descriptor bytes). Pristine descriptor NOT kept (R09 removed it);
  semantic = renamed R09-state tail, exactly R18's purpose.
- Count: brief = partition = 89−3 = **86** (probe-confirmed desc=86).
- Strings: `WLAN MSA` **present** (1); `DXE Heap\0` 2 / Upper 0
  (Heap 2/0 ✔); CDSP/ADSP/NPU present; IPA FW/GSI/GPU absent;
  parsed `DXE Heap 0x9A900000+0x01300000` Conv.

## 2. Discriminating power (pass = `DxeMain: MemoryBaseAddress=` line)

Premise (Stage 3 B1 gate): canonical fails, FULLREV passes. Reverting
the culprit removes the cause (pass); reverting a non-culprit keeps it
(fail). Single-culprit matrix (3x3 minimal):

| Culprit hypothesis | V-R08only | V-R09only | V-R11only |
|---|---|---|---|
| R08 only | PASS | FAIL | FAIL |
| R09 only | FAIL | PASS | FAIL |
| R11 only | FAIL | FAIL | PASS |

Isolation logic beyond single culprit:

| Outcome pattern (V08,V09,V11) | FULLREV | Conclusion |
|---|---|---|
| PASS,FAIL,FAIL / FAIL,PASS,FAIL / FAIL,FAIL,PASS | PASS | that single row is culprit; done |
| FAIL,FAIL,FAIL | PASS | joint cause (≥2 of R08/R09/R11) or scaffold interaction; singles cannot separate — pair-revert variants next (DT-10 order) |
| FAIL,FAIL,FAIL | FAIL | R08/R09/R11 jointly exonerated; stop splits, culprit in R12/R14/later (B2 backups) |
| any mixed non-singleton (e.g. PASS,PASS,FAIL) | any | non-monotonic / anchor-scaffold interaction (R09 removal redefines R11 operand); stop, report photos verbatim, do not force single-culprit label |

## 3. Build commands spec (tmp copy + omit pattern, sentinel gate) — NOT run

Method per SECLOGFD/MEMMAPFD: scratch copy of canonical script, ROOT
pinned, SCRATCH re-guarded to `tmp/phase-splitspec/<variant>`, omitted
step commented with R-number, re-anchored/neutralized steps substituted
in tmp copy only, FD output to scratch (canonical
`out/SILICIUM_UEFI-windows11.fd` never overwritten). Sentinel gate
before AND after (live tree sha256 must equal pins; MemoryMapLib.c
`3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`,
a71.dsc `ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53`):

```bash
# SPEC ONLY — NOT RUN (per variant V in V-R08only V-R09only V-R11only)
sha256sum /home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c \
          /home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc  # sentinel-before, check pins
cp scripts/fd-build-windows11.sh tmp/phase-splitspec/fd-build-$V.sh
# tmp-copy edits (build lane): ROOT=$PWD pinned; SCRATCH guard -> tmp/phase-splitspec/$V;
#   comment omitted apply_patch line with "# OMIT R08 step 206" (resp. R09/207, R11/208);
#   substitute tmp re-anchored patch / heap handling per section 1 table;
#   final cp -> $SCRATCH/out-fd/SILICIUM_UEFI-$V.fd (never canonical out/)
bash -n tmp/phase-splitspec/fd-build-$V.sh
diff scripts/fd-build-windows11.sh tmp/phase-splitspec/fd-build-$V.sh > logs/phase-splitspec-scriptdiff-$V.log
env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT \
    -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE \
    bash tmp/phase-splitspec/fd-build-$V.sh > logs/phase-splitspec-build-$V.log 2>&1
python3 scripts/pack-bootimg.py \
  --fd tmp/phase-splitspec/$V/out-fd/SILICIUM_UEFI-$V.fd \
  --out out/Mu-a71-boot-$V.img \
  --work-dir tmp/phase-splitspec/$V/work-pack
sha256sum /home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c \
          /home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc  # sentinel-after, == before
```

Per-variant tmp-copy substitutions (the only differences):

| Variant | Omit | Substitute in tmp copy |
|---|---|---|
| V-R08only | 206 | PATCH_FW→tmp fwregions-minus-msa, PATCH_RES→tmp reserved-minus-msa; 221+229 literal kept |
| V-R09only | 207 | PATCH_RES→tmp reserved-minus-fwregions (shifted IPA); neutralize 221 + 228–232, substitute head greps |
| V-R11only | 208 | none for 206/207/209; replace 221 with tail-rename semantic (grep addr `0x9A900000`), neutralize 228–232 |

Post-build verify gate per variant (spec): source descriptor regex +
FD parse stride `0x48` from `SEC DEBUG/LOG` == section-1 partition
count (88/87/86), raw tokens per section 1, sentinel-after == before.
**No command in this section was run by this lane.**

## 4. Order recommendation — first revert: R08

**Revert R08 first** (flash V-R08only first; build order may differ).
Why: R08 is the only PRE-DxeCore-RED row among R08/R09/R11.
`acpi/ROWSTRIAGE-AUDIT.md` timing table classifies R08
`**PRE-DxeCore — RED FLAG**` (SEC-consumed at Sec.c:62 before
PHIT/HOB build, nonzero effect: named heap shrinks to
`0x97700000+0x03000000`, lookup still FOUND), and its completeness
check finds exactly one RED flag besides R01: "exactly one other RED
flag — **R08**". `acpi/R08TRACE-AUDIT.md` §2 confirms: "PRE-DxeCore
RED-flag correct, mechanism = sizing only standalone" and R08 is the
scaffold on which R09/R11 execute (FD10 segment is the joint product).
A V-R08only PASS therefore isolates the necessary component in one
flash (R09+R11 effects still present); a FAIL exonerates the earliest
PRE row and moves to V-R09only, then V-R11only (worst case 3 flashes,
matrix in section 2).

## Harness

`scripts/test-splitspec.py` (stdlib): fd-build step-number tokens
(206/207/208 mapping read live from script lines + audit rows),
descriptor arithmetic recompute (71 pristine, deltas +2/+2/+3, R12 +11,
canonical 89, FULLREV 82, brief 87/87/86, partition 88/87/86 with
V-R08only interaction), variant table tokens (omit step, counts, WLAN
present/absent, Heap tokens), discriminating patterns, R08-first +
ROWSTRIAGE citation tokens, sentinel pin vs live MemoryMapLib.c,
patch-file existence. Seed `--seed`: copies this audit to
`tmp/phase-splitspec/audit-seed.md`, flips expected count token
`87 brief / 88 partition` → `97 brief / 88 partition`, seeded verify
must FAIL rc1; production audit untouched (sha before/after), seed
copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-splitspec.py` | PASS (rc0), pre-cleanup | `logs/phase-splitspec-harness.log` |
| `python3 scripts/test-splitspec.py --seed` | FAIL as required (rc1) | `logs/phase-splitspec-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-splitspec-harness-postclean.log` |

## Cleanup

Scratch only `tmp/phase-splitspec/` (dep-probe copies, seed copy);
deleted entirely, verified absent (`logs/phase-splitspec-cleanup.log`),
harness re-run PASS post-cleanup. No builds run, no FD/img produced,
canonical script/FD and live Mu tree untouched. Deliverables only:
this audit, `scripts/test-splitspec.py`, `logs/phase-splitspec-*.log`.
**NOT a fix** — spec prep for B1-gated split flashes.
