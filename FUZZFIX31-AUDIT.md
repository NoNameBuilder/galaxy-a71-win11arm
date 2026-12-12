# FUZZFIX31-AUDIT — fixes for FUZZ31 violations in scripts/push-winpe-contents.py

Caps: LIGHT only, `nice -n 10`, per-case 2s, fuzz wall ≤45s (actual
7.4s rerun), NO EMULATION/QEMU, NO builds (ast parse only, no
pycache kept). Synthetic GPT images + payload slices in scratch
only (`tmp/phase-fuzzfix31/`), removed at lane end and verified
absent by the harness. Real `out/a71-winpe.img` read-only (hash
spot below); never pushed into.

VERDICT FIXED

## Shas

- Start (pre-fix): `scripts/push-winpe-contents.py` sha256
  `b3de2539b38b3cedf7144b77d2742c24c320f9b9cf35ded8de379d3427f055ca`
- End (fixed): `scripts/push-winpe-contents.py` sha256
  `0a1a38acd711c1026efe29be7c0b598af44e97217c8701871b3a8b9b6a83b9b8`
- Sibling parser pinned for both fuzz runs (see FUZZ31-AUDIT.md
  framing note): deploy_snapshot_sha256
  `b7f676dfbbcf8ed57da80f22c042e042a381b60f3b72e3236049f59c0363be7b`
  (live sha identical at post-fix rerun).

## Fixes (final line ranges, scripts/push-winpe-contents.py)

- G3 argparse rc2 → rc1 (FUZZ31 #125–129): lines 34-38
  `class _Parser(argparse.ArgumentParser)` overriding `error()` to
  print usage + `raise SystemExit(1)`; used line 80
  (`ap = _Parser(...)`). `--help` still exits 0 (argparse help
  action, untouched).
- G2 surrogate-print (FUZZ31 #118–119): lines 69-73 at `main()`
  start, `sys.stdout/stderr.reconfigure(errors="backslashreplace")`
  (guarded try/except). Non-UTF-8 (surrogateescape) filenames now
  print escaped and the push proceeds; no clean-error refuse.
- G1 exact name (FUZZ31 #007–009, #014): lines 143-154. The unique
  case-insensitive `pe` candidate (exactly-one check unchanged,
  so exact duplicates and pe+PE mixes still refuse) must be
  exactly `pe` (line 149-150), and its raw name field must be the
  canonical `pe` UTF-16LE zero-padded encoding (lines 151-154,
  junk after NUL refused). `PE`/`Pe`/`pE`/NUL-junk now rc1,
  image unchanged.
- Defense-in-depth slice guards (lane spec; already refused by
  the pinned parser pre-fix, now also enforced pusher-locally so
  the pusher contract does not depend solely on the parser rev):
  lines 155-156 inverted range refuse; lines 157-159 usable-range
  refuse (`first < max(34, first_usable)` or `last >
  last_usable`); lines 160-162 overlap vs any other partition
  refuse; lines 165-166 whole-slice EOF refuse
  (`pe_offset + pe_bytes > ist.st_size`). Pre-existing capacity
  prechecks (payload > pe_bytes, slice-bytes > EOF) unchanged at
  lines 167-171, still before any write.
- G4 TOCTOU unbounded copy (FUZZ31 #130–137): lines 188-204.
  The copy pass now (a) opens the payload first and fstats it —
  if (size, ino, dev, mtime_ns) differ from the initial stat it
  refuses rc1 BEFORE opening the image `r+b` (lines 189-192);
  (b) copies at most the stat size (`left = pst.st_size` bound,
  lines 195-202), so a payload growing mid-copy can never write
  beyond `[pe_offset, pe_offset+len)`. Grow/rewrite between hash
  and copy and grow/shrink during hash now refuse pre-write with
  the image untouched; grow during copy is bounded and succeeds
  with the original hashed bytes.

## Rerun, same seed (logs/phase-fuzzfix31-run-post.log)

seed 20261243, same 166 cases/oracle (pusher refreshed live into
the pinned copyroot, deploy snapshot unchanged). Pre-fix was
`logs/phase-fuzzfix31-run.log`: `violations_total=23` over
`violating_cases=19`, rc_dist={'0': 36, '1': 125, '2': 5}.

```
cases_total=166 cases_by_class={'A': 86, 'B': 44, 'C': 10, 'R': 26}
violations_total=0 violations_by_kind={}
rc_dist={'0': 36, '1': 130} max_case_s=0.58 fuzz_wall_s=7.4
VERDICT NONE-FOUND
```

## Baselines (post-fix, verbatim)

- WINPEPUSH1 (`scripts/test-winpepush1.py` tests a–e + extras,
  `logs/phase-fuzzfix31-baseline-winpepush1.log`): builds via
  make-gpt → rename Windows→userdata → deploy --execute (pe
  `[458786,2097117]`), then
  `RESULT PASS: 0 failure(s), 48 checks` — dry-run plan rc0
  unchanged, execute rc0 slice==pe-image with prefix/suffix and
  sentinels untouched, oversize rc1 both sizes stated, no-pe rc1,
  truncated-GPT rc1 clean, zero-size/same-path/--whole rc1,
  image sha unchanged after refusals, scratch absent.
- WINPEREAL1 real-slice spot, RE-VERIFIED live read-only
  (`logs/phase-fuzzfix31-baseline-real.log`): `out/a71-winpe.img`
  size 1677721600, GPT pe `[1638434,3276765]` 1638332 sectors,
  offset 838878208, bytes 838825984; streamed window sha256
  `4fe590374f0b4239f100b9e448014d94058d3128486d05d354e0d65f0597566f`
  == WINPEREAL1-AUDIT spec token; size+mtime_ns identical
  before/after; `REAL-SPOT-PASS`. No push into the real image.

## Limits (class C, stated)

- Payload mutated DURING the copy pass (after the fstat gate),
  e.g. truncated mid-copy: bounded copy confines damage to the
  slice, short-write/verify gives clean rc1, outside-slice bytes
  verified unchanged — but a refusal-after-partial-write inside
  the slice is not rolled back (in-place slice write by design;
  rollback would need a pre-write slice snapshot, out of scope
  for minimal guards).
- Readback corruption is detected by the internal verify (hook
  case rc1 clean, bytes on disk actually correct); same
  no-rollback note. `/dev/full` not applicable (non-regular
  files refused by the regular-file gate before any open).

## Harness

`scripts/test-fuzzfix31.py` validates FUZZ31-AUDIT.md +
FUZZFIX31-AUDIT.md tokens, the phase-fuzzfix31 logs, and the fixed
pusher sha; live spots in `tmp/phase-fuzzfix31/`: inverted-pe
(`pe[5000,4999]`) refused rc1 clean with image sha unchanged
(inverted_pe=REFUSED-RC1-CLEAN), and a valid scratch push rc0
with slice sha == payload sha and outside-slice prefix/suffix
unchanged (valid_push=RC0-SLICE-SHA-MATCH), no Traceback either
way. `--seed` flips `violations_total=0`→`9` in a scratch copy of
this audit — validation FAILs rc1 by design
(`logs/phase-fuzzfix31-seed.log`); default run then removes the
scratch and PASSes post-cleanup
(`logs/phase-fuzzfix31-harness-postclean.log`), asserting
`tmp/phase-fuzzfix31` absent.
