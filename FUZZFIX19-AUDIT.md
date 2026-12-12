# FUZZFIX19-AUDIT — minimal fix for FUZZ19 findings in capture-pit.sh

Lane FUZZFIX19 fix phase. Source report: `FUZZ19-AUDIT.md`
(seed 20261231, `fuzz19_cases=150`, pre-fix
`stub_flash_calls_total=0 stub_printpit_calls_total=72`, `violations_total=21 violation_cases=19`,
`VERDICT VIOLATIONS-FOUND`). Only `scripts/capture-pit.sh` was changed by
this lane. `pit-parse.py` showed as modified in `git status` from a
concurrent lane during verification; this lane did not edit it, and the
parser behavior relied on here kept passing the baselines below.

## Script identity

- Start sha256: `549380df3cf77c5909463a4841ac230f739e6c3db5f7d40aba5730f4375d454b`
- End sha256: `9a3c57d92fee12897b2ebc256ec9156daeaa15feac136cafae7f67f5eacae376`

## Bugs fixed (minimal, in `scripts/capture-pit.sh`)

1. Parseable failed capture installed over previous good dump (FUZZ19
   group 1). The old line-77 direct redirect wrote heimdall output
   straight to `--out` before the rc check, so rc1 valid/long-valid/
   stderr-valid captures remained there as trusted-looking PIT dumps.
   Fix `scripts/capture-pit.sh:125-178`: capture to a temp file in
   OUT_DIR, and on `heimdall_rc != 0` parse the temp first — if it
   parses, do NOT install (`failed capture parses as PIT; not installed`),
   preserving the previous dump or leaving the path absent. Unparseable
   or empty failure output is still installed for diagnosis, preserving
   PITCAPTURE1 baselines (c) and (d). rc0 captures install first, then
   parse/gate exactly as before, preserving baselines (a) and (b).
2. FIFO hang (FUZZ19 group 2). A bare redirect to a FIFO blocks on open.
   Fix `scripts/capture-pit.sh:78-112`: pre-refuse rc1, before heimdall
   runs, for trailing-slash OUT, existing non-regular OUT (dir/FIFO/
   device incl. `/dev/null` and symlinks to them), symlink loop/chain to
   a missing target, broken symlink whose target parent is missing,
   basename over 255 chars, and existing read-only OUT. A valid broken
   symlink whose target parent exists still passes and installs through
   the link, as before.
3. Uncapped capture: 50MB installs and parser timeouts (FUZZ19 groups
   2-3). Fix `scripts/capture-pit.sh:143-159`: `heimdall print-pit` is
   piped through `head -c 1048577` (1MiB cap + 1 sentinel byte). Over
   1048576 bytes exits rc4 with `capture exceeds 1048576-byte cap; not installed`;
   previous OUT is untouched and the parser never sees the 50MB body.
4. Redirect bash dumps on invalid OUT (FUZZ19 group 4). Empty OUT/IMG
   refuse rc1 at `scripts/capture-pit.sh:52-55`; the invalid-OUT guard
   above covers dir/readonly/loop/broken-parent forms; `mkdir -p`
   stderr is suppressed at `scripts/capture-pit.sh:119-123` (parent-is-file
   becomes a clean rc4 `cannot create out dir`); ROOT resolution stderr
   is suppressed at `scripts/capture-pit.sh:34`. Temp creation uses
   `mktemp` in OUT_DIR (fallback `.capture-pit.$$`), is removed by EXIT
   trap, and install copies via python3 `shutil.copyfile` with stderr
   suppressed (`scripts/capture-pit.sh:129-154`).

Unchanged: FUZZFIX5 canon+inode collision guard, now at
`scripts/capture-pit.sh:57-76`, still refuses rc1 with
`REFUSE rc1: --out and --img are the same file` before any write. Parser
invocation and the size gate (`scripts/capture-pit.sh:180-209`) are
unchanged. Deleted-cwd `shell-init:`/`chdir:` getcwd lines are emitted
by bash startup before script code runs (reproduced with plain
`bash -c true` in a deleted cwd — environmental, not script-controlled);
the fix oracle strips those two prefixes and flags only remaining
script-controlled dumps (`line N:`, `mkdir:`, Traceback).

## Baseline preservation (verbatim)

`logs/phase-fuzzfix19-baselines.log` — `scripts/test-pitcapture1.py`:
(a) rc0 junk capture still installs and refuses rc2; (b) rc0 valid PIT
still PIT-GO rc0; (c) heimdall absent still rc4 with dump written for
diagnosis; (d) rc1 empty still rc4 with empty dump written.
`RESULT PASS: 0 failure(s), 27 checks`.

## Post-fix verification

- Same-seed rerun `logs/phase-fuzzfix19-fuzz-rerun.log` (seed 20261231,
  generator oracle unchanged except the shell-init strip and rc4-only
  poison refinement documented in FUZZ19-AUDIT.md):
  `fuzz19_cases=150`
  `stub_flash_calls_total=0 stub_printpit_calls_total=69 stub_other_total=0`
  `violations_total=0 violation_cases=0 violations_by_kind={}`
  `rc_dist={0: 26, 1: 71, 2: 9, 3: 7, 4: 37} timeouts=0 rc1_out_changed=0 poison_parseable=0`
  `img_changed_cases=0`
  `max_dur=0.686`
  `wall_s=39.7`
  `VERDICT NONE-FOUND`
  (print-pit total 72 -> 69: invalid-OUT forms now refuse before any
  stub call. Bind-mount file/dir cases were actually run under
  `unshare -rm`, not skipped, and refuse rc1. Case-variant is distinct
  on ext4. `PITGO` env remains irrelevant.)
- Minimized post-fix probes `logs/phase-fuzzfix19-verify.log`:
  `VERIFY rc1valid-poison-fixed` rc4, junk previous content preserved
  byte-for-byte; `VERIFY rc0-valid-GO` rc0 PIT-GO; `VERIFY huge50-rc0-cap`
  rc4 in 0.13s with previous 67B dump unsized/unchanged; FIFO/dir/empty/
  `/dev/null` OUT and same-path all refuse rc1 clean with stub never
  called; `leftover_temps= []`; `VERIFY_RESULT PASS`.
- Sentinel proof: `img_changed_cases=0` in both fuzz runs; verify probes
  and harness spot-checks hash the scratch sentinel img before/after
  every case/run and report it unchanged.

## Regression harness

`scripts/test-fuzzfix19.py` validates this audit plus the
`logs/phase-fuzzfix19-*.log` tokens, then live spot-checks with a stub
heimdall first in PATH: same-path `--out == --img` refuses rc1 with img
sha unchanged and stub never called; valid stub PIT still PIT-GO rc0
with img sha unchanged and stub flash calls == 0. `--seed` writes a
token-flipped copy under `tmp/phase-fuzzfix19/` which must FAIL rc1
(run pre-cleanup). After scratch cleanup the default run prints `PASS`.

## Residual notes

- Over-cap and parseable-failed captures are deliberately not installed;
  operators see the previous dump (or absence) plus an explicit rc4
  reason line, rather than a diagnosis dump. This is the fail-closed
  choice: a dump a later session would trust must never come from a
  failed or oversize capture.
- `shell-init:` getcwd noise in a deleted cwd cannot be suppressed from
  inside the script (emitted before it starts); absolute paths still work.
