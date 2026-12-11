# RELEASE9-AUDIT — v0.2.0-alpha gate-state delta since RELEASE8 (report only)

Lane RELEASE9. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s);
git read-only (`rev-parse`/`ls-remote`/`tag -l`) only. Scratch only
`tmp/phase-release9/` (deleted at end, verified absent). Logs
`logs/phase-release9-*.log`. Harness `scripts/test-release9.py`.
Sources read: `RELEASE8-AUDIT.md` (BLOCKED-L4, 0/7, `PASS: 0 BLOCKED: 7`,
G1–G7 UNCHANGED since RELEASE7, L4 ABSENT-BUILD, GENFW3 PRESENT),
`FD12SPEC4-AUDIT.md` (17 tokens reconciled, SR1–SR6 symlink risks),
sibling `R09FD4-AUDIT.md` snapshot-or-absent (build in flight at first
check this lane; log tail token + img listdir only, no build-log scan
beyond a ≤512KB tail, §0), sibling `STATUS8-AUDIT.md`
snapshot-or-absent (§0).

Gate delta rule this lane: RELEASE8 verdict quoted per gate, then
current evidence checked in the same evidence form as
`RELEASE8-AUDIT.md` §1, then `CHANGED`/`UNCHANGED` on the verdict.
A refined blocker under an unchanged verdict is recorded in its own
token column and counted separately, not as a verdict change. G3
stays blocked until FD12 evidence: the L4 token updates only if the
`r09rev` img is present in live `out/` evidence, and at this lane's
final inventory snapshot it is present with build-log tail
`BUILD_RC=0` (log not growing, §2), so L4 updates to
`PRESENT-BUILD` as a blocker refinement and the chain moves
`BLOCKED-L4` → `BLOCKED-L5`; G3 verdict itself stays blocked because
no FD12 build log/sha evidence exists (L5 ABSENT-PASS).
`FD12SPEC4-AUDIT.md` landing (ABSENT at STATUS8 snapshots, PRESENT
now) is a static spec reconciliation only (17 tokens, SR1–SR6 risks);
it is not a gate evidence form (no build log, patch, photo, guide
edit, sweep, or AP record) and changes no verdict.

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
READINESS-CHAIN: BLOCKED-L5
CHAIN-STATE-CHANGED: 1

