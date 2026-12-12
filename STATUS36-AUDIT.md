# STATUS36-AUDIT — status delta since STATUS35 (report only)

Lane STATUS36. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits +
live df/listdir/stat tokens). Scratch ONLY `tmp/phase-status36/` (seed
copy, removed at end, verified absent). Git read-only (`rev-parse` /
`log` / `show --stat` / `show HEAD:STOCK-READY.md` /
`show HEAD:TEST-GUIDE.md` / `ls-tree` / `tag` / `remote` / `ls-remote`)
only. Logs: `logs/phase-status36-*.log`. Harness:
`scripts/test-status36.py`.

Inventory snapshot `logs/phase-status36-inventory.log`, snapshot
2026-12-12T02:44:53+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze:

- HEAD is commit `77aab12` (§Git; PUSH114 bundle landed in this lane,
  PUSH115 may land later — successor-lane recheck, not folded here).
  Lane-start HEAD was `8985352` (task-stated PUSH115 start, full
  `89853522153b77d73100e099cfa066f9b43da329`).
- `STATUS35-AUDIT.md` PRESENT at snapshot (36865 B — `CLAIMS: 13`,
  `CHANGED: 2`, `UNCHANGED: 11`, disk `8794652672`, HEAD `8985352`);
  script PRESENT 13994 B, logs count 6, `tmp/phase-status35` absent
  = lane cleaned.
- `RELEASE28-AUDIT.md` PRESENT at snapshot (34443 B;
  `scripts/test-release28.py` PRESENT 22263 B, logs count 2,
  `tmp/phase-release28` present in-flight at freeze) — snapshot-or-absent
  in-flight form at freeze; `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`,
  `BLOCKER-REFINED: 1` (G7 WEBSTOCK2/GUIDE43 words only, files still
  missing on disk). Latest landed release audit at freeze is
  RELEASE27 (below).
- `acpi/HANGSYNTH31-AUDIT.md` PRESENT at snapshot (37435 B; script
  PRESENT 23064 B, logs count 3, `tmp/phase-hangsynth31` present
  in-flight at freeze) — new lane since STATUS35; uncommitted at HEAD
  `77aab12`; `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` (D31-01
  STOCKSESS2 landed), boot-cause NONE. Folds no gate flip.
- `GUIDE43-AUDIT.md` PRESENT at snapshot (5640 B; script PRESENT
  5388 B, logs count 9, `tmp/phase-guide43` absent = lane cleaned)
  — new lane since STATUS35; `STOCK-READY.md` supply fold landed in
  worktree only (L40 replaced in place, 42 lines, uncommitted at HEAD
  `77aab12`); folds the WEBSTOCK2 supply-source words (see §Device-gate
  item 3), files still missing on disk, no gate flip.
- `PUSH115-AUDIT.md` ABSENT at snapshot (snapshot-or-absent stated;
  audit absent, `scripts/test-push115.py` PRESENT 9886 B, logs count 4,
  `tmp/phase-push115` present in-flight at freeze) — lane-start HEAD
  `8985352` (task-stated); its bundle not landed at freeze (HEAD at
  freeze is the PUSH114 bundle `77aab12`).
- `PUSH114-AUDIT.md` PRESENT at snapshot (6630 B; script PRESENT
  9466 B, logs count 8, `tmp/phase-push114` absent = lane cleaned) —
  was ABSENT at STATUS35 freeze; its bundle commit `77aab12` landed
  in this lane (HEAD at freeze), audit landing folds no claim flip
  beyond C1.
- `RELEASE27-AUDIT.md` PRESENT at snapshot (32876 B; script PRESENT
  22194 B, logs count 6, `tmp/phase-release27` absent = lane cleaned)
  — was in-flight (no script) at STATUS35 freeze; `PASS: 0 BLOCKED: 7`,
  gate `CHANGED: 0`, `BLOCKER-REFINED: 0`.
- `WEBSTOCK2-AUDIT.md` PRESENT at snapshot (11914 B; script PRESENT
  3529 B, logs count 4, `tmp/phase-webstock2` absent = lane cleaned)
  — new lane since STATUS35; verdict
  `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`, exact same-package CP/CSC/
  HOME_CSC filenames for `A715FXXSBDXB1` named at source, no file
  downloaded, files still missing on disk (live count 0, §Device-gate).
- `acpi/HANGSYNTH30-AUDIT.md` PRESENT at snapshot (34224 B) —
  `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` (D30-01 STOCKSESS1 landed),
  carried; now committed at HEAD `77aab12` via parent chain.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS35 claim → current evidence token → verdict)

