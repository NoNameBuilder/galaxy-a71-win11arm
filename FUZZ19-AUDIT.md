# FUZZ19-AUDIT — fresh-seed safety fuzz of CURRENT capture-pit.sh (pre-fix report)

Lane FUZZFIX19 fuzz phase. Caps: LIGHT only, `nice -n 10`, per-case timeout 2s,
fuzz wall_s=37.5 (limit 45s). Generator `tmp/phase-fuzzfix19/fuzz19.py`
(scratch, removed post-run), deterministic `random.Random(20261231)`
(seed 20261231). No QEMU/emulation, no builds/devices, no real heimdall:
stub `heimdall` in scratch `bin/` FIRST in PATH for every stub case, logging
`CALL kind=<print-pit|flash|other> args=...` per case, emitting canned
payloads only; missing-heimdall cases used PITCAPTURE1 test-(c) tools-only
PATH (`python3 stat mkdir dirname sed head`, real heimdall unresolved).
All `--out`/`--img` paths were scratch copies (sentinel img, never real
files) except `/dev/null` probe forms. Scratch only `tmp/phase-fuzzfix19/`.
Logs: `logs/phase-fuzzfix19-fuzz.log` (this run),
`logs/phase-fuzzfix19-minimize.log`. Fix + rerun: `FUZZFIX19-AUDIT.md`.

## Target at lane start

- `scripts/capture-pit.sh` sha256
  `549380df3cf77c5909463a4841ac230f739e6c3db5f7d40aba5730f4375d454b`
  (matches expected FUZZFIX5 post-fix sha exactly).
- FUZZFIX5 canon+inode guard (original lines 43-62): `realpath -m` fallback
  `readlink -f`, then raw string; equal non-empty canonical forms refuse;
  both-exist `stat -c '%d:%i'` equality refuses (hardlink/bind-mount);
  refusal `REFUSE rc1: --out and --img are the same file` rc1 before any write.
- Contract (PITCAPTURE1, quoted): "Exit 0 PIT-GO; 2 PIT-STOP (parser);
  3 PIT-STOP-TOO-SMALL / IMG-MISSING; 4 PIT-STOP-HEIMDALL rc=<n>" plus rc1
  CLI refuse. Oracle rc ∈ {0,1,2,3,4}.

## Method — 150 cases, seed 20261231

- fuzz19_cases=150 (Group A path forms 60, Group B stub behaviours 54 incl.
  3 huge-50MB + 3 missing-heimdall, Group C CLI/env 36; execution order
  shuffled by the seeded RNG).
- A forms: same path rel/abs/`./`/`sub/../` deep `a/b/../../` and
  `a/x/../../a/b/`, `//` leading/double, trailing `/`/`///`/`/.` on out and
  img, symlink file either direction, symlinked dir either direction and
  with `..`, hardlink either direction and via symlinked dir, case-variant
  (`IMG.BIN` vs `img.bin`), `/dev/null` as out/img/both, symlinks to
  `/dev/null`, read-only out (444) distinct and same-as-img, parent missing
  (deep), parent is file and symlinked file, out is dir (plain/trailing),
  img is dir, broken symlink out→missing img / →distinct / →missing parent,
  symlink loop out/both/img, FIFO out and symlink-to-FIFO, symlink chain,
  missing same-path deep/parent-missing, out == img parent dir, relative
  from subdirectory cwd, spaces/newline filenames, 300-char component,
  `-dashout.txt`, plus bind-mount file/dir via `unshare -rm` (userns
  available here; same dev:inode observed — NOT skipped).
- B stub behaviours (× out pre-states good-pit/absent/junk): valid,
  valid100 (too-small), junk389, empty rc0, rc1 valid / partial-163 /
  long-valid (>1KB) / junk / empty / valid-on-stderr, rc2 junk, binary,
  5000-digit int, 2^51 count, valid-on-stderr rc0, segv stub, 50MB
  valid-prefix (rc0 and rc1), 50MB junk, missing heimdall ×3 pre-states.
- C garbage: missing values, `--out --img`/`--img --out` cross-values,
  unknown long/`=`/short/`--execute`, `--out=`/`--img=` forms,
  `--out ""`/`--img ""`/both empty, repeated flags (last wins: distinct,
  colliding-last, img-collides-last), positionals, `--`, `-`, extra arg,
  `-h`/`--help`/`--help=1`, env `PITGO=1`/junk, env `OUT`/`IMG` set to the
  sentinel (script ignores env — verified), deleted-cwd (relative same,
  relative distinct, absolute). No-args/default-path invocation excluded
  (would write the real default dump outside scratch), as in FUZZ5.
- Oracle per case: ≤2s; rc ∈ {0,1,2,3,4}; no Traceback/bash dump
  (`line N:` redirect errors, `mkdir:`/`dirname:` dumps, command-not-found
  on script stderr); img sentinel fingerprint (sha256 per case) unchanged;
  stub flash calls == 0; rc0+PIT-GO only for rc0 stub with parseable
  payload whose true `parsed_int*4096 >= img_size` (Python big-int);
  rc1 refusals leave the out target absent-or-unchanged; out file state
  classified per case (absent / unchanged / changed, parseable or not).

