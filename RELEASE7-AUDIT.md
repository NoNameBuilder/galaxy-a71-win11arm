# RELEASE7-AUDIT — v0.2.0-alpha gate-state delta since RELEASE6 (report only)

Lane RELEASE7. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s);
git read-only (`rev-parse`/`ls-remote`/`tag -l`) only. Scratch only
`tmp/phase-release7/` (deleted at end, verified absent). Logs
`logs/phase-release7-*.log`. Harness `scripts/test-release7.py`.
Sources read: `RELEASE6-AUDIT.md` (G1–G7 UNCHANGED, chain BLOCKED-L2,
L1–L5 tokens), `FEEDRESTORE7-AUDIT.md` (symlink YES readlink
`mu_basecore-89034cbb`, board `e2485a67…`, HEAD via symlink
`cfb93724a06ff86ff5ba971413368a7809ee42a5`, GenFw ABSENT), sibling
`GENFW3-AUDIT.md` snapshot-or-absent (§0; audit absent, make completed
mid-lane), sibling `TMPRM4-AUDIT.md` snapshot-or-absent (§0;
feed-cache R1–R8 deletions), `DISKGUARD2-AUDIT.md` (disk margin
volatile, §3).

Gate delta rule this lane: RELEASE6 verdict quoted per gate, then
current evidence checked in the same evidence form as
`RELEASE6-AUDIT.md` §1, then `CHANGED`/`UNCHANGED` on the verdict.
A refined blocker under an unchanged verdict is recorded in its own
token column and counted separately, not as a verdict change. The G3
readiness chain moved this lane (BLOCKED-L2 → BLOCKED-L4, §2) when
the sibling GENFW3 make finished and linked `bin/GenFw`, but no gate
verdict moved — a GenFw binary is not a build log, patch, photo,
guide edit, sweep, or AP record. TMPRM4 feed-cache deletions touched
only the rebuildable R1–R8 caches; the BUILD-NEEDED mu tree and the
expected-name symlink were kept, so no gate evidence form changed.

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
READINESS-CHAIN: BLOCKED-L4
CHAIN-STATE-CHANGED: 1

