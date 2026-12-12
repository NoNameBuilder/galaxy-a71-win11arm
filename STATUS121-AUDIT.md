# STATUS121-AUDIT — status delta since STATUS120 (report only)

Lane STATUS121. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status121/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status121-*.log`. Harness: `scripts/test-status121.py`.

Inventory snapshot `logs/phase-status121-inventory.log`, snapshot
2026-12-12T06:45:55.192645+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T06:45:56.161430+02:00. STATUS120 snapshot carried was
2026-12-12T06:43:28.010887+02:00 (end 2026-12-12T06:43:28.924130+02:00).
Concurrent siblings at freeze:

- HEAD is commit `9b82943028066302ccad63b343d586807c9932da` (full
  `9b82943028066302ccad63b343d586807c9932da`, HEADshort-as-found token
  `9b829430` — token form as found `9b829430`, short token `9b82943`); parent
  `253b0e49796818e2684e4449d04b18ab2a030281` (token `253b0e49`, short
  token `253b0e4`). One commit landed since STATUS120 freeze: HEAD moved
  `253b0e49796818e2684e4449d04b18ab2a030281` -> `9b82943028066302ccad63b343d586807c9932da` (subject
  `work: push210 record, status117, release111, health137, assets124, tmpimage112`,
  12 files changed, 3086 insertions(+)).
- `STATUS120-AUDIT.md` PRESENT settled at snapshot (48714 B, 495 lines; script
  `scripts/test-status120.py` PRESENT 17293 B, logs count 5,
  `tmp/phase-status120` ABSENT = lane cleaned; absent from HEAD tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7962058752` start / `7962034176` end there.
- `RELEASE121-AUDIT.md` PRESENT in-flight at snapshot (28703 B, 164 lines; script
  `scripts/test-release121.py` PRESENT 15784 B at snapshot, logs count 2,
  `tmp/phase-release121` PRESENT at snapshot (count 1) = lane in-flight; absent from HEAD tree) —
  new sibling vs STATUS120; `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `CHAIN-STATE-CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found; folds no gate flip at snapshot.
- `acpi/HANGSYNTH110-AUDIT.md` PRESENT in-flight at snapshot (54322 B, 373 lines; script
  `scripts/test-hangsynth110.py` PRESENT 10436 B at snapshot, logs count 3,
  `tmp/phase-hangsynth110` PRESENT at snapshot (count 2) = lane in-flight; absent from HEAD tree) —
  was PRESENT in-flight at STATUS120 snapshot (53118 B, script ABSENT, logs count 1, tmp count 1), now updated in-flight; `READINESS-CHAIN: PASS-L5` there as found; folds no gate flip at snapshot.
- `STOCKREADY26-AUDIT.md` ABSENT at snapshot (audit ABSENT, script
  `scripts/test-stockready26.py` ABSENT at snapshot, logs count 0,
  `tmp/phase-stockready26` PRESENT at snapshot (empty, count 0) = lane in-flight early; absent from HEAD tree) —
  snapshot-or-absent absent; folds no gate flip at snapshot.
- `PUSH211-AUDIT.md` ABSENT at snapshot (audit ABSENT, script
  `scripts/test-push211.py` PRESENT 10929 B at snapshot, logs count 2,
  `tmp/phase-push211` PRESENT at snapshot (empty, count 0) = lane in-flight; absent from HEAD tree) —
  snapshot-or-absent absent audit at snapshot; brief-expected start token `253b0e49` —
  brief-expected for PUSH211 start, actual HEAD at snapshot `9b82943028066302ccad63b343d586807c9932da` (token `9b829430`) after one commit landed since STATUS120 (push210 bundle, C1); folds no gate flip.
- `PUSH210-AUDIT.md` PRESENT landed carried at snapshot (4446 B, 50 lines; script
  `scripts/test-push210.py` PRESENT 10638 B at snapshot, logs count 3,
  `tmp/phase-push210` ABSENT at snapshot = lane cleaned; in HEAD tree at `9b82943028066302ccad63b343d586807c9932da` bundle) —
  was PRESENT settled at STATUS120 snapshot, now landed carried; its commit `9b82943028066302ccad63b343d586807c9932da` (token `9b829430`) is HEAD; folds no gate flip.
