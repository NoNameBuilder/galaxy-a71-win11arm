# STATUS73-AUDIT — status delta since STATUS72 (report only)

Lane STATUS73. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status73/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status73-*.log`. Harness: `scripts/test-status73.py`.

Inventory snapshot `logs/phase-status73-inventory.log`, snapshot
2026-12-12T04:41:45.192243+02:00 this lane (frozen; values are that
snapshot, not a live claim after it; inventory end
2026-12-12T04:41:46.022867+02:00). Concurrent siblings at freeze:

- HEAD is commit `091054c` (§Git; actual
  `091054c9523f6d7ae5a0162f50cc8c838f351d98` as found, HEADshort token
  `091054c9`, short=7 token `091054c`; attribution by `git log` subject
  quoted in C1 and by the 12-file bundle list in `show --stat` §Git;
  `PUSH165-AUDIT.md` PRESENT at snapshot naming HEAD itself,
  `PUSH164-AUDIT.md` PRESENT committed @HEAD,
  `RELEASE63-AUDIT.md` PRESENT committed @HEAD,
  `STATUS72-AUDIT.md` PRESENT at snapshot (absent from HEAD tree),
  `acpi/HANGSYNTH64-AUDIT.md` PRESENT at snapshot in-flight,
  `HEALTH91-AUDIT.md` PRESENT at snapshot.
  One commit landed since STATUS72 freeze (`36cbb9636f2256aaafe85f37249f2a323549e95e`, token `36cbb963`):
  HEAD now `091054c9523f6d7ae5a0162f50cc8c838f351d98`, parent
  `36cbb9636f2256aaafe85f37249f2a323549e95e` (token `36cbb963`, short token `36cbb96` — STATUS72 HEAD, now parent),
  grandparent `9c3d5ffa410b84f2a90885fe2502bff4c666758b` (token `9c3d5ffa`, short token `9c3d5ff`),
  great-grandparent `cc38b5bb577b829aeac3ee33512d49beff0aa393` (token `cc38b5bb`, short token `cc38b5b`),
  great-great-grandparent `d8f87e528cec20dd158bd5cbac672e2c0bd57567` (token `d8f87e52`, short token `d8f87e5`).
  `PUSH165-AUDIT.md` PRESENT at snapshot naming commit
  `091054c9523f6d7ae5a0162f50cc8c838f351d98` — that commit is HEAD itself;
  HEAD `091054c9523f6d7ae5a0162f50cc8c838f351d98` bundle (subject
  `work: push164 record, status71, release63, health90, assets78, tmpimage66`)
  is `ASSETS78-AUDIT.md` + `HEALTH90-AUDIT.md` + `PUSH164-AUDIT.md` +
  `RELEASE63-AUDIT.md` + `STATUS71-AUDIT.md` + `TMPIMAGE66-AUDIT.md` +
  their scripts incl. `scripts/test-release63.py` (12 files in
  `show --stat` §Git) —
  `STATUS73-AUDIT.md`, `STATUS72-AUDIT.md`, `RELEASE64-AUDIT.md`,
  `acpi/HANGSYNTH64-AUDIT.md`, `HEALTH91-AUDIT.md`, `ASSETS79-AUDIT.md`
  and `PUSH165-AUDIT.md` are NOT in that bundle and are absent from the
  HEAD tree at freeze.
  `PUSH165-AUDIT.md` PRESENT at snapshot (settled, tmp absent) created
  HEAD `091054c9523f6d7ae5a0162f50cc8c838f351d98` (start HEAD
  `36cbb9636f2256aaafe85f37249f2a323549e95e` per spawn token `36cbb963`);
  a later landing after the snapshot is a successor-lane recheck, not folded.
- `STATUS72-AUDIT.md` PRESENT at snapshot (44959 B, 534 lines —
  `CLAIMS: 13`, `CHANGED: 2`, `UNCHANGED: 11`, disk `8375595008`, HEAD
  `36cbb9636f2256aaafe85f37249f2a323549e95e`); script PRESENT 14688 B,
  logs count 5, `tmp/phase-status72` absent = lane cleaned, absent from
  HEAD tree at HEAD `091054c9523f6d7ae5a0162f50cc8c838f351d98`.
  Baseline for this delta.
- `RELEASE64-AUDIT.md` ABSENT at snapshot (script ABSENT at snapshot,
  logs count 0, `tmp/phase-release64` ABSENT at snapshot) —
  snapshot-or-absent absent, absent from HEAD tree. Folds no gate flip here.
- `RELEASE63-AUDIT.md` PRESENT committed @HEAD (29706 B, 276 lines;
  blob `c8d133e5cfdc8cd01947e0451568d22b0552b53d` @HEAD; in `091054c9`
  bundle; script PRESENT 16297 B, @HEAD blob
  `fe2bea3534bb210202a0293e345df70e95c5f019`, logs count 5,
  `tmp/phase-release63` absent = lane cleaned). Gate `PASS: 0 BLOCKED: 7`,
  `CHANGED: 0`, `BLOCKER-REFINED: 0` (that lane). Was ABSENT at STATUS72
  snapshot; its presence now folds no gate flip here.
- `RELEASE62-AUDIT.md` PRESENT committed @HEAD carried (29037 B, 272 lines;
  blob `9d65a0c3dd14ab49f7d93df4e35098de3e698441` @HEAD; in `36cbb963` bundle;
  script PRESENT 16077 B, logs count 5, tmp absent = lane cleaned).
  Gate `PASS: 0 BLOCKED: 7` there. Folds no gate flip here.
- `acpi/HANGSYNTH64-AUDIT.md` PRESENT at snapshot in-flight (33983 B, 406 lines;
  header still reads `HANGSYNTH63-AUDIT` at snapshot = in-flight copy;
  script PRESENT 14616 B at snapshot, logs count 1,
  `tmp/phase-hangsynth64` PRESENT at snapshot = lane in-flight) —
  snapshot-or-absent present, absent from HEAD tree at HEAD
  `091054c9523f6d7ae5a0162f50cc8c838f351d98`. Gate form there at snapshot
  `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` (that lane at snapshot);
  folds no gate flip here.
  `acpi/HANGSYNTH63-AUDIT.md` PRESENT at snapshot settled (33983 B, 406 lines;
  script PRESENT 14616 B, logs count 6, `tmp/phase-hangsynth63` absent =
  lane cleaned; `PASS-L5`, `DELTA-ROWS: 1` there). Was in-flight at
  STATUS72 snapshot; presence now folds no flip.
- `PUSH165-AUDIT.md` PRESENT at snapshot (3886 B, 50 lines; script
  PRESENT 10077 B, logs count 3, `tmp/phase-push165` absent = lane
  cleaned, absent from HEAD tree at HEAD
  `091054c9523f6d7ae5a0162f50cc8c838f351d98`) — records commit
  `091054c9523f6d7ae5a0162f50cc8c838f351d98` (HEAD itself), start HEAD
  `36cbb9636f2256aaafe85f37249f2a323549e95e` per its audit (token `36cbb963`).
- `PUSH164-AUDIT.md` PRESENT committed @HEAD (3784 B, 46 lines; blob
  `a250c166bb751ad49a54639428454558cb5bf865` @HEAD; in `091054c9` bundle;
  script PRESENT 10168 B, logs count 3, `tmp/phase-push164` absent = lane
  cleaned); records commit `36cbb9636f2256aaafe85f37249f2a323549e95e`
  (parent), start HEAD `9c3d5ffa410b84f2a90885fe2502bff4c666758b` per its audit.
- `HEALTH91-AUDIT.md` PRESENT at snapshot (16255 B, 233 lines; script
  PRESENT 4012 B, logs count 18, `tmp/phase-health91` absent = lane
  cleaned, absent from HEAD tree at HEAD
  `091054c9523f6d7ae5a0162f50cc8c838f351d98`) — `PASS: 8`, `FAIL-STATE: 2`
  (release63 + assets79 FAIL-STATE there; SHAFIX59/60 in flight per brief);
  folds no gate flip here.
- `SHAFIX59-AUDIT.md` ABSENT at snapshot (script ABSENT at snapshot,
  logs count 6, `tmp/phase-shafix59` ABSENT at snapshot = lane cleaned;
  its cleanup log names HEAD `091054c9523f6d7ae5a0162f50cc8c838f351d98`) —
  snapshot-or-absent absent, absent from HEAD tree. No SHAFIX59 audit
  verdict folded here.
- `SHAFIX60-AUDIT.md` ABSENT at snapshot (script ABSENT at snapshot,
  logs count 4, `tmp/phase-shafix60` PRESENT at snapshot = lane in-flight) —
  snapshot-or-absent absent, absent from HEAD tree. No SHAFIX60 audit
  verdict folded here.
- `OUTCOMERC6-AUDIT.md` PRESENT at snapshot settled (6319 B, 90 lines;
  script PRESENT 5260 B, logs count 5, `tmp/phase-outcomerc6` absent =
  lane cleaned, absent from HEAD tree at HEAD
  `091054c9523f6d7ae5a0162f50cc8c838f351d98`; verdict there
  `OUTCOME-CURRENT`). Was in-flight at STATUS72 snapshot; folds no flip.
- `PHONEREADY10-AUDIT.md` PRESENT carried (8292 B, 103 lines; `RUNBOOK-CURRENT` there).
- `PITGATE9-AUDIT.md` PRESENT carried settled (8325 B, 174 lines).
- `ASSETS79-AUDIT.md` PRESENT at snapshot (19838 B, 374 lines; script
  PRESENT 13718 B, logs count 8, `tmp/phase-assets79` absent = lane
  cleaned at snapshot, absent from HEAD tree) — HEALTH91 FAIL-STATE there;
  folds no gate flip here.
- `STATUS71-AUDIT.md` PRESENT committed @HEAD (blob
  `a7ae4c59e1255727ecb65831da9b3e92c9c782a7` @HEAD; in `091054c9` bundle).
- `OUTCOME@HEAD` GUIDE46 form blob `74611f380e021ed249bc37bda2df85a14659f77d`
  UNCHANGED at HEAD `091054c9523f6d7ae5a0162f50cc8c838f351d98` (§Git, same blob as STATUS72).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS72 claim → current evidence token → verdict)

| # | STATUS72 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `36cbb96`, full `36cbb9636f2256aaafe85f37249f2a323549e95e` (HEADshort-as-found token `36cbb963`); parent `9c3d5ffa410b84f2a90885fe2502bff4c666758b` (token `9c3d5ffa`), grandparent `cc38b5bb577b829aeac3ee33512d49beff0aa393` (token `cc38b5bb`), great-grandparent `d8f87e528cec20dd158bd5cbac672e2c0bd57567` (token `d8f87e52`), great-great-grandparent `cfdbd53255a7923924e467483b7e52ccb9d1950f` (token `cfdbd532`); HEAD subject `work: push163 record, status71, release63, health90, assets77, tmpimage65`, 8 files changed, 1728 insertions(+) (`STATUS72-AUDIT.md` C1) | HEAD short `091054c`, full `091054c9523f6d7ae5a0162f50cc8c838f351d98` (HEADshort-as-found token `091054c9`); parent `36cbb9636f2256aaafe85f37249f2a323549e95e` (token `36cbb963`, short token `36cbb96` — STATUS72 HEAD, now parent), grandparent `9c3d5ffa410b84f2a90885fe2502bff4c666758b` (token `9c3d5ffa`, short token `9c3d5ff`), great-grandparent `cc38b5bb577b829aeac3ee33512d49beff0aa393` (token `cc38b5bb`, short token `cc38b5b`), great-great-grandparent `d8f87e528cec20dd158bd5cbac672e2c0bd57567` (token `d8f87e52`, short token `d8f87e5`); HEAD subject (quoted): `work: push164 record, status71, release63, health90, assets78, tmpimage66`, 12 files changed, 2366 insertions(+), 22 deletions(-). Parent subject: `work: push163 record, status71, release63, health90, assets77, tmpimage65`, 8 files changed, 1728 insertions(+). Grandparent subject: `work: push162 record, status70, release62, assets76, tmpimage64`, 13 files changed, 3243 insertions(+). Great-grandparent subject: `work: push161 record, status69, release61, health89, assets75, tmpimage63`, 12 files changed, 2872 insertions(+). One commit landed since STATUS72 freeze: HEAD `091054c9523f6d7ae5a0162f50cc8c838f351d98` bundle is the 12-file list in `show --stat` §Git — `ASSETS78-AUDIT.md` + `HEALTH90-AUDIT.md` + `PUSH164-AUDIT.md` + `RELEASE63-AUDIT.md` + `STATUS71-AUDIT.md` + `TMPIMAGE66-AUDIT.md` + scripts incl. `scripts/test-release63.py`. `STATUS72-AUDIT.md` PRESENT at snapshot, script PRESENT, logs count 5, tmp absent cleaned, absent from HEAD tree; `RELEASE64-AUDIT.md` ABSENT at snapshot, script ABSENT, logs count 0, tmp absent, absent from HEAD tree; `RELEASE63-AUDIT.md` PRESENT committed @HEAD, script PRESENT, logs count 5, tmp absent cleaned; `acpi/HANGSYNTH64-AUDIT.md` PRESENT at snapshot in-flight, script PRESENT, logs count 1, tmp present in-flight, absent from HEAD tree; `PUSH165-AUDIT.md` PRESENT at snapshot settled, script PRESENT, logs count 3, tmp absent cleaned, absent from HEAD tree, records HEAD itself, start HEAD token `36cbb963`; `PUSH164-AUDIT.md` PRESENT committed @HEAD in `091054c9` bundle; `HEALTH91-AUDIT.md` PRESENT at snapshot, `SHAFIX59-AUDIT.md` ABSENT at snapshot, `SHAFIX60-AUDIT.md` ABSENT at snapshot — completions after the snapshot are successor-lane rechecks, not folded. `BISECT@HEAD` GUIDE45 form YES at HEAD `091054c9523f6d7ae5a0162f50cc8c838f351d98` (blob `1953befa2a331ecf11a21f11f513eff956205fe3`, §Git — same blob as STATUS72). `STOCK-READY@HEAD` blob UNCHANGED `a53d838467c59777db39af1beebf2a6fb5510557`. `TEST-GUIDE@HEAD` blob UNCHANGED `0c4f678d3deea7d79aa92280b68e416903f8e75c`. `PHONE-READY@HEAD` blob UNCHANGED `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form. `OUTCOME@HEAD` GUIDE46 form YES at HEAD `091054c9523f6d7ae5a0162f50cc8c838f351d98` (blob `74611f380e021ed249bc37bda2df85a14659f77d`, §Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS72-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS72 carried) | UNCHANGED |
| C3 | Remote equality at STATUS72 snapshot: `git ls-remote origin HEAD = 36cbb9636f2256aaafe85f37249f2a323549e95e` == local HEAD full SHA `36cbb9636f2256aaafe85f37249f2a323549e95e`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS72-AUDIT.md` C3) | Equality relation UNCHANGED, SHA token moved with C1: `git ls-remote origin HEAD = 091054c9523f6d7ae5a0162f50cc8c838f351d98` == local HEAD full SHA `091054c9523f6d7ae5a0162f50cc8c838f351d98` at snapshot 2026-12-12T04:41:45.192243+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0`. A later landing/push after the snapshot is a successor-lane recheck, not folded here | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS72-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE63 device gates remain blocked form as found there; RELEASE64 absent folds no photo; HANGSYNTH64 folds no photo; HEALTH91 folds no photo (harness-health words only); PHONEREADY10 folds no photo (RUNBOOK-CURRENT words only) | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS72-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS72; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS72-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot (inventory log) | UNCHANGED |
| C7 | Live disk `8375595008` margin `+933675008` vs gate `7441920000`, delta `-12607488` vs STATUS71 start (`STATUS72-AUDIT.md` C7) | STATUS73 live `8369938432` margin `+928018432` at 2026-12-12T04:41:45.192243+02:00 snapshot (inventory log; §Disk). STATUS72 `8375595008` / `933675008` carried; delta `-5656576` vs STATUS72 start. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS72-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all four living docs: blobs at HEAD `091054c9523f6d7ae5a0162f50cc8c838f351d98` identical to STATUS72 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 (harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate; PITGATE9 restates live dump 389 B junk rc2 there) — BOOT size UNKNOWN on device, flash gated separately. BISECT@HEAD GUIDE45 form keeps the BOOT gate line `:63` byte-preserved. 67108864 size-GO ≠ flash GO STOP | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS72-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `091054c9523f6d7ae5a0162f50cc8c838f351d98` (no new bundle touches PHONE-READY, §Git); PHONEREADY10 PRESENT carried (`RUNBOOK-CURRENT` there @`36cbb963`) folds no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS72-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE63 `PASS: 0 BLOCKED: 7` is a release-gate verdict, not a FLASHDRY G1–G3 closure; RELEASE64 absent folds none; PITGATE9 device-gate refresh is not a FLASHDRY G1–G3 closure; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE62-AUDIT.md` PRESENT committed @HEAD settled, gate form there; `RELEASE63-AUDIT.md` ABSENT at snapshot (`STATUS72-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE64-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 0, tmp absent, absent from HEAD tree) folds no new gate verdict; `RELEASE63-AUDIT.md` PRESENT committed @HEAD (29706 B, 276 lines, script PRESENT 16297 B, logs count 5, tmp absent cleaned, blob `c8d133e5…` @HEAD), `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` (that lane), not re-counted. `RELEASE62-AUDIT.md` PRESENT committed carried same gate form there, not re-counted. HEALTH91 `FAIL-STATE: 2` release63/assets79 harness verdict there folds no gate flip. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS72-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS72 carried + live readlink this lane). No fetch verdict since STATUS72 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH63/HANGSYNTH62 (`STATUS72-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH64-AUDIT.md` PRESENT at snapshot in-flight (script PRESENT, `DELTA-ROWS: 1`) and `acpi/HANGSYNTH63-AUDIT.md` PRESENT settled, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE63 PRESENT committed @HEAD (`CHAIN-STATE-CHANGED: 0` there). No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS72. L5 PASS-BUILD
(STATUS72) stands; RELEASE63 release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH64 at snapshot
carries the same `PASS-L5` fact.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS72 snapshot (04:39:19, HEAD `36cbb9636f2256aaafe85f37249f2a323549e95e`):
`STATUS72-AUDIT.md` PRESENT at snapshot settled (44959 B; script PRESENT
14688 B, logs count 5, tmp absent = lane cleaned; absent from HEAD tree);
`RELEASE64-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 0, tmp absent);
`RELEASE63-AUDIT.md` PRESENT committed @HEAD (29706 B; script PRESENT
16297 B, logs count 5, tmp absent = lane cleaned;
`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` that lane;
blob `c8d133e5…` @HEAD);
`RELEASE62-AUDIT.md` PRESENT committed @HEAD carried (29037 B;
`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` that lane;
blob `9d65a0c3…` @HEAD);
`acpi/HANGSYNTH64-AUDIT.md` PRESENT at snapshot in-flight (33983 B; script PRESENT 14616 B,
logs count 1, tmp present at snapshot; header still `HANGSYNTH63-AUDIT`;
`READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` that lane at snapshot; absent from HEAD tree);
`acpi/HANGSYNTH63-AUDIT.md` PRESENT at snapshot settled (33983 B; script PRESENT 14616 B,
logs count 6, tmp absent = lane cleaned;
`READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` that lane; absent from HEAD tree);
`PUSH165-AUDIT.md` PRESENT at snapshot (3886 B; script PRESENT 10077 B, logs count 3, tmp absent = lane cleaned;
records HEAD `091054c9…`, start HEAD `36cbb963…` per its audit; absent from HEAD tree);
`PUSH164-AUDIT.md` PRESENT committed @HEAD (3784 B; script PRESENT
10168 B, logs count 3, tmp absent = lane cleaned; blob `a250c166…` @HEAD; in `091054c9` bundle; records commit `36cbb963…`, start HEAD `9c3d5ffa` per its audit);
`HEALTH91-AUDIT.md` PRESENT at snapshot (16255 B; script PRESENT 4012 B, logs count 18, tmp absent = lane cleaned;
`PASS: 8`, `FAIL-STATE: 2` release63+assets79 that lane; absent from HEAD tree);
`SHAFIX59-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 6, tmp absent = lane cleaned at snapshot);
`SHAFIX60-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 4, tmp present in-flight at snapshot);
`ASSETS79-AUDIT.md` PRESENT at snapshot (19838 B; script PRESENT 13718 B, logs count 8, tmp absent = lane cleaned at snapshot;
HEALTH91 FAIL-STATE there; absent from HEAD tree);
`OUTCOMERC6-AUDIT.md` PRESENT at snapshot settled (6319 B; script PRESENT 5260 B, logs count 5, tmp absent = lane cleaned;
`OUTCOME-CURRENT` that lane; absent from HEAD tree);
`PHONEREADY10-AUDIT.md` PRESENT carried (8292 B; `RUNBOOK-CURRENT` there);
`PITGATE9-AUDIT.md` PRESENT carried settled (8325 B; dump `size=389` rc2 STOP that lane);
`STATUS71-AUDIT.md` PRESENT committed @HEAD (blob `a7ae4c59…` @HEAD; in `091054c9` bundle).
HEAD moved once since STATUS72 snapshot (`36cbb9636f2256…` → `091054c9523f…`), remote equality still holds, and the
disk value moved among STATUS72 claims (§Delta C1+C7 only, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE64-absent
folds none; RELEASE63-committed gate verdict unchanged; HANGSYNTH64-present folds none;
HEALTH91-present folds none; SHAFIX59/60-absent fold none; PHONEREADY10 folds none;
PITGATE9 folds none; PUSH165-present folds none; PUSH164-committed folds none;
CP/CSC files still missing).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `091054c`; HEADshort token `091054c9`; HEAD full
  `091054c9523f6d7ae5a0162f50cc8c838f351d98` (inventory log), parent
  `36cbb9636f2256aaafe85f37249f2a323549e95e` (token `36cbb963`, subject
  `work: push163 record, status71, release63, health90, assets77, tmpimage65`,
  8 files changed, 1728 insertions(+)), whose parent is
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b` (token `9c3d5ffa`,
  subject `work: push162 record, status70, release62, assets76, tmpimage64`,
  13 files changed, 3243 insertions(+)), whose parent
  is `cc38b5bb577b829aeac3ee33512d49beff0aa393` (token `cc38b5bb`,
  subject `work: push161 record, status69, release61, health89, assets75, tmpimage63`,
  12 files changed, 2872 insertions(+)), whose parent is
  `d8f87e528cec20dd158bd5cbac672e2c0bd57567` (token `d8f87e52`,
  subject `work: push160 record, status68, release60, health88, assets74, tmpimage62`,
  12 files changed, 2770 insertions(+)).
  HEAD subject at freeze (quoted verbatim from `git log`):
  `work: push164 record, status71, release63, health90, assets78, tmpimage66`.
  Bundle = ASSETS78/HEALTH90/PUSH164/RELEASE63/STATUS71/TMPIMAGE66 audits + scripts incl.
  `scripts/test-release63.py`, 12 files changed, 2366 insertions(+), 22 deletions(-)
  (inventory `show --stat`). `STATUS73-AUDIT.md` / `STATUS72-AUDIT.md` /
  `RELEASE64-AUDIT.md` / `acpi/HANGSYNTH64-AUDIT.md` / `HEALTH91-AUDIT.md` / `ASSETS79-AUDIT.md` / `PUSH165-AUDIT.md`
  named nowhere as audit files in the subject are NOT in the bundle (absent from HEAD tree).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS72 headline HEAD was `36cbb9636f2256aaafe85f37249f2a323549e95e`
  — HEAD moved once since (C1 CHANGED). Attribution:
  subject quoted above and the 12-file bundle; `PUSH165-AUDIT.md`
  PRESENT at snapshot (3886 B, 50 lines; start HEAD
  `36cbb9636f2256aaafe85f37249f2a323549e95e` per its audit,
  records commit `091054c9523f6d7ae5a0162f50cc8c838f351d98`, HEAD itself;
  script PRESENT 10077 B, logs count 3 at snapshot, `tmp/phase-push165`
  absent at snapshot = lane cleaned, absent from HEAD tree)
  records the HEAD commit+push it created (`091054c9…`); HEAD `091054c9…`
  attribution rests on `git log` + `show --stat`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `git ls-remote origin HEAD` =
  `091054c9523f6d7ae5a0162f50cc8c838f351d98` == local HEAD full SHA
  `091054c9523f6d7ae5a0162f50cc8c838f351d98` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED,
  equality still holds at the C1 HEAD token `091054c9`).