No tag was created and nothing was pushed (report only). No build,
patch, doc edit, symlink, board edit, GenFw production, or sweep was
created or fabricated this lane (the GENFW3 make itself is a sibling
lane's work, observed read-only here).

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release7-inventory.log`, checked
2026-12-12T01:28:48+02:00 this lane, rechecked
2026-12-12T01:29:54+02:00 (`logs/phase-release7-recheck.log`) after
the GENFW3 make finished. Values are those snapshots, not a live
claim after them; HEAD moved during sibling lanes
(`RELEASE6-AUDIT.md` snapshot
`165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec`, first inventory here
`c8772353a42a45680e0e2192825bd9189b33508e`, recheck
`4d903151c80664a52c03a27ea4cd289f67d14fad`) and concurrent sibling
lanes may move it again.

| Input | Snapshot state this lane |
|---|---|
| HEAD | `c8772353a42a45680e0e2192825bd9189b33508e` first inventory; `4d903151c80664a52c03a27ea4cd289f67d14fad` at recheck (`git rev-parse HEAD`, inventory + recheck logs); remote HEAD matched first inventory (`git ls-remote origin HEAD`, inventory log) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory + recheck logs); `v0.2.0-alpha ABSENT` — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE6-AUDIT.md` | PRESENT — carries `PASS: 0 BLOCKED: 7`, host-only 5 (G2,G3,G5,G6,G7), device 2 (G1,G4); all G1–G7 UNCHANGED since RELEASE5; chain `READINESS-CHAIN: BLOCKED-L2` with L1 PRESENT-SYMLINK, L2 ABSENT, L3 PRESENT-VIA-SYMLINK, L4/L5 ABSENT-BUILD/ABSENT-PASS |
| `FEEDRESTORE7-AUDIT.md` | PRESENT — `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; symlink YES `readlink=mu_basecore-89034cbb`, board sha256 `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`, GenFw bin ABSENT at its snapshot |
| `GENFW3-AUDIT.md` sibling | ABSENT at inventory snapshot 2026-12-12T01:28:48+02:00 and STILL ABSENT at recheck 2026-12-12T01:29:54+02:00 — audit not yet landed; `logs/phase-genfw3-gates.log` + `logs/phase-genfw3-make.log` PRESENT. First inventory: make in flight (`make -C Common`/`BrotliCompress`/`VfrCompile` lines, `bin/` created by `GnuMakeUtils.py md ./bin`, `bin/` PRESENT-EMPTY, `bin/GenFw` ABSENT live token). Recheck: make finished (`Finished building BaseTools C Tools with HOST_ARCH=X64`, make log tail), `bin/GenFw` PRESENT 335784 B sha256 `eeda65d8ec6396a04e6a6f1c8f59003e3b9a6ca52226e45ed69b5b4e46dff958` (recheck log); `tmp/phase-genfw3/` present empty at first inventory (names only). Snapshot-or-absent: no GENFW3 outcome beyond the live tokens claimed |
| `TMPRM4-AUDIT.md` sibling | PRESENT at inventory snapshot — DISKGUARD2 R1–R8 reclaimable feed caches deleted (`shutil.rmtree`, 347161698 B total, `lexists_after=False` each); feeds after `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` only; mu BUILD-NEEDED tree + `8f10084c` symlink KEPT (`readlink=mu_basecore-89034cbb`), board prefix `e2485a67` unchanged. `tmp/phase-tmprm4/` ABSENT at snapshot (cleaned) |
| `DISKGUARD2-AUDIT.md` | PRESENT — margins vs 7441920000 gate volatile: ASSETS5 +393732096, lane start +636887040 PASS, lane end -83402752 FAIL; free swung -720289792 B within that lane. Re-measure live before any build/fetch decision; this lane's live free is snapshot-only (§3) |
| Feeds listdir (live) | `/home/signalss/a71/UniXNU/out/feeds` listdir count 2 (`mu_basecore-89034cbb`, `mu_basecore-8f10084c` PRESENT-SYMLINK) at snapshot — was 10 names in RELEASE6, 8 R1–R8 caches deleted by TMPRM4 (each `lexists=False` at snapshot, inventory log); project `out/feeds` lexists=False (inventory log) |
| Board live | `/home/signalss/a71/UniXNU-sweet/board.toml` size 972, sha256 `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191`; `schema_version = 2` count 0, `soc_source` count 0, `os_profile` count 0 (reverted schema1) |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps at lines 179–243, `windows-acpi` … `dwc3-host` (inventory log); fd12 count 0 |
| `patches/` | PRESENT — 54 `*.patch` files listed in inventory log; fd12-named patches none |
| `out/` FD/img | PRESENT — `SILICIUM_UEFI-windows11.fd` 3145728 B (FD11 class), `Mu-a71-boot12.img` 1564672 B, `out/Mu-a71-boot-r09rev.img` lexists=False; fd12-named out files none (inventory log) |
| Guides | PRESENT — `TEST-GUIDE.md` splitlines 651, `BISECT-PROTOCOL.md` splitlines 542 at snapshot (inventory log) |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` present (`HARNSWEEP-AUDIT.md`: 117 pass / 70 fail / 11 skip / 187 run / 198 glob, elapsed 803.2s) |

## 1. Gate delta table G1–G7 — RELEASE6 verdict vs current evidence (same forms)

Verdicts: `CLOSED-EVIDENCE-PRESENT` / `STILL-BLOCKED` /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` / `BLOCKED-SNAPSHOT` (device gates).
Delta is on the verdict against RELEASE6; a refined blocker token under
an unchanged verdict does not count as `CHANGED`.

| Gate | RELEASE6 verdict (quote) | Current evidence check (RELEASE6 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | `BLOCKED-SNAPSHOT` | RELEASE6 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read; no device-session record in sibling audits read (§0) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G2 | `STILL-BLOCKED` | RELEASE6 form: `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical steps still line 179 `apply_patch windows-acpi` … line 243 `apply_patch dwc3-host` (inventory log); 54 patches, none fd12-named; carried blocker: No hang-fix patch landed in canonical script. Feed name resolves via symlink (§2 L1) and TMPRM4 kept mu+symlink, but no patch/step/diff supplied by those facts | UNCHANGED | none | STILL-BLOCKED |
| G3 | `EVIDENCE-FORM-UNPRODUCIBLE-HERE` | RELEASE6 form: Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+. No FD12-named out file; `SILICIUM_UEFI-windows11.fd` 3145728 B is FD11 class and `Mu-a71-boot12.img` is the FD11 canonical repack NOT a hang-fix; `logs/*fd12*` are spec-lane logs only, no FD12 build log. Prerequisite chain §2: L1 PRESENT-SYMLINK, L2 PRESENT at recheck (GENFW3 make finished mid-lane, binary linked), L3 PRESENT-VIA-SYMLINK, L4 ABSENT-BUILD next. Producing GenFw clears only the prerequisite, not this gate: form still needs a build execution, forbidden by this lane caps (NO builds) | UNCHANGED | REFINED: `GENFW3-AUDIT.md` ABSENT snapshot-or-absent, make finished mid-lane, `CHAIN-L2-GENFW-BINARY=PRESENT` live token; `READINESS-CHAIN: BLOCKED-L4` | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | `BLOCKED-SNAPSHOT` | RELEASE6 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress line; no device session recorded in sources read | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G5 | `STILL-BLOCKED` | RELEASE6 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). `FD12+` count 0 in both guides (inventory log); `TEST-GUIDE.md` FD12 count 0; `BISECT-PROTOCOL.md` FD12 tokens are FD12-MM split-spec names only, no built FD12 sha/size/order token. Missing artifact unchanged: edited guides carrying new FD12+ sha/size/order wording + harness-pass tokens | UNCHANGED | none | STILL-BLOCKED |
| G6 | `STILL-BLOCKED` | RELEASE6 form: Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time sweep rc log and no baseline-vs-new delta note found in sources read. Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none | STILL-BLOCKED |
| G7 | `STILL-BLOCKED` | RELEASE6 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites `STOCKAP-AUDIT.md` (count 0 both, inventory log), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both) nor `_meta_OS13` (count 0 both); both guides state absent-AP wording (TEST-GUIDE line 450 `stock AP is absent`; BISECT-PROTOCOL line 61 `stock AP is absent`). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides | UNCHANGED | none | STILL-BLOCKED |

