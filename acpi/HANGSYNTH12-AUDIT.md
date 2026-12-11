# HANGSYNTH12-AUDIT — hang ruled-out registry v12 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no device ops,
no Mu edits, no git ops. Python harness only (`nice -n 10`, ≤60 s).
Scratch only `tmp/phase-hangsynth12/` (deleted at end, verified absent).
Logs `logs/phase-hangsynth12-*.log`.
Base: `acpi/HANGSYNTH11-AUDIT.md` PRESENT (chain BLOCKED-L5, D11-01..D11-03,
29 rows DEAD 27 LIVE 2, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
R09FD4 landed mid-lane there); else `acpi/HANGSYNTH10-AUDIT.md`
(BLOCKED-L4 at its snapshot) — v11 is PRESENT, so v11 is the base.
This file is a delta vs v11/v10, not a full registry reprint: no v11/v10
verdict flips on boot-cause; counts carried unchanged.
v12 delta facts are R09-closed/B1-complete/FD12-pending/order-fix facts:
boot-cause effect NONE on every row; build effect stated per row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 4
LIVE-RESIDUALS-V12: 4
TREE-LEAVES: 14
READINESS-CHAIN: BLOCKED-L5

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked 2026-12-12T01:37:56+02:00 this lane
(`logs/phase-hangsynth12-snapshot.log`). Sibling audits live at project
root (not `acpi/`), except HANGSYNTH11/HANGSYNTH10 themselves. A file
ABSENT at snapshot is state-only below: no verdict from that lane is
folded unless the audit landed and is quoted. Live checks bounded forms
only: `lexists`/`listdir` names + named stat sizes, no img hash/content
read, no scan >10 MB this lane. FD12BUILD was IN-FLIGHT at snapshot
(build log present, audit absent, §2 L5 rule) — sibling state may move
again after this snapshot; tokens below are as found at their times.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH11-AUDIT.md` | PRESENT — `READINESS-CHAIN: BLOCKED-L5`, D11-01 BUILD-PASS-RC0 (R09FD4 landed mid-lane there), D11-02 FD12SPEC4-RECONCILED-17, D11-03 disk margin; boot-cause NONE on every D11 row; DEAD 27 LIVE 2, 4 residuals, 14-leaf tree |
| `acpi/HANGSYNTH10-AUDIT.md` | PRESENT — `READINESS-CHAIN: BLOCKED-L4` at its snapshot (else-branch authority if v11 had been absent: BLOCKED-L4), D10-01..D10-04; r09rev ABSENT-build there, since superseded by D12-01 |
| `R09FD4-AUDIT.md` (sibling, root) | PRESENT — PASS: `BUILD PASS rc0` MODE-A, FD 3145728 B sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods (desc 87), packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, STOP-v2 scan S1/S2/S3 all absent (STOP-v2 absent); STATE: B1-split asset only, NOT a fix, no device evidence |
| `RELEASE9-AUDIT.md` (sibling, root) | PRESENT — chain `READINESS-CHAIN: BLOCKED-L5`, `PASS: 0 BLOCKED: 7`, G1–G7 UNCHANGED since RELEASE8, `BLOCKER-REFINED: 1` (L4 ABSENT-BUILD → PRESENT-BUILD); its R09FD4 evidence form: log tail `BUILD_RC=0`, log stable `growing=False` at its snapshot |
| `GUIDE34-AUDIT.md` (sibling, root) | PRESENT — order fix D1–D4 landed in living docs only (`BISECT-PROTOCOL.md`, `OUTCOME-AUDIT.md` edited; canonical flash sequence `R08→R11→R09`, SPLITSPEC diagnostic order labelled distinct from flash sequence); D5 SPECX2 no-edit correction note only; pending-build wording deliberately preserved there (its §0: fold-in is a later lane) |
| `GUIDE35-AUDIT.md` (sibling, root) | PRESENT at snapshot (landed since v11) — r09rev PASS doc fold-in SPEC, report only, NO doc edits executed there: real tokens img 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, FD `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` / 3145728 B, counts 87/87, Heap 2/1, WLAN 1, oversize +30720 B vs 1533952; per-file replacements O1–O7/B1/T1/P1 spec'd, apply order §3, harness re-run list §4; living docs still carry pending-build wording at its snapshot |
| `FD12BUILD-AUDIT.md` (sibling, root) | **ABSENT at snapshot 2026-12-12T01:37:56+02:00** (`lexists=False`, no root `*FD12BUILD*` audit; `logs/phase-fd12build-*.log` present incl. build log, `tmp/phase-fd12build/` exists — canonical FD12 build IN-FLIGHT, no `out/Mu-a71-boot12-fd12.img` in `out/` listdir at snapshot) — state-only: no FD12 sha/desc claimed from it (§2 PASS rule) |
| `out/Mu-a71-boot-r08rev.img`, `out/Mu-a71-boot-r09rev.img`, `out/Mu-a71-boot-r11rev.img` | PRESENT by name + stat size 1564672 B each in `out/` listdir this lane (names/sizes only, no own hash); r09rev identity per `R09FD4-AUDIT.md` §Pack quoted above |
| `PIT-AUDIT.md` (sibling, root) | PRESENT — BOOT capacity NEGATIVE-absent (no PIT dump on host): boot9/boot10 token 1533952 B / 2996 blocks, requirement BOOT blocks ×512 ≥ 1533952, margin formula `margin = BOOT_bytes − 1533952`, BOOT block count UNKNOWN, fit device-proven by earlier flash not PIT-proven (§5 PIT gate) |

## 1. Delta table vs v11/v10

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v11/v10; v12 delta rows are status rows and add no
v11/v10 registry row, so carried counts above do not change. Every row
states boot-cause effect explicitly: NONE on every row (build-state/spec/
doc facts, not hang-cause evidence); residuals/tree NO-CHANGE on every
row; build effect per row below (§2, §5).

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D12-01 | R09 MODE-A PASS closes L4 | ABSENT-build at v10 / landed-mid-lane PASS at v11 | L4-CLOSED-R09REV-PASS | `R09FD4-AUDIT.md` PRESENT PASS: BUILD PASS rc0 MODE-A cured the `ScmDxeLA` MODE-B/mixed failure; FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B; descriptor count 87 both methods; packed img sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B; STOP-v2 S1/S2/S3 all absent in build log (STOP-v2 absent); `RELEASE9-AUDIT.md` independently moved chain BLOCKED-L4 → BLOCKED-L5 on r09rev img + `BUILD_RC=0` tail; boot-cause NONE; build effect: L4 closed PASS on FD sha + desc87 tokens, chain advances to L5 — build PASS only, NOT a fix, no device evidence, promotes no residual |
| D12-02 | B1 splits complete | partial at v10 (r08rev/r11rev only, r09rev ABSENT-build) / stocked at v11 | B1-SPLITS-COMPLETE | `out/` listdir this lane: `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img` all PRESENT 1564672 B each (names/sizes only); B1 words (OUTCOME R26/SPLITSPEC via v11 §5): B1 completes only after feed restore + R09 retry PASS — both now sourced (L1–L3 §2 + D12-01); boot-cause NONE; build effect: B1-split assets fully stocked r08/r09/r11, flash still sequence-gated `R08→R11→R09` on B-branch photos + PIT gate (§5), stocked ≠ flashed, no hang-cause claim |
| D12-03 | FD12 canonical pending | L5 ABSENT-pass, FD12SPEC4 rows 11/16 UNPROVEN at v11 | FD12-CANONICAL-PENDING-IN-FLIGHT | `FD12BUILD-AUDIT.md` ABSENT at snapshot 2026-12-12T01:37:56+02:00 while `logs/phase-fd12build-build.log` present + `tmp/phase-fd12build/` exists and no `Mu-a71-boot12-fd12.img` in `out/` listdir (canonical build in flight, sibling lane); no FD12 sha/desc tokens exist to quote; boot-cause NONE; build effect: none yet — L5 PASS only with FD12BUILD audit sha+desc tokens (§2 rule), absent those tokens L5 stays the blocker and chain stays BLOCKED-L5 as found; FD12 itself is the FD12SPEC4 B1–B8 words-only sequence, not run here |
| D12-04 | GUIDE34 order fix + GUIDE35 fold-in spec | diagnostic/flash order conflated + r09rev pending-build wording at v10/v11 | ORDER-FIX-D1-D4-FOLDIN-SPEC | `GUIDE34-AUDIT.md`: D1 BISECT:24, D2 OUTCOME:96, D3 OUTCOME:95, D4 OUTCOME:103 fixed (flash `R08→R11→R09` canonical, SPLITSPEC diagnostic order labelled distinct, quoted tail verbatim), D5 no-edit; `GUIDE35-AUDIT.md` PRESENT spec-only (no living-doc edits executed there): O1–O7/B1/T1/P1 replacements carry r09rev present tokens + oversize note, apply order + harness list; boot-cause NONE; build effect: none (order/doc layer only) — photo decision words update in §5, living-doc fold-in still a future edit lane |

Notes: D12-01 formalizes what v11 caught mid-lane (img then audit
landing) into a closed link, now corroborated by RELEASE9's chain move
and GUIDE35's live re-hashed tokens; it does not re-open any v11 verdict
on boot-cause. D12-03 is deliberately state-only: a build log existing
is IN-FLIGHT evidence, never PASS evidence. D12-04 changes reading
order only — GUIDE34 kept pending-build wording on purpose, GUIDE35
specs its removal without executing it, so living docs and this registry
must not be quoted as already folded-in. None of these rows is device
evidence, so no residual promotes or demotes and no tree leaf changes.

## 2. Readiness chain (exact-name dir → GenFw binary → feed GenFds → R09 retry → FD12)

Link-by-link PRESENT/PASS/ABSENT tokens, sourced. Chain was BLOCKED-L4
at v10, BLOCKED-L5 at v11 and RELEASE9; it stays BLOCKED-L5 as found
this lane: L1 name closed by symlink (v10 D10-01), L2 binary produced
(v10 D10-04, 335784), L3 content reachable at the expected path through
that symlink, L4 PASS/CLOSED on R09FD4 tokens (D12-01), L5 in flight.
PASS rule for L5 (this lane, binding): L5 PASS is claimed only with
`FD12BUILD-AUDIT.md` sha+desc tokens quoted from a landed audit (FD sha256
+ descriptor count, FD12SPEC4 B7 form 3145728 B / desc 89) — those tokens
do not exist at snapshot (audit ABSENT, §0), so no L5 PASS is claimed
here from a build log, a tmp tree, or an img name. If FD12BUILD lands
with sha+desc tokens, a later synthesis may flip L5 PASS on those tokens
only. Live checks bounded forms only (names/stat sizes).

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); v11/RELEASE9 L1 tokens agree (PRESENT-SYMLINK); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12SPEC4 row 3 YES-SYMLINK (335784 B exec ELF via expected path); producing the binary clears only the script gate / bare-name lookup, not by itself the SCMDIAG class-(a) GenFds-python failure |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B (`Trying to apply common rule` line 620, `Packing binaries from inf file` line 519) and `Section.py` PRESENT 6664 B (`is not same with file type` line 134), presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); R09FD4 MODE-A build log supplied first actual-build closure for the R09 variant, FD12's own closure still needs its build log |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent; RELEASE9 corroborates PRESENT-BUILD + `BUILD_RC=0` tail + chain BLOCKED-L5; GUIDE35 live re-hash of img matches; PASS on FD sha + desc87 tokens |
| L5 FD12 | L5 FD12 IN-FLIGHT-PENDING | `FD12BUILD-AUDIT.md` ABSENT at snapshot, sibling canonical build in flight (build log present, tmp tree exists, no fd12 img in `out/` listdir); FD12SPEC4 rows 11/16 UNPROVEN until a real FD12 build log; L5 PASS only with FD12BUILD audit sha+desc tokens — not claimed; next link is FD12SPEC4 B1–B8 (B6 STOP-v2 scan still binding: S1 `File Type 'PE32' of File ScmDxe.efi in Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same with file type 'DXE_DEPEX' from Rule in FDF`, S2 `Trying to apply common rule RULE.COMMON.DXE_DRIVER.BINARY for INF Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf`, S3 `Packing binaries from inf file : Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf`, any-match = STOP NEGATIVE) |

Chain state: was `READINESS-CHAIN: BLOCKED-L4` (v10), `READINESS-CHAIN: BLOCKED-L5`
(v11, RELEASE9), now `READINESS-CHAIN: BLOCKED-L5` as found — L1–L4
sourced PRESENT/PASS above, L5 FD12 canonical pending IN-FLIGHT. This
lane ran no build and no make; R09FD4 and FD12BUILD builds are sibling
lanes, quoted/observed state-only here.

## 3. Live residuals v12 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V12: 4 — order CONFIRMED same as v11 §3 / v10 §3:
unmodelled photo text > EL3 freeze > corruption > joint memmap. All v12
delta rows are build-state/spec/doc facts with boot-cause effect NONE;
none supplies device evidence, so no residual promotes or demotes.
R09FD4 BUILD PASS stocks a B-branch asset and GUIDE34/GUIDE35 fix words
only — neither is a live discriminator for any residual.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v12 row supplies photo text; EXC2 discriminator still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v12 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: build-state/spec/doc facts (D12-01..D12-04) prove source/feed/build/doc facts only; flashed-vs-packed device readback remains unproven, and a landed R09FD4 BUILD PASS + in-flight FD12 build are build-assets risk, NOT a boot-cause / corruption promotion.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v12 row adds margin evidence; r09rev PASS (§5) stocks the memmaprev B-branch asset but adds no photo/margin discriminator, no rank change without photo.

## 4. Decision tree v12 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v11 §4 / HANGSYNTH10 §4
(DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below
verbatim from `acpi/HANGSYNTH11-AUDIT.md` §4:

| Leaf | Path / last-line | Next action (leaf) |
|---|---|---|
| DT-01 | FD2=C frozen predecessor: `CoreInitializeMemoryServices:` only / partial glyph, no ASSERT | `FD2S-SECL` spec: seclog restore + sec_log readout bypasses FB writer; proceeds past GCD lines ⇒ §2(ii) confirmed, still frozen ⇒ not R01-internal |
| DT-02 | FD2=C exact Appendix-A ASSERT line (any DEAD-registry text verbatim) | `READBACK-SPEC` only; file line verbatim, no patch spec until readback/live discriminator resolves §2(i)/(iii) |
| DT-03 | FD2=C `Loading driver <GUID>` / `…at … <name>.efi` last | Named-driver lane spec (GUID→driver first); `FD12-NODWC3` only if last line names Xhci GUIDs |
| DT-04 | FD2=C SEC text: `Failed to Locate "DXE Heap"…` / `Failed to Configure MMU!` / `Failed to Decompress FV!` / `Failed to Load DXE Core!` / `[Sec] Hob.c` / `[Sec] MemoryInitPei.c(50)` / `[Sec] FwVol.c` | SEC-lane spec per exact text (lookup/MMU/FV/HOB-cap branches); no DxeCore or memmap patch justified |
| DT-05 | FD2=C `[EnvDxe]` text (Appendix F) | EnvDxe-lane spec owns; no memmap patch (RO2-21) |
| DT-06 | FD2=C exception dump (Appendix G) or no text after SEC banner | Exception lane: transcribe PC/ESR/FAR verbatim, no Length patch; no-text subcase ⇒ silent-window lane, `FD2S-SECL` only with sec_log plan attached |
| DT-07 | FD2=A → pristine A1 (passes, MemoryBaseAddress present) | `FD2S-SECL` spec first (R01/seclog-drop discriminator, ROWSTRIAGE outcome-A order); pristine base/build exonerated |
| DT-08 | FD2=A → pristine A2 (same hang text verbatim) | Outside-stack lane: pristine-base/build spec + `READBACK-SPEC`; photo text is prime evidence; no FD2/memmap/seclog patch justified |
| DT-09 | FD2=A → pristine different text | Appendix-A map: route to DT-01..DT-06 leaf by exact last line; do not force into A1/A2 |
| DT-10 | FD2=B → boot11 D (same Length text, same location as FD10) | Memmap-revert variant sequence (specs): `FD12-MM-R09R18` → `FD12-MM-R11OFF` → `FD12-MM-R08OFF+R09R18` → `FD12-MM-FULLREV`; backups `FD12-MM-R12OFF`, `FD12-MM-R14OFF`; `FD12-MP-FLOOR` only if last line is verbatim `:529` |
| DT-11 | FD2=B → boot11 D-later, last line names XhciDxe/XhciPciEmulation dispatch | `FD12-NODWC3` revert spec (drop Xhci pair from DXE.inc/APRIORI.inc); merged8 ACPI still later, not suspect here |
| DT-12 | FD2=B → boot11 D-later, other `Loading driver` last | Named-driver lane spec for that driver; no memmap/DWC3 patch without the name |
| DT-13 | FD2=B → boot11 D-different (different pre-DxeCore text/no text) | Appendix-A map: treat as C, route to DT-01..DT-06 by exact last line; do not call it D |
| DT-14 | FD2=B → boot11 passes DxeCore and DWC3 dispatch (no D hang) | boot12 = FD11-stack pack spec as-is (no FD12 patch); next-stage photo protocol, post-DxeCore/merged8 lane owns any later hang |

Tree-leaf count statement: TREE-LEAVES: 14 (DT-01..DT-14 above, count 14,
14 leaves unchanged). r09rev PASS (§5) stocks the DT-10 sequence;
DT-10 leaf text names spec tokens, not img filenames, so no leaf
rewording results. GUIDE34 D2/D3 relabels keep the SPLITSPEC diagnostic
quote inside DT-10 context distinct from flash sequence `R08→R11→R09`;
no leaf text changes for that.

## 5. Photo decision update + B1 readiness (words only)

| Asset | Readiness |
|---|---|
| `out/Mu-a71-boot-r08rev.img` | PRESENT by name + stat 1564672 B this lane |
| `out/Mu-a71-boot-r11rev.img` | PRESENT by name + stat 1564672 B this lane |
| `out/Mu-a71-boot-r09rev.img` | PRESENT by name + stat 1564672 B this lane — PASS per `R09FD4-AUDIT.md` (sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` quoted, listdir/stat only here) |

