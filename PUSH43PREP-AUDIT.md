# PUSH43PREP-AUDIT — uncommitted-file inventory + push-batching plan since ca593b0

Host-only, read-only git (`git status --porcelain`, `git log --oneline -3`,
`git ls-remote origin HEAD`, `git show`/`git diff` reads). No add/commit/push.
Scratch only `tmp/phase-push43prep/` (deleted at end). This lane's own
deliverables (`PUSH43PREP-AUDIT.md`, `scripts/test-push43prep.py`,
`logs/phase-push43prep-*.log`) were created after the snapshot and are not
in the inventory table (same convention as PUSH42-AUDIT).

## Snapshot (race note — read first)

| Fact | Value |
|---|---|
| Snapshot time | `2026-12-11T23:32:17+02:00` |
| HEAD | `c82cfe4dcfdb2c6bb8eb3d87f67b4bafe72e280f` |
| ls-remote origin HEAD | `c82cfe4dcfdb2c6bb8eb3d87f67b4bafe72e280f	HEAD` |
| HEAD == remote at snapshot | yes |
| Status total (remaining) | 38 (8 modified, 30 untracked) |

```
c82cfe4 work: stage-drivers merged8 candidate (7b45ef9c), harness sha fixes batch, README v4, hang synthesis v2, surya clone negative, push42 record
6488def work: image-attributes inert proof, surya RTC records negative, push41 record
ca593b0 work: bisect pristine branch, DxeMain EFI_ERROR 0/5, harness sweep 117/187, push40 record
```

RACE (two landings during prep): spawn context said PUSH42 in-flight since
`ca593b0`. PUSH42 landed+pushed at `6488defa...` (6 whitelist files:
`PUSH41-AUDIT.md`, `acpi/IMGATTR-AUDIT.md`, `acpi/RTCSURYA-AUDIT.md`, `scripts/test-imgattr.py`, `scripts/test-push41.py`, `scripts/test-rtcsurya.py`) before prep snapshot 1, and PUSH43
itself landed+pushed at `c82cfe4dcfdb...` during prep (17 files:
`DSDTFIX-AUDIT.md`, `PUSH42-AUDIT.md`, `README.md`, `README4-AUDIT.md`, `SHAFIX1-AUDIT.md`, `SHAFIX2-AUDIT.md`, `acpi/HANGSYNTH2-AUDIT.md`, `acpi/SURYACLONE-AUDIT.md`, `scripts/stage-drivers.py`, `scripts/test-audint.py`, `scripts/test-boot11.py`, `scripts/test-dsdtfix.py`, `scripts/test-fd11iasl.py`, `scripts/test-hangsynth2.py`, `scripts/test-push42.py`, `scripts/test-readme4.py`, `scripts/test-suryaclone.py`), implementing the planned
harness-fix batch (stage-drivers `7b45ef9c...` committed) plus README4,
HANGSYNTH2, SURYACLONE and the PUSH42 record. Sibling lanes kept landing
files throughout (status changed under prep: RTCUEFI/HANDLEDB/GUIDE7/
FLASHREADY2/SHAFIX4 files appeared; test-pilpgmrecover edited). The table
below is the remaining-files snapshot at the time above only. NEXT PUSH
LANE MUST RE-RUN `git status --porcelain` FRESH before staging and
re-classify any delta; never stage from this table alone.

Counts: `candidate=16 active=20 excluded_e=2 forbidden_d=0 push42_whitelist_in_status=0 total=38`
Candidate bytes total: 184592.

Classes: (a) PUSH42-whitelist skip/laded — 0 in status (landed at `6488defa`).
(b) next-push candidate (completed-lane deliverable). (c) active-lane held.
(d) forbidden (`config/a71.env`, `vendor/**`, `out/**`, `tmp/**`, `logs/**`) — 0 in status.
(e) pre-existing modified excluded (`scripts/fd-build-windows9.sh`,
`scripts/test-winpe-image.py` — both verified present in status).

## Inventory (every remaining status entry at snapshot)

