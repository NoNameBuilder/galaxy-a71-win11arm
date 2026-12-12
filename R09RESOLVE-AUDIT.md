# R09RESOLVE audit — U1/U2 literal resolution from evidence (spec only, NO build)

Lane R09RESOLVE. Host-only spec from audits/scripts/patches/logs only.
**NO builds/compiles run, NO emulation/QEMU, no git ops, no patch files
created.** Scratch only `tmp/phase-r09resolve/` (deleted at end, verified
absent). Logs: `logs/phase-r09resolve-*.log`.

Inputs (all read): `R09SPEC-AUDIT.md` (U1/U2 UNKNOWN-STOP, candidates,
decision tree lines 208/221, §1/§3/§4/§5), `MEMMAPFD-AUDIT.md` (semantic
deviation actuals lines 46–57, F1–F4 record), `SPLITSPEC-AUDIT.md`
(V-R09only: omit 207, re-anchored 208, heap-fix literal impossible,
head semantic, Heap 2/1, count 87, substitute greps line),
`scripts/fd-build-windows11.sh` steps 200–235 verbatim (§2),
patches `a71pkg-memmap-msa.patch`, `a71pkg-memmap-fwregions.patch`,
`a71pkg-memmap-reserved.patch`, `a71pkg-memmap-reserved2.patch`,
`a71pkg-memmap-modem.patch`, `memmap-heap-fix.patch`,
`memmap-heap2-fix.patch` (memmap series from script steps 206–209,
217, 221, 228–229), plus MEMMAPFD-recorded snippets (c):
`MEMMAPFD-AUDIT.md` text and `logs/phase-memmapfd-scriptdiff.log`
(the tmp-script diff of the built MEMMAPFD lane, rc0).

Verdict up front: **U1 resolved as a recommended replacement set (§1),
U2 resolved as the MEMMAPFD built neutralization form (§2). No candidate
*full line* is exact in script/patches/MEMMAPFD for the V-R09only state;
recommended lines are assembled only from quoted components (each cited
file+line). One conditional remainder: U1b (§1.3). Build remains NO-GO
until coordinator approval (§4) — this lane proposes, does not approve.
NOT a fix — spec only.**

Count-token convention in tables: `script=` / `patchesTot=` /
`MEM=` / `memDiff=` are occurrence counts recomputed by
`scripts/test-r09resolve.py` from (a) `scripts/fd-build-windows11.sh`,
(b) the seven memmap patch files above, (c) `MEMMAPFD-AUDIT.md` (MEM)
and `logs/phase-memmapfd-scriptdiff.log` (memDiff; counts there include
the removed `-` canonical lines, as diff substrings).

## 1. U1 — substituted grep literal (canonical lines 221–222)

Canonical verbatim (`scripts/fd-build-windows11.sh:221-222`):

```
apply_patch memmap-heap-fix "$PATCH_HEAP" "$MEMMAP_C_REL" fatal
grep -q '{"DXE Heap", 0x9A917000' "$UEFI/$MEMMAP_C_REL" || fail "memmap-heap-fix: exact DXE Heap descriptor missing in MemoryMapLib.c"
```

### 1.1 Exact-match evidence table (every candidate from R09SPEC §2 U1)

