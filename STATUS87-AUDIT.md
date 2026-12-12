# STATUS87-AUDIT — status delta since STATUS86 (report only)

Lane STATUS87. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status87/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status87-*.log`. Harness: `scripts/test-status87.py`.

Inventory snapshot `logs/phase-status87-inventory.log`, snapshot
2026-12-12T05:17:12.747636+02:00 this lane (frozen; values are that
snapshot, not a live claim after it; inventory end
2026-12-12T05:17:13.557350+02:00). Concurrent siblings at freeze:

- HEAD is commit `8f8701d6` (§Git; actual
  `8f8701d67909d456afa73c868cc72b939420fab1` as found, HEADshort token
  `8f8701d6`, short=7 token `8f8701d`; attribution by `git log` subject
  quoted in C1 and by the 12-file bundle list in `show --stat` §Git;
  `STATUS86-AUDIT.md` PRESENT at snapshot settled, absent from HEAD tree,
  recording disk `8248782848` there (token `8248782848`),
  `RELEASE80-AUDIT.md` PRESENT at snapshot settled,
  `acpi/HANGSYNTH78-AUDIT.md` ABSENT at snapshot,
  `PHOTOREC13-AUDIT.md` PRESENT at snapshot settled,
  `PUSH180-AUDIT.md` ABSENT at snapshot (HEAD `8f8701d6` start
  expected per spawn, token `8f8701d6`, actual HEAD `8f8701d6` at freeze,
  no mismatch on current HEAD; PUSH180 may land after the snapshot).
  One commit landed since STATUS86 freeze: HEAD now
  `8f8701d67909d456afa73c868cc72b939420fab1`, parent
  `edfd92234d65c254de5f243a84cb297ac6d8d1f9` (token `edfd9223`, short token `edfd922` — STATUS86 HEAD),
  grandparent `a98e535f2469e7af21b3d5e37414e3c68392b586` (token `a98e535f`, short token `a98e535`),
  great-grandparent `af53e403713e7e749e434890088656a83caba748` (token `af53e403`, short token `af53e40`),
  great-great-grandparent `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` (token `ee07a9ba`, short token `ee07a9b`),
  great-great-great-grandparent `32c1a8d8a76c0588da8f17704df887df88386cb4` (token `32c1a8d8`, short token `32c1a8d`),
  great-great-great-great-grandparent `43107844183c2db253e5dc80dbba13461bbedc7f` (token `43107844`, short token `4310784`),
  great-great-great-great-great-grandparent `d658c63bb6397e1021b272e12fea61d62c19354b` (token `d658c63b`, short token `d658c63`),
  great-great-great-great-great-grandparent `d4e3dd061f59b11c9003feb315d0917d55b0ca76` (token `d4e3dd06`, short token `d4e3dd0`),
  great-great-great-great-great-grandparent `d6082534691f6b80a3ef6f6f07087d28ff6b56cb` (token `d6082534`, short token `d608253`),
  great-great-great-great-great-great-grandparent `093a3aec29c966d0f660da13fcca2df228e27078` (token `093a3aec`, short token `093a3ae`),
  great-great-great-great-great-great-great-grandparent `be06d14c86055b5476bb9d2747a003d036633f9b` (token `be06d14c`, short token `be06d14`),
  great-great-great-great-great-great-great-grandparent `833de04f4028ba68b1c5e0a9177dd7489f63cb5b` (token `833de04f`, short token `833de04`),
  great-great-great-great-great-great-great-grandparent `e2f0f378e48cb02227fdeff5a667e41b9a825358` (token `e2f0f378`, short token `e2f0f37`),
  great-great-great-great-great-great-great-grandparent `091054c9523f6d7ae5a0162f50cc8c838f351d98` (token `091054c9`, short token `091054c`, carried).
  HEAD `8f8701d67909d456afa73c868cc72b939420fab1` bundle (subject
  `work: push178 record, status85, release79, health105, assets92, tmpimage80`)
  is `ASSETS92-AUDIT.md` + `HEALTH105-AUDIT.md` + `PUSH178-AUDIT.md` +
  `RELEASE79-AUDIT.md` + `STATUS85-AUDIT.md` + `TMPIMAGE80-AUDIT.md` +
  their scripts incl. `scripts/test-status85.py`
  (12 files in `show --stat` §Git) —
  `STATUS86-AUDIT.md`, `RELEASE80-AUDIT.md`, `acpi/HANGSYNTH78-AUDIT.md`,
  `PHOTOREC13-AUDIT.md`, `PUSH180-AUDIT.md`, `PUSH179-AUDIT.md`,
  `acpi/HANGSYNTH77-AUDIT.md`
  are NOT in that bundle and are absent from the HEAD tree at freeze.
  `STATUS86-AUDIT.md` PRESENT at snapshot settled (51082 B, 542 lines;
  script `scripts/test-status86.py` PRESENT 18376 B at snapshot,
  logs count 5, `tmp/phase-status86` ABSENT at snapshot = lane cleaned,
  absent from HEAD tree) — snapshot-or-absent present.
  `RELEASE80-AUDIT.md` PRESENT at snapshot settled (28846 B, 174 lines;
  script `scripts/test-release80.py` PRESENT 15472 B at snapshot,
  logs count 5 at snapshot, `tmp/phase-release80` ABSENT at snapshot,
  absent from HEAD tree) —
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` there.
  `acpi/HANGSYNTH78-AUDIT.md` ABSENT at snapshot (script `scripts/test-hangsynth78.py` ABSENT at snapshot,
  logs count 1 at snapshot, `tmp/phase-hangsynth78` lexists=True at snapshot (in-flight lane),
  absent from HEAD tree) — snapshot-or-absent absent.
  `PHOTOREC13-AUDIT.md` PRESENT at snapshot settled (13631 B, 159 lines;
  script `scripts/test-photorec13.py` PRESENT 7354 B at snapshot,
  logs count 0 at snapshot, `tmp/phase-photorec13` ABSENT at snapshot,
  absent from HEAD tree) — snapshot-or-absent present settled; its probe HEAD there
  `8f8701d67909d456afa73c868cc72b939420fab1` (token `8f8701d6`) agrees.
  `PUSH180-AUDIT.md` ABSENT at snapshot (script `scripts/test-push180.py` ABSENT at snapshot,
  logs count 0 at snapshot, `tmp/phase-push180` lexists=True at snapshot (in-flight lane),
  absent from HEAD tree; start HEAD
  `8f8701d67909d456afa73c868cc72b939420fab1` per spawn expected token `8f8701d6`, actual HEAD at freeze
  `8f8701d67909d456afa73c868cc72b939420fab1`; PUSH179 STEP0 start was token `edfd9223` there,
  commit token `8f8701d6` there) — snapshot-or-absent absent; HEAD actual at freeze is `8f8701d6`,
  a PUSH180 landing after the snapshot (it may land the `8f8701d6` bundle
  record successor) is a successor-lane recheck, not folded.
  `RELEASE79-AUDIT.md` PRESENT committed @HEAD (28373 B, 169 lines; blob
  `18806e29e7df6fb69b4f84b1fac4b4dfc2cdaf1f` @HEAD; in `8f8701d6` bundle;
  script `scripts/test-release79.py` PRESENT 15388 B, logs count 5,
  `tmp/phase-release79` absent = lane cleaned) — `PASS: 0 BLOCKED: 7`,
  `CHANGED: 0`, `BLOCKER-REFINED: 0` there. Was PRESENT settled absent-from-HEAD-tree at STATUS86 snapshot, now committed. Carried; folds no gate flip here.
  `acpi/HANGSYNTH77-AUDIT.md` PRESENT settled at snapshot (64952 B, 521 lines;
  script `scripts/test-hangsynth77.py` PRESENT 21838 B at snapshot, logs count 5,
  `tmp/phase-hangsynth77` ABSENT at snapshot = lane cleaned,
  absent from HEAD tree) — was ABSENT at STATUS86 snapshot, now settled;
  `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` there.
  `PUSH179-AUDIT.md` PRESENT settled at snapshot (3814 B, 50 lines;
  script `scripts/test-push179.py` PRESENT 9964 B at snapshot, logs count 2,
  `tmp/phase-push179` ABSENT at snapshot = lane cleaned, absent from HEAD tree;
  commit `8f8701d67909d456afa73c868cc72b939420fab1` there) — was ABSENT at STATUS86 snapshot, now settled.
  `STATUS86-AUDIT.md` baseline for this delta: `CLAIMS: 13`, `CHANGED: 2`,
  `UNCHANGED: 11`, disk `8248782848` there.
