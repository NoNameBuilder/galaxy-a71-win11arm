# SUITEFIX2-AUDIT — fix 3 REAL-HARNESS-BUG tests (SUITETRIAGE2 spec)

Caps honored: LIGHT only (`nice -n 10`), NO emulation/QEMU, NO EDK2 builds
(no builder invocation inside these harnesses triggers a firmware build;
builder runs are stdlib GPT+raw-copy executes on tiny fixture ISOs,
≤120s/harness timeout-guarded). Python stdlib only. Scratch only
`tmp/phase-suitefix2/` for this lane (removed at delivery, verified
absent). Retained reports NEVER modified (shas below, unchanged
pre/post): RUN1 `tmp/phase-runner1/full-report.json` 453991B
`332ba2359005aa4bb5e9e128b94dfb85cbbf9b9ea8cf3f7317707bc0a9fa5256`;
RUN2 `tmp/phase-suiterun2/full-report.json` 458656B
`7065af5be3d365f68b02ea519a70f897db7b153a6d7a144da1076f39beca8b22`;
RUN3 `tmp/phase-suiterun3/full-report.json` 241314B
`ca62b1d301020802419f0b43faa8d7b23cb15ece4987acee89ea8cdd69286f28`.

Pattern-fix shas (actuals, match SUITETRIAGE2): `scripts/suite-report.py`
`aef92f901e38aa5fbe0eae3055f82b88ce87921de2a1ea42e7446b6a346a70c9`,
`scripts/run-host-tests.py`
`728632f5f595130f0f744645d5c2c383e8cc1e9161e5e2ba655bbbd09b31809e`.
Builder sha drifted mid-lane by a concurrent lane (+8 lines: stdout
reconfigure, empty-ISO refusal; CLI unchanged):
`da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49` (lane
start) → `24ad2d4334c9c62850addd8477e066d7db62b2aa0c3c913211a6b1219690abb7`.

## Root cause (all 3): PRODIMG1 replaced the builder under the harnesses

`scripts/make-production-image.py` was deliberately replaced by PRODIMG1
(git `d0d66e8`, 688-line diff): prior 29210B subprocess builder
(xorriso/7z/mtools/mkfs.ntfs/wimlib; `--fd/--drivers-dir/--manifest/
--work-dir/--wim-stage-dir/--wim-index/--apply-wim`) → stdlib GPT-only
tool. PRODIMG1-AUDIT.md: "This lane replaces it at the same path per the
stdlib-only spec. Its old regression `scripts/test-production-image.py`
... is outside this lane's deliver list and was NOT run; CLI
compatibility with it is not claimed." SEAMFIX1 then removed the
pre-created `pe` entry (userdata covers the future pe region). Current
builder contract (quotes): L93-105 args are only `--iso/--out/
--size-bytes/--dry-run/--execute/--windows-bytes/--allow-small-iso/
--force` — no `--work-dir`, no `--fd`, no `--wim-index`; L26-28 "no
FAT32/NTFS formatting and no WIM/ESD extraction/apply -- raw ISO bytes
copy only"; L218-219 LIMIT line repeats it; L172-174 "no pe entry here.
userdata starts right after Windows and includes the future pe region".
SUITETRIAGE2 classified all 3 REAL-HARNESS-BUG (0 pure REAL-BUG) with
spec: migrate invocations to current CLI following
`scripts/test-prodimg-payload.py` (`--execute/--allow-small-iso/--iso/
--out`). No product script was edited in this lane (concurrent builder
+8 lines above is not this lane; it adds no `--wim-index`, so the
preinj product leg stays harness-side: index selection is owned by
`scripts/wim-stage.py apply --index` L197, proven directly).

## Case 1 — test-dsdtfix.py (cascade; brief's fd-build/disk-gate leg N/A)

- Repro rc1 (`logs/phase-suitefix2-repro-dsdtfix.log`): own checks PASS
  (`PASS candidate-merged8-present acpi/merged8/a71-merged8.dsl`,
  stage-drivers verify, internal seed); sole fail
  `FAIL test-production-e2e-rc0 exit=1` — inherits e2e stale CLI
  (SUITETRIAGE2 row 4 verbatim).
- Root cause: dsdtfix invokes NO builder/FD-build directly; its only
  subprocesses are `stage-drivers.py --verify` and
  `test-production-e2e.py` (timeout was 1800s). The FDFIX1 disk-gate /
  `fd-build-windows11.sh` CLI leg therefore does not arise here (no FD
  build invoked; disk avail 36GB at run time).
