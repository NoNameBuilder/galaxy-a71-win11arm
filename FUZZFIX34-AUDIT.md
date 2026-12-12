# FUZZFIX34-AUDIT — fixes to scripts/wim-stage.py from FUZZ34

End sha256 `01e0453b0748a692297ca13058d680ced207ad174d35a55e538645d5058c0dc9`
(start `1d4825c7…83042`, 215→321 lines). Post-fix rerun seed 20261246:
`cases=169 violations=0 elapsed=17.8s` (logs/phase-fuzzfix34-post.log, rc0).

## Violations found pre-fix (28 tool lines / 17 cases) and root cause

One class dominates: **no top-level error handling and no pre-validation** —
filesystem errors escape as raw Tracebacks (rc1 but with traceback), and
symlink/overlap/index paths write or copy in places the contract forbids.

| case(s) | pre-fix behavior | class |
|---|---|---|
| d-outdangle, d-outparentfile, d-outnoperm | Traceback: `mkdir` FileExists/NotADirectory, `iterdir` PermissionError | TRACEBACK |
| e-dest-is-file | Traceback `NotADirectoryError` from `shutil.rmtree(dest)` on a file (re-inject REPLACE broken) | TRACEBACK+RC |
| e-dest-dangling | Traceback FileExistsError from `copytree` onto dangling symlink | TRACEBACK+RC |
| e-pkg-fifo / e-pkg-brokenlink / e-pkg-cycle | Traceback `shutil.Error` (named pipe / dangling source / ELOOP via link loop) **after partial copy into tree** | TRACEBACK+CHANGED-ON-REFUSE |
| e-repo-is-file | Traceback FileExistsError `repo.mkdir(exist_ok=True)` on a file | TRACEBACK |
| e-noinf | rc1 refuse but `repo.mkdir` already created DriverStore/FileRepository dirs | CHANGED-ON-REFUSE |
| e-repo-symlink-escape ×2 | rc0, injected **through symlinked FileRepository into outside sentinel dir** | SENTINEL-CHANGED (write escape) |
| e-overlap-eq / e-overlap-anc | Traceback `shutil.Error` ENAMETOOLONG; recursive self-copy created 494 nested paths under tree (`--drivers` ==/ancestor of `--tree`) | TRACEBACK+CHANGED-ON-REFUSE |
| e-unreadable | Traceback PermissionError from `iterdir` in package scan | TRACEBACK |
| f-idx999-outwim | rc1 but UPDATE-COPY left a full WIM copy at `--out-wim` | STALE-ARTIFACT |
| f-outwim-parent-file | Traceback FileExistsError `target.parent.mkdir` | TRACEBACK |
| f-outwim-is-dir | rc1 only by accident: `copy2` copied the WIM *into* the dir, wimlib then failed on a directory path (found by inspection; stale-check added to fuzzer, PASS post-fix) | STALE-ARTIFACT |
| f-wimrodir | Traceback PermissionError writing `<wim>.wimstage-cmds.txt` beside a WIM in a read-only dir | TRACEBACK |
| f-pkg-symlink-escape | rc0: symlinked pkg escaping `--tree` read from outside sentinel dir into the WIM | RC (escape accepted) |

Minimized repros (pre-fix build):
1. idx-oob stale copy: `wim-stage.py update --tree T --wim W --index 999 --out-wim O` → rc1, `O` exists.
2. dest-file traceback: put a regular file at `…/FileRepository/PkgA`, run inject → `NotADirectoryError` traceback.
3. escape write: `ln -s SENTINEL tree/Windows/System32/DriverStore/FileRepository`, run inject → rc0, files appear in SENTINEL.
4. overlap recursion: `inject --tree T --drivers T` (T has a root `.inf`) → self-nesting copytree, ENAMETOOLONG traceback, hundreds of new paths.
5. fifo traceback: driver package containing a fifo → `shutil.Error: … is a named pipe` traceback, partial pkg left in repo.

Not violations (pre-fix PASS, guarded anyway): pkg names with `\n` in update
(wimlib aborts parse, WIM unchanged — see FUZZ34 Limits §3); WIM symlink members
(wimlib extracts as links, sentinel intact); 36 byte-flip mutations (rc1 or
byte-identical extraction); fifo as `--wim` (clean rc1, no hang).

