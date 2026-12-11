# RELEASE8-AUDIT — v0.2.0-alpha gate-state delta since RELEASE7 (report only)

Lane RELEASE8. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s);
git read-only (`rev-parse`/`ls-remote`/`tag -l`) only. Scratch only
`tmp/phase-release8/` (deleted at end, verified absent). Logs
`logs/phase-release8-*.log`. Harness `scripts/test-release8.py`.
Sources read: `RELEASE7-AUDIT.md` (G1–G7 UNCHANGED, chain
`READINESS-CHAIN: BLOCKED-L4`, L2 GenFw 335784B mid-lane),
`GENFW3-AUDIT.md` (make rc0, GenFw 335784B exec ELF, sentinel
unchanged), sibling `R09FD4-AUDIT.md` snapshot-or-absent (build in
flight/heavy — live tokens state only, §0), sibling
`STATUS6-AUDIT.md` snapshot-or-absent (§0).

Gate delta rule this lane: RELEASE7 verdict quoted per gate, then
current evidence checked in the same evidence form as
`RELEASE7-AUDIT.md` §1, then `CHANGED`/`UNCHANGED` on the verdict.
A refined blocker under an unchanged verdict is recorded in its own
token column and counted separately, not as a verdict change. G3
stays blocked until R09 PASS: the L4 token updates only if the
`r09rev` img is present in live `out/` evidence. At this lane's
inventory snapshot it is absent (live tokens only, sibling build in
flight), so L4 stays `ABSENT-BUILD` and the chain stays BLOCKED-L4.
`GENFW3-AUDIT.md` landing (ABSENT in the RELEASE7 snapshot, PRESENT
now) only documents the L2 PRESENT token RELEASE7 already counted
at its recheck; it is not a new blocker refinement since RELEASE7
and not a gate evidence form (no build log, patch, photo, guide
edit, sweep, or AP record).

GATE-CRITERIA: 7
HOST-GATES-CHECKED: 5
CLOSED-EVIDENCE-PRESENT: 0
STILL-BLOCKED: 4
EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1
DEVICE-SNAPSHOT-BLOCKED: 2
PASS: 0 BLOCKED: 7
CHANGED: 0
UNCHANGED: 7
BLOCKER-REFINED: 0
READINESS-CHAIN: BLOCKED-L4
CHAIN-STATE-CHANGED: 0