- Fix lines: 1 line — e2e subprocess `timeout=1800` → `timeout=120`
  (lane cap). Everything else unchanged; fixed by Case 3.
- Proof: rc0 `ALL PASS`, 4 top-level PASS, 19.2s
  (`logs/phase-suitefix2-dsdtfix-run1.log`); `--seed-only` rc1 by
  design (unchanged: seeded candidate assert must FAIL,
  `logs/phase-suitefix2-dsdtfix-seedonly.log`).

SUITEFIX2-CASE test-dsdtfix.py=PASS

## Case 2 — test-preinjected-wim.py (`--wim-index` spec)

- Repro rc1 (`logs/phase-suitefix2-repro-preinj.log`, all wim-stage
  segments PASS): `make-production-image.py: error: unrecognized
  arguments: --work-dir ... --fd ... --drivers-dir ... --manifest ...
  --wim-stage-dir --wim-index 1 --wim-stage-out ...` (L372/389/412/527
  old calls) + `FAIL wim-index-flag-exists MISSING-FLAG:
  scripts/make-production-image.py has no --wim-index flag; required
  spec: --wim-index N ... forwarded to wim-stage.py apply --index N`.
- Root cause: current builder has no `--wim-index` handling at all
  (L93-105 arg list above; LIMIT L218-219). Edition-index selection
  lives in `scripts/wim-stage.py`: L197 `p.add_argument("--index",
  type=int, default=1)` (apply). Harness already proves index selection
  there (`multi-idx1-marker1-only` / `multi-idx2-marker2-only` direct
  applies — both PASS live before and after).
- Fix lines (harness only): docstring re-scoped to current contract;
  tool gate xorriso+wimlib-imagex only (mtools/mkfs no longer consumed);
  FD/`--fd` snapshot block dropped (builder does not consume FD);
  `run_builder` → current CLI via new `builder_args()` helper
  (`--iso/--out/--execute/--allow-small-iso/--size-bytes <builder
  minimum for this ISO>/--force`, timeout 120); main leg asserts
  slice-verify/PAYLOAD/no-pe/LIMIT + `assert_builder_image()` (GPT
  ESP+Windows+userdata, ESP `A71PRODIMG1 PLACEHOLDER` marker, Windows
  slice sha == ISO window sha, userdata zeroed incl. future pe);
  builder-staged-tree/idempotent asserts replaced by the pre-existing
  wim-stage-layer round-trip + re-inject idempotency checks (owner of
  injection is now wim-stage, unchanged code); seed leg = wim-stage
  corruption carry (unchanged) + clean-driver re-inject REPLACE heal at
  wim-stage layer (`seed-wstage-reinject-repairs-corruption`) + builder
  raw-copy of seed ISO; `--wim-index` MISSING-FLAG FAIL replaced by
  honest current-CLI checks (`builder-current-cli-no-wim-index`,
  `builder-rejects-wim-index-arg` rc1 unrecognized) + raw-copy leg for
  the 2-image ISO; nested e2e regression kept (timeout 120); scratch
  self-cleanup on exit (matches dsdtfix pattern).
- Proof: rc0 `ALL PASS`, 103 PASS / 0 FAIL, 35.1s
  (`logs/phase-suitefix2-preinj-run1.log`, incl. nested e2e ALL PASS);
  `--seed-only` rc0 (`logs/phase-suitefix2-preinj-seedonly.log`).

SUITEFIX2-CASE test-preinjected-wim.py=PASS

## Case 3 — test-production-e2e.py (cascade root)

- Repro rc1 (`logs/phase-suitefix2-repro-e2e.log`): staging segment
  PASS (109 INFs, 766 files); root fail `FAIL builder-exit0 exit=1`
  from `error: unrecognized arguments: --work-dir ... --fd ...windows6
  --drivers-dir ... --manifest ... --wim-stage-dir --wim-stage-out ...`
  (L256/L343); cascades builder-log-*, image-exists, seed-build, both
  nested regressions. Its regressions are themselves dead live:
  `test-production-image.py` FAIL 0.3s (pre-PRODIMG1 harness) and
  `test-wim-stage.py` — own checks all PASS, sole live FAIL is its
  `regression-test-production-image` leg (`logs/phase-suitefix2-repro-
  wimstage.log`). Neither is in SUITEFIX2's 3-harness scope.