No tag was created and nothing was pushed (report only). No build,
patch, doc edit, symlink, board edit, GenFw production, or sweep was
created or fabricated this lane (the R09FD4 build itself is a sibling
lane's work, observed read-only here via tail/listdir tokens only).

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release9-inventory.log`, checked
2026-12-12T01:36:00+0200 this lane. Values are those snapshots, not
a live claim after them; HEAD and sibling state may move again
(R09FD4 flipped ABSENT→PRESENT mid-lane this lane, see below).

| Input | Snapshot state this lane |
|---|---|
| HEAD | `8cd976b6dcdb02047c42cb3d1fbf5422646d4262` (`git rev-parse HEAD`, inventory log); remote HEAD matched (`git ls-remote origin HEAD`, inventory log) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log); `v0.2.0-alpha ABSENT` — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE8-AUDIT.md` | PRESENT — carries `PASS: 0 BLOCKED: 7`, G1–G7 UNCHANGED since RELEASE7, chain `READINESS-CHAIN: BLOCKED-L4` with L1 PRESENT-SYMLINK, L2 PRESENT 335784B, L3 PRESENT-VIA-SYMLINK, L4 ABSENT-BUILD, L5 ABSENT-PASS |
| `FD12SPEC4-AUDIT.md` sibling | PRESENT at inventory snapshot — 17-row reconciliation `TOKENS-RECONCILED: 17`, counts YES-SYMLINK outright rows 1,3,4,5,6,7 (6); NAME-ONLY row 2 (1); CONDITIONAL rows 8,9,10 (3); UNPROVEN rows 11,16 (2); UNAFFECTED rows 12,13,14,15 (4); MIXED row 17 (1); SR1–SR6 symlink risks (SR1 token: `SR1 Write-through.`); its own snapshot had `R09FD4-AUDIT.md` ABSENT with build log growing 0 B → 97978 B |
| `STATUS8-AUDIT.md` sibling | PRESENT at inventory snapshot — `CLAIMS: 12`, its own STATUS7 delta inline counts (changed 2 / unchanged 10, not gate counts), release gates carried `PASS: 0 BLOCKED: 7`, chain `READINESS-CHAIN: BLOCKED-L4` at its 01:34 snapshots, `FD12SPEC4-AUDIT.md` ABSENT at both its snapshots |
| `R09FD4-AUDIT.md` sibling | ABSENT at this lane's first check, PRESENT at inventory snapshot (mid-lane flip, snapshot-or-absent: `lexists=True` final) — evidence claimed here is live tokens only per lane caps, NO build-log scan beyond ≤512KB tail: `logs/phase-r09fd4-build.log` size 1933271, mtime_ns 1797032099558208502 on two reads 2s apart, `growing=False` (not IN-FLIGHT at final snapshot); tail (≤512KB, last 5 lines) ends `BUILD_RC=0` after `size 3145728` FD line sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`; `out/` listdir contains `Mu-a71-boot-r09rev.img` size 1564672 mtime_ns 1797032085907051667 (inventory log) |
| Feeds listdir (live) | `/home/signalss/a71/UniXNU/out/feeds` listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` count 2 (inventory log); readlink token `readlink=mu_basecore-89034cbb` |
| Board live | `/home/signalss/a71/UniXNU-sweet/board.toml` size 972, sha256 `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191`; `schema_version = 2` count 0 (reverted schema1) |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps at lines 179–243, `windows-acpi` … `dwc3-host` (inventory log); fd12 count 0 |
| `patches/` | PRESENT — 54 `*.patch` files listed in inventory log; fd12-named patches none |
| `out/` FD/img | PRESENT — `SILICIUM_UEFI-windows11.fd` 3145728 B (FD11 class), `Mu-a71-boot12.img` 1564672 B, `out/Mu-a71-boot-r09rev.img` PRESENT in listdir (1564672 B, see R09FD4 row), fd12-named out files none (inventory log listdir) |
| Guides | PRESENT — `TEST-GUIDE.md` splitlines 651, `BISECT-PROTOCOL.md` splitlines 542 at snapshot (inventory log) |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` present (`HARNSWEEP-AUDIT.md`: 117 pass / 70 fail / 11 skip / 187 run / 198 glob, elapsed 803.2s) |

## 1. Gate delta table G1–G7 — RELEASE8 verdict vs current evidence (same forms)

Verdicts: `CLOSED-EVIDENCE-PRESENT` / `STILL-BLOCKED` /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` / `BLOCKED-SNAPSHOT` (device gates).
Delta is on the verdict against RELEASE8; a refined blocker token under
an unchanged verdict does not count as `CHANGED`.

| Gate | RELEASE8 verdict (quote) | Current evidence check (RELEASE8 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | `BLOCKED-SNAPSHOT` | RELEASE8 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read; STATUS8 C4 carries the same outstanding photo state | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G2 | `STILL-BLOCKED` | RELEASE8 form: `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical steps still line 179 `apply_patch windows-acpi` … line 243 `apply_patch dwc3-host` (inventory log); 54 patches, none fd12-named; carried blocker: No hang-fix patch landed in canonical script. FD12SPEC4 spec (17 tokens, SR1 Write-through. risk) supplies words only, no patch/step/diff in the canonical script | UNCHANGED | none | STILL-BLOCKED |
| G3 | `EVIDENCE-FORM-UNPRODUCIBLE-HERE` | RELEASE8 form: Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+. No FD12-named out file; `SILICIUM_UEFI-windows11.fd` 3145728 B is FD11 class and `Mu-a71-boot12.img` is the FD11 canonical repack NOT a hang-fix; `logs/*fd12*` are spec-lane logs only, no FD12 build log. Prerequisite chain §2: L1 PRESENT-SYMLINK, L2 PRESENT 335784B, L3 PRESENT-VIA-SYMLINK, L4 now PRESENT-BUILD (r09rev img in `out/` listdir, sibling tail `BUILD_RC=0`, log size 1933271 stable `growing=False`), L5 ABSENT-PASS next — G3 stays blocked until FD12 PASS evidence, and the R09 img clears only the L4 prerequisite, not this gate: form still needs an FD12 build execution, forbidden by this lane caps (NO builds) | UNCHANGED | REFINED: `CHAIN-L4-R09-RETRY=ABSENT-BUILD` → `CHAIN-L4-R09-RETRY=PRESENT-BUILD` (img present + tail token, §2); `R09FD4-AUDIT.md` PRESENT at final snapshot (ABSENT at first check); chain `BLOCKED-L4` → `BLOCKED-L5` | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | `BLOCKED-SNAPSHOT` | RELEASE8 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress line; no device session recorded in sources read | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G5 | `STILL-BLOCKED` | RELEASE8 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). `FD12+` count 0 in both guides (inventory log); `TEST-GUIDE.md` FD12 count 0; `BISECT-PROTOCOL.md` FD12 tokens are FD12-MM split-spec names only, no built FD12 sha/size/order token. FD12SPEC4 is a spec audit, not an edited guide. Missing artifact unchanged: edited guides carrying new FD12+ sha/size/order wording + harness-pass tokens | UNCHANGED | none | STILL-BLOCKED |
| G6 | `STILL-BLOCKED` | RELEASE8 form: Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time sweep rc log and no baseline-vs-new delta note found in sources read. Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none | STILL-BLOCKED |
| G7 | `STILL-BLOCKED` | RELEASE8 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites `STOCKAP-AUDIT.md` (count 0 both, inventory log), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both) nor `_meta_OS13` (count 0 both); both guides state absent-AP wording (TEST-GUIDE `stock AP is absent` count 1; BISECT-PROTOCOL `stock AP is absent` count 1). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides | UNCHANGED | none | STILL-BLOCKED |

