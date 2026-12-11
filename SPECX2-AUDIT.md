# SPECX2 audit — asset-name / pending-token consistency v2

Lane SPECX2. Read-mostly census. **NO EMULATION/QEMU, NO builds, no
git ops, no img hashing** (ASSETS3 owns live shas). Python harness
only (`nice -n 10`, ≤60 s/run). Scratch only `tmp/phase-specx2/`
(seed copy, self-cleaned; removed at end, verified absent). Edited
files: **none** — no proven-wrong token in `BISECT-PROTOCOL.md`
(§3). Logs: `logs/phase-specx2-*.log`. Harness:
`scripts/test-specx2.py`.

Snapshots (sha256 of the .md text files, close unless noted):
`BISECT-PROTOCOL.md` `eb052e57…` 531 lines (start = close, §4);
`OUTCOME-AUDIT.md` `0209f4d7…` 177 lines; `PHOTO-INTAKE.md`
`f09a59dc…` 48 lines; `TEST-GUIDE.md` `aa3cc0b2…` 639 lines
(snapshot-or-absent — r09rev row ABSENT at lane start, landed
mid-lane by GUIDE23 sibling, line 632; both states censused, §1/§2);
`README.md` `192877f3…` 416 lines (README9 post-edit hash);
`ASSETS3-AUDIT.md` `9edb9098…` (13/13 live match, r09rev ABSENT,
boot12-fd12 ABSENT).

**Result: zero proven-wrong sha/size tokens for present imgs; zero
invented size/sha digits on any r09rev line. Only absences
(esp-rehearsal outside ASSETS3, boot12-fd12 proposed-only, README
r09rev omit-by-design), reported as spec in §3 — no edits.**

## 1. Census — exact img filename per doc (✓ present / — absent)

Canonical set = `ASSETS3-AUDIT.md` §2 (13 present imgs) +
proposed `Mu-a71-boot12-fd12.img` (FD12SPEC name, ASSETS3 ABSENT) +
† pending `Mu-a71-boot-r09rev.img` (absent asset, §2). Presence =
exact basename anywhere in the full doc (TEST-GUIDE token checks in
§3 run on its assets section only, per SPECX pattern). Harness
census lines: `logs/phase-specx2-harness.log` (`CENSUS …`).

| Img | BISECT-PROTOCOL | OUTCOME | PHOTO-INTAKE | TEST-GUIDE | README |
|---|---|---|---|---|---|
| `Mu-a71-boot-bisect.img` | ✓ | ✓ | — | ✓ | ✓ |
| `Mu-a71-boot-pristine.img` | ✓ | ✓ | — | ✓ | ✓ |
| `Mu-a71-boot-seclog.img` | ✓ | ✓ | — | ✓ | ✓ |
| `Mu-a71-boot-memmaprev.img` | ✓ | ✓ | — | ✓ | ✓ |
| `Mu-a71-boot12.img` | ✓ | ✓ | — | ✓ | ✓ |
| `Mu-a71-boot11.img` | ✓ | ✓ | — | ✓ | ✓ |
| `Mu-a71-boot10.img` | ✓ | — | — | ✓ | ✓ |
| `Mu-a71-boot9.img` | ✓ | ✓ | — | ✓ | ✓ |
| `Mu-a71-boot.img` | — | — | — | ✓ | ✓ |
| `a71-esp-rehearsal.img` | — | — | — | — | — |
| `a71-winpe.img` | — | — | — | ✓ | — |
| `Mu-a71-boot-r08rev.img` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `Mu-a71-boot-r11rev.img` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `Mu-a71-boot12-fd12.img` (proposed) | — | — | — | — | — |
| † `Mu-a71-boot-r09rev.img` (pending) | ✓ | ✓ | ✓ | ✓ | — |

Every ASSETS3 img appears in ≥1 of the five docs except
esp-rehearsal (ASSETS3 only — same state as SPECX v1, §3 spec A4
still unfilled). boot12-fd12 appears in none of the five (ASSETS3
ABSENT mention only) — no doc claims it present. v1 absences now
filled since SPECX: protocol r08rev/r11rev/boot12 rows present,
PHOTO r09rev line present, TEST-GUIDE r09rev row present (mid-lane).