Photo decision update (words only; this lane edits no living doc):
the r09rev branch is no longer pending-build — it is now a stocked
flashable asset: `out/Mu-a71-boot-r09rev.img` present 1564672 B sha256
`10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`,
embedded FD `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`
/ 3145728 B, descriptor count 87 both methods, Heap 2/1, WLAN present.
Superseded decision words (still literal in `PHOTO-INTAKE.md:48`,
OUTCOME R26, BISECT 2-B1c, TEST-GUIDE assets row at GUIDE35 snapshot):
`` `r09rev` pending-build — `out/Mu-a71-boot-r09rev.img` pending-build
(R09FD3 STOP NEGATIVE, no FD/img; no size/sha claimed) ``.
Replacement decision words are GUIDE35's spec (P1/O4/T1/B1, not yet
executed in living docs): `` `r09rev` present — `out/Mu-a71-boot-r09rev.img`
present 1564672 B sha256 `10cd638f…99dd0d` (87 desc, Heap 2/1, WLAN
present), flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09) ``
— flashable means stocked-and-sequence-gated asset, **asset only, not a
fix**, flashed only on B1 photo sequence after r08rev then r11rev.

PIT gate (binding on that flash): img 1564672 B > 1533952 B boot10 size
token by +30720 B → OVERSIZE FLAG, fit NOT claimed. `PIT-AUDIT.md` is
NEGATIVE-absent: no PIT dump on host, BOOT block count UNKNOWN, margin
vs the 1533952 token (`margin = BOOT_bytes − 1533952`) cannot be stated,
and earlier boot9/boot10 Heimdall success proves fit for those imgs on
device, not PIT-proven capacity for this larger img. Gate form
(`PHOTO-INTAKE.md` intake fields): record BOOT size from pit-parse
(or `BOOT-SIZE-NOT-FOUND`), check img size ≤ BOOT size before flash —
if no / not-checked, STOP, do not flash. No BOOT-size token is invented
or borrowed from the fixture math in PIT-AUDIT harness output.

