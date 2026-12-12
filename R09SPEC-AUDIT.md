# R09SPEC audit — V-R09only build-prep spec refresh (NO build run)

Lane R09SPEC. Host-only spec from audits/scripts only. **NO builds/compiles
run, NO emulation/QEMU, no git ops.** Build commands below are spec only,
listed NOT run; the sibling build lane owns any build. Scratch only
`tmp/phase-r09spec/` (deleted at end, verified absent).
Logs: `logs/phase-r09spec-*.log`.

Inputs (all read): `SPLITSPEC-AUDIT.md` (V-R09only: omit step207
fwregions, re-anchored 208, heap-fix literal IMPOSSIBLE R08-head
semantic, WLAN present, Heap 2/1 expect, count 87),
`MEMMAPFD-AUDIT.md` (semantic deviation mechanism + exact fallback
handling record), `R08FD2-AUDIT.md` (J2 build lessons: `MAKEFLAGS=-j2`
+ tmp EDK2 `-n2`, sentinel method, pack), `R09FD-AUDIT.md` (prior
abort by user, depprobe only: literal 208 rc1 on post-206,
re-anchored reserved-minus-fwregions rc0, heap-fix/heap2 literal rc1;
no build started, no FD/img produced),
`scripts/fd-build-windows11.sh` steps 200–215 verbatim (quoted in §1),
patches `a71pkg-memmap-msa.patch`, `a71pkg-memmap-fwregions.patch`,
`a71pkg-memmap-reserved.patch`, `memmap-heap-fix.patch`,
`memmap-heap2-fix.patch`.

Verdict up front: **omit-step spec ready; build NO-GO until the two
UNKNOWN-STOP items in §2 (U1, U2) are cleared with coordinator-approved
literal texts.** Nothing else blocks the tmp-script edit.

## 1. Exact tmp-script edit spec (omit step207)

Canonical script lines 204–209 verbatim (line numbers = canonical
`scripts/fd-build-windows11.sh`):

```
204: # 5-8. Memmap splits on MemoryMapLib.c (disjoint from 1-4 files):
205: # msa -> fwregions (FD4, 75 descriptors) -> reserved (78) -> reserved2 (89).
206: apply_patch memmap-msa "$PATCH_MSA" "$MEMMAP_C_REL" fatal
207: apply_patch memmap-fwregions "$PATCH_FW" "$MEMMAP_C_REL" fatal
208: apply_patch memmap-reserved "$PATCH_RES" "$MEMMAP_C_REL" fatal
209: apply_patch memmap-reserved2 "$PATCH_RES2" "$MEMMAP_C_REL" fatal
```

Also relevant verbatim (canonical lines 200–203 context omitted: the
fv-trim greps + moorea step, untouched by this variant):

```
221: apply_patch memmap-heap-fix "$PATCH_HEAP" "$MEMMAP_C_REL" fatal
222: grep -q '{"DXE Heap", 0x9A917000' "$UEFI/$MEMMAP_C_REL" || fail "memmap-heap-fix: exact DXE Heap descriptor missing in MemoryMapLib.c"
228: if [ -f "$PATCH_HEAP2" ]; then
229:   apply_patch memmap-heap2-fix "$PATCH_HEAP2" "$MEMMAP_C_REL" fatal
230: else
231:   echo "WARN heap2-gate: memmap-heap2-fix.patch absent, FD11_ALLOW_NO_HEAP2=1 dry testing only (backward-compat override, never a real build)"
232: fi
304: build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -b "${FD_BUILD_TYPE:-DEBUG}" -t CLANGPDB -n 4 \
```

Tmp-copy edit (build lane, tmp copy only — canonical script untouched):

- Replace line 207 with the single R-comment line (proposed text,
  pattern per MEMMAPFD/R08FD2 `OMIT R08`/`OMIT R11` comments):

  ```
  # OMIT R09 step207 memmap-fwregions (a71pkg-memmap-fwregions.patch omitted, V-R09only)
  ```

