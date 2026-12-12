# FUZZFIX24-AUDIT — minimal fixes for FUZZ24 violations

Target: `scripts/stage-drivers.py`.
Start sha256: `9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5`
End sha256: `55643c6c55976decba919ed98839d9c5b076dfc19dbade7d339d89f59cefa7cd`
Diff: 104 insertions, 32 deletions, one file. PYTHON-ONLY; no new deps.

## Fixes (grouped by FUZZ24-AUDIT bug numbers)

1. `_hrv_int`: strip leading zeros after optional `0x`; >20 significant
   digits -> `None`; `int()` ValueError -> `None`; `bit_length()>64` ->
   `None`. Huge `_HRV` now clean `hrv: null` instead of a manifest-write
   ValueError traceback. Also `build_checklist`: `re.escape(code)` in both
   HID patterns (latent-only; by-code gate already blocked non-hex codes).
2. `cmd_stage` start: resolved src/out equal or either nested in the other
   -> clean `FAIL ... overlaps src` before any delete/copy/write.
3. `apply_patch` final write: staged target chmod `st_mode & 0o7777 | 0o200`
   before write, so a read-only (0444) patch target stages rc0 instead of
   PermissionError traceback.
4. `cmd_stage` before-hash loop wrapped in OSError -> clean FAIL
   `cannot read src INF`; staged-INF read wrapped likewise; verify-mode
   per-file hash/stat OSError -> HASH-MISMATCH rc1.
5. `copytree` wrapped `(OSError, shutil.Error)` -> clean FAIL
   `cannot copy src`; staged INF with rel not in before-map -> clean FAIL
   `staged INF not in src` (kills symlinked-dir KeyError). A symlinked dir
   in src therefore fails clean rc1; a symlinked INF file still derefs to a
   staged copy and stages rc0 with the sentinel untouched (probed).
6. Decoded-temp writes use `errors="surrogateescape"` both ways, so binary
   garbage patch targets round-trip bytes and fail clean rc1 in git/patch
   instead of UnicodeEncodeError traceback.
7. Patch targets validated before any read/write: absolute or `..`
   components (`PurePosixPath`) rejected, resolved target must stay inside
   staging; final write rechecks containment and rejects symlink targets.
   Traversal patches now clean rc1 with the outside sentinel unchanged.
   Work-dir clearing (initial + final) wrapped OSError -> clean FAIL, and
   the existence guard now catches broken-symlink work dirs.
8. `manifest_path.is_symlink()` refused clean rc1 before any work (sentinel
   can no longer be overwritten via a manifest symlink); manifest write
   except widened to `(OSError, ValueError)`.
9. Verify mode: `object_pairs_hook=_reject_dup_keys` makes duplicate JSON
   keys (entry- or top-level) a `VERIFY FAIL: manifest unparseable` rc1;
   duplicate `path` entries rejected as bad shape. Tampered manifests that
   previously PASSed now fail rc1. Plus: `parse_dsdt` requires a regular
   file (dir/FIFO/broken -> clean FAIL, no hang/crash); `fresh_tree`
   unlinks a broken-symlink out instead of following it.

Deliberate non-changes: `patch_targets`/target reads wrapped as clean FAILs;
no behavior change for valid inputs (see baselines).

## Rerun

- total_cases=156
- stage_cases=64 verify_cases=98 control_cases=6
- rc_dist_stage={0: 37, 1: 27} rc_dist_verify={0: 12, 1: 86}
- violations_total=0
- fuzz_cases_wall_s=39.7
- VERDICT NONE-FOUND
- Log: `logs/phase-fuzzfix24-fuzz.log` (seed 20261236, per-case 2s)
- Minimized repros pre/post: `logs/phase-fuzzfix24-repro-prefix.log`,
  `logs/phase-fuzzfix24-repro-postfix.log` (17 repros; every prefix
  violation is clean rc0/rc1, no Traceback, sentinel/src unchanged postfix)

Note: three earlier fuzz attempts on this shared box (load ~20+, other
lanes compiling) recorded only `timeout>2s` noise on different cases each
run; every timed-out case passed individually. The recorded run above is
the clean rerun to 0 violations within wall 39.7s <= 45s.

## Baselines rerun verbatim

Log: `logs/phase-fuzzfix24-baseline.log`

- FUZZFIX3-final stage rc0 13 patched + verify PASS 13: True
- STAGE9 merged9 differential 13==13 summary={'inf_total': 13, 'pil_ext_patch': 'APPLIED', 'aud_patch': 'APPLIED', 'mcfg_patch': 'APPLIED', 'patched_inf_count': 13, 'sec07150_subsys_lines': 20, 'checklist_total': 59, 'ready_count': 7, 'gap_count': 0, 'no_inf_count': 52} identical=True
- TSC1_hid=STFT556A UFS0_hid=QCOM24A5 QCOM24A5_verdict=NO-INF-INBOX-STORAGE
- BASELINE PASS

Seed method: FUZZ3 reverse-derived 13-INF subset (66930B) in scratch;
merged8 sha `4109e684e25d4f231651739b20a1c625d8bd8737fc03b4eb548eb0c7f4aba4d4`,
merged9 sha `c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b`.
Valid-input behavior unchanged: 13==13 staged bytes/checklist, TSC1 and
QCOM24A5 binds intact.

## Deliverables

- `FUZZ24-AUDIT.md`, this file, `scripts/test-fuzzfix24.py`
- `logs/phase-fuzzfix24-fuzz.log`, `logs/phase-fuzzfix24-baseline.log`,
  `logs/phase-fuzzfix24-repro-prefix.log`,
  `logs/phase-fuzzfix24-repro-postfix.log`
- Fixed `scripts/stage-drivers.py` (sha above)
- Scratch `tmp/phase-fuzzfix24/` removed and verified absent by harness.