- `OUTCOME@HEAD` GUIDE46 form blob `74611f380e021ed249bc37bda2df85a14659f77d`
  UNCHANGED at HEAD `8f8701d67909d456afa73c868cc72b939420fab1` (§Git, same blob as STATUS86).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS86 claim → current evidence token → verdict)

| # | STATUS86 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `edfd922`, full `edfd92234d65c254de5f243a84cb297ac6d8d1f9` (HEADshort-as-found token `edfd9223`); parent `a98e535f2469e7af21b3d5e37414e3c68392b586` (token `a98e535f`, short token `a98e535`), grandparent `af53e403713e7e749e434890088656a83caba748` (token `af53e403`), great-grandparent `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` (token `ee07a9ba`), great-great-grandparent `32c1a8d8a76c0588da8f17704df887df88386cb4` (token `32c1a8d8`), great-great-great-grandparent `43107844183c2db253e5dc80dbba13461bbedc7f` (token `43107844`), great-great-great-grandparent `d658c63bb6397e1021b272e12fea61d62c19354b` (token `d658c63b`), great-great-great-grandparent `d4e3dd061f59b11c9003feb315d0917d55b0ca76` (token `d4e3dd06`), great-great-great-grandparent `d6082534691f6b80a3ef6f6f07087d28ff6b56cb` (token `d6082534`), great-great-great-grandparent `093a3aec29c966d0f660da13fcca2df228e27078` (token `093a3aec`), great-great-great-grandparent `be06d14c86055b5476bb9d2747a003d036633f9b` (token `be06d14c`), great-great-great-great-grandparent `833de04f4028ba68b1c5e0a9177dd7489f63cb5b` (token `833de04f`), great-great-great-great-grandparent `e2f0f378e48cb02227fdeff5a667e41b9a825358` (token `e2f0f378`); HEAD subject `work: push177 record, status84, release78, health104, assets91, tmpimage79`, 12 files changed, 2553 insertions(+) (`STATUS86-AUDIT.md` C1) | HEAD short `8f8701d`, full `8f8701d67909d456afa73c868cc72b939420fab1` (HEADshort-as-found token `8f8701d6`); parent `edfd92234d65c254de5f243a84cb297ac6d8d1f9` (token `edfd9223`, short token `edfd922` — STATUS86 HEAD), grandparent `a98e535f2469e7af21b3d5e37414e3c68392b586` (token `a98e535f`, short token `a98e535`), great-grandparent `af53e403713e7e749e434890088656a83caba748` (token `af53e403`, short token `af53e40`), great-great-grandparent `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` (token `ee07a9ba`, short token `ee07a9b`), great-great-great-grandparent `32c1a8d8a76c0588da8f17704df887df88386cb4` (token `32c1a8d8`, short token `32c1a8d`), great-great-great-grandparent `43107844183c2db253e5dc80dbba13461bbedc7f` (token `43107844`, short token `4310784`), great-great-great-grandparent `d658c63bb6397e1021b272e12fea61d62c19354b` (token `d658c63b`, short token `d658c63`), great-great-great-grandparent `d4e3dd061f59b11c9003feb315d0917d55b0ca76` (token `d4e3dd06`, short token `d4e3dd0`), great-great-great-grandparent `d6082534691f6b80a3ef6f6f07087d28ff6b56cb` (token `d6082534`, short token `d608253`), great-great-great-grandparent `093a3aec29c966d0f660da13fcca2df228e27078` (token `093a3aec`, short token `093a3ae`), great-great-great-grandparent `be06d14c86055b5476bb9d2747a003d036633f9b` (token `be06d14c`, short token `be06d14`), great-great-great-great-grandparent `833de04f4028ba68b1c5e0a9177dd7489f63cb5b` (token `833de04f`, short token `833de04`), great-great-great-great-great-great-grandparent `e2f0f378e48cb02227fdeff5a667e41b9a825358` (token `e2f0f378`, short token `e2f0f37`), great-great-great-great-great-great-great-grandparent `091054c9523f6d7ae5a0162f50cc8c838f351d98` (token `091054c9`, short token `091054c`). One commit landed since STATUS86 freeze (HEAD now push178 bundle `8f8701d6…`, §Git). HEAD subject (quoted): `work: push178 record, status85, release79, health105, assets92, tmpimage80`, 12 files changed, 2578 insertions(+), 0 deletions(-). Parent subject: `work: push177 record, status84, release78, health104, assets91, tmpimage79`, 12 files changed, 2553 insertions(+), 0 deletions(-). Grandparent subject: `work: push176 record, status83, release77, health103, assets90, tmpimage78`, 12 files changed, 2528 insertions(+), 0 deletions(-). `STATUS86-AUDIT.md` PRESENT settled at snapshot, script `scripts/test-status86.py` PRESENT, logs count 5, tmp absent cleaned, absent from HEAD tree; `RELEASE80-AUDIT.md` PRESENT settled at snapshot, script PRESENT, logs count 5 at snapshot, tmp absent, absent from HEAD tree; `acpi/HANGSYNTH78-AUDIT.md` ABSENT at snapshot, script ABSENT, logs count 1, tmp lexists=True in-flight at snapshot, absent from HEAD tree; `PHOTOREC13-AUDIT.md` PRESENT settled at snapshot, script PRESENT, logs count 0 at snapshot, tmp absent, absent from HEAD tree; `PUSH180-AUDIT.md` ABSENT at snapshot, script ABSENT, logs count 0, tmp lexists=True in-flight at snapshot, absent from HEAD tree, spawn start HEAD token `8f8701d6` actual HEAD `8f8701d6`; `RELEASE79-AUDIT.md` PRESENT committed @HEAD carried, script PRESENT, logs count 5, tmp absent cleaned, in `8f8701d6` bundle; `acpi/HANGSYNTH77-AUDIT.md` PRESENT settled at snapshot, script PRESENT, logs count 5, tmp absent cleaned, absent from HEAD tree; `PUSH179-AUDIT.md` PRESENT settled at snapshot, script PRESENT, logs count 2, tmp absent cleaned, absent from HEAD tree; completions after the snapshot are successor-lane rechecks, not folded. `BISECT@HEAD` GUIDE45 form YES at HEAD `8f8701d67909d456afa73c868cc72b939420fab1` (blob `1953befa2a331ecf11a21f11f513eff956205fe3`, §Git — same blob as STATUS86). `STOCK-READY@HEAD` blob UNCHANGED `a53d838467c59777db39af1beebf2a6fb5510557`. `TEST-GUIDE@HEAD` blob UNCHANGED `0c4f678d3deea7d79aa92280b68e416903f8e75c`. `PHONE-READY@HEAD` blob UNCHANGED `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form. `OUTCOME@HEAD` GUIDE46 form YES at HEAD `8f8701d67909d456afa73c868cc72b939420fab1` (blob `74611f380e021ed249bc37bda2df85a14659f77d`, §Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS86-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS86 carried) | UNCHANGED |
| C3 | Remote equality at STATUS86 snapshot: `git ls-remote origin HEAD = edfd92234d65c254de5f243a84cb297ac6d8d1f9` == local HEAD full SHA `edfd92234d65c254de5f243a84cb297ac6d8d1f9`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS86-AUDIT.md` C3) | Equality relation UNCHANGED, SHA token follows C1: `git ls-remote origin HEAD = 8f8701d67909d456afa73c868cc72b939420fab1` == local HEAD full SHA `8f8701d67909d456afa73c868cc72b939420fab1` at snapshot 2026-12-12T05:17:12.747636+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0`. A later landing/push after the snapshot (PUSH180 audit may land) is a successor-lane recheck, not folded here | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS86-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. PHOTOREC13 `PHOTO-CURRENT` form re-validation there is not a received photo; RELEASE80 device gates remain blocked form as found there; HANGSYNTH78 absent folds no photo; PHOTOREC13 settled folds no photo; PUSH180 absent folds no photo; RELEASE79 committed carries no photo | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS86-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS86; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS86-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot (inventory log, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `8248782848` margin `+806862848` vs gate `7441920000`, delta `-8351744` vs STATUS85 start (`STATUS86-AUDIT.md` C7) | STATUS87 live `8242966528` margin `+801046528` at 2026-12-12T05:17:12.747636+02:00 snapshot (inventory log; §Disk). STATUS86 `8248782848` / `806862848` carried; delta `-5816320` vs STATUS86 start. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS86-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all four living docs: blobs at HEAD `8f8701d67909d456afa73c868cc72b939420fab1` identical to STATUS86 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS86 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. BISECT@HEAD GUIDE45 form keeps the BOOT gate line `:63` byte-preserved. 67108864 size-GO ≠ flash GO STOP. PHOTOREC13 settled folds no flash GO; RELEASE80 `PASS: 0 BLOCKED: 7` re-validates the same STOP form, folds no flash GO; PITGATE13 `Flash STOP unchanged:` form there folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS86-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `8f8701d67909d456afa73c868cc72b939420fab1` (no new bundle touches PHONE-READY, §Git); HANGSYNTH78 absent form folds no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS86-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE80 `PASS: 0 BLOCKED: 7` is a release-gate verdict, not a FLASHDRY G1–G3 closure; HANGSYNTH78 absent folds none; PHOTOREC13 settled folds none; PUSH180 absent folds none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE79-AUDIT.md` PRESENT at snapshot, gate form there; `RELEASE78-AUDIT.md` PRESENT committed @HEAD carried (`STATUS86-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE80-AUDIT.md` PRESENT settled at snapshot (28846 B, 174 lines, script PRESENT, logs count 5 at snapshot, tmp absent, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` (that lane), not re-counted. `RELEASE79-AUDIT.md` PRESENT committed @HEAD (blob `18806e29e7df6fb69b4f84b1fac4b4dfc2cdaf1f`) same gate form there, not re-counted. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS86-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS86 carried + live readlink this lane). No fetch verdict since STATUS86 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH76 (`STATUS86-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH77-AUDIT.md` PRESENT settled at snapshot, and `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH76-AUDIT.md` carried settled, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE80 at snapshot / RELEASE79 committed @HEAD (`CHAIN-STATE-CHANGED: 0` form there). No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS86. L5 PASS-BUILD
(STATUS86) stands; RELEASE80 release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH77 settled carries
the same `PASS-L5` fact, HANGSYNTH76 carried likewise.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS86 snapshot (2026-12-12T05:15:06.989808+02:00, HEAD `edfd92234d65c254de5f243a84cb297ac6d8d1f9`):
`STATUS86-AUDIT.md` PRESENT settled at snapshot (51082 B; script PRESENT 18376 B, logs count 5, tmp absent = lane cleaned; absent from HEAD tree; baseline `CHANGED: 2` there);
`RELEASE80-AUDIT.md` PRESENT settled at snapshot (28846 B; script PRESENT 15472 B, logs count 5 at snapshot, tmp absent;
`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` that lane; absent from HEAD tree);
`acpi/HANGSYNTH78-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 1, tmp lexists=True in-flight at snapshot;
absent from HEAD tree);
`PHOTOREC13-AUDIT.md` PRESENT settled at snapshot (13631 B; script PRESENT 7354 B, logs count 0 at snapshot, tmp absent = lane cleaned;
absent from HEAD tree; probe HEAD `8f8701d6` token `8f8701d` there);
`PUSH180-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 0, tmp lexists=True in-flight at snapshot; absent from HEAD tree; start HEAD `8f8701d67909d456afa73c868cc72b939420fab1` token `8f8701d6` per spawn, actual HEAD `8f8701d6` verified);
`RELEASE79-AUDIT.md` PRESENT committed @HEAD carried (28373 B; blob `18806e29e7df6fb69b4f84b1fac4b4dfc2cdaf1f` @HEAD; script PRESENT 15388 B, logs count 5, tmp absent = lane cleaned; in `8f8701d6` bundle — was PRESENT settled absent-from-HEAD-tree at STATUS86 snapshot, now committed);
`acpi/HANGSYNTH77-AUDIT.md` PRESENT settled at snapshot (64952 B; script PRESENT 21838 B, logs count 5, tmp absent = lane cleaned;
`READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` that lane; absent from HEAD tree — was ABSENT at STATUS86 snapshot, now settled);
`PUSH179-AUDIT.md` PRESENT settled at snapshot (3814 B; script PRESENT 9964 B, logs count 2, tmp absent = lane cleaned;
commit `8f8701d6` that lane; absent from HEAD tree — was ABSENT at STATUS86 snapshot, now settled);
`STATUS85-AUDIT.md` PRESENT committed @HEAD carried (47711 B class; blob in `8f8701d6` bundle — was PRESENT settled absent-from-HEAD-tree at STATUS86 snapshot, now committed; `STATUS84-AUDIT.md` blob `3160cd52067d27087d7830d89d002f096f40cf64` @HEAD parent chain);
`PUSH178-AUDIT.md` PRESENT committed @HEAD carried (in `8f8701d6` bundle).
HEAD moved since STATUS86 snapshot (`edfd92234d65c254de5f243a84cb297ac6d8d1f9` →
`8f8701d67909d456afa73c868cc72b939420fab1`, push178 bundle landed via PUSH179 lane),
remote equality still holds, and the
disk value moved among STATUS86 claims (§Delta C1/C7 only, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE80-settled
folds none new; HANGSYNTH78-absent folds none; PHOTOREC13-settled folds none; PUSH180-absent folds none;
RELEASE79-committed folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `8f8701d`; HEADshort token `8f8701d6`; HEAD full
  `8f8701d67909d456afa73c868cc72b939420fab1` (inventory log), parent
  `edfd92234d65c254de5f243a84cb297ac6d8d1f9` (token `edfd9223`, short token `edfd922`, subject
  `work: push177 record, status84, release78, health104, assets91, tmpimage79`,
  12 files changed, 2553 insertions(+)), whose parent is
  `a98e535f2469e7af21b3d5e37414e3c68392b586` (token `a98e535f`,
  short token `a98e535`, subject `work: push176 record, status83, release77, health103, assets90, tmpimage78`,
  12 files changed, 2528 insertions(+)), whose parent is
  `af53e403713e7e749e434890088656a83caba748` (token `af53e403`,
  short token `af53e40`, subject `work: push175 record, status82, release76, health102, assets89, tmpimage77`,
  12 files changed, 2682 insertions(+), 0 deletions(-)), whose parent is
  `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` (token `ee07a9ba`,
  short token `ee07a9b`, subject `work: push174 record, status81, release74, health101, assets88, tmpimage76`,
  12 files changed, 2630 insertions(+), 0 deletions(-)), whose parent is
  `32c1a8d8a76c0588da8f17704df887df88386cb4` (token `32c1a8d8`,
  short token `32c1a8d`, subject `work: push173 record, status80, release73, health100, assets87, tmpimage75`,
  12 files changed, 2629 insertions(+), 0 deletions(-)), whose parent is
  `43107844183c2db253e5dc80dbba13461bbedc7f` (token `43107844`,
  subject `work: push172 record, status79, release72, health99, assets86, tmpimage74`,
  12 files changed, 2667 insertions(+), 0 deletions(-)), whose parent is
  `d658c63bb6397e1021b272e12fea61d62c19354b` (token `d658c63b`,
  subject `work: push171 record, status78, release71, health98, assets85, tmpimage73`,
  12 files changed, 2782 insertions(+), 0 deletions(-)), whose parent is
  `d4e3dd061f59b11c9003feb315d0917d55b0ca76` (token `d4e3dd06`,
  subject `work: push170 record, status77, release70, health97, assets84, tmpimage72`,
  12 files changed, 2845 insertions(+), 0 deletions(-)), whose parent is
  `d6082534691f6b80a3ef6f6f07087d28ff6b56cb` (token `d6082534`,
  subject `work: push169 record, status76, release67, health94, assets83, tmpimage71`,
  12 files changed, 2681 insertions(+), 0 deletions(-)), whose parent is
  `093a3aec29c966d0f660da13fcca2df228e27078` (token `093a3aec`,
  subject `work: push168 record, status75, release66, health93, assets82, tmpimage70`,
  12 files changed, 2791 insertions(+), 0 deletions(-)), whose parent is
  `be06d14c86055b5476bb9d2747a003d036633f9b` (token `be06d14c`,
  subject `work: push167 record, status74, release65, health92, assets81, tmpimage69`,
  10 files changed, 2481 insertions(+), 0 deletions(-)), whose parent is
  `833de04f4028ba68b1c5e0a9177dd7489f63cb5b` (token `833de04f`,
  subject `work: push166 record, status73, release64, health92, assets80, tmpimage68`,
  12 files changed, 2824 insertions(+), 0 deletions(-)), whose parent is
  `e2f0f378e48cb02227fdeff5a667e41b9a825358` (token `e2f0f378`,
  subject `work: push165 record, status72, release64, health91, assets79, tmpimage67`,
  12 files changed, 2557 insertions(+), 0 deletions(-)), whose parent is
  `091054c9523f6d7ae5a0162f50cc8c838f351d98` (token `091054c9`,
  subject `work: push164 record, status71, release63, health90, assets78, tmpimage66`,
  12 files changed, 2366 insertions(+), 22 deletions(-)).
  HEAD subject at freeze (quoted verbatim from `git log`):
  `work: push178 record, status85, release79, health105, assets92, tmpimage80`.
  Bundle = ASSETS92/HEALTH105/PUSH178/RELEASE79/STATUS85/TMPIMAGE80 audits + scripts incl.
  `scripts/test-status85.py`, 12 files changed, 2578 insertions(+), 0 deletions(-)
  (inventory `show --stat`). `STATUS86-AUDIT.md` / `RELEASE80-AUDIT.md` /
  `acpi/HANGSYNTH78-AUDIT.md` / `PHOTOREC13-AUDIT.md` / `PUSH180-AUDIT.md` /
  `PUSH179-AUDIT.md` / `acpi/HANGSYNTH77-AUDIT.md`
  named nowhere as audit files in the subject are NOT in the bundle (absent from HEAD tree).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS86 headline HEAD was `edfd92234d65c254de5f243a84cb297ac6d8d1f9`
  — HEAD moved since (C1 CHANGED). Attribution:
  subject quoted above and the 12-file bundle; PUSH180 audit may land after snapshot (successor recheck).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `git ls-remote origin HEAD` =
  `8f8701d67909d456afa73c868cc72b939420fab1` == local HEAD full SHA
  `8f8701d67909d456afa73c868cc72b939420fab1` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED,
  equality still holds at the C1 HEAD token `8f8701d6`, parent token `edfd9223`).
