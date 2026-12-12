# STATUS37-AUDIT — status delta since STATUS36 (report only)

Lane STATUS37. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits +
live df/listdir/stat tokens). Scratch ONLY `tmp/phase-status37/` (seed
copy, removed at end, verified absent). Git read-only (`rev-parse` /
`log` / `show --stat` / `show HEAD:STOCK-READY.md` /
`show HEAD:TEST-GUIDE.md` / `ls-tree` / `tag` / `remote` / `ls-remote`)
only. Logs: `logs/phase-status37-*.log`. Harness:
`scripts/test-status37.py`.

Inventory snapshot `logs/phase-status37-inventory.log`, snapshot
2026-12-12T02:48:28+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze:

- HEAD is commit `d70d53a` (§Git; actual end `d70d53af…` as found,
  attribution by `git log` subject quoted in C1 — NOT assumed PUSH116;
  `PUSH116-AUDIT.md` PRESENT at freeze, uncommitted, see below).
  Lane-start HEAD (STATUS36 freeze) was `77aab12` (full
  `77aab12020539101096e68872dcdd302ceebc2d6`).
- `STATUS36-AUDIT.md` PRESENT at snapshot (41305 B — `CLAIMS: 13`,
  `CHANGED: 2`, `UNCHANGED: 11`, disk `8786837504`, HEAD `77aab12`);
  script PRESENT 15603 B, logs count 6, `tmp/phase-status36` absent
  = lane cleaned. Uncommitted at HEAD `d70d53a`.
- `RELEASE28-AUDIT.md` PRESENT at snapshot (34461 B;
  `scripts/test-release28.py` PRESENT 23259 B, logs count 6,
  `tmp/phase-release28` absent = lane cleaned) — was in-flight at
  STATUS36 freeze; `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`,
  `BLOCKER-REFINED: 1` (G7 WEBSTOCK2/GUIDE43 words only, files still
  missing on disk). Latest landed release audit at freeze.
- `acpi/HANGSYNTH32-AUDIT.md` PRESENT at snapshot (42548 B; script
  PRESENT 27575 B, logs count 5, `tmp/phase-hangsynth32` absent
  = lane cleaned) — new lane since STATUS36; uncommitted at HEAD
  `d70d53a`; `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` (D32-01
  WEBSTOCK2+GUIDE43 landed, counted once jointly), boot-cause NONE.
  Folds no gate flip.
- `SHAFIX50-AUDIT.md` PRESENT at snapshot (5938 B; no
  `scripts/test-shafix50.py` — lane edited only
  `scripts/test-hangsynth30.py`, logs count 6, `tmp/phase-shafix50`
  absent = lane cleaned) — new lane since STATUS36; uncommitted at
  HEAD `d70d53a`; hangsynth30 `LIVE-GUARD → FIXED` (GUIDE43 L40 pin,
  see §Git/C11 note), gate effect none.
- `PUSH116-AUDIT.md` PRESENT at snapshot (6243 B; script PRESENT
  9681 B, logs count 8, `tmp/phase-push116` absent = lane cleaned)
  — snapshot-or-absent stated: absent at this lane's first probe,
  PRESENT at inventory freeze; uncommitted at HEAD `d70d53a`
  (its STEP0 HEAD was `77aab120…`). HEAD attribution is by log
  subject only (C1); this audit does NOT assume HEAD `d70d53a`
  is the PUSH116 bundle.
- `PUSH115-AUDIT.md` PRESENT at snapshot (6310 B; script PRESENT
  9886 B, logs count 8, `tmp/phase-push115` absent) — was ABSENT at
  STATUS36 freeze; now committed at HEAD `d70d53a` (bundle files
  in `show --stat`, C1); audit landing folds no claim flip beyond C1.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS36 claim → current evidence token → verdict)

