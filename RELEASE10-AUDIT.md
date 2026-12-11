# RELEASE10-AUDIT — v0.2.0-alpha gate-state delta since RELEASE9 (report only)

Lane RELEASE10. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s);
git read-only (`rev-parse`/`ls-remote`/`tag -l`) only. Scratch only
`tmp/phase-release10/` (deleted at end, verified absent). Logs
`logs/phase-release10-*.log`. Harness `scripts/test-release10.py`.
Sources read: `RELEASE9-AUDIT.md` (sibling snapshot-or-absent: ABSENT
at this lane's first check, PRESENT at inventory snapshot — carries
`PASS: 0 BLOCKED: 7`, G1–G7 UNCHANGED since RELEASE8, chain
`READINESS-CHAIN: BLOCKED-L5`, L4 PRESENT-BUILD on live img+tail
tokens only, L5 ABSENT-PASS), `R09FD4-AUDIT.md` (PASS tokens: img sha
`10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`,
FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`,
descriptor count 87 both methods), sibling `FD12BUILD-AUDIT.md`
snapshot-or-absent (L5 in flight, §0), sibling `STATUS9-AUDIT.md`
snapshot-or-absent (ABSENT at inventory, PRESENT at final recheck,
§0), sibling `GUIDE35-AUDIT.md` snapshot-or-absent (ABSENT at
inventory, PRESENT at final recheck, §0).

Gate delta rule this lane: RELEASE9 verdict quoted per gate, then
current evidence checked in the same evidence form as
`RELEASE9-AUDIT.md` §1, then `CHANGED`/`UNCHANGED` on the verdict.
A refined blocker under an unchanged verdict is recorded in its own
token column and counted separately, not as a verdict change. G3
expected blocker-refined: L4 `PRESENT-BUILD` (r09rev) is now backed
by the full `R09FD4-AUDIT.md` PASS (not live tokens only as in
RELEASE9), while L5 FD12 canonical is pending `FD12BUILD`
(`CHAIN-L5-FD12=ABSENT-PASS` as found, `FD12BUILD-AUDIT.md` ABSENT
snapshot). G3 gate PASS only if the RELEASE evidence form (build log
+ sha256sum of FD12 FD and packed img) is met by an `FD12BUILD`
audit; it is not met (no such audit, no FD12-named out file), so G3
stays blocked with exact token `EVIDENCE-FORM-UNPRODUCIBLE-HERE`.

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
CHAIN-STATE-CHANGED: 0

No tag was created and nothing was pushed (report only). No build,
patch, doc edit, symlink, board edit, GenFw production, or sweep was
created or fabricated this lane (the R09FD4 build itself is a sibling
lane's work, observed read-only here).

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release10-inventory.log`, checked
2026-12-12T01:36:43+02:00 this lane. Values are those snapshots, not
a live claim after them; HEAD and sibling state may move again
(RELEASE9 flipped ABSENT→PRESENT mid-lane this lane, see below;
STATUS9/GUIDE35 flipped ABSENT→PRESENT at final recheck this lane;
FD12BUILD still absent at final recheck).

| Input | Snapshot state this lane |
|---|---|
| HEAD | `61f97bdb203a8fbcf61cbb2268f463f811d12f4b` (`git rev-parse HEAD`, inventory log); remote HEAD matched (`git ls-remote origin HEAD`, inventory log) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log); `v0.2.0-alpha ABSENT` — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE9-AUDIT.md` sibling | ABSENT at this lane's first check, PRESENT at inventory snapshot (mid-lane flip, snapshot-or-absent) — carries `PASS: 0 BLOCKED: 7`, G1–G7 UNCHANGED since RELEASE8, chain `READINESS-CHAIN: BLOCKED-L5` with L1 PRESENT-SYMLINK, L2 PRESENT 335784B, L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD, L5 ABSENT-PASS; its own R09FD4 evidence was live tokens only (img listdir + ≤512KB tail `BUILD_RC=0`, audit mid-lane flip, no build-log scan) |
| `R09FD4-AUDIT.md` | PRESENT at inventory snapshot — PASS tokens: FD 3145728 B sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods (source 87, FD parse 87), Heap 2/1, packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` (inventory log live sha matches) |
| `FD12BUILD-AUDIT.md` sibling | ABSENT at inventory snapshot and at recheck this lane (snapshot-or-absent: L5 in flight) — no FD12BUILD audit outcome claimed; no FD12-named out file, `logs/*fd12*` spec-lane logs only (inventory log) |
| `STATUS9-AUDIT.md` sibling | ABSENT at inventory snapshot, PRESENT at final recheck this lane (mid-lane flip, snapshot-or-absent) — `CLAIMS: 13` (its own STATUS8 delta inline counts, not gate counts), C13 L4 PRESENT-BUILD with R09FD4 PASS tokens img `10cd638f…` / FD `36a8fc07…` / desc 87, L5 pending FD12BUILD (`Mu-a71-boot12-fd12.img` ABSENT, `boot12-fd12-absent`), chain successor `READINESS-CHAIN: BLOCKED-L5`; carries release gates `PASS: 0 BLOCKED: 7` |
| `GUIDE35-AUDIT.md` sibling | ABSENT at inventory snapshot, PRESENT at final recheck this lane (mid-lane flip, snapshot-or-absent) — r09rev PASS doc fold-in SPEC only (report only, NO doc edits): spec replacements for OUTCOME/BISECT/TEST-GUIDE/PHOTO-INTAKE not executed this lane, guides live counts below unchanged; fold-in spec is not an edited-guide gate form |
| Feeds listdir (live) | `/home/signalss/a71/UniXNU/out/feeds` listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` count 2 (inventory log); readlink token `readlink=mu_basecore-89034cbb` |
| Board live | `/home/signalss/a71/UniXNU-sweet/board.toml` size 972, sha256 `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191`; `schema_version = 2` count 0 (reverted schema1) |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps at lines 179–243, `windows-acpi` … `dwc3-host` (inventory log); fd12 count 0 |
| `patches/` | PRESENT — 54 `*.patch` files listed in inventory log; fd12-named patches none |
| `out/` FD/img | PRESENT — `SILICIUM_UEFI-windows11.fd` 3145728 B (FD11 class), `Mu-a71-boot12.img` 1564672 B (FD11 repack, not FD12), `out/Mu-a71-boot-r09rev.img` PRESENT 1564672 B (see R09FD4 row), boot12-fd12 img listdir: no fd12-named out file (`Mu-a71-boot12.img` only boot12 hit, no `*fd12*` name) (inventory log listdir) |
| Guides | PRESENT — `TEST-GUIDE.md` splitlines 651, `BISECT-PROTOCOL.md` splitlines 542 at snapshot (inventory log) |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` present (`HARNSWEEP-AUDIT.md`: 117 pass / 70 fail / 11 skip / 187 run / 198 glob, elapsed 803.2s) |

