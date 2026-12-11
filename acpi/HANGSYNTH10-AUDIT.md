# HANGSYNTH10-AUDIT — hang ruled-out registry v10 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No websearch, no new source/binary traces, no device
ops, no Mu edits, no builds, no git. Scratch only
`tmp/phase-hangsynth10/` (deleted at end). Logs
`logs/phase-hangsynth10-*.log`.
Base: `acpi/HANGSYNTH9-AUDIT.md` (chain BLOCKED-L1, D9-01..D9-04,
29 rows DEAD 27 LIVE 2, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
r09rev ABSENT-build). This file is a delta vs v9, not a full registry
reprint: no v9 verdict flips on boot-cause; counts carried unchanged.
v10 delta facts are feed-name/board/disk/GenFw-build facts: boot-cause
effect NONE on every row; build effect stated per row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 4
LIVE-RESIDUALS-V10: 4
TREE-LEAVES: 14
READINESS-CHAIN: BLOCKED-L4

## 0. Snapshot inventory (snapshot-or-absent, snapshot time stated)

Snapshot checked 2026-12-12T01:30:09+02:00 this lane
(`logs/phase-hangsynth10-snapshot.log`). Sibling audits live at project
root (not `acpi/`), except HANGSYNTH9 itself. A file ABSENT at snapshot
is state-only below: no verdict from that lane is folded. Absence is
file-side only at snapshot time and changes no verdict below. Live
checks are bounded forms only: `lexists`/`readlink`/bin `listdir` names
only, bounded board/HEAD reads. Timing note: this lane first caught the
GENFW3 make mid-flight (`bin/` present-empty, RELEASE7 snapshot
2026-12-12T01:28:48+02:00 BLOCKED-L2); GENFW3 + RELEASE7 both landed
before the snapshot above, and every GenFw/RELEASE7 token below is as
of that later snapshot unless a sibling snapshot time is quoted.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH9-AUDIT.md` | PRESENT — `READINESS-CHAIN: BLOCKED-L1`, D9-01 HASH-EXPLAINED, D9-02 STOP-NEGATIVE-FETCH-RC1, D9-03 COMPANION-FIELDS-REQUIRED-PENDING, D9-04 GENFW-PRODUCIBLE-SPEC-RECORDED; boot-cause NONE on every D9 row; DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, r09rev ABSENT-build |
| `FEEDRESTORE7-AUDIT.md` (sibling, root) | PRESENT — `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; symlink YES (readlink target token `mu_basecore-89034cbb`), board `e2485a67` reverted, HEAD `cfb93724a06ff86ff5ba971413368a7809ee42a5` via symlink, GenFw absent then (no `bin/` dir then) |
| `TMPRM4-AUDIT.md` (sibling, root) | PRESENT — R1-R8 feed-cache deletions done, 347161698 B total; DF before 8671936512, after 9040936960, delta 369000448; feeds after only `mu_basecore-89034cbb` + `mu_basecore-8f10084c`; mu+symlink+board `e2485a67` kept (D10-03) |
| `DISKGUARD2-AUDIT.md` | PRESENT — R1-R8 reclaim sizes verbatim (corecrypto 237191824 largest), reclaimable total 347161698 B, `mu_basecore-89034cbb` 336274761 B BUILD-NEEDED excluded; DF volatile, gate margin snapshot-only |
| `GENFW3-AUDIT.md` (sibling) | PRESENT at snapshot (landed mid-lane, after the bin-empty first catch) — `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; one documented make in `BaseTools/Source/C`, `bin/GenFw` exists+exec via target AND expected symlink path, size 335784, magic `7f454c46`; live this lane agrees on names-only form: bin listdir 13 names incl. `GenFw`, `bin/GenFw` lexists True (D10-04, §2 L2) |
| `RELEASE7-AUDIT.md` (sibling) | PRESENT at snapshot (its own inventory snapshot 2026-12-12T01:28:48+02:00) — all G1-G7 UNCHANGED since RELEASE6, `READINESS-CHAIN: BLOCKED-L2` at ITS snapshot (GENFW3 make in flight, `bin/` present-empty, `bin/GenFw` ABSENT then); superseded on L2 only by GENFW3 completion before this lane's snapshot (§2 chain note) |
| `out/Mu-a71-boot-r09rev.img` | **ABSENT at snapshot 2026-12-12T01:30:09+02:00** (checked this lane, lexists False) — r09rev ABSENT-build (§5) |
| `out/Mu-a71-boot-r08rev.img`, `out/Mu-a71-boot-r11rev.img` | PRESENT host-side (`out/` check this lane, 1564672 B each); identity per v9 §5 |

## 1. Delta table vs v9

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v9; v10 delta rows are status rows and add no v9
registry row, so carried counts above do not change. Every row states
boot-cause effect explicitly: NONE expected on every row (feed/build/disk
facts, not hang-cause evidence); residuals/tree NO-CHANGE on every row;
build effect per row below (§2, §5).

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D10-01 | Symlink closes L1-name | L1 exact-name dir ABSENT | PRESENT-SYMLINK-L1-CLOSED | FEEDRESTORE7: `SYMLINK_CREATED=1`, expected path `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` -> relative `mu_basecore-89034cbb` (readlink target token `mu_basecore-89034cbb`), lexists=True exists=True is_dir=True; HEAD via symlink == `cfb93724a06ff86ff5ba971413368a7809ee42a5`, same commit as found dir (content commit-equal, name closed by symlink not real-dir fetch, `FETCH_ATTEMPT=0`); live this lane agrees (lexists/islink/readlink, §2 L1); boot-cause NONE expected; build effect: exact-name path now resolves at the expected path, MODE-A name prerequisite satisfied by symlink-name, content unchanged |
| D10-02 | Board revert | COMPANION-FIELDS-REQUIRED-PENDING | BOARD-REVERTED-SCHEMA1 | FEEDRESTORE7 revert of FEEDRESTORE5 edit: board sha256 `c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c` size 991 -> `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, board token `e2485a67`, `schema_version = 2` removed count 1->0, no other board change; live this lane: size 972, prefix `e2485a67`, `schema_version` count 0; D9-03 companion-fields requirement bypassed by revert to schema1, not satisfied by a companion-complete schema2 fetch (`FETCH_ATTEMPT=0`); boot-cause NONE expected; build effect: board back at pre-FEEDRESTORE5 schema1 token, so the schema2 load error no longer gates the feed path |
| D10-03 | Cache reclaim disk effect | R1-R8 PRESENT 347161698B | CACHE-RECLAIMED-R1-R8 | DISKGUARD2 R1-R8 sizes verbatim total 347161698 B (`mu_basecore-89034cbb` 336274761 B BUILD-NEEDED excluded, NEVER); TMPRM4: `shutil.rmtree` each guarded target, deleted 8 dirs 347161698 B, `lexists_after=False` all 8, feeds after `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` only; DF before free 8671936512, after 9040936960, DF delta 369000448 vs 347161698 deleted (fs block rounding / concurrent other-lane fs activity, TMPRM4 wording); keep-verify mu dir + symlink (readlink `mu_basecore-89034cbb`) + board `e2485a67` unchanged before/after; live feeds listdir this lane agrees (2 names only); boot-cause NONE expected; build effect: disk headroom only — EDK2 mu tree and symlink kept, deleted FETCH-CACHE? dirs regenerate only on a networked refetch (DISKGUARD2 §5 caveat), no EDK2 feed content lost |
| D10-04 | GenFw build (make run) | GENFW-PRODUCIBLE-SPEC-RECORDED | GENFW-COMPILED-MAKE-RC0 | GENFW3 PRESENT at snapshot: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`, ONE documented make (`MAKEFLAGS=-j2 nice -n 10 make`) in `BaseTools/Source/C` of found feed (symlink target), tail `Finished building BaseTools C Tools with HOST_ARCH=X64`; verify: `bin/GenFw` exists=True size 335784 exec=True mode `0o100755` magic `7f454c46` ELF via target AND via expected symlink path, bin names 13 incl. `GenFw`, sentinel in-tree untouched; live this lane (names-only form): bin listdir same 13 names, `GenFw` lexists True via expected path, wrapper PRESENT 43 B; intermediate snapshot this lane + RELEASE7 caught `bin/` present-empty/`GenFw` ABSENT before link — superseded by GENFW3 completion, not a contradiction; boot-cause NONE expected; build effect: script gate / bare-name GenFw lookup cleared at the feed (GENFW3 STATE), L2 flips ABSENT->PRESENT, but GenFw ready ≠ build approved and does NOT by itself close SCMDIAG class-(a) GenFds-python failure |

Notes: D10-01 closes only the L1 name link: the expected path resolves
through a relative symlink into the found tree at the same commit
`cfb93724a06ff86ff5ba971413368a7809ee42a5` (FEEDHASH both-names/one-commit
carried from v9 D9-01); no real `mu_basecore-8f10084c` dir was fetched.
D10-02 is a revert, not the D9-03 companion-complete migration: the
board is schema1 again at `e2485a67`, so the verbatim schema2 error
`schema_version = 2 requires [board] soc_source and os_profile`
no longer applies to it. D10-03
reclaims only the DISKGUARD2 FETCH-CACHE? set; the BUILD-NEEDED mu tree
336274761 B was excluded NEVER and kept, with the symlink on top of it.
D10-04 is the GENFW2 §3 spec executed by the GENFW3 lane (not this
lane): the produced binary sits in the found tree and is reachable at
the exact-name path through the D10-01 symlink; RELEASE7's BLOCKED-L2
token is as of its earlier bin-empty snapshot and is superseded on L2
by D10-04. None of these rows is device evidence, so no residual
promotes or demotes and no tree leaf changes.

## 2. Readiness chain (exact-name dir → GenFw binary → feed GenFds → R09 retry → FD12)

Link-by-link PRESENT/ABSENT tokens, sourced. The chain was BLOCKED-L1
at v9 and BLOCKED-L2 at RELEASE7's snapshot; L1 name is closed by
symlink (D10-01) and L2 binary is now produced (D10-04), so the chain
is blocked at L4 (R09 retry not run). MODE-A eligibility still needs a
fresh FD12SPEC2 Gate 3A re-run at any retry lane (§5) — this synthesis
claims no Gate 3A pass beyond the sourced GENFW3 verify + live
names-only checks below. Live checks are bounded forms only:
lexists/readlink/bin listdir names only for the live recheck.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, readlink target token `mu_basecore-89034cbb`, lexists=True is_dir=True, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5` (content commit-equal); live this lane: feeds listdir 2 names, `mu_basecore-8f10084c` lexists=True islink=True readlink=`mu_basecore-89034cbb` isdir=True, HEAD via symlink same full commit; GENFW3 G1 re-verified the same live; symlink only, no real dir fetched (`FETCH_ATTEMPT=0`), TMPRM4 kept it through R1-R8 deletions |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; `BaseTools/Source/C/bin/GenFw` exists=True exec=True (mode `0o100755`) magic `7f454c46` via found target AND via expected symlink path, bin names 13 incl. `GenFw`; live this lane (names-only): bin lexists True, bin listdir names include `GenFw`, `bin/GenFw` lexists True via expected path, wrapper PRESENT 43 B; RELEASE7 L2 ABSENT token was at its 01:28:48 bin-empty snapshot, superseded here — producing the binary clears only the script gate / bare-name lookup, not the SCMDIAG class-(a) GenFds-python failure (GENFW2 §4, GENFW3 STATE) |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path into found tree at same commit: `FfsInfStatement.py` PRESENT 56034 B (`Trying to apply common rule` line 620, `Packing binaries from inf file` line 519) and `Section.py` PRESENT 6664 B (`is not same with file type` line 134) (FEEDRESTORE7 Gate3A-via-expected; GENFW2 §4); live stat this lane via expected path agrees on sizes 56034/6664 under `BaseTools/Source/Python/GenFds/`; Gate 3A-GenFds content reachable at expected path through symlink, not a real-dir fetch; class-(a) closure still needs an actual build using the feed GenFds (GENFW3 STATE) |
| L4 R09 retry | L4 R09 retry ABSENT-build | `out/Mu-a71-boot-r09rev.img` lexists False at snapshot 2026-12-12T01:30:09+02:00 (this lane); no R09 retry outcome claimed; feed-name decision precedes R09 retry (v9 §2 carried), now symlink-name (D10-01) with GenFw produced (D10-04) |
| L5 FD12 | L5 FD12 ABSENT-pass | FD12SPEC3 STOP v2 + Gate 3A tokens carried from v9 §2; no FD12 pass claimed; next link after L4 is the FD12 retry sequence in §5, Gate 3A fresh re-run still required there |