- RELEASE80 sibling snapshot-or-absent PRESENT settled:
  `RELEASE80-AUDIT.md` PRESENT at snapshot (28846 B, 174 lines; script PRESENT 15472 B at snapshot;
  `logs/phase-release80-*` count 5 at snapshot;
  `tmp/phase-release80` ABSENT at snapshot; absent from HEAD
  tree at HEAD `8f8701d6…`) — gate `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` there. Folds no gate flip.
- HANGSYNTH78 sibling snapshot-or-absent ABSENT:
  `acpi/HANGSYNTH78-AUDIT.md` ABSENT at snapshot (script `scripts/test-hangsynth78.py` ABSENT at snapshot;
  `logs/phase-hangsynth78-*` count 1 at snapshot;
  `tmp/phase-hangsynth78` lexists=True at snapshot (in-flight lane); absent from HEAD
  tree at HEAD `8f8701d6…`) — no form folded.
- PHOTOREC13 sibling snapshot-or-absent PRESENT settled: `PHOTOREC13-AUDIT.md` PRESENT
  at snapshot (13631 B, 159 lines; script `scripts/test-photorec13.py` PRESENT 7354 B at snapshot;
  `logs/phase-photorec13-*` count 0 at snapshot;
  `tmp/phase-photorec13` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `8f8701d6…`) — `PHOTO-CURRENT` there. No gate flip.