## 2. G3 build-prerequisite chain L1–L5 (live-token check)

Tokens from audits + live checks this lane (no new builds, no fetch,
no GenFw production run this lane; sibling build observed read-only
via ≤512KB tail + listdir tokens only). Live check: expected-name
`mu_basecore-8f10084c` `lexists`/resolves/readlink, `bin/GenFw` stat
via expected path (`bin` listdir), GenFds presence via expected path,
L4/L5 `out/` listdir, L4 log mtime/size double-read. Old state quoted:
RELEASE8 chain `READINESS-CHAIN: BLOCKED-L4` with L1 PRESENT-SYMLINK,
L2 PRESENT 335784B, L3 PRESENT-VIA-SYMLINK, L4 ABSENT-BUILD,
L5 ABSENT-PASS. This lane's live tokens below are the
2026-12-12T01:36:00+0200 inventory values (inventory log).

| Link | State token | Audit + live evidence |
|---|---|---|
| L1 feed name (expected path) | `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK` | Live: `mu_basecore-8f10084c` in feeds listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, `lexists=True`, `islink=True`, `readlink=mu_basecore-89034cbb`, resolves `isdir=True` (inventory log). HEAD via expected path == `cfb93724a06ff86ff5ba971413368a7809ee42a5` (`.git/HEAD` read via expected path, inventory log). Symlink only — no real `8f10084c` dir fetched. FD12SPEC4 row 1 YES-SYMLINK / row 2 NAME-ONLY (commit is `cfb93724…`, not `8f10084c`); SR1 Write-through. risk (any write via expected path writes the real `89034cbb` tree, FD12SPEC4 §1 SR1) |
| L2 GenFw binary | `CHAIN-L2-GENFW-BINARY=PRESENT` | Live via expected path: `bin/GenFw` PRESENT (`lexists=True`, 335784 B, exec=True, magic `7f454c46` ELF, sha256 `eeda65d8ec6396a04e6a6f1c8f59003e3b9a6ca52226e45ed69b5b4e46dff958`, inventory log); `bin` listdir 13 names (BrotliCompress, DevicePath, EfiRom, GenCrc32, GenFfs, GenFv, GenFw, GenSec, GenStm, LzmaCompress, TianoCompress, VfrCompile, VolInfo). Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` 43 B also present via expected (inventory log). Token as found this lane: PRESENT 335784 |
| L3 GenFds at expected path | `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK` | Live via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B, `Section.py` PRESENT 6664 B (inventory log). Same found tree through the symlink, not a real-dir fetch |
| L4 R09 retry | `CHAIN-L4-R09-RETRY=PRESENT-BUILD` | Live tokens only (caps: log tail + img listdir, no scan >512KB tail): `out/` listdir contains `Mu-a71-boot-r09rev.img` (1564672 B, mtime_ns 1797032085907051667, inventory log); `logs/phase-r09fd4-build.log` size 1933271 mtime_ns 1797032099558208502 identical on two reads 2s apart (`growing=False`, so not IN-FLIGHT at final snapshot), ≤512KB tail last lines end `BUILD_RC=0` / `size 3145728` (inventory log). `R09FD4-AUDIT.md` ABSENT at first check this lane, PRESENT at final snapshot (mid-lane flip). Token as found this lane: PRESENT-BUILD — updated from RELEASE8 ABSENT-BUILD only on this img+tail evidence; no verdict beyond those tokens is imported here |
| L5 FD12 build (log + sha) | `CHAIN-L5-FD12=ABSENT-PASS` | Live: no FD12-named out file in `out/` listdir, no FD12 build log (`logs/*fd12*` spec-lane logs only, inventory log); only FD11-class `SILICIUM_UEFI-windows11.fd` 3145728 B and repack `Mu-a71-boot12.img` NOT a hang-fix. FD12SPEC4 rows 11/16 UNPROVEN (STOP-v2 / FD-verify tokens need a real FD12 build log) |

Chain state: was `READINESS-CHAIN: BLOCKED-L4`, now
`READINESS-CHAIN: BLOCKED-L5` — L1 name resolves by symlink, L2 GenFw
binary PRESENT 335784B, L3 content reachable at the expected path
through that symlink; L4 R09 retry PRESENT-BUILD (r09rev img present,
tail `BUILD_RC=0`, log not growing at final snapshot); L5 FD12 build
ABSENT-PASS is now the next blocker. G3 verdict unchanged (FD12
build-log/sha form still missing, builds forbidden this lane);
the L4 update is the single blocker refinement since RELEASE8 —
counted under `BLOCKER-REFINED: 1` / `CHAIN-STATE-CHANGED: 1`, not
under gate `CHANGED`.

FD12SPEC4 reconciliation carried (spec only, no verdict folded):
rows 8–10 CONDITIONAL on canonicalization (SR2), row 11/16 UNPROVEN,
rows 12–15 UNAFFECTED, row 17 MIXED at its snapshot; risks SR1
Write-through., SR2 Path canonicalization, SR3 Name/commit split,
SR4 Symlink fragility., SR5 Wrapper/`..` resolution., SR6 `.git` via
symlink. — all six SR1–SR6 tokens are spec risks for a future FD12
run, not gate evidence in this lane.

## 3. Counts

- `GATE-CRITERIA: 7`
- `HOST-GATES-CHECKED: 5` — G2, G3, G5, G6, G7
- `CLOSED-EVIDENCE-PRESENT: 0` — closed-count token as found
- `STILL-BLOCKED: 4` — G2, G5, G6, G7 (exact missing artifacts in §1)
- `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` — G3 (FD12 build-log/sha256sum
  form needs an FD12 build; caps forbid builds this lane, L5 pending)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- `CHANGED: 0` — no gate verdict changed since RELEASE8
- `UNCHANGED: 7` — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- `BLOCKER-REFINED: 1` — G3 only: L4 token `ABSENT-BUILD` →
  `PRESENT-BUILD` on live img+tail evidence (r09rev img present,
  `BUILD_RC=0` tail, log stable `growing=False`); verdict unchanged,
  hence not counted under CHANGED. FD12SPEC4 PRESENT (spec only) and
  STATUS8 PRESENT fold no refinement.
- Tag state: `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log);
  `v0.2.0-alpha ABSENT` — `v0.2.0-alpha-absent` confirmed. No tag
  created, nothing pushed (report only).
- G3 chain: `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK`,
  `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK`,
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD`, `CHAIN-L5-FD12=ABSENT-PASS`;
  chain state `READINESS-CHAIN: BLOCKED-L5` (was BLOCKED-L4).
- Disk (volatile, snapshot-only): re-measure live before any
  build/fetch decision. This lane inventory snapshot:
  `DF_FREE 8991444992`, margin `+1549524992` vs 7441920000 — snapshot
  only, after concurrent sibling cleanup activity. Not asserted by
  the harness (printed only).

## 4. Harness / seed / logs

- `scripts/test-release9.py` (stdlib only, `nice -n 10`, ≤60s): summary
  tokens (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token,
  `STILL-BLOCKED: 4`, `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`,
  `DEVICE-SNAPSHOT-BLOCKED: 2`, `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `UNCHANGED: 7`, `BLOCKER-REFINED: 1`), gate rows G1–G7 sequential with
  per-row delta and verdict counts derived from the §1 table and matched
  to the summary tokens, verbatim RELEASE8 evidence and blocker tokens
  per gate, `v0.2.0-alpha-absent` tag token, inventory HEAD token
  `8cd976b6dcdb02047c42cb3d1fbf5422646d4262`, FD12SPEC4 tokens
  (`TOKENS-RECONCILED: 17`, SR tokens incl. `SR1 Write-through.`,
  `SR2 Path canonicalization`, `SR3 Name/commit split`,
  `SR4 Symlink fragility.`, `SR5 Wrapper/`..` resolution.`,
  `SR6 `.git` via symlink.`), STATUS8 sibling tokens, R09FD4
  snapshot-or-absent wording with `BUILD_RC=0` tail token and log
  size 1933271 / `growing=False` tokens, the CHAIN token as found
  (`READINESS-CHAIN: BLOCKED-L5` plus the five L1–L5 tokens in §2, L2
  token `CHAIN-L2-GENFW-BINARY=PRESENT` 335784B and
  L4 token `CHAIN-L4-R09-RETRY=PRESENT-BUILD` as found), and live
  rechecks (feeds listdir count 2 + symlink `readlink=mu_basecore-89034cbb`,
  HEAD via expected, board sha, GenFw bin PRESENT via expected path with
  `bin` listdir + size 335784 + exec + ELF magic, wrapper 43 B, GenFds
  PRESENT-VIA-SYMLINK via expected path, L4 r09rev PRESENT in `out/`
  listdir + `BUILD_RC=0` in ≤512KB tail (size/mtime double-read printed,
  growing status printed not asserted), L5 no fd12-named out file, tag
  list `v0.1.0-alpha` only; DF printed snapshot-only, not asserted).
- Seed `--seed`: copies this audit to `tmp/phase-release9/`, flips the
  L4 token (`CHAIN-L4-R09-RETRY=PRESENT-BUILD` →
  `=ABSENT-BUILD`, all occurrences) in the tmp copy; seeded verify
  must FAIL rc1; production audit untouched (sha256 before/after);
  seed copy removed by the harness.
- Cleanup: `tmp/phase-release9/` removed, verified absent. Logs:
  `logs/phase-release9-*.log`.

Deliverables only: this audit, `scripts/test-release9.py`,
`logs/phase-release9-*.log`. No tag created, nothing pushed.