| ID | Literal (short form) | script= | patchesTot= | MEM= | memDiff= | Verdict |
|---|---|---|---|---|---|---|
| C1 | `grep -q '{"DXE Heap", 0x97700000, 0x03000000' "$UEFI/$MEMMAP_C_REL" \|\| fail "..."` (R09SPEC:150, placeholder fail) | 0 | 0 | 0 | 0 | **No candidate exact.** Full line occurs only in R09SPEC itself (1). Not usable as written (`"..."` is not a literal). |
| C1a | `{"DXE Heap", 0x97700000, 0x03000000` (descriptor substring of C1) | 0 | 2 | 0 | 0 | Quoted in patches (below). |
| C1b | `{"DXE Heap", 0x97700000, 0x03000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},` (full descriptor) | 0 | 2 | 0 | 0 | Quoted in patches (below). |
| C2 | canonical 222 full line (above) | 1 | 0 | 0 | 1 | Exact in script, but wrong state for V-R09only (`0x9A917000` tail renamed by heap-fix; literal heap-fix rc1, SPLITSPEC/R09FD). Must not run. |
| C2a | `{"DXE Heap", 0x9A917000` | 1 | 2 | 1 | 2 | Canonical tail descriptor (heap-fix:1, heap2-fix:1). Wrong state here. |
| C3 | `grep -q '{"DXE Heap", 0x97700000, 0x04500000' "$UEFI/$MEMMAP_C_REL" \|\| fail "memmapfd: pristine DXE Heap descriptor missing in MemoryMapLib.c"` (MEMMAPFD built form) | 0 | 0 | 0 | 1 | Built-proven shell form, wrong descriptor length for V-R09only (pristine `0x04500000`, MEMMAPFD FULLREV had no R08; V-R09only keeps R08 head `0x03000000`). |
| C3a | `{"DXE Heap", 0x97700000, 0x04500000` | 0 | 1 | 1 | 2 | Pristine descriptor (msa:1 as removed/outgoing line). Semantic source for C3 only. |
| C4a | `"PIL CDSP Heap Tail"` (absence token, R09SPEC:151) | 0 | 1 | 0 | 0 | Quoted: fwregions:1. |
| C4b | `"PIL ADSP"` | 0 | 2 | 0 | 0 | Quoted: fwregions:1, reserved:1. |
| C4c | `"PIL NPU"` | 0 | 2 | 0 | 0 | Quoted: fwregions:1, reserved:1. |
| C4d | `if grep -q '"DXE Heap Upper"' "$UEFI/$MEMMAP_C_REL"; then fail "memmapfd: DXE Heap Upper descriptor present (FULLREV violated)"; fi` (MEMMAPFD built absence shell) | 0 | 0 | 0 | 1 | Built-proven absence-grep shell form (memDiff:58). Token/form transferable; fail text is FULLREV-specific. |
| C5 | `{"DXE Heap Upper", 0x9A897000, 0x012F9000` (shifted-tail substring, implied by R09SPEC U1/G5) | 0 | 0 | 0 | 0 | **No exact occurrence** in script/patches/MEMMAPFD/memDiff. Only R09SPEC §1 spec-emission block (R09SPEC:78, not a patch/script line) and SPLITSPEC plus-notation `DXE Heap Upper 0x9A897000+0x012F9000` (SPLITSPEC:115). See §1.3. |
| C5a | `{"DXE Heap Upper", 0x9A897000, 0x012F9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},` | 0 | 0 | 0 | 0 | Same as C5 (R09SPEC:78 only). |
| C5b | `"DXE Heap Upper"` (generic token) | 1 | 9 | 1 | 3 | Quoted everywhere, but does not pin address/length. Not recommended in-script (see §1.3). |

Machine tokens (harness-checked): C1a script=0 patchesTot=2 MEM=0 memDiff=0 · C4a script=0 patchesTot=1 MEM=0 memDiff=0 · C4b script=0 patchesTot=2 MEM=0 memDiff=0 · C5 script=0 patchesTot=0 MEM=0 memDiff=0 · C2 script=1 patchesTot=0 MEM=0 memDiff=1 · C3 script=0 patchesTot=0 MEM=0 memDiff=1 · C4d script=0 patchesTot=0 MEM=0 memDiff=1

