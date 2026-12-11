# STATUS2-AUDIT — status delta since STATUS1 (report only)

Lane STATUS2. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits only).
Scratch ONLY `tmp/phase-status2/` (seed copy, removed at end, verified
absent). Git read-only (`rev-parse`/`ls-remote`/`tag`) only.
Logs: `logs/phase-status2-*.log`. Harness: `scripts/test-status2.py`.

Inventory snapshot `logs/phase-status2-inventory.log`, checked
2026-12-12T01:15:46+02:00 this lane. Values are that snapshot, not a live
claim after it; concurrent sibling lanes moved HEAD twice during this
lane (`d857df4` → `3d7d7c9` → `d2aefdd`) and disk readings fluctuated.

CLAIMS: 12
CHANGED: 6
UNCHANGED: 6

## Delta table (STATUS1 claim → current evidence token → verdict)

| # | STATUS1-era claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `d857df4`, full `d857df486d82f6c7fa3ccec4c6ffbb844a864b5d` (`STATUS1-AUDIT.md`) | HEAD short `d2aefdd`, full `d2aefdd9ccdcb85524cfb731084e32aa1ff74e0f` (inventory log; PUSH71 bundle landed mid-lane) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1` (`STATUS1-AUDIT.md`) | `git tag -l 'v*' = v0.1.0-alpha`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS1-AUDIT.md`) | `ls-remote origin HEAD = d2aefdd9ccdcb85524cfb731084e32aa1ff74e0f HEAD` == local HEAD (inventory log) | UNCHANGED |
| C4 | Photo outstanding: "**Next step on a hang: photograph the frozen ASSERT screen**", "photo needed before any boot11/boot12 flash" (`STATUS1-AUDIT.md` §1) | Still outstanding: `RELEASE3-AUDIT.md` G1 "BLOCKED — No photo received/transcribed, outcome class unrecorded"; no named audit read this lane records a received photo (GUIDE26/27/28 are gate-text edits, no device session) | UNCHANGED |
| C5 | Feed basis blocked: no unambiguous a71 device token, fetch not attempted (`FEEDRESTORE2` via `STATUS1-AUDIT.md` §2) | Basis changed: `FEEDTOML2_VERDICT=DEVICE-INDEPENDENT-FEED`; `FEEDWEB4_VERDICT=SWEET-REPO-FOUND`, `https://github.com/CrackerCat/UniXNU-sweet`; sweet DIR present at inventory (see §Feed) | CHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` ABSENT (`STATUS1-AUDIT.md` §2) | Still absent: `FEEDRESTORE3-AUDIT.md` "feed dir token as found: `mu_basecore-8f10084c` ABSENT after attempt"; inventory log `ABSENT` | UNCHANGED |
| C7 | Disk `DF_FREE 8024834048`, margin `582914048` (`STATUS1-AUDIT.md` §2) | Post-reclaim `9429254144` (`TMPRM1-AUDIT.md`: "Free after delete: 9429254144"); live inventory `8997023744` volatile (see §Disk) | CHANGED |
| C8 | Flash gates missing near commands: SAFETY1 11 ambiguities A-1..A-11, `AMBIGUOUS: 18`, `CONTRADICTION: 0` (`SAFETY1-AUDIT.md`) | Gate lines added: GUIDE26 `4 gate lines inserted` in TEST-GUIDE.md (A-1..A-3, A-11); GUIDE27 `7 gate lines added` in BISECT-PROTOCOL.md (A-4..A-7) | CHANGED |
| C9 | PHONE-READY.md missing FLASHDRY U1–U8 (`FLASHDRY-AUDIT.md`: USER-GAP rows 8) | Closed: GUIDE28 `U-gaps closed (8/8)` in PHONE-READY.md (49 → 52 lines) | CHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`FLASHDRY-AUDIT.md` GAP rows) | Still absent: GUIDE28 §G-gaps "report only — no edits outside PHONE-READY", G1/G2/G3 "Not added" | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, no `v0.2.0-alpha` tag (`STATUS1-AUDIT.md` §2, RELEASE2 snapshot) | Same counts in RELEASE3: `PASS: 0 BLOCKED: 7`; derived split host-only 5 / device 2 (see §Release gates); tag list still `v0.1.0-alpha` only | UNCHANGED |
| C12 | `FETCH_ATTEMPT=0` (`FEEDRESTORE2` via `STATUS1-AUDIT.md` §2) | `FETCH_ATTEMPT=1`, `FETCH_RC=1`, `FEEDRESTORE3_VERDICT=STOP-FETCH-RC1` (one attempt, failed before edk2 fetch; see §Feed) | CHANGED |

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `d2aefdd`; HEAD full
  `d2aefdd9ccdcb85524cfb731084e32aa1ff74e0f` (inventory log). STATUS1
  snapshot was `d857df4`; intermediate `3d7d7c9` was also observed live
  mid-lane. Commit `d2aefdd` message: "work: pitparse5, feedweb3/4,
  safety1, flashdry, status/release2, diskguard/tmpimage, feedtoml2,
  push70 record" — i.e. the PUSH71 push bundle.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag created by any lane read this lane.
- Remote match: `git ls-remote origin HEAD` == local HEAD full SHA at
  inventory.
- `PUSH71-AUDIT.md`: ABSENT at inventory. State only: PUSH71 in flight /
  just landed — `logs/phase-push71-pre.log` (`HEAD=3d7d7c9...`) and
  `logs/phase-push71-staged.log` (28 files staged) present; its bundle
  commit is HEAD `d2aefdd` above. Post-inventory (cleanup check):
  `PUSH71-AUDIT.md` landed, HEAD still `d2aefdd`.

## Device

- Photo still outstanding (C4). RELEASE3 G1 remains the gate: exact
  unblock evidence "Photo file + full transcription report (all visible
  lines, last line first); class letter recorded", owner device-session.
- FLASHDRY 11-step sequence unchanged as the flash-session spec:
  "Steps found: 11", steps 1–3 prerequisites, then detect → print-pit
  (same session) → pit-parse → BOOT-size ≤ gate → flash --BOOT bisect
  img → boot → photo intake. GUIDE28 closed the PHONE-READY wording
  gaps (C9) but executed no flash; no device boot claimed this lane.

## Feed path

Sequence since STATUS1 stop:

1. STATUS1 basis: `FEEDRESTORE2_VERDICT=STOP-NEGATIVE-NO-A71-DEVICE-TOKEN-FETCH-NOT-ATTEMPTED`,
   `FETCH_ATTEMPT=0`, feed dir `mu_basecore-8f10084c` FEED_ABSENT.
2. `FEEDTOML2-AUDIT.md`: `FEEDTOML2_VERDICT=DEVICE-INDEPENDENT-FEED` —
   mu_basecore pin keyed by git+commit (`sha1(...)[:8] = 8f10084c`,
   commit `cfb93724a06ff86ff5ba971413368a7809ee42a5`); `-D DIR` needs
   only `<DIR>/board.toml`; qualifier: sweet-repo `feeds.toml`/`local.toml`
   `('refer', 'edk2')` override must be pre-gate checked.
3. `FEEDWEB4-AUDIT.md`: `FEEDWEB4_VERDICT=SWEET-REPO-FOUND` —
   `repository = "CrackerCat/UniXNU-sweet"` (devices.toml L5115), repo
   `https://github.com/CrackerCat/UniXNU-sweet` PRESENT, root
   `board.toml` PRESENT (F2), root `feeds.toml` ABSENT (F1 listing + F3
   404). Spec only: FEEDRESTORE4 clone to `/home/signalss/a71/UniXNU-sweet`,
   then `./unixnu fetch -D ../UniXNU-sweet`, 4 pre-gates (target absent
   recheck, post-clone board.toml, post-clone feeds override recheck,
   clone HEAD vs catalog revision `d3dd6fdf9e889f08b2564d92f7fef5b5c913263e`).
