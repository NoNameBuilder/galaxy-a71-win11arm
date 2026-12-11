# RELEASE5-AUDIT — v0.2.0-alpha gate-state delta since RELEASE4 (report only)

Lane RELEASE5. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s);
git read-only (`rev-parse`/`ls-remote`/`tag -l`) only. Scratch only
`tmp/phase-release5/` (deleted at end, verified absent). Logs
`logs/phase-release5-*.log`. Harness `scripts/test-release5.py`.
Sources read: `RELEASE4-AUDIT.md` (G2 STILL-BLOCKED,
G3 EVIDENCE-FORM-UNPRODUCIBLE-HERE needs-build, G5/G6/G7 STILL-BLOCKED
verbatim blockers), `RELEASE3-AUDIT.md` (evidence forms),
`FEEDHASH-AUDIT.md` (name explained + GenFw binary absent), sibling
`FEEDRESTORE5-AUDIT.md` snapshot-or-absent (§0), sibling
`GENFW2*-AUDIT.md` snapshot-or-absent (§0), sibling
`STATUS3-AUDIT.md` snapshot-or-absent (§0).

Gate delta rule this lane: RELEASE4 verdict quoted per gate, then
current evidence checked in the same evidence form as `RELEASE3-AUDIT.md`
/ `RELEASE4-AUDIT.md`, then `CHANGED`/`UNCHANGED` on the verdict.
A refined blocker under an unchanged verdict is recorded in its own
token column and counted separately, not as a verdict change.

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

No tag was created and nothing was pushed (report only). No build,
patch, doc edit, or sweep was created or fabricated this lane.

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release5-inventory.log`, checked
2026-12-12T01:21:34+02:00 this lane, rechecked 2026-12-12T01:21:47+02:00
for sibling globs. Values are that snapshot, not a live claim after it;
HEAD moved during sibling lanes (`RELEASE4-AUDIT.md` snapshot
`6e7197fe97d22d2fd2017609345b3bae710f7e97`) and concurrent sibling lanes
may move it again.

| Input | Snapshot state this lane |
|---|---|
| HEAD | `75489cfd59bcef1c8ba4b6279cdfa7fda0392e7c` (`git rev-parse HEAD`, inventory log); remote HEAD same (`git ls-remote origin HEAD`, inventory log) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log); `v0.2.0-alpha ABSENT` — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE4-AUDIT.md` | PRESENT — carries `PASS: 0 BLOCKED: 7`, host-only 5 (G2,G3,G5,G6,G7), device 2 (G1,G4); G2 STILL-BLOCKED, G3 EVIDENCE-FORM-UNPRODUCIBLE-HERE, G5/G6/G7 STILL-BLOCKED |
| `RELEASE3-AUDIT.md` | PRESENT — evidence forms per gate quoted in §1 (photo file, patch file, build log + sha256sum, photo + transcription, edited docs, sweep rc log, documented path) |
| `FEEDHASH-AUDIT.md` | PRESENT — `FEEDHASH_VERDICT=HASH-EXPLAINED`; expected `mu_basecore-8f10084c` ABSENT, found `mu_basecore-89034cbb` PRESENT at commit `cfb93724a06ff86ff5ba971413368a7809ee42a5`; `BaseTools/Source/C/bin/GenFw` ABSENT in found dir (wrapper only); schema2 full-commit input gives `8f10084c`, schema1 ref input gives `89034cbb` |
| `FEEDRESTORE5-AUDIT.md` sibling | PRESENT at snapshot — `FEEDRESTORE5_VERDICT=STOP-NEGATIVE-FETCH-RC1`, `FETCH_RC=1`, `BOARD_EDIT=1`; expected `mu_basecore-8f10084c` ABSENT after the single schema2 refetch attempt; error line `schema_version = 2 requires [board] soc_source and os_profile` |
| `GENFW2-AUDIT.md` sibling | ABSENT at first checks 01:21:34/01:21:47, PRESENT at recheck 2026-12-12T01:24:38+02:00 (landed mid-lane) — `GENFW2_VERDICT=GENFW-PRODUCIBLE-SPEC-RECORDED`; feed `BaseTools/Source/C/bin/GenFw` ABSENT now, C source + Makefiles present, documented `make` chain spec recorded but NOT executed; producing it would clear only the script gate, not the SCMDIAG class-(a) GenFds failure |
| `STATUS3-AUDIT.md` sibling | ABSENT at first checks 01:21:34/01:21:47, PRESENT at recheck 2026-12-12T01:22:57+02:00 (landed mid-lane) — inline counts CLAIMS: 12 / CHANGED: 5 / UNCHANGED: 7 on STATUS2 claims, release-gate C11 `PASS: 0 BLOCKED: 7` UNCHANGED, C4 photo outstanding, C6 feed `mu_basecore-8f10084c` ABSENT, `GENFW-BINARY-GAP` token; confirms no gate verdict change |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps at lines 179–243, `windows-acpi` … `dwc3-host` (inventory log); fd12 count 0 |
| `patches/` | PRESENT — 54 `*.patch` files listed in inventory log; fd12-named patches none |
| `out/` FD/img | PRESENT — `SILICIUM_UEFI-windows11.fd` 3145728 B (FD11 class), `Mu-a71-boot12.img` 1564672 B; fd12-named out files none (inventory log) |
| Guides | PRESENT — `TEST-GUIDE.md` splitlines 651, `BISECT-PROTOCOL.md` splitlines 542 at snapshot (inventory log) |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` present (`HARNSWEEP-AUDIT.md`: 117 pass / 70 fail / 11 skip / 187 run / 198 glob, elapsed 803.2s) |

## 1. Gate delta table G1–G7 — RELEASE4 verdict vs current evidence (same forms)

Verdicts: `CLOSED-EVIDENCE-PRESENT` / `STILL-BLOCKED` /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` / `BLOCKED-SNAPSHOT` (device gates).
Delta is on the verdict against RELEASE4; a refined blocker token under
an unchanged verdict does not count as `CHANGED`.

