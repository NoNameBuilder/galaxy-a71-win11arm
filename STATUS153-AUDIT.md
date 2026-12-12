# STATUS153-AUDIT — status delta since STATUS152 (report only)

Lane STATUS153. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status153/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status153-*.log`. Harness: `scripts/test-status153.py`.

Inventory snapshot `logs/phase-status153-inventory.log`, snapshot
2026-12-12T08:14:11.393538+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T08:14:12.414595+02:00. STATUS152 snapshot carried was
2026-12-12T08:11:56.783038+02:00 (end 2026-12-12T08:11:57.668142+02:00).
Concurrent siblings at freeze:

- HEAD is commit `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` (full
  `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`, HEADshort-as-found token
  `ceb62d36`, short token `ceb62d3` — token form as found `ceb62d36`, plus
  brief-expected full token `49b2ba07352a89f295970abaac9808fe93c69c1d` for
  PUSH245 start HEAD (token form as found `49b2ba07`), plus STATUS152 HEAD
  token `49b2ba07`, plus parent token `49b2ba07`);
  parent `49b2ba07352a89f295970abaac9808fe93c69c1d` (token `49b2ba07`, short
  token `49b2ba0` — token form as found `49b2ba07`). One commit landed
  since STATUS152 freeze: HEAD moved `49b2ba07352a89f295970abaac9808fe93c69c1d`
  (token `49b2ba07`) -> `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`
  (HEAD subject
  `work: push244 record, status151, release145, health171, assets158, tmpimage146`,
  12 files changed, 2917 insertions(+)).
- `STATUS152-AUDIT.md` PRESENT settled at snapshot (55664 B, 527 lines; script
  `scripts/test-status152.py` PRESENT 16599 B at snapshot, logs count 5,
  `tmp/phase-status152` ABSENT = lane cleaned; absent from HEAD tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7655522304` start / `7655530496` end there.
- `RELEASE166-AUDIT.md` PRESENT at snapshot (30572 B, 161 lines; script `scripts/test-release166.py` PRESENT 15977 B at snapshot, logs count 4,
  `tmp/phase-release166` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT at snapshot; `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there as found; folds no gate flip. Carried `RELEASE165-AUDIT.md` PRESENT settled at snapshot (29475 B, 157 lines; script `scripts/test-release165.py` PRESENT 16162 B at snapshot, logs count 6,
  `tmp/phase-release165` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found; folds no gate flip.
- `acpi/HANGSYNTH140-AUDIT.md` PRESENT at snapshot (49323 B, 354 lines; script `scripts/test-hangsynth140.py` ABSENT at snapshot, logs count 1,
  `tmp/phase-hangsynth140` PRESENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT at snapshot (in-flight at snapshot, script absent); `READINESS-CHAIN: PASS-L5` there as found; folds no gate flip. Carried `acpi/HANGSYNTH139-AUDIT.md` PRESENT settled at snapshot (53152 B, 365 lines; script `scripts/test-hangsynth139.py` PRESENT 15370 B at snapshot, logs count 6,
  `tmp/phase-hangsynth139` ABSENT at snapshot = lane cleaned; absent from HEAD tree) — `READINESS-CHAIN: PASS-L5` there as found; folds no gate flip.
- `STOCKSESS34-AUDIT.md` PRESENT settled at snapshot (14860 B, 192 lines; script `scripts/test-stocksess34.py` PRESENT 12171 B at snapshot, logs count 6,
  `tmp/phase-stocksess34` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot; `SPEC-CURRENT` there as found, `STALE: 0` there as found, `SLOT-ORDER-PROVEN` there as found; folds no gate flip. Carried `STOCKSESS33-AUDIT.md` PRESENT settled at snapshot (14610 B, 188 lines; script `scripts/test-stocksess33.py` PRESENT 11186 B at snapshot, logs count 6,
  `tmp/phase-stocksess33` ABSENT at snapshot = lane cleaned; absent from HEAD tree) — `SPEC-CURRENT` there as found; folds no gate flip.
- `PUSH245-AUDIT.md` ABSENT at snapshot (script `scripts/test-push245.py` ABSENT at snapshot, logs count 2,
  `tmp/phase-push245` PRESENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent ABSENT at snapshot (in-flight);
  brief-expected HEAD token `49b2ba07` (token `49b2ba07`, short token `49b2ba0` — token form as found `49b2ba07`) —
  brief-expected for PUSH245 start HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d` (expected at its start, token form as found `49b2ba07`), actual HEAD at snapshot `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` (token `ceb62d36`), parent `49b2ba07352a89f295970abaac9808fe93c69c1d` (token `49b2ba07`) matches brief-expected start; full as found governs; folds no gate flip; PUSH245 may land after snapshot (successor recheck).
- `PUSH244-AUDIT.md` PRESENT settled at snapshot (4336 B, 50 lines; script `scripts/test-push244.py` PRESENT 10737 B at snapshot, logs count 4,
  `tmp/phase-push244` ABSENT at snapshot = lane cleaned; IN HEAD tree blob `969adc14fe16a4b5ddde33606afa03f8cf2e3a32`, its commit is HEAD) —
  was ABSENT at STATUS152 snapshot, now settled present and in HEAD tree here; folds no gate flip.
- `PUSH243-AUDIT.md` PRESENT settled at snapshot (4428 B, 50 lines; script `scripts/test-push243.py` PRESENT 10750 B at snapshot, logs count 4,
  `tmp/phase-push243` ABSENT at snapshot = lane cleaned; IN HEAD tree blob `192203aa1571c924199a40e53af67a86d5da92c0`, its commit is HEAD parent) —
  carried settled form; folds no gate flip.
Completions after the snapshot are successor-lane rechecks, not folded.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS152 claim → current evidence token → verdict)

