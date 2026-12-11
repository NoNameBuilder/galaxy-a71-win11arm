# RELEASE6-AUDIT — v0.2.0-alpha gate-state delta since RELEASE5 (report only)

Lane RELEASE6. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s);
git read-only (`rev-parse`/`ls-remote`/`tag -l`) only. Scratch only
`tmp/phase-release6/` (deleted at end, verified absent). Logs
`logs/phase-release6-*.log`. Harness `scripts/test-release6.py`.
Sources read: `RELEASE5-AUDIT.md` (G1–G7 UNCHANGED, chain L1–L4 tokens),
`FEEDRESTORE6-AUDIT.md` (P1 STOP-NOT-UNIQUE, board schema2-broken sha
`c9b5e82d…`, fetch=0), `acpi/HANGSYNTH9-AUDIT.md` (chain BLOCKED-L1 +
D9-01..D9-04 rows), sibling `FEEDRESTORE7-AUDIT.md` snapshot-or-absent
(§0; board-revert+symlink lane landed mid-lane), sibling
`GENFW2-AUDIT.md` snapshot-or-absent (§0).

Gate delta rule this lane: RELEASE5 verdict quoted per gate, then
current evidence checked in the same evidence form as `RELEASE5-AUDIT.md`
§1, then `CHANGED`/`UNCHANGED` on the verdict. A refined blocker under
an unchanged verdict is recorded in its own token column and counted
separately, not as a verdict change. The G3 readiness chain moved
(BLOCKED-L1 → BLOCKED-L2, §2); no gate verdict moved — a symlink name
fix is not a build log, patch, photo, guide edit, sweep, or AP record.

GATE-CRITERIA: 7
HOST-GATES-CHECKED: 5
CLOSED-EVIDENCE-PRESENT: 0
STILL-BLOCKED: 4
EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1
DEVICE-SNAPSHOT-BLOCKED: 2
PASS: 0 BLOCKED: 7
CHANGED: 0
UNCHANGED: 7
BLOCKER-REFINED: 1
READINESS-CHAIN: BLOCKED-L2
CHAIN-STATE-CHANGED: 1

