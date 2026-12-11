# STATUS9-AUDIT — status delta since STATUS8 (report only)

Lane STATUS9. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits +
live df/listdir/stat tokens). Scratch ONLY `tmp/phase-status9/` (seed
copy, removed at end, verified absent). Git read-only (`rev-parse` /
`ls-remote` / `tag`) only. Logs: `logs/phase-status9-*.log`.
Harness: `scripts/test-status9.py`.

Inventory snapshot `logs/phase-status9-inventory.log`, snapshot
2026-12-12T01:36:59+02:00 this lane. Values are that snapshot, not a
live claim after it; concurrent sibling lanes moved disk (heavy
FD12BUILD canonical build in flight per lane prompt) and HEAD moved
since STATUS8 (`PUSH82-AUDIT.md` PRESENT, HEAD `61f97bd` parent
`8cd976b6dcdb02047c42cb3d1fbf5422646d4262`). `FD12BUILD-AUDIT.md`
ABSENT at snapshot (state only, §Build-chain); `PUSH83-AUDIT.md`
ABSENT at snapshot (state only).

CLAIMS: 13
CHANGED: 3
UNCHANGED: 10

## Delta table (STATUS8 claim → current evidence token → verdict)

| # | STATUS8 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `d3881cf`, full `d3881cfd61eace21e6a2bb939c3215f6222a7639` (`STATUS8-AUDIT.md` C1) | HEAD short `61f97bd`, full `61f97bdb203a8fbcf61cbb2268f463f811d12f4b` (inventory log; parent `8cd976b6dcdb02047c42cb3d1fbf5422646d4262` PUSH82 commit, subject `work: shafix36/37 harness fixes, tmpimage5 census, push82 record`) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS8-AUDIT.md` C2) | `git tag -l 'v*' = v0.1.0-alpha`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS8/RELEASE8 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS8-AUDIT.md` C3) | `git ls-remote origin HEAD = 61f97bdb203a8fbcf61cbb2268f463f811d12f4b HEAD` == local HEAD at snapshot (inventory log) | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS8-AUDIT.md` C4) | Still outstanding in named sources read: HANGSYNTH11 residuals unchanged, rank-1 unmodelled photo text; no photo/device evidence in R09FD4 (host build only, `NOT a fix`), GUIDE34, or PUSH82 | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS8-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS8/HANGSYNTH10; PUSH82 commit is an 8-file docs bundle, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS8-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` lexists=True islink=True exists=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot (inventory log) | UNCHANGED |
| C7 | Live disk `8071659520` margin `+629739520` vs gate `7441920000` (`STATUS8-AUDIT.md` C7 final) | STATUS9 live `8612597760` margin `+1170677760` at 01:36:59 snapshot (inventory log; §Disk) | CHANGED |
| C8 | Flash gates GUIDE31 STOCK-READY A-9/A-10 GATED (`1517568`) (`STATUS8-AUDIT.md` C8) | No contradicting evidence in named sources read; GUIDE34 is a living-docs drift fix only, folds no flash-gate verdict; R09FD4 adds BOOT-size note only (img `1564672` B > `1533952` B boot10 token → OVERSIZE FLAG, flash requires pit-parse BOOT size ≥ img) | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS8-AUDIT.md` C9) | No contradicting evidence in named sources read; GUIDE34/R09FD4 fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS8-AUDIT.md` C10) | Still absent in named sources read: no G1–G3 closure recorded in STATUS8, HANGSYNTH11, GUIDE34, or R09FD4 (scope: FD build/pack, no FLASHDRY verdict) | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha` (`STATUS8-AUDIT.md` C11) | Same counts carried (RELEASE8 via HANGSYNTH11): `PASS: 0 BLOCKED: 7`, `CHANGED: 0` / `UNCHANGED: 7`; tag still `v0.1.0-alpha` only; PUSH82 committed RELEASE8 pair, changed no gate verdict | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS8-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS8/HANGSYNTH11 carried + live readlink this lane); R09FD4 used MODE-A symlink feed, no fetch, `FETCH_ATTEMPT=0` carried. No fetch verdict since STATUS8 | UNCHANGED |
| C13 | Chain `READINESS-CHAIN: BLOCKED-L4`: L4 R09 retry ABSENT-build, no r09rev img, `R09FD4-AUDIT.md` ABSENT at STATUS8 snapshots (`STATUS8-AUDIT.md` C13/chain) | L4 PRESENT-BUILD: `R09FD4-AUDIT.md` PRESENT PASS rc0, FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` (3145728 B), descriptor count 87 both methods, img `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal to built FD; live lexists=True size=1564672 at snapshot (listdir+stat only, no hash this lane — audit carries sha). L5 pending FD12BUILD: `FD12BUILD-AUDIT.md` ABSENT, `Mu-a71-boot12-fd12.img` ABSENT (`boot12-fd12-absent`) at snapshot | CHANGED |

Chain delta: L4 flipped ABSENT-build → PRESENT-BUILD (r09rev, R09FD4
PASS). L5 still pending: heavy canonical FD12BUILD in flight per lane
prompt, no audit/img at snapshot — state only, no L5 verdict folded.
HANGSYNTH11 (`READINESS-CHAIN: BLOCKED-L4` at its 01:34:59 snapshot,
R09FD4 then ABSENT) is superseded on L4 by the landed R09FD4 PASS;
its other carried counts (residuals, tree, registry) unchanged.

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `61f97bd`; HEAD full
  `61f97bdb203a8fbcf61cbb2268f463f811d12f4b` (inventory log), parent
  `8cd976b6dcdb02047c42cb3d1fbf5422646d4262` (PUSH82 commit), subject
  `work: shafix36/37 harness fixes, tmpimage5 census, push82 record`.
  STATUS8 headline HEAD was `d3881cfd61eace21e6a2bb939c3215f6222a7639`
  (PUSH81); its post-snapshot note already saw `8cd976b6…`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote match at snapshot: `git ls-remote origin HEAD` ==
  local HEAD full SHA (inventory log).
- Sibling snapshot states (snapshot 01:36:59):
  `STATUS8-AUDIT.md` PRESENT — `CLAIMS: 12`, `CHANGED: 2`,
  `UNCHANGED: 10`, `READINESS-CHAIN: BLOCKED-L4`.
  `R09FD4-AUDIT.md` PRESENT — BUILD PASS rc0, FD
  `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`
  3145728 B, descriptor count 87, img
  `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`
  1564672 B, embedded byte-equal.
  `GUIDE34-AUDIT.md` PRESENT — GUIDE33 drift D1–D5 fix in living docs
  only; mid-lane R09FD4 landing noted, no PASS folded there.
  `acpi/HANGSYNTH11-AUDIT.md` PRESENT — `READINESS-CHAIN: BLOCKED-L4`
  at its snapshot (pre-R09FD4-landing), `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`.
  `FD12BUILD-AUDIT.md` ABSENT at snapshot (heavy canonical build in
  flight per lane prompt — state only, no verdict folded).
  `PUSH82-AUDIT.md` PRESENT — commit
  `8cd976b6dcdb02047c42cb3d1fbf5422646d4262`, parent `d3881cfd…`,
  8-file bundle, remote==HEAD then.
  `PUSH83-AUDIT.md` ABSENT at snapshot (state only).
  `FD12SPEC4-AUDIT.md` PRESENT.

## Device

- Photo still outstanding (C4). HANGSYNTH11: `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`,
  `LIVE-RESIDUALS-V11: 4`, `TREE-LEAVES: 14` unchanged; boot-cause
  effect NONE on every delta row. No device boot claimed this lane;
  R09FD4 is a host B1-split asset only (`NOT a fix`, no device evidence).

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS8 carried
`READINESS-CHAIN: BLOCKED-L4` with L1-L3 present via symlink and
L4/L5 absent; STATUS9 live tokens agree on L1-L3 and flip L4.
No fetch in R09FD4/GUIDE34/PUSH82; this lane ran no build. The
in-flight heavy FD12BUILD had produced no `FD12BUILD-AUDIT.md` and
no `Mu-a71-boot12-fd12.img` at snapshot — token only, no pass folded,
`out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: lexists=True islink=True exists=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS: FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods, Heap 2/1; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). `out/` img names (14, listdir only, +r09rev vs STATUS8 13): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`. BOOT oversize flag noted in R09FD4 (1564672 > 1533952) |
| L5 FD12 build | `CHAIN-BUILD=ABSENT` (pending FD12BUILD) | `FD12BUILD-AUDIT.md` ABSENT at snapshot (heavy canonical build in flight, state only); `Mu-a71-boot12-fd12.img` ABSENT (`boot12-fd12-absent`); `PASS: 0 BLOCKED: 7` carried; no FD12 build log/sha in named sources read |

Chain state: L4 PRESENT-BUILD (r09rev), L5 pending FD12BUILD — i.e.
`READINESS-CHAIN: BLOCKED-L5` successor state to STATUS8
`READINESS-CHAIN: BLOCKED-L4`: L1 symlink follow, L2 GenFw PRESENT
(335784 B), L3 reachable via symlink, L4 closed by R09FD4 PASS
(FD `36a8fc07…333fa` desc 87 + img `10cd638f…90dd0d` byte-equal),
blocked next at L5 (FD12BUILD in flight, absent at snapshot).

## Disk

- Carried tokens: STATUS8 first `8097189888`, final `8071659520`
  margin `+629739520`; STATUS7 final `9005957120` margin `+1564037120`.
- Live at STATUS9 inventory: `DF_FREE 8612597760`, margin
  `+1170677760` vs gate `7441920000` at 01:36:59 snapshot
  (inventory log). Volatile across concurrent lanes (in-flight heavy
  FD12BUILD); no STATUS9 consumption claimed, no gate verdict rested
  on a single reading.

## Release gates (carried, RELEASE8 via HANGSYNTH11)

`RELEASE8-AUDIT.md` (per HANGSYNTH11): `PASS: 0 BLOCKED: 7`,
`CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, chain
`READINESS-CHAIN: BLOCKED-L4` at its snapshot. PUSH82 committed the
RELEASE8 pair (8-file bundle) with no gate verdict change. No tag
created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status9.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `61f97bd` + full SHA as found, parent
  `8cd976b6` + full SHA, STATUS8 HEAD `d3881cfd` + full SHA carried,
  tag target full, `v0.2.0-alpha-absent`, delta counts `CLAIMS: 13` /
  `CHANGED: 3` / `UNCHANGED: 10`, disk tokens `8071659520` /
  `629739520` / `8612597760` / `1170677760` / `7441920000`, feed tokens
  `mu_basecore-8f10084c` lexists / `mu_basecore-89034cbb`, readlink
  target token `readlink=mu_basecore-89034cbb`, feeds count 2,
  `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS`, FEEDRESTORE7 verdict +
  `SYMLINK_CREATED=1` + board sha `e2485a67…`, GENFW3 verdict +
  `GENFW_SIZE=335784` + `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` + `GENFDS-IN-FOUND=PRESENT`,
  `CHAIN-L4=PRESENT-BUILD`, `CHAIN-BUILD=ABSENT`,
  `READINESS-CHAIN: BLOCKED-L5` + carried `READINESS-CHAIN: BLOCKED-L4`,
  R09 tokens FD `36a8fc07` + full sha, img `10cd638f` + full sha,
  `1564672`, descriptor count 87, byte-equal token, `boot12-fd12-absent`,
  `FD12BUILD-AUDIT.md` ABSENT, `PASS: 0 BLOCKED: 7`, sibling snapshot
  tokens incl. `R09FD4-AUDIT.md` PRESENT + `GUIDE34-AUDIT.md` PRESENT +
  `acpi/HANGSYNTH11-AUDIT.md` PRESENT + `PUSH83-AUDIT.md` ABSENT),
  named-source tokens per source file above, and the ≤200KB size guard
  per named source (oversize ⇒ size recorded + skip-with-token, token
  check skipped). Live: feeds listdir/readlink + GenFw-via-expected
  lexists/size + GenFds sizes asserted; r09rev lexists/size asserted
  (listdir+stat, no hash); df and boot12-fd12 img printed
  snapshot-only, not asserted (volatile heavy FD12BUILD in flight).
- Seed `--seed`: copies this audit to `tmp/phase-status9/seed-audit.md`,
  flips img token `10cd638f` -> `10cd638X` (all occurrences in the copy);
  seeded verify must FAIL rc1; production audit untouched; seed copy
  self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status9/` removed at lane end, verified absent.
  Logs: `logs/phase-status9-*.log`.
  Deliverables only: `STATUS9-AUDIT.md`, `scripts/test-status9.py`,
  `logs/phase-status9-*.log`.
