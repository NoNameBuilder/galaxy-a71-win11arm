# STATUS1-AUDIT — project status synthesis (report only)

Lane STATUS1. Report only: NO EMULATION/QEMU, NO builds, NO img hashing.
Python harness only (`nice -n 10`, ≤60s; reads named audits only, each
≤200KB else size recorded + skip-with-token). Scratch ONLY
`tmp/phase-status1/` (seed copy, removed at end, verified absent). Git
read-only (`rev-parse`/`ls-remote`/`tag`) only. No docs edited this lane.
Logs: `logs/phase-status1-*.log`. Harness: `scripts/test-status1.py`.

Git snapshot this lane (read-only):

- HEAD short `d857df4`; HEAD full
  `d857df486d82f6c7fa3ccec4c6ffbb844a864b5d` (`git rev-parse --short HEAD`
  / `git rev-parse HEAD`).
- Tag `v0.1.0-alpha` target short `e5b8ea1`; target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (`git rev-parse v0.1.0-alpha{}`).
- Remote HEAD match: `git ls-remote origin HEAD` returned
  `d857df486d82f6c7fa3ccec4c6ffbb844a864b5d HEAD` — same full SHA as local
  HEAD this lane.

## 0. Snapshot inventory (named audits only, snapshot-or-absent)

All named files below were read this lane; sizes are bytes at read time
and every file is ≤200KB (204800 B), so none was skipped.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH7-AUDIT.md` (11769 B) | PRESENT — `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`, `LIVE-RESIDUALS-V7: 4`, build-blocker §2 |
| `RELEASE2-AUDIT.md` (16404 B) | PRESENT at read this lane (sibling snapshot) — its own snapshot `2026-12-12T01:08:42+02:00`, `PASS: 0 BLOCKED: 7`; its snapshot HEAD `00db294` is stale vs live HEAD `d857df4` above |
| `ASSETS4-AUDIT.md` (5854 B) | PRESENT — `DF_FREE 8024834048`, UniXNU clone kept, feed absent snapshot |
| `FEEDRESTORE2-AUDIT.md` (13294 B) | PRESENT — `FEEDRESTORE2_VERDICT=STOP-NEGATIVE-NO-A71-DEVICE-TOKEN-FETCH-NOT-ATTEMPTED`, `FETCH_ATTEMPT=0` |
| `FEEDTOML-AUDIT.md` (20236 B) | PRESENT at read this lane (sibling snapshot) — `FEEDTOML_VERDICT=A71-ABSENT`, `FETCH_ATTEMPT=0` |
| `GUIDE23-AUDIT.md` (3788 B) | PRESENT — r09rev pending-build row added to `TEST-GUIDE.md` line 632 |
| `HEALTH6-AUDIT.md` (7111 B) | PRESENT — `PASS: 12`, `FAIL-STATE: 0`, `TOTAL: 12` |
| `OUTCOME-AUDIT.md` (27858 B) | PRESENT — `DECISION-ROWS: 26` |
| `README.md` (25089 B) | PRESENT — snapshot line `local HEAD 18a124567a8a9a280763d909247298d36da66da6 (snapshot only per PUSH62-AUDIT.md...)` (stale vs live HEAD `d857df4` above) |
| `ASSETS3-AUDIT.md` (6036 B) | PRESENT — 13-img census all match, bisect sha token used in §1 |
| `HEALTH4-AUDIT.md` (5749 B) | PRESENT — `PASS: 12` / `TOTAL: 12` (§4) |
| `HEALTH5-AUDIT.md` (6621 B) | PRESENT — `PASS: 12` / `TOTAL: 12` (§4) |
| `GUIDE22-AUDIT.md` (3661 B) | PRESENT — protocol `2-B1c` pending row (§4) |
| `PHOTOFORM4-AUDIT.md` (3310 B) | PRESENT — intake R09 pointer line 48 (§4) |

## 1. DEVICE

- Flashed boot10 / FD10 hang-after-DXE-Heap (`README.md`):
  "`heimdall flash --BOOT out/Mu-a71-boot10.img` (1533952 B, sha256", "`BOOT rc=0`",
  "Device result: the phone passes memory init and the DXE Heap line,",
  "then hangs at a DxeCore ASSERT Length (paraphrase only — the exact",
  "screen text was never captured)". Boot10 sha token from `README.md` /
  `ASSETS3-AUDIT.md`: `ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032`.
- Photo outstanding (`README.md`): "**Next step on a hang: photograph the frozen ASSERT screen**";
  "the photographed hex values settle which candidate fired";
  "photo needed before any boot11/boot12 flash" (`README.md`).
  Corroborated by `RELEASE2-AUDIT.md` G1 (`BLOCKED`, "No photo received/transcribed")
  and by `acpi/HANGSYNTH7-AUDIT.md` residual (i) (`README.md` paraphrase likewise in
  `HANGSYNTH7` rank-1 item: "still needs a verbatim photo host audits cannot supply").
- Next device step = FD2 bisect, flash-ready (`README.md`):
  "FD2 bisect is ready host-side (integrity only, `BISECTREADY-AUDIT.md`):",
  "`out/Mu-a71-boot-bisect.img` (1517568 B, sha256",
  "`c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82`)",
  "FLASH-READY by integrity, with no device boot claimed for FD2",
  "Next device step is that FD2 image first (phone pending download mode, then photograph",
  "+ classify; pristine Stage 1.5 only on outcome-A)". Sha token cited from
  `ASSETS3-AUDIT.md` line 40 (`c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82`,
  "match") — NO re-hash this lane.

## 2. BUILDS

- Feed blocked — UniXNU cloned, kept (`FEEDRESTORE2-AUDIT.md`):
  "clone dir present", "UniXNU HEAD short `7b12379`", "State: clone restored (KEPT @ `7b12379`) ≠ feed restored".
- Fetch needs a device token, none documented (`FEEDRESTORE2-AUDIT.md`):
  `FEEDRESTORE2_VERDICT=STOP-NEGATIVE-NO-A71-DEVICE-TOKEN-FETCH-NOT-ATTEMPTED`,
  `FETCH_ATTEMPT=0`, "no unambiguous a71 device token documented in KEPT clone",
  "feed dir mu_basecore-8f10084c FEED_ABSENT", "MODE-A remains unavailable",
  "A future fetch lane needs a coordinator-supplied concrete a71 device repository DIR".
- FEEDTOML snapshot, same conclusion independently (`FEEDTOML-AUDIT.md`):
  `FEEDTOML_VERDICT=A71-ABSENT`, "`device` is a list of 410 dicts",
  "No `name = \"a71\"` entry exists", "no `-D <key>` / `UNIXNU_DEVICE=<key>` fetch spec for a71".
  Feed dir exact name: `mu_basecore-8f10084c` (`ASSETS4-AUDIT.md`: "Feed exact dir: mu_basecore-8f10084c ABSENT").