- PUSH180 sibling snapshot-or-absent ABSENT:
  `PUSH180-AUDIT.md` ABSENT at snapshot (script `scripts/test-push180.py` ABSENT at snapshot;
  `logs/phase-push180-*` count 0 at snapshot;
  `tmp/phase-push180` lexists=True at snapshot (in-flight lane); absent from HEAD
  tree at HEAD `8f8701d6…`) — start HEAD `8f8701d67909d456afa73c868cc72b939420fab1` (token `8f8701d6`) per spawn, expected `8f8701d6` verified as current HEAD actual;
  no mismatch stated beyond that. HEAD actual at freeze `8f8701d6`.
- PUSH179 sibling snapshot-or-absent PRESENT settled: `PUSH179-AUDIT.md` PRESENT
  at snapshot (3814 B, 50 lines; script `scripts/test-push179.py` PRESENT 9964 B at snapshot;
  `logs/phase-push179-*` count 2 at snapshot;
  `tmp/phase-push179` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `8f8701d6…`) — commit `8f8701d67909d456afa73c868cc72b939420fab1` there.
  No PUSH180 audit landing folded; a landing after the snapshot is a
  successor-lane recheck, not folded.
- RELEASE79 sibling PRESENT committed @HEAD carried: `RELEASE79-AUDIT.md` PRESENT
  committed @HEAD `8f8701d6…` (28373 B, 169 lines; blob `18806e29e7df6fb69b4f84b1fac4b4dfc2cdaf1f` at HEAD `8f8701d6…`; in `8f8701d6` bundle; script PRESENT 15388 B; logs count 5;
  tmp absent = lane cleaned).
