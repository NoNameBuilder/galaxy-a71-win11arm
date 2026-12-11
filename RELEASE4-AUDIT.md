# RELEASE4-AUDIT — v0.2.0-alpha host-only gates G2,G3,G5,G6,G7 evidence recheck (report only)

Lane RELEASE4. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s);
git read-only (`rev-parse`/`tag -l`/`ls-remote`) only. Scratch only
`tmp/phase-release4/` (deleted at end, verified absent). Logs
`logs/phase-release4-*.log`. Harness `scripts/test-release4.py`.
Sources read: `RELEASE3-AUDIT.md` (per-gate required-evidence verbatim +
owner classes; G2,G3,G5,G6,G7 host-only), `RELEASE2-AUDIT.md` (blocker
evidences), `STATUS2-AUDIT.md` (current state snapshot), sibling
`FEEDRESTORE4-AUDIT.md` snapshot-or-absent only (§0).

GATE-CRITERIA: 7
HOST-GATES-CHECKED: 5
CLOSED-EVIDENCE-PRESENT: 0
STILL-BLOCKED: 4
EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1
DEVICE-SNAPSHOT-BLOCKED: 2
PASS: 0 BLOCKED: 7

No new evidence artifacts were produced beyond this audit (plus harness
and logs): no patch, build, doc edit, or sweep was created or fabricated
this lane. Checks were read-only file/git-token reads as RELEASE3
specifies. A gate whose evidence form is a doc/log that does not exist is
verdicted STILL-BLOCKED with the RELEASE3 spec line quoted, per brief.

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release4-inventory.log`, checked
2026-12-12T01:17:56+02:00 this lane. Values are that snapshot, not a
live claim after it; HEAD moved during prior lanes (`STATUS2-AUDIT.md`
snapshot `d2aefdd…`) and concurrent sibling lanes may move it again.

| Input | Snapshot state this lane |
|---|---|
| HEAD | `6e7197fe97d22d2fd2017609345b3bae710f7e97` (`git rev-parse HEAD`, inventory log); remote HEAD same (`git ls-remote origin HEAD`, inventory log) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log); `v0.2.0-alpha` ABSENT — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE3-AUDIT.md` | PRESENT — carries `PASS: 0 BLOCKED: 7`, `Host-only closable: 5` (G2,G3,G5,G6,G7), `Device/photo-dependent: 2` (G1,G4) |
| `STATUS2-AUDIT.md` sibling | PRESENT — `PASS: 0 BLOCKED: 7` unchanged (its C11), host-only 5 / device 2 split; its HEAD snapshot was `d2aefdd9ccdcb85524cfb731084e32aa1ff74e0f` |
| `FEEDRESTORE4-AUDIT.md` sibling | PRESENT at snapshot — snapshot words only: `FEEDRESTORE4_VERDICT=PIN-MISMATCH`, `FETCH_RC=0`, `CLONE_RC=0`, expected `mu_basecore-8f10084c` ABSENT, found `mu_basecore-89034cbb` |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps at lines 179–243, `windows-acpi` … `dwc3-host` (inventory log) |
| `patches/` | PRESENT — 54 `*.patch` files listed in inventory log; none named for an FD12 hang-fix |
| `out/` FD/img | PRESENT — `SILICIUM_UEFI-windows11.fd` 3145728 B (FD11 class), `Mu-a71-boot12.img` 1564672 B; fd12-named out files: `[]` (inventory log) |
| Guides | PRESENT — `TEST-GUIDE.md` 652 lines, `BISECT-PROTOCOL.md` 540 lines at snapshot (inventory log counts) |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` 198 lines (`HARNSWEEP-AUDIT.md`: 117 pass / 70 fail / 11 skip / 187 run / 198 glob, elapsed 803.2s) |

## 1. Gate table — RELEASE3 required evidence verbatim vs evidence now

Verdicts: `CLOSED-EVIDENCE-PRESENT` (evidence found now, quoted) /
`STILL-BLOCKED` (exact missing artifact named) /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` (form needs device/build, contradicting
the host-only class, quoted). G1/G4 are device/photo gates: snapshot
verdict only.