- MODE-A gate (`acpi/HANGSYNTH7-AUDIT.md` §2): "MODE-A gate restated (FD12SPEC2): feed dir `8f10084c` + GenFw exec —","both required; neither alone passes the gate."
  MODE-B known-negative in same section: "MODE-B known-negative: ScmDxe diag repeats pure in-tree, no FD/img, canonical untouched".
- r09rev + FD12 blocked same gate (`acpi/HANGSYNTH7-AUDIT.md`):
  "build-readiness: R09 blocked pending feed", "build-readiness: FD12 blocked same gate",
  "`out/Mu-a71-boot-r09rev.img` | ABSENT-blocked at snapshot"; `ASSETS4-AUDIT.md`:
  "Mu-a71-boot-r09rev.img ABSENT", "Mu-a71-boot12-fd12.img ABSENT".
- RELEASE2 in-flight gates snapshot (`RELEASE2-AUDIT.md`):
  `GATE-CRITERIA: 7`, `PASS: 0 BLOCKED: 7`, "no v0.2.0-alpha tag, and no gate can be claimed satisfied yet",
  "which in turn blocks the G2 fix-build path and G3 FD12+ build",
  "`acpi/HANGSYNTH7-AUDIT.md`: FD12 blocked same gate".
- Disk (`ASSETS4-AUDIT.md`): `DF_FREE 8024834048`; "Same reading via `df -B1` Available: 8024834048 B";
  "Gate verdict: live free 8024834048 B ≥ 7441920000 B build gate — PASS, margin +582914048 B".
  Disk token for harness: `8024834048`, margin token `582914048`.

## 3. READY ASSETS

READY-ASSETS: 6 (present-on-disk per `ASSETS3-AUDIT.md`, names only):

- `out/Mu-a71-boot-bisect.img` (`ASSETS3-AUDIT.md` census row, "match")
- `out/Mu-a71-boot-pristine.img` (`ASSETS3-AUDIT.md` census row, "match")
- `out/Mu-a71-boot-seclog.img` (`ASSETS3-AUDIT.md` census row, "match")
- `out/Mu-a71-boot-memmaprev.img` (`ASSETS3-AUDIT.md` census row, "match")
- `out/Mu-a71-boot-r08rev.img` (`ASSETS3-AUDIT.md` census row, "match")
- `out/Mu-a71-boot-r11rev.img` (`ASSETS3-AUDIT.md` census row, "match")

`ASSETS4-AUDIT.md` live census confirms the same names ("Img names/sizes match ASSETS3 exactly").

## 4. DOCS/HARNESS

- Health counts (`HEALTH4-AUDIT.md`): "- PASS: 12", "- FAIL-STATE: 0", "- TOTAL: 12",
  "FAIL harnesses (0): none. All 12 harnesses PASS (rc 0)."
- Health counts (`HEALTH5-AUDIT.md`): "- PASS: 12", "- FAIL-STATE: 0", "- TOTAL: 12",
  "FAIL harnesses (0): none. All 12 harnesses PASS (rc 0)."