No tag was created and nothing was pushed (report only). No build,
patch, doc edit, symlink, board edit, GenFw production, or sweep was
created or fabricated this lane (the GENFW3 make itself is a sibling
lane's work, observed read-only here).

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release8-inventory.log`, checked
2026-12-12T01:31:36+02:00 this lane. Values are those snapshots, not
a live claim after them; HEAD and sibling build state may move again
(R09FD4 build in flight/heavy, live tokens state only below).

| Input | Snapshot state this lane |
|---|---|
| HEAD | `4d903151c80664a52c03a27ea4cd289f67d14fad` (`git rev-parse HEAD`, inventory log); remote HEAD matched (`git ls-remote origin HEAD`, inventory log) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log); `v0.2.0-alpha ABSENT` — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE7-AUDIT.md` | PRESENT — carries `PASS: 0 BLOCKED: 7`, G1–G7 UNCHANGED since RELEASE6, chain `READINESS-CHAIN: BLOCKED-L4` with L1 PRESENT-SYMLINK, L2 PRESENT 335784B at recheck, L3 PRESENT-VIA-SYMLINK, L4 ABSENT-BUILD, L5 ABSENT-PASS |
| `GENFW3-AUDIT.md` sibling | PRESENT at inventory snapshot — `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`, GenFw exec ELF magic `7f454c46`, make log tail `Finished building BaseTools C Tools with HOST_ARCH=X64`, sentinel `/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw` sha256 `2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd` unchanged (inventory sibling tokens) |
| `STATUS6-AUDIT.md` sibling | PRESENT at inventory snapshot — `CLAIMS: 12`, `CHANGED: 3`, `UNCHANGED: 9` (its own STATUS5 delta), release gates carried `PASS: 0 BLOCKED: 7`, chain `READINESS-CHAIN: BLOCKED-L4`, feeds count 2, GenFw `GENFW_SIZE=335784` |
| `R09FD4-AUDIT.md` sibling | ABSENT at inventory snapshot — snapshot-or-absent: audit not landed (build in flight/heavy); no R09 outcome claimed beyond live tokens state only: `out/Mu-a71-boot-r09rev.img` `lexists=False`, no r09-named file in `out/` listdir (inventory log); other rev imgs present (`Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r11rev.img`) are not the r09rev retry |
| Feeds listdir (live) | `/home/signalss/a71/UniXNU/out/feeds` listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` count 2 (inventory log); project `out/feeds` lexists=False (inventory log) |
| Board live | `/home/signalss/a71/UniXNU-sweet/board.toml` size 972, sha256 `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191`; `schema_version = 2` count 0 (reverted schema1) |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps at lines 179–243, `windows-acpi` … `dwc3-host` (inventory log); fd12 count 0 |
| `patches/` | PRESENT — 54 `*.patch` files listed in inventory log; fd12-named patches none |
| `out/` FD/img | PRESENT — `SILICIUM_UEFI-windows11.fd` 3145728 B (FD11 class), `Mu-a71-boot12.img` 1564672 B, `out/Mu-a71-boot-r09rev.img` lexists=False, r09-named out files none, fd12-named out files none (inventory log listdir) |
| Guides | PRESENT — `TEST-GUIDE.md` splitlines 651, `BISECT-PROTOCOL.md` splitlines 542 at snapshot (inventory log) |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` present (`HARNSWEEP-AUDIT.md`: 117 pass / 70 fail / 11 skip / 187 run / 198 glob, elapsed 803.2s) |

## 1. Gate delta table G1–G7 — RELEASE7 verdict vs current evidence (same forms)

Verdicts: `CLOSED-EVIDENCE-PRESENT` / `STILL-BLOCKED` /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` / `BLOCKED-SNAPSHOT` (device gates).
Delta is on the verdict against RELEASE7; a refined blocker token under
an unchanged verdict does not count as `CHANGED`.

| Gate | RELEASE7 verdict (quote) | Current evidence check (RELEASE7 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | `BLOCKED-SNAPSHOT` | RELEASE7 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read; STATUS6 C4 carries the same outstanding photo state | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G2 | `STILL-BLOCKED` | RELEASE7 form: `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical steps still line 179 `apply_patch windows-acpi` … line 243 `apply_patch dwc3-host` (inventory log); 54 patches, none fd12-named; carried blocker: No hang-fix patch landed in canonical script. Feed name resolves via symlink (§2 L1), but no patch/step/diff supplied by that fact | UNCHANGED | none | STILL-BLOCKED |
| G3 | `EVIDENCE-FORM-UNPRODUCIBLE-HERE` | RELEASE7 form: Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+. No FD12-named out file; `SILICIUM_UEFI-windows11.fd` 3145728 B is FD11 class and `Mu-a71-boot12.img` is the FD11 canonical repack NOT a hang-fix; `logs/*fd12*` are spec-lane logs only, no FD12 build log. Prerequisite chain §2: L1 PRESENT-SYMLINK, L2 PRESENT 335784B, L3 PRESENT-VIA-SYMLINK, L4 ABSENT-BUILD next — G3 stays blocked until R09 PASS, and producing GenFw (GENFW3 audit now PRESENT, `MAKE_RC=0`) clears only the prerequisite, not this gate: form still needs a build execution, forbidden by this lane caps (NO builds) | UNCHANGED | none — `GENFW3-AUDIT.md` now PRESENT documenting the L2 token RELEASE7 already counted; `R09FD4-AUDIT.md` ABSENT snapshot-or-absent, r09rev img absent live, so no L4 update and no new refinement since RELEASE7 | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | `BLOCKED-SNAPSHOT` | RELEASE7 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress line; no device session recorded in sources read | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G5 | `STILL-BLOCKED` | RELEASE7 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). `FD12+` count 0 in both guides (inventory log); `TEST-GUIDE.md` FD12 count 0; `BISECT-PROTOCOL.md` FD12 tokens are FD12-MM split-spec names only, no built FD12 sha/size/order token. Missing artifact unchanged: edited guides carrying new FD12+ sha/size/order wording + harness-pass tokens | UNCHANGED | none | STILL-BLOCKED |
| G6 | `STILL-BLOCKED` | RELEASE7 form: Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time sweep rc log and no baseline-vs-new delta note found in sources read. Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none | STILL-BLOCKED |
| G7 | `STILL-BLOCKED` | RELEASE7 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites `STOCKAP-AUDIT.md` (count 0 both, inventory log), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both) nor `_meta_OS13` (count 0 both); both guides state absent-AP wording (TEST-GUIDE line 450 `stock AP is absent`; BISECT-PROTOCOL line 61 `stock AP is absent`). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides | UNCHANGED | none | STILL-BLOCKED |