| # | File | Status | Bytes | Class | Lane / note |
|---|---|---|---|---|---|
| 1 | TEST-GUIDE.md | M | 35050 | c | GUIDE7 parent-listed active; hold |
| 2 | acpi/ASSERTSCAN-AUDIT.md | M | 18361 | b | ASSERTSCAN2 rerank done (scratch gone, PASS) |
| 3 | scripts/fd-build-windows9.sh | M | 13411 | e | pre-existing modified excluded |
| 4 | scripts/test-amssrecover.py | M | 9831 | c | SHAFIX3 edit (parent-listed active); hold |
| 5 | scripts/test-pilextrecover.py | M | 14380 | c | appeared mid-prep; scratch present; hold |
| 6 | scripts/test-push18.py | M | 7557 | c | modified mid-prep (sibling lane); hold |
| 7 | scripts/test-push19.py | M | 7627 | c | modified mid-prep (sibling lane); hold |
| 8 | scripts/test-winpe-image.py | M | 13511 | e | pre-existing modified excluded |
| 9 | FD11BUILD-AUDIT.md | ?? | 6952 | b | FD11BUILD |
| 10 | FLASHREADY2-AUDIT.md | ?? | 5741 | c | appeared mid-prep; hold, re-confirm |
| 11 | GUIDE7-AUDIT.md | ?? | 23317 | c | GUIDE7 parent-listed active; hold |
| 12 | PILPGMRECOVER-AUDIT.md | ?? | 8149 | c | lane resumed mid-prep (scratch back, test edited); hold pair |
| 13 | PRODREHEARSE-AUDIT.md | ?? | 9440 | b | PRODREHEARSE |
| 14 | PUSH43-AUDIT.md | ?? | 5196 | b | PUSH43 record (next-push deliverable) |
| 15 | SCRIPTDIFF-AUDIT.md | ?? | 11544 | b | SCRIPTDIFF |
| 16 | SHAFIX3-AUDIT.md | ?? | 5761 | c | SHAFIX3 active (parent-listed); hold |
| 17 | SHAFIX4-AUDIT.md | ?? | 4901 | c | appeared mid-prep; hold, re-confirm |
| 18 | acpi/AUDSTACK-AUDIT.md | ?? | 10719 | b | AUDSTACK (test held by SHAFIX3) |
| 19 | acpi/BDSWIN-AUDIT.md | ?? | 20811 | b | BDSWIN |
| 20 | acpi/HANDLEDB-AUDIT.md | ?? | 10147 | c | HANDLEDB parent-listed active; hold |
| 21 | acpi/PAGETBL-AUDIT.md | ?? | 12634 | b | PAGETBL |
| 22 | acpi/RTCUEFI-AUDIT.md | ?? | 10390 | c | RTCUEFI parent-listed active; hold |
| 23 | acpi/SECASSERT-AUDIT.md | ?? | 47183 | c | SECASSERT parent-listed active, landed mid-prep; hold |
| 24 | patches/fd11-defaults.patch | ?? | 7241 | b | FD11BUILD |
| 25 | patches/stage-drivers-audstack.patch | ?? | 2621 | b | AUDSTACK |
| 26 | scripts/test-audstack.py | ?? | 10232 | c | SHAFIX3-edited AUDSTACK test; hold |
| 27 | scripts/test-bdswin.py | ?? | 22395 | b | BDSWIN |
| 28 | scripts/test-fd11build.py | ?? | 12603 | b | FD11BUILD |
| 29 | scripts/test-flashready2.py | ?? | 9347 | c | appeared mid-prep; hold |
| 30 | scripts/test-guide7.py | ?? | 4076 | c | GUIDE7 parent-listed active; hold |
| 31 | scripts/test-handledb.py | ?? | 14132 | c | HANDLEDB parent-listed active; hold |
| 32 | scripts/test-pagetbl.py | ?? | 13418 | b | PAGETBL |
| 33 | scripts/test-pilpgmrecover.py | ?? | 13266 | c | edited mid-prep (size changed); hold pair |
| 34 | scripts/test-prodreh.py | ?? | 13330 | b | PRODREHEARSE |
| 35 | scripts/test-push43.py | ?? | 8334 | b | PUSH43 harness (next-push deliverable) |
| 36 | scripts/test-rtc513uefi.py | ?? | 15086 | c | RTCUEFI parent-listed active; hold |
| 37 | scripts/test-scriptdiff.py | ?? | 8993 | b | SCRIPTDIFF |
| 38 | scripts/test-secassert.py | ?? | 16200 | c | SECASSERT parent-listed active, landed mid-prep; hold |

Row count check: b=16 + c=20 + e=2 = 38 == status lines.

Notes: `scripts/test-audstack.py` held (c) (SHAFIX3-edited); its pair audit +
patch are candidates and land without the test. PILPGMRECOVER pair held (c):
scratch present at snapshot and test edited mid-prep, contradicting its
audit's cleanup claim. FLASHREADY2/SHAFIX4 appeared mid-prep with no
parent-lane completion signal — held (c) pending re-confirmation.

## Active-lane existence snapshot (c-class lanes named at spawn)

| Lane | Audit | Test(s) | Scratch dir |
|---|---|---|---|
| SECASSERT | PRESENT | PRESENT | absent |
| HANDLEDB | PRESENT | PRESENT | absent |
| SHAFIX3 | PRESENT | PRESENT+PRESENT | absent |
| README4 | PRESENT | PRESENT | absent |
| RTCUEFI | PRESENT | PRESENT | absent |
| GUIDE7 | PRESENT | PRESENT | absent |
| HANGSYNTH2 | PRESENT | PRESENT | absent |