| # | STATUS35 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `8985352`, full `89853522153b77d73100e099cfa066f9b43da329`; parent `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` (token `379080ff`, PUSH113 bundle, verified), grandparent `2bc972ca1fc2d0df02424020ba29d56ebafee0e0` (token `2bc972ca`); `PUSH114-AUDIT.md` ABSENT at freeze (bundle landed, audit form not) (STATUS35 C1) | HEAD short `77aab12`, full `77aab12020539101096e68872dcdd302ceebc2d6`; parent `89853522153b77d73100e099cfa066f9b43da329` (token `89853522`, STATUS35 HEAD), grandparent `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` (token `379080ff`, PUSH113 bundle). Subject `work: push114 record, release26, stocksess1, hangsynth29 devsess2, assets27, tmpimage15`, 12 files changed, 3001 insertions(+). One commit landed since STATUS35 freeze: `77aab12` (during this lane). `PUSH115-AUDIT.md` ABSENT at freeze (lane-start HEAD `8985352`, bundle not landed). `STOCK-READY@HEAD` blob UNCHANGED `8cf0ab8693b3a89357ec175f427c8f63dba4ce9a`, CP-absent tokens still PRESENT @HEAD (count 1 each, §Git); GUIDE43 supply fold is worktree-only (WEBSTOCK2/SUPPLY count 0 @HEAD, count 1 worktree) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (STATUS35 C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS35 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD at STATUS35 snapshot (`89853522…` both, STATUS35 C3) | `git ls-remote origin HEAD = 77aab12020539101096e68872dcdd302ceebc2d6 HEAD` == local HEAD at freeze (inventory log). Equality relation unchanged; SHA token moved with C1, no divergence | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS35-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE27/RELEASE28 device gates remain `BLOCKED` form carried; DEVSESS2/STOCKSESS2 `SPEC-CURRENT` re-validation is spec ready, execution gated user+device, not done; HANGSYNTH31 D31-01 folds STOCKSESS2 spec boot-cause NONE; WEBSTOCK2/GUIDE43 are stock supply words only, no photo. No photo in RELEASE27/RELEASE28/HANGSYNTH31/WEBSTOCK2/GUIDE43/PUSH115-absent folds | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS35-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29/STATUS30/STATUS31/STATUS32/STATUS33/STATUS34/STATUS35; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS35-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot (inventory log) | UNCHANGED |
| C7 | Live disk `8794652672` margin `+1352732672` vs gate `7441920000`, delta `+305807360` vs STATUS34 (`STATUS35-AUDIT.md` C7) | STATUS36 live `8786837504` margin `+1344917504` at 2026-12-12T02:44:53+02:00 snapshot (inventory log; §Disk). STATUS35 `8794652672` / `1352732672` carried; delta `-7815168` vs STATUS35 start. Volatile dip/rebound band (see §Disk), no growth claim folded | CHANGED |
| C8 | Flash gates GATED; fold in HEAD `8985352`: `TEST-GUIDE.md` lines 522-530 IN HEAD, blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit; TEST-GUIDE worktree clean (STATUS35 C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED: blob still `0c4f678d3deea7d79aa92280b68e416903f8e75c` at HEAD `77aab12` (new bundle does not touch TEST-GUIDE), lines 522-530 at HEAD identical to STATUS35 snapshot (inventory log: 661 lines, `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `FACTOR-CONFLICT` count 0, `8388608` count 3); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. WEBPIT3 `APPLICABLE-4096` (BOOT `67108864` B) is web-PIT size-GO only, ≠ flash GO, STOP pending dump. 67108864 size-GO ≠ flash GO STOP | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS35-AUDIT.md` C9) | No contradicting evidence in named sources read; PITGATE1/GUIDE42/RELEASE27/STATUS35/WEBPIT3/DEVSESS2/HANGSYNTH31/WEBSTOCK2/GUIDE43 snapshot tokens fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS35-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE27/RELEASE28 `PASS: 0 BLOCKED: 7` is a release-gate verdict, not a FLASHDRY G1–G3 closure; DEVSESS2/HANGSYNTH31 device-session spec re-validation is not a FLASHDRY G1–G3 closure; WEBSTOCK2/GUIDE43 stock supply words are not a FLASHDRY closure; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE26-AUDIT.md` PRESENT, gate `CHANGED: 0` (`STATUS35-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE27-AUDIT.md` PRESENT at snapshot (32876 B), `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0` (no new refinement re-counted there); `RELEASE28-AUDIT.md` PRESENT in-flight at freeze (34443 B, script PRESENT, tmp present) — snapshot-or-absent, `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 1` (G7 WEBSTOCK2/GUIDE43 supply words only, files still missing on disk), folds no verdict flip at freeze. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`). HANGSYNTH31 D31-01 and WEBSTOCK2/GUIDE43 supply words fold no release-gate verdict. RELEASE27 counts `CHAIN-STATE-CHANGED: 0`. FD12BUILD `BUILD PASS` / chain PASS-L5 are build-chain verdicts, not release-gate counts | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS35-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS35 carried + live readlink this lane). No fetch verdict since STATUS35 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH19/HANGSYNTH23/HANGSYNTH24/HANGSYNTH27/HANGSYNTH28/HANGSYNTH29/HANGSYNTH30 (`STATUS35-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in HANGSYNTH30/HANGSYNTH31 PRESENT (HANGSYNTH31 `DELTA-ROWS: 1` D31-01 STOCKSESS2-landed, boot-cause NONE), and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE22/RELEASE23/RELEASE24/RELEASE25/RELEASE26/RELEASE27 PRESENT (`CHAIN-STATE-CHANGED: 0`). WEBSTOCK2/GUIDE43 (stock supply words) fold no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS35. L5 PASS-BUILD
(STATUS35) stands; RELEASE27 release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH31 `PASS-L5`
carries the same fact (D31-01 is a STOCKSESS2-landed spec fold fact,
boot-cause NONE), succeeding HANGSYNTH30 D30-01.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains superseded.

Sibling delta since STATUS35 snapshot (02:41:51, HEAD `8985352`):
`acpi/HANGSYNTH31-AUDIT.md` PRESENT at snapshot (37435 B — new lane,
in-flight at freeze; `PASS-L5`, `DELTA-ROWS: 1` D31-01 STOCKSESS2 landed,
script PRESENT, logs count 3, tmp present; uncommitted at HEAD);
`GUIDE43-AUDIT.md` PRESENT (5640 B — new lane; STOCK-READY supply fold
in worktree, WEBSTOCK2 `SUPPLY-SOURCE-FOUND` words at L40, 42 lines,
files still missing; script PRESENT, logs count 9, tmp absent;
uncommitted at HEAD);
`WEBSTOCK2-AUDIT.md` PRESENT (11914 B — new lane; verdict
`SUPPLY-SOURCE-FOUND`, exact CP/CSC/HOME_CSC names at source, no download;
script PRESENT, logs count 4, tmp absent; uncommitted at HEAD);
`PUSH114-AUDIT.md` PRESENT (6630 B — was ABSENT at STATUS35 freeze;
bundle commit `77aab12` landed in this lane, audit landing folds
no claim flip beyond C1);
`RELEASE27-AUDIT.md` PRESENT (32876 B — was in-flight no-script at
STATUS35 freeze; `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`,
`BLOCKER-REFINED: 0`; script PRESENT, logs count 6, tmp absent);
`RELEASE28-AUDIT.md` PRESENT in-flight at freeze (34443 B — script
PRESENT, logs count 2, tmp present; snapshot-or-absent;
`PASS: 0 BLOCKED: 7`, `BLOCKER-REFINED: 1` G7 words only);
`PUSH115-AUDIT.md` ABSENT at snapshot (audit absent, script PRESENT,
logs count 4, tmp present in-flight) — lane-start HEAD `8985352`;
`STATUS35-AUDIT.md` PRESENT (36865 B — prior lane, uncommitted at HEAD).
HEAD moved once and disk flipped among STATUS35 claims (§Delta C1+C7
only, `CHANGED: 2`, `UNCHANGED: 11`).
No gate verdict folded by any sibling (RELEASE27 gate `CHANGED: 0`;
RELEASE28 `BLOCKER-REFINED: 1` words only; HANGSYNTH31 boot-cause NONE;
WEBSTOCK2/GUIDE43 supply words only, files still missing).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `77aab12`; HEAD full
  `77aab12020539101096e68872dcdd302ceebc2d6` (inventory log), parent
  `89853522153b77d73100e099cfa066f9b43da329` (token `89853522`,
  STATUS35 HEAD, subject
  `work: push113 record, release25 shafix49 g5, health48/49 clean, devsess2 spec-current, assets26`,
  12 files changed, 2488 insertions(+)), whose parent is
  `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` (token `379080ff`,
  PUSH113 bundle commit).
  HEAD subject at freeze:
  `work: push114 record, release26, stocksess1, hangsynth29 devsess2, assets27, tmpimage15`.
  Bundle = ASSETS27/HANGSYNTH29/PUSH114/RELEASE26/STOCKSESS1/TMPIMAGE15 audits
  + their test scripts, 12 files changed, 3001 insertions(+) (inventory
  `show --stat`). TEST-GUIDE not in the new bundle (blob unchanged
  @HEAD, C8). STOCK-READY not in the new bundle (blob unchanged
  @HEAD, C1); GUIDE43 supply fold is worktree-only at freeze.
  STATUS35 headline HEAD was `89853522153b77d73100e099cfa066f9b43da329`
  — HEAD moved once since (C1 CHANGED).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote match at snapshot: `git ls-remote origin HEAD` ==
  local HEAD full SHA `77aab12020539101096e68872dcdd302ceebc2d6`
  (inventory log).
- PUSH114 verified: commit `77aab12020539101096e68872dcdd302ceebc2d6`
  exists, parent `89853522…`, subject as above; remote matched
  it at freeze (PUSH114-AUDIT PRESENT 6630 B, script PRESENT, logs
  count 8, tmp absent). Now HEAD — folded at C1.
- PUSH115 sibling: `PUSH115-AUDIT.md` ABSENT at snapshot
  (snapshot-or-absent stated; `scripts/test-push115.py` PRESENT 9886 B
  at freeze; `logs/phase-push115-*` count 4; `tmp/phase-push115`
  present in-flight at freeze) — lane-start HEAD `8985352` (full
  `89853522153b77d73100e099cfa066f9b43da329`, task-stated); its bundle
  not landed at freeze (HEAD at freeze is `77aab12`).
  A sibling audit landing after 2026-12-12T02:44:53+02:00 is a
  successor-lane recheck, not folded here.
- RELEASE28 sibling: `RELEASE28-AUDIT.md` PRESENT at snapshot
  (34443 B; `scripts/test-release28.py` PRESENT 22263 B;
  `logs/phase-release28-*` count 2; `tmp/phase-release28` present
  in-flight at freeze) — snapshot-or-absent stated; in-flight
  form, `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `BLOCKER-REFINED: 1`
  (G7 WEBSTOCK2/GUIDE43 supply words only), folds no verdict flip at freeze.
- RELEASE27 sibling: `RELEASE27-AUDIT.md` PRESENT at snapshot
  (32876 B; `scripts/test-release27.py` PRESENT 22194 B;
  `logs/phase-release27-*` count 6; `tmp/phase-release27` absent) —
  landed/cleaned since STATUS35 freeze (was in-flight there); snapshot
  HEAD was `8985352…`; gate `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `BLOCKER-REFINED: 0`. Folds no claim flip (C11 UNCHANGED).
- HANGSYNTH31 sibling: `acpi/HANGSYNTH31-AUDIT.md` PRESENT at snapshot
  (37435 B; `scripts/test-hangsynth31.py` PRESENT 23064 B;
  `logs/phase-hangsynth31-*` count 3; `tmp/phase-hangsynth31` present
  in-flight at freeze) —
  new lane since STATUS35, uncommitted at HEAD `77aab12`;
  `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1`, `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`,
  D31-01 STOCKSESS2-landed fold, boot-cause NONE. HANGSYNTH30 carried:
  PRESENT (34224 B), `READINESS-CHAIN: PASS-L5`, D30-01.
- GUIDE43 sibling: `GUIDE43-AUDIT.md` PRESENT at snapshot
  (5640 B; `scripts/test-guide43.py` PRESENT 5388 B;
  `logs/phase-guide43-*` count 9; `tmp/phase-guide43` absent = lane
  cleaned) — new lane since STATUS35, uncommitted at HEAD `77aab12`;
  only edited doc `STOCK-READY.md` L40 in place (42 lines preserved),
  adding `SUPPLY-SOURCE-FOUND` / `WEBSTOCK2` words + exact CP/CSC/
  HOME_CSC filenames named at source; CP/CSC tokens still `NO` in the
  same line (files still missing on disk). Folds no gate flip.
- WEBSTOCK2 sibling: `WEBSTOCK2-AUDIT.md` PRESENT at snapshot
  (11914 B; `scripts/test-webstock2.py` PRESENT 3529 B;
  `logs/phase-webstock2-*` count 4; `tmp/phase-webstock2` absent) —
  new lane since STATUS35, uncommitted at HEAD `77aab12`;
  verdict `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND` (S1+S2 Samfrew fetched
  in full, S3 Samfw corroborates): same-package
  `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
  `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
  `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`
  named at source for `A715FXXSBDXB1`; no file downloaded in that lane.
  Supply words only — files still missing on disk (live count 0).
- STOCKSESS2 sibling carried: `STOCKSESS2-AUDIT.md` PRESENT (10133 B) —
  committed at HEAD `77aab12` parent chain via PUSH114 bundle files
  list carried (STOCKSESS1 folded D30-01 in HANGSYNTH30, re-validated
  D31-01 in HANGSYNTH31); `SPEC-CURRENT`, `STALE: 0`,
  `SLOT-ORDER-PROVEN`, CP/CSC NO user-supply STOP.
- STOCKSESS1 sibling carried: `STOCKSESS1-AUDIT.md` PRESENT (7226 B) —
  committed at HEAD `77aab12` via PUSH114 bundle; `SLOT-ORDER-PROVEN`,
  CP/CSC NO user-supply STOP.
- DEVSESS2 sibling carried: `DEVSESS2-AUDIT.md` PRESENT (14871 B;
  script PRESENT; logs count 5) — committed at HEAD `8985352` via
  PUSH114-parent bundle, carried at HEAD `77aab12`; verdict
  `SPEC-CURRENT` unchanged.
- RELEASE26 sibling carried: `RELEASE26-AUDIT.md` PRESENT (34243 B) —
  committed at HEAD `77aab12` via PUSH114 bundle; gate verdicts
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0`.
- SHAFIX49 sibling carried: `SHAFIX49-AUDIT.md` PRESENT (5265 B) —
  committed at HEAD via PUSH112 bundle `2bc972ca`. Harness post-fix
  PASS; gate effect none (C11).
- GUIDE42 sibling carried: `GUIDE42-AUDIT.md` PRESENT (4313 B) —
  committed @HEAD via PUSH110 bundle `d70cea05`.
  This lane folds the GUIDE42 census words only (§Device-gate item 3),
  asserts no flash/release verdict from it, edits no doc.
- STOCKZIP1 sibling carried: `STOCKZIP1-AUDIT.md` PRESENT (12219 B) —
  committed @HEAD via PUSH109 `cf0de379`. Verdict folded at
  §Device-gate item 3: `BL-PRESENT: YES`, `AP-PRESENT: YES`,
  `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`,
  `DL_CP_CSC_DXB1_COUNT=0`, 2 of 4 slots file-present. Live Downloads
  listdir this lane agrees: `CP_*`/`CSC_*`/`HOME_CSC_*` with
  `A715FXXSBDXB1` count 0 (inventory log).
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `77aab12`. `git show HEAD:TEST-GUIDE.md`
  (661 lines) tokens PRESENT — `BOOT_bytes = parsed_int × F` gate,
  `APPLICABLE-4096` `16384×4096=67108864` B vs rejected
  `16384×512=8388608` B, `BOOT_bytes=67108864`, STOP pending dump
  (inventory log); `FACTOR-CONFLICT` count 0 at HEAD;
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS35 HEAD `8985352`; old blob `2bf5778dcc46ec8e69f4026833d7bc45abff89d5`
  carried via STATUS29). Gate verdict itself remains GATED/STOP.
  TEST-GUIDE@HEAD gate tokens `BOOT_bytes=67108864` PRESENT at HEAD
  and `APPLICABLE-4096` PRESENT at HEAD — YES applicable at HEAD
  (STATUS35: YES, unchanged).
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `77aab12`, blob `8cf0ab8693b3a89357ec175f427c8f63dba4ce9a`
  (`git ls-tree HEAD STOCK-READY.md`), 42 lines @HEAD,
  `SLOT-ORDER-PROVEN` count 1 at HEAD,
  CP-absent token check @HEAD: `CP-PRESENT: NO` count 1 @HEAD,
  `CSC-PRESENT: NO` count 2 @HEAD, `HOME_CSC-PRESENT: NO` count 1
  @HEAD, `slot readiness 2/4` count 1 @HEAD, `WEBSTOCK1` count 1
  @HEAD, `WEBSTOCK2` count 0 @HEAD, `SUPPLY-SOURCE-FOUND` count 0
  @HEAD (inventory log) — YES @HEAD, blob unchanged since STATUS35.
  Worktree form at snapshot carries the GUIDE43 fold (`WEBSTOCK2`
  count 1, `SUPPLY-SOURCE-FOUND` count 1, 42 lines), uncommitted.
  STOCK-READY@HEAD YES folds no flash/release verdict.
