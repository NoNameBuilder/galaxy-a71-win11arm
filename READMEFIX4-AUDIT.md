# READMEFIX4 audit — test-readme6.py + test-readme7.py stale 39-count asserts fixed after README9

Host-only Python harness fix, no QEMU/emulation, no builds. Only edited
existing project files: `scripts/test-readme6.py`,
`scripts/test-readme7.py` (count-token edits only, no logic changes). New
files: this audit, `logs/phase-readmefix4-*.log`. Scratch only
`tmp/phase-readmefix4/` (deleted, verified absent; harness seed-mode
parents handled under Cleanup). Git read-only only
(`rev-parse`/`ls-files`/`status`/`log -1`/`sha256sum`).

## HEAD blob-pin (PUSH64 landed mid-lane)

- HEAD start: `d37c81d6b0be1e7de5f022f63584bde6cf9806d4`
  (`logs/phase-readmefix4-repro.log`, `logs/phase-readmefix4-cleanup.log`)
- HEAD end: `f01afbd31759e542d3233267e3cdce2837a1d552`
  (`work: SHAFIX22-25+27 stale harness fixes bundle, push64 record`) —
  landed mid-lane between post-fix runs and seed runs; no rerun needed,
  neither harness asserts `remote==HEAD`.
- Index blobs unchanged by the landing for lane files: `README.md`
  `cc499bd2625a448d21283ca41f32a1137108a4ff`, `scripts/test-readme6.py`
  `0ba02636cad6dab904737ea5dd9359c5fb756166`,
  `scripts/test-readme7.py` `8fef784eeda27780c79c4cebba48f0a80f11ea32`.
- Pre-edit worktree already dirty at lane start (both harnesses `M` vs
  HEAD): test-readme6 sha256
  `41544b1219ef49133e3ff5a325de4e187bbd4bdc2a4115a2dce345d90f6f016d`,
  test-readme7 sha256
  `4006a2446dd40a6195879dc814392f79262a3b64f6928eb0fab364739925388e`.
  Post-edit sha256: test-readme6
  `f4494ffd1261c5b84762ba6e18f8ef5d8c59523abbf0d66f543634de6ff621d0`,
  test-readme7
  `d1915321a33e38478dffd0b0167e6cd472ac9e0af3e82f3ed3891508cb3a18a9`.
  `README.md` untouched by this lane: sha256
  `192877f366617450381a9d6aedcd22f8a45a3e734a167282c5fffd2bc581c36c`
  (= README9 post-edit, `README9-AUDIT.md:11-12`), blob above.
  Diff log is vs the pre-edit worktree copies above
  (`logs/phase-readmefix4-diff.log`), not vs HEAD.

## Repro (pre-edit, `logs/phase-readmefix4-repro.log`)

`timeout 60 nice -n 10 python3 scripts/test-readme6.py` -> `RC6=1`;
`test-readme7.py` -> `RC7=1`. Exactly one failing assert each, verbatim:

```text
[FAIL] README contains 39-count arithmetic '36+1+2=39' -- missing '36+1+2=39'
[FAIL] README contains count arithmetic 39 '36+1+2=39' -- missing '36+1+2=39'
RESULT FAIL
```

Matches `HEALTH3-AUDIT.md:26-27` (both FAIL rc1 on missing
`36+1+2=39`). No PASS-now file: both edited.

## Ground truth (`logs/phase-readmefix4-groundtruth.log`)

`README.md:128` count line, verbatim:

```text
SHAFIX3-27 fixed 48 harnesses since (39+2+2+2+1+2=48: SHAFIX23 +2, SHAFIX24 +2, SHAFIX25 +2, SHAFIX26 +1, SHAFIX27 +2; README8-era SHAFIX3-22 fixed 39 harnesses, README7-era SHAFIX3-20 fixed 36 harnesses, README6-era SHAFIX3-13 fixed 22 harnesses, README5-era SHAFIX3-8 fixed 12 harnesses), not re-swept — no new pass count claimed
```

Stale token `36+1+2=39` absent from `README.md` (grep `ABSENT_OK`).
Corroborated by `README9-AUDIT.md:36-42` (Total SHAFIX3-27
`39+2+2+2+1+2`, **48**; README line now `SHAFIX3-27 fixed 48 harnesses
since (39+2+2+2+1+2=48: ...)`).