- RELEASE64 sibling snapshot-or-absent ABSENT:
  `RELEASE64-AUDIT.md` ABSENT at snapshot (script ABSENT at snapshot;
  `logs/phase-release64-*` count 0 at snapshot;
  `tmp/phase-release64` ABSENT at snapshot; absent from HEAD
  tree at HEAD `091054c9…`). No RELEASE64 landing folded; a landing
  after the snapshot is a successor-lane recheck, not folded.
- RELEASE63 sibling committed: `RELEASE63-AUDIT.md` PRESENT
  committed @HEAD `091054c9523f6d7ae5a0162f50cc8c838f351d98` (29706 B, 276 lines; blob
  `c8d133e5cfdc8cd01947e0451568d22b0552b53d` at HEAD `091054c9…`; script @HEAD blob
  `fe2bea3534bb210202a0293e345df70e95c5f019`) — gate `PASS: 0 BLOCKED: 7` there.
- RELEASE62 sibling committed carried: `RELEASE62-AUDIT.md` PRESENT
  committed @HEAD `091054c9523f6d7ae5a0162f50cc8c838f351d98` (29037 B, 272 lines; blob
  `9d65a0c3dd14ab49f7d93df4e35098de3e698441` at HEAD `091054c9…`) — gate `PASS: 0 BLOCKED: 7` there.