| # | STATUS36 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `77aab12`, full `77aab12020539101096e68872dcdd302ceebc2d6`; parent `89853522153b77d73100e099cfa066f9b43da329` (token `89853522`, STATUS35 HEAD), grandparent `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` (token `379080ff`, PUSH113 bundle). Subject `work: push114 record, release26, stocksess1, hangsynth29 devsess2, assets27, tmpimage15`, 12 files changed, 3001 insertions(+). `PUSH115-AUDIT.md` ABSENT at freeze (STATUS36 C1) | HEAD short `d70d53a`, full `d70d53af101727418b31ff8ac7774d4b31f17714` (HEADshort-as-found token `d70d53a`); parent `77aab12020539101096e68872dcdd302ceebc2d6` (token `77aab120`, STATUS36 HEAD), grandparent `89853522153b77d73100e099cfa066f9b43da329` (token `89853522`). Subject (quoted, attribution NOT assumed PUSH116): `work: guide43 CP/CSC supply fold, webstock2 supply-found, release27, health50 clean, hangsynth30, push115 record`, 15 files changed, 3247 insertions(+), 1 deletion(-). One commit landed since STATUS36 freeze: `d70d53a` (during/before this lane). `PUSH115-AUDIT.md` PRESENT committed @HEAD; `PUSH116-AUDIT.md` PRESENT at freeze uncommitted (STEP0 HEAD `77aab120…`), not assumed as HEAD attribution. `STOCK-READY@HEAD` blob CHANGED `a53d838467c59777db39af1beebf2a6fb5510557` (was `8cf0ab8693b3a89357ec175f427c8f63dba4ce9a`), CP-absent tokens still PRESENT @HEAD (count 1 each, §Git); GUIDE43 supply fold now committed @HEAD (`WEBSTOCK2` count 1 @HEAD, `SUPPLY-SOURCE-FOUND` count 1 @HEAD). `TEST-GUIDE@HEAD` blob UNCHANGED `0c4f678d3deea7d79aa92280b68e416903f8e75c` (80:§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (STATUS36 C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS36 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD at STATUS36 snapshot (`77aab120…` both, STATUS36 C3) | `git ls-remote origin HEAD = d70d53af101727418b31ff8ac7774d4b31f17714 HEAD` == local HEAD at freeze (inventory log). Equality relation unchanged; SHA token moved with C1, no divergence | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS36-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE28 device gates remain `BLOCKED` form carried; DEVSESS2/STOCKSESS2 `SPEC-CURRENT` re-validation is spec ready, execution gated user+device, not done; HANGSYNTH32 D32-01 folds WEBSTOCK2/GUIDE43 supply words boot-cause NONE; SHAFIX50 is a harness L40 fix only, no photo. No photo in RELEASE28/HANGSYNTH32/SHAFIX50/PUSH116-present folds | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS36-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29/STATUS30/STATUS31/STATUS32/STATUS33/STATUS34/STATUS35/STATUS36; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS36-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot (inventory log) | UNCHANGED |
| C7 | Live disk `8786837504` margin `+1344917504` vs gate `7441920000`, delta `-7815168` vs STATUS35 (`STATUS36-AUDIT.md` C7) | STATUS37 live `8777355264` margin `+1335435264` at 2026-12-12T02:48:28+02:00 snapshot (inventory log; §Disk). STATUS36 `8786837504` / `1344917504` carried; delta `-9482240` vs STATUS36 start. Volatile dip/rebound band (see §Disk), no growth claim folded | CHANGED |
| C8 | Flash gates GATED; fold in HEAD `77aab12`: `TEST-GUIDE.md` lines 522-530 IN HEAD, blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit; TEST-GUIDE worktree (§Git/C8 STATUS36) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED: blob still `0c4f678d3deea7d79aa92280b68e416903f8e75c` at HEAD `d70d53a` (new bundle does not touch TEST-GUIDE: name-only list §Git), lines at HEAD identical to STATUS36 snapshot (inventory log: 661 lines, `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `FACTOR-CONFLICT` count 0, `8388608` count 3); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. WEBPIT3 `APPLICABLE-4096` (BOOT `67108864` B) is web-PIT size-GO only, ≠ flash GO, STOP pending dump. 67108864 size-GO ≠ flash GO STOP | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS36-AUDIT.md` C9) | No contradicting evidence in named sources read; PITGATE1/GUIDE42/RELEASE28/STATUS36/WEBPIT3/DEVSESS2/HANGSYNTH32/WEBSTOCK2/GUIDE43/SHAFIX50 snapshot tokens fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS36-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE28 `PASS: 0 BLOCKED: 7` is a release-gate verdict, not a FLASHDRY G1–G3 closure; DEVSESS2/HANGSYNTH32 device-session spec re-validation is not a FLASHDRY G1–G3 closure; WEBSTOCK2/GUIDE43 stock supply words are not a FLASHDRY closure; SHAFIX50 harness fix is not a FLASHDRY closure; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE27-AUDIT.md` PRESENT latest landed, gate `CHANGED: 0`; `RELEASE28-AUDIT.md` PRESENT in-flight at freeze (`STATUS36-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE28-AUDIT.md` PRESENT landed at snapshot (34461 B, tmp absent, logs count 6), `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (G7 WEBSTOCK2/GUIDE43 supply words only, files still missing on disk); `RELEASE27-AUDIT.md` PRESENT committed @HEAD `d70d53a` (32876 B), `BLOCKER-REFINED: 0` carried. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`). HANGSYNTH32 D32-01, SHAFIX50 FIXED, and PUSH115/PUSH116 audit landings fold no release-gate verdict. RELEASE28 counts `CHAIN-STATE-CHANGED: 0`. FD12BUILD `BUILD PASS` / chain PASS-L5 are build-chain verdicts, not release-gate counts | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS36-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS36 carried + live readlink this lane). No fetch verdict since STATUS36 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH19/HANGSYNTH23/HANGSYNTH24/HANGSYNTH27/HANGSYNTH28/HANGSYNTH29/HANGSYNTH30/HANGSYNTH31 (`STATUS36-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in HANGSYNTH32 PRESENT (HANGSYNTH32 `DELTA-ROWS: 1` D32-01 WEBSTOCK2/GUIDE43-landed, boot-cause NONE, counted once jointly), and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE22/RELEASE23/RELEASE24/RELEASE25/RELEASE26/RELEASE27/RELEASE28 PRESENT (`CHAIN-STATE-CHANGED: 0`). SHAFIX50 (hangsynth30 harness FIXED) folds no chain flip; WEBSTOCK2/GUIDE43 (stock supply words) fold no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS36. L5 PASS-BUILD
(STATUS36) stands; RELEASE28 release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH32 `PASS-L5`
carries the same fact (D32-01 is a WEBSTOCK2/GUIDE43-landed spec fold
fact, boot-cause NONE), succeeding HANGSYNTH31 D31-01.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains superseded.