Chain state: was `READINESS-CHAIN: BLOCKED-L1` (v9), then BLOCKED-L2
at RELEASE7's bin-empty snapshot, now `READINESS-CHAIN: BLOCKED-L4` —
L1 name resolved by symlink, L2 binary produced and reachable via the
symlink-name, L3 content reachable at the expected path through that
symlink; L4/L5 have not run. RELEASE7 (PRESENT) independently tokened
BLOCKED-L2 at its snapshot with L1 PRESENT-SYMLINK / L3
PRESENT-VIA-SYMLINK, agreeing on every link except L2, which GENFW3
completion flips. GENFW3 (PRESENT) is the sole source for the make
result; this lane ran no make and no build.

## 3. Live residuals v10 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V10: 4 — order CONFIRMED same as v9 §3: unmodelled photo
text > EL3 freeze > corruption > joint memmap. All v10 delta rows are
feed/board/disk/build facts with boot-cause effect NONE expected; none
supplies device evidence, so no residual promotes or demotes.

1. **(i) Unmodelled photo text — RANK 1.** Unchanged: no v10 row supplies photo text; EXC2 discriminator still needs a verbatim photo host audits cannot supply.
2. **(ii) EL3 CNTVCR freeze — RANK 2.** Unchanged: no v10 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **(iii) Live corruption — RANK 3.** Unchanged: feed/board/disk/build facts (D10-01..D10-04) prove source/feed/build/disk facts only; flashed-vs-packed device readback remains unproven, and symlink/name/reclaim/GenFw facts are build-assets risk, NOT a boot-cause / corruption promotion.
4. **(iv) Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v10 row adds margin evidence; r09rev absence (§5) is a build-readiness gap already covered by the memmaprev B-branch, no rank change without photo.

