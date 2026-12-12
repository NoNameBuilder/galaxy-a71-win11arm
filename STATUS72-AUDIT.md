# STATUS72-AUDIT — status delta since STATUS71 (report only)

Lane STATUS72. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status72/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status72-*.log`. Harness: `scripts/test-status72.py`.

Inventory snapshot `logs/phase-status72-inventory.log`, snapshot
2026-12-12T04:39:19.280395+02:00 this lane (frozen; values are that
snapshot, not a live claim after it; inventory end
2026-12-12T04:39:19.997526+02:00). Concurrent siblings at freeze:

- HEAD is commit `36cbb96` (§Git; actual
  `36cbb9636f2256aaafe85f37249f2a323549e95e` as found, HEADshort token
  `36cbb963`, short=7 token `36cbb96`; attribution by `git log` subject
  quoted in C1 and by the 8-file bundle list in `show --stat` §Git;
  `PUSH163-AUDIT.md` PRESENT committed @HEAD,
  `RELEASE62-AUDIT.md` PRESENT committed @HEAD,
  `STATUS71-AUDIT.md` PRESENT at snapshot (absent from HEAD tree),
  `acpi/HANGSYNTH63-AUDIT.md` PRESENT at snapshot,
  `OUTCOMERC6-AUDIT.md` PRESENT at snapshot.
  One commit landed since STATUS71 freeze (`9c3d5ffa410b84f2a90885fe2502bff4c666758b`):
  HEAD now `36cbb9636f2256aaafe85f37249f2a323549e95e`, parent
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b` (token `9c3d5ffa`, short token `9c3d5ff` — STATUS71 HEAD, now parent),
  grandparent `cc38b5bb577b829aeac3ee33512d49beff0aa393` (token `cc38b5bb`, short token `cc38b5b`),
  great-grandparent `d8f87e528cec20dd158bd5cbac672e2c0bd57567` (token `d8f87e52`, short token `d8f87e5`),
  great-great-grandparent `cfdbd53255a7923924e467483b7e52ccb9d1950f` (token `cfdbd532`, short token `cfdbd53`).
  `PUSH163-AUDIT.md` PRESENT committed @HEAD naming commit
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b` — that commit is parent;
  HEAD `36cbb9636f2256aaafe85f37249f2a323549e95e` bundle (subject
  `work: push163 record, status71, release63, health90, assets77, tmpimage65`)
  is `ASSETS77-AUDIT.md` + `HEALTH90-AUDIT.md` + `PUSH163-AUDIT.md` +
  `TMPIMAGE65-AUDIT.md` + their scripts incl.
  `scripts/test-release63.py` (8 files in `show --stat` §Git) —
  `STATUS72-AUDIT.md`, `STATUS71-AUDIT.md`, `RELEASE63-AUDIT.md`,
  `acpi/HANGSYNTH63-AUDIT.md`, `OUTCOMERC6-AUDIT.md` and
  `PUSH164-AUDIT.md` are NOT in that bundle and are absent from the
  HEAD tree at freeze (only `scripts/test-release63.py` from the
  RELEASE63 lane is in the bundle; audit itself absent).
  `PUSH164-AUDIT.md` ABSENT at snapshot may land after the snapshot
  (start HEAD `9c3d5ffa410b84f2a90885fe2502bff4c666758b` per spawn token `9c3d5ffa`);
  a landing after the snapshot is a successor-lane recheck, not folded.
- `STATUS71-AUDIT.md` PRESENT at snapshot (44685 B, 539 lines —
  `CLAIMS: 13`, `CHANGED: 2`, `UNCHANGED: 11`, disk `8388202496`, HEAD
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b`); script PRESENT 15024 B,
  logs count 6, `tmp/phase-status71` absent = lane cleaned, absent from
  HEAD tree at HEAD `36cbb9636f2256aaafe85f37249f2a323549e95e`.
  Baseline for this delta.
- `RELEASE63-AUDIT.md` ABSENT at snapshot (script PRESENT 16297 B
  committed @HEAD blob `e4bc9711db3cf68d5f87771db312a4660d5b7f3f` in
  `36cbb963` bundle, logs count 1, `tmp/phase-release63` PRESENT at
  snapshot = lane in-flight) — snapshot-or-absent absent, absent from
  HEAD tree. Folds no gate flip here.
