# RELEASE3-AUDIT — v0.2.0-alpha gates G1–G7 exact unblock evidence (delta spec, report only)

Lane RELEASE3. Report only: NO tagging, NO pushing, NO builds,
NO EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s);
git read-only only. Scratch only `tmp/phase-release3/` (deleted at end,
verified absent). Logs `logs/phase-release3-*.log`.
Harness `scripts/test-release3.py`.
Sources read: `RELEASE2-AUDIT.md` (gate recheck table, seven blocked rows),
`RELEASE-AUDIT.md` (G1–G7 criterion + evidence columns, lines 38–44),
`FEEDTOML-AUDIT.md` / `FEEDWEB3-AUDIT.md` / `STATUS1-AUDIT.md` (sibling
snapshot-or-absent only, §0).

GATE-CRITERIA: 7
PASS: 0 BLOCKED: 7

Delta only: per gate, the RELEASE2 current blocker, the exact unblock
evidence token already named in `RELEASE-AUDIT.md`/`RELEASE2-AUDIT.md`,
the owner lane type, and a dependency note only where those source docs
state one. No new artifact names, filenames, or tag/push steps invented.

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release3-inventory.log`, inventory checked
2026-12-12T01:12:04+02:00 this lane. Values are that snapshot, not a live
claim after it; concurrent sibling lanes may land mid-lane.

| Input | Snapshot state this lane |
|---|---|
| HEAD | `d857df486d82f6c7fa3ccec4c6ffbb844a864b5d` (`git rev-parse HEAD`, inventory log) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log) |
| `RELEASE-AUDIT.md` | PRESENT — 154 lines at snapshot |
| `RELEASE2-AUDIT.md` | PRESENT — 188 lines at snapshot; its summary token is carried at top of this audit |
| `FEEDTOML-AUDIT.md` sibling | PRESENT at snapshot — 337 lines, `FEEDTOML_VERDICT=A71-ABSENT`, `FETCH_ATTEMPT=0`; its `devices.toml` census snapshot in that audit: 192080 B, 5777 lines, 410 entries, `a71` name_hits=[] (4 `revision =` hash hits only). Snapshot-or-absent only; not re-censused this lane |
| `FEEDWEB3-AUDIT.md` sibling | PRESENT at snapshot — 167 lines, `FEEDWEB3_VERDICT=GENERIC-ONLY`. Snapshot-or-absent only |
| `STATUS1-AUDIT.md` sibling | ABSENT at first bounded check this lane (glob `STATUS1*` no files, before 2026-12-12T01:11:08+02:00); PRESENT at recheck 2026-12-12T01:12:11+02:00 — 165 lines, 11347 B, `# STATUS1-AUDIT — project status synthesis (report only)`. Snapshot-or-absent only; landed mid-lane, state is the recheck snapshot |

## 1. Per-gate exact unblock evidence — G1–G7

Rule per gate: gate text verbatim = `RELEASE-AUDIT.md` Criterion column;
current blocker = `RELEASE2-AUDIT.md` Reason column (1 line);
exact unblock evidence required = `RELEASE-AUDIT.md` Evidence artifact
required column verbatim, as carried in `RELEASE2-AUDIT.md` §1;
owner lane type = words only; dependency order note only if stated in
`RELEASE-AUDIT.md`/`RELEASE2-AUDIT.md`, else `UNSPECIFIED`.

### G1

- Gate text verbatim:
  > (a) Device photo text identified: full-screen photo transcribed, last line named verbatim, outcome class recorded per `BISECT-PROTOCOL.md` (A/B/C family, hex verbatim)
- Current blocker: BLOCKED — No photo received/transcribed, outcome class unrecorded
- Exact unblock evidence required:
  > Photo file + full transcription report (all visible lines, last line first); class letter recorded
- Owner lane type: device-session
- Dependency order note: Stated in `RELEASE2-AUDIT.md` §3: "Order: photo → bisect outcome → fix → rebuild FD12 → device pass → tag."; step 1 "**Photo first.**"

### G2

- Gate text verbatim:
  > (b) Fix patch landed in canonical fd-build script: patch file under `patches/` plus its `apply_patch` step in canonical `scripts/fd-build-windows11.sh` (the script that builds the FD11-class stack). A `tmp/` scratch-copy edit (MEMMAPFD/SECLOGFD pattern) does **not** count
