# HANGSYNTH13-AUDIT — hang ruled-out registry v13 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no device ops,
no Mu edits, no git ops. Python harness only (`nice -n 10`, ≤60 s).
Scratch only `tmp/phase-hangsynth13/` (deleted at end, verified absent).
Logs `logs/phase-hangsynth13-*.log`.
Base: `acpi/HANGSYNTH12-AUDIT.md` PRESENT (chain BLOCKED-L5, D12-01..D12-04,
29 rows DEAD 27 LIVE 2, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
R09FD4 PASS closed L4, FD12 canonical IN-FLIGHT at its snapshot,
GUIDE35 fold-in spec-only there).
This file is a delta vs v12, not a full registry reprint: no v12/v11/v10
verdict flips on boot-cause; counts carried unchanged.
v13 delta facts are FD12BUILD-landed/GUIDE36-applied/disk-token facts:
boot-cause effect NONE on every row; build effect stated per row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 3
LIVE-RESIDUALS-V13: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked 2026-12-12T01:41:11+02:00 this lane
(`logs/phase-hangsynth13-snapshot.log`). Sibling audits live at project
root (not `acpi/`), except HANGSYNTH12 itself. A file ABSENT at snapshot
is state-only below: no verdict from that lane is folded unless the audit
landed and is quoted. Live checks bounded forms only: `lexists`/`listdir`
names + named stat sizes + `statvfs` DF, no img hash/content read, no
scan >10 MB this lane. FD12BUILD landed mid-lane relative to RELEASE11's
inventory (§2 note): RELEASE11's L5 token is its as-found snapshot token,
superseded here only on the landed FD12BUILD audit tokens quoted in §1/§2.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH12-AUDIT.md` | PRESENT — `READINESS-CHAIN: BLOCKED-L5`, D12-01 L4-CLOSED-R09REV-PASS, D12-02 B1-SPLITS-COMPLETE, D12-03 FD12-CANONICAL-PENDING-IN-FLIGHT, D12-04 ORDER-FIX-D1-D4-FOLDIN-SPEC; boot-cause NONE on every D12 row; DEAD 27 LIVE 2, 4 residuals, 14-leaf tree |
| `FD12BUILD-AUDIT.md` (sibling, root) | PRESENT at snapshot (landed after RELEASE11 inventory 2026-12-12T01:39:59+02:00, `tmp/phase-fd12build` now absent) — BUILD PASS rc0 MODE-A full canonical stack: FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods (desc 89), Heap parsed exact-name 1 / raw 2 / Upper 0, WLAN 1, 207 memmap-fwregions APPLY applied (R09-applied), packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, STOP-v2 scan S1/S2/S3 all absent; oversize +30720 B vs 1533952; not flash evidence, no device evidence |
| `RELEASE11-AUDIT.md` (sibling, root) | PRESENT — chain `READINESS-CHAIN: BLOCKED-L5` at its 2026-12-12T01:39:59+02:00 inventory, `PASS: 0 BLOCKED: 7`, G1–G7 UNCHANGED since RELEASE10; its L5 token as found there was `CHAIN-L5-FD12=PRESENT-UNVERIFIED` (img PRESENT stat 1564672 B, `FD12BUILD-AUDIT.md` ABSENT at its inventory/end — img-alone ≠ PASS there, correctly) |
| `ASSETS7-AUDIT.md` (sibling, root) | PRESENT — start DF_FREE 7927463936, end DF_FREE 7958781952, gate 7441920000; `Mu-a71-boot12-fd12.img` ABSENT at its start+end snapshots (`boot12-fd12-absent`), landed-by-rerun tolerated in its harness (live set == snapshot-14 or snapshot-14+boot12-fd12; harness log `BOOT12FD12_LIVE_PRESENT True`, 15 imgs); fd12build scratch 934130335B (`tmp/phase-fd12build` one-du snapshot token) |
| `GUIDE36-AUDIT.md` (sibling, root) | PRESENT — GUIDE35 r09rev fold-in APPLIED to living docs (`OUTCOME-AUDIT.md`, `BISECT-PROTOCOL.md`, `TEST-GUIDE.md`, `PHOTO-INTAKE.md`): O1 O2 O4 O5 O6 O7 B1 T1 P1 applied, O3 NO CHANGE per spec, DRIFT-SKIP: none; sequence `R08→R11→R09` preserved; this executes the fold-in v12 §1/D12-04 left as spec-only |
| `R09FD4-AUDIT.md` (sibling, root) | PRESENT — PASS tokens carried from v12: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods (desc 87), packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` |
| `out/Mu-a71-boot12-fd12.img`, `out/Mu-a71-boot-r08rev.img`, `out/Mu-a71-boot-r09rev.img`, `out/Mu-a71-boot-r11rev.img` | PRESENT by name + stat size 1564672 B each in `out/` listdir this lane (names/sizes only, no own hash); fd12 identity per `FD12BUILD-AUDIT.md` §Pack quoted above, r09rev identity per `R09FD4-AUDIT.md` quoted above |
| `PIT-AUDIT.md` (sibling, root) | PRESENT — BOOT capacity NEGATIVE-absent (no PIT dump on host): boot9/boot10 token 1533952 B / 2996 blocks, requirement BOOT blocks ×512 ≥ 1533952, margin formula `margin = BOOT_bytes − 1533952`, BOOT block count UNKNOWN (§5 PIT gate) |