- STATUS72 sibling snapshot-or-absent PRESENT: `STATUS72-AUDIT.md` PRESENT
  at snapshot (44959 B, 534 lines; script PRESENT 14688 B at snapshot;
  `logs/phase-status72-*` count 5 at snapshot;
  `tmp/phase-status72` absent at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `091054c9…`) — baseline, `CHANGED: 2` there.
- STATUS71 sibling committed: `STATUS71-AUDIT.md` PRESENT
  committed @HEAD (44685 B, 539 lines carried; blob
  `a7ae4c59e1255727ecb65831da9b3e92c9c782a7` at HEAD; in `091054c9` bundle).
- PUSH165 sibling PRESENT at snapshot: `PUSH165-AUDIT.md` PRESENT
  at snapshot (3886 B, 50 lines; script PRESENT 10077 B at snapshot;
  `logs/phase-push165-*` count 3 at snapshot;
  `tmp/phase-push165` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `091054c9…`) — start HEAD `36cbb9636f2256aaafe85f37249f2a323549e95e` (token `36cbb963`) per spawn and per its audit.
  Records commit `091054c9523f6d7ae5a0162f50cc8c838f351d98` (HEAD itself).
  No later landing folded; a landing after the snapshot is a
  successor-lane recheck, not folded.
- PUSH164 sibling committed: `PUSH164-AUDIT.md` PRESENT committed
  @HEAD `091054c9…` (3784 B, 46 lines; blob
  `a250c166bb751ad49a54639428454558cb5bf865` at HEAD `091054c9…`; in
  `091054c9` bundle) — records commit `36cbb963…` (parent), names
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b` start token.
- PUSH163 sibling committed carried: `PUSH163-AUDIT.md` PRESENT
  committed @HEAD carried (4090 B, 51 lines; blob `ee4aaf2492368c2ceefdcb69145061a0ce01eeb4` @HEAD).
- HEALTH91 sibling PRESENT at snapshot: `HEALTH91-AUDIT.md` PRESENT
  at snapshot (16255 B, 233 lines; script PRESENT 4012 B at snapshot;
  `logs/phase-health91-*` count 18 at snapshot;
  `tmp/phase-health91` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `091054c9…`) — `PASS: 8`, `FAIL-STATE: 2`
  (release63 + assets79) there; SHAFIX59/60 in flight per brief.
  Folds no verdict flip.
- SHAFIX59 sibling snapshot-or-absent ABSENT cleaned:
  `SHAFIX59-AUDIT.md` ABSENT at snapshot (script ABSENT at snapshot;
  `logs/phase-shafix59-*` count 6 at snapshot;
  `tmp/phase-shafix59` ABSENT at snapshot). No SHAFIX59 audit verdict folded.
- SHAFIX60 sibling snapshot-or-absent ABSENT in-flight:
  `SHAFIX60-AUDIT.md` ABSENT at snapshot (script ABSENT at snapshot;
  `logs/phase-shafix60-*` count 4 at snapshot;
  `tmp/phase-shafix60` PRESENT at snapshot in-flight). No SHAFIX60 audit verdict folded.
- PITGATE9 sibling PRESENT settled: `PITGATE9-AUDIT.md` PRESENT
  at snapshot (8325 B, 174 lines; script PRESENT 7636 B at snapshot;
  `logs/phase-pitgate9-*` count 6 at snapshot;
  `tmp/phase-pitgate9` absent at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `091054c9…`) — dump `size=389` rc2 `BOOT-SIZE-NOT-FOUND` STOP there.
  Folds no verdict flip.
- HANGSYNTH64 sibling PRESENT at snapshot in-flight:
  `acpi/HANGSYNTH64-AUDIT.md` PRESENT at snapshot (33983 B, 406 lines;
  header still reads `HANGSYNTH63-AUDIT` at snapshot;
  own script `scripts/test-hangsynth64.py` PRESENT 14616 B at snapshot;
  `logs/phase-hangsynth64-*` count 1 at snapshot;
  `tmp/phase-hangsynth64` PRESENT at snapshot in-flight).
  Folds no verdict flip. Absent from HEAD tree at HEAD `091054c9…`.
  `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` that lane at snapshot.
- HANGSYNTH63 sibling PRESENT settled at snapshot:
  `acpi/HANGSYNTH63-AUDIT.md` PRESENT at snapshot settled (33983 B, 406 lines;
  script PRESENT 14616 B, logs count 6, tmp absent = lane cleaned;
  `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` that lane at snapshot).
  Folds no verdict flip. Absent from HEAD tree at HEAD `091054c9…`.
- OUTCOMERC6 sibling PRESENT settled at snapshot: `OUTCOMERC6-AUDIT.md` PRESENT
  at snapshot (6319 B, 90 lines; script PRESENT 5260 B at snapshot;
  `logs/phase-outcomerc6-*` count 5 at snapshot;
  `tmp/phase-outcomerc6` absent = lane cleaned) — `OUTCOME-CURRENT` there.
  Folds no verdict flip. Absent from HEAD tree at HEAD `091054c9…`.
- PHONEREADY10 sibling PRESENT carried:
  `PHONEREADY10-AUDIT.md` PRESENT (8292 B, 103 lines;
  `RUNBOOK-CURRENT` there). Folds no verdict flip.
- OUTCOMERC5 sibling PRESENT carried: `OUTCOMERC5-AUDIT.md` PRESENT (6205 B, 89 lines; `OUTCOME-CURRENT` there).
- Carried references: `acpi/HANGSYNTH62-AUDIT.md` PRESENT (`READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` there); OUTCOMERC5 verdict `OUTCOME-CURRENT` carried, folds no flip; `STATUSRC1-AUDIT.md` PRESENT carried verdict `STATUS63-CURRENT` there, folds no flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `091054c9…`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (same blob as STATUS72). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `091054c9…`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS72). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `091054c9…` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `091054c9…`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS72 HEAD `36cbb9636f2256…`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `091054c9…`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS72 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS72. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.
- Sibling snapshot states (snapshot 2026-12-12T04:41:45.192243+02:00):
  `STATUS72-AUDIT.md` PRESENT at snapshot (44959 B) — `CLAIMS: 13`,
  `CHANGED: 2`, `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD
  `36cbb9636f2256aaafe85f37249f2a323549e95e`, disk `8375595008`;
  baseline for this delta, absent from HEAD tree.
  `RELEASE64-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 0, tmp absent) — snapshot-or-absent absent, absent from HEAD tree.
  `RELEASE63-AUDIT.md` PRESENT committed @HEAD (29706 B; script PRESENT
  16297 B, logs count 5, tmp absent = lane cleaned; blob `c8d133e5…` @HEAD) — settled, gate `PASS: 0 BLOCKED: 7` that lane.
  `acpi/HANGSYNTH64-AUDIT.md` PRESENT at snapshot in-flight (33983 B; script
  PRESENT 14616 B, logs count 1, tmp present in-flight) — snapshot-or-absent
  present, absent from HEAD tree.
  `OUTCOMERC6-AUDIT.md` PRESENT at snapshot settled (6319 B; script PRESENT 5260 B,
  logs count 5, tmp absent = lane cleaned) — snapshot-or-absent present, absent from HEAD tree.
  `PUSH165-AUDIT.md` PRESENT at snapshot (3886 B; script PRESENT 10077 B, logs count 3, tmp absent = lane cleaned) — snapshot-or-absent present,
  absent from HEAD tree, start HEAD token `36cbb963`, records HEAD `091054c9…`.
  `PUSH164-AUDIT.md` PRESENT committed @HEAD (3784 B; blob `a250c166…` @HEAD) — settled.
  `HEALTH91-AUDIT.md` PRESENT at snapshot (16255 B; script PRESENT 4012 B, logs count 18, tmp absent = lane cleaned) — `FAIL-STATE: 2` there.
  `SHAFIX59-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 6, tmp absent).
  `SHAFIX60-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 4, tmp present in-flight).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS72 § rule carried). Remaining
blockers, all user/device-gated:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready in
   DEVSESS/STOCKSESS lanes, no photo landed. RELEASE63 device gates
   remain blocked form as found there; RELEASE64 absent folds none;
   PITGATE9 folds no photo; HANGSYNTH64 folds no photo; HEALTH91 folds no photo;
   PHONEREADY10 folds no photo; OUTCOMERC6 folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE64-absent/
   HANGSYNTH64-present/HEALTH91-present/PHONEREADY10-present/OUTCOMERC6-present/
   PITGATE9-present/PUSH165-present/PUSH164-committed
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
presence does not satisfy a real-dir link. STATUS72 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS73 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS72 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS72 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH64-AUDIT.md` PRESENT at snapshot in-flight and `acpi/HANGSYNTH63-AUDIT.md` PRESENT settled: `READINESS-CHAIN: PASS-L5`; RELEASE63 PRESENT committed release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS72,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH64,
unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE63, carried). Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS72 live `8375595008`, margin `+933675008`;
  STATUS72 inventory-end `8375529472`, margin `+933607472`;
  STATUS71 live `8388202496`, margin `+946282496`;
  STATUS70 live `8396296192`, margin `+954376192`;
  STATUS69 live `8403820544`, margin `+961900544`;
  STATUS68 live `8410886144`, margin `+968966144`.
  (Older carried values via STATUS72 §Disk, not re-counted here.)