## 2. r09rev token audit (asset ABSENT — invented digits = wrong)

Every line naming r09rev in each doc, verbatim (harness checked
7 img-naming lines across the five docs: no 64hex, no ≥6-digit
size token on any of them):

- **BISECT-PROTOCOL L25:** `| 2-B1c — r09rev B1-split R09-only (only
  on B1 photo sequence after r11rev split; **asset only, not a fix**;
  pending-build/feed-blocked — R09FD3 STOP NEGATIVE, no FD/img, no
  size/sha claimed; flash gated on B1 photo sequence only,
  flash-gated-on-B1-photo-sequence (R08→R11→R09), sequence-gated
  after r11rev, not immediate next flash) | \`out/Mu-a71-boot-r09rev.img\`
  | pending-build | pending-build (no sha claimed) |`
- **OUTCOME L25–30 (delta):** `no r09rev flash row existed and`
  / `\`R09FD3-AUDIT.md\` is STOP NEGATIVE (no FD/img;
  \`out/Mu-a71-boot-r09rev.img\`` … `ABSENT at snapshot, no size/sha
  claimed — live re-checked OUTCOME4, pending-build). R26 and §2
  gate row added accordingly;` … `no r09rev-absent claim).`
- **OUTCOME L48:** `` `out/Mu-a71-boot-r09rev.img` ABSENT
  pending-build, no size/sha claimed; R09SPEC expect for V-R09only:
  87 desc, Heap 2/1, WLAN present ``
- **OUTCOME L96 (R26, r09rev cells):** `` `out/Mu-a71-boot-r09rev.img`
  — pending-build (R09FD3 STOP NEGATIVE, no FD/img; no size/sha
  claimed; R09SPEC V-R09only expect 87 desc, Heap 2/1);
  flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09 …) ``
  · gate cell: `⚠ oversize-flag pending-build
  \`out/Mu-a71-boot-r09rev.img\` pending-build (size/sha
  pending-build, fit NOT claimed)`
- **OUTCOME L130:** `| \`out/Mu-a71-boot-r09rev.img\` | pending-build |
  pending-build (no sha claimed) | ⚠ oversize-flag pending-build
  (fit NOT claimed); flash-gated-on-B1-photo-sequence … |`
- **OUTCOME L169:** `+ r09rev pending-build R26 (2026-12-12
  OUTCOME4 delta),`
- **PHOTO-INTAKE L48:** `- R09-split next-step (R26, B1-split
  R09-only, after R11): \`r09rev\` pending-build —
  \`out/Mu-a71-boot-r09rev.img\` pending-build (R09FD3 STOP
  NEGATIVE, no FD/img; no size/sha claimed),
  flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09);
  record: ____`
- **TEST-GUIDE L632 (sibling GUIDE23, landed mid-lane):**
  `| \`out/Mu-a71-boot-r09rev.img\` | pending-build | pending-build
  (no sha claimed) | pending-build (no FD claimed) | B1-split
  R09-only gated-on-B1-photo-sequence (R08→R11→R09) (V-R09only, NOT
  a fix); pending-build/feed-blocked — R09FD3 STOP NEGATIVE, no
  FD/img, no size/sha claimed; flash-gated-on-B1-photo-sequence
  only |`
- **README:** no r09rev line (omit-by-design per README9-AUDIT:
  STOP NEGATIVE, PASS-asset condition false → no row added).

Digits verdict: **none invented.** The only numerals attached to
r09rev are identifiers/order/expect-counts, explicitly not size/sha
claims: `2-B1c`/`R26` row labels, `R09FD3` audit name, dates,
sequence `R08→R11→R09`, and OUTCOME's `87 desc, Heap 2/1` labelled
"R09SPEC expect for V-R09only" (expected descriptor counts, not img
bytes/sha). No `1564672`-class size and no hex sha appears on any
r09rev line (harness guard, §4).

