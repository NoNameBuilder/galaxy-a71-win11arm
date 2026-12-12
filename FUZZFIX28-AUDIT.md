# FUZZFIX28-AUDIT — minimal fixes for FUZZ28 bugs (make-production-image.py)

Lane FUZZFIX28, combined fuzz+fix. PYTHON-ONLY, LIGHT, `nice -n 10`,
no emulation/builds/real payloads, scratch `tmp/phase-fuzzfix28/`
only (removed, verified absent, at lane end). Fuzz details:
FUZZ28-AUDIT.md. Deterministic seed 20261240.

## Shas (actual)

- Start: `da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49`
  (`logs/phase-fuzzfix28-startsha.log`), exactly FUZZFIX11 end sha.
- End: `24ad2d4334c9c62850addd8477e066d7db62b2aa0c3c913211a6b1219690abb7`
  (`logs/phase-fuzzfix28-endsha.log`). Diff: 8 insertions, 0 deletions,
  one file — `scripts/make-production-image.py` only.

## Fixes (2, minimal guards only)

Fix 1 — empty ISO refused (FUZZ28 Bug 1, A3×4). Placed AFTER the
existing below-floor check, so the no-`--allow-small-iso` message is
unchanged; with allow-small it now refuses rc1 instead of emitting an
invalid 0-sector Windows entry (default path) / empty payload
(explicit `--windows-bytes` path):

```python
    if ist.st_size == 0:
        return fail(f"ISO {iso} is empty (0 B); refusing "
                    f"(Windows partition would have 0 sectors)")
```

Fix 2 — non-UTF8 path names no longer falsely refused (FUZZ28 Bug 2,
A7×4). At start of `main()`, mirroring FUZZFIX14 rehearse-production
F2 precedent:

```python
    try:
        sys.stdout.reconfigure(errors="backslashreplace")
        sys.stderr.reconfigure(errors="backslashreplace")
    except Exception:
        pass
```

No other logic touched. argparse rc1 normalize, self-overwrite inode,
and capacity precheck guards from the lane examples already existed
verified-clean (`_Parser.error` rc1; `resolve()`+`samefile` alias
refusal incl. hardlink/`/proc/self/fd`; ISO>capacity refusal line
164 pre-copy, never truncated) — no change needed there.

Fix verify spots (`logs/phase-fuzzfix28-fixverify.log`):
ISO0 dry rc1 / execute rc1 with `is empty (0 B)`, out absent;
surrogate ISO dry rc0, execute rc0 out created, no Traceback.

## Fuzz rerun (same seed 20261240, same case set)

Pre-fix (`logs/phase-fuzzfix28-run5.log`):
```
total_cases=220
rc_dist={0: 107, 1: 113}
gpt_checked=30 slice_checked=30 plan_checked=85 exec_ok=30
max_dur_s=1.439
violations=8
fuzz_cases_wall_s=39.7
VERDICT VIOLATIONS-FOUND
```
(8 = A3×4 empty-ISO rc0 + A7×4 surrogate rc1; all other classes held.)

Post-fix rerun (`logs/phase-fuzzfix28-rerun2.log`):
```
total_cases=220
rc_dist={0: 108, 1: 112}
gpt_checked=32 slice_checked=32 plan_checked=89 exec_ok=32
max_dur_s=1.834
violations=0
fuzz_cases_wall_s=39.1
VERDICT CLEAN
seed 20261240
```
Tokens: seed 20261240, total_cases=220, violations=0, VERDICT CLEAN,
gpt_checked=32, slice sha verified on every rc0 execute in the run.

Note rerun1 (`logs/phase-fuzzfix28-rerun.log`) had 1 transient
A1-4194304-eq-exec timeout at 2.052s under neighbour-lane load
(host load avg ≈20–26); standalone probes of that exact config:
0.742/0.958/1.272s (`logs/phase-fuzzfix28-timingprobe4.log`).
Timing artifact, documented per FUZZFIX11 precedent; rerun2 CLEAN
above is the evidence. Runner-only bugs in run1–run4 (shared cached
ISO truncated by patched copies; P2 trigger inside 131072 B buffer
prefetch; 32 MiB sparse execute 2.3–2.9s standalone) are itemised in
FUZZ28-AUDIT.md — none were tool violations.

## Baselines (verbatim tails)

`scripts/test-prod-rehearse2.py` PASS (rc0),
`logs/phase-fuzzfix28-baseline-rehearse2.log`:
```
REHEARSAL-PASS steps=6
ENTRY idx=3 name=pe first=1060898 last=2699229 sectors=1638332
```
Geometry anchors: minimum total 1382023168 B (2699264 sectors);
userdata min incl future pe 1640380 sectors (pe 1638332 + 2048).

`scripts/test-prodimg1.py` ALL PASS (rc0),
`logs/phase-fuzzfix28-baseline-prodimg1.log` tail `ALL PASS`.

`scripts/test-prodimg-payload.py` (`logs/phase-fuzzfix28-baseline-payload.log`):
sole fail is the known stale audit token, `FAIL audit-tokens bad=['script-sha256']`,
`OVERALL FAIL (1 fail)` — that test looks for the current script sha
in `SEAMFIX1-AUDIT.md`, which still carries the pre-fix sha. All
behavioural payload checks PASS (slice sha, oversize refusal
out-untouched, iso-eq-out refusal). Push lane to update the pin
(SEAMFIX1-AUDIT.md or the test's audit source); not fixed here —
out of minimal-guard scope.

## Harness

`scripts/test-fuzzfix28.py`: live spots — capacity+1 payload refused
rc1 pre-write; valid synthetic execute rc0 with windows-slice sha256
== ISO sha256; empty ISO refused rc1 `is empty (0 B)` dry+execute;
non-UTF8 surrogate ISO dry rc0 (bytes argv); audit tokens +
current-script-sha check. `--seed` flips the end-sha token in a tmp
copy of this audit → FAIL rc1 (expected-fail run). Scratch
self-cleans (`tmp/phase-fuzzfix28/test/`); post-cleanup rerun PASS.
Harness logs: `logs/phase-fuzzfix28-harness.log`,
`logs/phase-fuzzfix28-harness-seed.log`,
`logs/phase-fuzzfix28-harness-postclean.log`.

## Limits

Payload content mutated mid-run at same size: skipped per lane spec
(stated in FUZZ28-AUDIT.md). Real mid-copy truncation evidence is the
patched-copy class P1–P5 plus loose-oracle races R0–R2 (method
stated in FUZZ28-AUDIT.md). Executes at exactly minimum total not
timed under the 2s cap here; covered by the rehearse2/SEAMFIX1
baseline above. `out/a71-winpe.img` never touched.