- Live at STATUS73 inventory start: `DF_FREE 8369938432`, margin
  `+928018432` vs gate `7441920000` at 2026-12-12T04:41:45.192243+02:00
  snapshot (inventory log). Trend vs STATUS72 start:
  `8369938432-8375595008=-5656576` free (delta token `-5656576`).
  Second snapshot at inventory end: `8369934336`, margin `+928014336`,
  delta vs start `-4096` (volatile within-lane, concurrent lanes),
  delta vs STATUS72 start `-5660672`, delta vs STATUS72 end `-5595136`.
  STATUS35 dip/rebound
  band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS73
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS72→73 delta `-5656576` folds no growth claim;
  re-measure live before any build.
- RELEASE64-absent/HANGSYNTH64-present/HEALTH91-present/SHAFIX59-absent/SHAFIX60-absent/PUSH165-present siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One new commit landed in window (HEAD `091054c9523f6d7ae5a0162f50cc8c838f351d98` bundle),
  no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH64/HANGSYNTH63 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS73 snapshot
  2026-12-12T04:41:45.192243+02:00 remaining-hours note (measured at
  2026-12-12T04:41:46.022737+02:00 inventory trio line): LIVE remaining
  `15.75` h to the fd10 20:26 crossing (`15:44` remaining, 56690 s),
  `15.75` h to the pack10 20:26 crossing (`15:45` remaining, 56704 s),
  `17.25` h to the 21:56 crossing (`17:15` remaining, 62105 s)
  today 2026-12-12 (+02:00). STATUS72 carried remaining tokens:
  `15.79` / `17.29` / `15:47` / `17:17` / `56837` / `56851` / `62252`. No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE64 absent form at snapshot, RELEASE63 committed carried)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE63-AUDIT.md` PRESENT
committed carried (29706 B, 276 lines, blob `c8d133e5…` @HEAD;
gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0` — that lane's
snapshot counts, no gate flip).
`RELEASE64-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 0,
tmp absent) folds no
new gate verdict beyond snapshot-only. `RELEASE62-AUDIT.md` PRESENT committed carried folds none new.
HEALTH91 `FAIL-STATE: 2` (release63 + assets79 harness FAIL there,
SHAFIX59/60 in flight per brief) is a harness-health verdict, not a
release-gate flip.
Neither HEAD (`091054c9523f6d7ae5a0162f50cc8c838f351d98`, subject quoted C1, moved once) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor GUIDE42/GUIDE43/GUIDE44/
GUIDE45/GUIDE46 folds (STOCK-READY L40 + PHONE-READY step-7 + BISECT Safety
+ OUTCOME §0/§2 committed @HEAD chain, blobs `bdc8512f…` / `1953befa…` /
`a53d8384…` / `74611f38…`, TEST-GUIDE blob unchanged) nor DEVSESS/STOCKSESS spec-current nor
HANGSYNTH64 nor PHONEREADY10 nor OUTCOMERC6 nor PITGATE9 nor STOCKREADY6 `RUNBOOK-CURRENT` nor STOCKSESS6 `SPEC-CURRENT`
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk, PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status73.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `091054c9` + short=7 token `091054c`
  + full SHA `091054c9523f6d7ae5a0162f50cc8c838f351d98` as found, parent
  token `36cbb963` + full SHA
  `36cbb9636f2256aaafe85f37249f2a323549e95e`,
  grandparent token `9c3d5ffa` + full SHA
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b`,
  great-grandparent token `cc38b5bb` + full SHA
  `cc38b5bb577b829aeac3ee33512d49beff0aa393`,
  great-great-grandparent token `d8f87e52` + full SHA
  `d8f87e528cec20dd158bd5cbac672e2c0bd57567`,
  RELEASE64-ABSENT token (snapshot-or-absent, printed only),
  HANGSYNTH64-PRESENT token,
  PUSH165-PRESENT token,
  RELEASE63-PRESENT-committed token + `BLOCKER-REFINED: 0` subform,
  HANGSYNTH63-PRESENT token + `PASS-L5` subform + `DELTA-ROWS: 1`,
  HEALTH91-PRESENT token + `FAIL-STATE: 2` subform,
  SHAFIX59-ABSENT token (snapshot-or-absent, printed only),
  SHAFIX60-ABSENT token (snapshot-or-absent, printed only),
  STATUS72-PRESENT token,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote-equality token
  (`ls-remote origin HEAD = 091054c9523f6d7ae5a0162f50cc8c838f351d98` == HEAD `091054c9`, `0 0`),
  disk tokens `8369938432` / `928018432` / `-5656576` / `8369934336` /
  `928014336` / `-5660672` / `-5595136` / `-4096` /
  `8375595008` / `933675008` / `-12607488` /
  `8375529472` / `933607472` / `-12673024` / `-12513280` / `-65536` /
  `8388202496` / `946282496` / `8396296192` / `954376192` / `8403820544` / `961900544` /
  `8410886144` / `968966144` /
  `7441920000` / `8111595520` / `8804466688`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `15.75` / `17.25` / `15:44` / `15:45` / `17:15` / `56690` /
  `56704` / `62105` / `15.79` / `17.29` / `15:47` /
  `17:17` / `56837` / `56851` / `62252`,
  snapshot time `2026-12-12T04:41:45.192243+02:00`), named-source tokens per
  source file (STATUS72, RELEASE63, RELEASE62, RELEASE61, RELEASE60, acpi/HANGSYNTH64, acpi/HANGSYNTH63, acpi/HANGSYNTH62, acpi/HANGSYNTH61, acpi/HANGSYNTH60,
  PITGATE9, PITGATE8, PUSH165, PUSH164, PUSH163,
  HEALTH91, ASSETS79,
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
  RELEASE64/HANGSYNTH64/SHAFIX60; sibling audit presence snapshot-only, not asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status73/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status73/` removed at lane end, verified absent.
  Logs: `logs/phase-status73-*.log`.
  Deliverables only: `STATUS73-AUDIT.md`, `scripts/test-status73.py`,
  `logs/phase-status73-*.log`.