Patch breakdown for C1a/C1b (patchesTot=2): `patches/a71pkg-memmap-msa.patch:13`
(`+  {"DXE Heap", 0x97700000, 0x03000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},`)
and `patches/a71pkg-memmap-fwregions.patch:12`
(`-  {"DXE Heap", 0x97700000, 0x03000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},`),
one occurrence each. This is the R08 head descriptor emitted by step 206
(`memmap-msa`, kept literal in V-R09only) — the SPLITSPEC V-R09only head
(`DXE Heap 0x97700000+0x03000000` Conv, SPLITSPEC:122; R09SPEC:129).

### 1.2 Recommended U1 literal set (ONE set, replaces canonical 221–222 in tmp copy)

No candidate full line is exact for this state (C1 placeholder, C2 wrong
address, C3 wrong length). Recommended set below is a corrected literal
assembled **only** from quoted components: descriptor from
`a71pkg-memmap-msa.patch:13`, head-grep shell+fail verbatim from
`scripts/fd-build-windows11.sh:222`, absence-grep shell from
`logs/phase-memmapfd-scriptdiff.log:58`, absence tokens from
`a71pkg-memmap-fwregions.patch:21-25` / `a71pkg-memmap-reserved.patch:4,6`.
Whole-line counts for each recommended line: script=0 patchesTot=0
MEM=0 memDiff=0 (new combination; components quoted as cited).

```
# apply_patch memmap-heap-fix "$PATCH_HEAP" "$MEMMAP_C_REL" fatal  # NEUTRALIZED (V-R09only: literal rc1, head semantic kept)
grep -q '{"DXE Heap", 0x97700000, 0x03000000' "$UEFI/$MEMMAP_C_REL" || fail "memmap-heap-fix: exact DXE Heap descriptor missing in MemoryMapLib.c"
if grep -q '"PIL CDSP Heap Tail"' "$UEFI/$MEMMAP_C_REL"; then fail "r09only: PIL CDSP Heap Tail descriptor present in MemoryMapLib.c"; fi
if grep -q '"PIL ADSP"' "$UEFI/$MEMMAP_C_REL"; then fail "r09only: PIL ADSP descriptor present in MemoryMapLib.c"; fi
if grep -q '"PIL NPU"' "$UEFI/$MEMMAP_C_REL"; then fail "r09only: PIL NPU descriptor present in MemoryMapLib.c"; fi
```

Component provenance / honesty notes:

- Head grep: shell and fail string verbatim from
  `scripts/fd-build-windows11.sh:222` with only the descriptor tokens
  replaced by the quoted R08-head substring (C1a). Fail string still says
  `memmap-heap-fix:` although the step is neutralized — retained verbatim
  under the quoted-only rule; coordinator may retag at approval (G0).
- Absence greps: `if grep -q '"<TOKEN>"' "$UEFI/$MEMMAP_C_REL"; then fail
  "..."; fi` shell verbatim-pattern from memDiff:58 (`DXE Heap Upper`
  absence in the built MEMMAPFD lane). Fail strings `r09only: <TOKEN>
  descriptor present in MemoryMapLib.c` are assembled from quoted
  fragments (`descriptor present` memDiff:58; `present in …` pattern
  script:200-201; `MemoryMapLib.c` script:222) — whole absence lines are
  new combinations (count 0 above), not quoted whole lines. Coordinator
  approval (G0/G5) covers this wording.
- Commented 221 line: pattern from memDiff:56
  (`# apply_patch memmap-heap-fix … # NEUTRALIZED (…)`), parenthetical
  adapted to V-R09only. Whole line count 0; approval-covered.
- Semantic match: SPLITSPEC V-R09only substitute greps verbatim are
  "head present, CDSP/ADSP/NPU absent" (SPLITSPEC:124-125) — exactly this
  set. MEMMAPFD F2/F3 (MEMMAPFD:48-51): semantic kept via untouched named
  Conv descriptor + substituted grep. Here kept descriptor is the R08
  head (SPLITSPEC:121-124), not the pristine descriptor (C3a) — F2's
  pristine form does not transfer, its mechanism does.

### 1.3 Upper-at-`0x9A897000` in-script grep — excluded, conditional remainder U1b

