# HANGSYNTH11-AUDIT — hang ruled-out registry v11 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No websearch, no new source/binary traces, no device
ops, no Mu edits, no builds, no git. Scratch only
`tmp/phase-hangsynth11/` (deleted at end). Logs
`logs/phase-hangsynth11-*.log`.
Base: `acpi/HANGSYNTH10-AUDIT.md` (chain BLOCKED-L4, D10-01..D10-04,
29 rows DEAD 27 LIVE 2, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
r09rev ABSENT-build at its 2026-12-12T01:30:09+02:00 snapshot).
This file is a delta vs v10, not a full registry
reprint: no v10 verdict flips on boot-cause; counts carried unchanged.
v11 delta facts are R09-build-state/spec-reconciliation/disk facts:
boot-cause effect NONE on every row; build effect stated per row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 3
LIVE-RESIDUALS-V11: 4
TREE-LEAVES: 14
READINESS-CHAIN: BLOCKED-L5

## 0. Snapshot inventory (snapshot-or-absent, snapshot times stated)

Snapshots checked this lane: first check
2026-12-12T01:34:45+02:00, snapshot 2026-12-12T01:34:59+02:00
(`logs/phase-hangsynth11-snapshot.log`), final snapshot
2026-12-12T01:36:17+02:00
(`logs/phase-hangsynth11-snapshot-final.log`). Sibling audits live at
project root (not `acpi/`), except HANGSYNTH10 itself. A file ABSENT at
a snapshot is state-only below at that time: no verdict from that lane
is folded unless the audit landed and is quoted. Live checks are
bounded forms only: `lexists`/`readlink`/`listdir` names only, bounded
board/HEAD reads, no img stat/hash/content read this lane. Timing
note: the heavy R09FD4 sibling build landed its img then its audit
during this very lane — first check 01:34:45: `r09rev` img ABSENT and
`R09FD4-AUDIT.md` ABSENT; snapshot 01:34:59: img PRESENT (name in
`out/` listdir), audit still ABSENT (IN-FLIGHT state); harness run
then caught the audit landed (`lexists=True`); final snapshot
01:36:17: audit PRESENT, img present. Every token below is quoted at
its own snapshot time; §2 L4 PASS rests only on the landed-audit
tokens quoted there (FD sha + desc87), never on the img file alone.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH10-AUDIT.md` | PRESENT — `READINESS-CHAIN: BLOCKED-L4`, D10-01 PRESENT-SYMLINK-L1-CLOSED, D10-02 BOARD-REVERTED-SCHEMA1, D10-03 CACHE-RECLAIMED-R1-R8, D10-04 GENFW-COMPILED-MAKE-RC0; boot-cause NONE on every D10 row; DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, r09rev ABSENT-build at its snapshot |
| `RELEASE8-AUDIT.md` (sibling, root) | PRESENT — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, chain `READINESS-CHAIN: BLOCKED-L4` unchanged since RELEASE7 (L1 PRESENT-SYMLINK, L2 PRESENT 335784B, L3 PRESENT-VIA-SYMLINK, L4 ABSENT-BUILD, L5 ABSENT-PASS at its 2026-12-12T01:31:36+02:00 snapshot); `R09FD4-AUDIT.md` ABSENT there too (build in flight/heavy) |
| `STATUS7-AUDIT.md` (sibling, root) | PRESENT — `CLAIMS: 12`, `CHANGED: 2`, `UNCHANGED: 10`; disk C7 CHANGED to live `9007034368` / final `9005957120` margin `+1564037120` vs gate `7441920000` at its 01:32:37 snapshot; build-chain `READINESS-CHAIN: BLOCKED-L4`, `R09FD4-AUDIT.md` ABSENT at both its snapshots, r09rev lexists=False there (heavy build in flight, token only) |
| `FD12SPEC4-AUDIT.md` (sibling, root) | PRESENT at snapshot (landed since v10) — `TOKENS-RECONCILED: 17` reconciling FD12SPEC2/3 gates vs symlink-feed reality (YES-SYMLINK rows 1,3,4,5,6,7; NAME-ONLY row 2; CONDITIONAL rows 8,9,10; UNPROVEN rows 11,16; UNAFFECTED rows 12,13,14,15; MIXED row 17), SR1–SR6 symlink-risk list, B1–B8 FD12 invocation words-only spec; its own snapshot: `R09FD4-AUDIT.md` ABSENT, `logs/phase-r09fd4-build.log` present and growing 0 B → 97978 B between two bounded size reads, no r09/fd12-named file in its `out/` listdir then, df free 8143691776 B (volatile) — its R09FD4-ABSENT state since superseded by the mid-lane landing below |
| `R09FD4-AUDIT.md` (sibling, root) | **PRESENT at final snapshot 2026-12-12T01:36:17+02:00** (landed mid-lane; ABSENT at this lane's 01:34:45 and 01:34:59 checks) — HEADLINE `BUILD PASS rc0` MODE-A: FD 3145728 B sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods, packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, STOP-v2 scan S1/S2/S3 all absent in build log; STATE: B1-split asset only, NOT a fix, no device evidence |
| `out/Mu-a71-boot-r09rev.img` | PRESENT at 01:34:59 and final snapshot (name in `out/` listdir this lane; ABSENT at 01:34:45 first check) — listdir/name token only this lane, no own stat/hash/content read; size 1564672 B / sha `10cd638f…b7699dd0d` quoted from `R09FD4-AUDIT.md` §Pack, not measured here |
| `out/Mu-a71-boot-r08rev.img`, `out/Mu-a71-boot-r11rev.img` | PRESENT by name in `out/` listdir this lane (1564672 B each carried from v10); identity per v10 §5 |

## 1. Delta table vs v10

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v10; v11 delta rows are status rows and add no v10
registry row, so carried counts above do not change. Every row states
boot-cause effect explicitly: NONE expected on every row (build-state/
spec/disk facts, not hang-cause evidence); residuals/tree NO-CHANGE on
every row; build effect per row below (§2, §5).

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D11-01 | R09FD4 attempt state | r09rev ABSENT-build | BUILD-PASS-RC0 | `R09FD4-AUDIT.md` PRESENT at final snapshot (landed mid-lane: ABSENT at this lane's 01:34:45 + 01:34:59 checks, PRESENT at 01:36:17 final snapshot; FD12SPEC4 header independently caught it ABSENT with sibling build log growing 0 B → 97978 B): HEADLINE BUILD PASS rc0 — MODE-A restored config feed cured the `ScmDxeLA` failure that STOPped R09FD2/R09FD3 under MODE-B/mixed; FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` size 3145728 B; descriptor count 87 both methods (source 87, FD parse 87); packed `out/Mu-a71-boot-r09rev.img` sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` size 1564672 B; STOP-v2 scan S1/S2/S3 all absent in build log (`STOP-scan S1 present=False` etc.); STATE verbatim sense: B1-split asset only, NOT a fix, no device evidence this lane; img name in `out/` listdir this lane agrees (listdir token only, no own hash); boot-cause NONE expected; build effect: L4 closes PASS on the landed FD sha + desc87 tokens (§2 PASS rule satisfied), B1-split r09rev asset stocked, chain advances to L5 — a build PASS only, it is not hang-fix/device evidence and promotes no residual |
| D11-02 | FD12SPEC4 reconciliation | FD12SPEC3-carried-only | FD12SPEC4-RECONCILED-17 | FD12SPEC4 PRESENT at snapshot (landed since v10, first FD12SPEC row in this registry): `TOKENS-RECONCILED: 17` — YES-SYMLINK rows 1,3,4,5,6,7 (feed root, GenFw exec 335784, `MdeModulePkg`, brotli `c/include`, GenFds presence+strings), NAME-ONLY row 2 (expected name ≠ commit: HEAD `cfb93724a06ff86ff5ba971413368a7809ee42a5`, not `8f10084c` content), CONDITIONAL rows 8,9,10 (header/`PACKAGES_PATH`/Gate 8 hold only under consistent expected-path use + SR2 canonical-root comparison), UNPROVEN rows 11,16 (STOP v2 S1/S2/S3 + FD verify/pack need a real build log), UNAFFECTED rows 12,13,14,15, MIXED row 17 (L1–L3 YES-SYMLINK, L4/L5 UNPROVEN at its snapshot — L4 side since superseded by D11-01 landing); SR1–SR6 symlink risks + B1–B8 words-only FD12 sequence (§4); RELEASE8 chain tokens L1–L3 agree. Static spec only — no build run, no FD12 execution specified as run there; boot-cause NONE expected; build effect: FD12 invocation is now fully word-specified against symlink reality (B1 symlink-identity pre-gate closes the SR4 gap; Gate 8 adds realpath comparison) and its R09FD4-import rule now has a landed method to import (§4 PASS branch), but UNPROVEN rows 11/16 stand until a real FD12 MODE-A build log exists, so L5 does not flip |
| D11-03 | Disk margin token | 9005957120 STATUS7-final | LIVE-8846712832-MARGIN-1404792832 | STATUS7 final snapshot `DF_FREE 9005957120` margin `+1564037120` vs gate `7441920000` (01:32:37); FD12SPEC4 snapshot df 8143691776 B ≥ 7441920000 (its lane, volatile, moved ~0.75 GB between its two reads); R09FD4 B1 gate live `9009774592` B PASS (its audit §Pre-gates); live this lane swung with sibling build/cleanup: 01:34:45 `7984787456` / `+542867456`, 01:34:59 snapshot `DF_FREE 7975952384` margin `+534032384` (build mid-flight), final snapshot 01:36:17 `8846712832` margin `+1404792832` vs `7441920000` (after R09FD4 landing/cleanup) — ≥ gate at every reading, never rested on a single one; volatile, snapshot-only; boot-cause NONE expected; build effect: disk headroom only — fresh df ≥ 7441920000 pre-copy stays binding at any build lane (FD12SPEC4 B4), no snapshot margin here may be reused as a build-time reading |

Notes: D11-01 landed in two steps during this lane (img at
01:34:59 snapshot, audit by the harness run / 01:36:17 final
snapshot); until the audit landed the correct token was IN-FLIGHT
(§2 rule), and PASS is claimed now only because the landed audit
supplies FD sha + desc87 tokens. D11-02 landed since v10 and changes
only the spec layer: FD12SPEC4 explicitly copies FD12SPEC2/3 and
imported no R09FD4 method at its snapshot (R09FD4 not yet landed
then) — that import now fires for the next FD12 lane per its header
rule (§4). D11-03: the margin swing is concurrent sibling activity
(heavy build consuming, then cleanup releasing), not a this-lane
claim; RELEASE8 §3/STATUS7 §Disk carry the same volatile-snapshot
wording. None of these rows is device evidence, so no residual
promotes or demotes and no tree leaf changes.

## 2. Readiness chain (exact-name dir → GenFw binary → feed GenFds → R09 retry → FD12)

Link-by-link PRESENT/PASS/ABSENT tokens, sourced. The chain was
BLOCKED-L4 at v10, RELEASE8, and STATUS7; it is now BLOCKED-L5: L1
name closed by symlink (v10 D10-01), L2 binary produced (v10 D10-04,
335784), L3 content reachable at the expected path through that
symlink, L4 PASS on landed R09FD4 tokens (D11-01), L5 not run.
PASS rule for L4 (this lane, binding): PASS is claimed only on FD sha
+ desc87 tokens quoted from a landed `R09FD4-AUDIT.md` — those tokens
now exist (below), so PASS is claimed; at the 01:34:59 snapshot
(audit still ABSENT) this lane correctly held IN-FLIGHT and claimed
no PASS from the img file alone. MODE-A eligibility still needs a
fresh FD12SPEC4 B1/B2/B3 re-run at any FD12 lane (§4) — this synthesis
claims no Gate 3A pass beyond the sourced tokens + live bounded
checks below. Live checks are bounded forms only:
lexists/readlink/bin listdir names only for the live recheck.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; live this lane at final snapshot: feeds listdir 2 names, `mu_basecore-8f10084c` lexists=True islink=True readlink=`mu_basecore-89034cbb` isdir=True, HEAD via symlink same full commit; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 live this lane; RELEASE8/STATUS7/FD12SPEC4 row 1+17 agree (FD12SPEC4: YES-SYMLINK); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; live this lane at final snapshot: `bin/GenFw` lexists True via expected path, size stat 335784; FD12SPEC4 row 3 YES-SYMLINK (335784 B exec ELF magic `7f454c46` via expected path); RELEASE8/STATUS7 L2 tokens agree; producing the binary clears only the script gate / bare-name lookup, not the SCMDIAG class-(a) GenFds-python failure (GENFW2 §4, GENFW3 STATE) |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path into found tree at same commit: `FfsInfStatement.py` PRESENT 56034 B (`Trying to apply common rule` line 620, `Packing binaries from inf file` line 519) and `Section.py` PRESENT 6664 B (`is not same with file type` line 134) (FEEDRESTORE7 Gate3A-via-expected; FD12SPEC4 rows 6–7 YES-SYMLINK presence+strings only); live stat this lane via expected path agrees on sizes 56034/6664 under `BaseTools/Source/Python/GenFds/`; Gate 3A-GenFds content reachable at expected path through symlink, not a real-dir fetch; presence proves the emitter pair exists, never that it will pack `ScmDxeLA` (FD12SPEC3 §2 limit via FD12SPEC4 row 11) — R09FD4's MODE-A build log is the first actual-build closure of class-(a) for the R09 variant (its STOP-scan absent), FD12's own closure still needs its build log (§4 B6) |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PRESENT at final snapshot (landed mid-lane): HEADLINE BUILD PASS rc0, FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, packed r09rev img 1564672 B sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, `STOP-scan S1 present=False` / S2 / S3 all absent; img name in `out/` listdir this lane agrees (listdir token only); PASS rule satisfied on FD sha + desc87 tokens — claimed as found: PASS (was ABSENT-build at v10, IN-FLIGHT at this lane's 01:34:59 snapshot) |
| L5 FD12 | L5 FD12 ABSENT-pass | FD12SPEC3 STOP v2 + FD12SPEC4 row 11/16 UNPROVEN carried; no FD12-named out file / build log at RELEASE8/STATUS7/FD12SPEC4/final snapshots; no FD12 pass claimed; next link is the FD12 words-only sequence in §4 (FD12SPEC4 B1–B8 with landed-R09FD4 method imported verbatim), Gate 3A fresh re-run still required there |

Chain state: was `READINESS-CHAIN: BLOCKED-L4` (v10, RELEASE8,
STATUS7), now `READINESS-CHAIN: BLOCKED-L5` — L1 name resolved by
symlink, L2 binary produced (335784) and reachable via the
symlink-name, L3 content reachable at the expected path through that
symlink (FD12SPEC4 rows 1,3–7 YES-SYMLINK), L4 PASS on landed
R09FD4 FD sha + desc87 tokens, L5 FD12 not run (FD12SPEC4 rows 11/16
UNPROVEN). RELEASE8 (PRESENT) independently tokened BLOCKED-L4
unchanged at its snapshot with `CHANGED: 0` / `UNCHANGED: 7` — before
the R09FD4 landing this lane caught. This lane ran no build and no
make; the R09FD4 make/build/pack are the sibling lane's, quoted here.

## 3. Live residuals v11 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V11: 4 — order CONFIRMED same as v10 §3: unmodelled photo
text > EL3 freeze > corruption > joint memmap. All v11 delta rows are
build-state/spec/disk facts with boot-cause effect NONE expected; none
supplies device evidence, so no residual promotes or demotes.
FD12SPEC4 is a static reconciliation (no build log, no photo) and
R09FD4 BUILD PASS is a build-only result (its STATE: NOT a fix, no
device evidence) — neither is a live discriminator for any residual.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v11 row supplies photo text; EXC2 discriminator still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v11 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: build-state/spec/disk facts (D11-01..D11-03) prove source/feed/build/disk facts only; flashed-vs-packed device readback remains unproven, and a landed R09FD4 BUILD PASS + spec reconciliation are build-assets risk, NOT a boot-cause / corruption promotion (the MODE-A cure of the GenFds `ScmDxeLA` build failure is a build-log fact, not flashed-image evidence).
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v11 row adds margin evidence; r09rev PASS (§5) stocks the memmaprev B-branch asset but adds no photo/margin discriminator, no rank change without photo.

## 4. Decision tree v11 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v10 §4 / HANGSYNTH9 §4
(DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below
verbatim from `acpi/HANGSYNTH10-AUDIT.md` §4:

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
rewording results.

## 5. B-branch readiness (B1) + post-R09 decision branches (words only)

| Asset | Readiness |
|---|---|
| `out/Mu-a71-boot-r08rev.img` | PRESENT by name in `out/` listdir this lane (1564672 B carried from v10) |
| `out/Mu-a71-boot-r11rev.img` | PRESENT by name in `out/` listdir this lane (1564672 B carried from v10) |
| `out/Mu-a71-boot-r09rev.img` | PRESENT (landed mid-lane, §0 timing note) — PASS per landed `R09FD4-AUDIT.md` (1564672 B / sha `10cd638f…` quoted from its §Pack, listdir token only this lane) |

B1 unblock (words only, chain links in order): exact-name path resolved
by symlink (v10 D10-01, done) → GenFw binary produced at the expected
path (v10 D10-04, 335784, done by GENFW3 lane) → feed GenFds verified
at the expected path (reachable via symlink, §2 L3; FD12SPEC4 rows
6–7 presence+strings; R09FD4 MODE-A build log now supplies the first
actual-build closure for the R09 variant) → R09 retry PASS (done,
D11-01) → FD12 (§4 PASS branch). B1 completes only after feed restore
+ R09 retry PASS (words from OUTCOME R26/SPLITSPEC, carried from v10)
— both now sourced, B1-split assets fully stocked (r08rev/r11rev/
r09rev present); FD12 itself is the §4 PASS-branch sequence, not run
here.

Post-R09 decision branches (words only, no new steps invented here):

- **PASS branch — FIRED at snapshot**: `R09FD4-AUDIT.md` landed with
  FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`
  (3145728 B) + descriptor count 87 both methods + packed img
  `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`
  (1564672 B). Words for the next lanes: fold R26 sha/size (GUIDE33
  prep: guides carrying the new R26/FD sha+size+order tokens +
  harness-pass form, per RELEASE8 G5 missing artifact; fold tokens
  here are the quoted FD sha/size and packed-img sha/size above) +
  FD12 per FD12SPEC4 §2 (B1 symlink-identity pre-gate → B2 Gate 3A →
  B3 Gate 3A-GenFds presence-only → B4 unchanged pre-gates incl.
  fresh df ≥ 7441920000, never from this snapshot → B5 tmp-copy build
  caps → B6 STOP v2 scan → B7 FD verify 3145728 B / descriptor counts
  **89** → B8 pack `out/Mu-a71-boot12-fd12.img`); import the landed
  R09FD4 MODE-A decision verbatim before any FD12 run (FD12SPEC4
  header rule, now satisfiable).