4. `FEEDRESTORE3-AUDIT.md` (PRESENT at inventory): one attempt with
   clone-local `examples/device` (NOT sweet), `FETCH_ATTEMPT=1`,
   `FETCH_RC=1`, `FEEDRESTORE3_VERDICT=STOP-FETCH-RC1` — failed on SoC
   placeholder `REQUIRED_SOC_COMMIT` before the edk2/mu_basecore fetch;
   feed dir still ABSENT; MODE-A Gate 3A still unverified.
5. `FEEDRESTORE4-AUDIT.md`: ABSENT at inventory (heavy lane in flight —
   state only). At inventory `/home/signalss/a71/UniXNU-sweet` is a
   present DIR (absent at FEEDWEB4 check; present at this lane's first
   recheck minutes before inventory) and feed dir
   `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` remains
   ABSENT. Post-inventory (cleanup check, state only):
   `FEEDRESTORE4-AUDIT.md` landed with
   `FEEDRESTORE4_VERDICT=PIN-MISMATCH`, `FETCH_RC=0`, `CLONE_RC=0`;
   feed dir `mu_basecore-8f10084c` still absent at cleanup check
   (pin mismatch — fetched dir is not the expected pin dir). No
   MODE-A/restored claim made here; see that audit.

Net feed state: fetch basis unblocked (sweet + device-independent pin),
feed itself still not restored.