Sibling delta since STATUS36 snapshot (02:44:53, HEAD `77aab12`):
`RELEASE28-AUDIT.md` PRESENT landed (34461 B — was in-flight at
STATUS36 freeze; `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`,
`BLOCKER-REFINED: 1` G7 words only; script PRESENT 23259 B, logs
count 6, tmp absent);
`acpi/HANGSYNTH32-AUDIT.md` PRESENT (42548 B — new lane;
`PASS-L5`, `DELTA-ROWS: 1` D32-01 WEBSTOCK2+GUIDE43 counted once,
boot-cause NONE; script PRESENT 27575 B, logs count 5, tmp absent;
uncommitted at HEAD);
`SHAFIX50-AUDIT.md` PRESENT (5938 B — new lane; hangsynth30 fix
`LIVE-GUARD → FIXED` at GUIDE43 L40, gate effect none; no own
script, logs count 6, tmp absent; uncommitted at HEAD);
`PUSH116-AUDIT.md` PRESENT at freeze (6243 B — absent at STATUS36
freeze and at this lane's first probe, present at inventory freeze;
script PRESENT 9681 B, logs count 8, tmp absent; uncommitted at
HEAD; STEP0 HEAD `77aab120…`; HEAD attribution NOT assumed from it);
`PUSH115-AUDIT.md` PRESENT committed @HEAD (6310 B — was ABSENT at
STATUS36 freeze; bundle commit `d70d53a` landed, subject quoted in
C1 ends `push115 record`; audit landing folds no claim flip beyond C1);
`STOCK-READY.md` GUIDE43 fold now committed @HEAD (blob
`a53d8384…`, was worktree-only at STATUS36 freeze);
`STATUS36-AUDIT.md` PRESENT (41305 B — prior lane, uncommitted at HEAD).
HEAD moved once and disk flipped among STATUS36 claims (§Delta C1+C7
only, `CHANGED: 2`, `UNCHANGED: 11`).
No gate verdict folded by any sibling (RELEASE28 gate `CHANGED: 0`;
HANGSYNTH32 boot-cause NONE; SHAFIX50 harness fix only;
WEBSTOCK2/GUIDE43 supply words only, files still missing).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `d70d53a`; HEAD full
  `d70d53af101727418b31ff8ac7774d4b31f17714` (inventory log), parent
  `77aab12020539101096e68872dcdd302ceebc2d6` (token `77aab120`,
  STATUS36 HEAD, subject
  `work: push114 record, release26, stocksess1, hangsynth29 devsess2, assets27, tmpimage15`,
  12 files changed, 3001 insertions(+)), whose parent is
  `89853522153b77d73100e099cfa066f9b43da329` (token `89853522`,
  PUSH113 bundle commit).
  HEAD subject at freeze (quoted verbatim from `git log`):
  `work: guide43 CP/CSC supply fold, webstock2 supply-found, release27, health50 clean, hangsynth30, push115 record`.
  Bundle = ASSETS29/GUIDE43/HEALTH50/PUSH115/RELEASE27/STOCK-READY/
  WEBSTOCK2/HANGSYNTH30 audits + their test scripts, 15 files changed,
  3247 insertions(+), 1 deletion(-) (inventory `show --stat`).
  TEST-GUIDE not in the new bundle (blob unchanged @HEAD, C8).
  STOCK-READY in the new bundle (blob `8cf0ab86…` → `a53d8384…`, C1);
  GUIDE43 supply fold now committed @HEAD.
  STATUS36 headline HEAD was `77aab12020539101096e68872dcdd302ceebc2d6`
  — HEAD moved once since (C1 CHANGED). Attribution: subject ends
  `push115 record`; do NOT re-attribute `d70d53af…` to PUSH116 by
  assumption (PUSH116 audit is a separate uncommitted sibling, below).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote match at snapshot: `git ls-remote origin HEAD` ==
  local HEAD full SHA `d70d53af101727418b31ff8ac7774d4b31f17714`
  (inventory log).
