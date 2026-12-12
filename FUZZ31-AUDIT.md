# FUZZ31-AUDIT — deep fuzz of scripts/push-winpe-contents.py (pre-fix)

Caps: LIGHT only, `nice -n 10`, per-case timeout 2s, fuzz wall ≤45s
(actual 8.0s), NO EMULATION/QEMU, NO builds. Synthetic GPT images
(4 MiB logical, sparse) + payload slices in scratch only
(`tmp/phase-fuzzfix31/`). Real `out/a71-winpe.img` read-only only;
never pushed into. Scratch removed at lane end (harness asserts absent).

VERDICT VIOLATIONS-FOUND

## Target, contracts, sibling-parser disclosure

- Start (pre-fix, = WINPEPUSH1/WINPEREAL1 shipped) pusher sha256:
  `b3de2539b38b3cedf7144b77d2742c24c320f9b9cf35ded8de379d3427f055ca`
  (`scripts/push-winpe-contents.py`, 199 lines).
- Pre-fix pusher logic quoted from that file: pe search line 131
  `pes = [e for e in entries if e and e["name"].lower() == "pe"]`
  (case-insensitive, exactly one required); slice math lines 137-143
  `pe_offset = pe["first"] * SECTOR`, `pe_bytes = (pe["last"] -
  pe["first"] + 1) * SECTOR`, refuse `pst.st_size > pe_bytes` and
  `pe_offset + pst.st_size > ist.st_size`; execute lines 157-180:
  hash pe-image, seek-write in 1 MiB chunks until payload EOF
  (UNBOUNDED by the stat size), fsync, re-read slice and compare
  sha256, mismatch rc1; contract every failure clean `FAIL` rc 1,
  never a traceback (argparse errors excepted, rc 2 — group G3 below).
- Deploy-writer contract (`scripts/deploy-winpe-pe.py`): creates
  exactly one entry named exactly `pe` (lowercase, canonical UTF-16
  name field, zero padded), `[U0e-1638331, U0e]`, 1638332 sectors =
  838825984 B, non-overlapping (writer checks overlap vs other
  entries before creating). Real geometry pe `[458786,2097117]`
  = 838825984 B on the WINPEREAL1 dest shape (WINPEPUSH1-AUDIT).
- FRAMING NOTE (observed live): the sibling parser changed DURING
  this lane by a parallel lane — `scripts/deploy-winpe-pe.py` sha256
  was `20ffb34f866193a5c65a29bc0cd4bc8be4da23983902ecb1fbbe714169f244e9`
  at lane start and `b7f676dfbbcf8ed57da80f22c042e042a381b60f3b72e3236049f59c0363be7b`
  from 17:00 on (its `parse_entries` gained first<first_usable /
  last>last_usable / inter-entry overlap checks, `load_gpt` gained
  last_usable==total-34, first_usable<=last_usable and entry-area
  consistency checks). The pusher imports this sibling by path, so
  the fuzzer pinned a snapshot copyroot on first run
  (deploy_snapshot_sha256 =
  `b7f676dfbbcf8ed57da80f22c042e042a381b60f3b72e3236049f59c0363be7b`,
  printed in both run logs) and refreshed only the pusher copy
  between pre/post runs — same parser both runs, isolated from
  further parallel edits. All A-class results below are under that
  pinned parser; the pusher-local guards added in FUZZFIX31 make
  the pusher's own contract independent of the parser rev.

## Method / oracle (seed 20261243)

166 cases (deterministic list, `random.Random(20261243)` for the
randomized block): A GPT-lies 86, B payload/path/argv 44, C
verify-path/mutation 10, R randomized 26. Standard scratch layout:
total 8192 sectors, ESP `[34,2047]`, userdata `[2048,4095]`,
pe `[4096,6143]` (capacity 1048576 B) unless a case varies it;
±1-sector and capacity−1/exact/+1 boundaries included throughout.
Class C method: a `sitecustomize.py` hook in the per-case scratch
dir on `PYTHONPATH` wraps `builtins.open` for the payload/image
paths only — mutations between hash pass and copy pass (at copy
open), during hash pass, during copy pass (first-chunk trigger),
and a flipped byte on the verify readback. `/dev/full` was NOT
used: it is a character device, so the pusher's regular-file gate
refuses it before any write (stated limit; readback corruption is
simulated by the hook instead, see Limits in FUZZFIX31-AUDIT.md).

Oracle per case (expectation fixed at generation, not from tool):
success ⇒ rc0 + slice sha256 == original payload sha256 +
bytes outside `[pe_offset, pe_offset+len)` identical (prefix/suffix
hashes) + size unchanged; success_dry ⇒ rc0 + full image sha
unchanged; refuse ⇒ rc1 + full image sha UNCHANGED; refuse_outside
(C limits only) ⇒ rc1 + outside-slice unchanged. Universal:
≤2s, no `Traceback` in output.

## Pre-fix result (logs/phase-fuzzfix31-run.log, pusher b3de2539…)