| Gate | RELEASE4 verdict (quote) | Current evidence check (RELEASE3 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | `BLOCKED-SNAPSHOT` | RELEASE3 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read; STATUS3 C4 photo still outstanding (§0) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G2 | `STILL-BLOCKED` | RELEASE3 form: `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical steps still line 179 `apply_patch windows-acpi` … line 243 `apply_patch dwc3-host` (inventory log); 54 patches, none fd12-named; carried blocker: No hang-fix patch landed in canonical script; feed absent blocks FD12 path | UNCHANGED | none | STILL-BLOCKED |
| G3 | `EVIDENCE-FORM-UNPRODUCIBLE-HERE` | RELEASE3 form: Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+. No FD12-named out file; `SILICIUM_UEFI-windows11.fd` 3145728 B is FD11 class and `Mu-a71-boot12.img` is the FD11 canonical repack NOT a hang-fix; `logs/*fd12*` are spec-lane logs only, no FD12 build log. Prerequisite chain §2 all ABSENT at expected path. Form needs a build execution, forbidden by this lane caps (NO builds) | UNCHANGED | REFINED: `FEEDRESTORE5_VERDICT=STOP-NEGATIVE-FETCH-RC1` | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | `BLOCKED-SNAPSHOT` | RELEASE3 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress line; no device session recorded in sources read | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G5 | `STILL-BLOCKED` | RELEASE3 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). `FD12+` count 0 in both guides (inventory log); `TEST-GUIDE.md` FD12 count 0; `BISECT-PROTOCOL.md` FD12 tokens are FD12-MM split-spec names only, no built FD12 sha/size/order token. Missing artifact unchanged: edited guides carrying new FD12+ sha/size/order wording + harness-pass tokens | UNCHANGED | none | STILL-BLOCKED |
| G6 | `STILL-BLOCKED` | RELEASE3 form: Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time sweep rc log and no baseline-vs-new delta note found. Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none | STILL-BLOCKED |
| G7 | `STILL-BLOCKED` | RELEASE3 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites `STOCKAP-AUDIT.md` (count 0 both, inventory log), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both) nor `_meta_OS13` (count 0 both); both guides state absent-AP wording (TEST-GUIDE line 450 `stock AP is absent`; BISECT-PROTOCOL line 61 `stock AP is absent`). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides | UNCHANGED | none | STILL-BLOCKED |

## 2. G3 build-prerequisite chain (feed name → GenFw binary → GenFds feed → build)

Tokens from audits only (no new builds, no fetch, no GenFw production
run this lane). Chain links are stated at the expected path the build
wiring requires (`mu_basecore-8f10084c`); found-dir-only presence is
stated separately and does not satisfy the expected-path link.

| Link | State token | Audit evidence |
|---|---|---|
| 1 feed name (expected dir) | `CHAIN-FEED-NAME=ABSENT` | `FEEDHASH-AUDIT.md`: `mu_basecore-8f10084c` ABSENT, `mu_basecore-89034cbb` PRESENT at `cfb93724a06ff86ff5ba971413368a7809ee42a5`; `FEEDRESTORE5-AUDIT.md`: expected dir ABSENT after single schema2 refetch attempt, `FETCH_RC=1` |
| 2 GenFw binary | `CHAIN-GENFW-BINARY=ABSENT` | `FEEDHASH-AUDIT.md`: `BaseTools/Source/C/bin/GenFw` ABSENT in found dir; `FEEDRESTORE5-AUDIT.md`: bin ABSENT (no `bin/` dir), wrapper `BaseTools/BinWrappers/PosixLike/GenFw` present 43 B only; `GENFW2-AUDIT.md`: `GENFW2_VERDICT=GENFW-PRODUCIBLE-SPEC-RECORDED` — spec recorded, binary still ABSENT, not produced |
| 3 GenFds feed at expected path | `CHAIN-GENFDS-AT-EXPECTED=ABSENT` | `FEEDRESTORE5-AUDIT.md`: at expected `mu_basecore-8f10084c` Gate 3A NOT satisfied (dir absent; both GenFds files absent). Found-only: `GENFDS-IN-FOUND=PRESENT` — in `mu_basecore-89034cbb`, `BaseTools/Source/Python/GenFds/FfsInfStatement.py` and `Section.py` present with emitter tokens; found-only does not pass the expected-path link |
| 4 build (FD12+ build log + sha) | `CHAIN-BUILD=ABSENT` | RELEASE4 carried + inventory log this lane: no FD12-named out file, no FD12 build log, only FD11-class `SILICIUM_UEFI-windows11.fd` 3145728 B and repack `Mu-a71-boot12.img` NOT a hang-fix |

Refined blocker under link 1 (new since RELEASE4, verdict unchanged):
`FEEDRESTORE5_VERDICT=STOP-NEGATIVE-FETCH-RC1`, `FETCH_RC=1`, error line
`schema_version = 2 requires [board] soc_source and os_profile`.
The sweet board now carries the single `schema_version = 2` line without
`soc_source`/`os_profile`, so a plain refetch in that context fails the
same way until a fuller schema2 board migration is approved (follow-up
lane decision, not taken here). This refines the RELEASE4 missing-feed
blocker; it does not open the chain.

## 3. Counts

- `GATE-CRITERIA: 7`
- `HOST-GATES-CHECKED: 5` — G2, G3, G5, G6, G7
- `CLOSED-EVIDENCE-PRESENT: 0` — closed-count token as found
- `STILL-BLOCKED: 4` — G2, G5, G6, G7 (exact missing artifacts in §1)
- `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` — G3 (build-log/sha256sum form
  needs a build; caps forbid builds this lane)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- `CHANGED: 0` — no gate verdict changed since RELEASE4
- `UNCHANGED: 7` — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- `BLOCKER-REFINED: 1` — G3 only (FEEDRESTORE5 fetch rc1 token, §2);
  verdict unchanged, hence not counted under CHANGED
- Tag state: `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log);
  `v0.2.0-alpha ABSENT` — `v0.2.0-alpha-absent` confirmed. No tag created,
  nothing pushed (report only).
- G3 chain: `CHAIN-FEED-NAME=ABSENT`, `CHAIN-GENFW-BINARY=ABSENT`,
  `CHAIN-GENFDS-AT-EXPECTED=ABSENT`, `CHAIN-BUILD=ABSENT`;
  `GENFDS-IN-FOUND=PRESENT` (found dir only).

## 4. Harness / seed / logs

- `scripts/test-release5.py` (stdlib only, `nice -n 10`, ≤60s): summary
  tokens (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token,
  `STILL-BLOCKED: 4`, `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`,
  `DEVICE-SNAPSHOT-BLOCKED: 2`, `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `UNCHANGED: 7`, `BLOCKER-REFINED: 1`), gate rows G1–G7 sequential with
  per-row delta and verdict counts derived from the §1 table and matched
  to the summary tokens, verbatim RELEASE3/RELEASE4 evidence and blocker
  tokens per gate, `v0.2.0-alpha-absent` tag token, inventory HEAD token
  `75489cfd59bcef1c8ba4b6279cdfa7fda0392e7c`, FEEDHASH tokens
  (`FEEDHASH_VERDICT=HASH-EXPLAINED`, `mu_basecore-89034cbb`,
  `mu_basecore-8f10084c` ABSENT wording, GenFw bin ABSENT),
  FEEDRESTORE5 tokens (`FEEDRESTORE5_VERDICT=STOP-NEGATIVE-FETCH-RC1`,
  `FETCH_RC=1`, `schema_version = 2 requires [board] soc_source and os_profile`),
  GENFW2/STATUS3 snapshot ABSENT wording, and the four G3 chain tokens.
- Seed `--seed`: copies this audit to `tmp/phase-release5/`, flips the
  closed-count token (`CLOSED-EVIDENCE-PRESENT: 0` → `: 1`) in the tmp
  copy; seeded verify must FAIL rc1; production audit untouched
  (sha256 before/after); seed copy removed by the harness.
- Cleanup: `tmp/phase-release5/` removed, verified absent. Logs:
  `logs/phase-release5-*.log`.

Deliverables only: this audit, `scripts/test-release5.py`,
`logs/phase-release5-*.log`. No tag created, nothing pushed.
