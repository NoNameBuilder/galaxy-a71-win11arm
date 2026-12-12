# STATUS152-AUDIT — status delta since STATUS151 (report only)

Lane STATUS152. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status152/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status152-*.log`. Harness: `scripts/test-status152.py`.

Inventory snapshot `logs/phase-status152-inventory.log`, snapshot
2026-12-12T08:11:56.783038+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T08:11:57.668142+02:00. STATUS151 snapshot carried was
2026-12-12T08:09:26.538769+02:00 (end 2026-12-12T08:09:27.309071+02:00).
Concurrent siblings at freeze:

- HEAD is commit `49b2ba07352a89f295970abaac9808fe93c69c1d` (full
  `49b2ba07352a89f295970abaac9808fe93c69c1d`, HEADshort-as-found token
  `49b2ba07`, short token `49b2ba0` — token form as found `49b2ba07`, plus
  brief-expected full token `43511cb63f493157bea60e95539d6c957073e8ad` for
  PUSH244 start HEAD (token form as found `43511cb6`), plus STATUS151 HEAD
  token `d7cae828`, plus parent token `43511cb6`);
  parent `43511cb63f493157bea60e95539d6c957073e8ad` (token `43511cb6`, short
  token `43511cb` — token form as found `43511cb6`). Two commits landed
  since STATUS151 freeze: HEAD moved `d7cae828732e1e0595b637fa171eeadd80a7375a`
  -> `43511cb63f493157bea60e95539d6c957073e8ad` (token `43511cb6`) ->
  `49b2ba07352a89f295970abaac9808fe93c69c1d` (HEAD subject
  `work: push243 record, status150, release144, health170, assets157, tmpimage145`,
  12 files changed, 2940 insertions(+)).
- `STATUS151-AUDIT.md` PRESENT settled at snapshot (56646 B, 537 lines; script
  `scripts/test-status151.py` PRESENT 17176 B at snapshot, logs count 5,
  `tmp/phase-status151` ABSENT = lane cleaned; absent from HEAD tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 1` there, disk `7661469696` start / `7661412352` end there.