- Fix lines (harness only): same migration as Case 2 — current-CLI
  `builder_args()`, `assert_builder_image()` per SEAMFIX1 pe-geometry
  (no pe GPT entry; userdata ≥1638332+2048 sectors covering future pe;
  builder sha actual `24ad2d43…` above), ESP marker instead of FAT/mdir,
  Windows slice == ISO; staging segment kept as fixture evidence
  (stage-drivers still current; builder no longer consumes it);
  seed re-scoped to current contract (flip byte 10000 in tmp ISO copy →
  slice sha == corrupted window and != original window =
  mismatch-detected seed PASS); dead nested regressions dropped with
  INFO note (named follow-ups: fix `test-wim-stage.py` regression leg +
  retire/replace `test-production-image.py` — outside this lane);
  timeouts 1800→120; scratch self-cleanup on exit.
- Proof: rc0 `ALL PASS`, 49 PASS / 0 FAIL, 9.1s
  (`logs/phase-suitefix2-e2e-run1.log`); `--seed-only` rc0
  (`logs/phase-suitefix2-e2e-seedonly.log`).

SUITEFIX2-CASE test-production-e2e.py=PASS

## Proof table (live, `nice -n 10`, timeout ≤120s)

| Harness | Repro | Fixed run1 | Seed-only |
|---|---|---|---|
| test-dsdtfix.py | rc1 sole `test-production-e2e-rc0` FAIL | rc0 ALL PASS 19.2s | rc1 by design |
| test-preinjected-wim.py | rc1 unrecognized-args + MISSING-FLAG | rc0 ALL PASS 35.1s (103 PASS) | rc0 |
| test-production-e2e.py | rc1 builder-exit0 unrecognized-args | rc0 ALL PASS 9.1s (49 PASS) | rc0 |

Second consecutive runs: via `scripts/test-suitefix2.py` live reruns
(all 3, per-test 120s timeout) + post-seed-cleanup live rerun —
logs `logs/phase-suitefix2-harness.log`, `logs/phase-suitefix2-seed.log`,
`logs/phase-suitefix2-postcleanup.log`.

Adjacent baseline: `scripts/test-suitetriage2.py` rc0 live
(`logs/phase-suitefix2-suitetriage2.log`), UNEDITED — it classifies the
retained RUN2 report (historical, immutable), so its
`SUITETRIAGE2-POSTFIX-FAIL-REAL=3:...` token correctly stays 3; fresh
suite classification would show 0 for these names (SUITERUN4 lane can
prove later). Retained-report classifications unchanged: RUN2/RUN3
historical fail_real stays 3 for the named set (both reports sha-
unchanged above); only live harness behavior changed.

SUITEFIX2-FIXED=3:test-dsdtfix.py,test-preinjected-wim.py,test-production-e2e.py

## Files changed

- `scripts/test-production-e2e.py` (migrated; sha256 start `83eb8a8e…`
  → end `38a5bea2949dee5674692bee09e420f6da12cba40e3b4809fb65fcb6911402b5`)
- `scripts/test-preinjected-wim.py` (migrated; `998dc226…` →
  `38578d48ce8b1b6be4e723aee3332847768d11e3a024b002f06171a7d6354284`)
- `scripts/test-dsdtfix.py` (1 line: e2e timeout 120; `02698705…` →
  `fa264db8a736c332329a1152430ed5b758c43ce8333a1b39427c70c90cafbee0`)
- NEW `scripts/test-suitefix2.py` (live reruns + seed flip + tokens)
- NEW `SUITEFIX2-AUDIT.md` (this file), `logs/phase-suitefix2-*.log`
- Product scripts: NONE edited by this lane (builder +8-line concurrent
  drift noted above). Product bug: none proven — 0 REAL-BUG stands;
  the `--wim-index` product leg is superseded by PRODIMG1's deliberate
  builder replacement (wim-stage owns index selection).
- Scratch `tmp/phase-suitefix2/` removed and verified absent; harness
  scratch dirs (`tmp/phase-prodimg2`, `tmp/phase-preinj`,
  `tmp/phase-dsdtfix`, repro `tmp/phase-wimstage`/`tmp/phase-prodimg`)
  cleaned. Retained report JSONs untouched.