- `RELEASE62-AUDIT.md` PRESENT committed @HEAD (29037 B, 272 lines;
  blob `9d65a0c3dd14ab49f7d93df4e35098de3e698441` @HEAD; in `9c3d5ffa`
  bundle; script PRESENT 16077 B, logs count 5, `tmp/phase-release62`
  absent = lane cleaned). Gate `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `BLOCKER-REFINED: 0` (that lane). Folds no gate flip here.
- `acpi/HANGSYNTH63-AUDIT.md` PRESENT at snapshot (33983 B, 406 lines;
  script ABSENT at snapshot, logs count 1, `tmp/phase-hangsynth63`
  PRESENT at snapshot = lane in-flight) — snapshot-or-absent present,
  absent from HEAD tree at HEAD
  `36cbb9636f2256aaafe85f37249f2a323549e95e`. Gate form there
  `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` (that lane at snapshot);
  folds no gate flip here.
  `acpi/HANGSYNTH62-AUDIT.md` PRESENT at snapshot settled (35405 B, 435 lines;
  `PASS-L5`, `DELTA-ROWS: 1` there). `acpi/HANGSYNTH60-AUDIT.md` PRESENT committed @HEAD carried.
- `OUTCOMERC6-AUDIT.md` PRESENT at snapshot (6319 B, 90 lines; script
  ABSENT at snapshot, logs count 1, `tmp/phase-outcomerc6` PRESENT at
  snapshot = lane in-flight) — snapshot-or-absent present, absent from
  HEAD tree at HEAD `36cbb9636f2256aaafe85f37249f2a323549e95e`; verdict
  there `OUTCOME-CURRENT` (that lane). Folds no gate flip here.
  `OUTCOMERC5-AUDIT.md` PRESENT carried (6205 B, 89 lines; `OUTCOME-CURRENT` there).
- `PUSH164-AUDIT.md` ABSENT at snapshot (script PRESENT 10168 B, logs
  count 2, `tmp/phase-push164` PRESENT at snapshot = lane in-flight) —
  snapshot-or-absent absent, absent from HEAD tree at HEAD
  `36cbb9636f2256aaafe85f37249f2a323549e95e`; start HEAD token `9c3d5ffa` per spawn
  (`9c3d5ffa410b84f2a90885fe2502bff4c666758b`).
  PUSH164 may land after the snapshot; a landing after the snapshot is
  a successor-lane recheck, not folded.
- `PUSH163-AUDIT.md` PRESENT committed @HEAD (4090 B, 51 lines; blob
  `ee4aaf2492368c2ceefdcb69145061a0ce01eeb4` @HEAD; in `36cbb963` bundle;
  script PRESENT 10294 B blob `acfd445654a6ca1d6572755a15d3a454a18f0266`, logs count 3, `tmp/phase-push163` absent = lane
  cleaned); records commit `9c3d5ffa410b84f2a90885fe2502bff4c666758b` (parent),
  start HEAD `cc38b5bb577b829aeac3ee33512d49beff0aa393` per its audit.
- `PUSH162-AUDIT.md` PRESENT committed @HEAD carried (4101 B, 51 lines; in `9c3d5ffa` bundle).
- `PHONEREADY10-AUDIT.md` PRESENT carried (8292 B, 103 lines; `RUNBOOK-CURRENT` there).
- `PITGATE9-AUDIT.md` PRESENT carried settled (8325 B, 174 lines).
- `OUTCOME@HEAD` GUIDE46 form blob `74611f380e021ed249bc37bda2df85a14659f77d`
  UNCHANGED at HEAD `36cbb9636f2256aaafe85f37249f2a323549e95e` (§Git, same blob as STATUS71).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS71 claim → current evidence token → verdict)

| # | STATUS71 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `9c3d5ff`, full `9c3d5ffa410b84f2a90885fe2502bff4c666758b` (HEADshort-as-found token `9c3d5ffa`); parent `cc38b5bb577b829aeac3ee33512d49beff0aa393` (token `cc38b5bb`), grandparent `d8f87e528cec20dd158bd5cbac672e2c0bd57567` (token `d8f87e52`), great-grandparent `cfdbd53255a7923924e467483b7e52ccb9d1950f` (token `cfdbd532`), great-great-grandparent `88539c51d96bc075d0d8d3593b4fab2a32d5b63c` (token `88539c51`); HEAD subject `work: push162 record, status70, release62, assets76, tmpimage64`, 13 files changed, 3243 insertions(+) (`STATUS71-AUDIT.md` C1) | HEAD short `36cbb96`, full `36cbb9636f2256aaafe85f37249f2a323549e95e` (HEADshort-as-found token `36cbb963`); parent `9c3d5ffa410b84f2a90885fe2502bff4c666758b` (token `9c3d5ffa`, short token `9c3d5ff` — STATUS71 HEAD, now parent), grandparent `cc38b5bb577b829aeac3ee33512d49beff0aa393` (token `cc38b5bb`, short token `cc38b5b`), great-grandparent `d8f87e528cec20dd158bd5cbac672e2c0bd57567` (token `d8f87e52`, short token `d8f87e5`), great-great-grandparent `cfdbd53255a7923924e467483b7e52ccb9d1950f` (token `cfdbd532`, short token `cfdbd53`); HEAD subject (quoted): `work: push163 record, status71, release63, health90, assets77, tmpimage65`, 8 files changed, 1728 insertions(+). Parent subject: `work: push162 record, status70, release62, assets76, tmpimage64`, 13 files changed, 3243 insertions(+). Grandparent subject: `work: push161 record, status69, release61, health89, assets75, tmpimage63`, 12 files changed, 2872 insertions(+). Great-grandparent subject: `work: push160 record, status68, release60, health88, assets74, tmpimage62`, 12 files changed, 2770 insertions(+). One commit landed since STATUS71 freeze: HEAD `36cbb9636f2256aaafe85f37249f2a323549e95e` bundle is the 8-file list in `show --stat` §Git — `ASSETS77-AUDIT.md` + `HEALTH90-AUDIT.md` + `PUSH163-AUDIT.md` + `TMPIMAGE65-AUDIT.md` + scripts incl. `scripts/test-release63.py`. `STATUS71-AUDIT.md` PRESENT at snapshot, script PRESENT, logs count 6, tmp absent cleaned, absent from HEAD tree; `RELEASE63-AUDIT.md` ABSENT at snapshot, script PRESENT committed @HEAD, logs count 1, tmp present in-flight, absent from HEAD tree; `acpi/HANGSYNTH63-AUDIT.md` PRESENT at snapshot, script ABSENT, logs count 1, tmp present in-flight, absent from HEAD tree; `OUTCOMERC6-AUDIT.md` PRESENT at snapshot, script ABSENT, logs count 1, tmp present in-flight, absent from HEAD tree; `PUSH164-AUDIT.md` ABSENT at snapshot, script PRESENT, logs count 2, tmp present in-flight, absent from HEAD tree, start HEAD token `9c3d5ffa`; `PUSH163-AUDIT.md` PRESENT committed @HEAD in `36cbb963` bundle — completions after the snapshot are successor-lane rechecks, not folded. `BISECT@HEAD` GUIDE45 form YES at HEAD `36cbb9636f2256aaafe85f37249f2a323549e95e` (blob `1953befa2a331ecf11a21f11f513eff956205fe3`, §Git — same blob as STATUS71). `STOCK-READY@HEAD` blob UNCHANGED `a53d838467c59777db39af1beebf2a6fb5510557`. `TEST-GUIDE@HEAD` blob UNCHANGED `0c4f678d3deea7d79aa92280b68e416903f8e75c`. `PHONE-READY@HEAD` blob UNCHANGED `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form. `OUTCOME@HEAD` GUIDE46 form YES at HEAD `36cbb9636f2256aaafe85f37249f2a323549e95e` (blob `74611f380e021ed249bc37bda2df85a14659f77d`, §Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS71-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS71 carried) | UNCHANGED |
| C3 | Remote equality at STATUS71 snapshot: `git ls-remote origin HEAD = 9c3d5ffa410b84f2a90885fe2502bff4c666758b` == local HEAD full SHA `9c3d5ffa410b84f2a90885fe2502bff4c666758b`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS71-AUDIT.md` C3) | Equality relation UNCHANGED, SHA token moved with C1: `git ls-remote origin HEAD = 36cbb9636f2256aaafe85f37249f2a323549e95e` == local HEAD full SHA `36cbb9636f2256aaafe85f37249f2a323549e95e` at snapshot 2026-12-12T04:39:19.280395+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0`. A later landing/push after the snapshot is a successor-lane recheck, not folded here | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS71-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE62 device gates remain blocked form as found there; RELEASE63 absent folds no photo; HANGSYNTH63 folds no photo; OUTCOMERC6 folds no photo (OUTCOME-CURRENT words only); PHONEREADY10 folds no photo (RUNBOOK-CURRENT words only) | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS71-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS71; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS71-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot (inventory log) | UNCHANGED |
| C7 | Live disk `8388202496` margin `+946282496` vs gate `7441920000`, delta `-8093696` vs STATUS70 start (`STATUS71-AUDIT.md` C7) | STATUS72 live `8375595008` margin `+933675008` at 2026-12-12T04:39:19.280395+02:00 snapshot (inventory log; §Disk). STATUS71 `8388202496` / `946282496` carried; delta `-12607488` vs STATUS71 start. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS71-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all four living docs: blobs at HEAD `36cbb9636f2256aaafe85f37249f2a323549e95e` identical to STATUS71 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 (harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate; PITGATE9 restates live dump 389 B junk rc2 there) — BOOT size UNKNOWN on device, flash gated separately. BISECT@HEAD GUIDE45 form keeps the BOOT gate line `:63` byte-preserved. 67108864 size-GO ≠ flash GO STOP | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS71-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `36cbb9636f2256aaafe85f37249f2a323549e95e` (no new bundle touches PHONE-READY, §Git); PHONEREADY10 PRESENT carried (`RUNBOOK-CURRENT` there @`9c3d5ffa`) folds no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS71-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE62 `PASS: 0 BLOCKED: 7` is a release-gate verdict, not a FLASHDRY G1–G3 closure; RELEASE63 absent folds none; PITGATE9 device-gate refresh is not a FLASHDRY G1–G3 closure; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE62-AUDIT.md` PRESENT committed @HEAD settled, gate form there; `RELEASE61-AUDIT.md` PRESENT committed @HEAD settled, gate form there (`STATUS71-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE63-AUDIT.md` ABSENT at snapshot (script PRESENT committed @HEAD blob `e4bc9711…`, logs count 1, tmp present in-flight, absent from HEAD tree) folds no new gate verdict; carried committed form `RELEASE62-AUDIT.md` PRESENT committed @HEAD (29037 B, 272 lines, script PRESENT 16077 B, logs count 5, tmp absent cleaned, blob `9d65a0c3…` @HEAD), `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` (that lane), not re-counted. `RELEASE61-AUDIT.md` PRESENT committed carried same gate form there, not re-counted. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS71-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS71 carried + live readlink this lane). No fetch verdict since STATUS71 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH62/HANGSYNTH61 (`STATUS71-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH63-AUDIT.md` PRESENT at snapshot (script ABSENT at snapshot, `DELTA-ROWS: 1`) and `acpi/HANGSYNTH62-AUDIT.md` PRESENT carried settled, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE62 PRESENT (`CHAIN-STATE-CHANGED: 0` there). No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS71. L5 PASS-BUILD
(STATUS71) stands; RELEASE62 release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH63
carries the same `PASS-L5` fact.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS71 snapshot (04:37:25, HEAD `9c3d5ffa410b84f2a90885fe2502bff4c666758b`):
`STATUS71-AUDIT.md` PRESENT at snapshot (44685 B; script PRESENT
15024 B, logs count 6, tmp absent = lane cleaned; absent from HEAD tree);
`RELEASE63-AUDIT.md` ABSENT at snapshot (script PRESENT 16297 B committed
@HEAD blob `e4bc9711…` in `36cbb963` bundle, logs count 1, tmp present in-flight);
`RELEASE62-AUDIT.md` PRESENT committed @HEAD carried (29037 B;
`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` that lane;
blob `9d65a0c3…` @HEAD);
`acpi/HANGSYNTH63-AUDIT.md` PRESENT at snapshot (33983 B; script ABSENT,
logs count 1, tmp present in-flight at snapshot;
`READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` that lane; absent from HEAD tree);
`acpi/HANGSYNTH62-AUDIT.md` PRESENT carried settled (35405 B; `PASS-L5`, `DELTA-ROWS: 1` that lane; absent from HEAD tree);
`OUTCOMERC6-AUDIT.md` PRESENT at snapshot (6319 B; script ABSENT, logs count 1, tmp present in-flight;
`OUTCOME-CURRENT` that lane; absent from HEAD tree);
`OUTCOMERC5-AUDIT.md` PRESENT carried (6205 B; `OUTCOME-CURRENT` there);
`PUSH164-AUDIT.md` ABSENT at snapshot (script PRESENT 10168 B, logs count 2, tmp present in-flight at snapshot; start HEAD `9c3d5ffa` per spawn; absent from HEAD tree);
`PUSH163-AUDIT.md` PRESENT committed @HEAD (4090 B; script PRESENT
10294 B, logs count 3, tmp absent = lane cleaned; blob `ee4aaf24…` @HEAD; in `36cbb963` bundle; records commit `9c3d5ffa…`, start HEAD `cc38b5bb` per its audit);
`PUSH162-AUDIT.md` PRESENT committed @HEAD carried (4101 B; in `9c3d5ffa` bundle);
`PHONEREADY10-AUDIT.md` PRESENT carried (8292 B; `RUNBOOK-CURRENT` there);
`PITGATE9-AUDIT.md` PRESENT carried settled (8325 B; dump `size=389` rc2 STOP that lane);
`STATUS70-AUDIT.md` PRESENT committed @HEAD carried (51587 B; blob `273386fa…` @HEAD; in `9c3d5ffa` bundle).
HEAD moved once since STATUS71 snapshot (`9c3d5ffa410b…` → `36cbb9636f2256…`), remote equality still holds, and the
disk value moved among STATUS71 claims (§Delta C1+C7 only, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE63-absent
folds none; RELEASE62-committed gate verdict unchanged; HANGSYNTH63-present folds none;
OUTCOMERC6-present folds none; PHONEREADY10 folds none;
PITGATE9 folds none; PUSH164-absent folds none; PUSH163-committed folds none;
CP/CSC files still missing).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `36cbb96`; HEADshort token `36cbb963`; HEAD full
  `36cbb9636f2256aaafe85f37249f2a323549e95e` (inventory log), parent
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b` (token `9c3d5ffa`, subject
  `work: push162 record, status70, release62, assets76, tmpimage64`,
  13 files changed, 3243 insertions(+)), whose parent is
  `cc38b5bb577b829aeac3ee33512d49beff0aa393` (token `cc38b5bb`,
  subject `work: push161 record, status69, release61, health89, assets75, tmpimage63`,
  12 files changed, 2872 insertions(+)), whose parent
  is `d8f87e528cec20dd158bd5cbac672e2c0bd57567` (token `d8f87e52`,
  subject `work: push160 record, status68, release60, health88, assets74, tmpimage62`,
  12 files changed, 2770 insertions(+)), whose parent is
  `cfdbd53255a7923924e467483b7e52ccb9d1950f` (token `cfdbd532`,
  subject `work: push159 record, status67, release59, health87, assets73, tmpimage61`,
  12 files changed, 2746 insertions(+)).
  HEAD subject at freeze (quoted verbatim from `git log`):
  `work: push163 record, status71, release63, health90, assets77, tmpimage65`.
  Bundle = ASSETS77/HEALTH90/PUSH163/TMPIMAGE65 audits + scripts incl.
  `scripts/test-release63.py`, 8 files changed, 1728 insertions(+)
  (inventory `show --stat`). `STATUS72-AUDIT.md` / `STATUS71-AUDIT.md` /
  `RELEASE63-AUDIT.md` / `acpi/HANGSYNTH63-AUDIT.md` / `OUTCOMERC6-AUDIT.md` / `PUSH164-AUDIT.md`
  named nowhere as audit files in the subject are NOT in the bundle (absent from HEAD tree).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS71 headline HEAD was `9c3d5ffa410b84f2a90885fe2502bff4c666758b`
  — HEAD moved once since (C1 CHANGED). Attribution:
  subject quoted above and the 8-file bundle; `PUSH163-AUDIT.md`
  PRESENT committed @HEAD in the bundle (4090 B, 51 lines; start HEAD
  `cc38b5bb577b829aeac3ee33512d49beff0aa393` per its audit,
  records commit `9c3d5ffa410b84f2a90885fe2502bff4c666758b`, its parent;
  script PRESENT 10294 B, logs count 3 at snapshot, `tmp/phase-push163`
  absent at snapshot = lane cleaned, blob `ee4aaf24…` @HEAD)
  records the parent commit+push it created (`9c3d5ffa…`); HEAD `36cbb963…`
  attribution rests on `git log` + `show --stat`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `git ls-remote origin HEAD` =
  `36cbb9636f2256aaafe85f37249f2a323549e95e` == local HEAD full SHA
  `36cbb9636f2256aaafe85f37249f2a323549e95e` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED,
  equality still holds at the C1 HEAD token `36cbb963`).
