# RELEASE2-AUDIT — v0.2.0-alpha gates G1–G7 recheck (report only)

Lane RELEASE2. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s);
git read-only (`rev-parse`/`ls-remote`/`tag -l`) only. Scratch only
`tmp/phase-release2/` (deleted at end, verified absent). Logs
`logs/phase-release2-*.log`. Harness `scripts/test-release2.py`.
Sources read: `RELEASE-AUDIT.md` (G1–G7 verbatim, lines 38–44),
`ASSETS3-AUDIT.md` (13 imgs, r09rev ABSENT), `acpi/HANGSYNTH7-AUDIT.md`
(blocker state), `FEEDRESTORE2-AUDIT.md` (feed snapshot-or-absent),
`BISECT-PROTOCOL.md` (Photo rule + Stage 0/1), `README.md` (snapshot
line + device status), `STOCKAP-AUDIT.md` / `APVERIFY-AUDIT.md` /
`STOCK-READY.md` (G7 AP state), `TEST-GUIDE.md` (G5/G7 guide state),
`HARNSWEEP-AUDIT.md` (G6 baseline), `FD12SPEC-AUDIT.md` /
`FD12SPEC2-AUDIT.md` (FD12 rebuild + feed gate).

GATE-CRITERIA: 7
PASS: 0 BLOCKED: 7

Result: no v0.2.0-alpha tag, and no gate can be claimed satisfied yet.
Device-photo gate BLOCKED (no photo received/recorded); feed-restore
state per `FEEDRESTORE2-AUDIT.md`: PRESENT audit,
`STOP-NEGATIVE-NO-A71-DEVICE-TOKEN-FETCH-NOT-ATTEMPTED`, feed
`mu_basecore-8f10084c` FEED_ABSENT (see §0).

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked 2026-12-12T01:08:42+02:00 this lane
(`logs/phase-release2-git.log`). HEAD moves with concurrent lanes
(it moved fab1f9e → 00db294 during this audit); values below are the
snapshot at that time, not a live claim after it.

| Input | Snapshot state this lane |
|---|---|
| HEAD | `00db29474a8c2257831dd97934a9c2c3b7bdbad0` (short `00db294`) — `work: README v9, hakios+davinci web records, push67 deferred bundle record` (`git rev-parse HEAD`/`git log -1`, rc0) |
| Remote HEAD | `00db29474a8c2257831dd97934a9c2c3b7bdbad0 HEAD` (`git ls-remote origin HEAD`, rc0) — same as local HEAD at snapshot |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`); no `v0.2.0-alpha` tag exists |
| `v0.1.0-alpha` target | short `e5b8ea1`, full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`, type `commit` (lightweight), subject `docs: release audit for v0.1.0-alpha` |
| `README.md` snapshot line | PRESENT but stale vs live HEAD: `local HEAD 18a124567a8a9a280763d909247298d36da66da6 (snapshot only per PUSH62-AUDIT.md...)` (README lines 8–10) |
| Bisect img | PRESENT — `out/Mu-a71-boot-bisect.img` 1517568 B, sha256 `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` per `ASSETS3-AUDIT.md` (no re-hash this lane, cite ASSETS3) |
| `out/*.img` census | 13 imgs live this lane (listdir names rechecked); `ASSETS3-AUDIT.md`: census unchanged vs ASSETS2, all 13 sha match |
| `out/Mu-a71-boot-r09rev.img` | **ABSENT** live this lane (and `ASSETS3-AUDIT.md`: `Mu-a71-boot-r09rev.img ABSENT`, R09FD3 STOP NEGATIVE) |
| `out/Mu-a71-boot12-fd12.img` (FD12 proposed name) | **ABSENT** live this lane (and `ASSETS3-AUDIT.md`: ABSENT, `FD12SPEC-AUDIT.md` proposed name not yet created) |
| Device photo / transcription | **ABSENT** in repo records checked: no photo file in project root, `PHOTO-INTAKE.md` is a blank form (`____` fields), `README.md`: exact FD10 screen text never captured (paraphrase only), photo needed |
| FD12+ fixed FD / boot image | **ABSENT** — no FD12+ artifact; `out/Mu-a71-boot12.img` present is FD11 canonical repack, NOT a hang-fix (`RELEASE-AUDIT.md` §3) |
| Feed (`mu_basecore-8f10084c`) | **ABSENT** per `FEEDRESTORE2-AUDIT.md`: `FEEDRESTORE2_VERDICT=STOP-NEGATIVE-NO-A71-DEVICE-TOKEN-FETCH-NOT-ATTEMPTED`, `FETCH_ATTEMPT=0`, feed dir FEED_ABSENT, clone KEPT ≠ feed restored |
| Blocker synthesis | PRESENT — `acpi/HANGSYNTH7-AUDIT.md`: `R09 blocked pending feed`, `FD12 blocked same gate`, boot-cause effect NONE on delta rows |
| Stock AP | PRESENT on disk per repo records under `_meta_OS13` name (`APVERIFY-AUDIT.md`: 5853721210 B, sha256 `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`; `STOCK-READY.md` same name) — but guides still state the older name/absent (see G7) |
| Harness baseline | PRESENT as snapshot only — `HARNSWEEP-AUDIT.md`: 117/187 pass, 70 fail, 198 glob (drift noted); no gate-time sweep recorded |

