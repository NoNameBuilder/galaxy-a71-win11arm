# FUZZFIX37-AUDIT — fix for FUZZ37 report-validation class

Caps honored: LIGHT only, `nice -n 10`, no emulation/QEMU, no
builds, no full-suite run. Scratch only `tmp/phase-fuzzfix37/`
(removed at delivery, verified absent). Retained reports never
used as `--report` targets (hash spot-checked start/end instead).
SUITERUN4 caveat: its process started 17:03+02:00 with runner
`728632f5...` already loaded (`logs/phase-suiterun4-full.log`
head); edits here do not affect that in-flight process, and its
report path `tmp/phase-suiterun4/full-report.json` was never
touched by this lane.

## Shas

- Runner start: `728632f5f595130f0f744645d5c2c383e8cc1e9161e5e2ba655bbbd09b31809e`
- Runner intermediate (stat-guard v1): `120e40236cbefb0f741f2c3a5f1750e3fb6c8d884f8eb9147c10f988ec61626e`
- Runner end: `32b7149c52f9a0093f170ed5e71c401e88c58cff9b68d8ca31ce24b9728569fc`
  (v1 plus a comment-wording correction only; rerun3 at end sha)
- `scripts/suite-report.py` unchanged:
  `1d287e8f424d104c52f4c328996a9ab7edebea7f1f82bd73e9ddccb42cf3a05c`

## Fix (scripts/run-host-tests.py, `_validate_report` only)

Adds after the existing parent-chain loop, before `return resolved`
(`import os` added; docstring refusal list extended):

```python
    # ponytail: shape/writability pre-run guard (FUZZFIX37): existing
    # target must be a writable regular file, nearest existing ancestor
    # a writable directory; symlink loops (stat ELOOP) refuse here,
    # not after tests already ran.
    try:
        resolved.stat()  # follows links: ELOOP on symlink loop -> refuse
    except FileNotFoundError:
        pass  # absent/dangling: the write at the end creates it
    except OSError as exc:
        raise ValueError(
            f"--report path inaccessible refused: {raw} "
            f"(rule: explicit --report only, under repo root)") from exc
    if resolved.exists() and not resolved.is_file():
        raise ValueError(
            f"--report path is not a regular file refused: {raw} "
            f"(rule: explicit --report only, under repo root)")
    if resolved.exists() and not os.access(resolved, os.W_OK):
        raise ValueError(
            f"--report path is not writable refused: {raw} "
            f"(rule: explicit --report only, under repo root)")
    anc = resolved.parent
    while True:
        try:
            os.lstat(anc)
            break
        except FileNotFoundError:
            if anc.parent == anc:
                break
            anc = anc.parent
        except OSError as exc:
            raise ValueError(
                f"--report path inaccessible refused: {raw} "
                f"(rule: explicit --report only, under repo root)") from exc
    if not anc.is_dir() or not os.access(anc, os.W_OK | os.X_OK):
        raise ValueError(
            f"--report parent directory not writable refused: {raw} "
            f"(rule: explicit --report only, under repo root)")
```

Covers FUZZ37 group: readonly parent (B30) + readonly target (B29)
refuse pre-run via `os.access`; FIFO/non-regular target (B31)
refuses via `is_file()` instead of hanging in `write_text`;
loop-parent (B15) refuses via ancestor `is_dir()`/lstat walk;
loop-final (B41) refuses via `resolved.stat()` ELOOP (v1 used
`lstat`, which does not follow the final component — rerun caught
it, stat() replaced it; dangling-symlink write-through B40 still
valid because FNFE passes). Skipped: ACL/capability nuance of
`os.access` (same-user host tool; add only with evidence), and
`--report` overwrite refusal (state actual = overwrite allowed,
FUZZ37-AUDIT; changing it would break the valid overwrite-json
precedent).

## Rerun (seed 20261249, same 183 cases)

- Intermediate fix: `logs/phase-fuzzfix37-rerun.log` —
  183 cases, 1 violation (B41 loop-final), driver v2.
- Final fix: `logs/phase-fuzzfix37-rerun2.log` —
  `RESULT cases=183 violations=0 wall=22.01s`
- End sha (comment fix only) rerun:
  `logs/phase-fuzzfix37-rerun3.log` —
  `RESULT cases=183 violations=0 wall=30.69s` kinds
  `{D-parity: 2, A-list: 70, A-flag: 22, B-refuse: 33,
  A-timeout-run: 2, A-timeout: 28, B-valid: 8, A-abbrev: 10,
  C-tiny: 8}`.

## Baselines (verbatim direct runs, pre- and post-fix identical)

- `scripts/test-runnerfuzz1.py`: pre `RESULT PASS: 0 failure(s)`
  (11 PASS, `logs/phase-fuzzfix37-baseline-runnerfuzz1.log`);
  post rc0 11 PASS / 0 FAIL
  (`logs/phase-fuzzfix37-postfix-runnerfuzz1.log`).
- `scripts/test-runnerskip1.py`: pre `RESULT PASS` (13 PASS,
  `logs/phase-fuzzfix37-baseline-runnerskip1.log`); post rc0
  13 PASS (`logs/phase-fuzzfix37-postfix-runnerskip1.log`).
- `scripts/test-fuzzfix17.py`: pre `RESULT PASS` (7 PASS,
  `logs/phase-fuzzfix37-baseline-fuzzfix17.log`); post rc0
  7 PASS (`logs/phase-fuzzfix37-postfix-fuzzfix17.log`).
No baseline harness needed updating (no token breaks).

## Parity verdict (D)

- D01 live extraction (importlib both modules):
  runner `('test-push', 'test-assets', 'test-release',
  'test-status', 'test-shafix', 'test-hangsynth', 'test-feed',
  'test-testguide-push')` == suite-report prefixes, set equal,
  n=8 — the FUZZFIX32 suite-report touch (pattern validation
  only, sha `1d287e8f…`) did not move prefixes. **Parity holds.**
- D02E end-of-fuzz plain `--list` RUNNABLE == live glob −
  EXCLUDED-4 recomputed at that instant (no delta/removed names
  within final run; counts `discovered=2866 plain=2862`).
- Retained untouched (start == end in logs):
  `tmp/phase-runner1/full-report.json`
  `332ba2359005aa4bb5e9e128b94dfb85cbbf9b9ea8cf3f7317707bc0a9fa5256`,
  `tmp/phase-suiterun2/full-report.json` `7065af5b...8b22`,
  `tmp/phase-suiterun3/full-report.json` `ca62b1d3...86f28`.

## Harness

`scripts/test-fuzzfix37.py`: audit tokens + plain-vs-skip `--list`
delta recount + huge-timeout rc2-clean spot + report-to-`.py`
refuse spot; `--seed` flips `violations=0` token in a scratch copy
`tmp/phase-fuzzfix37/` → rc1 expected
(`logs/phase-fuzzfix37-seed.log`); default post-cleanup PASS
(`logs/phase-fuzzfix37-harness.log`).

FUZZFIX37-TOKENS: 32b7149c 20261249 183 violations=0 --skip-snapshot