- RELEASE63 sibling snapshot-or-absent ABSENT in-flight:
  `RELEASE63-AUDIT.md` ABSENT at snapshot (script PRESENT 16297 B
  committed @HEAD blob `e4bc9711db3cf68d5f87771db312a4660d5b7f3f`;
  `logs/phase-release63-*` count 1 at snapshot;
  `tmp/phase-release63` PRESENT at snapshot in-flight; absent from HEAD
  tree at HEAD `36cbb963…`). No RELEASE63 landing folded; a landing
  after the snapshot is a successor-lane recheck, not folded.
- RELEASE62 sibling committed carried: `RELEASE62-AUDIT.md` PRESENT
  committed @HEAD `36cbb9636f2256aaafe85f37249f2a323549e95e` (29037 B, 272 lines; blob
  `9d65a0c3dd14ab49f7d93df4e35098de3e698441` at HEAD `36cbb963…`) — gate `PASS: 0 BLOCKED: 7` there.
- STATUS71 sibling snapshot-or-absent PRESENT: `STATUS71-AUDIT.md` PRESENT
  at snapshot (44685 B, 539 lines; script PRESENT 15024 B at snapshot;
  `logs/phase-status71-*` count 6 at snapshot;
  `tmp/phase-status71` absent at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `36cbb963…`) — baseline, `CHANGED: 2` there.