- `RELEASE120-AUDIT.md` PRESENT settled carried at snapshot (28540 B, 163 lines; script
  `scripts/test-release120.py` PRESENT 15663 B at snapshot, logs count 5,
  `tmp/phase-release120` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  was PRESENT in-flight at STATUS120 snapshot, now settled carried; `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `CHAIN-STATE-CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found; folds no gate flip.
- `PHONEREADY24-AUDIT.md` PRESENT settled at snapshot (10027 B, 121 lines; script
  `scripts/test-phoneready24.py` PRESENT 10848 B at snapshot, logs count 7,
  `tmp/phase-phoneready24` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  was ABSENT at STATUS120 snapshot, now settled; `RUNBOOK-CURRENT`, `STALE: 0` there as found; folds no U-gap reopening.
- `acpi/HANGSYNTH109-AUDIT.md` PRESENT settled carried at snapshot (53276 B, 374 lines; script
  `scripts/test-hangsynth109.py` PRESENT 10166 B at snapshot, logs count 5,
  `tmp/phase-hangsynth109` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  `READINESS-CHAIN: PASS-L5` there as found; folds no gate flip.
- `PHONEREADY23-AUDIT.md` PRESENT settled carried at snapshot (9931 B, 119 lines; script
  `scripts/test-phoneready23.py` PRESENT 10655 B at snapshot, absent from HEAD tree) —
  `RUNBOOK-CURRENT`, `STALE: 0` there as found; folds no U-gap reopening.
- `RELEASE119-AUDIT.md` PRESENT settled carried at snapshot (27975 B, 160 lines; script
  `scripts/test-release119.py` PRESENT 15558 B at snapshot, logs count 5,
  `tmp/phase-release119` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `CHAIN-STATE-CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found.
- `STOCKREADY25-AUDIT.md` PRESENT settled carried at snapshot (11845 B, 165 lines; script
  `scripts/test-stockready25.py` PRESENT 10146 B at snapshot, logs count 5,
  `tmp/phase-stockready25` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  `RUNBOOK-CURRENT`, `STALE: 0`, `SLOT-ORDER-PROVEN` token there; folds no gate flip.
- `PITGATE21-AUDIT.md` PRESENT settled carried at snapshot (8601 B, 175 lines; script
  `scripts/test-pitgate21.py` PRESENT 7574 B at snapshot, logs count 6,
  `tmp/phase-pitgate21` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  `Flash STOP unchanged:` there as found; folds no gate flip.
- `PHOTOREC19-AUDIT.md` PRESENT settled carried at snapshot (11859 B; script
  `scripts/test-photorec19.py` PRESENT 7025 B, `tmp/phase-photorec19` ABSENT) —
  `PHOTO-CURRENT` there as found.
- `PHOTOREC22-AUDIT.md` PRESENT settled carried at snapshot (12133 B, 128 lines; script
  `scripts/test-photorec22.py` PRESENT 7033 B at snapshot, logs count 6,
  `tmp/phase-photorec22` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  `PHOTO-CURRENT` there as found, HEAD token `a978ebad7b1bcfffa6ca84c35cf84f5949951e99` there; folds no photo.
Completions after the snapshot are successor-lane rechecks, not folded.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS120 claim → current evidence token → verdict)

| # | STATUS120 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `253b0e4`, full `253b0e49796818e2684e4449d04b18ab2a030281` (HEADshort-as-found token `253b0e49`, short token `253b0e4` — token form as found `253b0e49`); parent `a978ebad7b1bcfffa6ca84c35cf84f5949951e99` (token `a978ebad`, short token `a978eba`); subject `work: push209 record, status116, release110, health136, assets123, tmpimage111`, 12 files changed, 2992 insertions(+) (`STATUS120-AUDIT.md` C1) | HEAD short `9b82943`, full `9b82943028066302ccad63b343d586807c9932da` (HEADshort-as-found token `9b829430`, short token `9b82943` — token form as found `9b829430`); parent `253b0e49796818e2684e4449d04b18ab2a030281` (token `253b0e49`, short token `253b0e4`), grandparent `a978ebad7b1bcfffa6ca84c35cf84f5949951e99` (token `a978ebad`, short token `a978eba`), ancestor `fba9b95da71113e90fa38c6813ecdde2b51949cd` (token `fba9b95d`, short token `fba9b95`), ancestor `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` (token `ee6509f2`, short token `ee6509f`), ancestor `8418d2bc6359b623c503d46559228c1565f6ea1f` (token `8418d2bc`, short token `8418d2b`), ancestor `455ac0a32fe78e7f2d379f28f5c4575b286f9230` (token `455ac0a3`, short token `455ac0a`), ancestor `ae81de85c30e2a5265484745f43c100df4dfb82a` (token `ae81de85`, short token `ae81de8`). One commit landed since STATUS120 freeze (PUSH211 successor `9b82943028066302ccad63b343d586807c9932da`). HEAD subject (quoted): `work: push210 record, status117, release111, health137, assets124, tmpimage112`, 12 files changed, 3086 insertions(+). Parent subject: `work: push209 record, status116, release110, health136, assets123, tmpimage111`, 12 files changed, 2992 insertions(+). `STATUS120-AUDIT.md` PRESENT settled at snapshot; `RELEASE121-AUDIT.md` PRESENT in-flight at snapshot; `acpi/HANGSYNTH110-AUDIT.md` PRESENT in-flight at snapshot; `STOCKREADY26-AUDIT.md` ABSENT at snapshot; `PUSH211-AUDIT.md` ABSENT at snapshot (brief-expected start token `253b0e49` — brief-expected for PUSH211 start, actual HEAD at snapshot token `9b829430`); `PUSH210-AUDIT.md` PRESENT landed at snapshot; `RELEASE120-AUDIT.md` PRESENT settled carried at snapshot; `PHONEREADY24-AUDIT.md` PRESENT settled at snapshot. Living-doc blobs UNCHANGED at HEAD `9b82943028066302ccad63b343d586807c9932da`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS120-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS120 carried) | UNCHANGED |
| C3 | Remote equality at STATUS120 snapshot: `git ls-remote origin HEAD = 253b0e49796818e2684e4449d04b18ab2a030281` == local HEAD `253b0e49796818e2684e4449d04b18ab2a030281`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS120-AUDIT.md` C3) | Equality still holds at STATUS121 snapshot: `ls-remote origin HEAD = 9b82943028066302ccad63b343d586807c9932da` == local HEAD full SHA `9b82943028066302ccad63b343d586807c9932da` at snapshot 2026-12-12T06:45:55.192645+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0` (local == remote at snapshot; value moved with HEAD, equality verdict unchanged). Any later push is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS120-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE121 in-flight folds no photo; HANGSYNTH110 in-flight folds no photo; STOCKREADY26 absent folds no photo; PUSH211 absent folds no photo; PHONEREADY24 settled folds no photo; PHOTOREC22 settled carried folds no photo (`PHOTO-CURRENT` form only); RELEASE120 settled carried folds no photo; PUSH210 landed folds no photo; device gates remain blocked form as found there | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS120-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS120; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS120-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `7962058752` margin `+520138752` vs gate `7441920000`, start `7962058752` end `7962034176`, within-lane `-24576`; delta vs STATUS119 start `-4898816` (`STATUS120-AUDIT.md` C7) | STATUS121 live `7951450112` margin `+509530112` at 2026-12-12T06:45:55.192645+02:00 snapshot (inventory log; §Disk). STATUS120 `7962058752` / `520138752` start and `7962034176` / `520114176` end carried; delta `-10608640` vs STATUS120 start and `-10584064` vs STATUS120 end (start-vs-end form). End `7951278080` margin `+509358080`, within-lane `-172032`. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS120-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD `9b82943028066302ccad63b343d586807c9932da` identical to STATUS120 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS120 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. HANGSYNTH110 in-flight folds no flash GO; RELEASE121 in-flight folds no flash GO; RELEASE120 settled carried folds no flash GO; PHOTOREC22 settled carried folds no flash GO; PITGATE21 settled carried `Flash STOP unchanged:` folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS120-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `9b82943028066302ccad63b343d586807c9932da` (no new bundle touches PHONE-READY, §Git); PHONEREADY24 settled `RUNBOOK-CURRENT` folds no U-gap reopening; PHONEREADY23 settled carried `RUNBOOK-CURRENT` folds no U-gap reopening; HANGSYNTH110 in-flight folds no U-gap reopening; RELEASE121 in-flight / RELEASE120 settled carried fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS120-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE121 in-flight folds none; RELEASE120 settled carried folds none; HANGSYNTH110 in-flight folds none; STOCKREADY26 absent folds none; PUSH211 absent folds none; PHONEREADY24 settled folds none; PHOTOREC22 settled carried folds none; PUSH210 landed folds none; PITGATE20/PITGATE21 settled carried fold none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE120-AUDIT.md` sibling snapshot-or-absent in STATUS120 PRESENT in-flight (`STATUS120-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE121-AUDIT.md` PRESENT in-flight at snapshot (28703 B, 164 lines, script `scripts/test-release121.py` PRESENT 15784 B at snapshot, logs count 2, tmp present count 1, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `CHAIN-STATE-CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found. `RELEASE120-AUDIT.md` PRESENT settled carried at snapshot folds none new. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS120-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS120 carried + live readlink this lane). No fetch verdict since STATUS120 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH110 lineage (STATUS120 form via HANGSYNTH110 in-flight) (`STATUS120-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH110-AUDIT.md` PRESENT in-flight at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE121 in-flight (`CHAIN-STATE-CHANGED: 0` form there) and RELEASE120 settled carried. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS120. L5 PASS-BUILD
(STATUS120) stands; RELEASE121 in-flight release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH110 in-flight carried
the same `PASS-L5` fact.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS120 snapshot (2026-12-12T06:43:28.010887+02:00, HEAD `253b0e49796818e2684e4449d04b18ab2a030281`):
`STATUS120-AUDIT.md` PRESENT settled at snapshot (48714 B; script PRESENT 17293 B, logs count 5, tmp absent;
absent from HEAD tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `7962058752` start / `7962034176` end there);
`RELEASE121-AUDIT.md` PRESENT in-flight at snapshot (28703 B; script PRESENT 15784 B, logs count 2, tmp present count 1;
absent from HEAD tree; folds no gate flip);
`acpi/HANGSYNTH110-AUDIT.md` PRESENT in-flight at snapshot (54322 B; script PRESENT 10436 B, logs count 3, tmp present count 2;
absent from HEAD tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`STOCKREADY26-AUDIT.md` ABSENT at snapshot (audit ABSENT; script ABSENT, logs count 0, tmp present empty count 0;
absent from HEAD tree; folds no gate flip);
`PUSH211-AUDIT.md` ABSENT at snapshot (audit ABSENT; script PRESENT 10929 B, logs count 2, tmp present empty count 0;
absent from HEAD tree; brief-expected start HEAD token `253b0e49` — brief-expected for PUSH211 start, actual HEAD at snapshot token `9b829430`);
`PUSH210-AUDIT.md` PRESENT landed carried at snapshot (4446 B; script PRESENT 10638 B, logs count 3, tmp absent;
in HEAD tree at `9b82943028066302ccad63b343d586807c9932da` bundle; was PRESENT settled at STATUS120 snapshot);
`RELEASE120-AUDIT.md` PRESENT settled carried at snapshot (28540 B; script PRESENT 15663 B, logs count 5, tmp absent;
absent from HEAD tree; was PRESENT in-flight at STATUS120 snapshot; folds no gate flip);
`PHONEREADY24-AUDIT.md` PRESENT settled at snapshot (10027 B; script PRESENT 10848 B, logs count 7, tmp absent;
absent from HEAD tree; was ABSENT at STATUS120 snapshot; `RUNBOOK-CURRENT` there; folds no U-gap reopening);
`PHONEREADY23-AUDIT.md` PRESENT settled carried (9931 B; script PRESENT 10655 B; absent from HEAD tree; `RUNBOOK-CURRENT` there);
`RELEASE119-AUDIT.md` PRESENT settled carried (27975 B; script PRESENT 15558 B, logs count 5, tmp absent; absent from HEAD tree).
HEAD moved once since STATUS120 snapshot (`253b0e49796818e2684e4449d04b18ab2a030281` → `9b82943028066302ccad63b343d586807c9932da`, PUSH211 successor commit landed in window),
remote value moved with HEAD (remote `9b82943028066302ccad63b343d586807c9932da` == local `9b82943028066302ccad63b343d586807c9932da`, `0 0` at new HEAD, equality verdict unchanged),
and the disk value moved among STATUS120 claims (§Delta C1+C7 only, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE121-in-flight
folds none; HANGSYNTH110-in-flight
folds none; STOCKREADY26-absent folds none;
PUSH211-absent folds none;
PHONEREADY24-settled folds none;
RELEASE120-settled-carried folds none;
PUSH210-landed folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `9b82943`; HEADshort token `9b829430`; HEAD full
  `9b82943028066302ccad63b343d586807c9932da` (inventory log), parent
  `253b0e49796818e2684e4449d04b18ab2a030281` (token `253b0e49`,
  short token `253b0e4`, subject
  `work: push209 record, status116, release110, health136, assets123, tmpimage111`,
  12 files changed, 2992 insertions(+)), whose parent is
  `a978ebad7b1bcfffa6ca84c35cf84f5949951e99` (token `a978ebad`,
  short token `a978eba`, subject `work: push208 record, status115, release109, health135, assets122, tmpimage110`,
  12 files changed, 3163 insertions(+)), whose parent is
  `fba9b95da71113e90fa38c6813ecdde2b51949cd` (token `fba9b95d`,
  short token `fba9b95`, subject `work: push207 record, status114, release108, health134, assets121, tmpimage109`,
  12 files changed, 3120 insertions(+)), whose parent is
  `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` (token `ee6509f2`,
  short token `ee6509f`, subject `work: push206 record, status113, release107, health133, assets120, tmpimage108`,
  12 files changed, 3030 insertions(+)), whose parent is
  `8418d2bc6359b623c503d46559228c1565f6ea1f` (token `8418d2bc`,
  short token `8418d2b`, subject `work: push205 record, status112, release106, health132, assets119, tmpimage107`,
  12 files changed, 3067 insertions(+)), whose parent is
  `455ac0a32fe78e7f2d379f28f5c4575b286f9230` (token `455ac0a3`,
  short token `455ac0a`, subject `work: push204 record, status111, release105, health131, assets118, tmpimage106`,
  12 files changed, 3081 insertions(+)), whose parent is
  `ae81de85c30e2a5265484745f43c100df4dfb82a` (token `ae81de85`,
  short token `ae81de8`, subject `work: push203 record, status110, release104, health130, assets117, tmpimage105`,
  12 files changed, 2975 insertions(+)).
  HEAD subject at freeze (quoted verbatim from `git log`):
  `work: push210 record, status117, release111, health137, assets124, tmpimage112`.
  Bundle = ASSETS124/HEALTH137/PUSH210/RELEASE111/STATUS117/TMPIMAGE112 audits + scripts incl.
  `scripts/test-status117.py` in stat (12 files changed, 3086 insertions(+))
  (inventory `show --stat`). `RELEASE121-AUDIT.md` /
  `acpi/HANGSYNTH110-AUDIT.md` / `STOCKREADY26-AUDIT.md` / `PUSH211-AUDIT.md` / `PHONEREADY24-AUDIT.md` / `PHOTOREC22-AUDIT.md` / `RELEASE120-AUDIT.md` /
  `PHONEREADY23-AUDIT.md` /
  `RELEASE119-AUDIT.md` /
  `STOCKREADY25-AUDIT.md` /
  `STATUS120-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the bundle (absent from HEAD tree).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS120 headline HEAD was `253b0e49796818e2684e4449d04b18ab2a030281`
  — HEAD moved once since (C1 CHANGED, PUSH211 successor landed). Attribution:
  subjects quoted above and the 12-file bundles; PUSH211 audit absent at snapshot not in HEAD tree (successor recheck if its files land as a bundle — brief-expected start token `253b0e49` for PUSH211, HEAD at snapshot token `9b829430`).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `ls-remote origin HEAD = 9b82943028066302ccad63b343d586807c9932da`
  == local HEAD full SHA `9b82943028066302ccad63b343d586807c9932da` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED equality verdict at actual HEAD token `9b829430`;
  remote value moved with HEAD).
- STATUS120 sibling snapshot-or-absent PRESENT settled:
  `STATUS120-AUDIT.md` PRESENT at snapshot (48714 B, 495 lines; script `scripts/test-status120.py` PRESENT 17293 B at snapshot;
  `logs/phase-status120-*` count 5 at snapshot;
  `tmp/phase-status120` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9b82943028066302ccad63b343d586807c9932da`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7962058752` start / `7962034176` end there. Folds no gate flip.
- RELEASE121 sibling snapshot-or-absent PRESENT in-flight:
  `RELEASE121-AUDIT.md` PRESENT at snapshot (28703 B, 164 lines; script `scripts/test-release121.py` PRESENT 15784 B at snapshot;
  `logs/phase-release121-*` count 2 at snapshot;
  `tmp/phase-release121` PRESENT at snapshot (count 1) = lane in-flight; absent from HEAD
  tree at HEAD `9b82943028066302ccad63b343d586807c9932da`) — new sibling vs STATUS120. `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `CHAIN-STATE-CHANGED: 0` there. Folds no gate flip at snapshot.
- HANGSYNTH110 sibling snapshot-or-absent PRESENT in-flight:
  `acpi/HANGSYNTH110-AUDIT.md` PRESENT at snapshot (54322 B, 373 lines; script `scripts/test-hangsynth110.py` PRESENT 10436 B at snapshot;
  `logs/phase-hangsynth110-*` count 3 at snapshot;
  `tmp/phase-hangsynth110` PRESENT at snapshot (count 2) = lane in-flight; absent from HEAD
  tree at HEAD `9b82943028066302ccad63b343d586807c9932da`) — was PRESENT in-flight at STATUS120 snapshot, now updated. `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip at snapshot.
- STOCKREADY26 sibling snapshot-or-absent ABSENT:
  `STOCKREADY26-AUDIT.md` ABSENT at snapshot (audit ABSENT; script `scripts/test-stockready26.py` ABSENT at snapshot;
  `logs/phase-stockready26-*` count 0 at snapshot;
  `tmp/phase-stockready26` PRESENT at snapshot (empty, count 0) = lane in-flight early; absent from HEAD
  tree at HEAD `9b82943028066302ccad63b343d586807c9932da`) — snapshot-or-absent absent at snapshot; folds no gate flip at snapshot.
- PUSH211 sibling snapshot-or-absent ABSENT:
  `PUSH211-AUDIT.md` ABSENT at snapshot (audit ABSENT; script `scripts/test-push211.py` PRESENT 10929 B at snapshot;
  `logs/phase-push211-*` count 2 at snapshot;
  `tmp/phase-push211` PRESENT at snapshot (empty, count 0) = lane in-flight; absent from HEAD
  tree at HEAD `9b82943028066302ccad63b343d586807c9932da`) — brief-expected start HEAD token `253b0e49` expected for PUSH211 (brief), actual HEAD at snapshot `9b82943028066302ccad63b343d586807c9932da` (token `9b829430`) after one commit landed since STATUS120 (push210 bundle); successor recheck, not folded beyond C1.
- PUSH210 sibling snapshot-or-absent PRESENT landed carried:
  `PUSH210-AUDIT.md` PRESENT at snapshot (4446 B, 50 lines; script `scripts/test-push210.py` PRESENT 10638 B at snapshot;
  `logs/phase-push210-*` count 3 at snapshot;
  `tmp/phase-push210` ABSENT at snapshot = lane cleaned; in HEAD
  tree at HEAD `9b82943028066302ccad63b343d586807c9932da` (blob `97e32623652e8305d9e172ac9746c4f7ea77f63f`)). Folds no gate flip.
- RELEASE120 sibling snapshot-or-absent PRESENT settled carried:
  `RELEASE120-AUDIT.md` PRESENT at snapshot (28540 B, 163 lines; script `scripts/test-release120.py` PRESENT 15663 B at snapshot;
  `logs/phase-release120-*` count 5 at snapshot;
  `tmp/phase-release120` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9b82943028066302ccad63b343d586807c9932da`) — was PRESENT in-flight at STATUS120 snapshot. `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `CHAIN-STATE-CHANGED: 0` there. Folds no gate flip.
- PHONEREADY24 sibling snapshot-or-absent PRESENT settled:
  `PHONEREADY24-AUDIT.md` PRESENT at snapshot (10027 B, 121 lines; script `scripts/test-phoneready24.py` PRESENT 10848 B at snapshot;
  `logs/phase-phoneready24-*` count 7 at snapshot;
  `tmp/phase-phoneready24` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9b82943028066302ccad63b343d586807c9932da`) — was ABSENT at STATUS120 snapshot. `RUNBOOK-CURRENT`, `STALE: 0` there as found. Folds no gate flip.
- HANGSYNTH109 sibling snapshot-or-absent PRESENT settled carried:
  `acpi/HANGSYNTH109-AUDIT.md` PRESENT at snapshot (53276 B, 374 lines; script `scripts/test-hangsynth109.py` PRESENT 10166 B at snapshot;
  `logs/phase-hangsynth109-*` count 5 at snapshot;
  `tmp/phase-hangsynth109` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9b82943028066302ccad63b343d586807c9932da`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- PHONEREADY23 sibling snapshot-or-absent PRESENT settled carried:
  `PHONEREADY23-AUDIT.md` PRESENT at snapshot (9931 B, 119 lines; script `scripts/test-phoneready23.py` PRESENT 10655 B at snapshot;
  absent from HEAD tree at HEAD `9b82943028066302ccad63b343d586807c9932da`) — `RUNBOOK-CURRENT`, `STALE: 0` there as found. Folds no gate flip.
- RELEASE118 sibling snapshot-or-absent PRESENT settled carried:
  `RELEASE118-AUDIT.md` PRESENT at snapshot (26208 B, 157 lines; script `scripts/test-release118.py` PRESENT 14940 B at snapshot;
  `logs/phase-release118-*` count 5 at snapshot;
  `tmp/phase-release118` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9b82943028066302ccad63b343d586807c9932da`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `CHAIN-STATE-CHANGED: 0` there. Folds no gate flip.
- STOCKREADY25 sibling snapshot-or-absent PRESENT settled carried:
  `STOCKREADY25-AUDIT.md` PRESENT at snapshot (11845 B, 165 lines; script `scripts/test-stockready25.py` PRESENT 10146 B at snapshot;
  `logs/phase-stockready25-*` count 5 at snapshot;
  `tmp/phase-stockready25` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9b82943028066302ccad63b343d586807c9932da`) — `RUNBOOK-CURRENT`, `STALE: 0`, `SLOT-ORDER-PROVEN` there as found. Folds no gate flip.
- PITGATE21 sibling snapshot-or-absent PRESENT settled carried:
  `PITGATE21-AUDIT.md` PRESENT at snapshot (8601 B, 175 lines; script `scripts/test-pitgate21.py` PRESENT 7574 B at snapshot;
  `logs/phase-pitgate21-*` count 6 at snapshot;
  `tmp/phase-pitgate21` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9b82943028066302ccad63b343d586807c9932da`) — `Flash STOP unchanged:` there as found. Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `9b82943028066302ccad63b343d586807c9932da`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (same blob as STATUS120). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `9b82943028066302ccad63b343d586807c9932da`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS120). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `9b82943028066302ccad63b343d586807c9932da` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `9b82943028066302ccad63b343d586807c9932da`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS120 HEAD `253b0e49796818e2684e4449d04b18ab2a030281`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `9b82943028066302ccad63b343d586807c9932da`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS120 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS120. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS120 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found)):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS/STOCKSESS lanes, no photo landed. PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE121 in-flight folds no photo; HANGSYNTH110 in-flight folds no photo; STOCKREADY26 absent folds no photo; PUSH211 absent folds no photo; PHONEREADY24 settled folds no photo; RELEASE120 settled carried folds no photo; PHOTOREC22 settled carried folds no photo; PITGATE21 settled carried folds no photo; STOCKREADY25 settled carried folds no photo; PUSH210 landed folds no photo; PHOTOREC19 settled carried folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE121-in-flight/
   HANGSYNTH110-in-flight/STOCKREADY26-absent/PUSH211-absent/PHONEREADY24-settled/RELEASE120-settled-carried/PUSH210-landed
   sibling landings (words/harness/bundle only).
2. **PIT dump absent (BOOT size UNKNOWN) (user/device-gated)** — PIT gate token absent:
   `tmp/phase-flash-pit.txt` lexists=True size=389 B at snapshot
   (inventory log; size token `size=389`, entry_count=0, 0 `Entry #` blocks, `mtime_ns=1797012606081462440`), but its content is a failed
   Heimdall log (`ERROR: Protocol initialisation failed!` form;
   head `Heimdall v2.2.2`), 0
   `Entry #` blocks — no usable PIT dump on host
   (`PIT-AUDIT.md` verdict `no usable PIT dump on host`).
   Contract: pit-parse absent/unreadable = `BOOT-SIZE-NOT-FOUND`, exit 2;
   require same-session print-pit rc 0 with `--- Entry #` lines before
   pit-parse — spec ready, execution gated user+device, no dump landed.
   PITGATE forms via PITGATE21 settled carried restate the same 389 B rc2 STOP form
   (`Flash STOP unchanged:`, `measured-dump-governs` there) — no new PIT verdict is folded here beyond that restatement.
   BOOT block count UNKNOWN on device, margin uncomputable;
   every 1564672 B candidate (r09rev, boot12-fd12) is oversize vs the
   1533952 B boot10 token by +30720 B, fit NOT claimed.
   Web BOOT `67108864` size-GO ≠ flash GO, STOP pending dump
   (token `size-GO ≠ flash GO`).
   At HEAD, `TEST-GUIDE.md:528` still reads `APPLICABLE-4096` and
   `BOOT_bytes=67108864` is PRESENT at HEAD (blob `0c4f678d…`, §Git/C8)
   — a committed guide fold, still not a device dump. No PIT/BOOT token
   invented this lane.
3. **Stock-restore slot-order proven, CP/CSC files missing on disk
   (user-supply gated, words only here; source found)** —
   `WEBSTOCK1-AUDIT.md` PRESENT with
   verdict `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` (token
   `SLOT-ORDER-PROVEN`) — slot assignment BL→BL, AP→AP, CP→CP,
   CSC-or-HOME_CSC→CSC slot for exact-device SM-A715F (slot assignment,
   not a temporal loading sequence). `STOCKZIP1-AUDIT.md` PRESENT
   verifies file presence on disk: `BL-PRESENT: YES`, `AP-PRESENT: YES`,
   `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`,
   `DL_CP_CSC_DXB1_COUNT=0` — 2 of 4 slots file-present (token
   `slot readiness 2/4`). GUIDE43/GUIDE44/GUIDE45 folds
   (`SUPPLY-SOURCE-FOUND`, source found) name at source, for
   `A715FXXSBDXB1`:
   `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
   `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
   `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`
   — `user download same-package needed`; files still missing on disk
   (live Downloads CP/CSC DXB1 count 0 this lane, harness live).
   Slot-order proven at STOCK-READY (`SLOT-ORDER-PROVEN` count 1 live there) folds no supply change.
   Those folds are committed @HEAD / in parent chain blobs unchanged
   (STOCK-READY blob `a53d8384…`, PHONE-READY blob `bdc8512f…`,
   BISECT blob `1953befa…`, CP-absent tokens count 1 @HEAD) — commit
   landing only, no new files on disk. A 4-slot Odin load per the
   `SLOT-ORDER-PROVEN`
   map still lacks the CP and CSC/HOME_CSC files from the same
   `A715FXXSBDXB1` firmware package: **those files are missing on disk
   and must be supplied by the user** (same-package CP + CSC/HOME_CSC
   files for exact build `A715FXXSBDXB1`, supply source `WEBSTOCK2`
   `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`, source found; words only here — this lane
   supplies no file and claims no download; token
   `CP/CSC user-supply-needed`; blocker `CP/CSC missing (source found)`).
   Heimdall `.lz4` direct `NO-EVIDENCE` carried. Slot-order proven ≠ files
   present ≠ PIT dump ≠ photo ≠ flash GO.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS120 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS121 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS120 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS120 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH110-AUDIT.md` PRESENT in-flight at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE121 in-flight release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there; STOCKREADY26 absent folds none; PUSH211 absent folds none. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS120,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH110 in-flight at snapshot (54322 B, script `scripts/test-hangsynth110.py` PRESENT 10436 B), unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE121 in-flight, carried). Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS120 live `7962058752`, margin `+520138752`;
  STATUS120 end `7962034176`, margin `+520114176`;
  STATUS119 live `7966957568`, margin `+525037568`;
  gate `7441920000`.
  delta STATUS121-start vs STATUS120-start `-10608640`, STATUS121-start vs STATUS120-end `-10584064`, STATUS121-end vs STATUS120-start `-10780672`, STATUS121-end vs STATUS120-end `-10576096`, STATUS121 within-lane end-vs-start `-172032`, STATUS120 within-lane end-vs-start `-24576`.
  (older carried values via STATUS120 §Disk, not re-counted here.)
- Live at STATUS121 inventory start: `DF_FREE 7951450112`, margin
  `+509530112` vs gate `7441920000` at 2026-12-12T06:45:55.192645+02:00
  snapshot (inventory log). Trend vs STATUS120 start:
  `7951450112-7962058752=-10608640` free (delta token `-10608640`).
  Second snapshot at inventory end: `7951278080`, margin `+509358080`
  at 2026-12-12T06:45:56.161430+02:00,
  delta vs start `-172032` (volatile within-lane, concurrent lanes),
  delta vs STATUS120 start `-10780672`, delta vs STATUS120 end `-10576096`,
  start delta vs STATUS120 end `-10584064`. STATUS120 within-lane carried:
  end vs start `-24576`. Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS121
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS120→121 delta `-10608640` folds no growth claim;
  re-measure live before any build.
- RELEASE121-in-flight/HANGSYNTH110-in-flight/STOCKREADY26-absent/PUSH211-absent siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed in window (HEAD `9b82943028066302ccad63b343d586807c9932da`),
  no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS121 snapshot
  2026-12-12T06:45:55.192645+02:00 remaining-hours note (measured at
  snapshot inventory trio line): LIVE remaining
  `13.68` h to the fd10 20:26 crossing (`13:40` remaining, 49241 s),
  `13.68` h to the pack10 20:26 crossing (`13:40` remaining, 49255 s),
  `15.18` h to the 21:56 crossing (`15:10` remaining, 54656 s)
  today 2026-12-12 (+02:00). STATUS120 carried remaining tokens:
  `13.72` / `15.22` / `13:43` / `15:13` / `49388` / `49402` / `54803`. STATUS119 carried remaining tokens: `13.74` / `13.75` / `15.25` / `13:44` / `15:14` / `49478` / `49492` / `54893`. No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE121 in-flight / RELEASE120 settled carried form at snapshot)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE121-AUDIT.md` PRESENT
in-flight at snapshot (28703 B, 164 lines, script `scripts/test-release121.py` PRESENT 15784 B, logs count 2, tmp present count 1, absent from HEAD tree;
gate `CHANGED: 0`, `UNCHANGED: 7`, `CHAIN-STATE-CHANGED: 0` — that lane as found,
at snapshot, no gate flip).
`RELEASE120-AUDIT.md` PRESENT settled carried at snapshot (28540 B, 163 lines, script `scripts/test-release120.py` PRESENT 15663 B, logs count 5, tmp absent, absent from HEAD tree) folds none new.
`acpi/HANGSYNTH110-AUDIT.md` PRESENT in-flight at snapshot (54322 B, 373 lines, script `scripts/test-hangsynth110.py` PRESENT 10436 B, logs count 3, tmp present count 2, absent from HEAD tree) folds none new.
`STOCKREADY26-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT, logs count 0, tmp present empty, absent from HEAD tree) folds none new.
`PUSH211-AUDIT.md` ABSENT at snapshot (audit ABSENT, script `scripts/test-push211.py` PRESENT 10929 B, logs count 2, tmp present empty, absent from HEAD tree) folds none new.
`PHONEREADY24-AUDIT.md` PRESENT settled at snapshot (10027 B, 121 lines, script `scripts/test-phoneready24.py` PRESENT 10848 B, logs count 7, tmp absent, absent from HEAD tree) folds none new.
`PHOTOREC22-AUDIT.md` PRESENT settled carried at snapshot (12133 B, 128 lines, script `scripts/test-photorec22.py` PRESENT 7033 B, logs count 6, tmp absent, absent from HEAD tree) folds none new.
`PUSH210-AUDIT.md` PRESENT landed carried at snapshot (4446 B, 50 lines, script `scripts/test-push210.py` PRESENT 10638 B, logs count 3, tmp absent, in HEAD tree) folds none new.
`PITGATE21-AUDIT.md` PRESENT settled carried at snapshot (8601 B, 175 lines, script PRESENT 7574 B, logs count 6, tmp absent, absent from HEAD tree) folds none new.
`STOCKREADY25-AUDIT.md` PRESENT settled carried at snapshot (11845 B, 165 lines, script PRESENT 10146 B, logs count 5, tmp absent, absent from HEAD tree) folds none new.
`PUSH209-AUDIT.md` PRESENT landed carried at snapshot (4480 B, script `scripts/test-push209.py` PRESENT 10670 B, `tmp/phase-push209` ABSENT) folds none new.
`PUSH208-AUDIT.md` PRESENT landed carried (`scripts/test-push208.py` PRESENT, `tmp/phase-push208` ABSENT) folds none new.
`PHOTOREC21-AUDIT.md` PRESENT settled carried (`scripts/test-photorec21.py` PRESENT) folds none new.
`acpi/HANGSYNTH109-AUDIT.md` PRESENT settled carried folds none new.
`OUTCOME-CURRENT` carried re-validation folds none new.
Neither HEAD (`9b82943028066302ccad63b343d586807c9932da`, subject quoted C1, moved once since STATUS120) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE121 in-flight nor
RELEASE120 settled carried nor
HANGSYNTH110 in-flight at snapshot nor
PUSH210 landed nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status121.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `9b829430` + short token `9b82943`
  + full SHA `9b82943028066302ccad63b343d586807c9932da` as found, parent
  token `253b0e49` + short token `253b0e4` + full SHA
  `253b0e49796818e2684e4449d04b18ab2a030281`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot token
  (`ls-remote origin HEAD = 9b82943028066302ccad63b343d586807c9932da` == HEAD `9b82943028066302ccad63b343d586807c9932da`, `0 0`, equality verdict unchanged),
  disk tokens `7951450112` / `509530112` / `7951278080` / `509358080` / `-10608640` / `-10584064` / `-10780672` / `-10576096` / `-172032` /
  `7962058752` / `520138752` / `7962034176` / `520114176` / `-24576` /
  `7966957568` / `525037568` / `7966904320` / `524984320` / `-53248` /
  `7441920000` / `8111595520` / `8804466688`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `13.68` / `15.18` / `13:40` / `15:10` / `49241` /
  `49255` / `54656` / `13.72` / `15.22` / `13:43` / `15:13` / `49388` /
  `49402` / `54803`,
  snapshot time `2026-12-12T06:45:55.192645+02:00` / `2026-12-12T06:45:56.161430+02:00` / `2026-12-12T06:43:28.010887+02:00`), named-source tokens per
  source file (STATUS120, RELEASE121 in-flight, RELEASE120 settled carried, RELEASE119 settled carried, HANGSYNTH110 in-flight, HANGSYNTH109 settled carried, PHOTOREC22 settled carried, PHOTOREC21 settled carried, PITGATE21 settled carried, STOCKREADY26 absent snapshot-only, PUSH211 absent snapshot-only, PHONEREADY24 settled, PUSH210 landed carried, PUSH209 landed carried, PHONEREADY23 settled carried, STOCKREADY25 settled carried, PHOTOREC19 settled carried, PITGATE20 settled carried, STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate, `scripts/test-pitgate19.py`, `scripts/test-stockready19.py`, `scripts/test-stockready24.py`,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped).
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df printed snapshot-only; PIT gate
  stat/`Entry #` count, TEST-GUIDE gate token, STOCK-READY slot-order
  + CP/CSC token, PHONE-READY GUIDE44 tokens asserted live
  (52 lines), BISECT-PROTOCOL GUIDE45 tokens asserted live (543 lines,
  BOOT gate line `:63`, stale absent tokens absent), OUTCOME GUIDE46
  tokens asserted live (189 lines, `DECISION-ROWS: 27`, `67108864` 0),
  PHOTO gates asserted live (48 lines, 0 `67108864`),
  Downloads CP/CSC DXB1 count 0 asserted live, sibling audits/logs/HEAD/remote
  printed snapshot-only, not asserted (volatile HEAD/remote/in-flight lanes
  RELEASE121/HANGSYNTH110/STOCKREADY26/PUSH211; sibling audit presence snapshot-only, not asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status121/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status121.py` rc0
  `RESULT PASS` (`logs/phase-status121-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status121.py --seed` rc1
  FAIL on flipped token (`logs/phase-status121-seed.log`).
- Cleanup: `tmp/phase-status121/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status121-pass-postclean.log`,
  `logs/phase-status121-cleanup.log`).
