# DOCPUSH-AUDIT — FD10 docs/harness push

Lane DOCPUSH (replacement). Host-only: no device ops. Git ops only for
whitelist paths. No `git add -A`, no force-push, no file-content edits
to whitelist files. Scratch only `tmp/phase-docpush/` (removed at end).

## Commit / push

| Item | Value |
|---|---|
| Pre-push HEAD | `b075dbe228b1d1063a203b488a0d89537eb188c8` |
| Commit | `6e64f1938a41715b142d08dfed12cd51421f06cf` |
| Subject | `docs: FD10 DXE Heap fix device status (assert next)` |
| Body | FD9 hang cause: `a71pkg-memmap-fwregions` renamed `DXE Heap` → `DXE Heap Upper`; SEC exact-name lookup failed. FD10 fix: `patches/memmap-heap-fix.patch` (`scripts/fd-build-windows10.sh` step 9b) renames it back. Flash: `heimdall flash --BOOT out/Mu-a71-boot10.img` rc=0; passes memory init / DXE Heap line, then DxeCore ASSERT Length (`Gcd.c` suspect). |
| Push | `git push origin main` rc=0, `b075dbe..6e64f19  main -> main` (no force) |
| Remote verify | `git ls-remote origin main` → `6e64f1938a41715b142d08dfed12cd51421f06cf refs/heads/main` == local HEAD |
| Tag | `v0.1.0-alpha` untouched: remote `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` |

Full pre/post status, staging, commit, push and `LSREMOTE_MAIN=` proof:
`logs/phase-docpush-20261211T183123Z.log`.

## Pushed files (15)

Snapshot at lane start: all 16 whitelist paths present, 0 absent.
Staged changes = 15 (see Skipped for the 16th).

```
BOOT10-AUDIT.md
CLEANUP-AUDIT.md
FD10-REPORT.md
README-STATUS-AUDIT.md
README.md
STOCKBOOT-AUDIT.md
TEST-GUIDE.md
acpi/HANG-AUDIT.md
patches/memmap-heap-fix.patch
scripts/fd-build-windows10.sh
scripts/test-boot10.py
scripts/test-cleanup.py
scripts/test-hang.py
scripts/test-readme-status.py
scripts/test-stockboot.py
```

Stat: `15 files changed, 2127 insertions(+), 7 deletions(-)` (per-file
stat in log, `git show --stat HEAD`).

Sanity before commit: no `config/` staged path, largest staged file
`scripts/test-hang.py` 21505 B (no file >1MB), no binaries staged.

Staging note: first `git add -- <16 present>` rc=1 — sparse-checkout
(`git sparse-checkout list` = only `tmp/phase-sectouch/drivers/S6SY761Touch`)
blocked the 9 subdirectory paths (`acpi/HANG-AUDIT.md`,
`patches/memmap-heap-fix.patch`, `scripts/fd-build-windows10.sh`,
`scripts/test-boot10.py`, `scripts/test-cleanup.py`, `scripts/test-hang.py`,
`scripts/test-readme-status.py`, `scripts/test-stockboot.py`,
`scripts/extract-stock-drivers.py`) while staging the 7 root files.
Those 9 were then staged with git's own suggested `git add --sparse -- …`
rc=0; sparse rules themselves were not modified. Recorded in log.

## Skipped paths

| Path | Reason |
|---|---|
| `scripts/extract-stock-drivers.py` | Present on disk (8372 B) but already tracked and clean at pre-push HEAD (`git diff HEAD` empty, last touched in `483dc51`). In HEAD tree at parent and at HEAD; not in commit diff. Contents never edited, so it cannot appear in `git show --name-only`. Harness asserts it via HEAD tree instead. |
| Absent whitelist paths | None — 16/16 present at snapshot. |
| `config/a71.env` | Hard-excluded: exists locally, untracked, not staged, not in HEAD commit, not in HEAD tree (`git ls-tree`). Note `config/a71.env.example` is pre-tracked at HEAD (unrelated, untouched). |
| All other untracked/modified files | Untouched (other lanes). Post-push `git status --short` = 76 lines (3 modified: `scripts/fd-build-windows9.sh`, `scripts/make-winpe-image.py`, `scripts/test-winpe-image.py`; rest untracked incl. this lane's deliverables `scripts/test-docpush.py` + this audit). Full list in log. |
| `tmp/ out/ vendor/ logs/` contents | Not staged (logs are gitignored deliverable records). |

## Harness

`scripts/test-docpush.py` (stdlib + git, delivered untracked per
whitelist-only staging):

- Normal: `RESULT PASS` exit 0 — 15/15 expected commit paths in
  `git show --name-only HEAD`, no non-whitelist commit paths, all 16
  snapshot paths in HEAD tree (`git ls-tree -r`), `config/a71.env` not
  in HEAD tree/commit, remote main == HEAD (live `ls-remote`; offline
  fallback parses `LSREMOTE_MAIN=` from `logs/phase-docpush-*.log`).
- `--seed`: `RESULT FAIL` exit 1 — only the seeded check fails
  (asserts deliberately absent `config/a71.env` in HEAD tree).
- First normal run exposed an over-broad harness check
  (any `config/` prefix matched pre-tracked `config/a71.env.example`);
  check narrowed to exact `config/a71.env`, rerun PASS. Both runs in log.

## Deliverables

- `DOCPUSH-AUDIT.md` (this file, untracked)
- `scripts/test-docpush.py` (untracked; stage only in a follow-up if directed)
- `logs/phase-docpush-20261211T183123Z.log`
- `tmp/phase-docpush/` removed at end of lane.