No tag was created and nothing was pushed (report only). No build,
patch, doc edit, symlink, board edit, or sweep was created or
fabricated this lane.

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release6-inventory.log`, checked
2026-12-12T01:27:15+02:00 this lane, rechecked
2026-12-12T01:27:46+02:00 (`logs/phase-release6-recheck.log`) and at
final snapshot 2026-12-12T01:28:33+02:00
(`logs/phase-release6-recheck2.log`, values in table below). At the
01:27 snapshots HEAD was `165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec`
and feeds listdir count was 10; by 01:28:33 HEAD had moved (sibling
commits landing) and the 8 non-mu feed dirs were absent (count 2,
cause not claimed this lane) — the mu symlink/board/tag values were
identical at every snapshot. Values are that snapshot, not a live
claim after it; HEAD moved during sibling lanes (`RELEASE5-AUDIT.md`
snapshot `75489cfd59bcef1c8ba4b6279cdfa7fda0392e7c`) and concurrent
sibling lanes may move it again.

| Input | Snapshot state this lane |
|---|---|
| HEAD | `c8772353a42a45680e0e2192825bd9189b33508e` (`git rev-parse HEAD`, final snapshot log); remote HEAD same (`git ls-remote origin HEAD`, final snapshot log) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log); `v0.2.0-alpha ABSENT` — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE5-AUDIT.md` | PRESENT — carries `PASS: 0 BLOCKED: 7`, host-only 5 (G2,G3,G5,G6,G7), device 2 (G1,G4); all G1–G7 UNCHANGED since RELEASE4; chain tokens `CHAIN-FEED-NAME=ABSENT`, `CHAIN-GENFW-BINARY=ABSENT`, `CHAIN-GENFDS-AT-EXPECTED=ABSENT`, `CHAIN-BUILD=ABSENT` |
| `FEEDRESTORE6-AUDIT.md` | PRESENT — `FEEDRESTORE6_VERDICT=STOP-NEGATIVE-P1-NOT-UNIQUE`, `BOARD_EDIT=0`, `FETCH_ATTEMPT=0`; board then sha256 `c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c` size 991, schema2-broken (`soc_source`/`os_profile` ABSENT); revert spec in that audit (remove `schema_version = 2` → size 972, sha `e2485a67…`) |
| `FEEDRESTORE7-AUDIT.md` sibling | ABSENT at first check this lane, PRESENT at inventory snapshot 2026-12-12T01:27:15+02:00 (landed mid-lane) — `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; `tmp/phase-feedrestore7/` present at first snapshots (`apply.py`, `gates.py` names only, state only), absent at final snapshot (its lane cleanup); state folded in §2, no outcome beyond that audit claimed |
| `acpi/HANGSYNTH9-AUDIT.md` | PRESENT — `READINESS-CHAIN: BLOCKED-L1`; D9-01 HASH-EXPLAINED, D9-02 STOP-NEGATIVE-FETCH-RC1, D9-03 COMPANION-FIELDS-REQUIRED-PENDING (FEEDRESTORE6 ABSENT at its snapshot), D9-04 GENFW-PRODUCIBLE-SPEC-RECORDED; boot-cause NONE on every D9 row; residuals/tree unchanged |
| `GENFW2-AUDIT.md` sibling | PRESENT — `GENFW2_VERDICT=GENFW-PRODUCIBLE-SPEC-RECORDED`; feed `BaseTools/Source/C/bin/GenFw` ABSENT, wrapper present 43 B, production spec recorded but NOT executed; producing it would clear only the script gate |
| Feeds listdir (live) | `/home/signalss/a71/UniXNU/out/feeds` listdir count 2 at final snapshot (`mu_basecore-89034cbb` PRESENT, `mu_basecore-8f10084c` PRESENT-SYMLINK: `lexists=True`, `islink=True`, `readlink=mu_basecore-89034cbb`); count was 10 at 01:27 snapshots (§0 headnote); project `out/feeds` lexists=False (inventory logs) |
| Board live | `/home/signalss/a71/UniXNU-sweet/board.toml` size 972, sha256 `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191`; `schema_version = 2` count 0, `soc_source` count 0, `os_profile` count 0 (reverted schema1) |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps at lines 179–243, `windows-acpi` … `dwc3-host` (inventory log); fd12 count 0 |
| `patches/` | PRESENT — 54 `*.patch` files listed in inventory log; fd12-named patches none |
| `out/` FD/img | PRESENT — `SILICIUM_UEFI-windows11.fd` 3145728 B (FD11 class), `Mu-a71-boot12.img` 1564672 B, `out/Mu-a71-boot-r09rev.img` lexists=False; fd12-named out files none (inventory log) |
| Guides | PRESENT — `TEST-GUIDE.md` splitlines 651, `BISECT-PROTOCOL.md` splitlines 542 at snapshot (inventory log) |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` present (`HARNSWEEP-AUDIT.md`: 117 pass / 70 fail / 11 skip / 187 run / 198 glob, elapsed 803.2s) |

## 1. Gate delta table G1–G7 — RELEASE5 verdict vs current evidence (same forms)