- STATUS70 sibling committed carried: `STATUS70-AUDIT.md` PRESENT
  committed @HEAD (51587 B, 617 lines; blob
  `273386fa9e051a47f4a1162cdbf9ba23b265bfdc` at HEAD).
- PUSH164 sibling snapshot-or-absent ABSENT in-flight:
  `PUSH164-AUDIT.md` ABSENT at snapshot (script PRESENT 10168 B at snapshot;
  `logs/phase-push164-*` count 2 at snapshot;
  `tmp/phase-push164` PRESENT at snapshot in-flight; absent from HEAD
  tree at HEAD `36cbb963…`) — start HEAD `9c3d5ffa410b84f2a90885fe2502bff4c666758b` (token `9c3d5ffa`) per spawn.
  No PUSH164 landing folded; a landing after the snapshot is a
  successor-lane recheck, not folded.
- PUSH163 sibling committed: `PUSH163-AUDIT.md` PRESENT committed
  @HEAD `36cbb963…` (4090 B, 51 lines; blob
  `ee4aaf2492368c2ceefdcb69145061a0ce01eeb4` at HEAD `36cbb963…`; in
  `36cbb963` bundle) — records commit `9c3d5ffa…` (parent), names
  `cc38b5bb577b829aeac3ee33512d49beff0aa393` start token.