R09SPEC U1/G5 wording lists an Upper-present-at-`0x9A897000` check, but
SPLITSPEC's V-R09only substitute-grep list does **not** include it
(head + CDSP/ADSP/NPU only), MEMMAPFD F4 is Upper-*absence* and explicitly
does not transfer (V-R09only expects Upper present 1, R09SPEC §2 F4), and
the address-specific descriptor has zero occurrence in
script/patches/MEMMAPFD/memDiff (C5/C5a above) — under the quoted-only
rule this lane may not propose it from a patch/script line. Recommendation:
**no in-script Upper grep**; Upper name/address/length
(`0x9A897000+0x012F9000` Conv, parsed 1) is pinned by the post-build
parsed-descriptor gate (R09SPEC §3 Heap parsed row), which is the
address-exact check. **Conditional remaining UNKNOWN U1b:** if the
coordinator requires an in-script Upper-address grep, that literal is
still UNKNOWN-STOP (coordinator-authored text required; build lane must
not improvise it). If coordinator confirms the drop (G0), U1b closes and
remaining UNKNOWNs are empty.

**U1 verdict: RESOLVED (recommended set above), conditional only on
U1b confirmation at coordinator approval.**

## 2. U2 — heap2-block neutralization (canonical lines 228–232)

Canonical verbatim (`scripts/fd-build-windows11.sh:228-232`, in context
200–235 read verbatim; 221–222 in §1):

```
228: if [ -f "$PATCH_HEAP2" ]; then
229:   apply_patch memmap-heap2-fix "$PATCH_HEAP2" "$MEMMAP_C_REL" fatal
230: else
231:   echo "WARN heap2-gate: memmap-heap2-fix.patch absent, FD11_ALLOW_NO_HEAP2=1 dry testing only (backward-compat override, never a real build)"
232: fi
```

### 2.1 Candidate neutralization texts + occurrence counts

| ID | Candidate | script= | patchesTot= | MEM= | memDiff= | r11DiffLog= | Verdict |
|---|---|---|---|---|---|---|---|
| S228 | `if [ -f "$PATCH_HEAP2" ]; then` (canonical 228) | 1 | 0 | 0 | 1 | 1 | Exact; must be replaced (then-branch would run literal heap2, rc1 expected). |
| S229 | `apply_patch memmap-heap2-fix "$PATCH_HEAP2" "$MEMMAP_C_REL" fatal` (canonical 229) | 1 | 0 | 0 | 1 | 2 | Exact; kept verbatim but made unreachable in recommendation. |
| S231 | canonical else-echo (line 231 above) | 1 | 0 | 0 | 1 | 1 | Exact; kept verbatim in recommendation (fires every tmp build — see note). |
| U2-A1 | `# MEMMAPFD heap2 (R19, comment-only): hunk anchors on heap-fix comment + {"DXE Heap", 0x9A917000...} (probe rc1);` | 0 | 0 | 0 | 1 | 0 | Verbatim from memDiff:65. |
| U2-A2 | `# zero descriptor bytes, neutralized with heap-fix above (semantic effect nil).` | 0 | 0 | 0 | 1 | 0 | Verbatim from memDiff:66. |
| U2-A3 | `if false; then` | 0 | 0 | 0 | 1 | 0 | Verbatim from memDiff:67 (MEMMAPFD built form). |
| U2-B1 | `echo "R11FD2 neutralize memmap-heap2-fix (comment-only, rc1 anchor 0x9A917000, zero descriptor bytes)"` | 0 | 0 | 0 | 0 | 1 | R11FD2 built form (r11Diff:58; audit "heap2 neutralized echo only", R11FD2:47). Lane-tagged R11FD2; adapting tag/text = invented. Secondary precedent only. |
| U2-B2 | `# apply_patch memmap-heap2-fix "$PATCH_HEAP2" "$MEMMAP_C_REL" fatal  # R11FD2 neutralized` | 0 | 0 | 0 | 0 | 1 | R11FD2:59. Same objection as U2-B1. |
| U2-C | R09SPEC proposed "explanatory comment + `echo` line" (no literal text given, R09SPEC:159-162) | 0 | 0 | 0 | 0 | 0 | No literal to count; superseded by U2-A/U2-B evidence. |
| U2-D | Comment out line 229 alone, keep `if [ -f … ]` | — | — | — | — | — | Rejected: empty then-branch (R09SPEC:157-158 warns; bash compound list may not be empty). No count applies (form not present anywhere). |

