# STATUS182-AUDIT — status delta since STATUS181 (report only)

Lane STATUS182. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status182/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status182-*.log`. Harness: `scripts/test-status182.py`.

Inventory snapshot `logs/phase-status182-inventory.log`, snapshot
2026-12-12T10:04:59.809156+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T10:05:00.907556+02:00. Endprobe
`logs/phase-status182-endprobe.log` at
2026-12-12T10:05:05.668192+02:00 (§Disk). STATUS181 snapshot carried was
2026-12-12T09:57:03.635091+02:00 (end 2026-12-12T09:57:04.449579+02:00,
endprobe 2026-12-12T09:58:12.904235+02:00),
live disk `7367811072` there. Concurrent siblings at freeze:

- HEAD is commit `8b5323cad066a27b19a7bdfde76b8de566e48cd6` (full
  `8b5323cad066a27b19a7bdfde76b8de566e48cd6`, HEADshort-as-found token `8b5323ca`,
  short token `8b5323c` — token form as found `8b5323ca`, plus
  STATUS181 HEAD token `a46b3071` (token form as found `a46b3071`, plus
  brief-expected PUSH279 start `8b5323cad066a27b19a7bdfde76b8de566e48cd6` (token `8b5323ca`, short token `8b5323c` — token form as found `8b5323ca`) for PUSH279 —
  HEAD actual full as found governs));
  parent `812d238c0b2a8b1291003bcd96236df9684fac51` (token `812d238c`, short
  token `812d238` — token form as found `812d238c`). Two commits landed
  since STATUS181 freeze: HEAD changed
  `a46b3071d168a57264537c157d3ee805ef354f69` → `812d238c0b2a8b1291003bcd96236df9684fac51` → `8b5323cad066a27b19a7bdfde76b8de566e48cd6`
  (PUSH276 record landed `812d238c0b2a8b1291003bcd96236df9684fac51`; PUSH277 record landed `8b5323cad066a27b19a7bdfde76b8de566e48cd6` as its push277-record commit; HEAD subject
  `work: push277 record, status181, release178, health204, assets191, tmpimage179`,
  10 files changed, 1669 insertions(+); parent subject
  `work: push276 record, status181, release177, health203, assets190, tmpimage178`,
  10 files changed, 1804 insertions(+)).
- `STATUS181-AUDIT.md` PRESENT settled at snapshot (61197 B, 498 lines; script
  `scripts/test-status181.py` PRESENT 19625 B at snapshot, logs count 6,
  `tmp/phase-status181` ABSENT = lane cleaned; absent from HEAD tree at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7367811072` start / `7367790592` end there.
- `RELEASE206-AUDIT.md` ABSENT at snapshot (audit ABSENT, script `scripts/test-release206.py` ABSENT at snapshot, logs count 1,
  `tmp/phase-release206` PRESENT at snapshot = lane in-flight not yet cleaned; absent from HEAD tree) —
  snapshot-or-absent ABSENT at snapshot; folds no gate flip.
- `RELEASE205-AUDIT.md` PRESENT at snapshot (30578 B, 153 lines; script `scripts/test-release205.py` PRESENT 14760 B at snapshot, logs count 6,
  `tmp/phase-release205` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT at snapshot (PIT 389B rc2 there `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot); folds no gate flip.
- `acpi/HANGSYNTH166-AUDIT.md` PRESENT settled at snapshot (64229 B, 234 lines; script `scripts/test-hangsynth166.py` PRESENT 15921 B at snapshot, logs count 5,
  `tmp/phase-hangsynth166` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot (`READINESS-CHAIN: PASS-L5` there); folds no gate flip.
- `PHONEREADY42-AUDIT.md` ABSENT at snapshot (audit ABSENT, script `scripts/test-phoneready42.py` ABSENT at snapshot, logs count 2,
  `tmp/phase-phoneready42` PRESENT at snapshot = lane in-flight not yet cleaned; absent from HEAD tree) —
  snapshot-or-absent ABSENT at snapshot; folds no gate flip.
- `PUSH279-AUDIT.md` ABSENT at snapshot (audit ABSENT, script `scripts/test-push279.py` ABSENT at snapshot, logs count 0,
  `tmp/phase-push279` PRESENT at snapshot = lane in-flight not yet cleaned; absent from HEAD tree) —
  snapshot-or-absent ABSENT at snapshot (HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6` start expected == HEAD actual at snapshot governs via rev-parse; PUSH279 may land a successor commit, not folded);
  folds no gate flip.
- `PUSH277-AUDIT.md` PRESENT in HEAD tree, its commit is HEAD (`8b5323cad066a27b19a7bdfde76b8de566e48cd6`); `PUSH276-AUDIT.md` PRESENT in HEAD tree, its commit is parent of HEAD (see §Git).
Completions after the snapshot are successor-lane rechecks, not folded.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS181 claim → current evidence token → verdict)