Feed-restore gate (cross-cutting, feeds G2/G3): BLOCKED —
`FEEDRESTORE2-AUDIT.md` §5: "clone restored (KEPT @ `7b12379`) ≠ feed
restored; feed FEED_ABSENT, MODE-A remains unavailable. A future fetch
lane needs a coordinator-supplied concrete a71 device repository DIR
(to pass as `-D DIR` or `UNIXNU_DEVICE=DIR`)".

## 1. Gate table — G1–G7 verbatim vs current evidence

Criterion and Evidence columns quoted verbatim from
`RELEASE-AUDIT.md` lines 38–44. Verdicts are PASS/BLOCKED only.

| ID | Criterion (verbatim) | Evidence artifact required (verbatim) | Current evidence (this recheck) | Verdict | Reason (1 line) |
|---|---|---|---|---|---|
| G1 | (a) Device photo text identified: full-screen photo transcribed, last line named verbatim, outcome class recorded per `BISECT-PROTOCOL.md` (A/B/C family, hex verbatim) | Photo file + full transcription report (all visible lines, last line first); class letter recorded | No photo file/transcription in repo records; `PHOTO-INTAKE.md` blank form; `README.md`: FD10 exact screen text never captured, paraphrase only, photograph needed; `BISECT-PROTOCOL.md` Stage 0/1 still instructions, no recorded class | BLOCKED | No photo received/transcribed, outcome class unrecorded |
| G2 | (b) Fix patch landed in canonical fd-build script: patch file under `patches/` plus its `apply_patch` step in canonical `scripts/fd-build-windows11.sh` (the script that builds the FD11-class stack). A `tmp/` scratch-copy edit (MEMMAPFD/SECLOGFD pattern) does **not** count | `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy | Canonical `scripts/fd-build-windows11.sh` `apply_patch` steps are the pre-FD11 stack only (windows-acpi … dwc3-host); no post-photo hang-fix patch/step. `README.md`: GCD NEGATIVE, no memmap patch justified. `FEEDRESTORE2`/`HANGSYNTH7`: FD12 blocked, feed FEED_ABSENT | BLOCKED | No hang-fix patch landed in canonical script; feed absent blocks FD12 path |
| G3 | (c) FD12+ built, sha recorded: a post-FD11 FD built from the canonical script with G2 landed, packed boot image, both shas+sizes recorded | Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+ | `ASSETS3-AUDIT.md`: 13 imgs unchanged, `Mu-a71-boot-r09rev.img ABSENT`, `Mu-a71-boot12-fd12.img ABSENT`; live listdir this lane confirms 13 imgs, both absent. `out/Mu-a71-boot12.img` present is NOT a hang-fix (`RELEASE-AUDIT.md` §3) | BLOCKED | No FD12+ FD/img built, no FD12+ sha recorded |
| G4 | (d) Device boot passes DxeCore on photo: photo shows `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` line (earliest full-GCD-pass proof per `BISECT-PROTOCOL.md` photo rule / `acpi/DXESEQ-AUDIT.md`). `MemoryProfileInit` alone is **not** a pass (outcome C priming window) | Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded | No photo at all (G1); `README.md`: FD10 hangs at DxeCore ASSERT Length (paraphrase only, exact text never captured), no MemoryBaseAddress photo, photo needed before any boot11/boot12 flash | BLOCKED | No DxeCore-pass photo with MemoryBaseAddress line |
| G5 | (e) `TEST-GUIDE.md` and `BISECT-PROTOCOL.md` updated: new FD12+ sha/size/order/gate wording in both; no stale "boot11 only" or absent-AP wording contradicting the new state | Edited docs in tree + their harnesses pass (tokens for new sha/order present) | No FD12+ sha exists to record (G3); `TEST-GUIDE.md`/`BISECT-PROTOCOL.md` still name boot11/boot12 context + r09rev pending-build, and still state stock AP absent/not present (TEST-GUIDE troubleshooting/§3, BISECT Safety) vs `APVERIFY-AUDIT.md` AP present under `_meta_OS13` name | BLOCKED | Guides lack FD12+ wording and retain stale absent-AP wording |
| G6 | (f) Harness sweep, no-new-fails delta: full `scripts/test-*.py` sweep re-run at gate time; fail set must be a subset of the baseline fail set (no new failing harness names vs baseline) | Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob (`HARNSWEEP-AUDIT.md`, drift noted) | Baseline snapshot PRESENT (`HARNSWEEP-AUDIT.md` 117/187, 70 fail, 198 glob, drift noted); `RELEASE-AUDIT.md` §3: no re-sweep claimed; no gate-time sweep rc log + delta note recorded in repo records checked | BLOCKED | Gate-time sweep + no-new-fails delta not recorded |
| G7 | (g) Stock recovery path documented (STOCKAP snapshot-or-absent): exact-variant AP filename, Download Mode + stock-restore path, and the absent-AP warning stated consistently in `TEST-GUIDE.md` §recovery/`BISECT-PROTOCOL.md` Safety, citing `STOCKAP-AUDIT.md` | Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead | Path stated in both guides (TEST-GUIDE troubleshooting reboot-loop row + §3 old AP name; BISECT Safety same old name + absent warning), BUT neither guide cites `STOCKAP-AUDIT.md` (grep 0 hits in both), actual AP arrived under `_meta_OS13` name with size+sha in `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc6…837d00`) not in the guides, and guides still say absent/not present | BLOCKED | Guides unciting + stale absent/old-name; AP size+sha not recorded in guides |

## 2. Summary counts

PASS: 0 BLOCKED: 7

- `GATE-CRITERIA: 7`
- PASS count: 0
- BLOCKED count: 7 (`BLOCKED: 7`)
- Blocking gates: G1, G2, G3, G4, G5, G6, G7 (all seven)
- Headline verified (not assumed): device-photo gate G1/G4 BLOCKED
  (no photo received); feed-restore BLOCKED per
  `FEEDRESTORE2-AUDIT.md` snapshot-or-absent state (audit PRESENT,
  feed `mu_basecore-8f10084c` ABSENT, `FETCH_ATTEMPT=0`), which in
  turn blocks the G2 fix-build path and G3 FD12+ build
  (`acpi/HANGSYNTH7-AUDIT.md`: FD12 blocked same gate).
- Tag state: `v0.1.0-alpha` → `e5b8ea1` only; no `v0.2.0-alpha` tag
  created this lane (report only, no tag/push ops).

## 3. Exact unblock sequence spec (doc-sourced, no invented steps)

Order: photo → bisect outcome → fix → rebuild FD12 → device pass →
tag. Feed restore is a prerequisite inside the rebuild step (sourced
below); docs/sweep/stock gates G5–G7 must also hold before tagging
(`RELEASE-AUDIT.md` §2 step 1: verify G1–G7 all recorded, stop on any
missing).

1. **Photo first.** Stage 0 only if the phone still shows the frozen
   FD10 screen (whole-screen photo, transcribe all lines, hex
   verbatim, last line first); if already off, record "Stage 0
   skipped — phone already off" and go to Stage 1 — do not reflash
   boot10/boot11 to recreate Stage 0. Sources: `BISECT-PROTOCOL.md`
   Photo rule (lines 93–102) + Stage 0 (lines 140–159);
   `PHOTO-INTAKE.md` form. This satisfies G1 only with photo file +
   full transcription + class letter (`RELEASE-AUDIT.md` G1 evidence).
2. **Bisect outcome.** Flash FD2 bisect first (verify sha/size, stop
   on mismatch), photograph, record exactly one Stage 1 class
   A/B/C, stop and report — except A continues to Stage 1.5 pristine
   control (only on class A); Stage 2 boot11 only on class B
   (MemoryBaseAddress line). Sources: `BISECT-PROTOCOL.md` Stage 1
   steps 5–8 (lines 212–252), Stage 1.5 gate (lines 254–265),
   Stage 2 gate (lines 305–316), Stage 3 decision table (lines
   468–488); tree leaves `acpi/HANGSYNTH7-AUDIT.md` §4 (DT-01..DT-14).
   Bisect asset: `out/Mu-a71-boot-bisect.img` 1517568 B sha
   `c4ff708b…` present per `ASSETS3-AUDIT.md` (cited, not re-hashed).
3. **Fix chosen from the outcome lane, landed canonically.** Stage 3
   table maps outcome → next lane/suspect (audits named there own
   the evidence). The fix counts only as `patches/<fix>.patch` plus
   its `apply_patch` step in canonical
   `scripts/fd-build-windows11.sh`; a `tmp/` scratch-copy edit does
   not count. Sources: `BISECT-PROTOCOL.md` Stage 3 (lines 355–359,
   468–488); `RELEASE-AUDIT.md` G2 criterion + evidence (verbatim
   in §1 above).
4. **Feed restore prerequisite (before any FD12 rebuild).** MODE-A
   gate requires config feed `mu_basecore-8f10084c` present AND its
   `BaseTools/Source/C/bin/GenFw` present with exec bit (plus
   `MdeModulePkg`, brotli include); MODE-B pure in-tree is a
   known-negative branch, not a cure. `FEEDRESTORE2-AUDIT.md` §5:
   future fetch lane needs a coordinator-supplied concrete a71
   device repository DIR (`-D DIR` / `UNIXNU_DEVICE=DIR`), form only
   documented in the clone. Sources: `FD12SPEC2-AUDIT.md` Gate 3A /
   §2 steps 1–3 (lines 82–99, 101–111) + §3 MODE-B negative;
   `FEEDRESTORE2-AUDIT.md` §4–§5; `acpi/HANGSYNTH7-AUDIT.md` §2.
5. **Rebuild FD12+.** Post-FD11 FD built from the canonical script
   with G2 landed (FD12 build pre-gates/build spec), packed boot
   image, both shas+sizes recorded; historical boot11/FD11 shas do
   not count. Proposed FD12 img name `out/Mu-a71-boot12-fd12.img`
   (currently ABSENT per `ASSETS3-AUDIT.md`). Sources:
   `RELEASE-AUDIT.md` G3 criterion + evidence; `FD12SPEC-AUDIT.md`
   §1–§2 (pre-gates, canonical build); `FD12SPEC2-AUDIT.md` §2
   MODE-A branch. This satisfies G3 only with build log + FD/img
   `sha256sum` recorded.
6. **Device pass on photo.** Flash the FD12+ image only under the
   protocol gates for its outcome branch, photograph the whole
   screen, transcribe verbatim: pass requires the
   `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` line
   (earliest full-GCD-pass proof); `MemoryProfileInit` alone is not
   a pass. Sources: `RELEASE-AUDIT.md` G4 criterion + evidence;
   `BISECT-PROTOCOL.md` Photo rule line meanings (lines 119–124).
   This satisfies G4 only with photo + transcription containing the
   MemoryBaseAddress line verbatim with hex, B-family class recorded.
7. **Docs, sweep, stock wording (G5/G6/G7) before tag.** Update
   `TEST-GUIDE.md` + `BISECT-PROTOCOL.md` with new FD12+ sha/size/
   order/gate wording, no stale boot11-only/absent-AP wording, their
   harnesses pass (G5); re-run full `scripts/test-*.py` sweep at
   gate time, fail set subset of baseline 117/187/70/198, rc log +
   delta note (G6); state stock path consistently in both guides
   citing `STOCKAP-AUDIT.md`, recording AP size+sha256 if AP has
   arrived (G7). Sources: `RELEASE-AUDIT.md` G5/G6/G7 criteria +
   evidence (verbatim in §1 above); `HARNSWEEP-AUDIT.md` baseline.
8. **Tag (separate gate lane, not this lane).** `v0.2.0-alpha`
   (not bare `v0.2.0`), lightweight tag at the v0.2.0 release-audit
   commit per `v0.1.0-alpha` precedent: verify G1–G7 artifacts →
   regenerate `SHA256SUMS.txt` from FD12+ assets and verify →
   commit source only → `git tag v0.2.0-alpha` → push branch + tag,
   create GitHub release, upload FD12+ boot img + FD +
   `SHA256SUMS.txt` → verify with release harness (`--seed` must
   FAIL rc1). Source: `RELEASE-AUDIT.md` §2 Tag procedure spec
   steps 1–6. This lane performed none of step 8.

## 4. Harness / seed / logs

- `scripts/test-release2.py` (stdlib only, `nice -n 10` ≤60s,
  no re-hash): audit tokens (`v0.1.0-alpha`, target short `e5b8ea1`,
  GATE-CRITERIA count vs G1–G7 rows sequential, `PASS: 0 BLOCKED: 7`
  summary token, per-gate BLOCKED rows counted == 7, bisect sha
  prefix `c4ff708b` cited from ASSETS3, `FEED_ABSENT` /
  `FETCH_ATTEMPT=0` feed tokens, AP size token `5853721210`), live
  listdir checks only (bisect img present 1517568 B; r09rev absent;
  boot12-fd12 absent; 13 `out/*.img` count — names/sizes only, no
  sha256 recompute).
- Seed `--seed`: copies this audit to `tmp/phase-release2/`, flips
  the BLOCKED count token (`BLOCKED: 7` → `BLOCKED: 6`) in the tmp
  copy; seeded verify must FAIL rc1; production audit untouched.
- Cleanup: `tmp/phase-release2/` removed, verified absent; harness
  re-run PASS post-cleanup. Logs: `logs/phase-release2-*.log`.

Deliverables only: this audit, `scripts/test-release2.py`,
`logs/phase-release2-*.log`. No tag created, nothing pushed.
