# HANGSYNTH5-AUDIT — hang ruled-out registry v5 delta update (host-only docs)

Scope: synthesis from audits ONLY. No new source/binary traces, no device
ops, no Mu edits, no builds, no git. Scratch only
`tmp/phase-hangsynth5/` (deleted at end). Logs `logs/phase-hangsynth5-*.log`.
Base: `acpi/HANGSYNTH4-AUDIT.md` (9 delta rows, 29 rows DEAD 27 LIVE 2,
4 residuals ranked unmodelled > EL3 freeze > corruption > joint memmap,
14-leaf tree). This file is a delta vs v4, not a full registry reprint:
no v4 verdict flips; counts carried unchanged. Variant assets r08rev /
r11rev now PRESENT change B-branch readiness only, not cause ranking
(§4); r09rev pending-build, asset absent at snapshot.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 7
LIVE-RESIDUALS-V5: 4
TREE-LEAVES: 14

## 0. Snapshot inventory (snapshot-or-absent, stated each)

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH4-AUDIT.md` | PRESENT — 9 delta rows, DEAD 27 LIVE 2, 4 residuals ranked, 14-leaf tree |
| `R08FD2-AUDIT.md` | PRESENT — `out/Mu-a71-boot-r08rev.img` 1564672 B sha256 `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb`, 88 desc both methods, Heap 2/0 WLAN 0 |
| `R11FD2-AUDIT.md` | PRESENT — `out/Mu-a71-boot-r11rev.img` 1564672 B sha256 `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b`, 86 desc both methods, Heap 2/0 WLAN 1 |
| `OUTCOME-AUDIT.md` | PRESENT — 25 decision rows incl R22 (r08rev next on B1) and R25 (r11rev next on B1-sequence), both flash-gated, no other row changed |
| `FLASHCMD-AUDIT.md` | PRESENT — 13/13 `heimdall flash --BOOT …` strings generic-only match (0 mismatch), `--BOOT` help-literal absent (0 hits) yet device-proven by prior flashes |
| `FD12SPEC-AUDIT.md` | PRESENT — spec only, no build run; canonical FD12 (89 desc expect) proposed as distinct `out/Mu-a71-boot12-fd12.img`, `out/Mu-a71-boot12.img` collision warned |
| `ASSETS2-AUDIT.md` | PRESENT — 13 imgs total (11 ASSETS baseline + r08rev + r11rev NEW, both live sha/size match), 6 boot imgs ⚠ oversize > 1533952 B, fit NOT claimed |
| `R09FD2-AUDIT.md` (sibling) | **ABSENT** at snapshot (checked this lane) — building; `out/Mu-a71-boot-r09rev.img` **ABSENT**, absent at snapshot expected |
| `out/Mu-a71-boot-r08rev.img`, `out/Mu-a71-boot-r11rev.img` | PRESENT host-side (`out/` listing checked this lane); live sha identity per ASSETS2/R08FD2/R11FD2 records |
| `out/Mu-a71-boot-seclog.img`, `out/Mu-a71-boot-memmaprev.img`, `out/Mu-a71-boot-pristine.img`, `out/Mu-a71-boot-bisect.img` | PRESENT host-side (`out/` listing checked this lane); identity per ASSETS2 catalog |

## 1. Delta table vs v4

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v4; D5 delta rows are status rows and add no v4
registry row, so carried counts above do not change. Every row states its
effect on residuals/tree explicitly: NO-CHANGE to cause ranking expected
most rows; variant-asset presence changes B-branch readiness only (§4).

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D5-01 | R08FD variant asset (V-R08only, B1-split) | ABSENT | PRESENT | r08rev PRESENT 1564672 B sha `7518706f…1868bb`, 88 desc both methods (87 brief / 88 partition headline deviation), Heap 2/0 WLAN 0, FD byte-equal embedded; B-branch readiness only, NO-CHANGE to residuals/tree (R08FD2 §Verify/§Pack) |
| D5-02 | R11FD variant asset (V-R11only, B1-split) | ABSENT | PRESENT | r11rev PRESENT 1564672 B sha `cacbb7ad…0aab4b`, 86 desc both methods, Heap 2/0 WLAN 1, supersedes R11FD abort; B-branch readiness only, NO-CHANGE to residuals/tree (R11FD2 §Verify/§Pack) |
| D5-03 | R09FD variant asset (V-R09only, B1-split) | ABSENT | ABSENT | R09FD2 sibling ABSENT at snapshot (building), `out/Mu-a71-boot-r09rev.img` ABSENT expected; pending-build only, NO-CHANGE to residuals/tree (snapshot-or-absent this lane) |
| D5-04 | OUTCOME photo→action spec (25 rows, R22/R25) | — | NO-CHANGE | R22 names r08rev `7518706f…` as B1 next asset and R25 names r11rev `cacbb7ad…` as B1-sequence next asset, both flash-gated on photos + pit gate; readiness mapping only, NO-CHANGE to cause ranking/tree (OUTCOME §1 R22/R25, §2 gate rows) |
| D5-05 | FLASHCMD heimdall flash syntax | — | NO-CHANGE | 13/13 generic-match, 0 mismatch proven; literal `--BOOT` help-literal absent yet device-proven (FD10 rc=0 `BOOT upload successful`); execution-syntax only, NO-CHANGE to residuals/tree (FLASHCMD §3/§4) |
| D5-06 | FD12 canonical build spec | — | NO-CHANGE | FD12SPEC spec only, no build/pack run; 89-desc canonical expect, distinct `out/Mu-a71-boot12-fd12.img` name (boot12 collision sha `81fbd008…e5`), reanchored tmp-copy + J2 method; no asset produced, NO-CHANGE to residuals/tree (FD12SPEC §3/§4) |
| D5-07 | ASSETS2 live catalog delta (13 imgs) | — | NO-CHANGE | r08rev `7518706f…` + r11rev `cacbb7ad…` both live-match audits @1564672 B ⚠ oversize, fit NOT claimed; total 13 / boot-oversize 6; catalog+readiness only, NO-CHANGE to cause ranking/tree (ASSETS2 §2/§3/§5) |

Notes: D5-01/D5-02 supersede v4 D4-08/D4-09 ABSENT snapshots for r08/r11
only — assets exist host-side at last, still ⚠ oversize, still NOT a fix,
still B1-photo + pit gated; presence supplies no device evidence, so no
residual promotes or demotes. D5-03 keeps the r09 slot pending-build:
the B1-split sequence (R08 first, then R09, then R11 per SPLITSPEC via
OUTCOME R25) remains incompletely stocked. D5-04/D5-05/D5-06/D5-07 are
readiness + execution docs only: OUTCOME maps assets to photos, FLASHCMD
proves flash syntax, FD12SPEC specs a future canonical build, ASSETS2
re-proves host identity — none touches a hang cause, margin, or leaf.

## 2. Live residuals v5 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V5: 4 — order CONFIRMED same as v4 §2: unmodelled photo
text > EL3 freeze > corruption > joint memmap. R08FD2/R11FD2 add assets
with no device evidence; OUTCOME/FLASHCMD/FD12SPEC/ASSETS2 promote no
new candidate and supply no margin evidence.

1. **(i) Unmodelled photo text — RANK 1.** Unchanged: v4 EXC2
   discriminator (SEC 1-line vs DXE 47-line vs ASSERT-`Length`) still
   exact, still needs a verbatim photo host audits cannot supply.
2. **(ii) EL3 CNTVCR freeze — RANK 2.** Unchanged: no v5 input touches
   the timer poll or pre-`Sec.c:180` window; first-`'\n'` hard-freeze
   form still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **(iii) Live corruption — RANK 3.** Unchanged: R08FD2/R11FD2/ASSETS2
   prove host-packed FD/img integrity only; flashed-vs-packed device
   readback remains unproven, so corrupt-instruction still needs live
   corruption.
4. **(iv) Joint memmap interaction outside modelled margins — RANK 4.**
   Unchanged rank: r08rev/r11rev assets now PRESENT improve B-branch
   readiness only (§4) — no device run, no new margin evidence; live
   joint peak outside modelled margins remains the only open form.

## 3. Decision tree v5 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v4 §4 / HANGSYNTH2 §3
(DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below
verbatim from `acpi/HANGSYNTH2-AUDIT.md` §3 (v3/v4 carried unchanged):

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
14 leaves unchanged). r08rev/r11rev readiness (§4) feeds DT-10's
memmap-revert sequence execution-wise only; DT-10 leaf text names spec
tokens, not img filenames, so no leaf rewording results. r09rev
pending-build leaves the DT-10 sequence partially stocked.

## 4. B-branch asset readiness matrix (ASSETS2-sourced)

| Asset | Readiness | Size B | sha256 |
|---|---|---:|---|
| `out/Mu-a71-boot-r08rev.img` | PRESENT (R08FD2, ASSETS2 NEW match) | 1564672 | `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb` |
| `out/Mu-a71-boot-r11rev.img` | PRESENT (R11FD2, ASSETS2 NEW match) | 1564672 | `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b` |
| `out/Mu-a71-boot-r09rev.img` | PENDING-BUILD — ABSENT at snapshot (sibling building) | — | — |
| `out/Mu-a71-boot-seclog.img` | PRESENT (ASSETS2 catalog) | 1542144 | `75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3` |
| `out/Mu-a71-boot-memmaprev.img` | PRESENT (ASSETS2 catalog) | 1564672 | `731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4` |
| `out/Mu-a71-boot-pristine.img` | PRESENT (ASSETS2 catalog) | 1488896 | `d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7` |
| `out/Mu-a71-boot-bisect.img` | PRESENT (ASSETS2 catalog) | 1517568 | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` |

## 5. Harness / seed / logs

- `scripts/test-hangsynth5.py` (stdlib only): delta-row count vs
  `DELTA-ROWS` token + sequential D5 numbering, old/new verdict pairs per
  row, delta tokens (`7518706f`, `cacbb7ad`, 88 desc, 86 desc,
  pending-build, 25 decision rows R22/R25, 13/13 generic-match,
  `--BOOT` device-proven, FD12SPEC spec only, `boot12-fd12` distinct
  name, ASSETS2 13 imgs), residual count + rank order, tree-leaf count
  statement (`TREE-LEAVES: 14` + DT-01..DT-14 rows counted == 14).
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth5/`, flips
  first verdict token `| PRESENT |` → `| ABSENT |`, seeded verify must
  FAIL rc1 (verdict-pair mismatch); production audit untouched.
- Cleanup: `tmp/phase-hangsynth5/` removed; harness re-run PASS
  post-cleanup. Logs: `logs/phase-hangsynth5-*.log`.
