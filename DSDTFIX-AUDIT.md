# DSDTFIX audit — stage-drivers DSDT candidate list adds merged8 (host-only)

Lane DSDTFIX (replacement). Host-only script edit + harness runs, no
device ops, no `vendor/` modification, no git ops. Scratch only
`tmp/phase-dsdtfix/` (plus subprocess harnesses' own hardcoded
`tmp/phase-{prodimg2,wimstage,prodimg,preinj}/test` dirs, removed at
lane end). Sources: `PRODREHEARSE-AUDIT.md` §4 (`test-production-e2e.py`
rc1, no DSDT candidates), `MANIFEST-AUDIT.md` §3 (stage invocations
required explicit `--dsdt acpi/merged8/a71-merged8.dsl`).
Deliverables: `scripts/stage-drivers.py` (edited, sole edited project
script), this file, `scripts/test-dsdtfix.py`.

**Verdict: PASS — merged8 added to `DSDT_CANDIDATES` in
`scripts/stage-drivers.py`; default (no `--dsdt`) staging now selects
`acpi/merged8/a71-merged8.dsl`; `test-production-e2e.py` rc1 → rc0
ALL PASS; harness PASS post-cleanup, seed FAIL as expected.**

## 1. Pre-check + repro (before edit)

```
db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831  scripts/stage-drivers.py
```
Matches expected `db6c118e…` exactly, so edit proceeded.

Repro: `python3 scripts/test-production-e2e.py` → **rc1**, exact lines:

```
+ /usr/bin/python3 …/scripts/stage-drivers.py …/tmp/phase-prodimg2/test/staging --manifest …/driver-manifest.json
  | FAIL: no DSDT at ['acpi/perfect2/a71-perfect2.dsl', 'acpi/merged/a71-merged.dsl'] (or --dsdt)
FAIL  stage-drivers-exit0  exit=1 …/tmp/phase-prodimg2/test/staging
FAILURES: stage-drivers-exit0
```

Filesystem: `acpi/perfect2/a71-perfect2.dsl` absent,
`acpi/merged/a71-merged.dsl` absent, `acpi/merged8/a71-merged8.dsl`
present (161791 B).

## 2. Owner file + candidate list (verbatim)

`scripts/test-production-e2e.py:293` stages via `stage-drivers.py`
with no `--dsdt`; `scripts/make-production-image.py:372` (default
self-stage path, `:350–372`) likewise runs `stage_script` with no
`--dsdt` and owns no candidate list (grep: zero `DSDT_CANDIDATES` /
`--dsdt` tokens in the builder). **Owner = `scripts/stage-drivers.py`.**

Selection code (`:461–469`):

```python
def cmd_stage(src, out, manifest_path, dsdt_path, extra_patches=None):
    commit = ensure_pristine(src)
    if dsdt_path is None:
        for cand in DSDT_CANDIDATES:
            if (ROOT / cand).exists():
                dsdt_path = ROOT / cand
                break
    if dsdt_path is None or not dsdt_path.exists():
        raise SystemExit(f"FAIL: no DSDT at {DSDT_CANDIDATES} (or --dsdt)")
```

Semantics: order = preference (first existing wins); explicit
`--dsdt` bypasses the list entirely (consulted only when
`dsdt_path is None`).

Before (`:93`):

```python
DSDT_CANDIDATES = ["acpi/perfect2/a71-perfect2.dsl", "acpi/merged/a71-merged.dsl"]
```

## 3. Edit (1 line, `scripts/stage-drivers.py:93` only)

```python
DSDT_CANDIDATES = ["acpi/perfect2/a71-perfect2.dsl", "acpi/merged/a71-merged.dsl", "acpi/merged8/a71-merged8.dsl"]
```

Rationale — appended **last**, not first: the list is
preference-ordered, so first placement would demote `perfect2` if it
reappears — a behaviour change beyond fixing the current absence.
Appending preserves `perfect2 > merged > merged8`; today both
predecessors are absent so merged8 is selected, identical to the
explicit `--dsdt acpi/merged8/a71-merged8.dsl` MANIFEST refresh.
Explicit `--dsdt` still always wins. Descriptive docstring/rule
strings mentioning only perfect2/merged were left untouched (minimal
1-line edit); they are non-behavioural text.

New sha256: `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`

## 4. Verification results

| Check | Command | rc | Result |
|---|---|---|---|
| compile | `python3 -m py_compile scripts/stage-drivers.py` | 0 | ok |
| e2e | `python3 scripts/test-production-e2e.py` (via harness subprocess + direct regression inside) | **0** | `ALL PASS`; `stage-drivers-exit0` PASS, `staging-infs-109`, builder/ESP/wim-stage spots PASS, internal `test-production-image` + `test-wim-stage` regressions PASS |
| wim-stage | `python3 scripts/test-wim-stage.py` | 0 | `ALL PASS` (incl. internal production-image regression) |
| verify (read-only, no restage) | `python3 scripts/stage-drivers.py --verify vendor/drivers` | 0 | `VERIFY PASS: 109 INFs match …/out/driver-manifest.json hashes` (`EXTRA-IGNORED fingertips556a/FingerTipS556A.inf` allowlisted) |
| rehearsal fixture | `python3 scripts/test-preinjected-wim.py --skip-regression` | 0 | `ALL PASS`; `SNAP-END stage-drivers.py sha256=7b45ef9c… unchanged` |

Repro rc1 → post-fix e2e rc0 is the load-bearing delta (`stage-drivers-exit0`
FAIL → PASS); no other harnesses regressed.

## 5. Harness + seed

`scripts/test-dsdtfix.py` (stdlib only; scratch
`tmp/phase-dsdtfix/test` recreated per run, removed on exit):
DSDT_CANDIDATES token + merged8 file present; `stage-drivers.py
--verify vendor/drivers` rc0; subprocess `test-production-e2e.py`
rc0 ALL PASS; seed sub-check.

| Check | Result |
|---|---|
| `scripts/test-dsdtfix.py` | ALL PASS rc=0 |
| Seed sub-check: tmp copy of stage script with `, "acpi/merged8/a71-merged8.dsl"` removed | candidate assert FAIL on copy (harness PASS, seed detected) |
| `--seed-only` | rc=1 `FAIL seed-candidate-merged8-present … token removed` (expected) |
| Post-cleanup rerun | ALL PASS rc=0 |
| Post-cleanup `--seed-only` | rc=1 expected FAIL |

Harness sha256: `02698705470704255b6e6533020ca11d5f1fd89b9081bb6a5b031b6754ced1f4`

## Cleanup

`tmp/phase-dsdtfix/` absent (harness removes on exit);
subprocess-harness `tmp/phase-{prodimg2,wimstage,prodimg,preinj}/test`
removed; `scripts/__pycache__` entries for the edited/harness scripts
removed. Final state verified: scratch dirs absent, live
`stage-drivers.py` sha `7b45ef9c…39` intact, `vendor/` untouched.
