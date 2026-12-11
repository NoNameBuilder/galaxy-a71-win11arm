# HANGSYNTH8-AUDIT — hang ruled-out registry v8 delta update (host-only docs)

Scope: static synthesis only, from audits + lane-brief audit summaries
ONLY. No websearch, no new source/binary traces, no device ops, no Mu
edits, no builds, no git. Scratch only `tmp/phase-hangsynth8/` (deleted
at end). Logs `logs/phase-hangsynth8-*.log`.
Base: `acpi/HANGSYNTH7-AUDIT.md` (D7-01..04, 29 rows DEAD 27 LIVE 2,
4 residuals ranked unmodelled > EL3 > corruption > joint memmap,
14-leaf tree DT-01..DT-14, MODE-A/MODE-B gate, r09rev pending). This
file is a delta vs v7, not a full registry reprint: no v7 verdict flips;
counts carried unchanged. v8 delta facts are feed-restored facts:
boot-cause effect NONE on every row; build-readiness effect stated
per row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 4
LIVE-RESIDUALS-V8: 4
TREE-LEAVES: 14

## 0. Snapshot inventory (snapshot-or-absent, snapshot time stated)

Snapshot checked 2026-12-12T01:19:08+02:00 this lane. Sibling audit
files below were ABSENT at that snapshot (no `acpi/*FEED*`,
`acpi/*FD12*` or `acpi/*RELEASE*` file present); their datapoints are
folded exactly as supplied in this lane's brief summaries of those
audits (tokens verbatim from those summaries). Absence is file-side
only at snapshot time and changes no verdict below.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH7-AUDIT.md` | PRESENT — D7-01..04, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, MODE-A/B, r09rev pending |
| `FEEDRESTORE4-AUDIT.md` (sibling) | **ABSENT at snapshot 2026-12-12T01:19:08+02:00** — brief-supplied: fetch rc0 PIN-MISMATCH found mu_basecore-89034cbb at cfb93724…, expected 8f10084c ABSENT, GenFw/Gate3A in found dir, sentinel equal, restored≠approved |
| `FEEDRESTORE3-AUDIT.md` (sibling) | **ABSENT at snapshot 2026-12-12T01:19:08+02:00** — brief-supplied: SM8550 example rc1 REQUIRED_SOC_COMMIT |
| `FEEDHASH-AUDIT.md` (sibling) | **ABSENT at snapshot 2026-12-12T01:19:08+02:00** — hash-analysis in flight; snapshot state only (§2), NO verdict folded, options UNSPECIFIED-PENDING |
| `FD12SPEC3-AUDIT.md` (sibling) | **ABSENT at snapshot 2026-12-12T01:19:08+02:00** — brief-supplied tokens only: STOP v2 tokens + Gate 3A; no token values beyond those folded |
| `RELEASE4` sibling audit | **ABSENT at snapshot 2026-12-12T01:19:08+02:00** — snapshot state only; NO outcome claim beyond this state |
| `out/Mu-a71-boot-r09rev.img` | **ABSENT at snapshot 2026-12-12T01:19:08+02:00** (checked this lane) |
| `out/Mu-a71-boot-r08rev.img`, `out/Mu-a71-boot-r11rev.img` | PRESENT host-side (`out/` listing checked this lane, 1564672B each); identity per v7 §5 |

## 1. Delta table vs v7

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v7; v8 delta rows are status rows and add no v7
registry row, so carried counts above do not change. Every row states
boot-cause effect explicitly: NONE expected on every row (feed/build
facts, not hang-cause evidence); residuals/tree NO-CHANGE on every row;
build-readiness effect per row below (§2, §5).

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D8-01 | FEEDRESTORE4 feed fetch | — | FETCH-RC0 | fetch rc0 (FEEDRESTORE4 brief); found mu_basecore-89034cbb; boot-cause NONE expected; build-readiness: feed CONTENT present at 89034cbb but NAME gate fails (§2), restored≠approved |
| D8-02 | Pin-name mismatch | — | PIN-MISMATCH | PIN-MISMATCH found mu_basecore-89034cbb at cfb93724…, expected 8f10084c ABSENT; GenFw/Gate3A in found dir; sentinel equal; restored≠approved; boot-cause NONE expected; build-readiness: MODE-A NAME gate fails vs FD12SPEC2 exact-name (§2) |
| D8-03 | Sweet-repo device path | — | SWEET-REPO-DEVICE-PATH | sweet-repo device path (brief-supplied item; no further path token in lane brief, no local FEED* file at snapshot); boot-cause NONE expected; build-readiness: alternate device path alone does not pass FD12SPEC2 exact-name MODE-A gate for a71 (§2) |
| D8-04 | Example-device dead-end | — | EXAMPLE-DEAD-END | SM8550 example rc1 REQUIRED_SOC_COMMIT (FEEDRESTORE3 brief); boot-cause NONE expected; build-readiness: example device is a dead-end, unlocks no a71 build; a71 gate remains §2 name decision |

Notes: D8-01/D8-02 are the same fetch seen as transport success vs
name failure — rc0 plus CONTENT at 89034cbb (§2), pin-name mismatch
against the expected 8f10084c name; neither is device evidence, so no
residual promotes or demotes and no tree leaf changes. D8-03 supplies
a device-path item only and passes no MODE-A gate by itself. D8-04
closes the SM8550 example route (rc1 REQUIRED_SOC_COMMIT); it neither
supplies nor removes an a71 build path.

## 2. Build-readiness v8 (MODE-A content vs name)

MODE-A gate restated (FD12SPEC2 exact-name): feed dir `8f10084c` +
GenFw exec — both required, exact name required; neither alone passes
the gate (carried from v7 §2).

MODE-A status v8: feed CONTENT present at 89034cbb — found
`mu_basecore-89034cbb` at `cfb93724…`, GenFw/Gate3A in found dir,
sentinel equal. NAME gate fails vs FD12SPEC2 exact-name: expected
`8f10084c` ABSENT, found name `89034cbb` ≠ expected name. Fetch rc0
is transport success only: restored≠approved.

Coordinator options pending FEEDHASH verdict: `FEEDHASH-AUDIT.md`
ABSENT at snapshot 2026-12-12T01:19:08+02:00 (hash-analysis in flight —
snapshot state only, no verdict folded). Options A repoint / B symlink /
C old-tool are named in the lane brief, but the FEEDHASH spec that would
adopt one is absent; adopted v8 option = UNSPECIFIED-PENDING. No
repoint, symlink or old-tool adoption is claimed this lane; the
coordinator decision precedes any R09 retry (§5).

FD12SPEC3 snapshot tokens (brief-supplied only, file ABSENT at
snapshot): STOP v2 tokens + Gate 3A. Gate3A presence inside the found
dir (D8-02) is noted as content fact only; no FD12 pass is claimed.
MODE-B carried known-negative from v7 §2 unchanged (SCMDIAG class (a),
in-tree GenFds b4c49a7f incompatible, fix=restore feed) — v8 adds no
MODE-B evidence and flips no MODE-B verdict.

## 3. Live residuals v8 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V8: 4 — order CONFIRMED same as v7 §3: unmodelled photo
text > EL3 freeze > corruption > joint memmap. All v8 delta rows are
feed/build facts with boot-cause effect NONE expected; none supplies
device evidence, so no residual promotes or demotes.

1. **(i) Unmodelled photo text — RANK 1.** Unchanged: no v8 row supplies photo text; EXC2 discriminator still needs a verbatim photo host audits cannot supply.
2. **(ii) EL3 CNTVCR freeze — RANK 2.** Unchanged: no v8 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **(iii) Live corruption — RANK 3.** Unchanged: feed facts (D8-01..D8-04) prove source/feed/build facts only; flashed-vs-packed device readback remains unproven, and pin-name mismatch is build-assets risk, NOT a boot-cause / corruption promotion.
4. **(iv) Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v8 row adds margin evidence; r09rev absence (§5) is a build-readiness gap already covered by the memmaprev B-branch, no rank change without photo.

## 4. Decision tree v8 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v7 §4 / HANGSYNTH6 §4
(DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below
verbatim from `acpi/HANGSYNTH7-AUDIT.md` §4:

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

## 5. B-branch readiness

| Asset | Readiness |
|---|---|
| `out/Mu-a71-boot-r08rev.img` | PRESENT host-side this lane (1564672B) |
| `out/Mu-a71-boot-r11rev.img` | PRESENT host-side this lane (1564672B) |
| `out/Mu-a71-boot-r09rev.img` | ABSENT-build at snapshot 2026-12-12T01:19:08+02:00 — r09rev still ABSENT-build; feed-name decision precedes R09 retry (§2) |

Sequence impact: feed-name decision (FEEDHASH verdict → coordinator
option, §2) precedes R09 retry; B1 completes only after feed restore + R09 retry PASS
(words from OUTCOME R26/SPLITSPEC). Until then B1 is
partially stocked: r08rev/r11rev present, r09rev ABSENT-build.

## 6. Harness / seed / logs

- `scripts/test-hangsynth8.py` (stdlib only): delta-row count vs
  `DELTA-ROWS` token + sequential D8 numbering, old/new verdict pairs per
  row, feed-restored tokens (`89034cbb`, `mu_basecore-89034cbb`,
  `cfb93724`, fetch rc0, PIN-MISMATCH, 8f10084c ABSENT,
  GenFw/Gate3A in found dir, sentinel equal, restored≠approved,
  sweet-repo device path, SM8550 example rc1 REQUIRED_SOC_COMMIT,
  MODE-A CONTENT/name gate text, UNSPECIFIED-PENDING, STOP v2 + Gate 3A,
  per-row boot-cause NONE expected + build-readiness effects),
  residual count + rank order, tree-leaf count statement (`TREE-LEAVES: 14`
  + DT-01..DT-14 rows counted == 14).
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth8/`, flips
  first verdict token `| FETCH-RC0 |` → `| FETCH-FAIL |`, seeded verify
  must FAIL rc1 (verdict-pair mismatch); production audit untouched.
- Cleanup: `tmp/phase-hangsynth8/` removed; harness re-run PASS
  post-cleanup. Logs: `logs/phase-hangsynth8-*.log`.
