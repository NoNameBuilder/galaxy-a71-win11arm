# STATUS125-AUDIT — status delta since STATUS124 (report only)

Lane STATUS125. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status125/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status125-*.log`. Harness: `scripts/test-status125.py`.

Inventory snapshot `logs/phase-status125-inventory.log`, snapshot
2026-12-12T06:55:01.632765+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T06:55:02.856713+02:00. STATUS124 snapshot carried was
2026-12-12T06:52:14.976117+02:00 (end 2026-12-12T06:52:16.661344+02:00).
Concurrent siblings at freeze:

- HEAD is commit `9f1a63bbc616fb0cc4f5dc882052480826226c56` (full
  `9f1a63bbc616fb0cc4f5dc882052480826226c56`, HEADshort-as-found token
  `9f1a63bb` — token form as found `9f1a63bb`, short token `9f1a63b`); parent
  `009c477a449a1fbaadc9e71482cc885f16ab98ff` (token `009c477a`, short
  token `009c477`). One commit landed since STATUS124 freeze: HEAD changed
  `009c477a449a1fbaadc9e71482cc885f16ab98ff` -> `9f1a63bbc616fb0cc4f5dc882052480826226c56` (subject
  `work: push213 record, status120, release114, health140, assets127, tmpimage115`,
  12 files changed, 2982 insertions(+)).
- `STATUS124-AUDIT.md` PRESENT settled at snapshot (54135 B, 545 lines; script
  `scripts/test-status124.py` PRESENT 18788 B at snapshot, logs count 5,
  `tmp/phase-status124` ABSENT = lane cleaned; absent from HEAD tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7921725440` start / `7921393664` end there.
