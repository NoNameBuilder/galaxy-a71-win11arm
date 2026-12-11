# PUSH2 audit — whitelist commit + push since 13e26136

- Base: `13e26136e1cf474722315f8cef2aa04e0e786dfd` (work: FD9/FD10 audits, ACPI merged6-7, patch stack, harnesses)
- Commit: `56f569ac82fd0d8ceb82e65d9f2e50adb3e66dec`
- Subject: `work: FD10 follow-up audits (GCD pending), checker patches, merged8, DWC3 vendor spec`
- Branch: `main`, remote `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`
- Push: `git push origin main` (no force), fast-forward `13e2613..56f569a`
- Staging: `git add --sparse -- <whitelist-present>` only. Never `git add -A`. No contents edited.

## ls-remote proof

Pre-push (remote == base HEAD, fast-forward safe):

```
13e26136e1cf474722315f8cef2aa04e0e786dfd	refs/heads/main
```

Post-push (remote == HEAD):

```
56f569ac82fd0d8ceb82e65d9f2e50adb3e66dec	refs/heads/main
56f569ac82fd0d8ceb82e65d9f2e50adb3e66dec   <- git rev-parse HEAD
```

Push log: `13e2613..56f569a  main -> main` (logs/phase-push2-push.log, logs/phase-push2-lsremote.log).

## Files in commit (30 files, 8439 insertions)

```
FD11PREP-AUDIT.md
MERGE8-REPORT.md
PIT-AUDIT.md
RECOVERYALT-AUDIT.md
STOCKHUNT-AUDIT.md
WINIMG-AUDIT.md
acpi/CHECKFIX-AUDIT.md
acpi/DEBUGCAP-AUDIT.md
acpi/DWC3VENDOR-AUDIT.md
acpi/SECPHIT-AUDIT.md
acpi/UKEFIX-AUDIT.md
acpi/VAL6035-AUDIT.md
acpi/merged8/a71-merged8.dsl
patches/check-acpi-6035fix.patch
patches/check-acpi-campfix.patch
patches/debugcap-note.patch
patches/secphit-note.patch
patches/uke-wiring-fix.patch
scripts/test-checkfix.py
scripts/test-debugcap.py
scripts/test-dwc3vendor.py
scripts/test-fd11prep.py
scripts/test-merge8.py
scripts/test-pit.py
scripts/test-recoveryalt.py
scripts/test-secphit.py
scripts/test-stockhunt.py
scripts/test-ukefix.py
scripts/test-val6035.py
scripts/test-winimg.py
```

## Stat

```
 FD11PREP-AUDIT.md                |  140 ++
 MERGE8-REPORT.md                 |  131 ++
 PIT-AUDIT.md                     |  161 ++
 RECOVERYALT-AUDIT.md             |  217 +++
 STOCKHUNT-AUDIT.md               |  153 ++
 WINIMG-AUDIT.md                  |  125 ++
 acpi/CHECKFIX-AUDIT.md           |  151 ++
 acpi/DEBUGCAP-AUDIT.md           |  191 ++
 acpi/DWC3VENDOR-AUDIT.md         |  101 ++
 acpi/SECPHIT-AUDIT.md            |  258 +++
 acpi/UKEFIX-AUDIT.md             |  163 ++
 acpi/VAL6035-AUDIT.md            |  106 ++
 acpi/merged8/a71-merged8.dsl     | 3679 ++++++++++++++++++++++++++++++++++++++
 patches/check-acpi-6035fix.patch |   11 +
 patches/check-acpi-campfix.patch |   76 +
 patches/debugcap-note.patch      |   49 +
 patches/secphit-note.patch       |   17 +
 patches/uke-wiring-fix.patch     |  102 ++
 scripts/test-checkfix.py         |  140 ++
 scripts/test-debugcap.py         |  157 ++
 scripts/test-dwc3vendor.py       |  208 +++
 scripts/test-fd11prep.py         |  239 +++
 scripts/test-merge8.py           |  206 +++
 scripts/test-pit.py              |  277 +++
 scripts/test-recoveryalt.py      |  198 ++
 scripts/test-secphit.py          |  387 +++
 scripts/test-stockhunt.py        |  173 ++
 scripts/test-ukefix.py           |  145 ++
 scripts/test-val6035.py          |  184 ++
 scripts/test-winimg.py           |  294 +++
 30 files changed, 8439 insertions(+)
```