Machine tokens: S228 script=1 patchesTot=0 MEM=0 memDiff=1 · U2-A3 script=0 patchesTot=0 MEM=0 memDiff=1 · U2-B1 script=0 patchesTot=0 MEM=0 memDiff=0 r11DiffLog=1

### 2.2 Recommended U2 neutralization (ONE form: U2-A, MEMMAPFD built form)

Replace canonical line 228 only; keep 229–232 verbatim:

```
# MEMMAPFD heap2 (R19, comment-only): hunk anchors on heap-fix comment + {"DXE Heap", 0x9A917000...} (probe rc1);
# zero descriptor bytes, neutralized with heap-fix above (semantic effect nil).
if false; then
  apply_patch memmap-heap2-fix "$PATCH_HEAP2" "$MEMMAP_C_REL" fatal
else
  echo "WARN heap2-gate: memmap-heap2-fix.patch absent, FD11_ALLOW_NO_HEAP2=1 dry testing only (backward-compat override, never a real build)"
fi
```

- Provenance: comments + `if false; then` verbatim from
  `logs/phase-memmapfd-scriptdiff.log:65-67` (diff `+` prefix stripped);
  lines 229–232 verbatim from `scripts/fd-build-windows11.sh:229-232`.
  `MEMMAPFD` tag in the comment is retained verbatim under the
  quoted-only rule (coordinator may retag at approval, G0).
- Semantic match (MEMMAPFD): F1 "heap-fix + heap2 steps neutralized in
  the tmp script copy with explanatory comments" (MEMMAPFD:47-48) +
  "Heap2 is comment-only (zero descriptor bytes…), so neutralizing it
  changes no descriptor" (MEMMAPFD:52-53). SPLITSPEC V-R09only:
  "neutralize 221 + heap2 block 228–232 in tmp copy (MEMMAPFD method)"
  (SPLITSPEC:120). This form was built rc0 in MEMMAPFD (Build PASS,
  MEMMAPFD:79-89; diff preserved memDiff:64-70).
- Comment-only proof (patch side): every added line of
  `patches/memmap-heap2-fix.patch` is a comment — added lines 12–17 all
  match `+  // …` (GCD-AUDIT heap2 NEGATIVE note), header lines 1–6 state
  NEGATIVE/comment-only; descriptor line 18 is context, unchanged. Zero
  descriptor bytes, so skipping the apply changes no descriptor.
- Anchor/rc1 evidence: heap2 hunk anchors on heap-fix comment +
  `{"DXE Heap", 0x9A917000…}` (`memmap-heap2-fix.patch:10,18`), absent in
  V-R09only (heap-fix neutralized, tail is Upper at `0x9A897000`) →
  literal rc1 expected (SPLITSPEC probe table; R09FD depprobe via
  R09SPEC:106-115). U2-A avoids the empty-branch risk (U2-D) because the
  then-branch still contains line 229 syntactically.
- Side effect (inherited from MEMMAPFD form, verbatim): the else-echo
  WARN (line 231) now prints on every tmp build although
  `FD11_ALLOW_NO_HEAP2` is unset and the patch file exists (canonical
  pre-copy gate at script:109 still runs first). Build lane must treat
  this WARN as the expected neutralization marker, not as a gate
  failure — and must verify no `memmap-heap2-fix` PATCH/apply line ran
  (G10/diff + build-log check in §3).