- PUSH115 verified: commit `d70d53af101727418b31ff8ac7774d4b31f17714`
  exists, parent `77aab120…`, subject as above (ends
  `push115 record`); remote matched it at freeze (PUSH115-AUDIT
  PRESENT 6310 B committed @HEAD, script PRESENT, logs count 8,
  tmp absent). Now HEAD — folded at C1.
- PUSH116 sibling: `PUSH116-AUDIT.md` PRESENT at snapshot
  (6243 B; `scripts/test-push116.py` PRESENT 9681 B;
  `logs/phase-push116-*` count 8; `tmp/phase-push116` absent =
  lane cleaned) — snapshot-or-absent stated (absent at first probe
  this lane, present at inventory freeze 2026-12-12T02:48:28+02:00);
  uncommitted at HEAD `d70d53a` (`git status --porcelain` `??`),
  its STEP0 HEAD `77aab12020539101096e68872dcdd302ceebc2d6`.
  This lane quotes HEAD subject verbatim and does NOT assume
  `d70d53af…` is the PUSH116 bundle.
  A sibling landing after 2026-12-12T02:48:28+02:00 is a
  successor-lane recheck, not folded here.
- RELEASE28 sibling: `RELEASE28-AUDIT.md` PRESENT at snapshot
  (34461 B; `scripts/test-release28.py` PRESENT 23259 B;
  `logs/phase-release28-*` count 6; `tmp/phase-release28` absent =
  lane cleaned) — snapshot-or-absent stated; landed form (was
  in-flight at STATUS36 freeze), `PASS: 0 BLOCKED: 7`, gate
  `CHANGED: 0`, `BLOCKER-REFINED: 1` (G7 WEBSTOCK2/GUIDE43 supply
  words only), folds no verdict flip.
- RELEASE27 sibling: `RELEASE27-AUDIT.md` PRESENT at snapshot
  (32876 B; `scripts/test-release27.py` PRESENT 22194 B;
  `logs/phase-release27-*` count 6; `tmp/phase-release27` absent) —
  now committed @HEAD `d70d53a` via bundle; snapshot HEAD (at its
  freeze) `8985352…` carried; gate `PASS: 0 BLOCKED: 7`,
  `CHANGED: 0`, `BLOCKER-REFINED: 0`. Folds no claim flip (C11 UNCHANGED).
- HANGSYNTH32 sibling: `acpi/HANGSYNTH32-AUDIT.md` PRESENT at snapshot
  (42548 B; `scripts/test-hangsynth32.py` PRESENT 27575 B;
  `logs/phase-hangsynth32-*` count 5; `tmp/phase-hangsynth32` absent) —
  new lane since STATUS36, uncommitted at HEAD `d70d53a`;
  `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1`, `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`,
  D32-01 WEBSTOCK2+GUIDE43-landed fold (counted once jointly),
  boot-cause NONE. HANGSYNTH31 carried:
  PRESENT (37435 B), `READINESS-CHAIN: PASS-L5`, D31-01.
- SHAFIX50 sibling: `SHAFIX50-AUDIT.md` PRESENT at snapshot
  (5938 B; no `scripts/test-shafix50.py`; `logs/phase-shafix50-*`
  count 6; `tmp/phase-shafix50` absent = lane cleaned) —
  new lane since STATUS36, uncommitted at HEAD `d70d53a`;
  edited ONLY `scripts/test-hangsynth30.py`: stale GUIDE42-L40 pin
  → GUIDE43 L40 verbatim at `STOCK-READY.md:40`, classification
  `LIVE-GUARD → FIXED`, hangsynth30 post-fix `RESULT PASS` rc0,
  seed FAIL rc1 expected there. Gate effect none (C11/C13).
  Task-stated summary folded: hangsynth30 FIXED, GUIDE43 L40.