- HANGSYNTH77 sibling snapshot-or-absent PRESENT settled:
  `acpi/HANGSYNTH77-AUDIT.md` PRESENT settled at snapshot (64952 B, 521 lines;
  absent-from-HEAD-tree true, script PRESENT 21838 B at snapshot;
  `logs/phase-hangsynth77-*` count 5 at snapshot;
  `tmp/phase-hangsynth77` absent at snapshot = lane cleaned) — `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` there.
- STATUS86 sibling snapshot-or-absent PRESENT settled:
  `STATUS86-AUDIT.md` PRESENT settled at snapshot (51082 B, 542 lines;
  absent-from-HEAD-tree true, script PRESENT 18376 B at snapshot;
  `logs/phase-status86-*` count 5 at snapshot;
  `tmp/phase-status86` absent at snapshot = lane cleaned) — baseline, `CHANGED: 2` there.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `8f8701d6…`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (same blob as STATUS86). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `8f8701d6…`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS86). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `8f8701d6…` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `8f8701d6…`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS86 HEAD `edfd92234d65c254de5f243a84cb297ac6d8d1f9`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `8f8701d6…`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS86 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS86. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS86 § rule carried). Remaining
blockers, all user/device-gated:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready in
   DEVSESS/STOCKSESS lanes, no photo landed. PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE80 device gates remain blocked form as found there; HANGSYNTH78 absent folds no photo; PHOTOREC13 settled folds no photo; PUSH180 absent folds no photo; RELEASE79 committed carries no photo.
   Photo/PIT-device blockers unchanged by RELEASE80-settled/
   HANGSYNTH78-absent/PHOTOREC13-settled/PUSH180-absent/
   RELEASE79-committed sibling landings (words/harness/bundle only).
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
   PITGATE forms via PITGATE13 restate the same 389 B rc2 STOP form
   (`measured-dump-governs`, `Flash STOP unchanged:` there) — no new PIT verdict is folded here beyond that restatement.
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
presence does not satisfy a real-dir link. STATUS86 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS87 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS86 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS86 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH77-AUDIT.md` PRESENT settled: `READINESS-CHAIN: PASS-L5`; RELEASE80 at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS86,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH77,
unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE80/RELEASE79, carried). Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS86 live `8248782848`, margin `+806862848`;
  STATUS86 inventory-end `8248668160`, margin `+806748160`;
  STATUS85 live `8257134592`, margin `+815214592`;
  STATUS85 inventory-end `8256942080`, margin `+815022080`;
  STATUS84 live `8267350016`, margin `+825430016`;
  STATUS84 inventory-end `8267194368`, margin `+825274368`;
  STATUS83 live `8273768448`, margin `+831848448`;
  STATUS83 inventory-end `8273702912`, margin `+831782912`;
  STATUS82 live `8284127232`, margin `+842207232`;
  STATUS82 inventory-end `8284114944`, margin `+842194944`;
  STATUS81 live `8290467840`, margin `+848547840`;
  STATUS81 inventory-end `8290295808`, margin `+848375808`;
  delta STATUS86-start vs STATUS85-start `-8351744`, STATUS87-start vs STATUS86-start `-5816320`, STATUS87-start vs STATUS86-end `-5701632`, STATUS86-end vs STATUS85-end `-8273920`, STATUS86-start vs STATUS85-end `-8159232`, STATUS85-end vs STATUS84-end `-10252288`, STATUS84-end vs STATUS83-end `-6508544`, STATUS84-start vs STATUS83-start `-6418432`, STATUS84-end vs STATUS83-start `-6574080`, STATUS84-start vs STATUS83-end `-6352896`, STATUS83-end vs STATUS82-end `-10412032`, STATUS83-start vs STATUS82-start `-10358784`, STATUS83-end vs STATUS82-start `-10424320`, STATUS83-start vs STATUS82-end `-10346496`, STATUS82-end vs STATUS81-end `-6180864`, STATUS82-start vs STATUS81-start `-6340608`, STATUS82-end vs STATUS81-start `-6352896`, STATUS81-start vs STATUS80-start `-13148160`, STATUS82 within-lane end-vs-start `-12288`, STATUS82-start vs STATUS81-end `-6168576`, STATUS81-end vs STATUS80-end `-12423168`, STATUS81 within-lane end-vs-start `-172032`, STATUS81-end vs STATUS80-start `-13320192`, STATUS81-start vs STATUS80-end `-12251136`, STATUS80-end vs STATUS79-end `-12849152`, STATUS80 within-lane end-vs-start `-897024`.
  (STATUS77 live `8331321344`, margin `+889401344` — older carried values via STATUS86 §Disk, not re-counted here.)
- Live at STATUS87 inventory start: `DF_FREE 8242966528`, margin
  `+801046528` vs gate `7441920000` at 2026-12-12T05:17:12.747636+02:00
  snapshot (inventory log). Trend vs STATUS86 start:
  `8242966528-8248782848=-5816320` free (delta token `-5816320`).
  Second snapshot at inventory end: `8242544640`, margin `+800624640`,
  delta vs start `-421888` (volatile within-lane, concurrent lanes),
  delta vs STATUS86 start `-6238208`, delta vs STATUS86 end `-6123520`,
  start delta vs STATUS86 end `-5701632`. STATUS86 within-lane carried:
  end vs start `-114688`, end vs STATUS85 start `-8466432`,
  start vs STATUS85 end `-8159232`. STATUS85 within-lane carried:
  end vs start `-192512`, end vs STATUS84 start `-10407936`,
  start vs STATUS84 end `-10059776`.
  STATUS35 dip/rebound
  band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS87
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS86→87 delta `-5816320` folds no growth claim;
  re-measure live before any build.
- RELEASE80-settled/HANGSYNTH78-absent/PHOTOREC13-settled/PUSH180-absent/RELEASE79-committed siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed in window (HEAD `8f8701d67909d456afa73c868cc72b939420fab1` push178 bundle),
  no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH77/HANGSYNTH76 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS87 snapshot
  2026-12-12T05:17:12.747636+02:00 remaining-hours note (measured at
  2026-12-12T05:17:12.747636+02:00 inventory trio line): LIVE remaining
  `15.16` h to the fd10 20:26 crossing (`15:09` remaining, 54564 s),
  `15.16` h to the pack10 20:26 crossing (`15:09` remaining, 54578 s),
  `16.66` h to the 21:56 crossing (`16:39` remaining, 59979 s)
  today 2026-12-12 (+02:00). STATUS86 carried remaining tokens:
  `15.19` / `15.20` / `16.70` / `15:11` / `16:41` / `54690` / `54704` / `60105`. STATUS85 carried remaining tokens:
  `15.23` / `15.23` / `16.73` / `15:13` / `15:13` / `16:43` / `54824` / `54838` / `60239`. STATUS84 carried remaining tokens:
  `15.27` / `15.27` / `16.77` / `15:15` / `15:16` / `16:46` / `54956` / `54970` / `60371`. No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE80 form at snapshot, RELEASE79 carried)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE80-AUDIT.md` PRESENT