- `RELEASE165-AUDIT.md` PRESENT at snapshot (29475 B, 157 lines; script `scripts/test-release165.py` PRESENT 16162 B at snapshot, logs count 6,
  `tmp/phase-release165` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT at snapshot; `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there as found; folds no gate flip. Carried `RELEASE164-AUDIT.md` PRESENT settled at snapshot (29170 B, 155 lines; script `scripts/test-release164.py` PRESENT 15692 B at snapshot, logs count 6,
  `tmp/phase-release164` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found; folds no gate flip.
- `acpi/HANGSYNTH139-AUDIT.md` PRESENT at snapshot (53152 B, 365 lines; script `scripts/test-hangsynth139.py` PRESENT 15370 B at snapshot, logs count 6,
  `tmp/phase-hangsynth139` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT at snapshot; `READINESS-CHAIN: PASS-L5` there as found; folds no gate flip. Carried `acpi/HANGSYNTH138-AUDIT.md` PRESENT settled at snapshot (50690 B, 346 lines; script `scripts/test-hangsynth138.py` PRESENT 14154 B at snapshot, logs count 6,
  `tmp/phase-hangsynth138` ABSENT at snapshot = lane cleaned; absent from HEAD tree) — `READINESS-CHAIN: PASS-L5` there as found; folds no gate flip.
- `STOCKREADY36-AUDIT.md` PRESENT at snapshot (10987 B, 151 lines; script `scripts/test-stockready36.py` ABSENT at snapshot, logs count 0,
  `tmp/phase-stockready36` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT at snapshot (in-flight at snapshot, script absent); `RUNBOOK-CURRENT` there as found, `SLOT-ORDER-PROVEN` there as found; folds no gate flip. Carried `STOCKREADY35-AUDIT.md` PRESENT settled at snapshot (9360 B, 124 lines; script `scripts/test-stockready35.py` PRESENT 9411 B at snapshot, logs count 6,
  `tmp/phase-stockready35` ABSENT at snapshot = lane cleaned; absent from HEAD tree) — `RUNBOOK-CURRENT` there as found; folds no gate flip.
- `PUSH244-AUDIT.md` ABSENT at snapshot (script `scripts/test-push244.py` ABSENT at snapshot, logs count 1,
  `tmp/phase-push244` PRESENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent ABSENT at snapshot (in-flight);
  brief-expected HEAD token `43511cb6` (token `43511cb6`, short token `43511cb` — token form as found `43511cb6`) —
  brief-expected for PUSH244 start HEAD `43511cb63f493157bea60e95539d6c957073e8ad` (expected at its start, token form as found `43511cb6`), actual HEAD at snapshot `49b2ba07352a89f295970abaac9808fe93c69c1d` (token `49b2ba07`), parent `43511cb63f493157bea60e95539d6c957073e8ad` (token `43511cb6`) matches brief-expected start; full as found governs; folds no gate flip; PUSH244 may land after snapshot (successor recheck).
- `PUSH243-AUDIT.md` PRESENT settled at snapshot (4428 B, 50 lines; script `scripts/test-push243.py` PRESENT 10750 B at snapshot, logs count 4,
  `tmp/phase-push243` ABSENT at snapshot = lane cleaned; IN HEAD tree blob `192203aa1571c924199a40e53af67a86d5da92c0`, its commit is HEAD) —
  was ABSENT at STATUS151 snapshot, now settled present and in HEAD tree here; folds no gate flip.
- `PUSH242-AUDIT.md` PRESENT settled at snapshot (4395 B, 50 lines; script `scripts/test-push242.py` PRESENT 10818 B at snapshot, logs count 4,
  `tmp/phase-push242` ABSENT at snapshot = lane cleaned; IN HEAD tree blob `a2b2d723214d5e971c6bff00fad89f9f55bbaacf`, its commit is HEAD parent) —
  was absent from HEAD tree at STATUS151 HEAD, now in HEAD tree (parent commit); folds no gate flip.
Completions after the snapshot are successor-lane rechecks, not folded.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS151 claim → current evidence token → verdict)

| # | STATUS151 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `d7cae82`, full `d7cae828732e1e0595b637fa171eeadd80a7375a` (HEADshort-as-found token `d7cae828`, short token `d7cae82` — token form as found `d7cae828`); parent `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (token `1697f04e`, short token `1697f04` — token form as found `1697f04e`) (`STATUS151-AUDIT.md` C1) | HEAD short `49b2ba0`, full `49b2ba07352a89f295970abaac9808fe93c69c1d` (HEADshort-as-found token `49b2ba07`, short token `49b2ba0` — token form as found `49b2ba07`, plus brief-expected full token `43511cb63f493157bea60e95539d6c957073e8ad` for PUSH244 start HEAD, token form as found `43511cb6`, plus STATUS151 HEAD token `d7cae828`); parent `43511cb63f493157bea60e95539d6c957073e8ad` (token `43511cb6`, short token `43511cb` — token form as found `43511cb6`), grandparent `d7cae828732e1e0595b637fa171eeadd80a7375a` (token `d7cae828`, short token `d7cae82` — token form as found `d7cae828`), ancestor `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (token `1697f04e`, short token `1697f04` — token form as found `1697f04e`), ancestor `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` (token `d9d4d043`, short token `d9d4d04`), ancestor `922e45fc4ac9995de5bff6fe60388457b6404590` (token `922e45fc`, short token `922e45f`). Two commits landed since STATUS151 freeze (`43511cb6` push242 record, then `49b2ba07` push243 record). HEAD subject (quoted): `work: push243 record, status150, release144, health170, assets157, tmpimage145`, 12 files changed, 2940 insertions(+). Parent subject: `work: push242 record, status149, release143, health169, assets156, tmpimage144`. Grandparent subject: `work: push241 record, status148, release142, health168, assets155, tmpimage143`, 12 files changed, 2868 insertions(+). `STATUS151-AUDIT.md` PRESENT settled at snapshot; `RELEASE165-AUDIT.md` PRESENT at snapshot; `RELEASE164-AUDIT.md` PRESENT settled at snapshot; `acpi/HANGSYNTH139-AUDIT.md` PRESENT at snapshot; `acpi/HANGSYNTH138-AUDIT.md` PRESENT settled at snapshot; `STOCKREADY36-AUDIT.md` PRESENT at snapshot (script ABSENT at snapshot); `STOCKREADY35-AUDIT.md` PRESENT settled at snapshot; `PUSH244-AUDIT.md` ABSENT at snapshot (brief-expected start HEAD token `43511cb6` — brief-expected for PUSH244 start HEAD, token form as found `43511cb6`, parent at snapshot token `43511cb6` matches, HEAD at snapshot token `49b2ba07`), absent from HEAD tree; `PUSH243-AUDIT.md` PRESENT settled at snapshot, IN HEAD tree blob `192203aa1571c924199a40e53af67a86d5da92c0`, its commit is HEAD; `PUSH242-AUDIT.md` PRESENT settled at snapshot, IN HEAD tree blob `a2b2d723214d5e971c6bff00fad89f9f55bbaacf`, its commit is HEAD parent. Living-doc blobs UNCHANGED at HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS151-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS151 carried) | UNCHANGED |
| C3 | Remote equality at STATUS151 snapshot: `git ls-remote origin HEAD = d7cae828732e1e0595b637fa171eeadd80a7375a` == local HEAD `d7cae828732e1e0595b637fa171eeadd80a7375a`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS151-AUDIT.md` C3) | Equality still holds at STATUS152 snapshot: `ls-remote origin HEAD = 49b2ba07352a89f295970abaac9808fe93c69c1d` == local HEAD full SHA `49b2ba07352a89f295970abaac9808fe93c69c1d` at snapshot 2026-12-12T08:11:56.783038+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0` (local == remote at snapshot; HEAD value changed, C1). Any later push (PUSH244 may land) is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS151-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE165 PRESENT at snapshot folds no photo; RELEASE164 PRESENT settled at snapshot folds no photo; HANGSYNTH139 PRESENT at snapshot folds no photo; HANGSYNTH138 PRESENT settled at snapshot folds no photo; STOCKREADY36 PRESENT at snapshot folds no photo; STOCKREADY35 PRESENT settled at snapshot folds no photo; PUSH244 ABSENT at snapshot supplies no photo; PUSH243 PRESENT settled at snapshot folds no photo; PUSH242 PRESENT settled at snapshot folds no photo; device gates remain blocked form as found there | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS151-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS151; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS151-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `7661469696` margin `+219549696` vs gate `7441920000`, start `7661469696` end `7661412352`, within-lane `-57344`; delta vs STATUS150 start `-4988928` (`STATUS151-AUDIT.md` C7) | STATUS152 live `7655522304` margin `+213602304` at 2026-12-12T08:11:56.783038+02:00 snapshot (inventory log; §Disk). STATUS151 `7661469696` / `219549696` start and `7661412352` / `219492352` end carried; delta `-5947392` vs STATUS151 start and `-5881856` vs STATUS151 end (start-vs-end form). End `7655530496` margin `+213610496`, within-lane `+8192`. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS151-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d` identical to STATUS151 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS151 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE165 PRESENT at snapshot folds no flash GO; RELEASE164 PRESENT settled at snapshot folds no flash GO; HANGSYNTH139 PRESENT at snapshot folds no flash GO; HANGSYNTH138 PRESENT settled at snapshot folds no flash GO; STOCKREADY36 PRESENT at snapshot folds no flash GO; STOCKREADY35 PRESENT settled at snapshot folds no flash GO; PITGATE30 PRESENT settled at snapshot folds no flash GO (`Flash STOP unchanged:` there); PUSH244 ABSENT at snapshot supplies no flash GO; PUSH243 PRESENT settled at snapshot folds no flash GO; PUSH242 PRESENT settled at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS151-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d` (no new bundle touches PHONE-READY, §Git); PHONEREADY31 PRESENT settled form supplies no U-gap reopening; RELEASE165 PRESENT at snapshot supplies no U-gap reopening; RELEASE164 PRESENT settled at snapshot supplies no U-gap reopening; HANGSYNTH139 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH138 PRESENT settled at snapshot supplies no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS151-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE165 PRESENT at snapshot supplies none; RELEASE164 PRESENT settled at snapshot folds none; HANGSYNTH139 PRESENT at snapshot supplies none; HANGSYNTH138 PRESENT settled at snapshot folds none; STOCKREADY36 PRESENT at snapshot supplies none; STOCKREADY35 PRESENT settled at snapshot supplies none; PUSH244 ABSENT at snapshot supplies none; PUSH243 PRESENT settled at snapshot supplies none; PUSH242 PRESENT settled at snapshot supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE164-AUDIT.md` sibling snapshot-or-absent in STATUS151 was PRESENT at snapshot (`STATUS151-AUDIT.md` C11 form carried) | Gate verdict numbers same: `RELEASE165-AUDIT.md` PRESENT at snapshot (29475 B, 157 lines, script `scripts/test-release165.py` PRESENT 16162 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there as found. RELEASE164 PRESENT settled at snapshot supplies none new. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS151-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS151 carried + live readlink this lane). No fetch verdict since STATUS151 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH138 lineage (`STATUS151-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH139-AUDIT.md` PRESENT at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE165 PRESENT at snapshot. RELEASE165 PRESENT at snapshot folds no chain flip; RELEASE164 PRESENT settled at snapshot folds no chain flip; HANGSYNTH139 PRESENT at snapshot folds no chain flip; HANGSYNTH138 PRESENT settled at snapshot folds no chain flip; STOCKREADY36 PRESENT at snapshot folds no chain flip; PITGATE30 PRESENT settled at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS151 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS151) stands; RELEASE165 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH139 PRESENT at snapshot
the same `PASS-L5` fact. RELEASE165 PRESENT at snapshot and
PITGATE30 PRESENT settled at snapshot fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS151 snapshot (2026-12-12T08:09:26.538769+02:00, HEAD `d7cae828732e1e0595b637fa171eeadd80a7375a`):
`STATUS151-AUDIT.md` PRESENT settled at snapshot (56646 B; script PRESENT 17176 B, logs count 5, tmp absent;
absent from HEAD tree; `CLAIMS: 13`, `CHANGED: 1` there, disk `7661469696` start / `7661412352` end there);
`RELEASE165-AUDIT.md` PRESENT at snapshot (29475 B; script PRESENT 16162 B, logs count 6, tmp absent at snapshot;
absent from HEAD tree; `PASS: 0 BLOCKED: 7` there; folds no gate flip);
`RELEASE164-AUDIT.md` PRESENT settled at snapshot (29170 B; script PRESENT 15692 B, logs count 6, tmp absent;
absent from HEAD tree; folds no gate flip);
`acpi/HANGSYNTH139-AUDIT.md` PRESENT at snapshot (53152 B; script PRESENT 15370 B, logs count 6, tmp ABSENT at snapshot;
absent from HEAD tree; folds no gate flip);
`acpi/HANGSYNTH138-AUDIT.md` PRESENT settled at snapshot (50690 B; script PRESENT 14154 B, logs count 6, tmp absent;
absent from HEAD tree; folds no gate flip);
`STOCKREADY36-AUDIT.md` PRESENT at snapshot (10987 B; script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD tree; `RUNBOOK-CURRENT` there; folds no gate flip);
`STOCKREADY35-AUDIT.md` PRESENT settled at snapshot (9360 B; script PRESENT 9411 B, logs count 6, tmp absent;
absent from HEAD tree; folds no gate flip);
`PUSH244-AUDIT.md` ABSENT at snapshot (script ABSENT at snapshot, logs count 1, tmp PRESENT at snapshot;
absent from HEAD tree; brief-expected start HEAD token `43511cb6` — token form as found `43511cb6` for PUSH244 start HEAD, parent at snapshot token `43511cb6` matches; folds no gate flip);
`PUSH243-AUDIT.md` PRESENT settled at snapshot (4428 B; script PRESENT 10750 B, logs count 4, tmp absent;
IN HEAD tree blob `192203aa1571c924199a40e53af67a86d5da92c0`, its commit is HEAD; was ABSENT at STATUS151 snapshot; folds no gate flip);
`PUSH242-AUDIT.md` PRESENT settled at snapshot (4395 B; script PRESENT 10818 B, logs count 4, tmp absent;
IN HEAD tree blob `a2b2d723214d5e971c6bff00fad89f9f55bbaacf`, its commit is HEAD parent; folds no gate flip).
HEAD changed since STATUS151 snapshot (`d7cae828732e1e0595b637fa171eeadd80a7375a` -> `49b2ba07352a89f295970abaac9808fe93c69c1d` via `43511cb6`),
remote value changed with HEAD (remote `49b2ba07352a89f295970abaac9808fe93c69c1d` == local `49b2ba07352a89f295970abaac9808fe93c69c1d`, `0 0` at same HEAD),
and the disk value moved among STATUS151 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE165-PRESENT-at-snapshot folds none; RELEASE164-settled folds none; HANGSYNTH139-PRESENT-at-snapshot folds none; HANGSYNTH138-settled folds none;
STOCKREADY36-PRESENT-at-snapshot folds none;
STOCKREADY35-settled folds none;
PUSH244-ABSENT-at-snapshot supplies none;
PUSH243-settled folds none;
PUSH242-settled folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `49b2ba0`; HEADshort token `49b2ba07`; HEAD full
  `49b2ba07352a89f295970abaac9808fe93c69c1d` (inventory log), parent
  `43511cb63f493157bea60e95539d6c957073e8ad` (token `43511cb6` — token form as found `43511cb6`,
  short token `43511cb`, subject
  `work: push242 record, status149, release143, health169, assets156, tmpimage144`),
  whose parent is
  `d7cae828732e1e0595b637fa171eeadd80a7375a` (token `d7cae828`,
  short token `d7cae82`, subject `work: push241 record, status148, release142, health168, assets155, tmpimage143`,
  12 files changed, 2868 insertions(+)), whose parent is
  `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (token `1697f04e`,
  short token `1697f04`, subject `work: push240 record, status147, release141, health167, assets154, tmpimage142`),
  whose parent is
  `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` (token `d9d4d043`,
  short token `d9d4d04`, subject `work: push239 record, status146, release140, health166, assets153, tmpimage141`),
  whose parent is
  `922e45fc4ac9995de5bff6fe60388457b6404590` (token `922e45fc`,
  short token `922e45f`, subject `work: push238 record, status145, release139, health165, assets152, tmpimage140`).
  HEAD subject (changed since STATUS151, quoted verbatim from `git log`):
  `work: push243 record, status150, release144, health170, assets157, tmpimage145`.
  Bundle = ASSETS157/HEALTH170/PUSH243/RELEASE144/STATUS150/TMPIMAGE145 audits + scripts (12 files changed, 2940 insertions(+))
  (inventory `show --stat`). `STATUS151-AUDIT.md` /
  `RELEASE165-AUDIT.md` /
  `RELEASE164-AUDIT.md` /
  `acpi/HANGSYNTH139-AUDIT.md` /
  `acpi/HANGSYNTH138-AUDIT.md` /
  `STOCKREADY36-AUDIT.md` /
  `STOCKREADY35-AUDIT.md` /
  `PUSH244-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the bundle (absent from HEAD tree), except PUSH243-AUDIT.md and PUSH242-AUDIT.md in HEAD tree as below.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS151 headline HEAD was `d7cae828732e1e0595b637fa171eeadd80a7375a`
  — HEAD changed since (C1 CHANGED, two commits: `43511cb6` then `49b2ba07`). Attribution:
  subjects quoted above and the 12-file bundles; PUSH244 audit absent at snapshot (successor recheck if its files land as a bundle — brief-expected start HEAD token `43511cb6` for PUSH244, token form as found `43511cb6`, parent at snapshot token `43511cb6` matches).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `ls-remote origin HEAD = 49b2ba07352a89f295970abaac9808fe93c69c1d`
  == local HEAD full SHA `49b2ba07352a89f295970abaac9808fe93c69c1d` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED equality verdict at actual HEAD token `49b2ba07`;
  remote value changed with HEAD).