- Line 206 (`memmap-msa`, R08) kept literal. Line 209
  (`memmap-reserved2`, R12) kept literal (probe rc0, SPLITSPEC).
- **Required companion substitution (not optional):** line 208 literal
  `memmap-reserved` rc1 on post-206 state (anchors R09 `PIL ADSP` /
  `PIL NPU` / `0x9A900000` Upper; SPLITSPEC probe + R09FD depprobe).
  Tmp copy must point `PATCH_RES` at a tmp-only
  reserved-minus-fwregions patch whose descriptor replacement is
  exactly (post-206 operand line →
  `{"DXE Heap Upper", 0x9A880000, 0x01380000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN}`):

  ```
  {"PIL IPA FW", 0x9A880000, 0x00010000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
  {"PIL IPA GSI", 0x9A890000, 0x00005000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
  {"PIL GPU", 0x9A895000, 0x00002000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
  {"DXE Heap Upper", 0x9A897000, 0x012F9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
  ```

  Addresses/lengths partition-exact to `0x9BC00000` (SPLITSPEC §V-R09only:
  IPA/tail −`0x80000` vs canonical, NPU slot absorbed at FW start, all
  lengths preserved). Patch comment prose/hunk framing is lane-authored
  non-semantic text (R08FD2 precedent); the gate is replay rc0 +
  exact descriptor parse in §5 — no other descriptor bytes may differ.
