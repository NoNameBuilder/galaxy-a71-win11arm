# SHAFIX8 audit — test-push24.py + test-push25.py stale-token fixes (host-only)

Lane SHAFIX8. Host-only harness edits, ONLY the 2 chosen `scripts/test-*.py`
edited; no device ops, no artifact/source-script edits, no mutating git ops
(harness-internal read-only `git show/ls-tree/ls-remote` only). Own scratch
only `tmp/phase-shafix8/`, deleted at end, verified absent
(`logs/phase-shafix8-cleanup.log`).

Selection: continue HARNSWEEP stale order after SHAFIX7 (`test-push22.py`/
`test-push23.py`); HARNSWEEP top stale list #6
`test-push18.py..test-push26.py` (stage-drivers-sha-git-show-HEAD live ≠
recorded). Next two in order (HARNSWEEP `logs/phase-harnsweep-rc.log`
lines 117/118, immediately after push22/23 at 115/116)
= `test-push24.py`, `test-push25.py`. Both re-confirmed FAIL rc1 stale-token
pre-fix. No missing-fixture/env skips needed; excluded fixed set untouched.

HEAD: start `08268619d05374932c5dc1bb7b660a8c47c561f4`, end identical.
The SHAFIX5-pattern fix pins the HEAD *blob* sha (`7b45ef9c…`), not the
HEAD commit sha, so a mid-lane HEAD move (e.g. PUSH46) would not break
intent. Residual race (unchanged from SHAFIX5/6/7, not introduced here):
the untouched `check-acpi`/`fd-build-windows11` HEAD-blob,
`whitelist-in-head-tree`, and `remote==HEAD` asserts are HEAD-commit-sensitive
— a future commit touching those blobs/paths, or landing locally unpushed,
would FAIL them transiently.

## 1. Repro (pre-fix, verbatim, at HEAD 08268619…)

`python3 scripts/test-push24.py` rc=1 (`logs/phase-shafix8-repro-test-push24.log`), 2 fails:

```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['FD11BUILD2-AUDIT.md', 'acpi/CHKSUM2-AUDIT.md', 'acpi/CPUDXE-AUDIT.md', 'acpi/ENVDXE-AUDIT.md', 'acpi/MEMPROT3-AUDIT.md', 'acpi/PILWIN-AUDIT.md', 'patches/mcfg-subsys-fix.patch', 'scripts/test-chksum2.py', 'scripts/test-cpudxe.py', 'scripts/test-envdxe.py', 'scripts/test-fd11build2.py', 'scripts/test-memprot3.py', 'scripts/test-pilpgmrecover.py', 'scripts/test-pilwin.py']
OVERALL FAIL (2 fail)
```

`python3 scripts/test-push25.py` rc=1 (`logs/phase-shafix8-repro-test-push25.log`), 2 fails:

```
FAIL stage-drivers-sha-git-show-HEAD 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
FAIL excluded-absent-tree bad=['AUDINT-AUDIT.md', 'BOOT12PACK-AUDIT.md', 'HAKIOSDIFF-AUDIT.md', 'MCFGINT-AUDIT.md', 'acpi/CPUDXE-AUDIT.md', 'acpi/DXEASSERT-AUDIT.md', 'acpi/ENVDXE-AUDIT.md', 'acpi/MCFG-AUDIT.md', 'acpi/MCFGSTACK-AUDIT.md', 'patches/mcfg-subsys-fix.patch', 'patches/stage-drivers-mcfgstack.patch', 'scripts/test-audint.py', 'scripts/test-boot12pack.py', 'scripts/test-cpudxe.py', 'scripts/test-dxeassert.py', 'scripts/test-envdxe.py', 'scripts/test-hakiosdiff.py', 'scripts/test-mcfg.py', 'scripts/test-mcfgint.py', 'scripts/test-mcfgstack.py', 'scripts/test-pilpgmrecover.py']
OVERALL FAIL (2 fail)
```

## 2. Ground truth (live, `logs/phase-shafix8-groundtruth.log`, at HEAD 08268619…)

- `scripts/stage-drivers.py` worktree sha256 `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  (DSDTFIX merged8, per SHAFIX3); live HEAD blob (`git show HEAD:…`) identical
  `7b45ef9c…` at start and end. HEAD commit `08268619d05374932c5dc1bb7b660a8c47c561f4`,
  remote==HEAD PASS pre-fix.
- COMMIT blobs unchanged/historical: both commits' `scripts/stage-drivers.py`
  = `070ccd46…4949d` (harness `STAGE_DRIVERS_SHA`, PASS pre-fix); both
  `check-acpi.py` and `fd-build-windows11.sh` HEAD+COMMIT
  = `1a70f677…7ad48` / `f047066b…695e` (PASS pre-fix).
- Excluded-tree: HEAD tree bad=14 (push24 tokens) / 21 (push25) — later lanes
  legitimately pushed those files after the push24/25 commits. COMMIT trees
  bad=0 for both (post-fix PASS); whitelist present in COMMIT and HEAD;
  diff==expected (7/10 files).

## 3. Token fixes (minimal, harness-only; intent preserved)

Both harnesses, same SHAFIX5 pattern:

- New `STAGE_DRIVERS_HEAD_SHA = 7b45ef9c…` (+supersession comment) used only
  by `stage-drivers-sha-git-show-HEAD`; `STAGE_DRIVERS_SHA = 070ccd46…`
  retained for the immutable COMMIT-blob check. Docstring HEAD sha updated.
- `excluded-absent-tree` now checks COMMIT tree instead of HEAD tree
  (+2-line comment): exclusions held at push time; HEAD tree legitimately
  carries later-pushed lane files. Seed injection still targets the checked
  tree, so `--seed` still FAILs.
- Untouched: COMMIT/PARENT, check-acpi sha (HEAD+COMMIT), fd11 sha
  (HEAD+COMMIT), whitelist/diff asserts, excluded sets/diff check, blob-size
  and remote==HEAD checks.

No other files edited.

## 4. Post-fix verification

| Run | test-push24.py | test-push25.py | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix8-harness-push24.log`, `…-push25.log` |
| seed post-fix (`--seed`) | FAIL rc1 expected (`excluded-absent-tree bad=['config/a71.env']`) | FAIL rc1 expected (same) | `logs/phase-shafix8-seed-push24.log`, `…-push25.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `logs/phase-shafix8-harness-push24-postclean.log`, `…-push25-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `logs/phase-shafix8-seed-push24-postclean.log`, `…-push25-postclean.log` |

Post-cleanup rc lines in `logs/phase-shafix8-cleanup.log`
(push24-postclean rc=0, push25-postclean rc=0, seeds rc=1; stage sha still
`7b45ef9c…`, HEAD start/end identical).

## 5. Cleanup / deliverables

- `tmp/phase-shafix8/` deleted, verified absent; no `tmp/phase-push24|25/`
  created by either harness (`logs/phase-shafix8-cleanup.log`).
- Deliverables: edited `scripts/test-push24.py`, `scripts/test-push25.py`,
  this audit, `logs/phase-shafix8-*.log` (groundtruth, repro ×2, harness ×2,
  seed ×2, postclean harness/seed ×4, cleanup).