- PUSH162 sibling committed carried: `PUSH162-AUDIT.md` PRESENT
  committed @HEAD carried (4101 B, 51 lines; in `9c3d5ffa` bundle).
- PITGATE9 sibling PRESENT settled: `PITGATE9-AUDIT.md` PRESENT
  at snapshot (8325 B, 174 lines; script PRESENT 7636 B at snapshot;
  `logs/phase-pitgate9-*` count 6 at snapshot;
  `tmp/phase-pitgate9` absent at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `36cbb963…`) — dump `size=389` rc2 `BOOT-SIZE-NOT-FOUND` STOP there.
  Folds no verdict flip.
- HANGSYNTH63 sibling PRESENT at snapshot:
  `acpi/HANGSYNTH63-AUDIT.md` PRESENT at snapshot (33983 B, 406 lines;
  own script `scripts/test-hangsynth63.py` ABSENT at snapshot;
  `logs/phase-hangsynth63-*` count 1 at snapshot;
  `tmp/phase-hangsynth63` PRESENT at snapshot in-flight).
  Folds no verdict flip. Absent from HEAD tree at HEAD `36cbb963…`.
  `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` that lane at snapshot.
- HANGSYNTH62 sibling PRESENT settled at snapshot:
  `acpi/HANGSYNTH62-AUDIT.md` PRESENT at snapshot (34892 B carried form 35405 B, 435 lines;
  `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` that lane at snapshot).
  Folds no verdict flip. Absent from HEAD tree at HEAD `36cbb963…`.
