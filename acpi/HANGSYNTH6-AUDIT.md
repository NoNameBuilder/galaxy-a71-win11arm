# HANGSYNTH6-AUDIT — hang ruled-out registry v6 delta update (host-only docs)

Scope: static synthesis only, from audits + lane-brief audit summaries
ONLY. No websearch, no new source/binary traces, no device ops, no Mu
edits, no builds, no git. Scratch only `tmp/phase-hangsynth6/` (deleted
at end). Logs `logs/phase-hangsynth6-*.log`.
Base: `acpi/HANGSYNTH5-AUDIT.md` (7 delta rows, 29 rows DEAD 27 LIVE 2,
4 residuals ranked unmodelled > EL3 > corruption > joint memmap,
14-leaf tree DT-01..DT-14). This file is a delta vs v5, not a full
registry reprint: no v5 verdict flips; counts carried unchanged.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 4
LIVE-RESIDUALS-V6: 4
TREE-LEAVES: 14

## 0. Snapshot inventory (snapshot-or-absent, snapshot time stated)

Snapshot checked 2026-12-12T00:51:43+02:00 this lane. Sibling audit
files below were ABSENT at that snapshot; their datapoints are folded
exactly as supplied in this lane's brief summaries of those audits
(tokens verbatim from those summaries). Absence is file-side only at
snapshot time and changes no verdict below.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH5-AUDIT.md` | PRESENT — 7 delta rows, DEAD 27 LIVE 2, 4 residuals ranked, 14-leaf tree |
| `WEBALOHA-AUDIT.md` (surya) | **ABSENT at snapshot 2026-12-12T00:51:43+02:00** — brief-supplied: PR445, DXE Heap `0x0C4000000+0x04500000` Reserv unsplit, 84 desc, NO-NEW-LEAD |
| `WEBDAVINCI2-AUDIT.md` (davinci) | **ABSENT at snapshot 2026-12-12T00:51:43+02:00** — brief-supplied: DeviceMemoryMapLib.c complete 65 active, DXE Heap `0x97700000+0x04500000` Conv = A71 pristine exact unsplit, Status.md no davinci section, NO-NEW-LEAD |
| `WEBHAKIOS2-AUDIT.md` (hakiOS) | **ABSENT at snapshot 2026-12-12T00:51:43+02:00** — brief-supplied: 98 commits enumerated, A71 subjects 7, DxeCore/GCD/Heap/Windows subjects ABSENT, Status.md no A71 line |
| `GENFWDIAG-AUDIT.md` | **ABSENT at snapshot 2026-12-12T00:51:43+02:00** — brief-supplied: config feed gone since R11, BUILD-risk fact only, not boot cause |
| `WEBHAKIOS3-AUDIT.md` (sibling) | **ABSENT at snapshot 2026-12-12T00:51:43+02:00** |
| `HEIMBIN-AUDIT.md` (sibling) | **ABSENT at snapshot 2026-12-12T00:51:43+02:00** |
| `R09FD3-AUDIT.md` (sibling) | **ABSENT at snapshot 2026-12-12T00:51:43+02:00** — no r09rev present/stopped signal file-side at snapshot |
| `out/Mu-a71-boot-r09rev.img` | **ABSENT at snapshot 2026-12-12T00:51:43+02:00** (checked this lane) |
| `out/Mu-a71-boot-r08rev.img`, `out/Mu-a71-boot-r11rev.img`, `out/Mu-a71-boot-seclog.img`, `out/Mu-a71-boot-memmaprev.img`, `out/Mu-a71-boot-pristine.img`, `out/Mu-a71-boot-bisect.img` | PRESENT host-side (`out/` listing checked this lane, sizes match v5 §4); identity per v5/ASSETS2 catalog |

## 1. Delta table vs v5

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v5; v6 delta rows are status rows and add no v5
registry row, so carried counts above do not change. Every row states
its effect explicitly: residuals/tree NO-CHANGE on every row; the three
web negatives narrow the `known-upstream-fix` space only; GENFWDIAG is
a build-assets risk row, NOT a boot-cause row (classified explicitly).

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D6-01 | WEBALOHA surya heap (PR445) | — | NO-NEW-LEAD | surya PR445: DXE Heap `0x0C4000000+0x04500000` Reserv unsplit, 84 desc, diff-base; narrows `known-upstream-fix` space only, NO-CHANGE to residuals/tree (WEBALOHA brief §heap) |
| D6-02 | WEBDAVINCI2 davinci heap | — | NO-NEW-LEAD | davinci DeviceMemoryMapLib.c complete 65 active, DXE Heap `0x97700000+0x04500000` Conv = A71 pristine exact unsplit, Status.md no davinci section; narrows `known-upstream-fix` space only, NO-CHANGE to residuals/tree (WEBDAVINCI2 brief §heap) |
| D6-03 | WEBHAKIOS2 upstream subjects | — | NO-NEW-LEAD | 98 commits enumerated, A71 subjects 7, DxeCore/GCD/Heap/Windows subjects ABSENT, Status.md no A71 line; narrows `known-upstream-fix` space only, NO-CHANGE to residuals/tree (WEBHAKIOS2 brief §commits) |
| D6-04 | GENFWDIAG config feed | — | BUILD-RISK-ONLY | config feed gone since R11 — BUILD-risk fact only, not boot cause; classified explicitly as build-assets risk row, NOT a boot-cause row, NO-CHANGE to residuals/tree (GENFWDIAG brief §config-feed) |

Notes: D6-01/D6-02/D6-03 are web negatives — external unsplit heaps and
absent upstream subjects close the `known-upstream-fix` search space
only; they supply no device evidence, no photo, and no margin evidence,
so no residual promotes or demotes and no tree leaf changes. D6-04 is
not a hang-cause candidate at all: a missing config feed since R11
risks future build assets, it does not explain a device hang, and it
must not be promoted into §3(iii) corruption — that residual is about
flashed-vs-packed readback, still unproven, unchanged.

## 2. External heap datapoints

| Source | DXE Heap token (verbatim) | Shape |
|---|---|---|
| surya PR445 (diff-base) | `DXE Heap 0x0C4000000+0x04500000` Reserv unsplit, 84 desc | unsplit, Reserv |
| davinci (pristine-identical) | `DXE Heap 0x97700000+0x04500000` Conv unsplit pristine-identical, 65 active | unsplit, Conv = A71 pristine exact |
| A71 FD10 (ours) | `DXE Heap 0x9A917000+0x12E9000` Conv, R11 tail / R18 rename over split Reserv carves from `0x97700000` | split, Conv tail |

Implication: split remains our delta, already covered by memmaprev B-branch — no rank change without photo.

## 3. Live residuals v6 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V6: 4 — order CONFIRMED same as v5 §2: unmodelled photo
text > EL3 freeze > corruption > joint memmap. Web negatives
(D6-01..D6-03) narrow `known-upstream-fix` space only; GENFWDIAG
(D6-04) is build-assets risk only. None supplies device evidence.

1. **(i) Unmodelled photo text — RANK 1.** Unchanged: EXC2 discriminator
   (SEC 1-line vs DXE 47-line vs ASSERT-`Length`) still exact, still
   needs a verbatim photo host audits cannot supply.
2. **(ii) EL3 CNTVCR freeze — RANK 2.** Unchanged: no v6 input touches
   the timer poll or pre-`Sec.c:180` window; first-`'\n'` hard-freeze
   form still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **(iii) Live corruption — RANK 3.** Unchanged: external heap
   datapoints and GENFWDIAG prove source/build facts only; flashed-vs-
   packed device readback remains unproven, and config-feed loss is
   build-assets risk, NOT a boot-cause / corruption promotion.
4. **(iv) Joint memmap interaction outside modelled margins — RANK 4.**
   Unchanged rank: surya/davinci unsplit heaps confirm split is our
   delta (§2), already covered by memmaprev B-branch (§5); no device
   run, no new margin evidence, no rank change without photo.

## 4. Decision tree v6 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v5 §3 / HANGSYNTH2 §3
(DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below
verbatim from `acpi/HANGSYNTH5-AUDIT.md` §3:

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
14 leaves unchanged). External heap datapoints (§2) feed DT-10's
memmap-revert sequence execution-wise only; DT-10 leaf text names spec
tokens, not img filenames, so no leaf rewording results. r09rev absent
at snapshot (§5) leaves the DT-10 sequence partially stocked.

## 5. B-branch asset readiness matrix (v5-sourced + snapshot)

| Asset | Readiness | Size B | sha256 |
|---|---|---:|---|
| `out/Mu-a71-boot-r08rev.img` | PRESENT (v5 D5-01, host listing this lane) | 1564672 | `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb` |
| `out/Mu-a71-boot-r11rev.img` | PRESENT (v5 D5-02, host listing this lane) | 1564672 | `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b` |
| `out/Mu-a71-boot-r09rev.img` | ABSENT at snapshot 2026-12-12T00:51:43+02:00 — R09FD3-AUDIT.md ABSENT at snapshot, no present/stopped signal file-side | — | — |
| `out/Mu-a71-boot-seclog.img` | PRESENT (v5 catalog, host listing this lane) | 1542144 | `75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3` |
| `out/Mu-a71-boot-memmaprev.img` | PRESENT (v5 catalog, host listing this lane) | 1564672 | `731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4` |
| `out/Mu-a71-boot-pristine.img` | PRESENT (v5 catalog, host listing this lane) | 1488896 | `d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7` |
| `out/Mu-a71-boot-bisect.img` | PRESENT (v5 catalog, host listing this lane) | 1517568 | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` |

## 6. Harness / seed / logs

- `scripts/test-hangsynth6.py` (stdlib only): delta-row count vs
  `DELTA-ROWS` token + sequential D6 numbering, old/new verdict pairs per
  row, delta tokens (`0x97700000`, `0x0C4000000+0x04500000`,
  `0x97700000+0x04500000`, `84 desc`, `65 active`, PR445, 98 commits,
  `known-upstream-fix`, GENFWDIAG build-assets-risk classification),
  residual count + rank order, tree-leaf count statement
  (`TREE-LEAVES: 14` + DT-01..DT-14 rows counted == 14).
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth6/`, flips
  first verdict token `| NO-NEW-LEAD |` → `| NEW-LEAD |`, seeded verify
  must FAIL rc1 (verdict-pair mismatch); production audit untouched.
- Cleanup: `tmp/phase-hangsynth6/` removed; harness re-run PASS
  post-cleanup. Logs: `logs/phase-hangsynth6-*.log`.