- GUIDE43 sibling: `GUIDE43-AUDIT.md` PRESENT at snapshot
  (5640 B; `scripts/test-guide43.py` PRESENT 5388 B;
  `logs/phase-guide43-*` count 9; `tmp/phase-guide43` absent = lane
  cleaned) — was worktree-only at STATUS36 freeze; now committed
  @HEAD `d70d53a` via bundle; only edited doc `STOCK-READY.md` L40
  in place (42 lines preserved), adding `SUPPLY-SOURCE-FOUND` /
  `WEBSTOCK2` words + exact CP/CSC/HOME_CSC filenames named at
  source; CP/CSC tokens still `NO` in the same line (files still
  missing on disk). Folds no gate flip.
- WEBSTOCK2 sibling: `WEBSTOCK2-AUDIT.md` PRESENT at snapshot
  (11914 B; `scripts/test-webstock2.py` PRESENT 3529 B;
  `logs/phase-webstock2-*` count 4; `tmp/phase-webstock2` absent) —
  now committed @HEAD `d70d53a` via bundle (was uncommitted at
  STATUS36 freeze);
  verdict `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND` (S1+S2 Samfrew fetched
  in full, S3 Samfw corroborates): same-package
  `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
  `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
  `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`
  named at source for `A715FXXSBDXB1`; no file downloaded in that lane.
  Supply words only — files still missing on disk (live count 0).
- STOCKSESS2 sibling carried: `STOCKSESS2-AUDIT.md` PRESENT (10133 B) —
  committed at HEAD `d70d53a` parent chain via PUSH114 bundle files
  list carried (STOCKSESS1 folded D30-01 in HANGSYNTH30, re-validated
  D31-01 in HANGSYNTH31, carried §0 in HANGSYNTH32); `SPEC-CURRENT`, `STALE: 0`,
  `SLOT-ORDER-PROVEN`, CP/CSC NO user-supply STOP.
- STOCKSESS1 sibling carried: `STOCKSESS1-AUDIT.md` PRESENT (7226 B) —
  committed at HEAD `d70d53a` via parent chain; `SLOT-ORDER-PROVEN`,
  CP/CSC NO user-supply STOP.
- DEVSESS2 sibling carried: `DEVSESS2-AUDIT.md` PRESENT (14871 B;
  script PRESENT; logs count 5) — committed at HEAD `8985352` via
  parent bundle, carried at HEAD `d70d53a`; verdict
  `SPEC-CURRENT` unchanged.
- RELEASE26 sibling carried: `RELEASE26-AUDIT.md` PRESENT (34243 B) —
  committed at HEAD `d70d53a` via parent chain; gate verdicts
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
  committed, blob UNCHANGED at HEAD `d70d53a`. `git show HEAD:TEST-GUIDE.md`
  (661 lines) tokens PRESENT — `BOOT_bytes = parsed_int × F` gate,
  `APPLICABLE-4096` `16384×4096=67108864` B vs rejected
  `16384×512=8388608` B, `BOOT_bytes=67108864`, STOP pending dump
  (inventory log); `FACTOR-CONFLICT` count 0 at HEAD;
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS36 HEAD `77aab12`; old blob `2bf5778dcc46ec8e69f4026833d7bc45abff89d5`
  carried via STATUS29). Gate verdict itself remains GATED/STOP.
  TEST-GUIDE@HEAD gate tokens `BOOT_bytes=67108864` PRESENT at HEAD
  and `APPLICABLE-4096` PRESENT at HEAD — YES applicable at HEAD
  (STATUS36: YES, unchanged).
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `d70d53a`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), 42 lines @HEAD,
  `SLOT-ORDER-PROVEN` count 1 at HEAD,
  CP-absent token check @HEAD: `CP-PRESENT: NO` count 1 @HEAD,
  `CSC-PRESENT: NO` count 2 @HEAD, `HOME_CSC-PRESENT: NO` count 1
  @HEAD, `slot readiness 2/4` count 1 @HEAD, `WEBSTOCK1` count 1
  @HEAD, `WEBSTOCK2` count 1 @HEAD, `SUPPLY-SOURCE-FOUND` count 1
  @HEAD (inventory log) — YES @HEAD, blob changed since STATUS36
  (`8cf0ab8693b3a89357ec175f427c8f63dba4ce9a` → `a53d838467c59777db39af1beebf2a6fb5510557`,
  GUIDE43 fold committed). Worktree form at snapshot identical
  (42 lines, same counts), clean vs HEAD for this file.
  STOCK-READY@HEAD YES folds no flash/release verdict.