## Fixes (all in scripts/wim-stage.py, minimal guards only)

- L68-89 `image_count()`/`check_index()`/`inside()`: parse `Image Count:` from
  `wimlib-imagex info`; refuse index <1 (unchanged msg), unreadable/truncated WIM,
  or index > count — **before** any mkdir/copy (apply L97-100, update L244-247). Fixes f-idx999-outwim root cause + corrupt-WIM early refuse.
- Apply L112-131: dangling-symlink `--out` explicit refuse; on wimlib failure remove
  the proven-empty out contents (rmtree if we created it, else clear children) — no partial install.
- Inject L150-156: containment — `repo.resolve()` must be inside `tree.resolve()`,
  and an existing non-dir repo is refused. Fixes e-repo-symlink-escape (×2), e-repo-is-file.
- Inject L168-214: compute all (src,dest) jobs first (collision rename unchanged);
  validate **before any copy and before `repo.mkdir`**: src/dest overlap both
  directions refuse (e-overlap-eq/anc); recursive scan refusing symlink cycles,
  broken symlinks, non-regular files (fifo/device/socket) (e-pkg-fifo/brokenlink/cycle).
  Fixes e-noinf changed-on-refuse (mkdir moved after validation, L213). Unreadable
  dirs now surface via the main OSError catch (e-unreadable).
- Inject L216-224: REPLACE semantics fixed — symlink or non-dir dest is `unlink()`ed
  (link itself, never its target), real dir is `rmtree`d. Fixes e-dest-is-file/dangling/symlink.
- Update L248-263: same repo containment; pkgs with `\n`/`\r` in name or resolved
  path refused; pkgs resolving outside `--tree` refused (f-pkg-symlink-escape).
- Update L264-271, L286-288: `--out-wim` that is a directory refused before copy
  (f-outwim-is-dir); a copy **created by this run** is unlinked if `wimlib update`
  fails (f-idx999-outwim belt-and-braces alongside index pre-check).
- `wim_quote` L62: quote-trigger set widened to `\n\r` (defense in depth).
- `main()` L314-318: `except OSError → FAIL … rc1` (covers remaining mkdir/copy2/
  cmdfile-write/iterdir errors: d-outparentfile, f-outwim-parent-file, f-wimrodir).

Residual (stated): if `--out-wim` **pre-existed**, `copy2` overwrites it before
update runs; a later wimlib failure cannot restore the old file (only the
newly-created-copy case is rolled back). TOCTOU swaps between check and use remain.

## Verification

- Fuzz rerun same seed: 169 cases, **0 violations**, 17.8s (post.log). All
  pre-fix violation cases now rc1-clean (or rc0 for dest-REPLACE) with watched
  trees/WIMs/sentinels unchanged.
- Baseline SUITEFIX2 `scripts/test-preinjected-wim.py`: **PASS rc0, 103 PASS**
  (logs/phase-fuzzfix34-baseline-preinjected2.log). First attempt rc1 with sole
  FAIL `regression-test-production-e2e` = `[Errno 17] File exists:
  tmp/phase-prodimg2/test` — stale foreign-lane scratch, not wim-stage
  (its own 102 wim-stage/builder checks PASSed, SNAP-END shas unchanged);
  rerun after that dir cleared → ALL PASS verbatim.
- Baseline `scripts/test-wim-stage.py --seed-only`: PASS rc0, ALL PASS, 0.9s
  (baseline-wimstage-seedonly.log). Full mode embeds test-production-image.py
  regression (>minutes); seed-only covers capture→apply→inject→update→reapply→seed-corrupt.
- Harness `scripts/test-fuzzfix34.py`: live spots index-oob refuse token,
  symlink-member sentinel, repo-escape refuse, dest-symlink REPLACE, fifo refuse,
  update-oob no-copy, baseline --seed-only (0.9s). Normal: ALL PASS rc0
  (harness.log, 1.7s wall). `--seed`: FAIL rc1 `seed-index-oob-flipped-expectation`
  (harness-seed.log). Post-cleanup rerun: ALL PASS rc0 (harness-rerun.log);
  scratch `tmp/phase-fuzzfix34/harness-work` + `tmp/phase-wimstage` verified absent.
- Scratch `tmp/phase-fuzzfix34/` removed at lane end, verified absent (see brief).
