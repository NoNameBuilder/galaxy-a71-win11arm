# PRODIMG2 audit — materialize enumerated production test scripts (host-only)

Lane PRODIMG2. No device ops, no downloads, no git commit/push
(`git show`/`git ls-files` read-only). Scratch only
`tmp/phase-prodimg2/`, removed at lane end (harness recreates
`tmp/phase-prodimg2/test-prodimg2/` on demand).

Verdict: all five enumerated-but-not-materialized files from
PRODIMG-AUDIT.md §1 **restored byte-identical from git HEAD blobs**,
sha256-verified against the audit-recorded sha256 before restore.
Restored test harnesses pass in fixture mode (fake ISO/WIM built by the
harnesses themselves; no real ISO needed or used). `validate.py` runs
and honestly FAILs rc 1 on the two missing real-world inputs
(`WIN11ARM_ISO` unset, `vendor/drivers` missing) — no PASS faked.

## 1. Provenance per file (`logs/phase-prodimg2-verify.log`, `logs/phase-prodimg2-restore.log`)

HEAD = `13e26136e1cf474722315f8cef2aa04e0e786dfd`. For each file:
`git show HEAD:<path>` sha256 compared to the PRODIMG-AUDIT recorded
sha256 and size **before** restore (all match; no mismatch, no file
stopped), then `git show HEAD:<path> > <path>` at the exact audit path
with the index mode applied.

| File | Audit sha256 = HEAD blob sha256 = restored sha256 | Size | Git blob | Mode |
|---|---|---|---|---|
| `scripts/test-production-e2e.py` | `83eb8a8eeb602b85e55a66f8b2e36f99534103f6aa11ff2776ac2f445a3b929c` | 23,884 B | `3a68c76e` | 100644 |
| `scripts/test-preinjected-wim.py` | `998dc226e56d7404e3309f12d06295427d88d0507b03fd4a531ef252853d1745` | 32,189 B | `14c85926` | 100644 |
| `scripts/make-image-rehearsal.py` | `0b2eb6d8cca0544f022a83973a912f1c5f48aa51836544df4f9208e5805a6d25` | 11,781 B | `13f6e925` | 100755 |
| `scripts/test-image-rehearsal.py` | `1d1a0190651ecb810fdf55cdfb9ba9d29bf4563d80fef2b9b3e41d4455ee476a` | 12,111 B | `a05678de` | 100755 |
| `scripts/validate.py` | `34bc06957806650fa2349156227eb70e60164f104dd71533087932315c74862d` | 3,673 B | `dae48145` | 100755 |

### Skip-worktree explanation

All five files were tracked in HEAD but absent on disk with the sparse
skip-worktree bit set (`S` prefix in `git ls-files -v`): present in git,
invisible in the sparse worktree — not deleted, not modified. Restoring
via `git show > path` materializes the bytes without touching sparse
config (`.git/info/sparse-checkout` mtime predates this lane; no sparse
commands run). `git status` on the five paths is clean: restored
bytes == HEAD blobs, so no diff vs HEAD; after materialization
`git ls-files -v` shows `H` (cached) for the five. A push lane
materializes/commits via its own sparse handling; no commit/push
done here.

## 2. Run results