## 1. Delta table vs v12

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v12; v13 delta rows are status rows and add no
v12 registry row, so carried counts above do not change. Every row
states boot-cause effect explicitly: NONE on every row (build-state/spec/
doc/disk facts, not hang-cause evidence); residuals/tree NO-CHANGE on
every row; build effect per row below (§2, §5).

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D13-01 | FD12 canonical build | FD12-CANONICAL-PENDING-IN-FLIGHT at v12 (audit ABSENT, no fd12 img in `out/` listdir) / RELEASE11 L5 PRESENT-UNVERIFIED at its inventory | FD12BUILD-PASS-L5-CLOSED | `FD12BUILD-AUDIT.md` PRESENT PASS rc0 MODE-A full canonical stack ZERO omissions: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B; descriptor count 89 both methods; Heap parsed exact-name 1 (`DXE Heap 0x9A917000+0x012E9000`) / raw 2 / `DXE Heap Upper` 0 absent, WLAN 1; 207 memmap-fwregions APPLY (R09-applied) + 208/209 + heap-fix/heap2 literals applied; packed img sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B; STOP-v2 S1/S2/S3 all absent in build log (STOP-v2 absent); r09rev img sha token `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried for L4; ASSETS7 landed-by-rerun note (boot12-fd12 tolerated live, scratch 934130335B then) is the pre-audit landing record, superseded by this audit; boot-cause NONE; build effect: L5 PASS on FD sha + desc89 audit tokens only (img-alone ≠ PASS), chain advances BLOCKED-L5 → PASS-L5 — build PASS only, NOT a fix, no device evidence, promotes no residual |
| D13-02 | GUIDE35 fold-in execution | ORDER-FIX-D1-D4-FOLDIN-SPEC at v12 (GUIDE35 spec-only, living docs still pending-build wording) | GUIDE36-FOLDIN-APPLIED | `GUIDE36-AUDIT.md` PRESENT: O1 O2 O4 O5 O6 O7 B1 T1 P1 APPLIED to `OUTCOME-AUDIT.md` / `BISECT-PROTOCOL.md` / `TEST-GUIDE.md` / `PHOTO-INTAKE.md` per GUIDE35 spec (r09rev present 1564672 B sha `10cd638f…99dd0d`, FD `36a8fc07…333fa`, 87 desc, sequence `R08→R11→R09` preserved), O3 NO CHANGE per spec, DRIFT-SKIP: none, pre/post verbatim checks rc0; GUIDE34 D1–D4 order fix stays underneath; boot-cause NONE; build effect: none (doc layer only) — photo decision words in living docs now executed (P1 `PHOTO-INTAKE.md:48` present), not spec-only; no hang-cause claim |
| D13-03 | Disk gate token | — arrived since v12 (no disk row at v12; ASSETS7/RELEASE11/FD12BUILD-B1 snapshots since) | DISK-GATE-PASS-SOURCED | `ASSETS7-AUDIT.md` DF_FREE 7927463936 start (end 7958781952) vs ASSETS6 9010442240, build gate 7441920000, margin +485543936 PASS; FD12BUILD B1 live `8616783872` B ≥ 7441920000 PASS at build gate; RELEASE11 inventory DF_FREE 7946612736 margin +504692736 snapshot-only; this lane live DF printed snapshot-only in harness (volatile, re-measure before any build); boot-cause NONE; build effect: disk-gate token only — no build/flash eligibility claimed from DF alone, no residual change |

Notes: D13-01 formalizes the FD12BUILD landing RELEASE11 caught only as
PRESENT-UNVERIFIED img (its inventory predates the audit landing; its
img-alone ≠ PASS rule was correct at its snapshot and still binds any
future img-only claim). D13-02 executes GUIDE35's spec — v12 quoted it
as not-yet-executed, GUIDE36's verbatim pre/post checks close that gap,
so living docs and this registry may now quote present wording as
applied. None of these rows is device evidence, so no residual promotes
or demotes and no tree leaf changes.

## 2. Readiness chain (exact-name dir → GenFw binary → feed GenFds → R09 retry → FD12)

Link-by-link PRESENT/PASS/ABSENT tokens, sourced. Chain was BLOCKED-L5
at v12 (`READINESS-CHAIN: BLOCKED-L5`) and at RELEASE11's inventory; it
is now PASS-L5 as found this lane: L1 name closed by symlink (v10 D10-01),
L2 binary produced (v10 D10-04, 335784), L3 content reachable at the
expected path through that symlink, L4 PASS/CLOSED on R09FD4 tokens
(D12-01), L5 PASS/CLOSED on FD12BUILD tokens (D13-01). PASS rule for L5
(binding, unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md`
sha+desc tokens quoted from a landed audit (FD sha256 + descriptor
count, FD12SPEC4 B7 form 3145728 B / desc 89) — those tokens now exist
and are quoted in D13-01/§0, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state, ASSETS7
landed-by-rerun tolerance) never suffices. PASS-L5 here is the
build-readiness chain only: flash remains PIT-gated + photo-gated (§5),
no device evidence. Live checks bounded forms only (names/stat sizes).

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); v12/RELEASE11 L1 tokens agree (PRESENT-SYMLINK); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path; producing the binary clears only the script gate / bare-name lookup, not by itself the SCMDIAG class-(a) GenFds-python failure |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B (`Trying to apply common rule` line 620, `Packing binaries from inf file` line 519) and `Section.py` PRESENT 6664 B (`is not same with file type` line 134), presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log + R09FD4 MODE-A build log supply actual-build closure for their variants |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc87 tokens |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11/ASSETS7 img-alone state was PRESENT-UNVERIFIED, never PASS; next step is §5 device flash gate words, not a build link |