Verdicts: `CLOSED-EVIDENCE-PRESENT` / `STILL-BLOCKED` /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` / `BLOCKED-SNAPSHOT` (device gates).
Delta is on the verdict against RELEASE5; a refined blocker token under
an unchanged verdict does not count as `CHANGED`.

| Gate | RELEASE5 verdict (quote) | Current evidence check (RELEASE5 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | `BLOCKED-SNAPSHOT` | RELEASE5 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read; HANGSYNTH9 D9-01..D9-04 boot-cause NONE expected, residuals/tree unchanged (§0) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G2 | `STILL-BLOCKED` | RELEASE5 form: `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical steps still line 179 `apply_patch windows-acpi` … line 243 `apply_patch dwc3-host` (inventory log); 54 patches, none fd12-named; carried blocker: No hang-fix patch landed in canonical script. Feed name now resolves via symlink (§2 L1) but no patch/step/diff supplied by that fact | UNCHANGED | none | STILL-BLOCKED |
| G3 | `EVIDENCE-FORM-UNPRODUCIBLE-HERE` | RELEASE5 form: Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+. No FD12-named out file; `SILICIUM_UEFI-windows11.fd` 3145728 B is FD11 class and `Mu-a71-boot12.img` is the FD11 canonical repack NOT a hang-fix; `logs/*fd12*` are spec-lane logs only, no FD12 build log. Prerequisite chain §2: L1 PRESENT-SYMLINK, L2 ABSENT (blocks build). Form needs a build execution, forbidden by this lane caps (NO builds) | UNCHANGED | REFINED: `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `READINESS-CHAIN: BLOCKED-L2` | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | `BLOCKED-SNAPSHOT` | RELEASE5 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress line; no device session recorded in sources read | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G5 | `STILL-BLOCKED` | RELEASE5 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). `FD12+` count 0 in both guides (inventory log); `TEST-GUIDE.md` FD12 count 0; `BISECT-PROTOCOL.md` FD12 tokens are FD12-MM split-spec names only, no built FD12 sha/size/order token. Missing artifact unchanged: edited guides carrying new FD12+ sha/size/order wording + harness-pass tokens | UNCHANGED | none | STILL-BLOCKED |
| G6 | `STILL-BLOCKED` | RELEASE5 form: Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time sweep rc log and no baseline-vs-new delta note found in sources read. Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none | STILL-BLOCKED |
| G7 | `STILL-BLOCKED` | RELEASE5 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites `STOCKAP-AUDIT.md` (count 0 both, inventory log), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both) nor `_meta_OS13` (count 0 both); both guides state absent-AP wording (TEST-GUIDE line 450 `stock AP is absent`; BISECT-PROTOCOL line 61 `stock AP is absent`). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides | UNCHANGED | none | STILL-BLOCKED |

## 2. G3 build-prerequisite chain L1–L5 (live-token check)

Tokens from audits + live listdir/file checks this lane (no new
builds, no fetch, no GenFw production run this lane). Live check:
feed dir names listdir of `/home/signalss/a71/UniXNU/out/feeds`
(2 names at final snapshot, inventory logs) and `mu_basecore-8f10084c`
present/absent incl. symlink `lexists`/`islink`/`readlink`. Old state
quoted: RELEASE5 chain all ABSENT at expected path; HANGSYNTH9
`READINESS-CHAIN: BLOCKED-L1` with `L1 exact-name dir ABSENT`.

| Link | State token | Audit + live evidence |
|---|---|---|
| L1 feed name (expected path) | `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK` | Live: `mu_basecore-8f10084c` in feeds listdir, `lexists=True`, `islink=True`, `readlink=mu_basecore-89034cbb`, `isdir` via link True (inventory log). `FEEDRESTORE7-AUDIT.md`: `SYMLINK_CREATED=1`, FEEDDECIDE OPTION B; `FEEDHASH-AUDIT.md`: `mu_basecore-89034cbb` PRESENT at commit `cfb93724a06ff86ff5ba971413368a7809ee42a5`, schema2=commit input gives `8f10084c`. Symlink only — no real `8f10084c` dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | `CHAIN-L2-GENFW-BINARY=ABSENT` | Live via expected path and found dir: `BaseTools/Source/C/bin/GenFw` ABSENT (`lexists=False`, no `bin/` dir); wrapper `BaseTools/BinWrappers/PosixLike/GenFw` PRESENT 43 B only dead-ends to same absent binary. `GENFW2-AUDIT.md`: `GENFW2_VERDICT=GENFW-PRODUCIBLE-SPEC-RECORDED` — spec recorded, binary still ABSENT, not produced |
| L3 GenFds at expected path | `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK` | Live via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B (`Trying to apply common rule` line 620, `Packing binaries from inf file` line 519), `Section.py` PRESENT 6664 B (`is not same with file type` line 134). Same found tree through the symlink, not a real-dir fetch; at a real expected dir these were ABSENT in RELEASE5/HANGSYNTH9 |
| L4 R09 retry | `CHAIN-L4-R09-RETRY=ABSENT-BUILD` | Live: `out/Mu-a71-boot-r09rev.img` `lexists=False` (inventory log); HANGSYNTH9 §5 r09rev ABSENT-build carried, r08rev/r11rev PRESENT 1564672 B each |
| L5 FD12 build (log + sha) | `CHAIN-L5-FD12=ABSENT-PASS` | Live: no FD12-named out file, no FD12 build log (`logs/*fd12*` spec-lane logs only); only FD11-class `SILICIUM_UEFI-windows11.fd` 3145728 B and repack `Mu-a71-boot12.img` NOT a hang-fix |

Chain state: was `BLOCKED-L1`, now `READINESS-CHAIN: BLOCKED-L2` —
L1 name resolved by symlink, L3 content reachable at the expected
path through that symlink, but L2 GenFw binary ABSENT still blocks
the build independently (HANGSYNTH9: L2 ABSENT would block Gate 3A
even if L1 were resolved by name alone). L4/L5 have not run.

Board/feed delta under L1 (since RELEASE5, verdicts unchanged):
`FEEDRESTORE6_VERDICT=STOP-NEGATIVE-P1-NOT-UNIQUE` (`FETCH_ATTEMPT=0`,
board sha `c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c`
schema2-broken) is superseded on the board by
`FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`: board reverted to size 972
sha256 `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191`
(`schema_version = 2` count 0, `soc_source`/`os_profile` count 0 — the
FEEDRESTORE6 option-D revert, NOT a companion-complete schema2
migration; HANGSYNTH9 D9-03 COMPANION-FIELDS-REQUIRED-PENDING is
therefore bypassed by revert+symlink, not satisfied by fetch).
Refined blocker under G3 (new since RELEASE5, verdict unchanged):
`FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE` + `READINESS-CHAIN: BLOCKED-L2`.

## 3. Counts

- `GATE-CRITERIA: 7`
- `HOST-GATES-CHECKED: 5` — G2, G3, G5, G6, G7
- `CLOSED-EVIDENCE-PRESENT: 0` — closed-count token as found
- `STILL-BLOCKED: 4` — G2, G5, G6, G7 (exact missing artifacts in §1)
- `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` — G3 (build-log/sha256sum form
  needs a build; caps forbid builds this lane)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- `CHANGED: 0` — no gate verdict changed since RELEASE5
- `UNCHANGED: 7` — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- `BLOCKER-REFINED: 1` — G3 only (FEEDRESTORE7 symlink/blocked-L2
  tokens, §2); verdict unchanged, hence not counted under CHANGED
- Tag state: `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log);
  `v0.2.0-alpha ABSENT` — `v0.2.0-alpha-absent` confirmed. No tag created,
  nothing pushed (report only).
- G3 chain: `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK`,
  `CHAIN-L2-GENFW-BINARY=ABSENT`,
  `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK`,
  `CHAIN-L4-R09-RETRY=ABSENT-BUILD`, `CHAIN-L5-FD12=ABSENT-PASS`;
  chain state `READINESS-CHAIN: BLOCKED-L2` (was BLOCKED-L1).

## 4. Harness / seed / logs

- `scripts/test-release6.py` (stdlib only, `nice -n 10`, ≤60s): summary
  tokens (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token,
  `STILL-BLOCKED: 4`, `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`,
  `DEVICE-SNAPSHOT-BLOCKED: 2`, `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `UNCHANGED: 7`, `BLOCKER-REFINED: 1`), gate rows G1–G7 sequential with
  per-row delta and verdict counts derived from the §1 table and matched
  to the summary tokens, verbatim RELEASE5 evidence and blocker tokens
  per gate, `v0.2.0-alpha-absent` tag token, inventory HEAD token
  `c8772353a42a45680e0e2192825bd9189b33508e`, FEEDHASH tokens
  (`FEEDHASH_VERDICT=HASH-EXPLAINED`, `mu_basecore-89034cbb`,
  `BaseTools/Source/C/bin/GenFw` ABSENT wording,
  `cfb93724a06ff86ff5ba971413368a7809ee42a5`), FEEDRESTORE6 tokens
  (`FEEDRESTORE6_VERDICT=STOP-NEGATIVE-P1-NOT-UNIQUE`, `FETCH_ATTEMPT=0`,
  board sha `c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c`),
  FEEDRESTORE7 tokens (`FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`,
  `SYMLINK_CREATED=1`, board sha
  `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191`),
  GENFW2/HANGSYNTH9 snapshot wording, the CHAIN token as found
  (`READINESS-CHAIN: BLOCKED-L2` plus the five L1–L5 tokens in §2), and
  live rechecks (feeds listdir + symlink lexists/readlink, board sha,
  GenFw bin ABSENT + GenFds PRESENT-VIA-SYMLINK via expected path, L4/L5
  absent, tag list `v0.1.0-alpha` only).
- Seed `--seed`: copies this audit to `tmp/phase-release6/`, flips the
  CHAIN token (`READINESS-CHAIN: BLOCKED-L2` → `BLOCKED-L1`) in the tmp
  copy; seeded verify must FAIL rc1; production audit untouched
  (sha256 before/after); seed copy removed by the harness.
- Cleanup: `tmp/phase-release6/` removed, verified absent. Logs:
  `logs/phase-release6-*.log`.

Deliverables only: this audit, `scripts/test-release6.py`,
`logs/phase-release6-*.log`. No tag created, nothing pushed.