## 1. Gate delta table G1–G7 — RELEASE9 verdict vs current evidence (same forms)

Verdicts: `CLOSED-EVIDENCE-PRESENT` / `STILL-BLOCKED` /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` / `BLOCKED-SNAPSHOT` (device gates).
Delta is on the verdict against RELEASE9; a refined blocker token under
an unchanged verdict does not count as `CHANGED`.

| Gate | RELEASE9 verdict (quote) | Current evidence check (RELEASE9 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | `BLOCKED-SNAPSHOT` | RELEASE9 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read; STATUS8 C4 carries the same outstanding photo state | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G2 | `STILL-BLOCKED` | RELEASE9 form: `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical steps still line 179 `apply_patch windows-acpi` … line 243 `apply_patch dwc3-host` (inventory log); 54 patches, none fd12-named; carried blocker: No hang-fix patch landed in canonical script. No patch/step/diff in the canonical script | UNCHANGED | none | STILL-BLOCKED |
| G3 | `EVIDENCE-FORM-UNPRODUCIBLE-HERE` | RELEASE9 form: Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+. No FD12-named out file; `SILICIUM_UEFI-windows11.fd` 3145728 B is FD11 class and `Mu-a71-boot12.img` is the FD11 canonical repack NOT a hang-fix; `logs/*fd12*` are spec-lane logs only, no FD12 build log. `FD12BUILD-AUDIT.md` ABSENT snapshot-or-absent (L5 in flight), so this gate PASS only if RELEASE evidence form met by FD12BUILD audit — not met, still blocked with exact token `EVIDENCE-FORM-UNPRODUCIBLE-HERE`. Prerequisite chain §2: L1 PRESENT-SYMLINK, L2 PRESENT 335784B, L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD (r09rev, §2), L5 ABSENT-PASS next — G3 stays blocked until FD12 PASS evidence; form still needs an FD12 canonical build execution, forbidden by this lane caps (NO builds) | UNCHANGED | REFINED: L4 `PRESENT-BUILD` now audit-backed by full `R09FD4-AUDIT.md` PASS tokens (img `10cd638f…`, FD `36a8fc07…`, desc 87) vs RELEASE9 live-tokens-only; L5 FD12 canonical pending FD12BUILD (`CHAIN-L5-FD12=ABSENT-PASS` as found); chain stays `BLOCKED-L5` | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | `BLOCKED-SNAPSHOT` | RELEASE9 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress line; no device session recorded in sources read | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G5 | `STILL-BLOCKED` | RELEASE9 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). `FD12+` count 0 in both guides (inventory log); `TEST-GUIDE.md` FD12 count 0; `BISECT-PROTOCOL.md` FD12 tokens are FD12-MM split-spec names only, no built FD12 sha/size/order token; `GUIDE35-AUDIT.md` PRESENT at final recheck is a fold-in SPEC only (NO doc edits executed), so no edited-guide form met. Missing artifact unchanged: edited guides carrying new FD12+ sha/size/order wording + harness-pass tokens | UNCHANGED | none | STILL-BLOCKED |
| G6 | `STILL-BLOCKED` | RELEASE9 form: Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time sweep rc log and no baseline-vs-new delta note found in sources read. Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none | STILL-BLOCKED |
| G7 | `STILL-BLOCKED` | RELEASE9 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites `STOCKAP-AUDIT.md` (count 0 both, inventory log), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both) nor `_meta_OS13` (count 0 both); both guides state absent-AP wording (TEST-GUIDE `stock AP is absent` count 1; BISECT-PROTOCOL `stock AP is absent` count 1). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides | UNCHANGED | none | STILL-BLOCKED |