- Health counts (`HEALTH6-AUDIT.md`): "- PASS: 12", "- FAIL-STATE: 0", "- TOTAL: 12",
  "HEALTH4 was 12 PASS / 0 FAIL-STATE of 12. HEALTH5 was 12 PASS /", "0 FAIL-STATE of 12. HEALTH6 is 12 PASS / 0 FAIL-STATE of 12."
- Pending row, protocol (`GUIDE22-AUDIT.md`):
  "**r09rev row added** (line 25, immediately after r11rev `2-B1b` row,",
  "`2-B1c — r09rev B1-split R09-only", "pending-build/feed-blocked", "flash-gated-on-B1-photo-sequence",
  "(R08→R11→R09)".
- Pending row, guide (`GUIDE23-AUDIT.md`):
  "**r09rev row added** (line 632, immediately after r11rev row,",
  "`out/Mu-a71-boot-r09rev.img` | pending-build |", "pending-build (no sha claimed)",
  "pending-build/feed-blocked — R09FD3", "STOP NEGATIVE, no FD/img, no size/sha claimed;",
  "flash-gated-on-B1-photo-sequence only".
- Pending row, intake (`PHOTOFORM4-AUDIT.md`):
  "Added line (line 48):", "- R09-split next-step (R26, B1-split R09-only, after R11):",
  "`out/Mu-a71-boot-r09rev.img` pending-build (R09FD3 STOP NEGATIVE, no FD/img; no size/sha claimed), flash-gated-on-B1-photo-sequence only (sequence R08→R11→R09)".
- Outcome rows (`OUTCOME-AUDIT.md`): `DECISION-ROWS: 26`; delta note
  "DECISION-ROWS 25→26" (OUTCOME4 delta, R26 added).

## 5. NEXT SEQUENCE

Ordered exactly as specified; each step doc-sourced, no invented steps.

1. **Photo** — "photograph the frozen ASSERT screen" first (`README.md`:
   "**Next step on a hang: photograph the frozen ASSERT screen** (whole screen plus the preceding DEBUG lines)");
   `RELEASE2-AUDIT.md` §3 step 1: "**Photo first.**"; residual needs "a verbatim photo host audits cannot supply" (`acpi/HANGSYNTH7-AUDIT.md`).
2. **Bisect outcome** — `README.md`: "Next device step is that FD2 image first";
   `RELEASE2-AUDIT.md` §3 step 2: "**Bisect outcome.** Flash FD2 bisect first";
   `OUTCOME-AUDIT.md` R01 next asset "`out/Mu-a71-boot-bisect.img`".
3. **Feed fix** — `FEEDRESTORE2-AUDIT.md`: "A future fetch lane needs a coordinator-supplied concrete a71 device repository DIR (to pass as `-D DIR` or `UNIXNU_DEVICE=DIR`)";
   gate to satisfy: feed dir `8f10084c` + GenFw exec both required (`acpi/HANGSYNTH7-AUDIT.md` §2).
4. **R09 retry** — `acpi/HANGSYNTH7-AUDIT.md` §5: "B1 completes only after feed restore + R09 retry PASS";
   asset still pending-build until then (`GUIDE23-AUDIT.md`: "pending-build/feed-blocked — R09FD3 STOP NEGATIVE, no FD/img").
5. **FD12** — `RELEASE2-AUDIT.md` §3 step 5: "**Rebuild FD12+.**"; blocked until the same feed gate passes
   (`acpi/HANGSYNTH7-AUDIT.md`: "FD12 blocked same gate"); proposed name currently ABSENT
   (`ASSETS4-AUDIT.md`: "Mu-a71-boot12-fd12.img ABSENT").
6. **Device pass** — `RELEASE2-AUDIT.md` §3 step 6: "**Device pass on photo.**";
   pass proof is the "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` line" (G4 criterion),
   with "sequence R08→R11→R09" gating for the B1-split assets (`OUTCOME-AUDIT.md` R26,
   quoted in `PHOTOFORM4-AUDIT.md`).

## Harness / seed / cleanup

- `scripts/test-status1.py` (stdlib only, `nice -n 10`, ≤60s): audit tokens
  (HEAD short `d857df4` as recorded, tag target `e5b8ea1`, `DECISION-ROWS: 26`,
  disk token `DF_FREE 8024834048` / margin `582914048`, feed verdict tokens,
  MODE-A gate tokens, 6 ready-asset names, HEALTH4/5/6 count tokens), named-source
  tokens per source file above, and the ≤200KB size guard per named source
  (oversize ⇒ size recorded + skip-with-token, token check skipped).
- Seed `--seed`: copies this audit to `tmp/phase-status1/seed-audit.md`, flips
  disk token `8024834048` -> `8024834049` (all occurrences in the copy);
  seeded verify must FAIL rc1; production audit untouched; seed copy self-cleans.
- Cleanup: `tmp/phase-status1/` removed at lane end, verified absent.
  Logs: `logs/phase-status1-*.log`.
  Deliverables only: `STATUS1-AUDIT.md`, `scripts/test-status1.py`, `logs/phase-status1-*.log`.
