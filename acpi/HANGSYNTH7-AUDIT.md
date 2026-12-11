# HANGSYNTH7-AUDIT — hang ruled-out registry v7 delta update (host-only docs)

Scope: static synthesis only, from audits + lane-brief audit summaries
ONLY. No websearch, no new source/binary traces, no device ops, no Mu
edits, no builds, no git. Scratch only `tmp/phase-hangsynth7/` (deleted
at end). Logs `logs/phase-hangsynth7-*.log`.
Base: `acpi/HANGSYNTH6-AUDIT.md` (4 delta rows, 29 rows DEAD 27 LIVE 2,
4 residuals ranked unmodelled > EL3 > corruption > joint memmap,
14-leaf tree DT-01..DT-14, r09rev pending snapshot). This file is a
delta vs v6, not a full registry reprint: no v6 verdict flips; counts
carried unchanged. v7 delta facts are build-blocker facts: boot-cause
effect NONE on every row; build-readiness effect stated per row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 4
LIVE-RESIDUALS-V7: 4
TREE-LEAVES: 14

## 0. Snapshot inventory (snapshot-or-absent, snapshot time stated)

Snapshot checked 2026-12-12T01:03:05+02:00 this lane. Sibling audit
files below were ABSENT at that snapshot; their datapoints are folded
exactly as supplied in this lane's brief summaries of those audits
(tokens verbatim from those summaries). Absence is file-side only at
snapshot time and changes no verdict below.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH6-AUDIT.md` | PRESENT — 4 delta rows, DEAD 27 LIVE 2, 4 residuals ranked, 14-leaf tree, r09rev pending |
| `R09FD3-AUDIT.md` (sibling) | **ABSENT at snapshot 2026-12-12T01:03:05+02:00** — brief-supplied: MODE-B STOP NEGATIVE, ScmDxe diag repeats pure in-tree, no FD/img, canonical untouched |
| `SCMDIAG-AUDIT.md` (sibling) | **ABSENT at snapshot 2026-12-12T01:03:05+02:00** — brief-supplied: diag tool GenFds python FfsInfStatement via build.py; INF DEPEX PRESENT TRUE; class (a) in-tree GenFds b4c49a7f incompatible; fix=restore feed, GenFw swap insufficient |
| `FEEDWEB-AUDIT.md` (sibling) | **ABSENT at snapshot 2026-12-12T01:03:05+02:00** — brief-supplied: RESTORE-SOURCE-FOUND UniXNU/UniXNU clone --recurse-submodules + ./unixnu fetch quotes |
| `FEEDRESTORE-AUDIT.md` (sibling) | **ABSENT at snapshot 2026-12-12T01:03:05+02:00** — snapshot state only (§2); sibling logs `logs/phase-feedrestore-*.log` present, latest mtime 2026-12-12 01:02:39 +0200 at snapshot; NO outcome claim beyond this state |
| `ASSETS3-AUDIT.md` (sibling) | **ABSENT at snapshot 2026-12-12T01:03:05+02:00** — brief-supplied: r09rev ABSENT, disk 8724459520B |
| `out/Mu-a71-boot-r09rev.img` | **ABSENT at snapshot 2026-12-12T01:03:05+02:00** (checked this lane) |
| `out/Mu-a71-boot-r08rev.img`, `out/Mu-a71-boot-r11rev.img` | PRESENT host-side (`out/` listing checked this lane, 1564672B each); identity per v6 §5/ASSETS catalog |

## 1. Delta table vs v6

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v6; v7 delta rows are status rows and add no v6
registry row, so carried counts above do not change. Every row states
boot-cause effect explicitly: NONE expected on every row (build-blocker
facts, not hang-cause evidence); residuals/tree NO-CHANGE on every row;
build-readiness effect per row: R09 blocked pending feed, FD12 blocked
same gate.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D7-01 | R09FD3 MODE-B retry | — | MODE-B-STOP-NEGATIVE | MODE-B STOP NEGATIVE: ScmDxe diag repeats pure in-tree, no FD/img, canonical untouched; boot-cause NONE expected; build-readiness: R09 blocked pending feed (R09FD3 brief) |
| D7-02 | SCMDIAG ScmDxe diag class | — | BUILD-BLOCKER-CLASS-A | diag tool GenFds python FfsInfStatement via build.py; INF DEPEX PRESENT TRUE; class (a) in-tree GenFds b4c49a7f incompatible; fix=restore feed, GenFw swap insufficient; boot-cause NONE expected; build-readiness: FD12 blocked same gate (SCMDIAG brief) |
| D7-03 | FEEDWEB restore source | — | RESTORE-SOURCE-FOUND | RESTORE-SOURCE-FOUND UniXNU/UniXNU clone --recurse-submodules + ./unixnu fetch quotes; boot-cause NONE expected; build-readiness: restore path exists, R09/FD12 still blocked pending feed (FEEDWEB brief) |
| D7-04 | ASSETS3 r09rev + disk | — | R09REV-ABSENT | r09rev ABSENT, disk 8724459520B; boot-cause NONE expected; build-readiness: R09 blocked pending feed, FD12 blocked same gate (ASSETS3 brief) |

Notes: D7-01/D7-02 are the same gate seen from two sides — MODE-B
repeats the in-tree failure because the in-tree GenFds is class (a)
incompatible (§2); neither row is device evidence, so no residual
promotes or demotes and no tree leaf changes. D7-03 supplies a restore
path only; a found source is not a restored feed, and no outcome is
claimed for the sibling restore lane (§2 snapshot). D7-04 confirms
r09rev still absent with disk token 8724459520B; absence blocks the
B-branch sequence (§5), it does not explain a device hang.

## 2. Build-blocker section

MODE-A gate restated (FD12SPEC2): feed dir `8f10084c` + GenFw exec —
both required; neither alone passes the gate.

MODE-B known-negative: ScmDxe diag repeats pure in-tree, no FD/img,
canonical untouched (R09FD3); class (a) reason in one line — in-tree
GenFds `b4c49a7f` is incompatible with the diag/python FfsInfStatement
path, so MODE-B cannot produce an FD/img in-tree (SCMDIAG), even though
INF DEPEX PRESENT TRUE. Fix is restore feed; GenFw swap insufficient.

Restore path tokens (FEEDWEB, short quotes): `UniXNU/UniXNU clone
--recurse-submodules` + `./unixnu fetch`.

FEEDRESTORE snapshot state: `acpi/FEEDRESTORE-AUDIT.md` ABSENT at
snapshot 2026-12-12T01:03:05+02:00; sibling logs
`logs/phase-feedrestore-*.log` present at snapshot, latest mtime
2026-12-12 01:02:39 +0200. State + timestamp only — NO outcome claim
beyond audit-if-present tokens (audit absent, so no tokens folded).

## 3. Live residuals v7 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V7: 4 — order CONFIRMED same as v6 §3: unmodelled photo
text > EL3 freeze > corruption > joint memmap. All v7 delta rows are
build-blocker facts with boot-cause effect NONE expected; none supplies
device evidence, so no residual promotes or demotes.

1. **(i) Unmodelled photo text — RANK 1.** Unchanged: EXC2 discriminator
   (SEC 1-line vs DXE 47-line vs ASSERT-`Length`) still exact, still
   needs a verbatim photo host audits cannot supply.
2. **(ii) EL3 CNTVCR freeze — RANK 2.** Unchanged: no v7 input touches
   the timer poll or pre-`Sec.c:180` window; first-`'\n'` hard-freeze
   form still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **(iii) Live corruption — RANK 3.** Unchanged: build-blocker facts
   (D7-01..D7-04) prove source/feed/build facts only; flashed-vs-packed
   device readback remains unproven, and feed loss is build-assets
   risk, NOT a boot-cause / corruption promotion.
4. **(iv) Joint memmap interaction outside modelled margins — RANK 4.**
   Unchanged rank: no v7 input adds margin evidence; r09rev absence
   (§5) is a build-readiness gap already covered by the memmaprev
   B-branch, no rank change without photo.

## 4. Decision tree v7 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v6 §4 / HANGSYNTH2 §3
(DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below
verbatim from `acpi/HANGSYNTH6-AUDIT.md` §4:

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
14 leaves unchanged). r09rev ABSENT-blocked (§5) leaves the DT-10
sequence partially stocked; DT-10 leaf text names spec tokens, not img
filenames, so no leaf rewording results.

## 5. B-branch readiness

| Asset | Readiness |
|---|---|
| `out/Mu-a71-boot-r08rev.img` | PRESENT host-side this lane (1564672B) |
| `out/Mu-a71-boot-r11rev.img` | PRESENT host-side this lane (1564672B) |
| `out/Mu-a71-boot-r09rev.img` | ABSENT-blocked at snapshot 2026-12-12T01:03:05+02:00 — R09 blocked pending feed restore (§2) |

Sequence impact: B1 completes only after feed restore + R09 retry PASS
(words from OUTCOME R26/SPLITSPEC). Until then B1 is partially stocked:
r08rev/r11rev present, r09rev ABSENT-blocked.

## 6. Harness / seed / logs

- `scripts/test-hangsynth7.py` (stdlib only): delta-row count vs
  `DELTA-ROWS` token + sequential D7 numbering, old/new verdict pairs per
  row, build-blocker tokens (`FfsInfStatement`, `b4c49a7f`, INF DEPEX
  PRESENT TRUE, `8f10084c`, GenFw exec, MODE-A/MODE-B gate text,
  restore-path quotes, disk token 8724459520B, per-row boot-cause NONE
  expected + build-readiness effects), residual count + rank order,
  tree-leaf count statement (`TREE-LEAVES: 14` + DT-01..DT-14 rows
  counted == 14).
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth7/`, flips
  first verdict token `| MODE-B-STOP-NEGATIVE |` → `| MODE-B-PASS |`,
  seeded verify must FAIL rc1 (verdict-pair mismatch); production
  audit untouched.
- Cleanup: `tmp/phase-hangsynth7/` removed; harness re-run PASS
  post-cleanup. Logs: `logs/phase-hangsynth7-*.log`.