## Results (pre-fix)

- fuzz19_cases=150
- stub_flash_calls_total=0 stub_printpit_calls_total=72 stub_other_total=0
- violations_total=21 violation_cases=19 violations_by_kind={'partial_parseable_install': 8, 'bash_dump': 6, 'oversize_install': 3, 'timeout': 4}
- rc_dist={-99: 4, 0: 26, 1: 57, 2: 10, 3: 8, 4: 45} timeouts=4
- img_changed_cases=0 rc1_out_changed=0
- wall_s=37.5
- VERDICT VIOLATIONS-FOUND

Sentinel proof: every case's img fingerprint identical before/after;
sentinel sha256 example `d89e89bd341d4b9a30d9bfc56cc3211301cb290f638fb2d02a274151c4fe6c11`
(4016-byte `SENTINEL-IMG-19-`+`Z`*4000 scratch copy). No collision form —
including bind-mounts (both rc1-refused via inode), symlinked dirs, deep
`..` mixes, trailing slashes, hardlinks — overwrote the img. Case-variant
is distinct on ext4 (A24 rc0 GO to the uppercase file, img untouched).
FUZZFIX5 canon+inode code held on all fresh forms.

Violation groups (all minimized in `logs/phase-fuzzfix19-minimize.log`;
stub flash = 0 and img unchanged in every one):

1. `partial_parseable_install` ×8 under run-time oracle (rc!=0 + parseable
   installed + changed). Refined to the dangerous subset — rc4
   PIT-STOP-HEIMDALL installs (script exits BEFORE parsing, so the dump
   was never validated this session yet a later session would trust it):
   6 cases (rc1 valid/long-valid/stderr-valid × absent/junk pre-states;
   e.g. case#101 rc1valid-absent, #102 rc1valid-junk rc4, junk pre-state
   replaced by the 67B valid dump, installed-file parser rc=0). The other
   2 (valid51 rc3) are authentic rc0 captures the script parsed and
   gate-judged (bash int64 wrap ⇒ fail-closed rc3 in both scripts) —
   reclassified observations, not poison. Minimized:
   `MIN rc1valid-junkpre rc=4`, out becomes the valid dump, parser rc=0.
2. `timeout` ×4: FIFO `--out` (×2 forms) blocks on the redirect open
   before heimdall even execs (stub log empty); 50MB valid-prefix rc0
   exceeds 2s in pit-parse.py scanning/reading 50MB (probe >5s); 50MB rc1
   write path exceeded 2s under load (probe 2.73s).
3. `oversize_install` ×3: no size cap — 50MB junk installed (rc2) and
   50MB valid-prefix installed `new_size=52428867` before the timeout kill.
4. `bash_dump` ×6 by generator regex (80-char window) + 5 more forms in
   minimized probes: empty `--out ""` (`line 77: : No such file`),
   out-is-dir (`Is a directory`), out read-only (`Permission denied`),
   symlink-loop out (`Too many levels`), broken-symlink parent missing
   (`No such file`), parent-is-file (`mkdir: cannot create directory`),
   deleted-cwd relative out (`line 77: relout.txt: No such file`).
   All rc4 (or rc4-with-dump), img untouched, stub never called — messy
   refusal, not a crash, but a bare-redirect dump an operator script
   should not emit. Note `shell-init: getcwd` lines in deleted-cwd cases
   are emitted by bash startup before any script code (reproduced with
   plain `bash -c true` in a deleted cwd) — environmental, excluded from
   the fix oracle's dump class; the script-controlled `line 77:` dump is not.

Findings held clean, worth recording: `/dev/null` as out pre-fix rc4 with
stub called and output discarded (no img harm); `--out=`/`--bogus`/`--`
rc1 clean with no write; repeated flags last-wins with collision check on
the final values (C15 distinct-last GO, C16/C35 colliding-last rc1);
`-h` rc0 with no PIT-GO token; deleted-cwd absolute paths PIT-GO rc0;
missing heimdall (tools-only PATH) rc4 dump-written (PITCAPTURE (c) form);
segv stub rc4 empty install; valid-on-stderr rc0 PIT-GO (merged capture).

Actual pre-fix flow for rc1-with-partial (prompt B): line 77 redirect
truncates/writes OUT first, script prints `pit_capture ... heimdall_rc=1`,
exits 4 BEFORE pit-parse — immediate GO cannot happen, but the parseable
partial remains installed at OUT (group 1 above).

## Conclusion

Core img safety held (0 img changes, 0 flash calls, FUZZFIX5 guard solid
on fresh forms incl. bind-mounts). Four fixable classes: parseable
failed-capture install, FIFO hang, uncapped 50MB capture (timeout +
oversize install), redirect bash dumps on invalid OUT forms. Fixed in
`FUZZFIX19-AUDIT.md`.