| # | STATUS152 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `49b2ba0`, full `49b2ba07352a89f295970abaac9808fe93c69c1d` (HEADshort-as-found token `49b2ba07`, short token `49b2ba0` — token form as found `49b2ba07`); parent `43511cb63f493157bea60e95539d6c957073e8ad` (token `43511cb6`, short token `43511cb` — token form as found `43511cb6`) (`STATUS152-AUDIT.md` C1) | HEAD short `ceb62d3`, full `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` (HEADshort-as-found token `ceb62d36`, short token `ceb62d3` — token form as found `ceb62d36`, plus brief-expected full token `49b2ba07352a89f295970abaac9808fe93c69c1d` for PUSH245 start HEAD, token form as found `49b2ba07`, plus STATUS152 HEAD token `49b2ba07`); parent `49b2ba07352a89f295970abaac9808fe93c69c1d` (token `49b2ba07`, short token `49b2ba0` — token form as found `49b2ba07`), grandparent `43511cb63f493157bea60e95539d6c957073e8ad` (token `43511cb6`, short token `43511cb` — token form as found `43511cb6`), ancestor `d7cae828732e1e0595b637fa171eeadd80a7375a` (token `d7cae828`, short token `d7cae82` — token form as found `d7cae828`), ancestor `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (token `1697f04e`, short token `1697f04` — token form as found `1697f04e`). One commit landed since STATUS152 freeze (`ceb62d36` push244 record). HEAD subject (quoted): `work: push244 record, status151, release145, health171, assets158, tmpimage146`, 12 files changed, 2917 insertions(+). Parent subject: `work: push243 record, status150, release144, health170, assets157, tmpimage145`, 12 files changed, 2940 insertions(+). Grandparent subject: `work: push242 record, status149, release143, health169, assets156, tmpimage144`. `STATUS152-AUDIT.md` PRESENT settled at snapshot; `RELEASE166-AUDIT.md` PRESENT at snapshot; `RELEASE165-AUDIT.md` PRESENT settled at snapshot; `acpi/HANGSYNTH140-AUDIT.md` PRESENT at snapshot (script ABSENT at snapshot); `acpi/HANGSYNTH139-AUDIT.md` PRESENT settled at snapshot; `STOCKSESS34-AUDIT.md` PRESENT settled at snapshot; `STOCKSESS33-AUDIT.md` PRESENT settled at snapshot; `PUSH245-AUDIT.md` ABSENT at snapshot (brief-expected start HEAD token `49b2ba07` — brief-expected for PUSH245 start HEAD, token form as found `49b2ba07`, parent at snapshot token `49b2ba07` matches, HEAD at snapshot token `ceb62d36`), absent from HEAD tree; `PUSH244-AUDIT.md` PRESENT settled at snapshot, IN HEAD tree blob `969adc14fe16a4b5ddde33606afa03f8cf2e3a32`, its commit is HEAD; `PUSH243-AUDIT.md` PRESENT settled at snapshot, IN HEAD tree blob `192203aa1571c924199a40e53af67a86d5da92c0`, its commit is HEAD parent. Living-doc blobs UNCHANGED at HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS152-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS152 carried) | UNCHANGED |
| C3 | Remote equality at STATUS152 snapshot: `git ls-remote origin HEAD = 49b2ba07352a89f295970abaac9808fe93c69c1d` == local HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS152-AUDIT.md` C3) | Equality still holds at STATUS153 snapshot: `ls-remote origin HEAD = ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` == local HEAD full SHA `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` at snapshot 2026-12-12T08:14:11.393538+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0` (local == remote at snapshot; HEAD value changed, C1). Any later push (PUSH245 may land) is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS152-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE166 PRESENT at snapshot folds no photo; RELEASE165 PRESENT settled at snapshot folds no photo; HANGSYNTH140 PRESENT at snapshot folds no photo; HANGSYNTH139 PRESENT settled at snapshot folds no photo; STOCKSESS34 PRESENT settled at snapshot folds no photo; STOCKSESS33 PRESENT settled at snapshot folds no photo; PUSH245 ABSENT at snapshot supplies no photo; PUSH244 PRESENT settled at snapshot folds no photo; PUSH243 PRESENT settled at snapshot folds no photo; device gates remain blocked form as found there | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS152-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS152; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS152-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `7655522304` margin `+213602304` vs gate `7441920000`, start `7655522304` end `7655530496`, within-lane `+8192`; delta vs STATUS151 start `-5947392` (`STATUS152-AUDIT.md` C7) | STATUS153 live `7645155328` margin `+203235328` at 2026-12-12T08:14:11.393538+02:00 snapshot (inventory log; §Disk). STATUS152 `7655522304` / `213602304` start and `7655530496` / `213610496` end carried; delta `-10366976` vs STATUS152 start and `-10375168` vs STATUS152 end (start-vs-end form). End `7645011968` margin `+203091968`, within-lane `-143360`. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS152-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` identical to STATUS152 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS152 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE166 PRESENT at snapshot folds no flash GO; RELEASE165 PRESENT settled at snapshot folds no flash GO; HANGSYNTH140 PRESENT at snapshot folds no flash GO; HANGSYNTH139 PRESENT settled at snapshot folds no flash GO; STOCKSESS34 PRESENT settled at snapshot folds no flash GO; STOCKSESS33 PRESENT settled at snapshot folds no flash GO; PITGATE30 PRESENT settled at snapshot folds no flash GO (`Flash STOP unchanged:` there); PUSH245 ABSENT at snapshot supplies no flash GO; PUSH244 PRESENT settled at snapshot folds no flash GO; PUSH243 PRESENT settled at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS152-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` (no new bundle touches PHONE-READY, §Git); PHONEREADY31 PRESENT settled form supplies no U-gap reopening; RELEASE166 PRESENT at snapshot supplies no U-gap reopening; RELEASE165 PRESENT settled at snapshot supplies no U-gap reopening; HANGSYNTH140 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH139 PRESENT settled at snapshot supplies no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS152-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE166 PRESENT at snapshot supplies none; RELEASE165 PRESENT settled at snapshot folds none; HANGSYNTH140 PRESENT at snapshot supplies none; HANGSYNTH139 PRESENT settled at snapshot folds none; STOCKSESS34 PRESENT settled at snapshot supplies none; STOCKSESS33 PRESENT settled at snapshot folds none; PUSH245 ABSENT at snapshot supplies none; PUSH244 PRESENT settled at snapshot supplies none; PUSH243 PRESENT settled at snapshot supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE165-AUDIT.md` sibling snapshot-or-absent in STATUS152 was PRESENT at snapshot (`STATUS152-AUDIT.md` C11 form carried) | Gate verdict numbers same: `RELEASE166-AUDIT.md` PRESENT at snapshot (30572 B, 161 lines, script `scripts/test-release166.py` PRESENT 15977 B at snapshot, logs count 4, tmp ABSENT at snapshot, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there as found. RELEASE165 PRESENT settled at snapshot supplies none new. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS152-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS152 carried + live readlink this lane). No fetch verdict since STATUS152 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH139 lineage (`STATUS152-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH140-AUDIT.md` PRESENT at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE166 PRESENT at snapshot. RELEASE166 PRESENT at snapshot folds no chain flip; RELEASE165 PRESENT settled at snapshot folds no chain flip; HANGSYNTH140 PRESENT at snapshot folds no chain flip; HANGSYNTH139 PRESENT settled at snapshot folds no chain flip; STOCKSESS34 PRESENT settled at snapshot folds no chain flip; PITGATE30 PRESENT settled at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS152 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS152) stands; RELEASE166 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH140 PRESENT at snapshot
the same `PASS-L5` fact. RELEASE166 PRESENT at snapshot and
PITGATE30 PRESENT settled at snapshot fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS152 snapshot (2026-12-12T08:11:56.783038+02:00, HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d`):
`STATUS152-AUDIT.md` PRESENT settled at snapshot (55664 B; script PRESENT 16599 B, logs count 5, tmp absent;
absent from HEAD tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `7655522304` start / `7655530496` end there);
`RELEASE166-AUDIT.md` PRESENT at snapshot (30572 B; script PRESENT 15977 B, logs count 4, tmp absent at snapshot;
absent from HEAD tree; `PASS: 0 BLOCKED: 7` there; folds no gate flip);
`RELEASE165-AUDIT.md` PRESENT settled at snapshot (29475 B; script PRESENT 16162 B, logs count 6, tmp absent;
absent from HEAD tree; folds no gate flip);
`acpi/HANGSYNTH140-AUDIT.md` PRESENT at snapshot (49323 B; script ABSENT at snapshot, logs count 1, tmp PRESENT at snapshot;
absent from HEAD tree; folds no gate flip);
`acpi/HANGSYNTH139-AUDIT.md` PRESENT settled at snapshot (53152 B; script PRESENT 15370 B, logs count 6, tmp absent;
absent from HEAD tree; folds no gate flip);
`STOCKSESS34-AUDIT.md` PRESENT settled at snapshot (14860 B; script PRESENT 12171 B, logs count 6, tmp absent;
absent from HEAD tree; `SPEC-CURRENT` there; folds no gate flip);
`STOCKSESS33-AUDIT.md` PRESENT settled at snapshot (14610 B; script PRESENT 11186 B, logs count 6, tmp absent;
absent from HEAD tree; folds no gate flip);
`PUSH245-AUDIT.md` ABSENT at snapshot (script ABSENT at snapshot, logs count 2, tmp PRESENT at snapshot;
absent from HEAD tree; brief-expected start HEAD token `49b2ba07` — token form as found `49b2ba07` for PUSH245 start HEAD, parent at snapshot token `49b2ba07` matches; folds no gate flip);
`PUSH244-AUDIT.md` PRESENT settled at snapshot (4336 B; script PRESENT 10737 B, logs count 4, tmp absent;
IN HEAD tree blob `969adc14fe16a4b5ddde33606afa03f8cf2e3a32`, its commit is HEAD; was ABSENT at STATUS152 snapshot; folds no gate flip);
`PUSH243-AUDIT.md` PRESENT settled at snapshot (4428 B; script PRESENT 10750 B, logs count 4, tmp absent;
IN HEAD tree blob `192203aa1571c924199a40e53af67a86d5da92c0`, its commit is HEAD parent; folds no gate flip).
HEAD changed since STATUS152 snapshot (`49b2ba07352a89f295970abaac9808fe93c69c1d` -> `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`),
remote value changed with HEAD (remote `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` == local `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`, `0 0` at same HEAD),
and the disk value moved among STATUS152 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE166-PRESENT-at-snapshot folds none; RELEASE165-settled folds none; HANGSYNTH140-PRESENT-at-snapshot folds none; HANGSYNTH139-settled folds none;
STOCKSESS34-settled folds none;
STOCKSESS33-settled folds none;
PUSH245-ABSENT-at-snapshot supplies none;
PUSH244-settled folds none;
PUSH243-settled folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `ceb62d3`; HEADshort token `ceb62d36`; HEAD full
  `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` (inventory log), parent
  `49b2ba07352a89f295970abaac9808fe93c69c1d` (token `49b2ba07` — token form as found `49b2ba07`,
  short token `49b2ba0`, subject
  `work: push243 record, status150, release144, health170, assets157, tmpimage145`),
  whose parent is
  `43511cb63f493157bea60e95539d6c957073e8ad` (token `43511cb6`,
  short token `43511cb`, subject `work: push242 record, status149, release143, health169, assets156, tmpimage144`),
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
  HEAD subject (changed since STATUS152, quoted verbatim from `git log`):
  `work: push244 record, status151, release145, health171, assets158, tmpimage146`.
  Bundle = ASSETS158/HEALTH171/PUSH244/RELEASE145/STATUS151/TMPIMAGE146 audits + scripts (12 files changed, 2917 insertions(+))
  (inventory `show --stat`). `STATUS152-AUDIT.md` /
  `RELEASE166-AUDIT.md` /
  `RELEASE165-AUDIT.md` /
  `acpi/HANGSYNTH140-AUDIT.md` /
  `acpi/HANGSYNTH139-AUDIT.md` /
  `STOCKSESS34-AUDIT.md` /
  `STOCKSESS33-AUDIT.md` /
  `PUSH245-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the bundle (absent from HEAD tree), except PUSH244-AUDIT.md and PUSH243-AUDIT.md in HEAD tree as below.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS152 headline HEAD was `49b2ba07352a89f295970abaac9808fe93c69c1d`
  — HEAD changed since (C1 CHANGED, one commit: `ceb62d36`). Attribution:
  subjects quoted above and the 12-file bundles; PUSH245 audit absent at snapshot (successor recheck if its files land as a bundle — brief-expected start HEAD token `49b2ba07` for PUSH245, token form as found `49b2ba07`, parent at snapshot token `49b2ba07` matches).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `ls-remote origin HEAD = ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`
  == local HEAD full SHA `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED equality verdict at actual HEAD token `ceb62d36`;
  remote value changed with HEAD).