Chain state: was `READINESS-CHAIN: BLOCKED-L5` (v12, RELEASE11 at its
inventory), now `READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced
PRESENT/PASS above, L5 FD12 canonical PASS on landed audit tokens.
This lane ran no build and no make; R09FD4 and FD12BUILD builds are
sibling lanes, quoted/observed state-only here.

## 3. Live residuals v13 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V13: 4 — order CONFIRMED same as v12 §3:
unmodelled photo text > EL3 freeze > corruption > joint memmap. All v13
delta rows are build-state/doc/disk facts with boot-cause effect NONE;
none supplies device evidence, so no residual promotes or demotes.
FD12BUILD BUILD PASS stocks the canonical FD12 asset and GUIDE36
applies doc wording only — neither is a live discriminator for any
residual.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v13 row supplies photo text; EXC2 discriminator still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v13 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: build-state/doc/disk facts (D13-01..D13-03) prove source/feed/build/doc facts only; flashed-vs-packed device readback remains unproven, and a landed FD12BUILD BUILD PASS is a build-asset fact, NOT a boot-cause / corruption promotion.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v13 row adds margin evidence; FD12 PASS (§5) stocks the canonical asset (207 APPLY, desc 89) but adds no photo/margin discriminator, no rank change without photo.

## 4. Decision tree v13 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v12 §4 / HANGSYNTH11 §4
(DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below
verbatim from `acpi/HANGSYNTH12-AUDIT.md` §4:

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
14 leaves unchanged). FD12 PASS (§5) stocks the canonical asset;
DT-10 leaf text names spec tokens, not img filenames, so no leaf
rewording results. GUIDE36 applied wording keeps the SPLITSPEC
diagnostic quote inside DT-10 context distinct from flash sequence
`R08→R11→R09`; no leaf text changes for that.

## 5. Post-FD12 branches (words only) + B1 readiness

Branch words (this lane edits no living doc, flashes nothing):

- **PASS branch (taken for build, FD12BUILD PASS rc0):** device flash
  gate next, per `BISECT-PROTOCOL.md` gate form (`Gate for any \`--BOOT\`
  flash: image size must be ≤ BOOT size else STOP — do not flash`).
  PIT size gate binding: fd12 img 1564672 B > 1533952 B boot10 size
  token by +30720 B → OVERSIZE FLAG, fit NOT claimed (`margin = BOOT_bytes
  − 1533952`, BOOT block count UNKNOWN, `PIT-AUDIT.md` NEGATIVE-absent).
  `PHOTO-INTAKE.md` intake fields: record BOOT size from pit-parse (or
  `BOOT-SIZE-NOT-FOUND`), check img size ≤ BOOT size before flash — if
  no / not-checked, STOP, do not flash. No BOOT-size token is invented
  or borrowed from fixture math. Flash additionally needs explicit
  go-ahead (FD12BUILD §State); PASS-L5 is build readiness only,
  **asset only, not a fix**, no device evidence.
