# HANGSYNTH9-AUDIT — hang ruled-out registry v9 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No websearch, no new source/binary traces, no device
ops, no Mu edits, no builds, no git. Scratch only
`tmp/phase-hangsynth9/` (deleted at end). Logs
`logs/phase-hangsynth9-*.log`.
Base: `acpi/HANGSYNTH8-AUDIT.md` (D8-01..04, MODE-A content-yes/name-no,
FEEDHASH-ABSENT snapshot, 29 rows DEAD 27 LIVE 2, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
r09rev pending). This file is a delta vs v8, not a full registry
reprint: no v8 verdict flips; counts carried unchanged. v9 delta facts
are feed-name resolution chain facts: boot-cause effect NONE on every
row; build-readiness effect stated per row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 4
LIVE-RESIDUALS-V9: 4
TREE-LEAVES: 14
READINESS-CHAIN: BLOCKED-L1

## 0. Snapshot inventory (snapshot-or-absent, snapshot time stated)

Snapshot checked 2026-12-12T01:25:22+02:00 this lane. Sibling audits
live at project root (not `acpi/`), except HANGSYNTH8 itself. A file
ABSENT at snapshot is state-only below: no verdict from that lane is
folded. Absence is file-side only at snapshot time and changes no
verdict below.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH8-AUDIT.md` | PRESENT — D8-01..04, MODE-A content-yes/name-no, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, r09rev pending |
| `FEEDHASH-AUDIT.md` (sibling, root) | PRESENT — `FEEDHASH_VERDICT=HASH-EXPLAINED`; sha1 inputs for both names reproduced (D9-01); GenFw binary ABSENT in found dir |
| `FEEDRESTORE5-AUDIT.md` (sibling, root) | PRESENT — `schema_version = 2` one-line edit done; ONE fetch rc1 `STOP-NEGATIVE-FETCH-RC1`; exact-name dir still ABSENT (D9-02) |
| `FEEDDECIDE-AUDIT.md` (sibling, root) | PRESENT — `SPEC-ONLY-NO-ACTION-TAKEN`; OPTION A / OPTION B / OPTION C spec'd, none picked; census 90 matching lines in 46 files |
| `GENFW2-AUDIT.md` (sibling, root) | PRESENT — `GENFW2_VERDICT=GENFW-PRODUCIBLE-SPEC-RECORDED`; feed `bin/GenFw` ABSENT, production spec recorded not run (D9-04; snapshot link: GENFW2-AUDIT.md §0/§3) |
| `FEEDRESTORE6-AUDIT.md` (sibling) | **ABSENT at snapshot 2026-12-12T01:25:22+02:00** — companion-fields refetch in flight/heavy (brief-supplied state only); NO outcome or verdict folded (D9-03) |
| `out/Mu-a71-boot-r09rev.img` | **ABSENT at snapshot 2026-12-12T01:25:22+02:00** (checked this lane) — r09rev ABSENT-build (§5) |
| `out/Mu-a71-boot-r08rev.img`, `out/Mu-a71-boot-r11rev.img` | PRESENT host-side (`out/` listing checked this lane, 1564672B each); identity per v8 §5 |

## 1. Delta table vs v8

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v8; v9 delta rows are status rows and add no v8
registry row, so carried counts above do not change. Every row states
boot-cause effect explicitly: NONE expected on every row (feed/build
facts, not hang-cause evidence); residuals/tree NO-CHANGE on every row;
build-readiness effect per row below (§2, §5).

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D9-01 | Hash explained both names | — | HASH-EXPLAINED | FEEDHASH §4 both sha1 inputs reproduced — `sha1("https://github.com/microsoft/mu_basecore.git\ncfb93724a06ff86ff5ba971413368a7809ee42a5")[:8]=8f10084c`, `sha1("https://github.com/microsoft/mu_basecore.git\nrelease/202608")[:8]=89034cbb`; same fetched commit `cfb93724a06ff86ff5ba971413368a7809ee42a5`, schema2=commit operand vs schema1=ref operand, old-tool not needed; boot-cause NONE expected; build-readiness: name mismatch is key-only and explained, but exact-name dir `mu_basecore-8f10084c` still ABSENT (§2 L1) |
| D9-02 | Schema2 first-attempt error | — | STOP-NEGATIVE-FETCH-RC1 | FEEDRESTORE5: `schema_version = 2` one-line board edit done (documented top-level form), then ONE fetch rc1 STOP; verbatim error `schema_version = 2 requires [board] soc_source and os_profile`; boot-cause NONE expected; build-readiness: first schema2 refetch attempt failed, exact-name dir still ABSENT after attempt (§2 L1) |
| D9-03 | Companion-fields requirement | — | COMPANION-FIELDS-REQUIRED-PENDING | schema2 load requires [board] `soc_source` and `os_profile` verbatim (FEEDRESTORE5, profiles.py:45); the fuller migration beyond the approved single line was NOT done in FEEDRESTORE5; FEEDRESTORE6 ABSENT at snapshot 2026-12-12T01:25:22+02:00, companion-fields refetch in flight/heavy — state only, no outcome folded; boot-cause NONE expected; build-readiness: companion-complete schema2 refetch is the missing L1 prerequisite (§2 L1) |
| D9-04 | GenFw-binary gap | — | GENFW-PRODUCIBLE-SPEC-RECORDED | GENFW2 snapshot PRESENT (§0): `BaseTools/Source/C/bin/GenFw` ABSENT in found dir (no `bin/` dir), wrapper PRESENT 43B only, GenFw C source + both Makefiles PRESENT, documented make chain produces exactly `Source/C/bin/GenFw` — spec recorded, NOT produced/run; boot-cause NONE expected; build-readiness: L2 still ABSENT, and producing the binary clears only the script gate, not the SCMDIAG class-(a) GenFds-python failure (GENFW2 §4) (§2 L2) |

Notes: D9-01 supersedes the v8 `UNSPECIFIED-PENDING` FEEDHASH snapshot:
the hash question is closed (both names reproduced from current-code
sha1 inputs over the same commit `cfb93724a06ff86ff5ba971413368a7809ee42a5`),
and FEEDDECIDE now specs OPTION A repoint / OPTION B symlink /
OPTION C real-dir fetch (census 90 matching lines in 46 files, 0 in
`*.sh`) while picking none — no option is adopted by this lane.
D9-02 is the first schema2 fetch attempt as event (edit done, fetch
rc1); D9-03 is its missing prerequisite as requirement (companion
fields), with the refetch lane snapshot-ABSENT. D9-04 is independent
of the name question: even a correct-name tree lacks the binary until
a build lane produces it. MODE-A content-yes/name-no from v8 is carried
unchanged in effect: found content at the correct commit, exact name
absent. None of these rows is device evidence, so no residual promotes
or demotes and no tree leaf changes.

## 2. Readiness chain (exact-name dir → GenFw binary → feed GenFds → R09 retry → FD12)

Link-by-link PRESENT/ABSENT tokens, sourced. The chain is blocked at
L1, and independently blocked at L2: no A/B/C name option alone makes
MODE-A eligible while `BaseTools/Source/C/bin/GenFw` is absent
(FEEDHASH §5; FEEDDECIDE §1 barrier, carried).

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir ABSENT | `mu_basecore-8f10084c` ABSENT after the FEEDRESTORE5 schema2 fetch rc1 (FEEDRESTORE5 verbatim-out/feeds check); GENFW2 §0 live snapshot unchanged (expected dir ABSENT, found `mu_basecore-89034cbb` PRESENT at `cfb93724a06ff86ff5ba971413368a7809ee42a5`); this lane `out/feeds` listing agrees — content yes, name no (MODE-A carried from v8) |
| L2 GenFw binary | L2 GenFw binary ABSENT | `BaseTools/Source/C/bin/GenFw` ABSENT at the expected dir because the dir itself is ABSENT, and ABSENT in the found dir (no `bin/` dir; FEEDRESTORE5 GenFw state, GENFW2 §0); `BaseTools/BinWrappers/PosixLike/GenFw` wrapper PRESENT 43B only and dead-ends to the same absent binary (GENFW2 §2); production spec recorded (GENFW2 §3), not produced |
| L3 feed GenFds | L3 feed GenFds PRESENT-found-only | In FOUND `mu_basecore-89034cbb` only: `FfsInfStatement.py` PRESENT (56034B, `Trying to apply common rule` line 620, `Packing binaries from inf file` line 519) and `Section.py` PRESENT (6664B, `is not same with file type` line 134) (FEEDRESTORE5 Gate 3A; GENFW2 §4); at exact-name `8f10084c` both files ABSENT because the dir is ABSENT — Gate 3A-GenFds NOT satisfied at expected path, no Gate 3A pass claimed |
| L4 R09 retry | L4 R09 retry ABSENT-build | `out/Mu-a71-boot-r09rev.img` ABSENT-build at snapshot 2026-12-12T01:25:22+02:00 (this lane); no R09 retry outcome claimed; feed-name decision precedes R09 retry (v8 §5 carried) |
| L5 FD12 | L5 FD12 ABSENT-pass | FD12SPEC3 STOP v2 + Gate 3A tokens carried from v8 §2; no FD12 pass claimed; MODE-A eligibility fails at L1 and independently at L2 |

Chain state: L1 ABSENT blocks every later link at the exact-name path;
L2 ABSENT would block Gate 3A even if L1 were resolved by name alone.
L3 content exists only under the found name. L4/L5 have not run.

## 3. Live residuals v9 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V9: 4 — order CONFIRMED same as v8 §3: unmodelled photo
text > EL3 freeze > corruption > joint memmap. All v9 delta rows are
feed/build facts with boot-cause effect NONE expected; none supplies
device evidence, so no residual promotes or demotes.

1. **(i) Unmodelled photo text — RANK 1.** Unchanged: no v9 row supplies photo text; EXC2 discriminator still needs a verbatim photo host audits cannot supply.
2. **(ii) EL3 CNTVCR freeze — RANK 2.** Unchanged: no v9 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **(iii) Live corruption — RANK 3.** Unchanged: feed facts (D9-01..D9-04) prove source/feed/build facts only; flashed-vs-packed device readback remains unproven, and hash-explained/name facts are build-assets risk, NOT a boot-cause / corruption promotion.
4. **(iv) Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v9 row adds margin evidence; r09rev absence (§5) is a build-readiness gap already covered by the memmaprev B-branch, no rank change without photo.

## 4. Decision tree v9 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v8 §4 / HANGSYNTH7 §4
(DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below
verbatim from `acpi/HANGSYNTH8-AUDIT.md` §4:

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
14 leaves unchanged). r09rev ABSENT-build (§5) leaves the DT-10
sequence partially stocked; DT-10 leaf text names spec tokens, not img
filenames, so no leaf rewording results.

## 5. B-branch readiness (B1)

| Asset | Readiness |
|---|---|
| `out/Mu-a71-boot-r08rev.img` | PRESENT host-side this lane (1564672B) |
| `out/Mu-a71-boot-r11rev.img` | PRESENT host-side this lane (1564672B) |
| `out/Mu-a71-boot-r09rev.img` | ABSENT-build at snapshot 2026-12-12T01:25:22+02:00 — r09rev still ABSENT-build |

B1 unblock (words only, chain links in order): exact-name dir resolved
(companion-complete schema2 refetch landing the real
`mu_basecore-8f10084c`, or a coordinator OPTION A/B pick) → GenFw
binary produced at the exact-name feed → feed GenFds verified at the
exact-name path → R09 retry → FD12. B1 completes only after feed restore + R09 retry PASS
(words from OUTCOME R26/SPLITSPEC, carried
from v8). Until then B1 is partially stocked: r08rev/r11rev present,
r09rev ABSENT-build.

## 6. Harness / seed / logs

- `scripts/test-hangsynth9.py` (stdlib only): delta-row count vs
  `DELTA-ROWS` token + sequential D9 numbering, old/new verdict pairs per
  row, chain tokens (`soc_source`, `os_profile`,
  `cfb93724a06ff86ff5ba971413368a7809ee42a5` full-commit token,
  HASH-EXPLAINED both sha1 inputs, schema2 fetch rc1 verbatim error,
  FEEDRESTORE6 ABSENT-snapshot state, GENFW2 producible spec,
  FEEDDECIDE OPTION A/B/C + census 90/46, L1..L5 PRESENT/ABSENT link
  tokens, per-row boot-cause NONE expected + build-readiness effects),
  residual count + rank order, tree-leaf count statement
  (`TREE-LEAVES: 14` + DT-01..DT-14 rows == 14, DT lines verbatim vs
  `acpi/HANGSYNTH8-AUDIT.md` §4).
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth9/`, flips
  first verdict token `| HASH-EXPLAINED |` → `| HASH-UNEXPLAINED |`,
  seeded verify must FAIL rc1 (verdict-pair mismatch); production
  audit untouched.
- Cleanup: `tmp/phase-hangsynth9/` removed, verified absent; harness
  re-run PASS post-cleanup. Logs: `logs/phase-hangsynth9-*.log`.