- Sibling snapshot states (snapshot 2026-12-12T02:48:28+02:00):
  `STATUS36-AUDIT.md` PRESENT (41305 B) — `CLAIMS: 13`, `CHANGED: 2`,
  `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD
  `77aab12020539101096e68872dcdd302ceebc2d6`, disk `8786837504`;
  baseline for this delta.
  `RELEASE28-AUDIT.md` PRESENT landed (34461 B; script PRESENT,
  logs count 6, tmp absent) — gate `BLOCKER-REFINED: 1` words only.
  `RELEASE27-AUDIT.md` PRESENT committed @HEAD (32876 B) —
  `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `BLOCKER-REFINED: 0`.
  `acpi/HANGSYNTH32-AUDIT.md` PRESENT (42548 B; script PRESENT,
  logs count 5, tmp absent) — `DELTA-ROWS: 1`,
  `READINESS-CHAIN: PASS-L5`, D32-01, uncommitted at HEAD.
  `SHAFIX50-AUDIT.md` PRESENT (5938 B) — hangsynth30 FIXED at
  GUIDE43 L40, `tmp/phase-shafix50` absent = lane cleaned.
  `PUSH116-AUDIT.md` PRESENT (6243 B) — uncommitted at HEAD,
  snapshot-or-absent (absent at first probe, present at freeze).
  `PUSH115-AUDIT.md` PRESENT committed @HEAD (6310 B) — bundle
  commit `d70d53a` verified by subject quote (C1).
  `GUIDE43-AUDIT.md` PRESENT (5640 B) — STOCK-READY supply fold
  now committed @HEAD, `tmp/phase-guide43` absent = lane cleaned.
  `WEBSTOCK2-AUDIT.md` PRESENT committed @HEAD (11914 B) —
  `SUPPLY-SOURCE-FOUND`, files still missing on disk.
  `RELEASE26-AUDIT.md` PRESENT (34243 B) — committed @HEAD parent chain.
  `acpi/HANGSYNTH31-AUDIT.md` PRESENT (37435 B) — `DELTA-ROWS: 1`,
  `READINESS-CHAIN: PASS-L5`, D31-01.
  `acpi/HANGSYNTH30-AUDIT.md` PRESENT (34224 B) — `DELTA-ROWS: 1`,
  `READINESS-CHAIN: PASS-L5`, committed @HEAD via bundle.
  `acpi/HANGSYNTH29-AUDIT.md` PRESENT (32785 B) — `DELTA-ROWS: 1`,
  `READINESS-CHAIN: PASS-L5`, committed @HEAD parent chain.
  `DEVSESS2-AUDIT.md` PRESENT (14871 B) — `SPEC-CURRENT`, committed @HEAD parent chain.
  `PUSH112-AUDIT.md` PRESENT (6500 B) — committed @HEAD via parent chain.
  `SHAFIX49-AUDIT.md` PRESENT (5265 B) — committed @HEAD via `2bc972ca`.
  `PUSH111-AUDIT.md` PRESENT (6275 B) — committed @HEAD via parent chain.
  `GUIDE42-AUDIT.md` PRESENT (4313 B) — committed @HEAD.
  `RELEASE23-AUDIT.md` PRESENT (31093 B) — committed @HEAD via `d70cea05`.
  `PUSH110-AUDIT.md` PRESENT (5932 B) — committed @HEAD via parent chain.
  `STOCKZIP1-AUDIT.md` PRESENT (12219 B) — CP/CSC absent 2/4 slots.
  `WEBSTOCK1-AUDIT.md` PRESENT — `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`.
  `scripts/test-status36.py` PRESENT (15603 B at snapshot).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS36 § rule carried). Remaining
device-gate blockers, all user/device-gated. DEVSESS2/STOCKSESS1
re-validated by STOCKSESS2 `SPEC-CURRENT` (0 stale) — spec ready,
**execution gated user+device**, not executed here:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4). The discriminators need a verbatim whole-screen
   photo no host audit can supply; DEVSESS1 §5 / DEVSESS2 specs that step
   (`no reboot command` after `BOOT upload successful`, whole-screen photo,
   `PHOTO-INTAKE.md` fields, `MemoryBaseAddress=` / `Exception at`
   SEC-vs-DXE discriminators) — spec ready, no photo landed.
   RELEASE28 device gates remain `BLOCKED` form carried;
   PIT-device absent: no same-session print-pit landed (item 2).
   Photo/PIT-device blockers unchanged by RELEASE28/HANGSYNTH32/
   SHAFIX50/PUSH116 sibling landings (words/harness only).