## 2. G3 build-prerequisite chain L1–L5 (live-token check)

Tokens from audits + live checks this lane (no new builds, no fetch,
no GenFw production run this lane; GENFW3 make observed read-only via
its audit). Live check: expected-name `mu_basecore-8f10084c`
`lexists`/resolves/readlink, `bin/GenFw` stat via expected path
(`bin` listdir), GenFds presence via expected path, L4/L5 `out/`
listdir. Old state quoted: RELEASE7 chain `READINESS-CHAIN: BLOCKED-L4`
with L1 PRESENT-SYMLINK, L2 PRESENT 335784B, L3 PRESENT-VIA-SYMLINK,
L4 ABSENT-BUILD, L5 ABSENT-PASS. This lane's live tokens below are the
2026-12-12T01:31:36+02:00 inventory values (inventory log).

| Link | State token | Audit + live evidence |
|---|---|---|
| L1 feed name (expected path) | `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK` | Live: `mu_basecore-8f10084c` in feeds listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, `lexists=True`, `islink=True`, `readlink=mu_basecore-89034cbb`, resolves `isdir=True` (inventory log). HEAD via expected path == `cfb93724a06ff86ff5ba971413368a7809ee42a5` (`.git/HEAD` read via expected path, inventory log). Symlink only — no real `8f10084c` dir fetched |
| L2 GenFw binary | `CHAIN-L2-GENFW-BINARY=PRESENT` | Live via expected path: `bin/GenFw` PRESENT (`lexists=True`, 335784 B, mode `0o100755` exec=True, magic `7f454c46` ELF, sha256 `eeda65d8ec6396a04e6a6f1c8f59003e3b9a6ca52226e45ed69b5b4e46dff958`, inventory log); `bin` listdir 13 names (BrotliCompress, DevicePath, EfiRom, GenCrc32, GenFfs, GenFv, GenFw, GenSec, GenStm, LzmaCompress, TianoCompress, VfrCompile, VolInfo). `GENFW3-AUDIT.md` now PRESENT: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` 43 B also present via expected (inventory log). Token as found this lane: PRESENT 335784 |
| L3 GenFds at expected path | `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK` | Live via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B, `Section.py` PRESENT 6664 B (inventory log). Same found tree through the symlink, not a real-dir fetch |
| L4 R09 retry | `CHAIN-L4-R09-RETRY=ABSENT-BUILD` | Live tokens state only (R09FD4 build in flight/heavy, `R09FD4-AUDIT.md` ABSENT snapshot-or-absent): `out/Mu-a71-boot-r09rev.img` `lexists=False`, no r09-named file in `out/` listdir (inventory log). Token as found this lane: ABSENT-BUILD — updated only if evidence; no evidence at snapshot, so token unchanged from RELEASE7 |
| L5 FD12 build (log + sha) | `CHAIN-L5-FD12=ABSENT-PASS` | Live: no FD12-named out file in `out/` listdir, no FD12 build log (`logs/*fd12*` spec-lane logs only, inventory log); only FD11-class `SILICIUM_UEFI-windows11.fd` 3145728 B and repack `Mu-a71-boot12.img` NOT a hang-fix |

Chain state: was `READINESS-CHAIN: BLOCKED-L4`, still
`READINESS-CHAIN: BLOCKED-L4` — L1 name resolves by symlink, L2 GenFw
binary linked by the sibling GENFW3 make (audit now PRESENT, same
335784B token), L3 content reachable at the expected path through
that symlink; L4 R09 retry ABSENT-BUILD is still the next blocker
and L4/L5 builds have not run. G3 stays blocked until R09 PASS.
No chain-state change and no new blocker refinement since RELEASE7:
the GENFW3 audit landing documents the already-counted L2 token,
and `R09FD4-AUDIT.md` ABSENT with r09rev absent live gives no L4
evidence to update.

## 3. Counts

- `GATE-CRITERIA: 7`
- `HOST-GATES-CHECKED: 5` — G2, G3, G5, G6, G7
- `CLOSED-EVIDENCE-PRESENT: 0` — closed-count token as found
- `STILL-BLOCKED: 4` — G2, G5, G6, G7 (exact missing artifacts in §1)
- `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` — G3 (build-log/sha256sum form
  needs a build; caps forbid builds this lane, and R09 PASS pending)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- `CHANGED: 0` — no gate verdict changed since RELEASE7
- `UNCHANGED: 7` — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- `BLOCKER-REFINED: 0` — no new refinement since RELEASE7: GENFW3
  audit PRESENT confirms the L2 PRESENT token RELEASE7 already
  counted; R09FD4 ABSENT / r09rev ABSENT-BUILD live gives no L4
  update. Verdicts hence unchanged, hence not counted under CHANGED.
- Tag state: `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log);
  `v0.2.0-alpha ABSENT` — `v0.2.0-alpha-absent` confirmed. No tag
  created, nothing pushed (report only).
- G3 chain: `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK`,
  `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK`,
  `CHAIN-L4-R09-RETRY=ABSENT-BUILD`, `CHAIN-L5-FD12=ABSENT-PASS`;
  chain state `READINESS-CHAIN: BLOCKED-L4` (unchanged since RELEASE7).
- Disk (volatile, snapshot-only): DISKGUARD2 recorded margins are
  volatile; re-measure live before any build/fetch decision. This
  lane inventory snapshot: `DF_FREE 9009967104`, margin `+1568047104`
  vs 7441920000 — snapshot only, after concurrent sibling activity.
  Not asserted by the harness.

## 4. Harness / seed / logs

- `scripts/test-release8.py` (stdlib only, `nice -n 10`, ≤60s): summary
  tokens (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token,
  `STILL-BLOCKED: 4`, `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`,
  `DEVICE-SNAPSHOT-BLOCKED: 2`, `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `UNCHANGED: 7`, `BLOCKER-REFINED: 0`), gate rows G1–G7 sequential with
  per-row delta and verdict counts derived from the §1 table and matched
  to the summary tokens, verbatim RELEASE7 evidence and blocker tokens
  per gate, `v0.2.0-alpha-absent` tag token, inventory HEAD token
  `4d903151c80664a52c03a27ea4cd289f67d14fad`, GENFW3 tokens
  (`GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`,
  `GENFW_SIZE=335784`, 335784 size token, `7f454c46` ELF magic,
  `Finished building BaseTools C Tools with HOST_ARCH=X64`, sentinel
  sha `2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd`),
  STATUS6 sibling tokens, R09FD4 snapshot-or-absent wording, the CHAIN
  token as found (`READINESS-CHAIN: BLOCKED-L4` plus the five L1–L5
  tokens in §2, L2 token `CHAIN-L2-GENFW-BINARY=PRESENT` 335784B and
  L4 token `CHAIN-L4-R09-RETRY=ABSENT-BUILD` as found), and live
  rechecks (feeds listdir count 2 + symlink lexists/readlink, HEAD via
  expected, board sha, GenFw bin PRESENT via expected path with `bin`
  listdir + size 335784 + exec + ELF magic, wrapper 43 B, GenFds
  PRESENT-VIA-SYMLINK via expected path, L4 r09rev absent in `out/`
  listdir, L5 no fd12-named out file, tag list `v0.1.0-alpha` only;
  DF printed snapshot-only, not asserted).
- Seed `--seed`: copies this audit to `tmp/phase-release8/`, flips the
  L4 token (`CHAIN-L4-R09-RETRY=ABSENT-BUILD` → `=PRESENT-BUILD`, all
  occurrences) in the tmp copy; seeded verify must FAIL rc1;
  production audit untouched (sha256 before/after); seed copy removed
  by the harness.
- Cleanup: `tmp/phase-release8/` removed, verified absent. Logs:
  `logs/phase-release8-*.log`.

Deliverables only: this audit, `scripts/test-release8.py`,
`logs/phase-release8-*.log`. No tag created, nothing pushed.