- STATUS151 sibling snapshot-or-absent PRESENT settled:
  `STATUS151-AUDIT.md` PRESENT at snapshot (56646 B, 537 lines; script `scripts/test-status151.py` PRESENT 17176 B at snapshot;
  `logs/phase-status151-*` count 5 at snapshot;
  `tmp/phase-status151` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d`) — baseline, `CLAIMS: 13`, `CHANGED: 1` there, disk `7661469696` start / `7661412352` end there. Folds no gate flip.
- RELEASE165 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE165-AUDIT.md` PRESENT at snapshot (29475 B, 157 lines; script `scripts/test-release165.py` PRESENT 16162 B at snapshot;
  `logs/phase-release165-*` count 6 at snapshot;
  `tmp/phase-release165` ABSENT at snapshot; absent from HEAD
  tree at HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found. Folds no gate flip.
- RELEASE164 sibling snapshot-or-absent PRESENT settled carried:
  `RELEASE164-AUDIT.md` PRESENT at snapshot (29170 B, 155 lines; script `scripts/test-release164.py` PRESENT 15692 B at snapshot;
  `logs/phase-release164-*` count 6 at snapshot;
  `tmp/phase-release164` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d`) — `PASS: 0 BLOCKED: 7` there as found. Folds no gate flip.
- HANGSYNTH139 sibling snapshot-or-absent PRESENT at snapshot:
  `acpi/HANGSYNTH139-AUDIT.md` PRESENT at snapshot (53152 B, 365 lines; script `scripts/test-hangsynth139.py` PRESENT 15370 B at snapshot;
  `logs/phase-hangsynth139-*` count 6 at snapshot;
  `tmp/phase-hangsynth139` ABSENT at snapshot; absent from HEAD
  tree at HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d`) — `READINESS-CHAIN: PASS-L5`, `Flash STOP unchanged:` there as found. Folds no gate flip.
- HANGSYNTH138 sibling snapshot-or-absent PRESENT settled carried:
  `acpi/HANGSYNTH138-AUDIT.md` PRESENT at snapshot (50690 B, 346 lines; script `scripts/test-hangsynth138.py` PRESENT 14154 B at snapshot;
  `logs/phase-hangsynth138-*` count 6 at snapshot;
  `tmp/phase-hangsynth138` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d`) — `READINESS-CHAIN: PASS-L5`, `Flash STOP unchanged:` there as found. Folds no gate flip.
- STOCKREADY36 sibling snapshot-or-absent PRESENT at snapshot:
  `STOCKREADY36-AUDIT.md` PRESENT at snapshot (10987 B, 151 lines; script `scripts/test-stockready36.py` ABSENT at snapshot;
  `logs/phase-stockready36-*` count 0 at snapshot;
  `tmp/phase-stockready36` ABSENT at snapshot; absent from HEAD
  tree at HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d`) — `RUNBOOK-CURRENT`, `SLOT-ORDER-PROVEN` there as found (in-flight at snapshot). Folds no gate flip.
- STOCKREADY35 sibling snapshot-or-absent PRESENT settled carried:
  `STOCKREADY35-AUDIT.md` PRESENT at snapshot (9360 B, 124 lines; script `scripts/test-stockready35.py` PRESENT 9411 B at snapshot;
  `logs/phase-stockready35-*` count 6 at snapshot;
  `tmp/phase-stockready35` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d`) — `RUNBOOK-CURRENT`, `SLOT-ORDER-PROVEN` there as found. Folds no gate flip.
- PUSH244 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH244-AUDIT.md` ABSENT at snapshot (script `scripts/test-push244.py` ABSENT at snapshot;
  `logs/phase-push244-*` count 1 at snapshot;
  `tmp/phase-push244` PRESENT at snapshot; absent from HEAD
  tree at HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d`) — brief-expected start HEAD token `43511cb6` expected for PUSH244 (brief, token form as found `43511cb6`, brief-expected full `43511cb63f493157bea60e95539d6c957073e8ad`), parent at snapshot `43511cb63f493157bea60e95539d6c957073e8ad` (token `43511cb6`) matches, HEAD at snapshot `49b2ba07352a89f295970abaac9808fe93c69c1d` (token `49b2ba07`) is its successor commit; successor recheck, not folded beyond snapshot. Supplies no gate flip.
- PUSH243 sibling snapshot-or-absent PRESENT settled:
  `PUSH243-AUDIT.md` PRESENT at snapshot (4428 B, 50 lines; script `scripts/test-push243.py` PRESENT 10750 B at snapshot;
  `logs/phase-push243-*` count 4 at snapshot;
  `tmp/phase-push243` ABSENT at snapshot = lane cleaned; IN HEAD
  tree at HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d` blob `192203aa1571c924199a40e53af67a86d5da92c0`, its commit is HEAD) — was ABSENT at STATUS151 snapshot, now settled present in HEAD tree. Folds no gate flip.
- PUSH242 sibling snapshot-or-absent PRESENT settled:
  `PUSH242-AUDIT.md` PRESENT at snapshot (4395 B, 50 lines; script `scripts/test-push242.py` PRESENT 10818 B at snapshot;
  `logs/phase-push242-*` count 4 at snapshot;
  `tmp/phase-push242` ABSENT at snapshot = lane cleaned; IN HEAD
  tree at HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d` blob `a2b2d723214d5e971c6bff00fad89f9f55bbaacf`, its commit is HEAD parent `43511cb63f493157bea60e95539d6c957073e8ad`) — carried settled form. Folds no gate flip.
- PITGATE30 sibling snapshot-or-absent PRESENT settled carried:
  `PITGATE30-AUDIT.md` PRESENT at snapshot (8782 B, 177 lines; script `scripts/test-pitgate30.py` PRESENT 7672 B at snapshot;
  `logs/phase-pitgate30-*` count 6 at snapshot;
  `tmp/phase-pitgate30` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d`) — `Flash STOP unchanged:`, `BOOT-SIZE-NOT-FOUND`, dump `size=389` there as found. Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS151). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS151). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS151 HEAD `d7cae828732e1e0595b637fa171eeadd80a7375a`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS151 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS151. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS151 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found)):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS29/DEVSESS28 lanes, no photo landed. `PHOTO-CURRENT` form
   (token form as found `43511cb` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE165 PRESENT at snapshot folds no photo; RELEASE164 PRESENT settled at snapshot folds no photo; HANGSYNTH139 PRESENT at snapshot folds no photo; HANGSYNTH138 PRESENT settled at snapshot folds no photo; STOCKREADY36 PRESENT at snapshot folds no photo; STOCKREADY35 PRESENT settled at snapshot folds no photo; PITGATE30 PRESENT settled at snapshot folds no photo; PUSH244 ABSENT at snapshot supplies no photo; PUSH243 PRESENT settled at snapshot folds no photo; PUSH242 PRESENT settled at snapshot folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE165-PRESENT-at-snapshot/
   RELEASE164-settled/HANGSYNTH139-PRESENT-at-snapshot/HANGSYNTH138-settled/STOCKREADY36-PRESENT-at-snapshot/STOCKREADY35-settled/PUSH244-ABSENT-at-snapshot/PUSH243-settled/PUSH242-settled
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
   PITGATE30 PRESENT settled at snapshot folds no supply change; RELEASE165 PRESENT at snapshot folds no supply change; RELEASE164 PRESENT settled at snapshot folds no supply change; HANGSYNTH139 PRESENT at snapshot folds no supply change; HANGSYNTH138 PRESENT settled at snapshot folds no supply change; STOCKREADY36 PRESENT at snapshot folds no supply change; STOCKREADY35 PRESENT settled at snapshot folds no supply change.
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

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS151 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS152 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS151 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS151 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH139-AUDIT.md` PRESENT at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE165 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS151,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH139 PRESENT at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE165 PRESENT at snapshot, carried). RELEASE165 PRESENT at snapshot and PITGATE30 PRESENT settled at snapshot fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS151 live `7661469696`, margin `+219549696`;
  STATUS151 end `7661412352`, margin `+219492352`;
  STATUS150 live `7666458624`, margin `+224538624`;
  STATUS150 end `7666405376`, margin `+224485376`;
  STATUS149 live `7680053248`, margin `+238133248`;
  STATUS149 end `7680053248`, margin `+238133248`;
  STATUS148 live `7687766016`, margin `+245846016`;
  STATUS148 end `7687258112`, margin `+245338112`;
  STATUS147 live `7696777216`, margin `+254857216`;
  STATUS147 end `7696732160`, margin `+254812160`;
  STATUS146 live `7710105600`, margin `+268185600`;
  STATUS146 end `7681576960`, margin `+239656960`;
  STATUS145 live `7723339776`, margin `+281419776`;
  STATUS145 end `7723073536`, margin `+281153536`;
  STATUS144 live `7727730688`, margin `+285810688`;
  STATUS144 end `7730622464`, margin `+288702464`;
  STATUS143 live `7733112832`, margin `+291192832`;
  STATUS143 end `7732854784`, margin `+290934784`;
  STATUS142 live `7743963136`, margin `+302043136`;
  STATUS142 end `7745736704`, margin `+303816704`;
  STATUS141 live `7754543104`, margin `+312623104`;
  STATUS141 end `7754534912`, margin `+312614912`;
  STATUS140 live `7764090880`, margin `+322170880`;
  STATUS140 end `7764070400`, margin `+322150400`;
  STATUS139 live `7772102656`, margin `+330182656`;
  STATUS139 end `7771926528`, margin `+330006528`;
  STATUS138 live `7780634624`, margin `+338714624`;
  STATUS138 end `7780397056`, margin `+338477056`;
  STATUS137 live `7786147840`, margin `+344227840`;
  STATUS136 live `7801589760`, margin `+359669760`;
  STATUS135 live `7773982720`, margin `+332062720`;
  STATUS134 live `7822286848`, margin `+380366848`;
  gate `7441920000`.
  delta STATUS152-start vs STATUS151-start `-5947392`, STATUS152-start vs STATUS151-end `-5890048`, STATUS152-end vs STATUS151-start `-5939200`, STATUS152-end vs STATUS151-end `-5881856`, STATUS152 within-lane end-vs-start `+8192`, STATUS151 within-lane end-vs-start `-57344`, STATUS150 within-lane end-vs-start `-53248`, STATUS149 within-lane end-vs-start `0`, STATUS148 within-lane end-vs-start `-507904`, STATUS147 within-lane end-vs-start `-45056`, STATUS146 within-lane end-vs-start `-28528640`, STATUS145 within-lane end-vs-start `-266240`, STATUS144 within-lane end-vs-start `+2891776`, STATUS143 within-lane end-vs-start `-258048`, STATUS142 within-lane end-vs-start `+1773568`, STATUS141 within-lane end-vs-start `-8192`, STATUS140 within-lane end-vs-start `-20480`, STATUS139 within-lane end-vs-start `-176128`, STATUS138 within-lane end-vs-start `-237568`.
  (older carried values via STATUS151 §Disk, not re-counted here.)
- Live at STATUS152 inventory start: `DF_FREE 7655522304`, margin
  `+213602304` vs gate `7441920000` at 2026-12-12T08:11:56.783038+02:00
  snapshot (inventory log). Trend vs STATUS151 start:
  `7655522304-7661469696=-5947392` free (delta token `-5947392`).
  Second snapshot at inventory end: `7655530496`, margin `+213610496`
  at 2026-12-12T08:11:57.668142+02:00,
  delta vs start `+8192` (volatile within-lane, concurrent lanes),
  delta vs STATUS151 start `-5939200`, delta vs STATUS151 end `-5881856`,
  start delta vs STATUS151 end `-5890048`. STATUS151 within-lane carried:
  end vs start `-57344`. Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS152
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS151→152 delta `-5947392` folds no growth claim;
  re-measure live before any build.
- RELEASE165-PRESENT-at-snapshot/RELEASE164-settled/HANGSYNTH139-PRESENT-at-snapshot/HANGSYNTH138-settled/STOCKREADY36-PRESENT-at-snapshot/STOCKREADY35-settled at snapshot, PUSH244-ABSENT-at-snapshot/PUSH243-settled siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  Two commits landed in window (HEAD `d7cae828732e1e0595b637fa171eeadd80a7375a` -> `43511cb63f493157bea60e95539d6c957073e8ad` -> `49b2ba07352a89f295970abaac9808fe93c69c1d` since STATUS151),
  bundles are the 12-file push242/push243 record bundles, no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS152 snapshot
  2026-12-12T08:11:56.783038+02:00 remaining-hours note (measured at
  snapshot inventory trio line): LIVE remaining
  `12.24` h to the fd10 20:26 crossing (`12:14` remaining, 44080 s),
  `12.25` h to the pack10 20:26 crossing (`12:14` remaining, 44094 s),
  `13.75` h to the 21:56 crossing (`13:44` remaining, 49495 s)
  today 2026-12-12 (+02:00). STATUS151 carried remaining tokens:
  `12.29` / `13.79` / `12:17` / `13:47` / `44230` / `44244` / `49645`. STATUS150 carried remaining tokens:
  `12.33` / `13.83` / `12:19` / `13:49` / `44380` / `44394` / `49795`. STATUS149 carried remaining tokens:
  `12.39` / `13.89` / `12:23` / `13:53` / `44594` / `44608` / `50009`. STATUS148 carried remaining tokens:
  `12.42` / `12.43` / `13.93` / `12:25` / `13:55` / `44724` / `44738` / `50139`. STATUS147 carried remaining tokens:
  `12.48` / `13.98` / `12:28` / `12:29` / `13:59` / `44927` / `44941` / `50342`. STATUS146 carried remaining tokens:
  `12.54` / `14.04` / `12:32` / `14:02` / `45138` / `45152` / `50553`. STATUS145 carried remaining tokens:
  `12.57` / `12.58` / `14.08` / `12:34` / `14:04` / `45267` / `45281` / `50682`. STATUS144 carried remaining tokens:
  `12.62` / `12.63` / `14.13` / `12:37` / `14:07` / `45445` / `45459` / `50860`. STATUS143 carried remaining tokens:
  `12.67` / `12.68` / `14.18` / `12:40` / `14:10` / `45627` / `45641` / `51042`. STATUS142 carried remaining tokens:
  `12.71` / `14.21` / `12:42` / `14:12` / `45746` / `51161`. STATUS141 carried remaining tokens:
  `12.76` / `14.27` / `12:45` / `14:15` / `45939` / `51354`. STATUS140 carried remaining tokens:
  `12.83` / `14.33` / `12:49` / `14:19` / `46179` / `46193` / `51594`. STATUS139 carried remaining tokens:
  `12.88` / `14.38` / `12:52` / `14:22` / `46351` / `46365` / `51766`. No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE165 PRESENT at snapshot / RELEASE164 PRESENT settled at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE165-AUDIT.md` PRESENT at snapshot (29475 B, 157 lines, script `scripts/test-release165.py` PRESENT 16162 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree;
gate as found there, no gate flip; RELEASE164 PRESENT settled at snapshot supplies none new).
`RELEASE164-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 29170 B, script `scripts/test-release164.py` PRESENT 15692 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none. Carried `RELEASE163-AUDIT.md` PRESENT settled form folds none.
`acpi/HANGSYNTH139-AUDIT.md` PRESENT at snapshot (script PRESENT 15370 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`acpi/HANGSYNTH138-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 50690 B, script `scripts/test-hangsynth138.py` PRESENT 14154 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`STOCKREADY36-AUDIT.md` PRESENT at snapshot (audit PRESENT 10987 B, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`STOCKREADY35-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 9360 B, script `scripts/test-stockready35.py` PRESENT 9411 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PITGATE30-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 8782 B, script `scripts/test-pitgate30.py` PRESENT 7672 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PUSH244-AUDIT.md` ABSENT at snapshot (script `scripts/test-push244.py` ABSENT at snapshot, logs count 1, tmp PRESENT at snapshot, absent from HEAD tree) folds none.
`PUSH243-AUDIT.md` PRESENT settled at snapshot (script `scripts/test-push243.py` PRESENT 10750 B at snapshot, logs count 4, tmp ABSENT at snapshot, IN HEAD tree blob `192203aa1571c924199a40e53af67a86d5da92c0`, its commit is HEAD) folds none.
`PUSH242-AUDIT.md` PRESENT settled at snapshot (script `scripts/test-push242.py` PRESENT 10818 B at snapshot, logs count 4, tmp ABSENT at snapshot, IN HEAD tree blob `a2b2d723214d5e971c6bff00fad89f9f55bbaacf`, its commit is HEAD parent) folds none.
`STATUS151-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 56646 B, script PRESENT 17176 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
Neither HEAD (`49b2ba07352a89f295970abaac9808fe93c69c1d`, subject quoted C1, changed since STATUS151) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE165 PRESENT at snapshot nor RELEASE164 PRESENT settled at snapshot nor
HANGSYNTH139 PRESENT at snapshot nor HANGSYNTH138 PRESENT settled at snapshot nor
STOCKREADY36 PRESENT at snapshot nor
STOCKREADY35 PRESENT settled at snapshot nor
PITGATE30 PRESENT settled at snapshot nor
PUSH244 ABSENT at snapshot nor PUSH243 PRESENT settled at snapshot nor PUSH242 PRESENT settled at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status152.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `49b2ba07` + short token `49b2ba0`
  + full SHA `49b2ba07352a89f295970abaac9808fe93c69c1d` as found, brief-expected HEAD token `43511cb6` + parent token `43511cb6` — token form as found `43511cb6` — + short token `43511cb` (token form as found `43511cb6`) + full SHA
  `43511cb63f493157bea60e95539d6c957073e8ad`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot token
  (`ls-remote origin HEAD = 49b2ba07352a89f295970abaac9808fe93c69c1d` == HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d`, `0 0`, equality verdict unchanged),
  disk tokens `7655522304` / `213602304` / `7655530496` / `213610496` / `7661469696` / `219549696` / `7661412352` / `219492352` / `7666458624` / `224538624` / `7666405376` / `224485376` / `7680053248` / `238133248` / `7687766016` / `245846016` / `7687258112` / `245338112` / `-5947392` / `-5890048` / `-5939200` / `-5881856` / `+8192` / `-57344` / `-53248` / `7696777216` / `254857216` / `7696732160` / `254812160` / `7710105600` / `268185600` / `7681576960` / `239656960` / `7723339776` / `281419776` / `7723073536` / `281153536` / `7727730688` / `285810688` / `7730622464` / `288702464` / `7733112832` / `291192832` / `7732854784` / `290934784` / `7743963136` / `302043136` / `7745736704` / `303816704` / `7754543104` / `312623104` / `7754534912` / `312614912` / `7764090880` / `322170880` / `7764070400` / `322150400` / `7772102656` / `330182656` / `7771926528` / `330006528` / `-8192` / `-20480` / `-176128` / `7780634624` / `338714624` / `7780397056` / `338477056` / `-237568` / `7786147840` / `344227840` / `7801589760` / `359669760` / `7773982720` / `332062720` / `7822286848` / `380366848` / `7441920000` / `8111595520` / `8804466688`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `12.24` / `12.25` /
  `13.75` / `12:14` /
  `13:44` / `44080` /
  `44094` / `49495` / `12.29` / `13.79` / `12:17` /
  `13:47` / `44230` /
  `44244` / `49645` / `12.33` / `13.83` / `12:19` /
  `13:49` / `44380` /
  `44394` / `49795` / `12.39` / `13.89` / `12:23` /
  `13:53` / `44594` /
  `44608` / `50009` / `12.42` / `12.43` / `13.93` / `12:25` /
  `13:55` / `44724` /
  `44738` / `50139` / `12.48` / `13.98` / `12:28` /
  `12:29` / `13:59` / `44927` / `44941` / `50342` / `12.54` / `14.04` / `12:32` /
  `14:02` / `45138` / `45152` / `50553` / `12.57` / `12.58` / `14.08` / `12:34` /
  `14:04` / `45267` / `45281` / `50682` / `12.62` / `12.63` / `14.13` / `12:37` /
  `14:07` / `45445` / `45459` / `50860` / `12.67` / `12.68` / `14.18` / `12:40` /
  `14:10` / `45627` / `45641` / `51042` / `12.71` / `14.21` / `12:42` /
  `14:12` / `45746` / `51161` / `12.76` / `14.27` / `12:45` /
  `14:15` / `45939` / `51354` / `12.83` / `14.33` / `12:49` /
  `14:19` / `46179` / `46193` / `51594` / `12.88` / `14.38` / `12:52` /
  `14:22` / `46351` / `46365` / `51766`,
  snapshot time `2026-12-12T08:11:56.783038+02:00` / `2026-12-12T08:11:57.668142+02:00` / `2026-12-12T08:09:26.538769+02:00` / `2026-12-12T08:09:27.309071+02:00`), named-source tokens per
  source file (STATUS151, RELEASE165, RELEASE164 settled, HANGSYNTH139, HANGSYNTH138 settled, STOCKREADY36 snapshot-or-absent, STOCKREADY35 settled, PUSH242 settled, PUSH243 settled, PITGATE30 settled, STOCK-READY,
  PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote, not asserted live beyond named-source stable tokens.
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
  printed snapshot-only, not asserted (volatile HEAD/remote/in-flight lanes;
  sibling audit presence snapshot-only for volatile items, stable named-source tokens asserted).
- Seed `--seed`: copies this audit to `tmp/phase-status152/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status152.py` rc0
  `RESULT PASS` (`logs/phase-status152-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status152.py --seed` rc1
  FAIL on flipped token (`logs/phase-status152-seed.log`).
- Cleanup: `tmp/phase-status152/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status152-pass-postclean.log`,
  `logs/phase-status152-cleanup.log`).