**U2 verdict: RESOLVED (U2-A above).** U2-B (R11FD2 echo form) is a valid
built precedent but requires invented retagging; not recommended while
U2-A exists verbatim in the MEMMAPFD record.

## 3. Decision-tree update + GO criteria for the build lane

Updated tree (supersedes R09SPEC §2 tree at 208/221; U1/U2 now pinned):

```
line 208 literal kept?
  YES -> patch rc1 on post-206 state, fatal abort. STOP.
  NO  -> tmp-only re-anchored reserved-minus-fwregions (R09SPEC §1),
         replay rc0 required (G4), descriptors exactly §1 block. Continue.
line 221 literal memmap-heap-fix?
  rc0 observed -> STOP NEGATIVE (state differs from spec).
  rc1 expected -> in tmp copy replace 221-222 with §1.2 U1 set
                  (commented 221 + head grep + 3 absence greps). Continue.
                  Do NOT run literal 221 in the real build (fatal).
heap2 block 228-232?
  Replace 228 with §2.2 U2-A (comments + `if false; then`), keep 229-232
  verbatim. Else-WARN expected every build (neutralization marker).
  Any executed memmap-heap2-fix apply -> STOP NEGATIVE.
Post-build: R09SPEC §3 table exactly (87 both methods, Heap 2/1,
  WLAN present raw+parsed 1, CDSP/ADSP/NPU 0, shifted IPA present,
  Upper parsed 0x9A897000+0x012F9000) else STOP NEGATIVE, no re-pin.
```

**GO criteria count = 11 (G0–G10). All must PASS before any tmp-copy
edit/build; G0 is the overarching precondition (§4).**

| # | Gate | PASS condition |
|---|---|---|
| G0 | Coordinator approval | Coordinator approves §1.2 U1 set (incl. fail-string wording + U1b drop, §1.3) and §2.2 U2-A block (incl. retained MEMMAPFD tag) as the build-lane literals. This lane does not approve. |
| G1 | Sentinel-before | 6 pins == pristine (R09SPEC §5 G1 hashes); canonical FD sha noted before. |
| G2 | Script verbatim | Live script lines 206/207/208/209, 221/222, 228–232, 304 match §1/§2 quotes exactly; any drift = STOP, re-spec. |
| G3 | SRC + disk | `MU_SILICIUM_SRC` tree sane (<5 GB); scratch headroom for full copy. |
| G4 | Depprobe replay | Pristine tmp copy: 206 rc0 (71→73), 208-reanchored rc0 (→76) exact §1 descriptors, 209 rc0 (→87), modem rc0/nonfatal; heap-fix literal rc1 and heap2 literal rc1 expected (rc0 either = STOP NEGATIVE); WLAN present throughout. |
| G5 | U1 literal in hand | §1.2 set verbatim in tmp-copy plan (head `0x97700000, 0x03000000` present; CDSP/ADSP/NPU absent; no in-script Upper grep unless U1b triggered by coordinator). Build lane does not self-author variants. |
| G6 | U2 literal in hand | §2.2 block verbatim in tmp-copy plan (228 replaced, 229–232 unchanged). Build lane does not self-author block form. |
| G7 | Tmp-copy guards | `ROOT` pinned; `SCRATCH` re-guarded to build-lane `tmp/phase-*/` only; 207 omitted with R09 comment; `PATCH_RES` → tmp reserved-minus-fwregions; final FD to scratch `out-fd/`, never canonical `out/`. |
| G8 | J2 caps staged | `MAKEFLAGS=-j2`, tmp EDK2 `-n 2` (canonical `-n 4` line 304), `nice -n 10`, `timeout 1500`; no concurrent build lane. |
| G9 | Defaults | merged8 DSDT default (`env -u` pattern below), DWC3 on, `FD11_ALLOW_NO_HEAP2` unset for real build. |
| G10 | Syntax + diff gate | `bash -n` tmp copy PASS; scriptdiff vs canonical shows only intended lines (207 omit, PATCH_RES re-anchor, §1.2 U1 set, §2.2 U2-A, `-n 2` cap comment, ROOT/SCRATCH/out-fd guards); build log shows no executed heap-fix/heap2 apply and the expected else-WARN marker. |