2. **PIT dump absent (BOOT size UNKNOWN) (user/device-gated)** — PIT gate token absent:
   `tmp/phase-flash-pit.txt` lexists=True size=389 B at snapshot
   (inventory log; size token `size=389`, entry_count=0, 0 `Entry #` blocks), but its content is a failed
   Heimdall log (`ERROR: Protocol initialisation failed!` form;
   head `Heimdall v2.2.2`), 0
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
   @HEAD parent chain (blob `8cf0ab8693b3a89357ec175f427c8f63dba4ce9a`
   at STATUS36). GUIDE43 extends the same L40 line
   with the WEBSTOCK2 supply source (`SUPPLY-SOURCE-FOUND`, token
   `WEBSTOCK2`): exact same-package files named at source —
   `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
   `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
   `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`
   — `user download same-package needed`; files still missing on disk
   (live Downloads CP/CSC DXB1 count 0 this lane, inventory log).
   That GUIDE43 fold is now committed @HEAD `d70d53a`
   (blob `a53d838467c59777db39af1beebf2a6fb5510557`, CP-absent
   tokens count 1 @HEAD) — commit landing only, no new files on disk.
   SHAFIX50 fixes the hangsynth30 harness pin to this GUIDE43 L40
   (`LIVE-GUARD → FIXED`) — harness words only, no file supplied.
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
presence does not satisfy a real-dir link. STATUS36 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS37 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried via STATUS36): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH32-AUDIT.md` PRESENT: `READINESS-CHAIN: PASS-L5`; RELEASE22/RELEASE23/RELEASE24/RELEASE25/RELEASE26/RELEASE27/RELEASE28 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS36,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH32, unchanged
fact, D32-01 spec-landed only) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE28, carried). Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS36 live `8786837504`, margin `+1344917504`;
  STATUS36 inventory-end `8786767872`, margin `+1344847872` (derived);
  STATUS35 live `8794652672`, margin `+1352732672`;
  STATUS35 inventory-end `8780759040`, margin `+1338839040`;
  STATUS35 df-end log `8799911936`, margin `+1357991936`;
  STATUS34 live `8488845312`, margin `+1046925312`;
  STATUS33 live `8796659712`, margin `+1354739712`;
  STATUS32 live `8818298880`, margin `+1376378880`;
  STATUS31 live `8832253952`, margin `+1390333952`;
  STATUS30 live `8838713344`, margin `+1396793344`;
  STATUS29 live `8842424320`, margin `+1400504320`.
- Live at STATUS37 inventory start: `DF_FREE 8777355264`, margin
  `+1335435264` vs gate `7441920000` at 2026-12-12T02:48:28+02:00
  snapshot (inventory log). Trend vs STATUS36 start:
  `8777355264-8786837504=-9482240` free (delta token `-9482240`).
  Second snapshot at inventory end: `8777351168`, delta vs start
  `-4096` (volatile within-lane). STATUS35 dip/rebound band carried:
  dip `8111595520`, rebound `8804466688`, STATUS35 end `8799911936`
  (df-end log) — volatile across concurrent lanes; snapshot value
  frozen above, not re-asserted live; no STATUS37 consumption
  claimed, no gate verdict rested on a single reading.
  The STATUS36→37 delta `-9482240` folds no growth claim;
  re-measure live before any build.
- RELEASE28 sibling (disk note there): volatile band at its snapshot,
  same band; build-capacity note only, no gate effect.
  New commit landed in window (HEAD `d70d53a`), no bundle img.

## Release gates (RELEASE28 landed, RELEASE27 committed)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE28-AUDIT.md` PRESENT
landed at snapshot (34461 B, uncommitted at HEAD `d70d53a`;
gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` — G7
WEBSTOCK2/GUIDE43 subform, words only, files still missing on disk;
RELEASE27's `BLOCKER-REFINED: 0` likewise carried). SHAFIX49 is
committed at HEAD via parent chain `2bc972ca`: harness subform
repaired and landed, G5 form (edited docs in both guides) still
unmet, verdict unchanged. SHAFIX50 (uncommitted) repairs the
hangsynth30 harness L40 pin to GUIDE43 verbatim — harness subform
only, G5 form still unmet, verdict unchanged.
`RELEASE27-AUDIT.md` PRESENT committed @HEAD (32876 B) — folds no
gate verdict change; latest landed release form is RELEASE28 above.
RELEASE26 carried same `PASS: 0 BLOCKED: 7` with `BLOCKER-REFINED: 0`;
RELEASE25 same with `BLOCKER-REFINED: 1`;
RELEASE24 same; RELEASE23 same; RELEASE22 same.
Neither new HEAD (`d70d53a`, subject quoted C1) nor `APPLICABLE-4096`
at HEAD (web ≠ dump) nor GUIDE42/GUIDE43 STOCKZIP1/WEBSTOCK2 fold
(STOCK-READY L40 words only, now committed @HEAD blob `a53d8384…`,
TEST-GUIDE blob unchanged) nor DEVSESS2/STOCKSESS2 spec-current nor
HANGSYNTH32 D32-01 nor SHAFIX50 harness fix nor the SHAFIX49 harness
fix committed @HEAD parent chain would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk, PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). HANGSYNTH32 D32-01 is boot-cause NONE, gate effect none;
STOCKSESS2 `SPEC-CURRENT` folds no gate verdict; WEBSTOCK2/GUIDE43
supply words fold no verdict (G7 refinement words only, counted
once in RELEASE28, not re-counted in HANGSYNTH32). No tag created,
nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status37.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `d70d53a` + full SHA
  `d70d53af101727418b31ff8ac7774d4b31f17714` as found, parent token
  `77aab120` + full SHA `77aab12020539101096e68872dcdd302ceebc2d6`
  (STATUS36 HEAD), grandparent token `89853522` + full SHA
  `89853522153b77d73100e099cfa066f9b43da329`,
  PUSH116-AUDIT PRESENT-snapshot token + PUSH115 PRESENT-committed
  token, RELEASE28 PRESENT landed token + `BLOCKER-REFINED: 1`
  subform, RELEASE27 PRESENT token + `BLOCKER-REFINED: 0` subform,
  RELEASE26 PRESENT token,
  HANGSYNTH32 PRESENT token + D32-01 subform,
  SHAFIX50 PRESENT token + `FIXED` / GUIDE43-L40 subform,
  GUIDE43 PRESENT token + STOCK-READY supply-fold subform,
  WEBSTOCK2 PRESENT token + `SUPPLY-SOURCE-FOUND` subform,
  STOCKSESS2 PRESENT token + `SPEC-CURRENT` / `STALE: 0` subforms,
  STOCKSESS1 PRESENT token + user-supply subform,
  DEVSESS2 PRESENT token + `SPEC-CURRENT` subform,
  `APPLICABLE-4096`, `FACTOR-CONFLICT` + `8388608` + `67108864` tokens,
  `16384` token,
  TEST-GUIDE@HEAD blob `0c4f678d…`,
  STOCK-READY@HEAD blob `a53d8384…` + old blob `8cf0ab86…`,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, disk tokens
  `8777355264` / `1335435264` / `-9482240` / `8786837504` /
  `1344917504` / `8777351168` / `1335431168` / `-4096` /
  `8794652672` / `1352732672` /
  `8780759040` / `1338839040` / `8799911936` / `1357991936` /
  `8111595520` / `8804466688` /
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
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` +
  `d70d53a` token,
  `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND` + `SUPPLY-SOURCE-FOUND` +
  exact CP/CSC/HOME_CSC filenames,
  `BL-PRESENT: YES`, `AP-PRESENT: YES`, `CP-PRESENT: NO`,
  `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0`,
  `slot readiness 2/4`,
  `BLOCKER-REFINED: 1`, `BLOCKER-REFINED: 0`,
  `CHANGED: 0`, `UNCHANGED: 7`,
  `DELTA-ROWS: 1`, `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`, `D32-01`, `D31-01`, `D30-01`,
  `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`,
  `0c4f678d3deea7d79aa92280b68e416903f8e75c`,
  `a53d838467c59777db39af1beebf2a6fb5510557`,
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
  snapshot time `2026-12-12T02:48:28+02:00`), named-source tokens per
  source file (STATUS36, RELEASE28, RELEASE27, HANGSYNTH32, SHAFIX50,
  GUIDE43, WEBSTOCK2, STOCKSESS2,
  STOCKSESS1, PUSH115, PUSH116, RELEASE26, DEVSESS2, PUSH112, SHAFIX49, RELEASE24,
  GUIDE42, HANGSYNTH31, HANGSYNTH30, STOCKZIP1, WEBSTOCK1, PITGATE1, TEST-GUIDE gate,
  FD12BUILD, PIT-AUDIT, STOCK-READY worktree) and the ≤200KB size guard
  per named source (oversize ⇒ size recorded + skip-with-token, token
  check skipped).
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df, PIT gate stat/`Entry #` count,
  TEST-GUIDE gate token, STOCK-READY slot-order + CP/CSC token,
  Downloads CP/CSC DXB1 count 0 asserted live,
  sibling audits/logs printed snapshot-only, not asserted
  (volatile in-flight/uncommitted lanes RELEASE28/HANGSYNTH32/
  SHAFIX50/PUSH116; HEAD/remote/TEST-GUIDE@HEAD/STOCK-READY@HEAD
  printed via inventory log, not re-asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status37/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status37/` removed at lane end, verified absent.
  Logs: `logs/phase-status37-*.log`.
  Deliverables only: `STATUS37-AUDIT.md`, `scripts/test-status37.py`,
  `logs/phase-status37-*.log`.