Verdicts: SECASSERT/HANDLEDB/RTCUEFI/GUIDE7 landed files mid-prep, still
held (c). SHAFIX3 held (c) per spawn list.
README4 + HANGSYNTH2 landed in PUSH43 (`c82cfe4dcfdb...`) — done, absent
from status. GUIDE7 test file is `scripts/test-guide7.py`; RTCUEFI test
file is `scripts/test-rtc513uefi.py`.

## Batch plan for next push (<=10 files per commit, 2 commits)

Batch 1 (7 files, 100959 B): `acpi/ASSERTSCAN-AUDIT.md`, `acpi/AUDSTACK-AUDIT.md`, `patches/stage-drivers-audstack.patch`, `acpi/BDSWIN-AUDIT.md`, `scripts/test-bdswin.py`, `acpi/PAGETBL-AUDIT.md`, `scripts/test-pagetbl.py`
Batch 2 (9 files, 83633 B): `FD11BUILD-AUDIT.md`, `patches/fd11-defaults.patch`, `scripts/test-fd11build.py`, `PRODREHEARSE-AUDIT.md`, `scripts/test-prodreh.py`, `SCRIPTDIFF-AUDIT.md`, `scripts/test-scriptdiff.py`, `PUSH43-AUDIT.md`, `scripts/test-push43.py`

- Batch 1 audit batch A — `work: acpi audit batch, assert rerank, audstack/bdswin/pagetbl audits+harnesses (test-audstack held SHAFIX3)`
- Batch 2 audit batch B — `work: fd11build/prodreh/scriptdiff audits+harnesses+patches, push43 record`

Held from all batches: every (c) and (e) row. Stage by explicit path list
only (never `-A`), re-run status fresh first (race note above).

## Pin-update spec (stage-drivers sha pins)

- Working-tree sha256 now: `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`.
- HEAD blob sha256 (`git show HEAD:scripts/stage-drivers.py`): `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  (DSDTFIX committed by PUSH43). Parent `6488defa...` blob: `db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831`.
- Rule: working-tree asserts pin the live sha; `git show <commit>:` blob
  asserts pin that commit's blob. A harness for a commit >= PUSH43 asserts
  `7b45ef9cee6b...` against `git show HEAD:`/its COMMIT and
  `db6c118eeafa...` against its parent — never one sha for both refs.
- Historical test-pushN harnesses keep their pin unchanged (they assert a
  past commit's immutable blob). `scripts/test-push42.py` pins
  `db6c118e...` for `6488defa` — correct as-is. `scripts/test-push43.py`
  (candidate above) already pins `7b45ef9cee6b...` for HEAD/commit — the
  model for future harnesses; do not edit it for the pin.
- grep `db6c118e` in `scripts/test-push*.py` at snapshot (42 files):
  16 files with count 2 (test-push27.py=2, test-push28.py=2, test-push29.py=2, test-push30.py=2, test-push31.py=2, test-push32.py=2, test-push33.py=2, test-push34.py=2, test-push35.py=2, test-push36.py=2, test-push37.py=2, test-push38.py=2, test-push39.py=2, test-push40.py=2, test-push41.py=2, test-push42.py=2);
  total occurrences 32. All other push harnesses
  (26 files: test-push10.py, test-push11.py, test-push12.py, test-push13.py, test-push14.py, test-push15.py, test-push16.py, test-push17.py, test-push18.py, test-push19.py, test-push2.py, test-push20.py, test-push21.py, test-push22.py, test-push23.py, test-push24.py, test-push25.py, test-push26.py, test-push3.py, test-push4.py, test-push43.py, test-push5.py, test-push6.py, test-push7.py, test-push8.py, test-push9.py) count 0 and pin era
  shas via `STAGE_DRIVERS_SHA` (e.g. test-push16 `01e368c6...`, test-push26
  `070ccd46...`, test-push43 `7b45ef9cee6b...`) — unchanged, historical.
- No existing test-push*.py needs a pin edit. Only a NEW harness for a
  future commit whose parent is pre-DSDTFIX would need the dual-ref rule.

## Harness

`scripts/test-push43prep.py` (stdlib): parses the inventory table above,
asserts per-class counts + candidate total == embedded snapshot counts,
each candidate file exists at its snapshot size, WT sha ==
`7b45ef9cee6b...`, blob at snapshot HEAD == `7b45ef9cee6b...`, blob
at parent `6488defa...` == `db6c118eeafa...`, and the
test-push*.py `db6c118e` counts above. `--seed <path>` reads an altered
audit copy (count token flipped in `tmp/phase-push43prep/`) and must FAIL.
Evidence: `logs/phase-push43prep-{inventory,harness,seed,harness-postcleanup,cleanup}.log`.