## Disk

- STATUS1 token: `DF_FREE 8024834048` (gate `7441920000`, margin
  `582914048`).
- `TMPRM1-AUDIT.md`: deleted stale scratch `tmp/phase-image`
  (540104008 B, verdict `STALE-RESIDUE`); free before 8889135104,
  **free after 9429254144**, delta 540119040. Token `9429254144` is the
  post-reclaim number carried by the harness.
- Live at inventory: `8997023744` (2026-12-12T01:15:46+02:00). Readings
  minutes earlier this lane ranged higher and fell during inventory —
  concurrent FEEDRESTORE4 activity on the same filesystem. Volatile;
  not STATUS2 consumption. `tmp/phase-image` ABSENT at inventory
  (deletion kept). Cleanup check minutes later: `7957807104`
  (`logs/phase-status2-cleanup.log`), after the FEEDRESTORE4 fetch.

## Docs (gate lines + phone gaps)

- `GUIDE26-AUDIT.md` (PRESENT at inventory; absent at GUIDE27 edit
  time): TEST-GUIDE.md 639 → 643 lines, `4 gate lines inserted`
  covering 5 `heimdall flash --BOOT` lines (negated boot10/11 generic
  gate + A-1 bisect / A-2 pristine / A-3 boot12 per-image gates);
  A-11 `dd` shorthand expanded. Note: `test-safety1.py` rc1 post-edit
  per GUIDE26 — 6 census/ambiguity-count fails only, no prohibition
  failure; SAFETY1 census is now stale (not re-audited this lane).
- `GUIDE27-AUDIT.md` (PRESENT): BISECT-PROTOCOL.md 532 → 539 lines,
  `7 gate lines added`, one above each of 7 flash lines (A-4..A-7
  executable + 2 descriptive generic). SAFETY1 baseline quoted there:
  `SAFE-CONSISTENT: 155 / AMBIGUOUS: 18 / CONTRADICTION: 0`.
- `GUIDE28-AUDIT.md` (PRESENT at inventory; landed mid-lane):
  PHONE-READY.md 49 → 52 lines, `U-gaps closed (8/8)` — U6 recovery
  alt-entry, U7+U1 tool+sha verify, U4 same-session, U2+U3 pit-parse
  rc2 fallback + success token, U8 gate before flash bullet, U5
  transcribe+classify. G1–G3 intentionally untouched (C10).
- Remaining explicitly untouched per GUIDE26 §out-of-scope: STOCK-READY
  A-9/A-10 (no gate added there by GUIDE26/27/28). No recount of
  SAFETY1 ambiguities claimed this lane.

## Release gates

`RELEASE3-AUDIT.md` (PRESENT, snapshot HEAD `d857df4` inside it):

- `GATE-CRITERIA: 7`
- `PASS: 0 BLOCKED: 7`
- Host-only closable: 5 — G2, G3, G5, G6, G7
  (`Host-only closable: 5 — G2 (build-lane), G3 (build-lane), G5 (doc-lane), G6 (build-lane), G7 (doc-lane)`)
- Device/photo-dependent: 2 — G1, G4
- `FORM-UNSPECIFIED-IN-GATE` count: 0

Counts unchanged from STATUS1's RELEASE2 snapshot (C11); only the
host/device split derivation is new in RELEASE3.

## Harness / seed / cleanup

- `scripts/test-status2.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD snapshot `d2aefdd` + full SHA, tag target `e5b8ea1`,
  disk token `9429254144`, sweet repo URL
  `https://github.com/CrackerCat/UniXNU-sweet`, feed verdict tokens,
  gate-line tokens GUIDE26/27/28, RELEASE3 counts, delta counts
  `CLAIMS: 12` / `CHANGED: 6` / `UNCHANGED: 6`), named-source tokens
  per source file above, and the ≤200KB size guard per named source
  (oversize ⇒ size recorded + skip-with-token, token check skipped).
- Seed `--seed`: copies this audit to `tmp/phase-status2/seed-audit.md`,
  flips disk token `9429254144` -> `9429254145` (all occurrences in the
  copy); seeded verify must FAIL rc1; production audit untouched; seed
  copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status2/` removed at lane end, verified absent.
  Logs: `logs/phase-status2-*.log`.
  Deliverables only: `STATUS2-AUDIT.md`, `scripts/test-status2.py`,
  `logs/phase-status2-*.log`.