```
seed=20261243 cases_generated=166 cases_total=166 cases_by_class={'A': 86, 'B': 44, 'C': 10, 'R': 26}
violations_total=23 violations_by_kind={'argparse-rc2': 5, 'refusal-changed-image': 10, 'unexpected-refuse-or-badrc': 4, 'unexpected-success-or-badrc': 4}
violating_cases=19 rc_dist={'0': 36, '1': 125, '2': 5} max_case_s=0.80 fuzz_wall_s=8.0
VERDICT VIOLATIONS-FOUND
```

(23 violation lines over 19 distinct cases: the 4 name cases each
record unexpected-success + refusal-changed.)

## Minimized repros (GPT field values; standard layout unless stated)

- G1 name laxity (4 cases, rc0 push into a non-`pe` entry):
  #007 name=`PE` pe[4096,6143] rc0 wrote slice;
  #008 name=`Pe` [4096,6143] rc0;
  #009 name=`pE` [4096,6143] rc0;
  #014 raw name field `p\0e\0\0\0j\0u\0n\0k\0` (decoded `pe`, junk
  after NUL) [4096,6143] rc0. (Trailing/leading-space and other
  names refused correctly pre-fix.)
- G2 surrogate filenames (2 cases, spurious clean rc1, no write):
  #118 image `img-\xff.bin` rc1 `UnicodeEncodeError ... '\udcff'`
  caught as ValueError at the INFO print, position 84;
  #119 payload `pay-\xff.bin` rc1 same at the PLAN print. Liveness
  only — no traceback, image untouched (FUZZFIX10 precedent).
- G3 argparse rc2 (5 cases): #125 `--bogus`, #126 no args,
  #127 image-only (missing `--pe-image`), #128 `--pe-image` without
  value, #129 extra positional — all rc2, image untouched.
  (`--help` rc0 and `--whole*` rc1 were correct pre-fix.)
- G4 unbounded copy / TOCTOU between stat-hash-copy (8 cases):
  #130 between-grow-cap (payload==1048576 capacity; +8192 B
  appended at copy open) → `wrote 1056768 B, pe-image was 1048576 B`
  rc1, 8192 B written BEYOND the pe slice (refusal-changed);
  #131 between-grow-small (4096 B +8192) → wrote 12288 B rc1;
  #132 between-shrink (256 KiB truncated to half at copy open) →
  wrote 131072 B rc1, slice partially overwritten;
  #133 between-rewrite-samesize (256 KiB rewritten, +mtime) →
  verify mismatch rc1, slice overwritten with wrong bytes;
  #134 during-hash-grow (capacity payload, +8192 B during hash
  pass) → wrote 1056768 B rc1 (beyond slice);
  #135 during-hash-shrink (256 KiB truncated to 100 B during hash)
  → wrote 100 B rc1, slice partially overwritten;
  #136 during-copy-grow-cap → wrote 1056768 B rc1 (beyond slice);
  #137 during-copy-grow-small (64 KiB +8192) → wrote 73728 B rc1.
  Root cause: copy loop reads the payload to EOF with no bound
  tied to the stat size / pe capacity, and no revalidation that
  the file hashed is the file copied.

## Classes with NO pusher violation pre-fix (pinned parser)

- Inverted pe (incl. FUZZFIX21 esp0-style `[34,33]`, `[4096,4095]`,
  `[2^64-1,0]`, sole-entry `[5000,4999]`): refused rc1 clean,
  image unchanged (parser `first > last`).
- Overlap: pe inside/containing/spanning ESP or userdata, first=
  0/1/33/34, first_usable lies (0, 9000), prim/bak entry-area
  inside pe: all refused rc1 unchanged (pinned parser
  overlap/usable/entry-area checks).
- EOF/bounds: last = last_usable±1/+512, last = total-1, first
  beyond EOF, truncated 0/512/1500 B, non-sector-multiple,
  truncated mid-pe, 40-sector image, last_usable lie: refused rc1
  unchanged; pe ending exactly at last_usable with payload ==
  capacity: rc0 correct.
- CRC/backup: prim/bak header CRC, prim/bak entries CRC, ent_crc
  field lies, bad signatures, my/alt lies, backup entries differ
  (valid per-copy CRCs), backup num/ent_size differ: refused rc1.
- Duplicates (exact pe x2/x3, first-wrong/second-right): refused
  rc1 (`expected exactly one`). Absent pe, zero-type `pe`, empty
  name: refused rc1.
- Payload: 0 B refused; capacity−1/exact/1 B rc0 slice-match;
  capacity+1/+512, huge sparse refused rc1 unchanged (pre-existing
  capacity precheck); alias same-path/dotdot/symlink/hardlink to
  image refused; payload dir/FIFO/missing, image dir/FIFO/missing
  refused; unreadable payload execute refused / dry-run rc0;
  read-only/write-only image gates correct; sparse-hole payload
  exact-capacity rc0.
- C limits behaved as designed: #138 during-copy-shrink rc1,
  outside-slice unchanged (in-slice partial — stated limit);
  #139 readback-corrupt rc1 verify-mismatch clean, outside
  unchanged (hook flips only the verify read).