- Sibling snapshot states (snapshot 2026-12-12T02:44:53+02:00):
  `STATUS35-AUDIT.md` PRESENT (36865 B) — `CLAIMS: 13`, `CHANGED: 2`,
  `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD
  `89853522153b77d73100e099cfa066f9b43da329`, disk `8794652672`;
  baseline for this delta.
  `RELEASE28-AUDIT.md` PRESENT in-flight (34443 B; script PRESENT,
  logs count 2, tmp present) — gate `BLOCKER-REFINED: 1` words only.
  `RELEASE27-AUDIT.md` PRESENT (32876 B) — `PASS: 0 BLOCKED: 7`,
  gate `CHANGED: 0`, `BLOCKER-REFINED: 0`.
  `acpi/HANGSYNTH31-AUDIT.md` PRESENT in-flight (37435 B; script
  PRESENT, logs count 3, tmp present) — `DELTA-ROWS: 1`,
  `READINESS-CHAIN: PASS-L5`, D31-01, uncommitted at HEAD.
  `GUIDE43-AUDIT.md` PRESENT (5640 B) — STOCK-READY supply fold
  worktree-only, `tmp/phase-guide43` absent = lane cleaned.
  `WEBSTOCK2-AUDIT.md` PRESENT (11914 B) — `SUPPLY-SOURCE-FOUND`,
  files still missing on disk.
  `PUSH115-AUDIT.md` ABSENT (audit absent, script PRESENT, logs count 4,
  tmp present in-flight) — lane-start HEAD `8985352`, bundle not landed.
  `PUSH114-AUDIT.md` PRESENT (6630 B) — bundle commit `77aab12` verified.
  `RELEASE26-AUDIT.md` PRESENT (34243 B) — committed @HEAD `77aab12`.
  `acpi/HANGSYNTH30-AUDIT.md` PRESENT (34224 B) — `DELTA-ROWS: 1`,
  `READINESS-CHAIN: PASS-L5`.
  `acpi/HANGSYNTH29-AUDIT.md` PRESENT (32785 B) — `DELTA-ROWS: 1`,
  `READINESS-CHAIN: PASS-L5`, committed @HEAD `77aab12` via PUSH114 bundle.
  `DEVSESS2-AUDIT.md` PRESENT (14871 B) — `SPEC-CURRENT`, committed @HEAD parent chain.
  `PUSH112-AUDIT.md` PRESENT (6500 B) — committed @HEAD via parent chain.
  `SHAFIX49-AUDIT.md` PRESENT (5265 B) — committed @HEAD via `2bc972ca`.
  `PUSH111-AUDIT.md` PRESENT (6275 B) — committed @HEAD via parent chain.
  `GUIDE42-AUDIT.md` PRESENT (4313 B) — committed @HEAD.
  `RELEASE23-AUDIT.md` PRESENT (31093 B) — committed @HEAD via `d70cea05`.
  `PUSH110-AUDIT.md` PRESENT (5932 B) — committed @HEAD via parent chain.
  `STOCKZIP1-AUDIT.md` PRESENT (12219 B) — CP/CSC absent 2/4 slots.
  `WEBSTOCK1-AUDIT.md` PRESENT — `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`.
  `scripts/test-status35.py` PRESENT (13994 B at snapshot).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS35 § rule carried). Remaining
device-gate blockers, all user/device-gated. DEVSESS2/STOCKSESS1
re-validated by STOCKSESS2 `SPEC-CURRENT` (0 stale) — spec ready,
**execution gated user+device**, not executed here:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4). The discriminators need a verbatim whole-screen
   photo no host audit can supply; DEVSESS1 §5 / DEVSESS2 specs that step
   (`no reboot command` after `BOOT upload successful`, whole-screen photo,
   `PHOTO-INTAKE.md` fields, `MemoryBaseAddress=` / `Exception at`
   SEC-vs-DXE discriminators) — spec ready, no photo landed.
   RELEASE27/RELEASE28 device gates remain `BLOCKED` form carried;
   PIT-device absent: no same-session print-pit landed (item 2).
2. **PIT dump absent (BOOT size UNKNOWN) (user/device-gated)** — PIT gate token absent:
   `tmp/phase-flash-pit.txt` lexists=True size=389 B at snapshot
   (inventory log; size token `size=389`, entry_count=0, 0 `Entry #` blocks), but its content is a failed
   Heimdall log (`ERROR: Protocol initialisation failed!`), 0
   `Entry #` blocks — no usable PIT dump on host
   (`PIT-AUDIT.md` verdict `no usable PIT dump on host`).
   Contract: pit-parse absent/unreadable = `BOOT-SIZE-NOT-FOUND`, exit 2;
   require same-session print-pit rc 0 with `--- Entry #` lines before
   pit-parse. DEVSESS1 §1-§3 / DEVSESS2 / STOCKSESS2 specs exactly that
   sequence (positive `heimdall detect` first, bisect 1517568 B first
   candidate) — spec ready, execution gated user+device, no dump landed.
   BOOT block count UNKNOWN on device, margin uncomputable;
   every 1564672 B candidate (r09rev, boot12-fd12) is oversize vs the
   1533952 B boot10 token by +30720 B, fit NOT claimed. WEBPIT3 carried
   (`WEBPIT3-AUDIT.md` PRESENT, `APPLICABLE-4096`, BOOT `67108864` B under the 4096 factor,
   thresholds GO under both candidates regardless) — and still:
   even a resolved factor applied to a web PIT is not a device dump,
   so flash stays STOP until a same-session on-device print-pit.
   Web BOOT `67108864` size-GO ≠ flash GO, STOP pending dump.
   At HEAD, `TEST-GUIDE.md:528` still reads `APPLICABLE-4096` and
   `BOOT_bytes=67108864` is PRESENT at HEAD (blob `0c4f678d…`, §Git/C8)
   — a committed guide fold, still not a device dump.
   Carried token
   `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`
   stays superseded as snapshot state by the
   landed WEBPIT1/WEBPIT2/WEBPIT3 audits, but the device-dump UNKNOWN
   itself stays open. No PIT/BOOT token invented this lane.