- Current blocker: BLOCKED — No hang-fix patch landed in canonical script; feed absent blocks FD12 path
- Exact unblock evidence required:
  > `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy
- Owner lane type: build-lane
- Dependency order note: Stated in `RELEASE2-AUDIT.md` §3 steps 3–4 (fix after bisect outcome; feed restore prerequisite inside the rebuild step) and in `RELEASE-AUDIT.md` G3 ("built from the canonical script with G2 landed")

### G3

- Gate text verbatim:
  > (c) FD12+ built, sha recorded: a post-FD11 FD built from the canonical script with G2 landed, packed boot image, both shas+sizes recorded
- Current blocker: BLOCKED — No FD12+ FD/img built, no FD12+ sha recorded
- Exact unblock evidence required:
  > Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+
- Owner lane type: build-lane
- Dependency order note: Stated in `RELEASE2-AUDIT.md` §3 step 4: "**Feed restore prerequisite (before any FD12 rebuild).**"; `RELEASE-AUDIT.md` G3 states the FD is built "with G2 landed"

### G4

- Gate text verbatim:
  > (d) Device boot passes DxeCore on photo: photo shows `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` line (earliest full-GCD-pass proof per `BISECT-PROTOCOL.md` photo rule / `acpi/DXESEQ-AUDIT.md`). `MemoryProfileInit` alone is **not** a pass (outcome C priming window)
- Current blocker: BLOCKED — No DxeCore-pass photo with MemoryBaseAddress line
- Exact unblock evidence required:
  > Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded
- Owner lane type: device-session
- Dependency order note: Stated in `RELEASE2-AUDIT.md` §3 step 6 after step 5 rebuild: "**Device pass on photo.** Flash the FD12+ image only under the protocol gates for its outcome branch"

### G5

- Gate text verbatim:
  > (e) `TEST-GUIDE.md` and `BISECT-PROTOCOL.md` updated: new FD12+ sha/size/order/gate wording in both; no stale "boot11 only" or absent-AP wording contradicting the new state
- Current blocker: BLOCKED — Guides lack FD12+ wording and retain stale absent-AP wording
- Exact unblock evidence required:
  > Edited docs in tree + their harnesses pass (tokens for new sha/order present)
- Owner lane type: doc-lane
- Dependency order note: Stated in `RELEASE2-AUDIT.md` §3 step 7: "Docs, sweep, stock wording (G5/G6/G7) before tag"; `RELEASE2-AUDIT.md` G5 current evidence cites the missing input as "(G3)" — "No FD12+ sha exists to record (G3)"

### G6

- Gate text verbatim:
  > (f) Harness sweep, no-new-fails delta: full `scripts/test-*.py` sweep re-run at gate time; fail set must be a subset of the baseline fail set (no new failing harness names vs baseline)
- Current blocker: BLOCKED — Gate-time sweep + no-new-fails delta not recorded
- Exact unblock evidence required:
  > Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob (`HARNSWEEP-AUDIT.md`, drift noted)
- Owner lane type: build-lane
- Dependency order note: Stated before-tag placement only, `RELEASE2-AUDIT.md` §3 step 7 "Docs, sweep, stock wording (G5/G6/G7) before tag"; no specific predecessor gate stated for G6: UNSPECIFIED

### G7

- Gate text verbatim:
  > (g) Stock recovery path documented (STOCKAP snapshot-or-absent): exact-variant AP filename, Download Mode + stock-restore path, and the absent-AP warning stated consistently in `TEST-GUIDE.md` §recovery/`BISECT-PROTOCOL.md` Safety, citing `STOCKAP-AUDIT.md`
- Current blocker: BLOCKED — Guides unciting + stale absent/old-name; AP size+sha not recorded in guides
- Exact unblock evidence required:
  > Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead
- Owner lane type: doc-lane
- Dependency order note: Stated before-tag placement only, `RELEASE2-AUDIT.md` §3 step 7 "Docs, sweep, stock wording (G5/G6/G7) before tag"; no specific predecessor gate stated for G7: UNSPECIFIED

## 2. Summary counts (derived strictly from owner lane type column)

Derivation rule: `device-session` counts as device/photo-dependent;
`build-lane` and `doc-lane` count as host-only closable. Counts come
from the owner column in §1 only, not from dependency-note inputs.

- GATE-CRITERIA: 7
- PASS: 0 BLOCKED: 7
- Host-only closable: 5 — G2 (build-lane), G3 (build-lane), G5 (doc-lane), G6 (build-lane), G7 (doc-lane)
- Device/photo-dependent: 2 — G1 (device-session), G4 (device-session)
- FORM-UNSPECIFIED-IN-GATE gates: 0 — none; every G1–G7 evidence column in `RELEASE-AUDIT.md` names an artifact form (photo file, patch file, build log + sha256sum, photo + transcription, edited docs, sweep rc log, documented path), quoted verbatim in §1

## 3. Tag command (quoted only, NOT executed / NOT specified by this lane)

This lane specifies no tag or push steps and created no tag.
`RELEASE-AUDIT.md` §2 states verbatim, step 4:

> 4. `git tag v0.2.0-alpha` at the release-audit commit (lightweight,
>    precedent above).

Snapshot tag list (§0, inventory log): `v0.1.0-alpha` only.

## 4. Harness / seed / logs

- `scripts/test-release3.py` (stdlib only, `nice -n 10`, ≤60s): summary
  token, gate ids G1–G7 sequential sections, per-gate field labels,
  owner column sequence and derived counts (host-only 5,
  device/photo-dependent 2), verbatim gate/evidence tokens
  (`MemoryBaseAddress`, `patches/<fix>.patch`,
  `scripts/fd-build-windows11.sh`, FD12+ `3145728` class, `117/187`
  baseline, `STOCKAP-AUDIT.md`), sibling snapshot tokens
  (`FEEDTOML_VERDICT=A71-ABSENT`, `FEEDWEB3_VERDICT=GENERIC-ONLY`,
  `STATUS1-AUDIT.md` recheck PRESENT), `FORM-UNSPECIFIED-IN-GATE`
  count token, quoted `git tag v0.2.0-alpha` token.
- Seed `--seed`: copies this audit to `tmp/phase-release3/`, flips the
  summary blocked-count token (7 → 6) in the tmp copy; seeded verify
  must FAIL rc1; production audit untouched (sha256 before/after);
  seed copy removed by the harness.
- Cleanup: `tmp/phase-release3/` removed, verified absent. Logs:
  `logs/phase-release3-*.log`.

Deliverables only: this audit, `scripts/test-release3.py`,
`logs/phase-release3-*.log`. No tag created, nothing pushed.