| # | STATUS181 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `a46b307`, full `a46b3071d168a57264537c157d3ee805ef354f69` (HEADshort-as-found token `a46b3071`, short token `a46b307` — token form as found `a46b3071`); parent `b87a07d649c86db12d5c660d68a6fdccafe02101` (token `b87a07d6`, short token `b87a07d` — token form as found `b87a07d6`) (`STATUS181-AUDIT.md` C1) | HEAD short `8b5323c`, full `8b5323cad066a27b19a7bdfde76b8de566e48cd6` (HEADshort-as-found token `8b5323ca`, short token `8b5323c` — token form as found `8b5323ca`, plus STATUS181 HEAD token `a46b3071`, token form as found `a46b3071`, plus brief-expected PUSH279 start `8b5323cad066a27b19a7bdfde76b8de566e48cd6` token `8b5323ca` — token form as found `8b5323ca`); parent `812d238c0b2a8b1291003bcd96236df9684fac51` (token `812d238c`, short token `812d238` — token form as found `812d238c`), grandparent `a46b3071d168a57264537c157d3ee805ef354f69` (token `a46b3071`, short token `a46b307` — token form as found `a46b3071`), ancestor `a46b3071d168a57264537c157d3ee805ef354f69` (token `a46b3071`, short token `a46b307` — token form as found `a46b3071`), ancestor `b87a07d649c86db12d5c660d68a6fdccafe02101` (token `b87a07d6`, short token `b87a07d` — token form as found `b87a07d6`), ancestor `303e82028936ecff8c1f0aa0588822cfece1d4ce` (token `303e8202`, short token `303e820` — token form as found `303e8202`), ancestor `6fcbe888d16a76a77953317f0918697dbc47a608` (token `6fcbe888`, short token `6fcbe88` — token form as found `6fcbe888`), ancestor `665422da681519d4ce2d3dd39496efdf21e08213` (token `665422da`, short token `665422d` — token form as found `665422da`), ancestor `046a34b9228f93cce79e75a876f78657bfd7aa2c` (token `046a34b9`, short token `046a34b` — token form as found `046a34b9`), ancestor `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` (token `cc7d3b72`, short token `cc7d3b7` — token form as found `cc7d3b72`), ancestor `45a46e7e0153881456d57857bda42b5ddef50dfe` (token `45a46e7e`, short token `45a46e7` — token form as found `45a46e7e`), ancestor `264f7b626ea32d810e3d61b95503499060a5b7e9` (token `264f7b62`, short token `264f7b6` — token form as found `264f7b62`), ancestor `5f90a4accbfacb0f80ce26c36d89a0763f912228` (token `5f90a4ac`, short token `5f90a4a` — token form as found `5f90a4ac`), ancestor `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea` (token `8aa079a3`, short token `8aa079a` — token form as found `8aa079a3`), ancestor `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` (token `feb60d10`, short token `feb60d1` — token form as found `feb60d10`), ancestor `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` (token `f84f38cf`, short token `f84f38c` — token form as found `f84f38cf`), ancestor `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (token `9e99e450`, short token `9e99e45` — token form as found `9e99e450`), ancestor `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` (token `c2f0b33f`, short token `c2f0b33` — token form as found `c2f0b33f`), ancestor `0a1a50d0490fe816f3232a587f84af70e4927d56` (token `0a1a50d0`, short token `0a1a50d` — token form as found `0a1a50d0`), ancestor `fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466` (token `fc7953ca`, short token `fc7953c` — token form as found `fc7953ca`), ancestor `45cb09838371c3630578f654411dc52fe5c5a62e` (token `45cb0983`, short token `45cb098` — token form as found `45cb0983`), ancestor `15b63f7062dd51c688103bc94a31935d64574298` (token `15b63f70`, short token `15b63f7` — token form as found `15b63f70`), ancestor `284f6d29fdc953532a21600ef5806147f109bac4` (token `284f6d29`, short token `284f6d2` — token form as found `284f6d29`), ancestor `602e99cc7348bc19f929ecffda51e51e50c3ee0b` (token `602e99cc`, short token `602e99c` — token form as found `602e99cc`). Two commits landed since STATUS181 freeze (HEAD `a46b3071d168a57264537c157d3ee805ef354f69` → `812d238c0b2a8b1291003bcd96236df9684fac51` → `8b5323cad066a27b19a7bdfde76b8de566e48cd6`; PUSH276 record landed `812d238c0b2a8b1291003bcd96236df9684fac51`, PUSH277 record landed `8b5323cad066a27b19a7bdfde76b8de566e48cd6`). HEAD subject (quoted): `work: push277 record, status181, release178, health204, assets191, tmpimage179`, 10 files changed, 1669 insertions(+). Parent subject: `work: push276 record, status181, release177, health203, assets190, tmpimage178`, 10 files changed, 1804 insertions(+). Grandparent subject: `work: push275 record, status180, release176, health202, assets189, tmpimage177`, 12 files changed, 2463 insertions(+). `STATUS181-AUDIT.md` PRESENT settled at snapshot, absent from HEAD tree; `RELEASE206-AUDIT.md` ABSENT at snapshot; `RELEASE205-AUDIT.md` PRESENT at snapshot, script PRESENT at snapshot, PIT 389B rc2; `acpi/HANGSYNTH166-AUDIT.md` PRESENT settled at snapshot; `PHONEREADY42-AUDIT.md` ABSENT at snapshot; `PUSH279-AUDIT.md` ABSENT at snapshot; `PUSH277-AUDIT.md` PRESENT in HEAD tree (PUSH277 landed HEAD token `8b5323ca` — token form as found `8b5323ca`, full as found governs, via PUSH277 commit). Living-doc blobs UNCHANGED at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS181-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (endprobe log); `v0.2.0-alpha-absent` (STATUS181 carried) | UNCHANGED |
| C3 | Remote equality at STATUS181 snapshot: `git ls-remote origin HEAD = a46b3071d168a57264537c157d3ee805ef354f69` == local HEAD `a46b3071d168a57264537c157d3ee805ef354f69`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS181-AUDIT.md` C3) | Equality still holds at STATUS182 snapshot: `ls-remote origin HEAD = 8b5323cad066a27b19a7bdfde76b8de566e48cd6` == local HEAD full SHA `8b5323cad066a27b19a7bdfde76b8de566e48cd6` at snapshot 2026-12-12T10:04:59.809156+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0` (local == remote at snapshot; HEAD value itself moved token `8b5323ca`, C1; remote value moved with HEAD, verdict UNCHANGED per STATUS181 precedent). Any later push (PUSH279 successor commit may land) is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS181-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE206 ABSENT at snapshot folds no photo; RELEASE205 PRESENT at snapshot folds no photo (PIT 389B rc2 there); HANGSYNTH166 PRESENT settled at snapshot folds no photo; PHONEREADY42 ABSENT at snapshot folds no photo; PUSH279 ABSENT at snapshot folds no photo; PUSH277 PRESENT in HEAD tree folds no photo; PHOTOREC38 PRESENT settled folds no photo (`PHOTO-CURRENT` there); PHONEREADY41 PRESENT settled folds no photo (`PHOTO-CURRENT` there as found via HANGSYNTH166); device gates remain blocked form as found there | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS181-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS181; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS181-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `7367811072` margin `-74108928` vs gate `7441920000`, start `7367811072` end `7367790592`, within-lane `-20480`; **DISK-GATE FAIL** there (`STATUS181-AUDIT.md` C7) | STATUS182 live `7349268480` margin `-92651520` at 2026-12-12T10:04:59.809156+02:00 snapshot (inventory log; §Disk). **DISK-GATE FAIL: live free `7349268480` BELOW gate `7441920000` by `92651520`** — gate watch remains gate-FAIL, not margin-shrink. STATUS181 `7367811072` / `-74108928` start and `7367790592` / `-74129408` end carried; delta `-18542592` vs STATUS181 start and `-18522112` vs STATUS181 end (start-vs-end form). End `7349649408` margin `-92270592`, within-lane `380928`. Endprobe `7345131520` margin `-96788480` at 2026-12-12T10:05:05.668192+02:00 (endprobe log; §Disk), delta vs start `-4136960`, still below gate. Volatile dip/rebound band (see §Disk); no growth claim folded; **watch gate `7441920000` prominently — FAIL at STATUS182 snapshot/start, end and endprobe, PASS required before any build**. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS181-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6` identical to STATUS181 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS181 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE206 ABSENT at snapshot folds no flash GO; RELEASE205 PRESENT at snapshot folds no flash GO (PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there); HANGSYNTH166 PRESENT settled at snapshot folds no flash GO (`READINESS-CHAIN: PASS-L5` there); PHONEREADY42 ABSENT at snapshot folds no flash GO; PUSH279 ABSENT at snapshot folds no flash GO; PUSH277 PRESENT in HEAD tree folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS181-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6` (no new bundle for PHONE-READY, §Git); PHONEREADY42 ABSENT at snapshot supplies no U-gap reopening; RELEASE205 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH166 PRESENT settled at snapshot supplies no U-gap reopening; PUSH279 ABSENT at snapshot supplies no U-gap reopening; PHOTOREC38 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS181-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE206 ABSENT at snapshot supplies none; RELEASE205 PRESENT at snapshot supplies none; HANGSYNTH166 PRESENT settled at snapshot supplies none; PHONEREADY42 ABSENT at snapshot supplies none; PUSH279 ABSENT at snapshot supplies none; PUSH277 PRESENT in HEAD tree supplies none; PHOTOREC38 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE202-AUDIT.md` sibling snapshot-or-absent in STATUS181 was PRESENT at snapshot in STATUS181 (§Git form carried) (`STATUS181-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE205-AUDIT.md` PRESENT at snapshot (30578 B, 153 lines, script `scripts/test-release205.py` PRESENT 14760 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE206-AUDIT.md` ABSENT at snapshot folds none. `RELEASE204-AUDIT.md` PRESENT settled carried (30692 B, script PRESENT 15078 B at snapshot, logs count 5). `PUSH279-AUDIT.md` ABSENT at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS181-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS181 carried + live readlink this lane). No fetch verdict since STATUS181 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS181-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH166-AUDIT.md` PRESENT settled at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE205 PRESENT at snapshot. PUSH279 ABSENT at snapshot folds no chain flip; PUSH277 PRESENT in HEAD tree folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS181 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS181) stands; RELEASE205 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH166 PRESENT settled
at snapshot the same `PASS-L5` fact, HANGSYNTH165 PRESENT settled
carried the same `PASS-L5` fact. RELEASE206 ABSENT at snapshot,
RELEASE205 PRESENT at snapshot, HANGSYNTH166 PRESENT settled at snapshot, PHONEREADY42 ABSENT at snapshot, PUSH279 ABSENT at snapshot and
PUSH277 PRESENT in HEAD tree fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS181 snapshot (2026-12-12T09:57:03.635091+02:00, HEAD `a46b3071d168a57264537c157d3ee805ef354f69`):
`STATUS181-AUDIT.md` PRESENT settled at snapshot (61197 B, 498 lines; script PRESENT 19625 B, logs count 6, tmp ABSENT;
absent from HEAD tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `7367811072` start / `7367790592` end there);
`RELEASE206-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT, logs count 1, tmp PRESENT;
absent from HEAD tree; folds no gate flip);
`RELEASE205-AUDIT.md` PRESENT at snapshot (30578 B, 153 lines; script PRESENT 14760 B, logs count 6, tmp ABSENT;
absent from HEAD tree; PIT 389B rc2 there `PASS: 0 BLOCKED: 7` there; folds no gate flip);
`acpi/HANGSYNTH166-AUDIT.md` PRESENT settled at snapshot (64229 B, 234 lines; script PRESENT 15921 B, logs count 5, tmp ABSENT;
absent from HEAD tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`PHONEREADY42-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT, logs count 2, tmp PRESENT;
absent from HEAD tree; folds no gate flip);
`PUSH279-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT, logs count 0, tmp PRESENT;
absent from HEAD tree; folds no gate flip).
HEAD moved since STATUS181 snapshot (`a46b3071d168a57264537c157d3ee805ef354f69` → `812d238c0b2a8b1291003bcd96236df9684fac51` → `8b5323cad066a27b19a7bdfde76b8de566e48cd6`, PUSH276 record landed `812d238c0b2a8b1291003bcd96236df9684fac51`, PUSH277 record landed `8b5323cad066a27b19a7bdfde76b8de566e48cd6`, C1 CHANGED),
remote value moved with HEAD (remote `8b5323cad066a27b19a7bdfde76b8de566e48cd6` == local `8b5323cad066a27b19a7bdfde76b8de566e48cd6`, `0 0` at new HEAD, C3 verdict UNCHANGED),
and the disk value moved among STATUS181 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE206-absent folds none; RELEASE205-at-snapshot folds none; HANGSYNTH166-at-snapshot folds none; PHONEREADY42-absent folds none;
PUSH279-absent folds none; PUSH277-in-HEAD folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `8b5323cad066a27b19a7bdfde76b8de566e48cd6` (token `8b5323ca`, short token `8b5323c`, subject `work: push277 record, status181, release178, health204, assets191, tmpimage179`); `812d238c0b2a8b1291003bcd96236df9684fac51` (token `812d238c`, short token `812d238`, subject `work: push276 record, status181, release177, health203, assets190, tmpimage178`); `a46b3071d168a57264537c157d3ee805ef354f69` (token `a46b3071`, short token `a46b307`, subject `work: push275 record, status180, release176, health202, assets189, tmpimage177`); `b87a07d649c86db12d5c660d68a6fdccafe02101` (token `b87a07d6`, short token `b87a07d`, subject `work: push274 record, status179, release175, health201, assets188, tmpimage176`); `303e82028936ecff8c1f0aa0588822cfece1d4ce` (token `303e8202`, short token `303e820`, subject `work: push273 record, status178, release174, health200, assets187, tmpimage175`); `6fcbe888d16a76a77953317f0918697dbc47a608` (token `6fcbe888`, short token `6fcbe88`, subject `work: push272 record, status177, release173, health199, assets186, tmpimage174`); `665422da681519d4ce2d3dd39496efdf21e08213` (token `665422da`, short token `665422d`, subject `work: push271 record, status176, release172, health198, assets185, tmpimage173`); `046a34b9228f93cce79e75a876f78657bfd7aa2c` (token `046a34b9`, short token `046a34b`, subject `work: push270 record, status175, release171, health197, assets184, tmpimage172`); `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` (token `cc7d3b72`, short token `cc7d3b7`, subject `work: push269 record, status174, release170, health196, assets183, tmpimage171`); `45a46e7e0153881456d57857bda42b5ddef50dfe` (token `45a46e7e`, short token `45a46e7`, subject `work: push268 record, status174, release169, health195, assets182, tmpimage170`); `264f7b626ea32d810e3d61b95503499060a5b7e9` (token `264f7b62`, short token `264f7b6`, subject `work: push267 record, status173, release168, health194, assets181, tmpimage169`); `5f90a4accbfacb0f80ce26c36d89a0763f912228` (token `5f90a4ac`, short token `5f90a4a`, subject `work: push266 record, status173, release167, health193, assets180, tmpimage168`); `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea` (token `8aa079a3`, short token `8aa079a`, subject `work: push265 record, status172, release166, health192, assets179, tmpimage167`); `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` (token `feb60d10`, short token `feb60d1`, subject `work: push264 record, status171, release165, health191, assets178, tmpimage166`); `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` (token `f84f38cf`, short token `f84f38c`, subject `work: push263 record, status170, release164, health190, assets177, tmpimage165`); `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (token `9e99e450`, short token `9e99e45`, subject `work: push262 record, status169, release163, health189, assets176, tmpimage164`); `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` (token `c2f0b33f`, short token `c2f0b33`, subject `work: push261 record, status168, release162, health188, assets175, tmpimage163`); `0a1a50d0490fe816f3232a587f84af70e4927d56` (token `0a1a50d0`, short token `0a1a50d`, subject `work: push260 record, status167, release161, health187, assets174, tmpimage162`); `fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466` (token `fc7953ca`, short token `fc7953c`, subject `work: push259 record, status166, release160, health186, assets173, tmpimage161`); `45cb09838371c3630578f654411dc52fe5c5a62e` (token `45cb0983`, short token `45cb098`, subject `work: push258 record, status165, release159, health185, assets172, tmpimage160`); `15b63f7062dd51c688103bc94a31935d64574298` (token `15b63f70`, short token `15b63f7`, subject `work: push257 record, status164, release158, health184, assets171, tmpimage159`); `284f6d29fdc953532a21600ef5806147f109bac4` (token `284f6d29`, short token `284f6d2`, subject `work: push256 record, status163, release157, health183, assets170, tmpimage158`); `602e99cc7348bc19f929ecffda51e51e50c3ee0b` (token `602e99cc`, short token `602e99c`, subject `work: push255 record, status162, release156, health182, assets169, tmpimage157`).
  HEAD subject (quoted verbatim from `git log`):
  `work: push277 record, status181, release178, health204, assets191, tmpimage179`.
  Bundle = ASSETS191/HEALTH204/PUSH277/RELEASE178/TMPIMAGE179 audits + scripts (10 files changed, 1669 insertions(+))
  (inventory `show --stat`). Parent bundle = ASSETS190/HEALTH203/PUSH276/RELEASE177/TMPIMAGE178 audits + scripts (10 files changed, 1804 insertions(+)) (endprobe log).
  `RELEASE206-AUDIT.md` /
  `acpi/HANGSYNTH166-AUDIT.md` /
  `PHONEREADY42-AUDIT.md` /
  `PUSH279-AUDIT.md` /
  `PUSH277-AUDIT.md` /
  `PUSH276-AUDIT.md` /
  `STATUS181-AUDIT.md` /
  `STATUS182-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the HEAD bundle except PUSH277/PUSH276 which ARE in HEAD tree via bundle files.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS181 headline HEAD was `a46b3071d168a57264537c157d3ee805ef354f69`
  — HEAD moved since (C1 CHANGED). PUSH277 audit PRESENT in HEAD tree, its commit is HEAD — PUSH277 landed HEAD token `8b5323ca` for `8b5323cad066a27b19a7bdfde76b8de566e48cd6`, token form as found `8b5323ca`, brief-expected full `8b5323cad066a27b19a7bdfde76b8de566e48cd6` matches actual; HEAD at snapshot `8b5323cad066a27b19a7bdfde76b8de566e48cd6` token `8b5323ca`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `ls-remote origin HEAD = 8b5323cad066a27b19a7bdfde76b8de566e48cd6`
  == local HEAD full SHA `8b5323cad066a27b19a7bdfde76b8de566e48cd6` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED equality verdict at actual HEAD token `8b5323ca`;
  remote value moved with HEAD).