3. **Stock-restore slot-order proven, CP/CSC files missing on disk
   (user-supply gated, words only here)** —
   `WEBSTOCK1-AUDIT.md` PRESENT with
   verdict `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` (token
   `SLOT-ORDER-PROVEN`) — slot assignment BL→BL, AP→AP, CP→CP,
   CSC-or-HOME_CSC→CSC slot for exact-device SM-A715F (slot assignment,
   not a temporal loading sequence). `STOCKZIP1-AUDIT.md` PRESENT now
   verifies file presence on disk (listdir/zip-namelist names, this lane
   live listdir agrees): `BL-PRESENT: YES`, `AP-PRESENT: YES`,
   `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`,
   `DL_CP_CSC_DXB1_COUNT=0` — 2 of 4 slots file-present. GUIDE42 folded
   that census into `STOCK-READY.md` L40 in place, committed
   @HEAD (blob `8cf0ab8693b3a89357ec175f427c8f63dba4ce9a`,
   CP-absent tokens count 1 @HEAD) — fold landed @HEAD, no new files
   on disk. GUIDE43 (worktree only since) extends the same L40 line
   with the WEBSTOCK2 supply source (`SUPPLY-SOURCE-FOUND`, token
   `WEBSTOCK2`): exact same-package files named at source —
   `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
   `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
   `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`
   — `user download same-package needed`; files still missing on disk
   (live Downloads CP/CSC DXB1 count 0 this lane, inventory log).
   STOCKSESS2 re-validates the same census as `SPEC-CURRENT` with
   `STALE: 0` (§§0-5 spec, Odin Windows only; `CP/CSC user-supply-needed`;
   STOP until supplied; CSC-vs-HOME_CSC wipe/keep user choice) — spec
   words only, no file supplied, no execution. A 4-slot Odin load per the `SLOT-ORDER-PROVEN`
   map still lacks the CP and CSC/HOME_CSC files from the same
   `A715FXXSBDXB1` firmware package: **those files are missing on disk
   and must be supplied by the user** (same-package CP + CSC/HOME_CSC
   files for exact build `A715FXXSBDXB1`, supply source `WEBSTOCK2`
   `SUPPLY-SOURCE-FOUND` Samfrew fetched + Samfw corroborates; words
   only here — this lane supplies no file and claims no download).
   Heimdall `.lz4` direct
   `NO-EVIDENCE` per WEBSTOCK1 §3 / STOCKSESS2 §3 carried. Slot-order proven ≠ files
   present ≠ PIT dump ≠ photo ≠ flash GO.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS35 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS36 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried via STATUS35): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH31-AUDIT.md` PRESENT: `READINESS-CHAIN: PASS-L5`; RELEASE22/RELEASE23/RELEASE24/RELEASE25/RELEASE26/RELEASE27 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS35,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH31, unchanged
fact, D31-01 spec-landed only) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE27, carried). Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS35 live `8794652672`, margin `+1352732672`;
  STATUS35 inventory-end `8780759040`, margin `+1338839040`;
  STATUS35 df-end log `8799911936`, margin `+1357991936`;
  STATUS34 live `8488845312`, margin `+1046925312`;
  STATUS33 live `8796659712`, margin `+1354739712`;
  STATUS32 live `8818298880`, margin `+1376378880`;
  STATUS31 live `8832253952`, margin `+1390333952`;
  STATUS30 live `8838713344`, margin `+1396793344`;
  STATUS29 live `8842424320`, margin `+1400504320`.
- Live at STATUS36 inventory start: `DF_FREE 8786837504`, margin
  `+1344917504` vs gate `7441920000` at 2026-12-12T02:44:53+02:00
  snapshot (inventory log). Trend vs STATUS35 start:
  `8786837504-8794652672=-7815168` free (delta token `-7815168`).
  Second snapshot at inventory end: `8786767872`, delta vs start
  `-69632` (volatile within-lane). STATUS35 dip/rebound band carried:
  dip `8111595520`, rebound `8804466688`, STATUS35 end `8799911936`
  (df-end log) — volatile across concurrent lanes; snapshot value
  frozen above, not re-asserted live; no STATUS36 consumption
  claimed, no gate verdict rested on a single reading.
  The STATUS35→36 delta `-7815168` folds no growth claim;
  re-measure live before any build.
- RELEASE28 sibling (disk note there): volatile band at its snapshot,
  same band; build-capacity note only, no gate effect.
  New commit landed in window (HEAD `77aab12`), no bundle img.

## Release gates (RELEASE28 in-flight, RELEASE27 present)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE27-AUDIT.md` PRESENT
at snapshot (32876 B, uncommitted at HEAD `77aab12`;
gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0` — no new
refinement re-counted there; RELEASE28's `BLOCKER-REFINED: 1` G7
WEBSTOCK2/GUIDE43 subform carried below, not a verdict flip; RELEASE26's
`BLOCKER-REFINED: 0` likewise carried). SHAFIX49 is committed at HEAD
via PUSH112 `2bc972ca`: harness subform repaired and landed, G5 form
(edited docs in both guides) still unmet, verdict unchanged.
`RELEASE28-AUDIT.md` PRESENT in-flight at freeze (34443 B, script
PRESENT, logs count 2, tmp present) — folds no gate verdict at freeze;
latest landed release form is RELEASE27 above. Its one refinement is
words only at G7: WEBSTOCK2 `SUPPLY-SOURCE-FOUND` names exact
same-package CP/CSC/HOME_CSC files at a fetched source and GUIDE43
folds those words into `STOCK-READY.md` L40 (third doc only) — files
still NOT on disk (live Downloads CP/CSC DXB1 count 0 this lane).
RELEASE26 carried same `PASS: 0 BLOCKED: 7` with `BLOCKER-REFINED: 0`;
RELEASE25 same with `BLOCKER-REFINED: 1`;
RELEASE24 same; RELEASE23 same; RELEASE22 same.
Neither new HEAD (`77aab12`) nor `APPLICABLE-4096` at HEAD
(web ≠ dump) nor GUIDE42/GUIDE43 STOCKZIP1/WEBSTOCK2 fold (STOCK-READY
L40 words only, @HEAD blob unchanged, worktree fold uncommitted,
TEST-GUIDE blob unchanged) nor DEVSESS2/STOCKSESS2
spec-current nor HANGSYNTH31 D31-01 nor the SHAFIX49 harness fix
committed @HEAD would refine anything toward PASS in any case (PASS
still needs a landed device PIT dump + photo gates; spec ≠ dump,
size-GO ≠ flash-GO, slot-order words ≠ dump, CP/CSC files still missing
on disk, PIT-device absent). FD12BUILD `BUILD PASS` closes build-chain
L5 only; it is not a release-gate PASS (C11).
HANGSYNTH31 D31-01 is boot-cause NONE, gate effect none; STOCKSESS2
`SPEC-CURRENT` folds no gate verdict; WEBSTOCK2/GUIDE43 supply words
fold no verdict (G7 refinement words only). No tag created, nothing
pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status36.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `77aab12` + full SHA as found, parent token
  `89853522` + full SHA `89853522153b77d73100e099cfa066f9b43da329`
  (STATUS35 HEAD), grandparent token `379080ff` + full SHA
  `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5`,
  PUSH115-AUDIT ABSENT-snapshot token + PUSH114 PRESENT token,
  RELEASE28 PRESENT in-flight token + `BLOCKER-REFINED: 1` subform,
  RELEASE27 PRESENT token + `BLOCKER-REFINED: 0` subform,
  RELEASE26 PRESENT token,
  HANGSYNTH31 PRESENT token + D31-01 subform,
  GUIDE43 PRESENT token + STOCK-READY supply-fold subform,
  WEBSTOCK2 PRESENT token + `SUPPLY-SOURCE-FOUND` subform,
  STOCKSESS2 PRESENT token + `SPEC-CURRENT` / `STALE: 0` subforms,
  STOCKSESS1 PRESENT token + user-supply subform,
  DEVSESS2 PRESENT token + `SPEC-CURRENT` subform,
  `APPLICABLE-4096`, `FACTOR-CONFLICT` + `8388608` + `67108864` tokens,
  `16384` token,
  TEST-GUIDE@HEAD blob `0c4f678d…`,
  STOCK-READY@HEAD blob `8cf0ab86…` + old blob `60e55931…`,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, disk tokens
  `8786837504` / `1344917504` / `-7815168` / `8794652672` / `1352732672` /
  `8780759040` / `1338839040` / `8799911936` / `1357991936` /
  `8786767872` / `-69632` / `8111595520` / `8804466688` /
  `8488845312` / `1046925312` /
  `8796659712` / `1354739712` / `8818298880` / `1376378880` /
  `8832253952` / `1390333952` / `8838713344` / `1396793344` /
  `8842424320` / `1400504320` / `7441920000`,
  feed tokens `mu_basecore-8f10084c` / `mu_basecore-89034cbb`,
  `readlink=mu_basecore-89034cbb`, feeds count 2, `lexists=True`,
  `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS`, FEEDRESTORE7 verdict +
  `SYMLINK_CREATED=1` + board sha `e2485a67…`, GENFW3 verdict +
  `GENFW_SIZE=335784` + `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` + `GENFDS-IN-FOUND=PRESENT`,
  `CHAIN-L4=PRESENT-BUILD`, `CHAIN-L5=PASS-BUILD` + `READINESS-CHAIN: PASS-L5`
  as found + `READINESS-CHAIN: PRESENT-L1-L5` release form +
  carried `READINESS-CHAIN: BLOCKED-L5`,
  `BUILD PASS`, `VERIFY_PASS=True`, FD12 FD `853c87ce…` + full sha,
  img `5b82dc20…` + full sha, descriptor count 89,
  `byte_equal_to_built=True`, R09 tokens FD `36a8fc07…` + full sha,
  img `10cd638f…` + full sha, `1564672`, `1533952`, `+30720`,
  `Mu-a71-boot-r09rev.img`, `Mu-a71-boot12-fd12.img` PRESENT token,
  `SLOT-ORDER-PROVEN` token + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` +
  `89853522` token,
  `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND` + `SUPPLY-SOURCE-FOUND` +
  exact CP/CSC/HOME_CSC filenames,
  `BL-PRESENT: YES`, `AP-PRESENT: YES`, `CP-PRESENT: NO`,
  `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0`,
  `slot readiness 2/4`,
  `BLOCKER-REFINED: 1`, `BLOCKER-REFINED: 0`,
  `CHANGED: 0`, `UNCHANGED: 7`,
  `DELTA-ROWS: 1`, `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`, `D31-01`, `D30-01`, `D29-01`,
  `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`,
  `0c4f678d3deea7d79aa92280b68e416903f8e75c`,
  `8cf0ab8693b3a89357ec175f427c8f63dba4ce9a`,
  `60e559315bb38c9684d2e0e8a717f781e1b59ab4`,
  `TEST-GUIDE@HEAD`, `STOCK-READY@HEAD`,
  `PITGATE1-AUDIT.md` PRESENT,
  `TEST-GUIDE.md` gate-table token present (`BOOT_bytes = parsed_int × F`),
  `G2-NOT-LANDED`, `PIT-BOOT-OVERSIZE`, `EVIDENCE-FORM-UNPRODUCIBLE-HERE`,
  PIT tokens
  `tmp/phase-flash-pit.txt` size=389 + 0 `Entry #` blocks +
  `BOOT-SIZE-NOT-FOUND` + `no usable PIT dump on host`,
  `no photo received/transcribed`, `PASS: 0 BLOCKED: 7`,
  `67108864` size-GO ≠ flash GO token, user/device-gated blocker tokens,
  snapshot time `2026-12-12T02:44:53+02:00`), named-source tokens per
  source file (STATUS35, RELEASE28, RELEASE27, HANGSYNTH31, GUIDE43,
  WEBSTOCK2, STOCKSESS2,
  STOCKSESS1, PUSH114, RELEASE26, DEVSESS2, PUSH112, SHAFIX49, RELEASE24,
  GUIDE42, HANGSYNTH30, STOCKZIP1, WEBSTOCK1, PITGATE1, TEST-GUIDE gate,
  FD12BUILD, PIT-AUDIT, STOCK-READY worktree) and the ≤200KB size guard
  per named source (oversize ⇒ size recorded + skip-with-token, token
  check skipped).
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df, PIT gate stat/`Entry #` count,
  TEST-GUIDE gate token, STOCK-READY slot-order + CP/CSC token,
  Downloads CP/CSC DXB1 count 0 asserted live,
  sibling audits/logs printed snapshot-only, not asserted
  (volatile in-flight lanes RELEASE28/HANGSYNTH31/PUSH115;
  HEAD/remote/TEST-GUIDE@HEAD/STOCK-READY@HEAD printed via
  inventory log, not re-asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status36/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status36/` removed at lane end, verified absent.
  Logs: `logs/phase-status36-*.log`.
  Deliverables only: `STATUS36-AUDIT.md`, `scripts/test-status36.py`,
  `logs/phase-status36-*.log`.