- OUTCOMERC6 sibling PRESENT at snapshot: `OUTCOMERC6-AUDIT.md` PRESENT
  at snapshot (6319 B, 90 lines; script ABSENT at snapshot;
  `logs/phase-outcomerc6-*` count 1 at snapshot;
  `tmp/phase-outcomerc6` PRESENT at snapshot in-flight) — `OUTCOME-CURRENT` there.
  Folds no verdict flip. Absent from HEAD tree at HEAD `36cbb963…`.
- PHONEREADY10 sibling PRESENT carried:
  `PHONEREADY10-AUDIT.md` PRESENT (8292 B, 103 lines;
  `RUNBOOK-CURRENT` there). Folds no verdict flip.
- OUTCOMERC5 sibling PRESENT carried: `OUTCOMERC5-AUDIT.md` PRESENT (6205 B, 89 lines; `OUTCOME-CURRENT` there).
- Carried references: `acpi/HANGSYNTH61-AUDIT.md` PRESENT (`READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` there); OUTCOMERC5 verdict `OUTCOME-CURRENT` carried, folds no flip; `STATUSRC1-AUDIT.md` PRESENT carried verdict `STATUS63-CURRENT` there, folds no flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `36cbb963…`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (same blob as STATUS71). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `36cbb963…`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS71). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `36cbb963…` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `36cbb963…`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS71 HEAD `9c3d5ffa410b…`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `36cbb963…`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS71 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS71. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.
- Sibling snapshot states (snapshot 2026-12-12T04:39:19.280395+02:00):
  `STATUS71-AUDIT.md` PRESENT at snapshot (44685 B) — `CLAIMS: 13`,
  `CHANGED: 2`, `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b`, disk `8388202496`;
  baseline for this delta, absent from HEAD tree.
  `RELEASE63-AUDIT.md` ABSENT at snapshot (script PRESENT committed
  @HEAD 16297 B, logs count 1, tmp present in-flight) — snapshot-or-absent absent, absent from HEAD tree.
  `RELEASE62-AUDIT.md` PRESENT committed @HEAD (29037 B; script PRESENT
  16077 B, logs count 5, tmp absent = lane cleaned; blob `9d65a0c3…` @HEAD) — settled, gate `PASS: 0 BLOCKED: 7` that lane.
  `acpi/HANGSYNTH63-AUDIT.md` PRESENT at snapshot (33983 B; script
  ABSENT, logs count 1, tmp present in-flight) — snapshot-or-absent
  present, absent from HEAD tree.
  `OUTCOMERC6-AUDIT.md` PRESENT at snapshot (6319 B; script ABSENT,
  logs count 1, tmp present in-flight) — snapshot-or-absent present, absent from HEAD tree.
  `PUSH164-AUDIT.md` ABSENT at snapshot (script PRESENT 10168 B, logs count 2, tmp present in-flight) — snapshot-or-absent absent,
  absent from HEAD tree, start HEAD token `9c3d5ffa`.
  `PUSH163-AUDIT.md` PRESENT committed @HEAD (4090 B; blob `ee4aaf24…` @HEAD) — settled.
  `PUSH162-AUDIT.md` PRESENT committed @HEAD carried (4101 B; in `9c3d5ffa` bundle).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS71 § rule carried). Remaining