- Mechanical tmp-copy edits per R08FD2/SPLITSPEC §3: `ROOT` pinned to
  project, `SCRATCH` guard re-pointed to the build lane's own
  `tmp/phase-*/` dir only, EDK2 `-n 4` → `-n 2` on line 304 with a
  preceding comment line `# R09FD2 cap: EDK2 -n 2 (canonical -n 4 ignores MAKEFLAGS)`
  (no trailing comment after the `\` continuation), final FD `cp`
  redirected to scratch `out-fd/` (canonical
  `out/SILICIUM_UEFI-windows11.fd` never overwritten).

## 2. Heap-fix handling decision tree

```
line 208 literal kept?
  YES -> patch rc1 at canonical line 208, fatal abort. STOP.
         (Spec state: re-anchored 208 replay rc0 required first, §5.)
  NO  -> re-anchored 208 rc0, descriptors as §1. Continue.
line 221 literal memmap-heap-fix (fatal)?
  Expected state: rc1. Anchors are canonical IPA lines
  {"PIL IPA FW", 0x9A900000...} / PIL IPA GSI / PIL GPU +
  {"DXE Heap Upper", 0x9A917000, 0x012E9000...} (memmap-heap-fix.patch:4-7),
  but re-anchored 208 emitted IPA at 0x9A880000/0x9A890000/0x9A895000
  and tail Upper 0x9A897000+0x012F9000. rc1 proven in depprobe
  (SPLITSPEC omit-207 row; R09FD depprobe: heap-fix/heap2 literal rc1).
  rc1 expected at canonical line 221 (apply_patch prints FAILED,
  then fail) -> take semantic fallback below. Do NOT run the literal
  step in the real build (fatal abort under set -e).
  rc0 observed -> STOP NEGATIVE: state differs from spec, re-evaluate.
heap2 literal (line 229)?
  rc1 expected likewise (anchors heap-fix comment + {"DXE Heap", 0x9A917000...};
  comment-only patch, zero descriptor bytes). Neutralize with 221.
```

Semantic fallback — operations enumerated **from the MEMMAPFD record
only** (`MEMMAPFD-AUDIT.md` "Dependency deviation", lines 46–53),
instantiated for V-R09only per SPLITSPEC §V-R09only:

- F1 (MEMMAPFD): "heap-fix + heap2 steps neutralized in the tmp script copy with explanatory comments"
  — i.e. canonical lines 221 and 229 do not run; each neutralization
  carries an explanatory comment in the tmp copy.
- F2 (MEMMAPFD): heap-fix **semantic kept** — its purpose (exact
  `DXE Heap` name for SEC `LocateMemoryRegionByName`) is satisfied by
  an untouched named Conv descriptor. MEMMAPFD form: the pristine
  descriptor `{"DXE Heap", 0x97700000, 0x04500000, …Conv…}`.
  V-R09only form (SPLITSPEC): the untouched R08 head descriptor
  `DXE Heap 0x97700000+0x03000000` Conv (first match wins, Sec.c:62) —
  the pristine-descriptor analog, named Conv descriptor kept, **not**
  pristine-length. Alternative (rename tail too) rejected per
  SPLITSPEC: raw Heap 3/0, SEC still finds head first.
- F3 (MEMMAPFD): the kept descriptor is "asserted by a substituted
  grep in the tmp script" — the canonical line-222 grep
  (`{"DXE Heap", 0x9A917000`) must not run against this state (it
  would fail fatal); a substituted grep replaces it. SPLITSPEC lists
  the substitute checks: head present, CDSP/ADSP/NPU absent.
- F4 (MEMMAPFD): "plus a `DXE Heap Upper`-absence assert" — **does not
  transfer**: V-R09only expect Upper present (1, the re-anchored
  tail). Copying F4 verbatim would false-fail the build.

UNKNOWN-STOP items (MEMMAPFD record insufficient; build lane must not
improvise — coordinator-approved literal text required, §5):

- **UNKNOWN-STOP U1 — substituted grep literal text.** MEMMAPFD gives
  the concept (F3) and the non-transferable F4 assert, but no literal
  grep command text for the V-R09only checks (head present,
  CDSP/ADSP/NPU absent, Upper present at `0x9A897000`). Candidate
  texts for coordinator approval (spec-proposed, NOT authorized):
  `grep -q '{"DXE Heap", 0x97700000, 0x03000000' "$UEFI/$MEMMAP_C_REL" || fail "..."`
  plus absence greps for `"PIL CDSP Heap Tail"` / `"PIL ADSP"` /
  `"PIL NPU"`.
- **UNKNOWN-STOP U2 — heap2 block neutralization literal text.**
  MEMMAPFD says the heap2 step is neutralized (F1) and is
  comment-only (zero descriptor bytes, neutralizing changes no
  descriptor), but gives no literal replacement for canonical lines
  228–232 (the `if [ -f "$PATCH_HEAP2" ]` block; commenting line 229
  alone risks an empty then-branch). Candidate for coordinator
  approval (spec-proposed, NOT authorized): replace the block with an
  explanatory comment + `echo` line (R11FD2 precedent: "heap2
  neutralized echo only" — that precedent is outside the MEMMAPFD
  record, hence still UNKNOWN-STOP here).

No other heap-fallback sub-step is open: F1/F2/F3 concepts, the
rc1-expected anchor mismatch, and the rejected rename-tail branch are
fully pinned by MEMMAPFD + SPLITSPEC.

## 3. Expected verify values (post-build gate spec)

| Item | Expect | Method |
|---|---|---|
| Descriptor count, source | **87 expect** | 8-field regex tokens (`{"Name", Addr, Len, AddMem|AddDev|NoHob…}`) over built-tree `MemoryMapLib.c` (CAP128/MEMMAPFD method) |
| Descriptor count, FD | 87 | FD parse stride `0x48`=72 B from `SEC DEBUG/LOG` at `0xc070`, Name[32] + Addr/Len u64, stop at empty/zero-len (MEMMAPFD/R08FD2 method; validated on known FDs) |
| Heap raw FD | Heap 2/1: `DXE Heap\0` **2** (SEC lookup literal + R08 head) / `DXE Heap Upper` **1** (re-anchored tail) | raw byte counts in FD |
| Heap parsed | `DXE Heap` 1 (`0x97700000+0x03000000` Conv) / `DXE Heap Upper` 1 (`0x9A897000+0x012F9000` Conv) | parsed descriptor array |
| WLAN | `WLAN MSA` **present** (1, `0x9A700000+0x180000` Reserv) | raw FD count == 1 **and** parsed descriptor present 1 (record both; raw+inner must agree) |
| Absent | `PIL CDSP Heap Tail` 0 / `PIL ADSP` 0 / `PIL NPU` 0 | raw + parsed, both 0 |
| Present (shifted) | `PIL IPA FW 0x9A880000+0x00010000`, `PIL IPA GSI 0x9A890000+0x00005000`, `PIL GPU 0x9A895000+0x00002000`, each Reserv, parsed 1 | parsed array |

Count arithmetic (both routes agree, no V-R08only-style interaction
here): brief 89−2 (R09 delta) = 87; partition: pristine 71 + 206 net
+2 (heap 1→head/WLAN/Upper) + 208-reanchored net +3 (Upper→IPA×3+tail)
+ 209 net +11 = 87. Heap window = 6 segments (head/WLAN/IPA-FW/
IPA-GSI/GPU/tail) replacing pristine 1, partition exact to
`0x9BC00000`. Any count ≠ 87 (either method), Heap ≠ 2/1, or WLAN
raw≠1 is a STOP NEGATIVE for the build lane, not a re-pin.

## 4. J2 build command spec — NOT run by this lane (from R08FD2 actuals)

Copied from `R08FD2-AUDIT.md` (Caps + Build, rc0 actuals), names
adapted to the build lane's own scratch (`tmp/phase-r09fd2`, proposed):

```bash
# SPEC ONLY — NOT RUN by R09SPEC
export MAKEFLAGS=-j2
# sentinel-before (6 pristine pins; see §5)
sha256sum /home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c \
          /home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc \
          /home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.fdf \
          /home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Include/DXE.inc \
          /home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Include/APRIORI.inc \
          /home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc
cp scripts/fd-build-windows11.sh tmp/phase-r09fd2/fd-build-r09rev2.sh
# tmp-copy edits (build lane): ROOT pinned; SCRATCH guard -> tmp/phase-r09fd2;
#   line 207 -> "# OMIT R09 step207 ..." (§1); PATCH_RES -> tmp reserved-minus-fwregions (§1);
#   heap-fix/heap2 neutralization per §2 (U1/U2 cleared first);
#   EDK2 -n 4 -> -n 2 with R09FD2 cap comment; final FD cp -> scratch out-fd/
bash -n tmp/phase-r09fd2/fd-build-r09rev2.sh
diff scripts/fd-build-windows11.sh tmp/phase-r09fd2/fd-build-r09rev2.sh > logs/phase-r09fd2-scriptdiff.log
timeout 1500 nice -n 10 env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT \
  -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE \
  bash tmp/phase-r09fd2/fd-build-r09rev2.sh > logs/phase-r09fd2-build.log 2>&1
# sentinel-after == before (same sha256sum block); canonical FD untouched
python3 scripts/pack-bootimg.py \
  --fd tmp/phase-r09fd2/out-fd/SILICIUM_UEFI-r09rev.fd \
  --out out/Mu-a71-boot-r09rev.img \
  --work-dir tmp/phase-r09fd2/work-pack
```

Caps (R08FD2 lesson): canonical EDK2 `build` line hardcodes `-n 4`
(line 304) and ignores `MAKEFLAGS` for EDK2 job count (BootShim
`make`, line 293, is the only `MAKEFLAGS` consumer) — hence both
`MAKEFLAGS=-j2` exported **and** tmp-copy `-n 2`, under
`nice -n 10`, `timeout 1500`. No higher parallelism anywhere, no
QEMU ever. Sentinel gates before AND after; scriptdiff preserved.

## 5. Go / no-go checklist (all must PASS before the omit-step edit)

Build lane applies NO tmp-copy edit until every item reads PASS:

| # | Gate | PASS condition |
|---|---|---|
| G1 | Sentinel-before | 6 pins == pristine (`MemoryMapLib.c 3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`, `a71.dsc ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53`, `a71.fdf 1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f`, `DXE.inc 80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3`, `APRIORI.inc 44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a`, `SiliciumPkg.dsc.inc 8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132`); canonical FD `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` noted before |
| G2 | Script verbatim | Live `scripts/fd-build-windows11.sh` lines 206/207/208/209, 221/222, 228–232, 304 match §1 quotes exactly (any drift = STOP, re-spec) |
| G3 | SRC + disk | `MU_SILICIUM_SRC` tree sane (<5 GB, R08FD2 actual 2.0G); scratch disk headroom for a full tree copy |
| G4 | Depprobe replay | On a pristine `MemoryMapLib.c` tmp copy: 206 rc0 (71→73), 208-reanchored rc0 (→76) with exact §1 descriptor lines, 209 rc0 (→87), modem rc0/nonfatal; heap-fix literal rc1 and heap2 literal rc1 **expected** (rc0 on either = STOP NEGATIVE); WLAN present throughout |
| G5 | UNKNOWN-STOP U1 cleared | Coordinator-approved literal substituted-grep text(s) in hand (head present / CDSP-ADSP-NPU absent / Upper-at-`0x9A897000`); build lane does not self-author grep text |
| G6 | UNKNOWN-STOP U2 cleared | Coordinator-approved literal heap2-block neutralization text for lines 228–232 in hand; build lane does not self-author block form |
| G7 | Tmp-copy guards | `ROOT` pinned; `SCRATCH` re-guarded to build-lane `tmp/phase-*/` only; final FD target is scratch `out-fd/`, never canonical `out/` |
| G8 | J2 caps staged | `MAKEFLAGS=-j2` export, tmp EDK2 `-n 2`, `nice -n 10`, `timeout 1500` all in the §4 command shape; no concurrent build lane running |
| G9 | Defaults | merged8 DSDT default (env -u pattern), DWC3 on, `FD11_ALLOW_NO_HEAP2` unset for real build |
| G10 | Syntax gate defined | `bash -n` on tmp copy PASS and scriptdiff shows only §1/§2/U1/U2 intended lines before any run |

Post-build acceptance (defined here, judged by build lane): §3 verify
table exactly (87 both methods, Heap 2/1, WLAN present raw+parsed 1,
CDSP/ADSP/NPU 0, shifted IPA present), sentinel-after == before,
pack byte-equal embedded verify per R08FD2. **NOT a fix** — spec prep
only; flash gated on B1 photos per BISECT-PROTOCOL.

## Harness

`scripts/test-r09spec.py` (stdlib, reads only): live script line-207
token + audit verbatim line, arithmetic recompute (71+2+3+11 and
89−2, both 87), tokens `step207`, the bold 87-expect token, `-n 2` (tmp) vs
canonical `-n 4`, semantic-fallback token verbatim in both this audit
and `MEMMAPFD-AUDIT.md` (`heap-fix + heap2 steps neutralized in the tmp script copy with explanatory comments`, whitespace-normalized in MEMMAPFD),
Heap 2/1, WLAN present, `MAKEFLAGS=-j2` / `timeout 1500` /
`nice -n 10`, UNKNOWN-STOP U1/U2 tokens, patch-file existence, live
MemoryMapLib.c sentinel pin. Seed `--seed`: copies this audit to
`tmp/phase-r09spec/audit-seed.md`, flips the bold 87-expect token →
the bold 97-expect token, seeded verify must FAIL rc1; production audit
untouched (sha before/after), seed copy removed.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-r09spec.py` | PASS (rc0) | `logs/phase-r09spec-harness.log` |
| `nice -n 10 python3 scripts/test-r09spec.py --seed` | FAIL as required (rc1) | `logs/phase-r09spec-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-r09spec-harness-postclean.log` |

## Cleanup

Scratch only `tmp/phase-r09spec/` (seed copy); deleted entirely,
verified absent (`logs/phase-r09spec-cleanup.log`), harness re-run
PASS post-cleanup. No builds run, no FD/img produced, canonical
script/FD and live Mu tree untouched. Deliverables only: this audit,
`scripts/test-r09spec.py`, `logs/phase-r09spec-*.log`.