## 2. G3 build-prerequisite chain L1–L5 (live-token check)

Tokens from audits + live checks this lane (no new builds, no fetch,
no GenFw production run this lane; GENFW3 make observed read-only).
Live check: expected-name `mu_basecore-8f10084c` `lexists`/resolves/
HEAD via expected path, `bin/GenFw` via expected path (`bin` listdir),
GenFds `FfsInfStatement.py` via expected path, L4/L5 absent-builds.
Old state quoted: RELEASE6 chain `READINESS-CHAIN: BLOCKED-L2` with
L1 PRESENT-SYMLINK, L2 ABSENT (no `bin/` dir), L3
PRESENT-VIA-SYMLINK, L4/L5 absent. First inventory this lane still
showed L2 ABSENT with `bin/` PRESENT-EMPTY at 01:28:48+02:00; the
GENFW3 make finished during this lane, so the as-found tokens below
are the 01:29:54+02:00 recheck values (recheck log).

| Link | State token | Audit + live evidence |
|---|---|---|
| L1 feed name (expected path) | `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK` | Live: `mu_basecore-8f10084c` in feeds listdir (count 2), `lexists=True`, `islink=True`, `readlink=mu_basecore-89034cbb`, resolves `isdir=True` (inventory log). HEAD via expected == HEAD via found == `cfb93724a06ff86ff5ba971413368a7809ee42a5` (`.git/HEAD` read via expected path + `git rev-parse HEAD` via expected, inventory log). `FEEDRESTORE7-AUDIT.md` states the same symlink/HEAD/board state; TMPRM4 kept mu+symlink (`readlink=mu_basecore-89034cbb`). Symlink only — no real `8f10084c` dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | `CHAIN-L2-GENFW-BINARY=PRESENT` | Live via expected path at recheck: `bin/GenFw` PRESENT (`lexists=True`, 335784 B, sha256 `eeda65d8ec6396a04e6a6f1c8f59003e3b9a6ca52226e45ed69b5b4e46dff958`, recheck log); `bin` listdir 13 names (BrotliCompress, DevicePath, EfiRom, GenCrc32, GenFfs, GenFv, GenFw, GenSec, GenStm, LzmaCompress, TianoCompress, VfrCompile, VolInfo). GENFW3 make finished mid-lane (`Finished building BaseTools C Tools with HOST_ARCH=X64`, `logs/phase-genfw3-make.log` tail); `GENFW3-AUDIT.md` still ABSENT at recheck (snapshot-or-absent, no outcome beyond the live token claimed). First inventory this lane: binary ABSENT, `bin/` PRESENT-EMPTY — superseded by the recheck token above. Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` 43 B also present via expected (inventory log), now redundant. Token as found this lane (recheck): PRESENT |
| L3 GenFds at expected path | `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK` | Live via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B (`Trying to apply common rule` line 620, `Packing binaries from inf file` line 519), `Section.py` PRESENT 6664 B (`is not same with file type` line 134), inventory log. Same found tree through the symlink, not a real-dir fetch |
| L4 R09 retry | `CHAIN-L4-R09-RETRY=ABSENT-BUILD` | Live: `out/Mu-a71-boot-r09rev.img` `lexists=False` (inventory log) |
| L5 FD12 build (log + sha) | `CHAIN-L5-FD12=ABSENT-PASS` | Live: no FD12-named out file, no FD12 build log (`logs/*fd12*` spec-lane logs only, inventory log); only FD11-class `SILICIUM_UEFI-windows11.fd` 3145728 B and repack `Mu-a71-boot12.img` NOT a hang-fix |

Chain state: was `BLOCKED-L2`, now `READINESS-CHAIN: BLOCKED-L4` —
L1 name resolves by symlink, L2 GenFw binary linked by the sibling
GENFW3 make mid-lane, L3 content reachable at the expected path
through that symlink; L4 R09 retry ABSENT-BUILD is the next blocker
and L4/L5 builds have not run. Producing GenFw clears only this
prerequisite link, not G3's build-log evidence form (§1).

Feed-cache delta since RELEASE6 (inventory only, verdicts unchanged):
feeds listdir 10 → 2 names. `TMPRM4-AUDIT.md` deleted DISKGUARD2
R1–R8 caches (`corecrypto-2023-5ef10490`, `xnu-0b4b910d`,
`IOStorageFamily-ad2e13e0`, `libdispatch-50d3508d`,
`libpthread-67dc7894`, `AvailabilityVersions-1c8ff76f`,
`libplatform-08d11127`, `UniXNU-sm8550-common-3394c251`;
347161698 B, each `lexists_after=False` there and `lexists=False`
live here); the BUILD-NEEDED `mu_basecore-89034cbb` tree, the
`8f10084c -> mu_basecore-89034cbb` symlink, and the reverted board
(sha256 `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191`,
size 972, `schema_version = 2` count 0) were KEPT. Deleting the
fetch-regenerable caches does not close or open any gate evidence
form; it only changes the feeds census above.
Refined blocker under G3 (new since RELEASE6, verdict unchanged):
`GENFW3-AUDIT.md` ABSENT snapshot-or-absent with the sibling make
finished mid-lane and the L2 live token moved to
`CHAIN-L2-GENFW-BINARY=PRESENT` (`READINESS-CHAIN: BLOCKED-L4`).
Counted under BLOCKER-REFINED, not CHANGED.

## 3. Counts

- `GATE-CRITERIA: 7`
- `HOST-GATES-CHECKED: 5` — G2, G3, G5, G6, G7
- `CLOSED-EVIDENCE-PRESENT: 0` — closed-count token as found
- `STILL-BLOCKED: 4` — G2, G5, G6, G7 (exact missing artifacts in §1)
- `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` — G3 (build-log/sha256sum form
  needs a build; caps forbid builds this lane)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- `CHANGED: 0` — no gate verdict changed since RELEASE6
- `UNCHANGED: 7` — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- `BLOCKER-REFINED: 1` — G3 only (GENFW3 make finished mid-lane, L2
  binary linked, chain BLOCKED-L2 → BLOCKED-L4, §2); verdict
  unchanged, hence not counted under CHANGED. TMPRM4 feed-cache
  deletions are inventory-only (§2)
- Tag state: `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory +
  recheck logs); `v0.2.0-alpha ABSENT` — `v0.2.0-alpha-absent`
  confirmed. No tag created, nothing pushed (report only).
- G3 chain: `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK`,
  `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK`,
  `CHAIN-L4-R09-RETRY=ABSENT-BUILD`, `CHAIN-L5-FD12=ABSENT-PASS`;
  chain state `READINESS-CHAIN: BLOCKED-L4` (was BLOCKED-L2).
- Disk (volatile, snapshot-only): DISKGUARD2 recorded margins vs
  7441920000 gate +393732096 (ASSETS5) / +636887040 (lane start) /
  -83402752 (lane end FAIL). This lane inventory snapshot:
  `DF_FREE 9041477632`, margin `+1599557632` vs 7441920000 — after
  TMPRM4 deletions plus concurrent activity; re-measure live before
  any build/fetch decision. Not asserted by the harness.

## 4. Harness / seed / logs

- `scripts/test-release7.py` (stdlib only, `nice -n 10`, ≤60s): summary
  tokens (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token,
  `STILL-BLOCKED: 4`, `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`,
  `DEVICE-SNAPSHOT-BLOCKED: 2`, `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `UNCHANGED: 7`, `BLOCKER-REFINED: 1`), gate rows G1–G7 sequential with
  per-row delta and verdict counts derived from the §1 table and matched
  to the summary tokens, verbatim RELEASE6 evidence and blocker tokens
  per gate, `v0.2.0-alpha-absent` tag token, inventory HEAD tokens
  `c8772353a42a45680e0e2192825bd9189b33508e` (first snapshot) and
  `4d903151c80664a52c03a27ea4cd289f67d14fad` (recheck), FEEDRESTORE7
  tokens (readlink target token `mu_basecore-89034cbb`,
  `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`,
  board sha
  `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191`,
  HEAD `cfb93724a06ff86ff5ba971413368a7809ee42a5`), TMPRM4 tokens
  (347161698, each R1–R8 deleted name, feeds-after list), DISKGUARD2
  volatile-margin tokens, GENFW3 snapshot-or-absent wording plus
  make-finished token, the CHAIN token as found
  (`READINESS-CHAIN: BLOCKED-L4` plus the five L1–L5 tokens in §2, L2
  token `CHAIN-L2-GENFW-BINARY=PRESENT` as found at recheck), and live
  rechecks (feeds listdir count 2 + symlink lexists/readlink, HEAD via
  expected, board sha, GenFw bin PRESENT via expected path with `bin`
  listdir + size 335784, wrapper 43 B, GenFds PRESENT-VIA-SYMLINK via
  expected path, TMPRM4 targets absent, L4/L5 absent, tag list
  `v0.1.0-alpha` only; DF printed snapshot-only, not asserted).
- Seed `--seed`: copies this audit to `tmp/phase-release7/`, flips the
  L2 token (`CHAIN-L2-GENFW-BINARY=PRESENT` → `=ABSENT`, all
  occurrences) in the tmp copy; seeded verify must FAIL rc1;
  production audit untouched (sha256 before/after); seed copy removed
  by the harness.
- Cleanup: `tmp/phase-release7/` removed, verified absent. Logs:
  `logs/phase-release7-*.log`.

Deliverables only: this audit, `scripts/test-release7.py`,
`logs/phase-release7-*.log`. No tag created, nothing pushed.