Pending-build wording per doc: protocol ✓ (L25), OUTCOME ✓
(L48/L96/L130), PHOTO-INTAKE ✓ (L48), TEST-GUIDE ✓ at close (L632;
absent at lane start — snapshot state, sibling-owned, no action
here), README omit-by-design ✓-correct (absence is the README9
mode, not a missing pending row).

## 3. Proven-wrong tokens (present imgs vs ASSETS3) + absence specs

**Proven wrong-token mismatches: none.** Harness cross-checks (all
PASS, §4): ASSETS3 §2 size+sha vs ASSETS2 §3 agree for all 13 imgs;
every 64hex on a line naming a present img is that img's ASSETS3
sha or its ASSETS2 embedded-FD sha; every abbreviated
`prefix…suffix` on an img line matches an img on that line; every
table-line size is canonical for an img on the line (or ref tokens
1533952/3145728); every assets/gate row claiming a sha carries the
canonical sha+size. ASSETS3 values used verbatim (e.g. bisect
`c4ff708b…`/1517568, r08rev `7518706f…`/1564672, winpe
`b4147c3c…`/1677721600) — no doc contradicts them. Therefore
`BISECT-PROTOCOL.md` was **not edited** (start hash = close hash
`eb052e57…`, §4).

Absences — report-only (owned by GUIDE/README lanes; no rows added
here): (i) `a71-esp-rehearsal.img` in none of the five docs —
SPECX v1 spec A4 (TEST-GUIDE assets row, verbatim ASSETS2 §3 row)
still unfilled, GUIDE-lane call; (ii)
`Mu-a71-boot12-fd12.img` proposed-only, absent everywhere —
correct, no doc may claim size/sha for it until it exists;
(iii) README r09rev omit — correct per README9, do not add a
pending row there without a README-lane decision. No other
absence is a token error: PHOTO naming only r08rev/r11rev/r09rev
is its Stage-3 design; OUTCOME §2 omitting boot10/boot9/boot.img/
carriers is its gate-table design (names present elsewhere).

## 4. Harness / seed / cleanup

`scripts/test-specx2.py` (stdlib): parses ASSETS3 §2 as canonical
(13) + ASSETS2 §3 embedded-FD map; census asserts (each ASSETS3 img
in ≥1 doc incl. ASSETS3 source; r09rev pending-build line in
protocol+OUTCOME+intake); r09rev invented-digit guard (no 64hex /
no ≥6-digit token on any r09rev-img line in any doc — TEST-GUIDE
sibling row included, README exempt from unknown-.img only for its
generic `boot.img`-in-AP prose); wrong-token line checks as §3;
protocol snapshot hash+lines printed.

- Normal: PASS rc0, 212 passes (`logs/phase-specx2-harness.log`).
- Seed `--seed`: flips r09rev token
  (`Mu-a71-boot-r09rev.img`→`…r09revX.img`, first occurrence) in a
  **tmp protocol copy** (`tmp/phase-specx2/protocol-seed.md`;
  production untouched, hash-asserted): FAIL rc1 expected, 3 fails
  (r09rev pending line, r09rev token, unknown-.img consequence)
  (`logs/phase-specx2-seed.log`). Seed copy self-cleans.
- Old harnesses (`test-bisectproto.py` / `test-guide17.py` /
  `test-guide22.py`): **not run** — per lane task 5, run only if
  protocol edited; none made, snapshot unchanged token:
  `BISECT-PROTOCOL.md` sha256 `eb052e57664c4107f8253fe65bc16a16a9f5006130fc99c6111cc68ab43cb759`,
  531 lines, start = close.
- Post-cleanup rerun: PASS rc0, 212 (`logs/phase-specx2-harness-postclean.log`),
  seed FAIL rc1, 3 fails (`logs/phase-specx2-seed-postclean.log`),
  scratch absent verified (`logs/phase-specx2-cleanup.log`,
  `SCRATCH_ABSENT_OK`), final PASS rc0
  (`logs/phase-specx2-harness-final.log`).

Deliverables only: this audit, `scripts/test-specx2.py`,
`logs/phase-specx2-*.log`. `BISECT-PROTOCOL.md` NOT edited.