## 6. Harness / seed / logs

- `scripts/test-hangsynth12.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token + sequential D12 numbering, old/new verdict
  pairs per row, per-row boot-cause NONE + build effect tokens (FD sha
  `36a8fc07…333fa` token `36a8fc07`, img sha `10cd638f…`, desc 87,
  STOP-v2 absent, `BUILD_RC=0` RELEASE9 tail token, chain token
  `READINESS-CHAIN: BLOCKED-L5` as found + was-token BLOCKED-L4,
  L1..L5 link tokens with L5 `IN-FLIGHT-PENDING` and the rule
  PASS-only-with-FD12BUILD-sha+desc enforced in code: an `L5 FD12 PASS`
  claim in this audit fails unless a landed `FD12BUILD-AUDIT.md` carries
  a 64-hex sha + descriptor token; GUIDE34 D1–D4 / GUIDE35 spec tokens,
  PIT gate tokens 1564672 / 1533952 / +30720 / BOOT unknown, photo
  decision words present-vs-pending-build, GENFW 335784, board/symlink/
  HEAD tokens), residual count + rank order (confirm/no-reorder vs v11),
  tree-leaf count statement (`TREE-LEAVES: 14` + DT-01..DT-14 == 14,
  DT lines verbatim vs `acpi/HANGSYNTH11-AUDIT.md` §4), live bounded
  checks (feeds symlink lexists/islink/readlink, board sha/size,
  GenFw stat 335784 via expected path, GenFds sizes 56034/6664,
  r08rev/r09rev/r11rev names+sizes in `out/`; FD12BUILD audit state +
  fd12build log/tmp presence + BOOT/PIT state PRINTED snapshot-only,
  not asserted — sibling build in flight). No builds, no img hashing,
  no scans >10 MB, no walks beyond named paths/listdir.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth12/`, flips
  token `36a8fc07` → `36a8fc08` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth12/` removed, verified absent; harness
  re-run PASS post-cleanup. Logs: `logs/phase-hangsynth12-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth12.py`,
`logs/phase-hangsynth12-*.log`. No git ops, no builds, no QEMU.