blockers, all user/device-gated:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready in
   DEVSESS/STOCKSESS lanes, no photo landed. RELEASE62 device gates
   remain blocked form as found there; RELEASE63 absent folds none;
   PITGATE9 folds no photo; HANGSYNTH63 folds no photo; OUTCOMERC6 folds no photo;
   PHONEREADY10 folds no photo; OUTCOMERC5 folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE63-absent/
   HANGSYNTH63-present/OUTCOMERC6-present/PHONEREADY10-present/OUTCOMERC5-present/
   PITGATE9-present/PUSH164-absent/PUSH163-committed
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
   PITGATE9 restates the same 389 B rc2 STOP / correctly-absent
   form (`measured-dump-governs`) — no new PIT verdict is folded here beyond that restatement.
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
   `CP/CSC user-supply-needed`).
   Heimdall `.lz4` direct `NO-EVIDENCE` carried. Slot-order proven ≠ files
   present ≠ PIT dump ≠ photo ≠ flash GO.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS71 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS72 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS71 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS71 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH63-AUDIT.md` PRESENT at snapshot and `acpi/HANGSYNTH62-AUDIT.md` PRESENT carried: `READINESS-CHAIN: PASS-L5`; RELEASE62 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS71,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH63,
unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE62, carried). Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS71 live `8388202496`, margin `+946282496`;
  STATUS71 inventory-end `8388042752`, margin `+946122752`;
  STATUS70 live `8396296192`, margin `+954376192`;
  STATUS69 live `8403820544`, margin `+961900544`;
  STATUS68 live `8410886144`, margin `+968966144`.
  (Older carried values via STATUS71 §Disk, not re-counted here.)
- Live at STATUS72 inventory start: `DF_FREE 8375595008`, margin
  `+933675008` vs gate `7441920000` at 2026-12-12T04:39:19.280395+02:00
  snapshot (inventory log). Trend vs STATUS71 start:
  `8375595008-8388202496=-12607488` free (delta token `-12607488`).
  Second snapshot at inventory end: `8375529472`, margin `+933607472`,
  delta vs start `-65536` (volatile within-lane, concurrent lanes),
  delta vs STATUS71 start `-12673024`, delta vs STATUS71 end `-12513280`.
  STATUS35 dip/rebound
  band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS72
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS71→72 delta `-12607488` folds no growth claim;
  re-measure live before any build.
- RELEASE63-absent/HANGSYNTH63-present/OUTCOMERC6-present/PUSH164-absent/PUSH163-committed siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One new commit landed in window (HEAD `36cbb9636f2256aaafe85f37249f2a323549e95e` bundle),
  no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH63/HANGSYNTH62 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS72 snapshot
  2026-12-12T04:39:19.280395+02:00 remaining-hours note (measured at
  2026-12-12T04:39:19.280395+02:00 inventory start): LIVE remaining
  `15.79` h to the fd10 20:26 crossing (`15:47` remaining, 56837 s),
  `15.79` h to the pack10 20:26 crossing (`15:47` remaining, 56851 s),
  `17.29` h to the 21:56 crossing (`17:17` remaining, 62252 s)
  today 2026-12-12 (+02:00). STATUS71 carried remaining tokens:
  `15.82` / `17.32` / `15:49` / `17:19` / `56951` / `56965` / `62366`. No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE63 absent form at snapshot, RELEASE62 committed carried)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE62-AUDIT.md` PRESENT