settled at snapshot (28846 B, 174 lines, absent from HEAD tree;
gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0` — that lane's
snapshot counts, no gate flip).
`RELEASE79-AUDIT.md` PRESENT committed @HEAD folds none new.
`RELEASE78-AUDIT.md` PRESENT committed carried (blob `0662405a3a9871ba8054edba4245dfbe2425f02d` @HEAD parent chain) folds none new.
PHOTOREC13 `PHOTO-CURRENT` carried re-validation folds none new.
`OUTCOME-CURRENT` carried re-validation folds none new. STOCKSESS14 `SPEC-CURRENT` carried re-validation folds none new.
Neither HEAD (`8f8701d67909d456afa73c868cc72b939420fab1`, subject quoted C1, moved since STATUS86) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor GUIDE42/GUIDE43/GUIDE44/
GUIDE45/GUIDE46 folds (STOCK-READY L40 + PHONE-READY step-7 + BISECT Safety
+ OUTCOME §0/§2 committed @HEAD chain, blobs `bdc8512f…` / `1953befa…` /
`a53d8384…` / `74611f38…`, TEST-GUIDE blob unchanged) nor PUSH180 absent nor
HANGSYNTH78 absent nor PITGATE (via PITGATE13) nor STOCKREADY `RUNBOOK-CURRENT`
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status87.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `8f8701d6` + short=7 token `8f8701d`
  + full SHA `8f8701d67909d456afa73c868cc72b939420fab1` as found, parent
  token `edfd9223` + short token `edfd922` + full SHA
  `edfd92234d65c254de5f243a84cb297ac6d8d1f9`,
  grandparent token `a98e535f` + full SHA
  `a98e535f2469e7af21b3d5e37414e3c68392b586`,
  great-grandparent token `af53e403` + full SHA
  `af53e403713e7e749e434890088656a83caba748`,
  great-great-grandparent token `ee07a9ba` + full SHA
  `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`,
  great-great-great-grandparent token `32c1a8d8` + full SHA
  `32c1a8d8a76c0588da8f17704df887df88386cb4`,
  great-great-great-grandparent token `43107844` + full SHA
  `43107844183c2db253e5dc80dbba13461bbedc7f`,
  great-great-great-grandparent token `d658c63b` + full SHA
  `d658c63bb6397e1021b272e12fea61d62c19354b`,
  great-great-great-grandparent token `d4e3dd06` + full SHA
  `d4e3dd061f59b11c9003feb315d0917d55b0ca76`,
  great-great-great-grandparent token `d6082534` + full SHA
  `d6082534691f6b80a3ef6f6f07087d28ff6b56cb`,
  great-great-great-grandparent token `093a3aec` + full SHA
  `093a3aec29c966d0f660da13fcca2df228e27078`,
  great-great-great-grandparent token `be06d14c` + full SHA
  `be06d14c86055b5476bb9d2747a003d036633f9b`,
  great-great-great-great-grandparent token `833de04f` + full SHA
  `833de04f4028ba68b1c5e0a9177dd7489f63cb5b`,
  RELEASE80-PRESENT token,
  HANGSYNTH78-ABSENT token (printed only),
  PHOTOREC13-PRESENT token,
  PUSH180-ABSENT token (printed only),
  RELEASE79-PRESENT-committed token + `PASS-L5` subform + `DELTA-ROWS: 1`,
  HANGSYNTH77-PRESENT-settled token,
  PUSH179-PRESENT-settled token,
  STATUS86-PRESENT token,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote-equality token
  (`ls-remote origin HEAD = 8f8701d67909d456afa73c868cc72b939420fab1` == HEAD `8f8701d6`, `0 0`),
  disk tokens `8242966528` / `801046528` / `-5816320` / `8242544640` /
  `800624640` / `-421888` / `-6238208` / `-6123520` / `-5701632` /
  `8248782848` / `806862848` / `-8351744` / `8248668160` /
  `806748160` / `-114688` / `-8466432` / `-8273920` / `-8159232` /
  `8257134592` / `815214592` / `-10215424` / `8256942080` /
  `815022080` / `-10252288` / `8267350016` / `825430016` / `-6418432` / `8267194368` /
  `825274368` / `-6508544` / `-6574080` / `-6352896` / `8273768448` / `831848448` / `-10358784` / `8273702912` / `831782912` / `-65536` / `-10424320` / `-10412032` / `-10346496` /
  `8284127232` / `842207232` / `-6340608` / `8284114944` / `842194944` / `-12288` / `-6180864` / `-6168576` /
  `8290467840` / `848547840` / `-13148160` / `8290295808` / `848375808` / `-172032` / `-13320192` / `-12423168` / `-12251136` / `8303616000` / `861696000` / `-897024` / `8316026880` / `874106880` / `8315568128` / `873648128` / `8320053248` / `878133248` / `8319918080` / `877998080` /
  `7441920000` / `8111595520` / `8804466688` / `8331321344` / `889401344`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `15.16` / `16.66` / `15:09` / `16:39` / `54564` /
  `54578` / `59979` / `15.19` / `15.20` / `16.70` / `15:11` / `16:41` / `54690` /
  `54704` / `60105` / `15.23` / `16.73` / `15:13` / `16:43` / `54824` /
  `54838` / `60239` / `15.27` / `16.77` / `15:15` / `15:16` / `16:46` / `54956` /
  `54970` / `60371` / `15.31` / `15.32` / `16.82` / `15:18` / `15:19` / `16:49` / `55128` /
  `55142` / `60543`,
  snapshot time `2026-12-12T05:17:12.747636+02:00`) , named-source tokens per
  source file (STATUS86, RELEASE80, RELEASE79, PHOTOREC13, acpi/HANGSYNTH77,
  acpi/HANGSYNTH76, acpi/HANGSYNTH75, PHOTOREC12, PITGATE13, PUSH179, PUSH178, PITGATE12, STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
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
  HANGSYNTH78/PUSH180; sibling audit presence snapshot-only, not asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status87/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status87/` removed at lane end, verified absent.
  Logs: `logs/phase-status87-*.log`.
  Deliverables only: `STATUS87-AUDIT.md`, `scripts/test-status87.py`,
  `logs/phase-status87-*.log`.