- STATUS181 sibling snapshot-or-absent PRESENT settled:
  `STATUS181-AUDIT.md` PRESENT at snapshot (61197 B, 498 lines; script `scripts/test-status181.py` PRESENT 19625 B at snapshot;
  `logs/phase-status181-*` count 6 at snapshot;
  `tmp/phase-status181` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7367811072` start / `7367790592` end there. Folds no gate flip.
- STATUS180 sibling snapshot-or-absent PRESENT settled carried:
  `STATUS180-AUDIT.md` PRESENT at snapshot (55560 B, 512 lines; script `scripts/test-status180.py` PRESENT 18861 B at snapshot;
  `logs/phase-status180-*` count 6 at snapshot;
  `tmp/phase-status180` ABSENT at snapshot; PRESENT in HEAD tree at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`, blob `993cb5a9010c29906f622db23753f98838aa4858`, script blob `cce37aec82d8c59b9d0b0596f5d2cc782fd7f48e`) — `CLAIMS: 13`, `CHANGED: 2` there as found. Folds no gate flip.
- RELEASE206 sibling snapshot-or-absent ABSENT at snapshot:
  `RELEASE206-AUDIT.md` ABSENT at snapshot (audit ABSENT; script `scripts/test-release206.py` ABSENT at snapshot;
  `logs/phase-release206-*` count 1 at snapshot;
  `tmp/phase-release206` PRESENT at snapshot; absent from HEAD
  tree at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`) — snapshot-or-absent ABSENT there as found at snapshot. Folds no gate flip.
- RELEASE205 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE205-AUDIT.md` PRESENT at snapshot (30578 B, 153 lines; script `scripts/test-release205.py` PRESENT 14760 B at snapshot;
  `logs/phase-release205-*` count 6 at snapshot;
  `tmp/phase-release205` ABSENT at snapshot; absent from HEAD
  tree at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- RELEASE204 sibling snapshot-or-absent PRESENT settled carried:
  `RELEASE204-AUDIT.md` PRESENT at snapshot (30692 B, 153 lines; script `scripts/test-release204.py` PRESENT 15078 B at snapshot;
  `logs/phase-release204-*` count 5 at snapshot;
  `tmp/phase-release204` ABSENT at snapshot; absent from HEAD
  tree at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`) — `PASS: 0 BLOCKED: 7` there as found. Folds no gate flip.
- HANGSYNTH166 sibling snapshot-or-absent PRESENT settled at snapshot:
  `acpi/HANGSYNTH166-AUDIT.md` PRESENT at snapshot (64229 B, 234 lines; script `scripts/test-hangsynth166.py` PRESENT 15921 B at snapshot;
  `logs/phase-hangsynth166-*` count 5 at snapshot;
  `tmp/phase-hangsynth166` ABSENT at snapshot; absent from HEAD
  tree at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- HANGSYNTH165 sibling snapshot-or-absent PRESENT settled carried:
  `acpi/HANGSYNTH165-AUDIT.md` PRESENT at snapshot (55175 B, 217 lines; script `scripts/test-hangsynth165.py` PRESENT 14325 B at snapshot;
  `logs/phase-hangsynth165-*` count 5 at snapshot;
  `tmp/phase-hangsynth165` ABSENT at snapshot; absent from HEAD
  tree at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- PHONEREADY42 sibling snapshot-or-absent ABSENT at snapshot:
  `PHONEREADY42-AUDIT.md` ABSENT at snapshot (audit ABSENT; script `scripts/test-phoneready42.py` ABSENT at snapshot;
  `logs/phase-phoneready42-*` count 2 at snapshot;
  `tmp/phase-phoneready42` PRESENT at snapshot; absent from HEAD
  tree at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`) — snapshot-or-absent ABSENT there as found. Folds no gate flip.
- PHONEREADY41 sibling snapshot-or-absent PRESENT settled carried:
  `PHONEREADY41-AUDIT.md` PRESENT at snapshot (11980 B, 145 lines; script `scripts/test-phoneready41.py` PRESENT 11027 B at snapshot;
  `logs/phase-phoneready41-*` count 7 at snapshot;
  `tmp/phase-phoneready41` ABSENT at snapshot; absent from HEAD
  tree at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`) — `RUNBOOK-CURRENT`, `PHOTO-CURRENT`, `SPEC-CURRENT` there as found. Folds no gate flip.
- PITGATE39 sibling snapshot-or-absent PRESENT settled carried:
  `PITGATE39-AUDIT.md` PRESENT at snapshot (9517 B, 189 lines; script `scripts/test-pitgate39.py` PRESENT 8113 B at snapshot;
  `logs/phase-pitgate39-*` count 6 at snapshot;
  `tmp/phase-pitgate39` ABSENT at snapshot; absent from HEAD
  tree at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`) — `Flash STOP unchanged:` there as found, dump 389B rc2 there. Folds no gate flip.
- PUSH279 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH279-AUDIT.md` ABSENT at snapshot (audit ABSENT; script `scripts/test-push279.py` ABSENT at snapshot;
  `logs/phase-push279-*` count 0 at snapshot;
  `tmp/phase-push279` PRESENT at snapshot; absent from HEAD
  tree at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`) — HEAD actual governs via rev-parse, brief-expected start `8b5323cad066a27b19a7bdfde76b8de566e48cd6` matches HEAD token `8b5323ca`, PUSH279 may land successor commit. Folds no gate flip.
- PUSH278 sibling snapshot-or-absent PRESENT at snapshot:
  `PUSH278-AUDIT.md` PRESENT at snapshot (4223 B, 48 lines; script `scripts/test-push278.py` PRESENT 10394 B at snapshot;
  `logs/phase-push278-*` count 8 at snapshot;
  `tmp/phase-push278` ABSENT at snapshot; absent from HEAD
  tree at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`) — HEAD expected `812d238c0b2a8b1291003bcd96236df9684fac51` there. Folds no gate flip.
- PUSH277 sibling snapshot-or-absent PRESENT in HEAD tree, its commit is HEAD:
  `PUSH277-AUDIT.md` PRESENT at snapshot (4125 B, 48 lines; script `scripts/test-push277.py` PRESENT 10338 B at snapshot;
  `logs/phase-push277-*` count 7 at snapshot;
  `tmp/phase-push277` ABSENT at snapshot; PRESENT in HEAD
  tree at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`, blob `bcabee4bff49f5df33020ac62a57360a562ab720`, script blob `a04e13034449fd2772d77c83e816399a6a58c559`) — PUSH277 landed HEAD token `8b5323ca` (its commit is `8b5323cad066a27b19a7bdfde76b8de566e48cd6`, subject quoted C1). Supplies no gate flip.
- PUSH276 sibling snapshot-or-absent PRESENT in HEAD tree, its commit is parent of HEAD:
  `PUSH276-AUDIT.md` PRESENT at snapshot (4079 B, 50 lines; script `scripts/test-push276.py` PRESENT 10149 B at snapshot;
  `logs/phase-push276-*` count 7 at snapshot;
  `tmp/phase-push276` ABSENT at snapshot; PRESENT in HEAD
  tree at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`, blob `77d7882bb6db944531b6de0c6a0699e696950aeb`, script blob `db5bd724d0b6b94d23ccb335bec97355e842c91d`) — PUSH276 landed parent token `812d238c` (its commit is `812d238c0b2a8b1291003bcd96236df9684fac51`, subject quoted C1). Supplies no gate flip.
- PUSH275 sibling snapshot-or-absent PRESENT in HEAD tree carried:
  `PUSH275-AUDIT.md` PRESENT at snapshot (4433 B, 50 lines; script `scripts/test-push275.py` PRESENT 10546 B at snapshot;
  `logs/phase-push275-*` count 7 at snapshot;
  `tmp/phase-push275` ABSENT at snapshot; PRESENT in HEAD
  tree at HEAD `a46b3071d168a57264537c157d3ee805ef354f69`, blob `1df40fe8bc714aa72f847ba213bcb7c542b14b85`, script blob `8b46c33b4aa181b759451a65e3b82be185330de0`) — PUSH275 landed grandparent token `a46b3071` (its commit is `a46b3071d168a57264537c157d3ee805ef354f69`, subject quoted C1). Supplies no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS181). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS181). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS181 HEAD `a46b3071d168a57264537c157d3ee805ef354f69`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS181 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS181. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS181 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate watch FAIL):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS40/DEVSESS39 lanes, no photo landed. `PHOTO-CURRENT` form
   (token form as found `8b5323ca` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE206 ABSENT at snapshot folds no photo; RELEASE205 PRESENT at snapshot folds no photo; HANGSYNTH166 PRESENT settled at snapshot folds no photo; PHONEREADY42 ABSENT at snapshot folds no photo; PUSH279 ABSENT at snapshot folds no photo; PUSH277 PRESENT in HEAD tree folds no photo; PHOTOREC38 PRESENT settled folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE206-absent/RELEASE205-at-snapshot/HANGSYNTH166-at-snapshot/PHONEREADY42-absent/PUSH279-absent/PUSH277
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
   BOOT block count UNKNOWN on device, margin uncomputable;
   every 1564672 B candidate (r09rev, boot12-fd12) is oversize vs the
   1533952 B boot10 token by +30720 B, fit NOT claimed.
   Web BOOT `67108864` size-GO ≠ flash GO, STOP pending dump
   (token `size-GO ≠ flash GO`).
   At HEAD, `TEST-GUIDE.md:528` still reads `APPLICABLE-4096` and
   `BOOT_bytes=67108864` is PRESENT at HEAD (blob `0c4f678d…`, §Git/C8)
   — a committed guide fold, still not a device dump. No PIT/BOOT token
   invented this lane. RELEASE205 PIT 389B rc2 there folds no dump; HANGSYNTH166 PRESENT settled at snapshot folds no dump.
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
   RELEASE206 ABSENT at snapshot folds no supply change; RELEASE205 PRESENT at snapshot folds no supply change; HANGSYNTH166 PRESENT settled at snapshot supplies no supply change; PHONEREADY42 ABSENT at snapshot supplies no supply change; PUSH279 ABSENT at snapshot folds no supply change; PUSH277 PRESENT in HEAD tree folds no supply change.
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
   Slot-order proven ≠ files present ≠ PIT dump ≠ photo ≠ flash GO.
4. **Disk gate watch FAIL (host-capacity gated)** — live free below gate
   `7441920000` at snapshot start, end and endprobe (C7/§Disk, `DISK-GATE FAIL`):
   start `7349268480` margin `-92651520`, end `7349649408` margin
   `-92270592`, endprobe `7345131520` margin `-96788480`.
   Re-measure live before any build; PASS
   (free ≥ `7441920000`) required. No deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS181 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS182 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS181 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS181 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried: `READINESS-CHAIN: PASS-L5`; RELEASE205 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS181,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH151 PRESENT settled carried, unchanged fact) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH166 PRESENT settled at snapshot, unchanged fact) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH165 PRESENT settled carried, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE205 PRESENT at snapshot, carried). RELEASE206 ABSENT at snapshot, RELEASE205 PRESENT at snapshot, HANGSYNTH166 PRESENT settled at snapshot, PHONEREADY42 ABSENT at snapshot, PUSH279 ABSENT at snapshot and PUSH277 PRESENT in HEAD tree fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS181 live `7367811072`, margin `-74108928`;
  STATUS181 end `7367790592`, margin `-74129408`;
  STATUS181 endprobe `7367958528`, margin `-73961472`;
  STATUS180 live `7380021248`, margin `-61898752`;
  STATUS180 end `7379992576`, margin `-61927424`;
  STATUS180 endprobe `7380602880`, margin `-61317120`;
  STATUS179 live `7396315136`, margin `-45604864`;
  STATUS179 end `7396233216`, margin `-45686784`;
  STATUS179 endprobe `7394459648`, margin `-47460352`;
  gate `7441920000`.
  delta STATUS182-start vs STATUS181-start `-18542592`, STATUS182-start vs STATUS181-end `-18522112`, STATUS182-start vs STATUS181-endprobe `-18690048`, STATUS182 within-lane end-vs-start `380928`, STATUS181 within-lane end-vs-start `-20480`, STATUS180 within-lane end-vs-start `-28672`.
  STATUS181 snapshot carried was 2026-12-12T09:57:03.635091+02:00 (end 2026-12-12T09:57:04.449579+02:00, endprobe 2026-12-12T09:58:12.904235+02:00).
  STATUS180 snapshot carried was 2026-12-12T09:52:49.858624+02:00 (end 2026-12-12T09:52:50.915298+02:00, endprobe 2026-12-12T09:53:13.600477+02:00).
  STATUS179 snapshot carried was 2026-12-12T09:49:18.013020+02:00 (end 2026-12-12T09:49:18.959855+02:00, endprobe 2026-12-12T09:49:38.872309+02:00).
  (older carried values via STATUS181 §Disk, not re-counted here.)
- **DISK-GATE FAIL (prominent)**: Live at STATUS182 inventory start:
  `DF_FREE 7349268480`, margin `-92651520` vs gate `7441920000` at 2026-12-12T10:04:59.809156+02:00
  snapshot (inventory log). `7349268480 < 7441920000` — **FAIL, below gate**.
  Trend vs STATUS181 start:
  `7349268480-7367811072=-18542592` free (delta token `-18542592`).
  Second snapshot at inventory end: `7349649408`, margin `-92270592`
  at 2026-12-12T10:05:00.907556+02:00,
  delta vs start `380928` (volatile within-lane, concurrent lanes),
  delta vs STATUS181 start `-18161664`, delta vs STATUS181 end `-18141184`, delta vs STATUS181 endprobe `-18309120`. STATUS181 within-lane carried:
  end vs start `-20480`. Third reading endprobe: `7345131520`, margin `-96788480`
  at 2026-12-12T10:05:05.668192+02:00 (endprobe log),
  delta vs start `-4136960`, delta vs end `-4517888`, delta vs STATUS181 start `-22679552`, delta vs STATUS181 endprobe `-22827008` — still FAIL, same volatile band.
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS182
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS181→182 delta `-18542592` folds no growth claim;
  re-measure live before any build. Margin went from STATUS181 `-74108928` to `-92651520` — **watch gate `7441920000` prominently: FAIL at STATUS182 snapshot (start, end and endprobe all below gate), PASS required before any build**. Trio crossings TODAY note below, no deletion this lane; reclaim 1366644356B post-crossing would restore gate (7345131520+1366644356=8711775876 > 7441920000; start-form 7349268480+1366644356=8715912836 > 7441920000; end-form 7349649408+1366644356=8716293764 > 7441920000).
- RELEASE206-absent/RELEASE205-at-snapshot/HANGSYNTH166-at-snapshot/PHONEREADY42-absent/PUSH279-absent/PUSH277-in-HEAD siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  Two commits landed in window (HEAD `a46b3071d168a57264537c157d3ee805ef354f69` → `812d238c0b2a8b1291003bcd96236df9684fac51` → `8b5323cad066a27b19a7bdfde76b8de566e48cd6`),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS182 snapshot
  2026-12-12T10:04:59.809156+02:00 remaining-hours note (measured at
  snapshot inventory trio line): LIVE remaining
  `10.36` h to the fd10 20:26 crossing (`10:21` remaining, 37297 s),
  `10.36` h to the pack10 20:26 crossing (`10:21` remaining, 37311 s),
  `11.86` h to the 21:56 crossing (`11:51` remaining, 42712 s)
  today 2026-12-12 (+02:00). STATUS181 carried remaining tokens:
  `10.49` / `10.50` / `12.00` / `10:29` / `11:59` / `37772` / `37786` / `43187`. STATUS180 carried remaining tokens:
  `10.56` / `10.57` / `12.07` / `10:33` / `10:34` / `12:04` / `38027` / `38041` / `43442`. No file deleted by this lane; reclaim would free 1366644356 B post-crossing; recheck after crossing is a successor-lane task.

## Release gates (RELEASE205 PRESENT at snapshot / RELEASE204 PRESENT settled carried; RELEASE206 ABSENT at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE205-AUDIT.md` PRESENT at snapshot (30578 B, 153 lines, script `scripts/test-release205.py` PRESENT 14760 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE206-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 1, tmp PRESENT at snapshot, absent from HEAD tree) folds none.
`RELEASE204-AUDIT.md` PRESENT settled carried (audit PRESENT 30692 B there, script `scripts/test-release204.py` PRESENT 15078 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PUSH279-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp PRESENT at snapshot, absent from HEAD tree) folds none.
`acpi/HANGSYNTH166-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 64229 B, script PRESENT 15921 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PHONEREADY42-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 2, tmp PRESENT at snapshot, absent from HEAD tree) folds none.
`acpi/HANGSYNTH165-AUDIT.md` PRESENT settled carried (audit PRESENT 55175 B, script `scripts/test-hangsynth165.py` PRESENT 14325 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PHONEREADY41-AUDIT.md` PRESENT settled carried (audit PRESENT 11980 B, script `scripts/test-phoneready41.py` PRESENT 11027 B at snapshot, logs count 7, tmp ABSENT at snapshot, absent from HEAD tree) folds none (`RUNBOOK-CURRENT` there as found).
`PUSH278-AUDIT.md` PRESENT at snapshot (audit PRESENT 4223 B, script PRESENT 10394 B at snapshot, logs count 8, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PUSH277-AUDIT.md` PRESENT in HEAD tree at snapshot (audit PRESENT 4125 B, script `scripts/test-push277.py` PRESENT 10338 B at snapshot, PRESENT in HEAD tree, blob `bcabee4bff49f5df33020ac62a57360a562ab720`) folds none.
`PUSH276-AUDIT.md` PRESENT in HEAD tree carried at snapshot (audit PRESENT 4079 B, script `scripts/test-push276.py` PRESENT 10149 B at snapshot, logs count 7, tmp ABSENT at snapshot, PRESENT in HEAD tree, blob `77d7882bb6db944531b6de0c6a0699e696950aeb`) folds none.
`PUSH275-AUDIT.md` PRESENT in HEAD tree at snapshot (audit PRESENT 4433 B, script `scripts/test-push275.py` PRESENT 10546 B at snapshot, PRESENT in HEAD tree, blob `1df40fe8bc714aa72f847ba213bcb7c542b14b85`) folds none.
`PHOTOREC38-AUDIT.md` PRESENT settled carried (audit PRESENT 13363 B, script `scripts/test-photorec38.py` PRESENT 7869 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`DEVSESS40-AUDIT.md` PRESENT settled carried (audit PRESENT 19975 B, script `scripts/test-devsess40.py` PRESENT 6940 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none (`SPEC-CURRENT` there as found).
`PITGATE39-AUDIT.md` PRESENT settled carried (audit PRESENT 9517 B, script `scripts/test-pitgate39.py` PRESENT 8113 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none (`Flash STOP unchanged:` there as found).
`PITGATE38-AUDIT.md` PRESENT settled carried (audit PRESENT 9560 B, script `scripts/test-pitgate38.py` PRESENT 7987 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none (`Flash STOP unchanged:` there as found).
`STATUS181-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 61197 B, script PRESENT 19625 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
Neither HEAD (`8b5323cad066a27b19a7bdfde76b8de566e48cd6`, subject quoted C1, moved twice since STATUS181) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE205 PRESENT at snapshot nor
PUSH279 ABSENT at snapshot nor HANGSYNTH166 PRESENT settled at snapshot nor PHONEREADY42 ABSENT at snapshot nor
PUSH277 PRESENT in HEAD tree nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status182.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `8b5323ca` + short token `8b5323c`
  + full SHA `8b5323cad066a27b19a7bdfde76b8de566e48cd6` as found, token form as found `8b5323ca` + parent token `812d238c` — token form as found `812d238c` — + short token `812d238` (token form as found `812d238c`) + full SHA
  `812d238c0b2a8b1291003bcd96236df9684fac51`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot token
  (`ls-remote origin HEAD = 8b5323cad066a27b19a7bdfde76b8de566e48cd6` == HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6`, `0 0`, equality verdict unchanged),
  disk tokens `7349268480` / `-92651520` / `7349649408` / `-92270592` / `7345131520` / `-96788480` / `-18542592` / `380928` / `-4136960` / `-4517888` / `-18161664` / `-18141184` / `-18309120` / `-22679552` / `-22827008` / `-18522112` / `-18690048` / `7367811072` / `-74108928` / `7367790592` / `-74129408` / `7367958528` / `-73961472` / `7380021248` / `-61898752` / `7379992576` / `-61927424` / `7380602880` / `-61317120` / `7396315136` / `-45604864` / `7396233216` / `-45686784` / `7394459648` / `-47460352` / `7441920000` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 7349268480` / `8711775876` / `8715912836` / `8716293764`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `10.36` / `11.86` / `10:21` / `11:51` / `37297` / `37311` / `42712` / `10.49` / `10.50` / `12.00` / `10:29` / `11:59` / `37772` / `37786` / `43187` / `10.56` / `10.57` / `12.07` / `10:33` / `10:34` / `12:04` / `38027` / `38041` / `43442`,
  snapshot time `2026-12-12T10:04:59.809156+02:00` / `2026-12-12T10:05:00.907556+02:00` / `2026-12-12T10:05:05.668192+02:00` / `2026-12-12T09:57:03.635091+02:00`), named-source tokens per
  source file (STATUS181, RELEASE205 at-snapshot, RELEASE204 settled, HANGSYNTH166 settled, HANGSYNTH165 settled, PITGATE39 settled, PHONEREADY41 settled, DEVSESS40 settled, PUSH277 in-HEAD, PUSH276 in-HEAD, PUSH275 in-HEAD, PHONEREADY42/RELEASE206/PUSH279 absent snapshot-only printed, PHOTOREC38 settled, STOCK-READY,
  PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (PUSH279, RELEASE206, PHONEREADY42), not asserted live beyond named-source stable tokens.
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df printed snapshot-only + gate FAIL/PASS
  printed live (not asserted, volatile); PIT gate
  stat/`Entry #` count, TEST-GUIDE gate token, STOCK-READY slot-order
  + CP/CSC token, PHONE-READY GUIDE44 tokens asserted live
  (52 lines), BISECT-PROTOCOL GUIDE45 tokens asserted live (543 lines,
  BOOT gate line `:63`, stale absent tokens absent), OUTCOME GUIDE46
  tokens asserted live (189 lines, `DECISION-ROWS: 27`, `67108864` 0),
  PHOTO gates asserted live (48 lines, 0 `67108864`),
  Downloads CP/CSC DXB1 count 0 asserted live, sibling audits/logs/HEAD/remote
  printed snapshot-only, not asserted (volatile HEAD/remote/in-flight lanes;
  sibling audit presence snapshot-only for volatile items, stable named-source tokens asserted).
- Seed `--seed`: copies this audit to `tmp/phase-status182/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status182.py` rc0
  `RESULT PASS` (`logs/phase-status182-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status182.py --seed` rc1
  FAIL on flipped token (`logs/phase-status182-seed.log`).
- Cleanup: `tmp/phase-status182/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status182-pass-postclean.log`,
  `logs/phase-status182-cleanup.log`).