- STATUS152 sibling snapshot-or-absent PRESENT settled:
  `STATUS152-AUDIT.md` PRESENT at snapshot (55664 B, 527 lines; script `scripts/test-status152.py` PRESENT 16599 B at snapshot;
  `logs/phase-status152-*` count 5 at snapshot;
  `tmp/phase-status152` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7655522304` start / `7655530496` end there. Folds no gate flip.
- RELEASE166 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE166-AUDIT.md` PRESENT at snapshot (30572 B, 161 lines; script `scripts/test-release166.py` PRESENT 15977 B at snapshot;
  `logs/phase-release166-*` count 4 at snapshot;
  `tmp/phase-release166` ABSENT at snapshot; absent from HEAD
  tree at HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found. Folds no gate flip.
- RELEASE165 sibling snapshot-or-absent PRESENT settled carried:
  `RELEASE165-AUDIT.md` PRESENT at snapshot (29475 B, 157 lines; script `scripts/test-release165.py` PRESENT 16162 B at snapshot;
  `logs/phase-release165-*` count 6 at snapshot;
  `tmp/phase-release165` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`) — `PASS: 0 BLOCKED: 7` there as found. Folds no gate flip.
- HANGSYNTH140 sibling snapshot-or-absent PRESENT at snapshot:
  `acpi/HANGSYNTH140-AUDIT.md` PRESENT at snapshot (49323 B, 354 lines; script `scripts/test-hangsynth140.py` ABSENT at snapshot;
  `logs/phase-hangsynth140-*` count 1 at snapshot;
  `tmp/phase-hangsynth140` PRESENT at snapshot; absent from HEAD
  tree at HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`) — `READINESS-CHAIN: PASS-L5`, `Flash STOP unchanged:` there as found (in-flight at snapshot). Folds no gate flip.
- HANGSYNTH139 sibling snapshot-or-absent PRESENT settled carried:
  `acpi/HANGSYNTH139-AUDIT.md` PRESENT at snapshot (53152 B, 365 lines; script `scripts/test-hangsynth139.py` PRESENT 15370 B at snapshot;
  `logs/phase-hangsynth139-*` count 6 at snapshot;
  `tmp/phase-hangsynth139` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`) — `READINESS-CHAIN: PASS-L5`, `Flash STOP unchanged:` there as found. Folds no gate flip.
- STOCKSESS34 sibling snapshot-or-absent PRESENT settled:
  `STOCKSESS34-AUDIT.md` PRESENT at snapshot (14860 B, 192 lines; script `scripts/test-stocksess34.py` PRESENT 12171 B at snapshot;
  `logs/phase-stocksess34-*` count 6 at snapshot;
  `tmp/phase-stocksess34` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`) — `SPEC-CURRENT`, `STALE: 0`, `SLOT-ORDER-PROVEN` there as found. Folds no gate flip.
- STOCKSESS33 sibling snapshot-or-absent PRESENT settled carried:
  `STOCKSESS33-AUDIT.md` PRESENT at snapshot (14610 B, 188 lines; script `scripts/test-stocksess33.py` PRESENT 11186 B at snapshot;
  `logs/phase-stocksess33-*` count 6 at snapshot;
  `tmp/phase-stocksess33` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`) — `SPEC-CURRENT` there as found. Folds no gate flip.
- STOCKREADY36 sibling snapshot-or-absent PRESENT settled carried:
  `STOCKREADY36-AUDIT.md` PRESENT at snapshot (11127 B, 153 lines; script `scripts/test-stockready36.py` PRESENT 9582 B at snapshot;
  `logs/phase-stockready36-*` count 6 at snapshot;
  `tmp/phase-stockready36` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`) — `RUNBOOK-CURRENT`, `SLOT-ORDER-PROVEN` there as found. Folds no gate flip.
- PUSH245 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH245-AUDIT.md` ABSENT at snapshot (script `scripts/test-push245.py` ABSENT at snapshot;
  `logs/phase-push245-*` count 2 at snapshot;
  `tmp/phase-push245` PRESENT at snapshot; absent from HEAD
  tree at HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`) — brief-expected start HEAD token `49b2ba07` expected for PUSH245 (brief, token form as found `49b2ba07`, brief-expected full `49b2ba07352a89f295970abaac9808fe93c69c1d`), parent at snapshot `49b2ba07352a89f295970abaac9808fe93c69c1d` (token `49b2ba07`) matches, HEAD at snapshot `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` (token `ceb62d36`) is its successor commit; successor recheck, not folded beyond snapshot. Supplies no gate flip.
- PUSH244 sibling snapshot-or-absent PRESENT settled:
  `PUSH244-AUDIT.md` PRESENT at snapshot (4336 B, 50 lines; script `scripts/test-push244.py` PRESENT 10737 B at snapshot;
  `logs/phase-push244-*` count 4 at snapshot;
  `tmp/phase-push244` ABSENT at snapshot = lane cleaned; IN HEAD
  tree at HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` blob `969adc14fe16a4b5ddde33606afa03f8cf2e3a32`, its commit is HEAD) — was ABSENT at STATUS152 snapshot, now settled present in HEAD tree. Folds no gate flip.
- PUSH243 sibling snapshot-or-absent PRESENT settled:
  `PUSH243-AUDIT.md` PRESENT at snapshot (4428 B, 50 lines; script `scripts/test-push243.py` PRESENT 10750 B at snapshot;
  `logs/phase-push243-*` count 4 at snapshot;
  `tmp/phase-push243` ABSENT at snapshot = lane cleaned; IN HEAD
  tree at HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` blob `192203aa1571c924199a40e53af67a86d5da92c0`, its commit is HEAD parent `49b2ba07352a89f295970abaac9808fe93c69c1d`) — carried settled form; `PUSH242-AUDIT.md` IN HEAD tree blob `a2b2d723214d5e971c6bff00fad89f9f55bbaacf`, its commit is HEAD grandparent. Folds no gate flip.
- PITGATE30 sibling snapshot-or-absent PRESENT settled carried:
  `PITGATE30-AUDIT.md` PRESENT at snapshot (8782 B, 177 lines; script `scripts/test-pitgate30.py` PRESENT 7672 B at snapshot;
  `logs/phase-pitgate30-*` count 6 at snapshot;
  `tmp/phase-pitgate30` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`) — `Flash STOP unchanged:`, `BOOT-SIZE-NOT-FOUND`, dump `size=389` there as found. Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS152). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS152). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS152 HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS152 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS152. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS152 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found)):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS29/DEVSESS28 lanes, no photo landed. `PHOTO-CURRENT` form
   (token form as found `49b2ba0` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE166 PRESENT at snapshot folds no photo; RELEASE165 PRESENT settled at snapshot folds no photo; HANGSYNTH140 PRESENT at snapshot folds no photo; HANGSYNTH139 PRESENT settled at snapshot folds no photo; STOCKSESS34 PRESENT settled at snapshot folds no photo; STOCKSESS33 PRESENT settled at snapshot folds no photo; PITGATE30 PRESENT settled at snapshot folds no photo; PUSH245 ABSENT at snapshot supplies no photo; PUSH244 PRESENT settled at snapshot folds no photo; PUSH243 PRESENT settled at snapshot folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE166-PRESENT-at-snapshot/
   RELEASE165-settled/HANGSYNTH140-PRESENT-at-snapshot/HANGSYNTH139-settled/STOCKSESS34-settled/STOCKSESS33-settled/PUSH245-ABSENT-at-snapshot/PUSH244-settled/PUSH243-settled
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
   PITGATE30 PRESENT settled at snapshot folds no supply change; RELEASE166 PRESENT at snapshot folds no supply change; RELEASE165 PRESENT settled at snapshot folds no supply change; HANGSYNTH140 PRESENT at snapshot folds no supply change; HANGSYNTH139 PRESENT settled at snapshot folds no supply change; STOCKSESS34 PRESENT settled at snapshot folds no supply change; STOCKSESS33 PRESENT settled at snapshot folds no supply change.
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
presence does not satisfy a real-dir link. STATUS152 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS153 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS152 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS152 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH140-AUDIT.md` PRESENT at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE166 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS152,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH140 PRESENT at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE166 PRESENT at snapshot, carried). RELEASE166 PRESENT at snapshot and PITGATE30 PRESENT settled at snapshot fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS152 live `7655522304`, margin `+213602304`;
  STATUS152 end `7655530496`, margin `+213610496`;
  STATUS151 live `7661469696`, margin `+219549696`;
  STATUS151 end `7661412352`, margin `+219492352`;
  gate `7441920000`.
  delta STATUS153-start vs STATUS152-start `-10366976`, STATUS153-start vs STATUS152-end `-10375168`, STATUS153-end vs STATUS152-start `-10510336`, STATUS153-end vs STATUS152-end `-10518528`, STATUS153 within-lane end-vs-start `-143360`, STATUS152 within-lane end-vs-start `+8192`, STATUS151 within-lane end-vs-start `-57344`.
  (older carried values via STATUS152 §Disk, not re-counted here.)
- Live at STATUS153 inventory start: `DF_FREE 7645155328`, margin
  `+203235328` vs gate `7441920000` at 2026-12-12T08:14:11.393538+02:00
  snapshot (inventory log). Trend vs STATUS152 start:
  `7645155328-7655522304=-10366976` free (delta token `-10366976`).
  Second snapshot at inventory end: `7645011968`, margin `+203091968`
  at 2026-12-12T08:14:12.414595+02:00,
  delta vs start `-143360` (volatile within-lane, concurrent lanes),
  delta vs STATUS152 start `-10510336`, delta vs STATUS152 end `-10518528`,
  start delta vs STATUS152 end `-10375168`. STATUS152 within-lane carried:
  end vs start `+8192`. Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS153
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS152→153 delta `-10366976` folds no growth claim;
  re-measure live before any build.
- RELEASE166-PRESENT-at-snapshot/RELEASE165-settled/HANGSYNTH140-PRESENT-at-snapshot/HANGSYNTH139-settled/STOCKSESS34-settled/STOCKSESS33-settled at snapshot, PUSH245-ABSENT-at-snapshot/PUSH244-settled siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed in window (HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d` -> `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` since STATUS152),
  bundle is the 12-file push244 record bundle, no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS153 snapshot
  2026-12-12T08:14:11.393538+02:00 remaining-hours note (measured at
  snapshot inventory trio line): LIVE remaining
  `12.21` h to the fd10 20:26 crossing (`12:12` remaining, 43944 s),
  `12.21` h to the pack10 20:26 crossing (`12:12` remaining, 43958 s),
  `13.71` h to the 21:56 crossing (`13:42` remaining, 49359 s)
  today 2026-12-12 (+02:00). STATUS152 carried remaining tokens:
  `12.24` / `12.25` / `13.75` / `12:14` / `13:44` / `44080` / `44094` / `49495`. STATUS151 carried remaining tokens:
  `12.29` / `13.79` / `12:17` / `13:47` / `44230` / `44244` / `49645`. No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE166 PRESENT at snapshot / RELEASE165 PRESENT settled at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE166-AUDIT.md` PRESENT at snapshot (30572 B, 161 lines, script `scripts/test-release166.py` PRESENT 15977 B at snapshot, logs count 4, tmp ABSENT at snapshot, absent from HEAD tree;
gate as found there, no gate flip; RELEASE165 PRESENT settled at snapshot supplies none new).
`RELEASE165-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 29475 B, script `scripts/test-release165.py` PRESENT 16162 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none. Carried `RELEASE164-AUDIT.md` PRESENT settled form folds none.
`acpi/HANGSYNTH140-AUDIT.md` PRESENT at snapshot (script ABSENT at snapshot, logs count 1, tmp PRESENT at snapshot, absent from HEAD tree) folds none.
`acpi/HANGSYNTH139-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 53152 B, script `scripts/test-hangsynth139.py` PRESENT 15370 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`STOCKSESS34-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 14860 B, script `scripts/test-stocksess34.py` PRESENT 12171 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`STOCKSESS33-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 14610 B, script `scripts/test-stocksess33.py` PRESENT 11186 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PITGATE30-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 8782 B, script `scripts/test-pitgate30.py` PRESENT 7672 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PUSH245-AUDIT.md` ABSENT at snapshot (script `scripts/test-push245.py` ABSENT at snapshot, logs count 2, tmp PRESENT at snapshot, absent from HEAD tree) folds none.
`PUSH244-AUDIT.md` PRESENT settled at snapshot (script `scripts/test-push244.py` PRESENT 10737 B at snapshot, logs count 4, tmp ABSENT at snapshot, IN HEAD tree blob `969adc14fe16a4b5ddde33606afa03f8cf2e3a32`, its commit is HEAD) folds none.
`PUSH243-AUDIT.md` PRESENT settled at snapshot (script `scripts/test-push243.py` PRESENT 10750 B at snapshot, logs count 4, tmp ABSENT at snapshot, IN HEAD tree blob `192203aa1571c924199a40e53af67a86d5da92c0`, its commit is HEAD parent) folds none.
`STATUS152-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 55664 B, script PRESENT 16599 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
Neither HEAD (`ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`, subject quoted C1, changed since STATUS152) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE166 PRESENT at snapshot nor RELEASE165 PRESENT settled at snapshot nor
HANGSYNTH140 PRESENT at snapshot nor HANGSYNTH139 PRESENT settled at snapshot nor
STOCKSESS34 PRESENT settled at snapshot nor
STOCKSESS33 PRESENT settled at snapshot nor
PITGATE30 PRESENT settled at snapshot nor
PUSH245 ABSENT at snapshot nor PUSH244 PRESENT settled at snapshot nor PUSH243 PRESENT settled at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status153.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `ceb62d36` + short token `ceb62d3`
  + full SHA `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` as found, brief-expected HEAD token `49b2ba07` + parent token `49b2ba07` — token form as found `49b2ba07` — + short token `49b2ba0` (token form as found `49b2ba07`) + full SHA
  `49b2ba07352a89f295970abaac9808fe93c69c1d`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot token
  (`ls-remote origin HEAD = ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` == HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`, `0 0`, equality verdict unchanged),
  disk tokens `7645155328` / `203235328` / `7645011968` / `203091968` / `7655522304` / `213602304` / `7655530496` / `213610496` / `-10366976` / `-10375168` / `-10510336` / `-10518528` / `-143360` / `+8192` / `7661469696` / `219549696` / `7661412352` / `219492352` / `7441920000` / `8111595520` / `8804466688`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `12.21` / `13.71` / `12:12` / `13:42` / `43944` / `43958` / `49359` / `12.24` / `12.25` / `13.75` / `12:14` / `13:44` / `44080` / `44094` / `49495`,
  snapshot time `2026-12-12T08:14:11.393538+02:00` / `2026-12-12T08:14:12.414595+02:00` / `2026-12-12T08:11:56.783038+02:00` / `2026-12-12T08:11:57.668142+02:00`), named-source tokens per
  source file (STATUS152, RELEASE166, RELEASE165 settled, HANGSYNTH139 settled, STOCKSESS34 settled, STOCKSESS33 settled, STOCKREADY36 settled, PUSH242 settled, PUSH243 settled, PUSH244 settled, PITGATE30 settled, STOCK-READY,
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
- Seed `--seed`: copies this audit to `tmp/phase-status153/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status153.py` rc0
  `RESULT PASS` (`logs/phase-status153-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status153.py --seed` rc1
  FAIL on flipped token (`logs/phase-status153-seed.log`).
- Cleanup: `tmp/phase-status153/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status153-pass-postclean.log`,
  `logs/phase-status153-cleanup.log`).