## 2. G3 build-prerequisite chain L1–L5 (live-token check)

Tokens from audits + live checks this lane (no new builds, no fetch,
no GenFw production run this lane; sibling builds observed read-only).
Live check: expected-name `mu_basecore-8f10084c` symlink,
`bin/GenFw` stat via expected path (`bin` listdir), GenFds presence
via expected path, `out/Mu-a71-boot-r09rev.img` stat, boot12/fd12 img
listdir. Old state quoted: RELEASE9 chain `READINESS-CHAIN: BLOCKED-L5`
with L1 PRESENT-SYMLINK, L2 PRESENT 335784B, L3 PRESENT-VIA-SYMLINK,
L4 PRESENT-BUILD, L5 ABSENT-PASS. This lane's live tokens below are the
2026-12-12T01:36:43+02:00 inventory values (inventory log).

| Link | State token | Audit + live evidence |
|---|---|---|
| L1 feed name (expected path) | `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK` | Live: `mu_basecore-8f10084c` in feeds listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, `lexists=True`, `islink=True`, `readlink=mu_basecore-89034cbb`, resolves `isdir=True` (inventory log). HEAD via expected path == `cfb93724a06ff86ff5ba971413368a7809ee42a5` (`.git/HEAD` read via expected path, inventory log). Symlink only — no real `8f10084c` dir fetched |
| L2 GenFw binary | `CHAIN-L2-GENFW-BINARY=PRESENT` | Live via expected path: `bin/GenFw` PRESENT (`lexists=True`, 335784 B, exec=True, magic `7f454c46` ELF, sha256 `eeda65d8ec6396a04e6a6f1c8f59003e3b9a6ca52226e45ed69b5b4e46dff958`, inventory log); `bin` listdir 13 names (BrotliCompress, DevicePath, EfiRom, GenCrc32, GenFfs, GenFv, GenFw, GenSec, GenStm, LzmaCompress, TianoCompress, VfrCompile, VolInfo). Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` 43 B also present via expected (inventory log). Token as found this lane: PRESENT 335784 |
| L3 GenFds at expected path | `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK` | Live via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B, `Section.py` PRESENT 6664 B (inventory log). Same found tree through the symlink, not a real-dir fetch |
| L4 R09 retry | `CHAIN-L4-R09-RETRY=PRESENT-BUILD` | Live stat: `out/Mu-a71-boot-r09rev.img` PRESENT size 1564672 B, sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` matches `R09FD4-AUDIT.md` PASS token (inventory log); `R09FD4-AUDIT.md` PRESENT — BUILD PASS rc0, FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods. Token as found this lane: PRESENT-BUILD (same token as RELEASE9, now audit-backed vs RELEASE9 live-tokens-only) |
| L5 FD12 build (log + sha) | `CHAIN-L5-FD12=ABSENT-PASS` | Live boot12-fd12 img listdir: `out/` contains `Mu-a71-boot12.img` (FD11 repack) but no fd12-named out file, `Mu-a71-boot12-fd12.img` ABSENT (`boot12-fd12-absent`, STATUS9 token agrees); no FD12 build log (`logs/*fd12*` spec-lane logs only, inventory log); `FD12BUILD-AUDIT.md` ABSENT snapshot-or-absent (L5 in flight). Token as found this lane: ABSENT-PASS — L5 FD12 canonical pending FD12BUILD |

Chain state: was `READINESS-CHAIN: BLOCKED-L5`, still
`READINESS-CHAIN: BLOCKED-L5` — L1 name resolves by symlink, L2 GenFw
binary PRESENT 335784B, L3 content reachable at the expected path
through that symlink; L4 R09 retry PRESENT-BUILD (r09rev img present,
now backed by full `R09FD4-AUDIT.md` PASS tokens img `10cd638f…` / FD
`36a8fc07…` / desc 87); L5 FD12 build ABSENT-PASS is still the next
blocker, pending FD12BUILD. G3 verdict unchanged (FD12 build-log/sha
form still missing, builds forbidden this lane); the G3 blocker-token
refinement is the single refinement since RELEASE9 — counted under
`BLOCKER-REFINED: 1`, not under gate `CHANGED`, and the chain state
itself is unchanged since RELEASE9 (`CHAIN-STATE-CHANGED: 0`).

