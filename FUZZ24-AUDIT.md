# FUZZ24-AUDIT — PYTHON-ONLY fuzz of scripts/stage-drivers.py

Lane: FUZZFIX24. Target: `scripts/stage-drivers.py` (start sha256
`9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5`).
Fuzzer: scratch-only deterministic runner, seed `20261236`, `nice -n 10`,
2s per-case timeout, no network, no QEMU/emulation, no builds.
Scratch src subsets only (FUZZ3 reverse-derived 13-INF seed, 66930B);
nothing staged into the real `vendor/` tree.

## Counts

- total_cases=156
- stage_cases=64 verify_cases=98 control_cases=6
- mutated_descriptors=150 A=18 B=26 Cverify=92 Cstage=14
- rc_dist_stage={0: 37, 1: 27} rc_dist_verify={0: 12, 1: 86}
- fuzz_cases_wall_s=39.7
- Post-fix verdict: violations_total=0, VERDICT NONE-FOUND
- Log: `logs/phase-fuzzfix24-fuzz.log`

Cases 25/50/75/100/125/150 are valid-subset controls: stage rc0 with
`staged 13 INFs (13 patched)` plus verify `VERIFY PASS: 13 INFs` every time.

## Categories

- A DSDT lies (18): delete TSC1 Device block, delete random Device block,
  duplicate Device block, duplicate TSC1 block, duplicate HID value,
  HID regex-metachar token, `_HRV` huge hex (up to 5000 digits), huge
  decimal, padded hex/dec, negative/float/underscore tokens, truncate,
  empty, directory, missing, binary garbage, FIFO, IRQ-token mutation.
- B INF lies (26): binary garbage (random/range) on patch target and
  non-target, UTF-16LE/BE valid and truncated, missing sections, empty,
  BOM-only, LF-only, UTF-8, mixed CRLF/LF, 5MB valid non-target,
  5MB garbage target, symlink target/non-target to outside sentinel,
  broken symlinks, symlinked dir with valid INF, symlink loop,
  read-only target/non-target/dir, unreadable target, `_HRV`-line formats.
- C manifest/out lies (106): 92 verify-mode cases (sha/size/path tamper,
  entry add/remove, corrupt/huge/duplicate-key/duplicate-path manifests,
  bad entry shapes, staged-INF tamper/missing/extra/unreadable,
  out missing/file/empty, manifest missing/dir, traversal and
  noncanonical entries, allowlisted extra, reordered valid, unknown
  field) and 14 stage-out cases (`out==src`, out nested in src, src
  nested in out, out is file, out symlink to sentinel dir, broken-symlink
  out, out parent is file, pre-seeded out, manifest is dir / parent is
  file / symlink, read-only decoded work dir, patch `../` traversal
  against a UTF-16 sentinel, over-long out name).

## Oracle

Every case snapshots a sentinel file+dir and (stage cases) the full src
tree (lstat targets, hashes, modes) before running. A violation is any of:
rc outside contract {0,1}, `Traceback` in output, timeout >2s, sentinel
changed, src changed, or rc differing from the kind's expected clean
outcome (rc0/rc1/any). Controls additionally require 13 patched + verify PASS.

## Pre-fix violations found (minimized repros)

Repros run against the start-sha script copy and the fixed script;
logs `logs/phase-fuzzfix24-repro-prefix.log` /
`logs/phase-fuzzfix24-repro-postfix.log`. Each prefix line below is the
pre-fix behavior; postfix is clean rc0/rc1 with no Traceback and
sentinel/src unchanged. 17 minimized repros, 9 bug groups:

1. `_HRV` 5000-digit hex: `repro hrv-hex-huge rc=1 traceback=True`
   (ValueError serializing checklist at manifest write). Postfix rc0.
2. Overlap: `repro out-eq-src rc=1 traceback=False sentinel_changed=False src_changed=True`
   (src tree destroyed/recreated), `repro out-inside-src rc=1 traceback=True`
   (KeyError), `repro src-inside-out rc=1 traceback=True`
   (FileNotFoundError after fresh_tree deleted src). Postfix clean rc1 overlap FAIL.
3. Read-only patch-target INF: `repro readonly-target rc=1 traceback=True`
   (PermissionError on staged write). Postfix rc0 (target chmod |0o200).
4. Unreadable src INF: `repro unreadable-target rc=1 traceback=True`
   (PermissionError at before-hash). Postfix clean rc1 FAIL.
5. Broken symlink / symlink loop / symlinked dir in src:
   `repro broken-symlink-extra rc=1 traceback=True` (shutil.Error),
   `repro symlink-loop rc=1 traceback=True` (shutil.Error),
   `repro symlink-dir-valid rc=1 traceback=True` (KeyError).
   Postfix clean rc1 FAILs.
6. Binary garbage patch target: `repro binary-garbage-target rc=1 traceback=True`
   (UnicodeEncodeError, surrogateescape text written as utf-8).
   Postfix clean rc1.
7. Patch traversal: `repro patch-traversal-binary rc=1 traceback=False sentinel_changed=True`
   (sentinel outside staging overwritten before git apply rejected;
   absolute targets raised FileNotFoundError traceback in probes).
   Postfix clean rc1 `FAIL: patch target escapes staging`, sentinel unchanged.
8. Manifest symlink: `repro manifest-symlink rc=0 traceback=False sentinel_changed=True`
   (sentinel overwritten with manifest JSON). Postfix clean rc1.
9. Verify tamper PASS + work-dir traceback:
   `repro verify-full-dupkey rc=0 traceback=False` (duplicate key, bad sha hidden),
   `repro verify-duppath rc=0 traceback=False` (bad-sha entry shadowed),
   `repro verify-unreadable rc=1 traceback=True` (PermissionError),
   `repro work-dir-ro rc=1 traceback=True` (uncaught rmtree PermissionError).
   Postfix all clean rc1 VERIFY FAIL / FAIL, no Traceback.