## 4. Decision tree v10 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v9 §4 / HANGSYNTH8 §4
(DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below
verbatim from `acpi/HANGSYNTH9-AUDIT.md` §4:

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

## 5. B-branch readiness (B1) + next build-gate sequence (words only)

| Asset | Readiness |
|---|---|
| `out/Mu-a71-boot-r08rev.img` | PRESENT host-side this lane (1564672 B) |
| `out/Mu-a71-boot-r11rev.img` | PRESENT host-side this lane (1564672 B) |
| `out/Mu-a71-boot-r09rev.img` | ABSENT-build at snapshot 2026-12-12T01:30:09+02:00 — r09rev still ABSENT-build |

B1 unblock (words only, chain links in order): exact-name path resolved
by symlink (D10-01, done) → GenFw binary produced at the expected path
(D10-04, done by GENFW3 lane) → feed GenFds verified at the expected
path (reachable via symlink, §2 L3; closure needs actual build) → R09
retry → FD12. B1 completes only after feed restore + R09 retry PASS
(words from OUTCOME R26/SPLITSPEC, carried from v9). Until then B1 is
partially stocked: r08rev/r11rev present, r09rev ABSENT-build.

Next build-gate sequence (sourced words only, no new build steps
invented by this lane):

1. GenFw done? YES at v10 snapshot, sourced to GENFW3 (not this lane):
   `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`,
   `GENFW_SIZE=335784`, exec=True via expected symlink path. The retry
   lane must still re-check fresh, do not reuse this snapshot:
   FD12SPEC2 §1 Gate 3A requires feed root
   `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` present
   (now via symlink-name, D10-01) AND its
   `BaseTools/Source/C/bin/GenFw` present with exec bit AND
   `MdeModulePkg` present AND brotli `c/include` present. If any 3A
   item fails fresh: STOP NEGATIVE pre-copy, not a silent MODE-B switch
   (FD12SPEC2 §2 step 1).
2. R09 retry spec FD12SPEC2 MODE-A+symlink-name — only if step 1 passes
   fresh: MODE-A (FD12SPEC2 §2 step 2, proven R08/R11 method) with the
   symlink-name feed root; re-run §1 checks (Gates 3A/3B), Gate 8 mixed
   FORBIDDEN (`MU_EDK2_DIR`/`EDK_TOOLS_PATH` single root, both config
   feed via symlink-name), Gate 6 fresh df ≥ 7441920000 pre-copy
   (replacing the 13989396480 snapshot, FD12SPEC2 §5), sentinel re-pin;
   no `MU_EDK2_DIR=` override, feed vars `-u` so config supplies the
   feed, post-staging header token
   `EDK_TOOLS_PATH   = /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools`
   must appear. Known-negative branches stay out: MODE-B pure in-tree
   (R09FD3 imported in FD12SPEC2, refuted as a ScmDxeLA cure) and any
   mixed mode; ScmDxe PE32/DXE_DEPEX token in a build log = STOP
   NEGATIVE Gate 9 (FD12SPEC2 §3).
3. FD12 — only after the R09 retry (step 2) per the B1 word chain
   above; FD12SPEC2 §6 unchanged v1 items (tmp-copy method, verify
   3145728 B / descriptor counts 89, pack name
   `out/Mu-a71-boot12-fd12.img` collision rule, flash gate) stand by
   reference. No FD12 pass is claimed by this synthesis lane.

## 6. Harness / seed / logs

- `scripts/test-hangsynth10.py` (stdlib only): delta-row count vs
  `DELTA-ROWS` token + sequential D10 numbering, old/new verdict pairs
  per row, tokens (readlink target token `mu_basecore-89034cbb`, board
  token `e2485a67` + full board sha + size 972, HEAD
  `cfb93724a06ff86ff5ba971413368a7809ee42a5` via symlink,
  `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`,
  TMPRM4 R1-R8 total 347161698 + DF before/after/delta tokens,
  DISKGUARD2 mu 336274761 BUILD-NEEDED, GENFW3 tokens
  `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0` / `MAKE_RC=0` / 335784 /
  `7f454c46`, RELEASE7 `READINESS-CHAIN: BLOCKED-L2` at-its-snapshot
  wording, L1..L5 link tokens, per-row boot-cause NONE expected +
  build effects), residual count + rank order, tree-leaf count
  statement (`TREE-LEAVES: 14` + DT-01..DT-14 rows == 14, DT lines
  verbatim vs `acpi/HANGSYNTH9-AUDIT.md` §4), live bounded checks
  (feeds listdir 2 names, symlink lexists/islink/readlink/isdir, HEAD
  via symlink, board prefix/size/schema_version count 0, bin listdir
  names only incl. `GenFw` + `GenFw` lexists, GenFw size stat 335784
  only as the GENFW3-sourced verify token, wrapper 43 B, GenFds sizes
  56034/6664 via expected path, r09rev lexists False,
  r08rev/r11rev 1564672 B). No builds, no binary-content reads beyond
  named stat/listdir, no walks beyond named paths/listdir.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth10/`, flips
  first verdict token `| PRESENT-SYMLINK-L1-CLOSED |` →
  `| PRESENT-SYMLINK-L1-OPEN |`, seeded verify must FAIL rc1
  (verdict-pair mismatch); production audit untouched; seed copy
  removed by the harness.
- Cleanup: `tmp/phase-hangsynth10/` removed, verified absent; harness
  re-run PASS post-cleanup. Logs: `logs/phase-hangsynth10-*.log`.