| Gate | Owner (RELEASE3) | Required evidence (RELEASE3 verbatim) | Evidence checked now (this lane) | Verdict |
|---|---|---|---|---|
| G1 | device-session | Photo file + full transcription report (all visible lines, last line first); class letter recorded | RELEASE3 blocker carried: "No photo received/transcribed, outcome class unrecorded"; `STATUS2-AUDIT.md` C4: photo still outstanding, UNCHANGED | BLOCKED-SNAPSHOT |
| G2 | build-lane | `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy | Canonical `apply_patch` steps are the pre-FD11 stack only: line 179 `apply_patch windows-acpi` … line 243 `apply_patch dwc3-host` (inventory log); no post-photo hang-fix patch/step token found; RELEASE2 blocker carried: "No hang-fix patch landed in canonical script; feed absent blocks FD12 path" | STILL-BLOCKED |
| G3 | build-lane | Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+ | No FD12-named out file (`[]`); `SILICIUM_UEFI-windows11.fd` 3145728 B is the FD11 class and `Mu-a71-boot12.img` is the FD11 canonical repack "NOT a hang-fix" (`TEST-GUIDE.md` line 617); `logs/*fd12*` are spec-lane logs only, no FD12 build log; feed prerequisite at expected pin absent per `FEEDRESTORE4` snapshot words (§0). Form needs a build execution, which this lane's caps forbid (NO builds) — contradicts the host-only class derived from owner alone | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | device-session | Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded | RELEASE3 blocker carried: "No DxeCore-pass photo with MemoryBaseAddress line"; no device session recorded in sources read | BLOCKED-SNAPSHOT |
| G5 | doc-lane | Edited docs in tree + their harnesses pass (tokens for new sha/order present) | `FD12+` count 0 in both guides (inventory log); `TEST-GUIDE.md` `FD12` count 0; `BISECT-PROTOCOL.md` FD12 tokens are FD12-MM split-spec names, no built FD12 sha/size/order token; stale absent-AP wording remains (see G7). Missing artifact: edited `TEST-GUIDE.md` + `BISECT-PROTOCOL.md` carrying the new FD12+ sha/size/order wording + harness-pass tokens | STILL-BLOCKED |
| G6 | build-lane | Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob (`HARNSWEEP-AUDIT.md`, drift noted) | Baseline rc log PRESENT (198 lines, 117 pass / 70 fail / 11 skip) — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time sweep rc log and no baseline-vs-new delta note found in repo records checked (md grep hits are the RELEASE requirement quotes only). Missing artifact: gate-time sweep rc log (new re-run) + delta note. Not re-run here: baseline elapsed 803.2s vs this lane ≤60s cap | STILL-BLOCKED |
| G7 | doc-lane | Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead | Neither guide cites `STOCKAP-AUDIT.md` (count 0 both, inventory log), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both); both guides name the non-`_meta_OS13` AP name and state absent/not-present (`TEST-GUIDE.md` §3 lines 527–537 + lines 450–455 "not present locally yet"; `BISECT-PROTOCOL.md` Safety lines 61–68 "stock AP is absent" / "not present locally yet"). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides. Missing artifact: consistent documented path in both guides citing `STOCKAP-AUDIT.md` with AP size+sha256 recorded | STILL-BLOCKED |

## 2. Counts

- `GATE-CRITERIA: 7`
- `HOST-GATES-CHECKED: 5` — G2, G3, G5, G6, G7
- `CLOSED-EVIDENCE-PRESENT: 0` — closed-count token as found
- `STILL-BLOCKED: 4` — G2, G5, G6, G7 (exact missing artifacts in §1)
- `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` — G3 (build-log/sha256sum form
  needs a build; caps forbid builds this lane)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- Tag state: `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log);
  `v0.2.0-alpha ABSENT` — `v0.2.0-alpha-absent` confirmed. No tag created,
  nothing pushed (report only).

Owner-class note: `RELEASE3-AUDIT.md` derived host-only 5 from owner
lane type alone (build-lane/doc-lane). G3 shows the flaw in that
derivation for this lane: its quoted evidence form is a build log +
built-artifact sha256sums, producible only by running a build, not by a
host-only read. G6's form is host-producible in principle but its
baseline elapsed (803.2s) exceeds this lane's ≤60s cap, so no gate-time
re-run was attempted here; verdict rests on the missing artifact, not on
producibility doctrine.

## 3. Harness / seed / logs

- `scripts/test-release4.py` (stdlib only, `nice -n 10`, ≤60s): summary
  tokens (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token,
  `STILL-BLOCKED: 4`, `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`,
  `DEVICE-SNAPSHOT-BLOCKED: 2`, `PASS: 0 BLOCKED: 7`), gate rows G1–G7
  sequential with per-row verdict counts derived from the table and
  matched to the summary tokens, verbatim RELEASE3 evidence tokens per
  gate, `v0.2.0-alpha-absent` tag token, inventory HEAD token
  `6e7197fe97d22d2fd2017609345b3bae710f7e97`, sibling snapshot tokens
  (`FEEDRESTORE4_VERDICT=PIN-MISMATCH`, `mu_basecore-89034cbb`,
  `mu_basecore-8f10084c` ABSENT wording, STATUS2 counts).
- Seed `--seed`: copies this audit to `tmp/phase-release4/`, flips the
  closed-count token (`CLOSED-EVIDENCE-PRESENT: 0` → `: 1`) in the tmp
  copy; seeded verify must FAIL rc1; production audit untouched
  (sha256 before/after); seed copy removed by the harness.
- Cleanup: `tmp/phase-release4/` removed, verified absent. Logs:
  `logs/phase-release4-*.log`.

Deliverables only: this audit, `scripts/test-release4.py`,
`logs/phase-release4-*.log`. No tag created, nothing pushed.
