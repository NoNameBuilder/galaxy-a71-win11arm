# FUZZFIX23-AUDIT — fixes for FUZZ23 groups in scripts/extract-stock-drivers.py

Caps compliance: Python stdlib only, `nice -n 10`, per-case 2s, rerun
loop wall_s=20.5 (≤45s), gen_plus_loop_wall_s=21.1. No emulation/
build/network. Scratch only `tmp/phase-fuzzfix23/` (removed post-run;
harness asserts absent). Start sha256
`c437d61a6c55d35d981f9087e33945dfe11641cb1eae6659f4673e691dc50916`,
end sha256 `dc738dd0d50464b4e453e72ede936020e479701bc0176d3ca2464d952bd520a4`
(`scripts/extract-stock-drivers.py`).

## Fixes per group (post-fix line refs)

- G1 refuse-write-before-parse: parse first, write-plan second,
  mkdir last. `fv = inner_fv(image)` + `entries = list(files(fv))`
  now precede any creation; driver/raw targets are precomputed as
  `plan`/`raw_plan` lists and `out.mkdir` runs only `if plan or
  raw_plan:` — no-FV, cap, unsafe-path and zero-found cases create
  nothing. (Mkdir failure keeps FUZZFIX3 token
  `FAIL: cannot create out dir ...`.)
- G2 symlink-traversal: `_contained(base, target)` (resolve +
  `relative_to`, realpath-prefix containment) and `_check_target`
  preflight every planned write before ANY write: driver targets
  contained in resolved out, raw targets contained in resolved
  `out.parent` (`out.parent / 'RawFiles'` subtree via RAWFILES rel);
  existing intermediate components must be dirs (symlink-to-dir
  inside base allowed, escaping resolve refused `FAIL: unsafe
  output path ...`), writable (`os.access W_OK`), leaves must not
  be dirs. Member names need no normalize step: output paths are
  built only from hardcoded `DRIVERS`/`RAWFILES` constants and the
  containment check rejects any constant that ever escaped.
- G3 write-traceback: preflight above refuses file-in-place-of-dir /
  leaf-is-dir / unwritable-dir clean rc1 before writes; remaining
  mkdir/write `OSError` wrapped → `FAIL: cannot write output under
  {out}: ...` rc1. Read-only out fails at first driver mkdir,
  wrapped, zero files written.
- G4 input-inside-output: before parsing, refuse when the resolved
  image lies inside resolved out or resolved `out.parent/RawFiles`
  (`FAIL: image inside output dir ...`) — covers out==image,
  out==image-parent, out='' (cwd), and image-at-driver-path; input
  bytes are never overwritten (docstring invariant enforced).
- G5 bomb-cap: `MAX_DECOMPRESSED = 64 * 1024 * 1024` (67108864).
  `inner_fv` decompresses each gzip candidate with
  `max_length=budget+1` against a cumulative budget across all
  candidates; exceeding it exits rc1
  `FAIL: decompressed firmware exceeds 67108864-byte cap`. A
  complete FV inside the capped prefix is still returned (FV+
  100MB-zeros case rc0 writing only the FV slice). Declared FV
  length remains bounded by decompressed length (existing check).
  Tradeoff stated: >64MiB of junk candidates before a valid stream
  now fails closed; real xbl streams are far below cap.

## Verification

| check | result |
|---|---|
| FUZZ23 seed rerun 20261235 (logs/phase-fuzzfix23-run-postfix.log) | cases=154 violations=0, VERDICT NONE-FOUND, wall_s=20.5, rc_dist {'0': 45, '1': 109} (7 pre-fix rc0 now clean rc1: 4 symlink-G2 + 129/132/133 G4) |
| controls every 25th (0,25,50,75,100,125,150) | rc0, all 42 efi/depex/inf + 3 raw contents byte-exact |
| FUZZFIX3 extract baseline (exact documented method: synthetic 65544B FV, `_FVH`@0x28, length@0x20, header_len 56, ext 0, 42 drivers + 3 raws, gzip) | rc0 `extracted 42 drivers, missing 0: none` (logs/phase-fuzzfix23-baseline.log); FUZZFIX3 error tokens preserved (`cannot create out dir`, `no DXE firmware volume found`) |
| bomb probe (logs/phase-fuzzfix23-bomb-postfix.log) | 100MB-zero gzip: rc1 `exceeds 67108864-byte cap`, dur 0.48s→0.18s, child_maxrss_KiB 219428→153844 (bounded by cap; pre-fix scaled with expansion) |
| many-candidates case043 | rc1 cap token (cumulative budget), no out created |
| symlink cases 144-147 | rc1 `FAIL: unsafe output path ...`, sentinel trees byte-unchanged, zero writes |

Pre-fix baseline for comparison (logs/phase-fuzzfix23-run-prefix.log):
cases=154 violations=58 kinds={'refuse_write': 49, 'input_modified': 1,
'traceback': 4, 'traversal': 4}, wall_s=25.5, VERDICT VIOLATIONS-FOUND.

Rerun uses the identical fuzzer/oracle (seed 20261235, sentinel
hashing every case, input-hash check, refuse-write check, control
byte-checks). Legitimate behavior unchanged: valid synthetic and
embedded-valid archives extract identically (same rows/raws stdout
shape); partial missing-driver rc1 still writes found drivers
in-zone (documented contract, not a refuse case).

## Deliverables

FUZZ23-AUDIT.md, FUZZFIX23-AUDIT.md (this file),
`scripts/test-fuzzfix23.py`, `logs/phase-fuzzfix23-run-prefix.log`,
`logs/phase-fuzzfix23-run-postfix.log`,
`logs/phase-fuzzfix23-bomb-prefix.log`,
`logs/phase-fuzzfix23-bomb-postfix.log`,
`logs/phase-fuzzfix23-baseline.log`,
`logs/phase-fuzzfix23-harness.log` (seed rc1 + post-cleanup PASS),
fixed `scripts/extract-stock-drivers.py`. Scratch
`tmp/phase-fuzzfix23/` removed; harness asserts absent.