## 3. Counts

- `GATE-CRITERIA: 7`
- `HOST-GATES-CHECKED: 5` — G2, G3, G5, G6, G7
- `CLOSED-EVIDENCE-PRESENT: 0` — closed-count token as found
- `STILL-BLOCKED: 4` — G2, G5, G6, G7 (exact missing artifacts in §1)
- `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` — G3 (FD12 build-log/sha256sum
  form needs an FD12 canonical build via FD12BUILD; caps forbid
  builds this lane, L5 pending)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- `CHANGED: 0` — no gate verdict changed since RELEASE9
- `UNCHANGED: 7` — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- `BLOCKER-REFINED: 1` — G3 only: L4 `PRESENT-BUILD` token unchanged
  but now audit-backed by full `R09FD4-AUDIT.md` PASS (img
  `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`,
  FD `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`,
  descriptor count 87) vs RELEASE9 live-tokens-only evidence; L5 FD12
  canonical pending FD12BUILD (`CHAIN-L5-FD12=ABSENT-PASS` as found).
  Verdict unchanged, hence not counted under CHANGED. STATUS9 PRESENT
  at final recheck confirms the same L4/L5 tokens (no separate
  refinement); GUIDE35 PRESENT is spec-only (no doc edits), folds none.
- Tag state: `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log);
  `v0.2.0-alpha ABSENT` — `v0.2.0-alpha-absent` confirmed. No tag
  created, nothing pushed (report only).
- G3 chain: `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK`,
  `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK`,
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD`, `CHAIN-L5-FD12=ABSENT-PASS`;
  chain state `READINESS-CHAIN: BLOCKED-L5` (unchanged since RELEASE9).
- Disk (volatile, snapshot-only): re-measure live before any
  build/fetch decision. This lane inventory snapshot:
  `DF_FREE 8616751104`, margin `+1174831104` vs 7441920000 — snapshot
  only, after concurrent sibling activity. Not asserted by the
  harness (printed only).

## 4. Harness / seed / logs

- `scripts/test-release10.py` (stdlib only, `nice -n 10`, ≤60s): summary
  tokens (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token,
  `STILL-BLOCKED: 4`, `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`,
  `DEVICE-SNAPSHOT-BLOCKED: 2`, `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `UNCHANGED: 7`, `BLOCKER-REFINED: 1`), gate rows G1–G7 sequential with
  per-row delta and verdict counts derived from the §1 table and matched
  to the summary tokens, verbatim RELEASE9 evidence and blocker tokens
  per gate, `v0.2.0-alpha-absent` tag token, inventory HEAD token
  `61f97bdb203a8fbcf61cbb2268f463f811d12f4b`, R09FD4 PASS tokens
  (img sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`,
  FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`,
  descriptor count 87 both methods), FD12BUILD/STATUS9/GUIDE35
  snapshot-or-absent wording (incl. `boot12-fd12-absent` token),
  the CHAIN token as found
  (`READINESS-CHAIN: BLOCKED-L5` plus the five L1–L5 tokens in §2, L2
  token `CHAIN-L2-GENFW-BINARY=PRESENT` 335784B,
  L4 token `CHAIN-L4-R09-RETRY=PRESENT-BUILD`, and L5 token as found
  `CHAIN-L5-FD12=ABSENT-PASS`), and live rechecks (feeds listdir count 2
  + symlink `readlink=mu_basecore-89034cbb`, HEAD via expected, board
  sha, GenFw bin PRESENT via expected path with `bin` listdir + size
  335784 + exec + ELF magic, wrapper 43 B, GenFds PRESENT-VIA-SYMLINK
  via expected path, L4 r09rev PRESENT in `out/` listdir + stat size
  1564672 + sha `10cd638f…`, L5 no fd12-named out file in boot12-fd12
  img listdir, tag list `v0.1.0-alpha` only; DF printed snapshot-only,
  not asserted).
- Seed `--seed`: copies this audit to `tmp/phase-release10/`, flips the
  L5 token as found (`CHAIN-L5-FD12=ABSENT-PASS` →
  `=PRESENT-PASS`, all occurrences) in the tmp copy; seeded verify
  must FAIL rc1; production audit untouched (sha256 before/after);
  seed copy removed by the harness.
- Cleanup: `tmp/phase-release10/` removed, verified absent. Logs:
  `logs/phase-release10-*.log`.

Deliverables only: this audit, `scripts/test-release10.py`,
`logs/phase-release10-*.log`. No tag created, nothing pushed.