- **FAIL branch (not taken this lane):** FAIL → STOP token class. Any
  STOP-v2 match = STOP NEGATIVE — S1 `File Type 'PE32' of File ScmDxe.efi in Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same with file type 'DXE_DEPEX' from Rule in FDF`, S2 `Trying to apply common rule RULE.COMMON.DXE_DRIVER.BINARY for INF Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf`, S3 `Packing binaries from inf file : Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf`; likewise BUILD_RC ≠ 0 / VERIFY_PASS=False / pack rc ≠ 0 = STOP, no pack/flash claim. Actual FD12BUILD outcome is PASS with S1/S2/S3 all absent, so this branch is words-only contingency.

| Asset | Readiness |
|---|---|
| `out/Mu-a71-boot-r08rev.img` | PRESENT by name + stat 1564672 B this lane |
| `out/Mu-a71-boot-r11rev.img` | PRESENT by name + stat 1564672 B this lane |
| `out/Mu-a71-boot-r09rev.img` | PRESENT by name + stat 1564672 B this lane — PASS per `R09FD4-AUDIT.md` (sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` quoted, listdir/stat only here) |
| `out/Mu-a71-boot12-fd12.img` | PRESENT by name + stat 1564672 B this lane — PASS per `FD12BUILD-AUDIT.md` (sha `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` quoted, listdir/stat only here); flash gated on PIT size gate + PHOTO-INTAKE above, oversize flagged |

Photo decision update (words only): r09rev present wording is now
applied in living docs by GUIDE36 (P1 `PHOTO-INTAKE.md:48`), superseding
v12's spec-only status. FD12 present wording (D13-01 tokens) is not yet
in living docs at this snapshot — a future fold-in lane owns that, same
form as GUIDE35/GUIDE36; do not quote FD12 build PASS as already
folded-in. B1 splits r08/r09/r11 remain stocked sequence-gated assets
(sequence `R08→R11→R09`); FD12 canonical is a separate stocked asset,
flashed only through the §5 gate.

## 6. Harness / seed / logs

- `scripts/test-hangsynth13.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token + sequential D13 numbering, old/new verdict
  pairs per row, per-row boot-cause NONE + build effect tokens (r09rev
  img sha `10cd638f…` token `10cd638f`, r09rev FD sha `36a8fc07…`, desc 87,
  FD12 FD sha `853c87ce…` full, fd12 img sha `5b82dc20…` full, desc 89,
  Heap/Upper/WLAN, 207 APPLY R09-applied, STOP-v2 absent, chain token
  `READINESS-CHAIN: PASS-L5` as found + was-token BLOCKED-L5, L1..L5 link
  tokens with L5 `L5 FD12 PASS` and the rule PASS-only-with-FD12BUILD-
  sha+desc enforced in code: an `L5 FD12 PASS` claim in this audit fails
  unless a landed `FD12BUILD-AUDIT.md` carries a 64-hex sha + descriptor
  token and the FD sha is quoted here; img-alone ≠ PASS checked by the
  RELEASE11 PRESENT-UNVERIFIED token; GUIDE36 O1/O2/O4/O5/O6/O7/B1/T1/P1
  + DRIFT-SKIP tokens, disk tokens DF_FREE 7927463936 / gate 7441920000 /
  margin 485543936 / B1 8616783872, PIT gate tokens 1564672 / 1533952 /
  +30720 / BOOT unknown, post-FD12 branch words PASS-flash-gate vs
  FAIL-STOP token class, GENFW 335784, board/symlink/HEAD tokens),
  residual count + rank order (confirm/no-reorder vs v12), tree-leaf
  count statement (`TREE-LEAVES: 14` + DT-01..DT-14 == 14, DT lines
  verbatim vs `acpi/HANGSYNTH12-AUDIT.md` §4), live bounded checks
  (feeds symlink lexists/islink/readlink, board sha/size, GenFw stat
  335784 via expected path, GenFds sizes 56034/6664, r08rev/r09rev/
  r11rev/boot12-fd12 names+sizes in `out/`; FD12BUILD audit/scratch +
  live DF printed snapshot-only, not asserted beyond named stats). No
  builds, no img hashing, no scans >10 MB, no walks beyond named
  paths/listdir.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth13/`, flips
  token `10cd638f` → `10cd638e` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth13/` removed, verified absent; harness
  re-run PASS post-cleanup. Logs: `logs/phase-hangsynth13-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth13.py`,
`logs/phase-hangsynth13-*.log`. No git ops, no builds, no QEMU.