Fixture staging (`logs/phase-prodimg2-fixture.log`): the e2e/preinj
harnesses hardcode scratch under `<root>/tmp/phase-*/`, so byte-identical
copies of the scripts plus their deps (`make-production-image.py`,
`wim-stage.py`, `stage-drivers.py`, `make-gpt.py`,
`test-production-image.py`, `test-wim-stage.py`) ran under
`tmp/phase-prodimg2/fixture/scripts/` (copy shas verified == canonical),
with canonical `out/` symlinked read-only and the Moorea pristine tree
`tmp/phase-drivers2/moorea-pristine` (HEAD `3a2f39bc…`, already local —
no clone, no download) symlinked read-only. All nested scratch thus
stayed inside `tmp/phase-prodimg2/`. Fixture-only HEAD-blob copies of
the sparse-skipped stage-drivers inputs (`patches/moorea-amss-subsys.patch`,
`patches/moorea-pil-pgm.patch`, `patches/moorea-pil-ext-subsys.patch`,
`acpi/perfect2/a71-perfect2.dsl`, `acpi/merged/a71-merged.dsl`) were
staged inside the fixture scratch only — **not** restored at canonical
paths (outside this lane's deliver list) and removed with the scratch.

| Harness / run | rc | Result |
|---|---|---|
| `scripts/test-production-e2e.py` (fixture copy, full incl. seed segment + regressions) | 0 | `ALL PASS`, 61 top-level PASS / 0 FAIL (`logs/phase-prodimg2-e2e.log`). Stage-drivers exit 0: 109 INFs, 766 staging files; builder exit 0, ESP 766 driver files, INJECTED 106 pkgs; seed corruption detected; regressions `test-production-image` + `test-wim-stage` PASS exit 0. Harness builds its own fake ISO + real tiny WIM — no real ISO/WIM input needed. |
| `scripts/test-preinjected-wim.py` (fixture copy, full incl. seed segment + e2e regression) | 0 | `ALL PASS`, 107 top-level PASS / 0 FAIL (`logs/phase-prodimg2-preinj.log`). wim-stage inject 2 pkgs/7 files; builder `--wim-stage-dir` + `--wim-index 2` legs PASS; seed staged-hash mismatch detected + re-inject repair PASS; nested regression `test-production-e2e` PASS exit 0. |
| `scripts/make-image-rehearsal.py` (canonical, `--out`/`--work-dir` in scratch) | 0 | Image 805,340,672 B sha256 `f10fab9d89ff6840816c0c3e430912aa71fcb2c65e5444671fb730a1a236c308`, GPT writer imported `scripts/make-gpt.py` (`logs/phase-prodimg2-rehearsal-builder.log`). |
| `scripts/test-image-rehearsal.py` (canonical args, scratch work-dir) | 0 | `ALL PASS`, 39 PASS / 0 FAIL (`logs/phase-prodimg2-rehearsal-test.log`). |
| `scripts/test-image-rehearsal.py --seed` | 1 (expected by repo convention) | `SEED-RESULT DETECTED`: flipped ESP byte at image offset 2147428, extracted FD hash mismatch (`logs/phase-prodimg2-rehearsal-seed.log`). |
| `scripts/validate.py` (canonical, read-only) | 1 | Honest FAIL, not faked: 5 PASS (`config-exists`, `partition-sizes`, 3 docs), FAIL `iso-present  WIN11ARM_ISO unset (expected until user supplies ISO)`, FAIL `drivers-present  …/vendor/drivers missing` (`logs/phase-prodimg2-validate.log`). Missing real inputs: user Win11 ARM64 ISO + staged drivers tree. |
| `py_compile` all five restored files | 0 | rc 0 (`logs/phase-prodimg2-restore.log`); delivered harness re-checks to scratch pyc. |

### Missing-input probe (canonical tree, fixture staging not applied)

`scripts/stage-drivers.py` run canonical (scratch out/manifest) fails
rc 1 before staging: `FAIL: no DSDT at ['acpi/perfect2/a71-perfect2.dsl',
'acpi/merged/a71-merged.dsl'] (or --dsdt)`
(`logs/phase-prodimg2-stagedrivers-canonical-probe.log`) — the DSDT and
three Moorea patches are sparse-skipped canonical inputs outside this
lane's deliver list. In the fixture staging above they were supplied
from HEAD blobs, which is how the historical IMAGE-E2E PASS was
produced; the canonical-path absence is recorded here, not hidden.

New harness `scripts/test-prodimg2.py`: asserts the five restored files
exist + embedded PRODIMG-AUDIT sha256 match + py_compile rc 0 (pyc to
scratch); `--seed-only` flips one byte in a tmp copy of `validate.py`
and PASSes when the sha check detects it. Verified post-cleanup:
full rc 0 (`logs/phase-prodimg2-harness.log`), `--seed-only` rc 0 with
mismatch detected (`logs/phase-prodimg2-seed.log`).

## 3. ntfs-3g status (`logs/phase-prodimg2-ntfs3g.log`)

Not installed this lane (and not needed by any run above: the harnesses
use the staged-WIM/FAT routes, `--allow-raw-windows` fallback only when
`mkfs.ntfs` is absent; `mkfs.ntfs` is present). `ntfs-3g` /
`mount.ntfs-3g`: absent. Read-only availability: `pacman -Si ntfs-3g`
→ repo `cachyos-extra-v3`, version `2026.9.28-1.1`, not installed.
**User-action optional**: install is a host decision only if the
production `--apply-wim` NTFS finish is ever wanted; FAT/staged-WIM
routes avoid it entirely.

## 4. Logs + cleanup

`logs/phase-prodimg2-verify.log`, `logs/phase-prodimg2-restore.log`,
`logs/phase-prodimg2-fixture.log`, `logs/phase-prodimg2-validate.log`,
`logs/phase-prodimg2-stagedrivers-canonical-probe.log`,
`logs/phase-prodimg2-ntfs3g.log`, `logs/phase-prodimg2-rehearsal-builder.log`,
`logs/phase-prodimg2-rehearsal-test.log`, `logs/phase-prodimg2-rehearsal-seed.log`,
`logs/phase-prodimg2-e2e.log`, `logs/phase-prodimg2-preinj.log`,
`logs/phase-prodimg2-harness.log`, `logs/phase-prodimg2-seed.log`.
Scratch `tmp/phase-prodimg2/` removed at lane end; `test-prodimg2.py`
recreates `tmp/phase-prodimg2/test-prodimg2/` on demand.