Exact build-lane commands spec (from R09SPEC §4, U1/U2 references now
resolved to §1.2/§2.2; **SPEC ONLY — NOT RUN by this lane**):

```bash
export MAKEFLAGS=-j2
sha256sum /home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c \
          /home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc \
          /home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.fdf \
          /home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Include/DXE.inc \
          /home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Include/APRIORI.inc \
          /home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc
cp scripts/fd-build-windows11.sh tmp/phase-r09fd2/fd-build-r09rev2.sh
# tmp-copy edits (build lane, after G0): ROOT pinned; SCRATCH -> tmp/phase-r09fd2;
#   line 207 -> "# OMIT R09 step207 memmap-fwregions (a71pkg-memmap-fwregions.patch omitted, V-R09only)";
#   PATCH_RES -> tmp reserved-minus-fwregions (R09SPEC §1 descriptors);
#   lines 221-222 -> §1.2 U1 set; line 228 -> §2.2 U2-A (229-232 verbatim);
#   EDK2 -n 4 -> -n 2 with "# R09FD2 cap: EDK2 -n 2 (canonical -n 4 ignores MAKEFLAGS)" comment;
#   final FD cp -> scratch out-fd/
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

Remaining UNKNOWNs: **1 conditional — U1b only** (§1.3: in-script
Upper-address grep, excluded by recommendation; UNKNOWN-STOP only if
coordinator requires it in-script). Unconditional remaining UNKNOWNs:
**0**. (Re-anchored 208 patch text remains R09SPEC §1/coordinator-owned
spec gated by G4/G10 — not a U1/U2 unknown introduced here.)

## 4. Coordinator approval (explicit)

**Coordinator approval is still required before any build.** This lane
proposes the §1.2 U1 set and §2.2 U2-A block from evidence; it does not
approve them, does not authorize the tmp-copy edit, and does not clear
G0. No build lane may proceed on this audit alone.

## Harness

`scripts/test-r09resolve.py` (stdlib, reads only; seed writes tmp copy):
recomputes occurrence counts for every table literal above from
script/patches/MEMMAPFD/diff-logs and asserts counts as found (audit
machine-token rows must match recompute), recommended U1/U2 lines
verbatim in this audit, script lines 228–232 + 221–222 verbatim,
heap2 patch added-lines all comment-only, decision-tree/GO tokens
(11, G0–G10), conditional-U1b token, coordinator-approval token.
Seed `--seed`: copies this audit to `tmp/phase-r09resolve/audit-seed.md`,
flips count token `C1a script=0 patchesTot=2` → `C1a script=0 patchesTot=99`
(count token flip), seeded verify must FAIL rc1; production audit
untouched (sha before/after), seed copy removed.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-r09resolve.py` | PASS (rc0) | `logs/phase-r09resolve-harness.log` |
| `nice -n 10 python3 scripts/test-r09resolve.py --seed` | FAIL as required (rc1) | `logs/phase-r09resolve-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-r09resolve-harness-postclean.log` |

## Cleanup

Scratch only `tmp/phase-r09resolve/` (count probe + seed copy); deleted
entirely, verified absent (`logs/phase-r09resolve-cleanup.log`), harness
re-run PASS post-cleanup. No builds run, no patch files created, no
FD/img produced, canonical script/FD and live Mu tree untouched.
Deliverables only: this audit, `scripts/test-r09resolve.py`,
`logs/phase-r09resolve-*.log`.
