# PRODIMG audit — restore missing production image scripts (host-only)

Lane PRODIMG. No device ops, no downloads, no git commit/push
(`git log`/`git show`/`git ls-files` read-only). Scratch only
`tmp/phase-prodimg/`, cleaned at lane end.

Verdict: all three missing scripts plus their two direct test harnesses
**recovered byte-identical from git HEAD blobs**. No script was
unrecoverable; nothing recreated/invented. Root cause of absence:
files are tracked in HEAD but carry the sparse-checkout
skip-worktree bit (`S` in `git ls-files -v`) and are not materialized
on disk — not deleted from git, no diff vs HEAD once restored.

## 1. Provenance per script

Git: `git log --all --oneline -- <path>` shows a single introducing
commit `483dc51` (v0.1.0-alpha) for every path below. Blob sha256 is
**identical in every commit checked** (`483dc51`, `e5b8ea1`,
`a54830d2`, `b075dbe`, `6e64f19`, `13e2613`, `HEAD` = `13e2613`) —
no version conflict, no diff to arbitrate. Matches WINIMG-AUDIT
audit-recorded shas: wim-stage `1d4825c7…3042`, stage-drivers
`5eddbd19…5668`.

Filesystem mirrors hunted (`logs/phase-prodimg-hunt.log`): no copy of
any target under `/home/signalss/a71/tmp/**`,
`/home/signalss/a71/hakios-devices/a71/scripts/`, or project
`tmp/phase-prodimg/` (pre-existing `test/` fixture artifacts only —
inventoried with sha256 in `logs/phase-prodimg-restore.log`, no
script candidates; cleaned at lane end). Bounded walk of
`/home/signalss` (skip `.git`, depth ≤ 9) found only unrelated
`validate.py` files in python/tool dirs (different sha256, ignored).
Git blob is therefore the sole candidate source for every file.

| Script | Restored from | sha256 (restored = HEAD blob) | Size | Git blob |
|---|---|---|---|---|
| `scripts/wim-stage.py` | `git show HEAD:scripts/wim-stage.py` | `1d4825c7c6347450959b9ccfbbcdfcd20c23efb70012b1b7aa51d2bd23a83042` | 8,267 B | `465bf7e1` 100644 |
| `scripts/stage-drivers.py` | `git show HEAD:scripts/stage-drivers.py` | `5eddbd192f2779af28d8a199ac0136557c2dc3c82079bc687fd57b6438c26568` | 26,719 B | `41f8efad` 100644 |
| `scripts/make-gpt.py` | `git show HEAD:scripts/make-gpt.py` | `850f801515e7f407f50ba236b7e5037df3dada76dca438a690d3bfd03e2f14ec` | 2,485 B | `808599f5` 100755 |
| `scripts/test-wim-stage.py` | `git show HEAD:scripts/test-wim-stage.py` | `f8478cf0311af51304838a60a360873382512d829172aeb467f34ea4a4a6fa0a` | 9,555 B | `2c474deb` 100644 |
| `scripts/test-production-image.py` | `git show HEAD:scripts/test-production-image.py` | `93be83187c354b3d158100e6f55017cb22883f8adf5336fbbdbc2c087a60e7d2` | 12,091 B | `41e281bd` 100644 |

`test-production-image.py` restored because `test-wim-stage.py` full
run executes it as regression (observed FAIL exit=2 when absent,
`logs/phase-prodimg-wimstage-harness.log` first run).

### Enumerated but NOT materialized (outside this lane's deliver-only list)

Recoverable identically from HEAD (same blob in all commits above);
one command each, e.g. `git show HEAD:scripts/validate.py > scripts/validate.py`.
Left unmaterialized for the push/future lane — provenance recorded:

| Script | sha256 (HEAD blob) | Size | Role |
|---|---|---|---|
| `scripts/test-production-e2e.py` | `83eb8a8eeb602b85e55a66f8b2e36f99534103f6aa11ff2776ac2f445a3b929c` | 23,884 B | fake-ISO E2E via wim-stage + stage-drivers |
| `scripts/test-preinjected-wim.py` | `998dc226e56d7404e3309f12d06295427d88d0507b03fd4a531ef252853d1745` | 32,189 B | pre-injected WIM route via wim-stage |
| `scripts/make-image-rehearsal.py` | `0b2eb6d8cca0544f022a83973a912f1c5f48aa51836544df4f9208e5805a6d25` | 11,781 B | rehearsal builder, reuses make-gpt.py |
| `scripts/test-image-rehearsal.py` | `1d1a0190651ecb810fdf55cdfb9ba9d29bf4563d80fef2b9b3e41d4455ee476a` | 12,111 B | rehearsal harness |
| `scripts/validate.py` | `34bc06957806650fa2349156227eb70e60164f104dd71533087932315c74862d` | 3,673 B | called by `build.sh` (with make-gpt.py) |

No NEGATIVE (unrecoverable) scripts: every enumerated file exists as
a git blob. Unrecoverable-spec section therefore empty.

## 2. Restore choices

- Source priority applied: git blob (HEAD) > mirrors (none found).
- All candidate versions identical → no recency arbitration needed.
- File modes restored from index (make-gpt.py `100755`, others `100644`).
- Restored files are byte-identical to HEAD blobs, so `git status`
  shows no content diff for them (sparse skip-worktree still set);
  push lane materializes/commits via its own sparse handling — no
  commit/push done here.

## 3. Verify results

- `py_compile` rc 0 for all five restored files.
- `scripts/test-wim-stage.py` (byte-identical copy run under
  `tmp/phase-prodimg/fixture/` so its hardcoded `tmp/phase-wimstage`
  stayed inside allowed scratch; fixture copies of
  test-production-image/make-production-image/make-gpt/stage-drivers
  staged there from HEAD blobs, FD symlinked read-only from `out/`):
  full run rc 0, `ALL PASS`, 0 `^FAIL` lines
  (`logs/phase-prodimg-wimstage-harness.log`); `--seed-only` rc 0
  `ALL PASS` (`logs/phase-prodimg-wimstage-seed.log`). Counts:
  73 PASS lines incl. nested regression output, top-level harness
  `ALL PASS` rc 0 decisive.
- `scripts/test-prodimg.py` (new stdlib harness): asserts restored
  files exist + embedded-sha256 match + compile + tokens, make-gpt
  smoke GPT build in scratch, `--help` rc 0 for wim-stage/stage-drivers,
  this audit carries provenance tokens. rc 0 post-cleanup
  (`logs/phase-prodimg-harness.log`); `--seed-only` rc 0 with inner
  token-flip FAIL detected (`logs/phase-prodimg-seed.log`).
- `stage-drivers.py` / `make-gpt.py` have no dedicated restored
  harness; covered by compile+tokens+help+GPT-smoke above, and
  stage-drivers is exercised by test-production-e2e (not restored,
  §1) — noted, not claimed PASS here.

## 4. ntfs-3g status (`logs/phase-prodimg-ntfs3g.log`)

- `apt-cache policy ntfs-3g`: `apt-cache: command not found` (rc 127;
  host is pacman-based, no apt/dpkg).
- `which ntfs-3g mount.ntfs-3g`: absent. `mkfs.ntfs` present.
- Name availability (read-only, no install): `pacman -Si ntfs-3g`
  → repo `cachyos-extra-v3`, version `2026.9.28-1.1`, not installed.
- Impact unchanged from WINIMG-AUDIT: production `--apply-wim`
  (NTFS-partition finish) hard-gates on ntfs-3g; FAT/staged-WIM
  routes avoid it. Install is a user/host decision, not done here.

## 5. Logs

`logs/phase-prodimg-hunt.log`, `logs/phase-prodimg-restore.log`,
`logs/phase-prodimg-refs.log`, `logs/phase-prodimg-wimstage-harness.log`,
`logs/phase-prodimg-wimstage-seed.log`, `logs/phase-prodimg-ntfs3g.log`,
`logs/phase-prodimg-harness.log`, `logs/phase-prodimg-seed.log`.
Scratch `tmp/phase-prodimg/` removed at lane end (incl. pre-existing
fixture `test/` inventoried in §1); harness recreates
`tmp/phase-prodimg/test-prodimg/` on demand.