- `RELEASE127-AUDIT.md` ABSENT at snapshot (audit ABSENT, script
  `scripts/test-release127.py` ABSENT at snapshot, logs count 1,
  `tmp/phase-release127` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent absent; folds no gate flip at snapshot.
- `RELEASE126-AUDIT.md` PRESENT settled at snapshot (28794 B, 156 lines; script
  `scripts/test-release126.py` PRESENT 15458 B at snapshot, logs count 5,
  `tmp/phase-release126` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  new settled sibling; `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `CHAIN-STATE-CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found; folds no gate flip at snapshot.
- `RELEASE125-AUDIT.md` PRESENT settled at snapshot (28731 B, 149 lines; script
  `scripts/test-release125.py` PRESENT 14730 B at snapshot, logs count 5,
  `tmp/phase-release125` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  was ABSENT at STATUS124 snapshot, now settled; `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `CHAIN-STATE-CHANGED: 0` there as found; folds no gate flip.
- `acpi/HANGSYNTH113-AUDIT.md` PRESENT settled at snapshot (50109 B, 361 lines; script
  `scripts/test-hangsynth113.py` PRESENT 9845 B at snapshot, logs count 6,
  `tmp/phase-hangsynth113` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  was PRESENT settled in STATUS124 lineage as v112, now settled as v113;
  `READINESS-CHAIN: PASS-L5` there as found; folds no gate flip at snapshot.
- `DEVSESS25-AUDIT.md` PRESENT settled carried at snapshot (18638 B, 145 lines; script
  `scripts/test-devsess25.py` PRESENT 4025 B at snapshot, logs count 7,
  `tmp/phase-devsess25` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  `SPEC-CURRENT` there as found, HEAD token `009c477a449a1fbaadc9e71482cc885f16ab98ff` there; folds no gate flip.
- `PUSH215-AUDIT.md` ABSENT at snapshot (audit ABSENT, script
  `scripts/test-push215.py` ABSENT at snapshot, logs count 0,
  `tmp/phase-push215` PRESENT at snapshot (count 2) = lane in-flight; absent from HEAD tree) —
  snapshot-or-absent absent audit at snapshot; brief-expected start token `9f1a63bb` —
  brief-expected for PUSH215 start, actual HEAD at snapshot `9f1a63bbc616fb0cc4f5dc882052480826226c56` (token `9f1a63bb`), one commit landed since STATUS124; folds no gate flip.
- `PUSH214-AUDIT.md` PRESENT settled at snapshot (4505 B, 50 lines; script
  `scripts/test-push214.py` PRESENT 10770 B at snapshot, logs count 4,
  `tmp/phase-push214` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  was ABSENT at STATUS124 snapshot, now settled; its commit `9f1a63bbc616fb0cc4f5dc882052480826226c56` (token `9f1a63bb`) is HEAD; folds no gate flip.
- `STOCKSESS26-AUDIT.md` PRESENT at snapshot (12145 B, 148 lines; script
  `scripts/test-stocksess26.py` PRESENT 9574 B at snapshot, logs count 1,
  `tmp/phase-stocksess26` PRESENT at snapshot (count 0); absent from HEAD tree) —
  new sibling vs STATUS124; `SPEC-CURRENT`, `STALE: 0`, `SLOT-ORDER-PROVEN` there as found, HEAD token `9f1a63bbc616fb0cc4f5dc882052480826226c56` there; folds no gate flip at snapshot.
- `PITGATE22-AUDIT.md` PRESENT settled carried at snapshot (8601 B, 175 lines; script
  `scripts/test-pitgate22.py` PRESENT 7574 B at snapshot, logs count 6,
  `tmp/phase-pitgate22` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  was PRESENT settled at STATUS124 snapshot, now settled carried; `Flash STOP unchanged:` there as found; folds no gate flip.
- `RELEASE124-AUDIT.md` PRESENT settled carried at snapshot (28617 B, 158 lines; script
  `scripts/test-release124.py` PRESENT 15983 B at snapshot, logs count 5,
  `tmp/phase-release124` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  was PRESENT settled at STATUS124 snapshot, now settled carried; `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `CHAIN-STATE-CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found; folds no gate flip.
- `acpi/HANGSYNTH112-AUDIT.md` PRESENT settled carried at snapshot (45793 B, 350 lines; script
  `scripts/test-hangsynth112.py` PRESENT 9735 B at snapshot, logs count 6,
  `tmp/phase-hangsynth112` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  `READINESS-CHAIN: PASS-L5` there as found; folds no gate flip.
- `STOCKSESS25-AUDIT.md` PRESENT settled carried at snapshot (11644 B, 138 lines; script
  `scripts/test-stocksess25.py` PRESENT 9440 B at snapshot, logs count 5,
  `tmp/phase-stocksess25` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  `SPEC-CURRENT`, `STALE: 0`, `SLOT-ORDER-PROVEN` there as found; folds no gate flip.
- `PHOTOREC23-AUDIT.md` PRESENT settled at snapshot (12001 B, 125 lines; script
  `scripts/test-photorec23.py` PRESENT 7092 B at snapshot, logs count 6,
  `tmp/phase-photorec23` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  new sibling vs STATUS124 carried PHOTOREC22; `PHOTO-CURRENT` there as found, HEAD token `009c477a449a1fbaadc9e71482cc885f16ab98ff` there; folds no photo.
- `PHONEREADY25-AUDIT.md` PRESENT settled at snapshot (9735 B, 117 lines; script
  `scripts/test-phoneready25.py` PRESENT 10742 B at snapshot, logs count 7,
  `tmp/phase-phoneready25` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  `RUNBOOK-CURRENT`, `STALE: 0` there as found, HEAD token `9f1a63bbc616fb0cc4f5dc882052480826226c56` there; folds no gate flip.
- `STOCKREADY27-AUDIT.md` PRESENT settled at snapshot (9020 B, 118 lines; script
  `scripts/test-stockready27.py` PRESENT 9111 B at snapshot, logs count 5,
  `tmp/phase-stockready27` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  `RUNBOOK-CURRENT`, `STALE: 0`, `SLOT-ORDER-PROVEN` there as found; folds no gate flip.
Completions after the snapshot are successor-lane rechecks, not folded.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS124 claim → current evidence token → verdict)

| # | STATUS124 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `009c477`, full `009c477a449a1fbaadc9e71482cc885f16ab98ff` (HEADshort-as-found token `009c477a`, short token `009c477` — token form as found `009c477a`); parent `437b933caa2ab39f2e68739c390f9240540a5a6b` (token `437b933c`, short token `437b933`); subject `work: push212 record, status119, release113, health139, assets126, tmpimage114`, 12 files changed, 2923 insertions(+) (`STATUS124-AUDIT.md` C1) | HEAD short `9f1a63b`, full `9f1a63bbc616fb0cc4f5dc882052480826226c56` (HEADshort-as-found token `9f1a63bb`, short token `9f1a63b` — token form as found `9f1a63bb`); parent `009c477a449a1fbaadc9e71482cc885f16ab98ff` (token `009c477a`, short token `009c477`), grandparent `437b933caa2ab39f2e68739c390f9240540a5a6b` (token `437b933c`, short token `437b933`), ancestor `9b82943028066302ccad63b343d586807c9932da` (token `9b829430`, short token `9b82943`), ancestor `253b0e49796818e2684e4449d04b18ab2a030281` (token `253b0e49`, short token `253b0e4`), ancestor `a978ebad7b1bcfffa6ca84c35cf84f5949951e99` (token `a978ebad`, short token `a978eba`), ancestor `fba9b95da71113e90fa38c6813ecdde2b51949cd` (token `fba9b95d`, short token `fba9b95`), ancestor `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` (token `ee6509f2`, short token `ee6509f`), ancestor `8418d2bc6359b623c503d46559228c1565f6ea1f` (token `8418d2bc`, short token `8418d2b`), ancestor `455ac0a32fe78e7f2d379f28f5c4575b286f9230` (token `455ac0a3`, short token `455ac0a`), ancestor `ae81de85c30e2a5265484745f43c100df4dfb82a` (token `ae81de85`, short token `ae81de8`). One commit landed since STATUS124 freeze. HEAD subject (quoted): `work: push213 record, status120, release114, health140, assets127, tmpimage115`, 12 files changed, 2982 insertions(+). Parent subject: `work: push212 record, status119, release113, health139, assets126, tmpimage114`, 12 files changed, 2923 insertions(+). `STATUS124-AUDIT.md` PRESENT settled at snapshot; `RELEASE127-AUDIT.md` ABSENT at snapshot; `RELEASE126-AUDIT.md` PRESENT settled at snapshot; `RELEASE125-AUDIT.md` PRESENT settled at snapshot; `acpi/HANGSYNTH113-AUDIT.md` PRESENT settled at snapshot; `STOCKSESS26-AUDIT.md` PRESENT at snapshot; `PUSH215-AUDIT.md` ABSENT at snapshot (brief-expected start token `9f1a63bb` — brief-expected for PUSH215 start, actual HEAD at snapshot token `9f1a63bb`); `PUSH214-AUDIT.md` PRESENT settled at snapshot; `PHOTOREC23-AUDIT.md` PRESENT settled at snapshot. Living-doc blobs UNCHANGED at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS124-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS124 carried) | UNCHANGED |
| C3 | Remote equality at STATUS124 snapshot: `git ls-remote origin HEAD = 009c477a449a1fbaadc9e71482cc885f16ab98ff` == local HEAD `009c477a449a1fbaadc9e71482cc885f16ab98ff`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS124-AUDIT.md` C3) | Equality still holds at STATUS125 snapshot: `ls-remote origin HEAD = 9f1a63bbc616fb0cc4f5dc882052480826226c56` == local HEAD full SHA `9f1a63bbc616fb0cc4f5dc882052480826226c56` at snapshot 2026-12-12T06:55:01.632765+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0` (local == remote at snapshot; value changed with HEAD). Any later push is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS124-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE126 settled folds no photo; RELEASE127 absent folds no photo; RELEASE125 settled folds no photo; HANGSYNTH113 settled folds no photo; STOCKSESS26 present folds no photo; PUSH215 absent folds no photo; PUSH214 settled folds no photo; PHOTOREC23 settled folds no photo (`PHOTO-CURRENT` form only); DEVSESS25 settled carried folds no photo; device gates remain blocked form as found there | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS124-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS124; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS124-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `7921725440` margin `+479805440` vs gate `7441920000`, start `7921725440` end `7921393664`, within-lane `-331776`; delta vs STATUS123 start `-10670080` (`STATUS124-AUDIT.md` C7) | STATUS125 live `7886700544` margin `+444780544` at 2026-12-12T06:55:01.632765+02:00 snapshot (inventory log; §Disk). STATUS124 `7921725440` / `479805440` start and `7921393664` / `479473664` end carried; delta `-35024896` vs STATUS124 start and `-3088384` vs STATUS124 end (start-vs-end form). End `7918305280` margin `+476385280`, within-lane `31604736`. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS124-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56` identical to STATUS124 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS124 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. HANGSYNTH113 settled folds no flash GO; STOCKSESS26 present folds no flash GO; RELEASE126 settled folds no flash GO; RELEASE127 absent folds no flash GO; PITGATE22 settled carried `Flash STOP unchanged:` folds no flash GO; PUSH215 absent folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS124-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56` (no new bundle touches PHONE-READY, §Git); PHONEREADY25 settled `RUNBOOK-CURRENT` folds no U-gap reopening; DEVSESS25 settled carried folds no U-gap reopening; HANGSYNTH113 settled folds no U-gap reopening; RELEASE126 settled / RELEASE125 settled carried fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS124-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE126 settled folds none; RELEASE127 absent folds none; RELEASE125 settled folds none; HANGSYNTH113 settled folds none; STOCKSESS26 present folds none; DEVSESS25 settled carried folds none; PITGATE22 settled carried folds none; PUSH215 absent folds none; PUSH214 settled folds none; STOCKSESS25 settled carried folds none; PHONEREADY25 settled folds none; PHOTOREC23 settled folds none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE124-AUDIT.md` sibling snapshot-or-absent in STATUS124 PRESENT settled (`STATUS124-AUDIT.md` C11 form carried) | Gate verdict numbers same: `RELEASE126-AUDIT.md` PRESENT settled at snapshot (28794 B, 156 lines, script `scripts/test-release126.py` PRESENT 15458 B at snapshot, logs count 5, tmp absent, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `CHAIN-STATE-CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found. `RELEASE127-AUDIT.md` ABSENT at snapshot folds none new. `RELEASE125-AUDIT.md` PRESENT settled at snapshot folds none new. `RELEASE124-AUDIT.md` PRESENT settled carried at snapshot folds none new. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS124-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS124 carried + live readlink this lane). No fetch verdict since STATUS124 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH112 lineage (`STATUS124-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH113-AUDIT.md` PRESENT settled at snapshot and `acpi/HANGSYNTH112-AUDIT.md` PRESENT settled carried at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE126 settled (`CHAIN-STATE-CHANGED: 0` form there) and RELEASE125 settled carried. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS124. L5 PASS-BUILD
(STATUS124) stands; RELEASE126 settled release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH113 settled carried
the same `PASS-L5` fact.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS124 snapshot (2026-12-12T06:52:14.976117+02:00, HEAD `009c477a449a1fbaadc9e71482cc885f16ab98ff`):
`STATUS124-AUDIT.md` PRESENT settled at snapshot (54135 B; script PRESENT 18788 B, logs count 5, tmp absent;
absent from HEAD tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `7921725440` start / `7921393664` end there);
`RELEASE127-AUDIT.md` ABSENT at snapshot (audit ABSENT; script ABSENT, logs count 1, tmp absent;
absent from HEAD tree; folds no gate flip);
`RELEASE126-AUDIT.md` PRESENT settled at snapshot (28794 B; script PRESENT 15458 B, logs count 5, tmp absent;
absent from HEAD tree; `PASS: 0 BLOCKED: 7` there; folds no gate flip);
`RELEASE125-AUDIT.md` PRESENT settled at snapshot (28731 B; script PRESENT 14730 B, logs count 5, tmp absent;
absent from HEAD tree; was ABSENT at STATUS124 snapshot; folds no gate flip);
`acpi/HANGSYNTH113-AUDIT.md` PRESENT settled at snapshot (50109 B; script PRESENT 9845 B, logs count 6, tmp absent;
absent from HEAD tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`DEVSESS25-AUDIT.md` PRESENT settled carried at snapshot (18638 B; script PRESENT 4025 B, logs count 7, tmp absent;
absent from HEAD tree; `SPEC-CURRENT` there; folds no gate flip);
`PUSH215-AUDIT.md` ABSENT at snapshot (audit ABSENT; script ABSENT, logs count 0, tmp present count 2;
absent from HEAD tree; brief-expected start HEAD token `9f1a63bb` — brief-expected for PUSH215 start, actual HEAD at snapshot token `9f1a63bb`);
`PUSH214-AUDIT.md` PRESENT settled at snapshot (4505 B; script PRESENT 10770 B, logs count 4, tmp absent;
absent from HEAD tree; was ABSENT at STATUS124 snapshot; folds no gate flip);
`STOCKSESS26-AUDIT.md` PRESENT at snapshot (12145 B; script PRESENT 9574 B, logs count 1, tmp present count 0;
absent from HEAD tree; `SPEC-CURRENT` there; folds no gate flip);
`PITGATE22-AUDIT.md` PRESENT settled carried at snapshot (8601 B; script PRESENT 7574 B, logs count 6, tmp absent;
absent from HEAD tree; `Flash STOP unchanged:` there; folds no gate flip);
`RELEASE124-AUDIT.md` PRESENT settled carried at snapshot (28617 B; script PRESENT 15983 B, logs count 5, tmp absent;
absent from HEAD tree; folds no gate flip);
`acpi/HANGSYNTH112-AUDIT.md` PRESENT settled carried at snapshot (45793 B; script PRESENT 9735 B, logs count 6, tmp absent;
absent from HEAD tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`STOCKSESS25-AUDIT.md` PRESENT settled carried at snapshot (11644 B; script PRESENT 9440 B, logs count 5, tmp absent;
absent from HEAD tree; `SPEC-CURRENT` there; folds no gate flip);
`STOCKREADY27-AUDIT.md` PRESENT settled carried (9020 B; script PRESENT 9111 B, logs count 5, tmp absent; absent from HEAD tree; `RUNBOOK-CURRENT` there; `SLOT-ORDER-PROVEN` there);
`STOCKREADY26-AUDIT.md` PRESENT settled carried (8814 B; script PRESENT 9052 B, logs count 5, tmp absent; absent from HEAD tree; `RUNBOOK-CURRENT` there);
`PHONEREADY25-AUDIT.md` PRESENT settled carried (9735 B; script PRESENT 10742 B, logs count 7, tmp absent; absent from HEAD tree; `RUNBOOK-CURRENT` there);
`PHONEREADY24-AUDIT.md` PRESENT settled carried (10027 B; script PRESENT 10848 B, logs count 7, tmp absent; absent from HEAD tree; `RUNBOOK-CURRENT` there);
`PHOTOREC23-AUDIT.md` PRESENT settled carried (12001 B; script PRESENT 7092 B, logs count 6, tmp absent; absent from HEAD tree; `PHOTO-CURRENT` there);
`PHOTOREC22-AUDIT.md` PRESENT settled carried (12133 B; script PRESENT 7033 B, logs count 6, `tmp/phase-photorec22` ABSENT; absent from HEAD tree);
`PITGATE21-AUDIT.md` PRESENT settled carried (8601 B; script PRESENT 7574 B, logs count 6, tmp absent; absent from HEAD tree);
`PUSH213-AUDIT.md` PRESENT landed carried (4878 B; script `scripts/test-push213.py` PRESENT 10988 B, logs count 4, `tmp/phase-push213` ABSENT; in HEAD tree);
`PUSH212-AUDIT.md` PRESENT landed carried (4557 B; script `scripts/test-push212.py` PRESENT 10883 B, logs count 4, `tmp/phase-push212` ABSENT; in HEAD tree blob `bfd5ba6c95748365f0600f304e924dd9b7601881`);
`PUSH211-AUDIT.md` PRESENT landed carried (script `scripts/test-push211.py` PRESENT; `tmp/phase-push211` ABSENT; in HEAD tree blob `5307aee09c0905ab434762f46d5adbdee70317ff`);
`PHONEREADY23-AUDIT.md` PRESENT settled carried (script `scripts/test-phoneready23.py` PRESENT; `RUNBOOK-CURRENT` there);
`RELEASE123-AUDIT.md` PRESENT settled carried (28629 B; script PRESENT 15995 B, logs count 6, `tmp/phase-release123` ABSENT; absent from HEAD tree);
`STOCKREADY25-AUDIT.md` PRESENT settled carried (11845 B; script `scripts/test-stockready25.py` PRESENT 10146 B, logs count 5, `tmp/phase-stockready25` ABSENT; absent from HEAD tree; `SLOT-ORDER-PROVEN` there);
`acpi/HANGSYNTH111-AUDIT.md` PRESENT settled carried (62400 B; script `scripts/test-hangsynth111.py` PRESENT 11564 B, logs count 5, `tmp/phase-hangsynth111` ABSENT; absent from HEAD tree; `READINESS-CHAIN: PASS-L5` there).
HEAD changed since STATUS124 snapshot (`009c477a449a1fbaadc9e71482cc885f16ab98ff` → `9f1a63bbc616fb0cc4f5dc882052480826226c56`),
remote value changed with HEAD (remote `9f1a63bbc616fb0cc4f5dc882052480826226c56` == local `9f1a63bbc616fb0cc4f5dc882052480826226c56`, `0 0` at same HEAD, equality verdict unchanged),
and the disk value moved among STATUS124 claims (§Delta C7 only besides C1, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE126-settled
folds none; RELEASE127-absent
folds none;
RELEASE125-settled
folds none;
HANGSYNTH113-settled
folds none;
STOCKSESS26-present
folds none;
DEVSESS25-settled-carried
folds none;
PUSH215-absent folds none;
PUSH214-settled folds none;
PITGATE22-settled-carried folds none;
RELEASE124-settled-carried folds none;
STOCKSESS25-settled-carried folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `9f1a63b`; HEADshort token `9f1a63bb`; HEAD full
  `9f1a63bbc616fb0cc4f5dc882052480826226c56` (inventory log), parent
  `009c477a449a1fbaadc9e71482cc885f16ab98ff` (token `009c477a`,
  short token `009c477`, subject
  `work: push212 record, status119, release113, health139, assets126, tmpimage114`,
  12 files changed, 2923 insertions(+)), whose parent is
  `437b933caa2ab39f2e68739c390f9240540a5a6b` (token `437b933c`,
  short token `437b933`, subject `work: push211 record, status118, release112, health138, assets125, tmpimage113`,
  12 files changed, 2945 insertions(+)), whose parent is
  `9b82943028066302ccad63b343d586807c9932da` (token `9b829430`,
  short token `9b82943`, subject `work: push210 record, status117, release111, health137, assets124, tmpimage112`,
  12 files changed, 3086 insertions(+)), whose parent is
  `253b0e49796818e2684e4449d04b18ab2a030281` (token `253b0e49`,
  short token `253b0e4`, subject `work: push209 record, status116, release110, health136, assets123, tmpimage111`,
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
  `work: push213 record, status120, release114, health140, assets127, tmpimage115`.
  Bundle = ASSETS127/HEALTH140/PUSH213/RELEASE114/STATUS120/TMPIMAGE115 audits + scripts incl.
  `scripts/test-status120.py` in stat (12 files changed, 2982 insertions(+))
  (inventory `show --stat`). `RELEASE127-AUDIT.md` /
  `acpi/HANGSYNTH113-AUDIT.md` / `STOCKSESS26-AUDIT.md` / `PUSH215-AUDIT.md` / `PUSH214-AUDIT.md` / `PHONEREADY25-AUDIT.md` / `PHOTOREC23-AUDIT.md` / `RELEASE126-AUDIT.md` /
  `RELEASE125-AUDIT.md` /
  `STOCKREADY27-AUDIT.md` /
  `STATUS124-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the bundle (absent from HEAD tree).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS124 headline HEAD was `009c477a449a1fbaadc9e71482cc885f16ab98ff`
  — HEAD changed since (C1 CHANGED). Attribution:
  subjects quoted above and the 12-file bundles; PUSH215 audit absent at snapshot not in HEAD tree (successor recheck if its files land as a bundle — brief-expected start token `9f1a63bb` for PUSH215, HEAD at snapshot token `9f1a63bb`).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `ls-remote origin HEAD = 9f1a63bbc616fb0cc4f5dc882052480826226c56`
  == local HEAD full SHA `9f1a63bbc616fb0cc4f5dc882052480826226c56` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED equality verdict at actual HEAD token `9f1a63bb`;
  remote value changed with HEAD).
- STATUS124 sibling snapshot-or-absent PRESENT settled:
  `STATUS124-AUDIT.md` PRESENT at snapshot (54135 B, 545 lines; script `scripts/test-status124.py` PRESENT 18788 B at snapshot;
  `logs/phase-status124-*` count 5 at snapshot;
  `tmp/phase-status124` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7921725440` start / `7921393664` end there. Folds no gate flip.
- RELEASE127 sibling snapshot-or-absent ABSENT:
  `RELEASE127-AUDIT.md` ABSENT at snapshot (audit ABSENT; script `scripts/test-release127.py` ABSENT at snapshot;
  `logs/phase-release127-*` count 1 at snapshot;
  `tmp/phase-release127` ABSENT at snapshot; absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — snapshot-or-absent absent at snapshot; folds no gate flip at snapshot.
- RELEASE126 sibling snapshot-or-absent PRESENT settled:
  `RELEASE126-AUDIT.md` PRESENT at snapshot (28794 B, 156 lines; script `scripts/test-release126.py` PRESENT 15458 B at snapshot;
  `logs/phase-release126-*` count 5 at snapshot;
  `tmp/phase-release126` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `CHAIN-STATE-CHANGED: 0` there. Folds no gate flip.
- RELEASE125 sibling snapshot-or-absent PRESENT settled:
  `RELEASE125-AUDIT.md` PRESENT at snapshot (28731 B, 149 lines; script `scripts/test-release125.py` PRESENT 14730 B at snapshot;
  `logs/phase-release125-*` count 5 at snapshot;
  `tmp/phase-release125` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — was ABSENT at STATUS124 snapshot. `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `CHAIN-STATE-CHANGED: 0` there. Folds no gate flip.
- HANGSYNTH113 sibling snapshot-or-absent PRESENT settled:
  `acpi/HANGSYNTH113-AUDIT.md` PRESENT at snapshot (50109 B, 361 lines; script `scripts/test-hangsynth113.py` PRESENT 9845 B at snapshot;
  `logs/phase-hangsynth113-*` count 6 at snapshot;
  `tmp/phase-hangsynth113` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip at snapshot.
- STOCKSESS26 sibling snapshot-or-absent PRESENT at snapshot:
  `STOCKSESS26-AUDIT.md` PRESENT at snapshot (12145 B, 148 lines; script `scripts/test-stocksess26.py` PRESENT 9574 B at snapshot;
  `logs/phase-stocksess26-*` count 1 at snapshot;
  `tmp/phase-stocksess26` PRESENT at snapshot (count 0); absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — `SPEC-CURRENT`, `STALE: 0`, `SLOT-ORDER-PROVEN` there as found, HEAD token `9f1a63bbc616fb0cc4f5dc882052480826226c56` there. Folds no gate flip at snapshot.
- PUSH215 sibling snapshot-or-absent ABSENT:
  `PUSH215-AUDIT.md` ABSENT at snapshot (audit ABSENT; script `scripts/test-push215.py` ABSENT at snapshot;
  `logs/phase-push215-*` count 0 at snapshot;
  `tmp/phase-push215` PRESENT at snapshot (count 2) = lane in-flight; absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — brief-expected start HEAD token `9f1a63bb` expected for PUSH215 (brief), actual HEAD at snapshot `9f1a63bbc616fb0cc4f5dc882052480826226c56` (token `9f1a63bb`), one commit landed since STATUS124; successor recheck, not folded.
- PUSH214 sibling snapshot-or-absent PRESENT settled:
  `PUSH214-AUDIT.md` PRESENT at snapshot (4505 B, 50 lines; script `scripts/test-push214.py` PRESENT 10770 B at snapshot;
  `logs/phase-push214-*` count 4 at snapshot;
  `tmp/phase-push214` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — was ABSENT at STATUS124 snapshot, now settled; its commit `9f1a63bbc616fb0cc4f5dc882052480826226c56` is HEAD. Folds no gate flip.
- DEVSESS25 sibling snapshot-or-absent PRESENT settled carried:
  `DEVSESS25-AUDIT.md` PRESENT at snapshot (18638 B, 145 lines; script `scripts/test-devsess25.py` PRESENT 4025 B at snapshot;
  `logs/phase-devsess25-*` count 7 at snapshot;
  `tmp/phase-devsess25` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — `SPEC-CURRENT` there as found, HEAD token `009c477a449a1fbaadc9e71482cc885f16ab98ff` there. Folds no gate flip.
- PITGATE22 sibling snapshot-or-absent PRESENT settled carried:
  `PITGATE22-AUDIT.md` PRESENT at snapshot (8601 B, 175 lines; script `scripts/test-pitgate22.py` PRESENT 7574 B at snapshot;
  `logs/phase-pitgate22-*` count 6 at snapshot;
  `tmp/phase-pitgate22` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — `Flash STOP unchanged:` there as found. Folds no gate flip.
- RELEASE124 sibling snapshot-or-absent PRESENT settled carried:
  `RELEASE124-AUDIT.md` PRESENT at snapshot (28617 B, 158 lines; script `scripts/test-release124.py` PRESENT 15983 B at snapshot;
  `logs/phase-release124-*` count 5 at snapshot;
  `tmp/phase-release124` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — was PRESENT settled at STATUS124 snapshot. `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `CHAIN-STATE-CHANGED: 0` there. Folds no gate flip.
- RELEASE123 sibling snapshot-or-absent PRESENT settled carried:
  `RELEASE123-AUDIT.md` PRESENT at snapshot (28629 B, 159 lines; script `scripts/test-release123.py` PRESENT 15995 B at snapshot;
  `logs/phase-release123-*` count 6 at snapshot;
  `tmp/phase-release123` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `CHAIN-STATE-CHANGED: 0` there. Folds no gate flip.
- HANGSYNTH112 sibling snapshot-or-absent PRESENT settled carried:
  `acpi/HANGSYNTH112-AUDIT.md` PRESENT at snapshot (45793 B, 350 lines; script `scripts/test-hangsynth112.py` PRESENT 9735 B at snapshot;
  `logs/phase-hangsynth112-*` count 6 at snapshot;
  `tmp/phase-hangsynth112` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- STOCKSESS25 sibling snapshot-or-absent PRESENT settled carried:
  `STOCKSESS25-AUDIT.md` PRESENT at snapshot (11644 B, 138 lines; script `scripts/test-stocksess25.py` PRESENT 9440 B at snapshot;
  `logs/phase-stocksess25-*` count 5 at snapshot;
  `tmp/phase-stocksess25` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — `SPEC-CURRENT`, `STALE: 0` there as found. Folds no gate flip.
- STOCKREADY27 sibling snapshot-or-absent PRESENT settled carried:
  `STOCKREADY27-AUDIT.md` PRESENT at snapshot (9020 B, 118 lines; script `scripts/test-stockready27.py` PRESENT 9111 B at snapshot;
  `logs/phase-stockready27-*` count 5 at snapshot;
  `tmp/phase-stockready27` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — `RUNBOOK-CURRENT`, `STALE: 0` there as found. Folds no gate flip.
- STOCKREADY26 sibling snapshot-or-absent PRESENT settled carried:
  `STOCKREADY26-AUDIT.md` PRESENT at snapshot (8814 B, 114 lines; script `scripts/test-stockready26.py` PRESENT 9052 B at snapshot;
  `logs/phase-stockready26-*` count 5 at snapshot;
  `tmp/phase-stockready26` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — `RUNBOOK-CURRENT`, `STALE: 0` there as found. Folds no gate flip.
- PHONEREADY25 sibling snapshot-or-absent PRESENT settled carried:
  `PHONEREADY25-AUDIT.md` PRESENT at snapshot (9735 B, 117 lines; script `scripts/test-phoneready25.py` PRESENT 10742 B at snapshot;
  `logs/phase-phoneready25-*` count 7 at snapshot;
  `tmp/phase-phoneready25` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — `RUNBOOK-CURRENT`, `STALE: 0` there as found. Folds no gate flip.
- PHONEREADY24 sibling snapshot-or-absent PRESENT settled carried:
  `PHONEREADY24-AUDIT.md` PRESENT at snapshot (10027 B, 121 lines; script `scripts/test-phoneready24.py` PRESENT 10848 B at snapshot;
  `logs/phase-phoneready24-*` count 7 at snapshot;
  `tmp/phase-phoneready24` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — `RUNBOOK-CURRENT`, `STALE: 0` there as found. Folds no gate flip.
- PITGATE21 sibling snapshot-or-absent PRESENT settled carried:
  `PITGATE21-AUDIT.md` PRESENT at snapshot (8601 B, 175 lines; script `scripts/test-pitgate21.py` PRESENT 7574 B at snapshot;
  `logs/phase-pitgate21-*` count 6 at snapshot;
  `tmp/phase-pitgate21` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`) — `Flash STOP unchanged:` there as found. Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (same blob as STATUS124). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS124). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS124 HEAD `009c477a449a1fbaadc9e71482cc885f16ab98ff`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS124 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS124. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS124 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found)):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS/STOCKSESS lanes, no photo landed. PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE126 settled folds no photo; RELEASE127 absent folds no photo; RELEASE125 settled folds no photo; HANGSYNTH113 settled folds no photo; STOCKSESS26 present folds no photo; PUSH215 absent folds no photo; PUSH214 settled folds no photo; PHOTOREC23 settled folds no photo; DEVSESS25 settled carried folds no photo; PITGATE22 settled carried folds no photo; STOCKREADY27 settled carried folds no photo; PUSH213 landed-at-HEAD folds no photo; PHOTOREC19 settled carried folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE126-settled/
   RELEASE127-absent/RELEASE125-settled/HANGSYNTH113-settled/STOCKSESS26-present/PUSH215-absent/PUSH214-settled/PHOTOREC23-settled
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
   PITGATE forms via PITGATE22 settled carried and PITGATE21 settled carried restate the same 389 B rc2 STOP form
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
presence does not satisfy a real-dir link. STATUS124 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS125 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS124 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS124 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH113-AUDIT.md` PRESENT settled at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE126 settled release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there; DEVSESS25 settled carried folds none; PITGATE22 settled carried folds none; RELEASE127 absent folds none. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS124,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH113 settled at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE126 settled, carried). Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS124 live `7921725440`, margin `+479805440`;
  STATUS124 end `7921393664`, margin `+479473664`;
  STATUS123 live `7932395520`, margin `+490475520`;
  STATUS123 end `7932284928`, margin `+490364928`;
  STATUS122 live `7938113536`, margin `+496193536`;
  STATUS122 end `7938113536`, margin `+496193536`;
  gate `7441920000`.
  delta STATUS125-start vs STATUS124-start `-35024896`, STATUS125-start vs STATUS124-end `-34693120`, STATUS125-end vs STATUS124-start `-3420160`, STATUS125-end vs STATUS124-end `-3088384`, STATUS125 within-lane end-vs-start `31604736`, STATUS124 within-lane end-vs-start `-331776`, STATUS123 within-lane end-vs-start `-110592`, STATUS122 within-lane end-vs-start `0`, STATUS123-start vs STATUS122-start `-5718016`, STATUS123-end vs STATUS122-start `-5828608`.
  (older carried values via STATUS124 §Disk, not re-counted here.)
- Live at STATUS125 inventory start: `DF_FREE 7886700544`, margin
  `+444780544` vs gate `7441920000` at 2026-12-12T06:55:01.632765+02:00
  snapshot (inventory log). Trend vs STATUS124 start:
  `7886700544-7921725440=-35024896` free (delta token `-35024896`).
  Second snapshot at inventory end: `7918305280`, margin `+476385280`
  at 2026-12-12T06:55:02.856713+02:00,
  delta vs start `31604736` (volatile within-lane, concurrent lanes),
  delta vs STATUS124 start `-3420160`, delta vs STATUS124 end `-3088384`,
  start delta vs STATUS124 end `-34693120`. STATUS124 within-lane carried:
  end vs start `-331776`. Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS125
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS124→125 delta `-35024896` folds no growth claim;
  re-measure live before any build.
- RELEASE126-settled/RELEASE127-absent/HANGSYNTH113-settled/STOCKSESS26-present/PUSH215-absent siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed in window (HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`),
  bundle is the 12-file push213 record bundle, no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS125 snapshot
  2026-12-12T06:55:01.632765+02:00 remaining-hours note (measured at
  snapshot inventory trio line): LIVE remaining
  `13.53` h to the fd10 20:26 crossing (`13:31` remaining, 48695 s),
  `13.53` h to the pack10 20:26 crossing (`13:31` remaining, 48709 s),
  `15.03` h to the 21:56 crossing (`15:01` remaining, 54110 s)
  today 2026-12-12 (+02:00). STATUS124 carried remaining tokens:
  `13.57` / `13.58` / `15.08` / `13:34` / `15:04` / `48862` / `48876` / `54277`. STATUS123 carried remaining tokens:
  `13.61` / `13.62` / `15.12` / `13:36` / `13:37` / `15:07` / `49010` / `49024` / `54425`. STATUS122 carried remaining tokens: `13.64` / `13.65` / `15.15` / `13:38` / `15:08` / `49116` / `49130` / `54531`. STATUS121 carried remaining tokens: `13.68` / `15.18` / `13:40` / `15:10` / `49241` / `49255` / `54656`. No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE126 settled / RELEASE125 settled carried form at snapshot)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE126-AUDIT.md` PRESENT
settled at snapshot (28794 B, 156 lines, script `scripts/test-release126.py` PRESENT 15458 B, logs count 5, tmp absent, absent from HEAD tree;
gate `CHANGED: 0`, `UNCHANGED: 7`, `CHAIN-STATE-CHANGED: 0` — that lane as found,
at snapshot, no gate flip).
`RELEASE127-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT, logs count 1, tmp absent, absent from HEAD tree) folds none new.
`RELEASE125-AUDIT.md` PRESENT settled carried at snapshot (28731 B, 149 lines, script `scripts/test-release125.py` PRESENT 14730 B, logs count 5, tmp absent, absent from HEAD tree) folds none new.
`RELEASE124-AUDIT.md` PRESENT settled carried at snapshot (28617 B, 158 lines, script `scripts/test-release124.py` PRESENT 15983 B, logs count 5, tmp absent, absent from HEAD tree) folds none new.
`acpi/HANGSYNTH113-AUDIT.md` PRESENT settled at snapshot (50109 B, 361 lines, script `scripts/test-hangsynth113.py` PRESENT 9845 B, logs count 6, tmp absent, absent from HEAD tree) folds none new.
`acpi/HANGSYNTH112-AUDIT.md` PRESENT settled carried at snapshot (45793 B, 350 lines, script `scripts/test-hangsynth112.py` PRESENT 9735 B, logs count 6, tmp absent, absent from HEAD tree) folds none new.
`STOCKSESS26-AUDIT.md` PRESENT at snapshot (12145 B, 148 lines, script `scripts/test-stocksess26.py` PRESENT 9574 B, logs count 1, tmp present count 0, absent from HEAD tree) folds none new.
`DEVSESS25-AUDIT.md` PRESENT settled carried at snapshot (18638 B, 145 lines, script `scripts/test-devsess25.py` PRESENT 4025 B, logs count 7, tmp absent, absent from HEAD tree) folds none new.
`PITGATE22-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 8601 B, script PRESENT 7574 B, logs count 6, tmp absent, absent from HEAD tree) folds none new.
`PUSH215-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT, logs count 0, tmp present count 2, absent from HEAD tree) folds none new.
`PUSH214-AUDIT.md` PRESENT settled at snapshot (4505 B, 50 lines, script `scripts/test-push214.py` PRESENT 10770 B, logs count 4, tmp absent, absent from HEAD tree) folds none new.
`PUSH213-AUDIT.md` PRESENT landed-at-HEAD folds none new.
`STOCKSESS25-AUDIT.md` PRESENT settled carried at snapshot (11644 B, 138 lines, script `scripts/test-stocksess25.py` PRESENT 9440 B, logs count 5, tmp absent, absent from HEAD tree) folds none new.
`PHONEREADY25-AUDIT.md` PRESENT settled carried at snapshot (9735 B, 117 lines, script `scripts/test-phoneready25.py` PRESENT 10742 B, logs count 7, tmp absent, absent from HEAD tree) folds none new.
`PHOTOREC23-AUDIT.md` PRESENT settled carried at snapshot (12001 B, 125 lines, script `scripts/test-photorec23.py` PRESENT 7092 B, logs count 6, tmp absent, absent from HEAD tree) folds none new.
`PITGATE21-AUDIT.md` PRESENT settled carried at snapshot (8601 B, 175 lines, script PRESENT 7574 B, logs count 6, tmp absent, absent from HEAD tree) folds none new.
`acpi/HANGSYNTH110-AUDIT.md` PRESENT settled carried folds none new.
`PHONEREADY23-AUDIT.md` PRESENT settled carried folds none new.
`OUTCOME-CURRENT` carried re-validation folds none new.
Neither HEAD (`9f1a63bbc616fb0cc4f5dc882052480826226c56`, subject quoted C1, one commit since STATUS124) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE126 settled nor
RELEASE127 absent nor
RELEASE125 settled carried at snapshot nor
RELEASE124 settled carried at snapshot nor
HANGSYNTH113 settled at snapshot nor
STOCKSESS26 present at snapshot nor
DEVSESS25 settled carried at snapshot nor
PUSH214 settled nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status125.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `9f1a63bb` + short token `9f1a63b`
  + full SHA `9f1a63bbc616fb0cc4f5dc882052480826226c56` as found, parent
  token `009c477a` + short token `009c477` + full SHA
  `009c477a449a1fbaadc9e71482cc885f16ab98ff`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot token
  (`ls-remote origin HEAD = 9f1a63bbc616fb0cc4f5dc882052480826226c56` == HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56`, `0 0`, equality verdict unchanged),
  disk tokens `7886700544` / `444780544` / `7918305280` / `476385280` / `-35024896` / `-3420160` / `-34693120` / `-3088384` / `31604736` / `7921725440` / `479805440` / `7921393664` / `479473664` / `-331776` / `7932395520` / `490475520` / `7932284928` / `490364928` / `7938113536` / `496193536` / `7441920000` / `8111595520` / `8804466688`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `13.53` / `15.03` / `13:31` / `15:01` / `48695` /
  `48709` / `54110` / `13.57` / `13.58` / `15.08` / `13:34` / `15:04` / `48862` /
  `48876` / `54277` / `13.61` / `13.62` / `15.12` / `13:36` / `13:37` / `15:07` / `49010` /
  `49024` / `54425` / `13.64` / `13.65` / `15.15` / `13:38` / `15:08` / `49116` /
  `49130` / `54531`,
  snapshot time `2026-12-12T06:55:01.632765+02:00` / `2026-12-12T06:55:02.856713+02:00` / `2026-12-12T06:52:14.976117+02:00` / `2026-12-12T06:52:16.661344+02:00`), named-source tokens per
  source file (STATUS124, RELEASE126 settled, RELEASE127 absent-form via STATUS124-carried tokens not asserted, RELEASE125 settled carried, RELEASE124 settled carried, HANGSYNTH113 settled, HANGSYNTH112 settled carried, HANGSYNTH110 settled carried, PHOTOREC23 settled, PHOTOREC22 settled carried, PITGATE22 settled carried, PITGATE21 settled carried, DEVSESS25 settled carried, STOCKSESS26 present, STOCKSESS25 settled carried, PHONEREADY25 settled, PHONEREADY24 settled carried, PUSH214 settled, PUSH213 landed-at-HEAD, PUSH212 landed, STOCKREADY27 settled, PHONEREADY23 settled carried, PHOTOREC19 settled carried, PITGATE20 settled carried, STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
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
  RELEASE127/STOCKSESS26/PUSH215; sibling audit presence snapshot-only, not asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status125/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status125.py` rc0
  `RESULT PASS` (`logs/phase-status125-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status125.py --seed` rc1
  FAIL on flipped token (`logs/phase-status125-seed.log`).
- Cleanup: `tmp/phase-status125/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status125-pass-postclean.log`,
  `logs/phase-status125-cleanup.log`).