Sibling snapshot (count-wording consistency only, not touched):
`READMEFIX3-AUDIT.md` present at snapshot (sha256
`a38a46dc83769f5451784c7b3ff5b056eb652f2ac98f30b92958ca5246025ddf`);
its table at `:46-47` bumps `NEW_COUNT` to
`SHAFIX3-27 fixed 48 harnesses` (39 kept as `README8-era count kept`)
and arithmetic to `39+2+2+2+1+2=48`. `scripts/test-readme8.py`
untouched here (sha256 `80228c598524493e56f8b3aed5538754d3ab75574bc377cb451c73e9c177f037`
at snapshot and at lane end); same `NEW_COUNT`/arithmetic wording
applied below.

## Edits (`logs/phase-readmefix4-diff.log`, count tokens only)

| File | Before | After |
|---|---|---|
| test-readme6.py `NEW_COUNT` | `SHAFIX3-13 fixed 22 harnesses` | `SHAFIX3-27 fixed 48 harnesses` |
| test-readme6.py arithmetic (failing) | `("39-count arithmetic", "36+1+2=39")` | `("48-count arithmetic", "39+2+2+2+1+2=48")` |
| test-readme6.py era kept | — (22 was `NEW_COUNT`) | added `("README6-era count kept", "SHAFIX3-13 fixed 22 harnesses")`; existing `SHAFIX3-22 fixed 39 harnesses` + README5-era 12 tokens unchanged |
| test-readme7.py `NEW_COUNT` | `SHAFIX3-22 fixed 39 harnesses` | `SHAFIX3-27 fixed 48 harnesses` |
| test-readme7.py arithmetic (failing) | `("count arithmetic 39", "36+1+2=39")` | `("count arithmetic 48", "39+2+2+2+1+2=48")` |
| test-readme7.py era kept | — (39 was `NEW_COUNT`) | added `("README8-era count kept", "SHAFIX3-22 fixed 39 harnesses")`; README7/6/5-era tokens unchanged |

Docstrings updated to match (48 count + arithmetic, prior eras kept).
`36+1+2=39` absent from both files post-edit (`ABSENT_OK`). No logic
changes: `run_checks`, seed handling and exit codes unchanged (seed
strips `NEW_COUNT`, now the 48 token). All other tokens (snapshots,
stock, asset shas, oversize, regressions) untouched.

## Harness results

| Run | Result | Log |
|---|---|---|
| repro pre-edit (both) | **FAIL rc1** each (`RESULT FAIL`, sole arithmetic assert above) | `logs/phase-readmefix4-repro.log` |
| `test-readme6.py` post-edit | **PASS rc0** | `logs/phase-readmefix4-harness-readme6.log` |
| `test-readme7.py` post-edit | **PASS rc0** | `logs/phase-readmefix4-harness-readme7.log` |
| `--seed` test-readme6 | **FAIL rc1** expected | `logs/phase-readmefix4-seed-readme6.log` |
| `--seed` test-readme7 | **FAIL rc1** expected | `logs/phase-readmefix4-seed-readme7.log` |
| post-cleanup test-readme6 | **PASS rc0** | `logs/phase-readmefix4-harness-readme6-postclean.log` |
| post-cleanup test-readme7 | **PASS rc0** | `logs/phase-readmefix4-harness-readme7-postclean.log` |

Seed method: harness seed mode present in both files, used directly
(no tmp-copy flip needed). Each strips `NEW_COUNT`
(`SHAFIX3-27 fixed 48 harnesses`) in its hardcoded
`tmp/phase-readme6/seed/` / `tmp/phase-readme7/seed/` README copy,
self-cleans the seed subdir, and FAILs rc1 on the new-fixed-count
assert (`RESULT FAIL (seed, expected)`).

## Cleanup

- `tmp/phase-readmefix4/` deleted; empty harness-seed parents
  `tmp/phase-readme6/`, `tmp/phase-readme7/` also removed. All three
  verified absent (`ABSENT_OK`, `logs/phase-readmefix4-cleanup.log`);
  post-cleanup PASS runs above re-verified absent afterwards (non-seed
  runs create no scratch).
- Logs: `logs/phase-readmefix4-{repro,groundtruth,diff,harness-readme6,harness-readme7,seed-readme6,seed-readme7,cleanup,harness-readme6-postclean,harness-readme7-postclean}.log`.
- Deliverables only: `scripts/test-readme6.py`, `scripts/test-readme7.py`
  (edited), this audit, `logs/phase-readmefix4-*.log`. No QEMU, no builds.