Pre-commit sanity: `git diff --cached --stat` inspected; no staged file
>1 MiB (largest: `acpi/merged8/a71-merged8.dsl` 161791 bytes); no staged
path matched HARD EXCLUDE.

## Whitelist snapshot

41 whitelist paths present at snapshot; 0 absent. 40 attempted to stage
(`acpi/CAMP-AUDIT.md` skipped, see below), yielding 30 new files in the
commit diff. All 41 are present in the post-commit HEAD tree (harness).

Already tracked in base `13e26136`, unmodified at snapshot — staging was
a no-op, not in commit diff, still in HEAD tree:

```
acpi/FD10FV-AUDIT.md
acpi/MUPERFECT2-AUDIT.md
acpi/UKEBUILD-AUDIT.md
acpi/extra-campfix.dsl
patches/fd10fv-note.patch
patches/a71pkg-mu-perfect2.patch
patches/uke-buildfix.patch
scripts/test-fd10fv.py
scripts/test-muperfect2.py
scripts/test-ukebuild.py
```

## Skipped / excluded (not staged, not committed)

- Absent whitelist paths: none.
- `acpi/CAMP-AUDIT.md`: tracked, unmodified at snapshot — skipped per
  "if modified-uncommitted" rule.
- Modified sibling files at snapshot, excluded:
  `scripts/check-acpi.py` (CHECKINTEGRATE lane),
  `scripts/fd-build-windows9.sh`, `scripts/make-winpe-image.py`,
  `scripts/test-winpe-image.py`.
  `scripts/fd-build-windows10.sh`: tracked, unmodified at snapshot, not staged.
- Untracked sibling/lane files at snapshot, excluded:
  `scripts/fd-build-windows11.sh`, `PRODIMG-AUDIT.md`,
  `acpi/FD11VENDOR-AUDIT.md`, `scripts/test-prodimg.py`,
  `scripts/test-fd11vendor.py`. Files appearing mid-lane
  (`acpi/CHECKINT-AUDIT.md`, `scripts/test-checkint.py`) likewise not staged.
- All other HARD EXCLUDE paths (GCD, GCCBCR, MMUALLOC, TASADAPT, CHECKINT,
  wim-stage/stage-drivers/make-gpt, memmap-heap2, etc.): not present in
  commit, not staged.
- `config/a71.env`: ignored (`.gitignore:6`), present on disk, not staged,
  absent from HEAD tree/additions (`config/a71.env.example` is a separate
  pre-existing tracked file, untouched).
- `vendor/**`: ignored (`.gitignore:23: vendor/*`, verified via
  `git check-ignore -v`), DWC3 binaries not staged, absent from HEAD tree/additions.
- `tmp/**`, `out/**`, `logs/**`: not staged (scratch cleaned, see below;
  harness/audit logs delivered under `logs/phase-push2-*.log` are gitignored `*.log`).

## Harness

`scripts/test-push2.py` (stdlib): HEAD == recorded sha, all 41
snapshot-present whitelist paths in HEAD tree, `git show --name-only`
commit files subset of whitelist, no HARD EXCLUDE in commit,
`config/a71.env`/`vendor/**` absent from additions and tree, commit blobs
<=1 MiB, `ls-remote == HEAD` (recomputed; recorded-sha ancestor fallback
if network unavailable).

- Normal run: PASS, exit 0 (`logs/phase-push2-harness.log`).
- `--seed` run (injects `config/a71.env` into checked additions): FAIL
  `config-env-absent-additions`, exit 1 (`logs/phase-push2-harness-seed.log`).

## Deliverables / cleanup

- `PUSH2-AUDIT.md` (this file, uncommitted deliverable)
- `scripts/test-push2.py` (uncommitted deliverable)
- `logs/phase-push2-{snapshot,stage,commit,push,lsremote,show-stat,harness,harness-seed}.log`
- Scratch `tmp/phase-push2/` removed after harness PASS post-cleanup.