committed carried (29037 B, 272 lines, blob `9d65a0c3…` @HEAD;
gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0` — that lane's
snapshot counts, no gate flip).
`RELEASE63-AUDIT.md` ABSENT at snapshot (script PRESENT committed @HEAD
blob `e4bc9711…`, logs count 1, tmp present in-flight) folds no
new gate verdict beyond snapshot-only. `RELEASE61-AUDIT.md` PRESENT committed carried folds none new.
Neither HEAD (`36cbb9636f2256aaafe85f37249f2a323549e95e`, subject quoted C1, moved once) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor GUIDE42/GUIDE43/GUIDE44/
GUIDE45/GUIDE46 folds (STOCK-READY L40 + PHONE-READY step-7 + BISECT Safety
+ OUTCOME §0/§2 committed @HEAD chain, blobs `bdc8512f…` / `1953befa…` /
`a53d8384…` / `74611f38…`, TEST-GUIDE blob unchanged) nor DEVSESS/STOCKSESS spec-current nor
HANGSYNTH63 nor PHONEREADY10 nor OUTCOMERC6 nor PITGATE9 nor STOCKREADY6 `RUNBOOK-CURRENT` nor STOCKSESS6 `SPEC-CURRENT`
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk, PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status72.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `36cbb963` + short=7 token `36cbb96`
  + full SHA `36cbb9636f2256aaafe85f37249f2a323549e95e` as found, parent
  token `9c3d5ffa` + full SHA
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b`,
  grandparent token `cc38b5bb` + full SHA
  `cc38b5bb577b829aeac3ee33512d49beff0aa393`,
  great-grandparent token `d8f87e52` + full SHA
  `d8f87e528cec20dd158bd5cbac672e2c0bd57567`,
  great-great-grandparent token `cfdbd532` + full SHA
  `cfdbd53255a7923924e467483b7e52ccb9d1950f`,
  RELEASE63-ABSENT token (snapshot-or-absent, printed only),
  HANGSYNTH63-PRESENT token,
  OUTCOMERC6-PRESENT token,
  PUSH164-ABSENT token (snapshot-or-absent, printed only),
  PUSH163-PRESENT-committed token,
  RELEASE62-PRESENT-committed token + `BLOCKER-REFINED: 0` subform,
  HANGSYNTH62-PRESENT token + `PASS-L5` subform + `DELTA-ROWS: 1`,
  STATUS71-PRESENT token,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote-equality token
  (`ls-remote origin HEAD = 36cbb9636f2256aaafe85f37249f2a323549e95e` == HEAD `36cbb963`, `0 0`),
  disk tokens `8375595008` / `933675008` / `-12607488` / `8375529472` /
  `933607472` / `-12673024` / `-12513280` / `-65536` /
  `8388202496` / `946282496` / `-8093696` /
  `8388042752` / `946122752` / `-8253440` / `-8314880` / `-159744` /
  `8396296192` / `954376192` / `8403820544` / `961900544` /
  `8410886144` / `968966144` / `7441920000` / `8111595520` / `8804466688`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `15.79` / `17.29` / `15:47` / `17:17` / `56837` /
  `56851` / `62252` / `15.82` / `17.32` / `15:49` /
  `17:19` / `56951` / `56965` / `62366`,
  snapshot time `2026-12-12T04:39:19.280395+02:00`), named-source tokens per
  source file (STATUS71, RELEASE62, RELEASE61, RELEASE60, acpi/HANGSYNTH63, acpi/HANGSYNTH62, acpi/HANGSYNTH61, acpi/HANGSYNTH60,
  PITGATE9, PITGATE8, PUSH163, PUSH162,
  PHONEREADY10, OUTCOMERC6, OUTCOMERC5,
  STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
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
  Downloads CP/CSC DXB1 count 0 asserted live, sibling audits/logs/HEAD/remote
  printed snapshot-only, not asserted (volatile HEAD/remote/in-flight lanes
  RELEASE63/HANGSYNTH63/OUTCOMERC6/PUSH164; sibling audit presence snapshot-only, not asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status72/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status72/` removed at lane end, verified absent.
  Logs: `logs/phase-status72-*.log`.
  Deliverables only: `STATUS72-AUDIT.md`, `scripts/test-status72.py`,
  `logs/phase-status72-*.log`.