- **FAIL-STOP branch — not fired for R09, still binding for FD12**:
  token class per FD12SPEC3 STOP v2 (Table A, any-match = STOP
  NEGATIVE, no FD/img claim, verify+pack NOT RUN, no retry
  improvisation, no FDF/INF/`ScmDxeLA` edits): S1
  `File Type 'PE32' of File ScmDxe.efi in Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same with file type 'DXE_DEPEX' from Rule in FDF`;
  S2 `Trying to apply common rule RULE.COMMON.DXE_DRIVER.BINARY for INF Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf`;
  S3 `Packing binaries from inf file : Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf`.
  R09FD4's build log scanned S1/S2/S3 all absent (its §Verify), so
  this branch did not fire there; Table B/C tokens (e.g.
  `VERDICT-A-IN-TREE-GENFDS`) are provenance/context, NOT STOP
  triggers, and stay the FD12 B6 scan rule.

## 6. Harness / seed / logs

- `scripts/test-hangsynth11.py` (stdlib only): delta-row count vs
  `DELTA-ROWS` token + sequential D11 numbering, old/new verdict pairs
  per row, tokens (chain token `READINESS-CHAIN: BLOCKED-L5` as found
  + was-token `READINESS-CHAIN: BLOCKED-L4`, GenFw token
  `GENFW_SIZE=335784` / 335784, R09FD4 PASS tokens FD sha
  `36a8fc07…333fa` + img sha `10cd638f…b7699dd0d` + descriptor count
  87 both methods, FD12SPEC4 tokens `TOKENS-RECONCILED: 17` /
  YES-SYMLINK / NAME-ONLY / CONDITIONAL / UNPROVEN / UNAFFECTED /
  `FEED_GENFDS_FFS_OK` form, FD12SPEC3 S1/S2/S3 exact substrings +
  `STOP NEGATIVE` + `VERDICT-A-IN-TREE-GENFDS`, fold R26 sha/size +
  GUIDE33 tokens, disk tokens 9005957120 / 1564037120 / 8143691776 /
  7975952384 / 534032384 / 8846712832 / 1404792832 / 7441920000,
  RELEASE8 `PASS: 0 BLOCKED: 7` carried, L1..L5 link tokens, per-row
  boot-cause NONE expected + build effects), residual count + rank
  order, tree-leaf count statement (`TREE-LEAVES: 14` + DT-01..DT-14
  rows == 14, DT lines verbatim vs `acpi/HANGSYNTH10-AUDIT.md` §4),
  live bounded checks (feeds listdir 2 names, symlink
  lexists/islink/readlink/isdir, HEAD via symlink, board
  prefix/full-sha/size/schema_version count 0, bin `GenFw` lexists
  via expected path, GenFw size stat 335784 only as the
  GENFW3-sourced verify token, GenFds sizes 56034/6664 via expected
  path, r08rev/r11rev names in `out/` listdir; R09FD4-audit state +
  r09rev `out/` listdir token + df PRINTED snapshot-only, not
  asserted — sibling state moves mid-lane, §0 timing note). No
  builds, no img hashing/content reads, no walks beyond named
  paths/listdir.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth11/`, flips
  token `335784` → `335785` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1 (GenFw-size token mismatch);
  production audit untouched; seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth11/` removed, verified absent; harness
  re-run PASS post-cleanup. Logs: `logs/phase-hangsynth11-*.log`.
