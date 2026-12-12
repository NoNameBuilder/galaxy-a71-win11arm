# FUZZ25-AUDIT — Python-only fuzz pass 25 on make-winpe-image.py + make-image-rehearsal.py (alias/fifo/size oracle, seed 20261237)

Caps compliance: Python stdlib fuzzer only, host scripts via subprocess under
`nice -n 10`, per-case timeout 2s (process-group kill on timeout). No QEMU,
Wine, unicorn, AFL, syzkaller, emulator, build, or compile anywhere. The
fuzzer subprocessed only the two target scripts; those scripts spawn their
own documented mtools/mkfs.fat host tools internally (image
formatting/population, not a build/compile). Scratch only
`tmp/phase-fuzzfix25/`, removed post-run (harness asserts absent). No git
ops. No real `out/` image ever written (all `--out`/`--work-dir` inside
scratch; real `out/a71-winpe.img` stat spot only, unchanged in every run
log: `realout unchanged=True size=1677721600`). Image-writer cases used
sparse test sizes ≤64MiB. This pass is the pre-fix report for
FUZZFIX25-AUDIT; the same fuzzer/seed rerun post-fix is the verification
there.

Note on walls: the pre-fix diagnostic runs exceeded the 45s/target wall
(winpe 99.3s, reh 57.6s) because the hangs under test (17 winpe fifo/alias
timeouts) plus an early harness orphan-wait bug (since fixed with
process-group kill) inflated wall time. Those runs are discarded as
evidence runs (FUZZ4 precedent); violation groups below were re-verified
by the FUZZFIX25 harness live spots and the compliant postfix rerun
(walls 38.6s / 29.9s). Host load during this pass was loadavg 22–35 from
sibling lanes, which also inflated individual valid-case durations.

## Targets, contracts, seeds

1. `scripts/make-winpe-image.py --pe-dir DIR [--out IMG] [--size-mib N]
   [--esp-mib N] [--fd P] [--work-dir DIR]` — WinPE GPT image builder (ESP +
   `pe` FAT32 partitions, PE tree copied verbatim via mtools). Pre-fix
   observed rc contract {0 OK, 1 FAIL, 2 argparse}; FUZZFIX25 contract is
   {0, 1} (`--help` stays 0). Synthetic seed PE tree (no real tree in
   workspace; files are opaque sha256+mcopy payloads, presence checked at
   the three REQUIRED paths): `EFI/Microsoft/Boot/bootmgfw.efi` 128B, `BCD`
   128B, `sources/boot.wim` 128B, plus a 128B `fd.bin` for `--fd` cases.
   Smallest valid invocation: `--size-mib 40 --esp-mib 16`.
   Baseline (not counted): rc=0, size=41943040.
   Pre-fix sha256 `61d55170d74d03366d2fcc08368f1952949447a3196344a72c30e14660ae5b65`.
2. `scripts/make-image-rehearsal.py [--out IMG] [--fd P] [--manifest P]
   [--esp-mib N] [--win-mib N] [--work-dir DIR]` — rehearsal GPT/ESP image
   (not bootable, no ISO). Defaults point at absent `out/` inputs, so seeds
   are synthetic in scratch: FD 128B, manifest 105B JSON-shaped text
   (opaque snapshot+copy payloads; manifest never parsed). Smallest valid
   invocation: `--esp-mib 8 --win-mib 1`. Baseline (not counted): rc=0,
   size=9471488. Pre-fix sha256
   `f6546bf0a91e1023bf7c9b82b9030190f845bf6260971ff0405631caae735045`.

## Method / oracle

Deterministic RNG seed 20261237 (`random.Random(20261237)`), case lists
shuffled per target with that RNG. 100 curated cases per target (winpe 88
kinds, reh 74 kinds): valid baselines/variants (deep out/work a/b/c/d/e,
unicode, long255, deep tree, fd/pe symlinks, overwrite), content mutations
(winpe 4, reh 3+16 pad; bitflip/truncate/insert/zero-span/prefix via the
seeded RNG), tree/path defects (missing/dir/file/fifo pe-dir, missing or
dir required files, broken symlinks, unreadable files/dirs, readonly tree,
symlink loop, pe-dir = repo root), work-dir defects (work inside/eq pe via
symlink and `..` forms, parent file/fifo/ro, long300 component), `--out`
aliases (out == fd/BCD/direct+symlink+hardlink+dotdot forms, out inside
pe/work/pe-tree/screen, out == work esp.fat/pe.fat/readme, out symlink/
hardlink to sentinel, out fifo and symlink-to-fifo, out parent
file/fifo/ro, out dir, out long300), pre-seeded work-file specials (esp.fat/
pe.fat/readme fifo or symlink-to-sentinel), size lies (6 small incl.
0/-1/below-minimum boundary pairs, 5 huge: 2^63, 10^18, 10^12, 2^62-class),
bad CLI (10 winpe / 9 reh: missing, unknown, non-int, float, positional,
missing value, `--opt=` empty, 4301-digit int, `--help`), PATH stripped,
overlap boundary ±1 sector is covered by the size-pair boundary values
pairs at minimums (40/39, ESP 16/15, pe 8) above. One mutation per case,
rest pristine seed. Generator guard (FUZZ4 precedent): moderate-huge valid
sizes that would create oversize images are excluded; only overflow-class
huge lies (≥10^12) are generated.

Oracle per case: terminates ≤2s, rc in pre-fix contract {0,1,2} (rc2
flagged as its own violation group per FUZZFIX4-normalized contract),
no `Traceback` in stderr, stdout+stderr ≤1MB, produced files ≤67108864 B,
protected inputs byte-identical post-run (per-case fingerprint snapshots of
pe tree / fd / input dir, symlink-aware), sentinel file and sentinel dir
byte-identical (writes through `--out`/work symlinks flag sentinel-write),
rc0 output size exact vs requested layout, rehearsal rc0 staged work/input
contents contain both fd and manifest bytes, refuse-expected kinds must
not rc0. Oracle limits: rc1 on an expect-rc0 case is *not* flagged unless
rc0-size/content checks fail (three such clean rc1s noted below).

## Results (pre-fix diagnostic runs)

- winpe_cases=100 reh_cases=100 total_cases=200
- flagged: winpe 30, reh 39, total 69. Code violations: winpe 29, reh 37,
  total 66 (3 flagged artifacts itemized below).
- rc_dist winpe: {0:23, 1:52, 2:8, TIMEOUT:17}. rc_dist reh:
  {0:53, 1:31, 2:8, TIMEOUT:8}.
- VERDICT VIOLATIONS-FOUND (pre-fix). No `Traceback` violations occurred;
  every flag is badrc=2, timeout/hang (+input-changed/sentinel-write/
  oversize), sentinel-write, accepted-invalid(rc0), or rc0 size/content.

### winpe groups (29 code + 1 artifact)

- argparse-rc2 (8): winpe#001 positional, #003 bigdigit (4301-digit),
  #011 float, #025 unknown flag, #061 `--size-mib=`, #064 missing required,
  #066 abcint, #099 missing value — all rc=2 from stock argparse. `--help`
  correctly rc=0.
- out-alias (11): out == fd (direct #009, symlink #005, hardlink #092) and
  out == BCD (direct #038, `sources/../` dotdot #055) hang and modify the
  input; out == work `esp.fat` #079 / `pe.fat` #087 (oversize
  `pe.fat=909639680`) / `A71WINPE.txt` #027 hang; rc0-accepted out inside
  work #023, inside staged pe-tree #035, inside pe tree #050
  (input-changed: new image lands in the input tree).
- fifo-open via `--out` (2 hangs): #059 out fifo, #084 out symlink-to-fifo
  — `open(out,"wb")` blocks forever.
- fifo-open via pre-seeded work files (3 hangs): #040 readme fifo,
  #041 pe.fat fifo, #073 esp.fat fifo — truncate/write opens block forever.
- special-out sentinel write (2): #074 out hardlink-to-sentinel and #094
  out symlink-to-sentinel both write through and hang the run (GPT writes
  over the sentinel target); sentinel fingerprint changed.
- workfile symlink sentinel (2, rc0): #022 readme symlink and #032 esp.fat
  symlink to sentinel accepted rc0 with sentinel-write.
- pe-tree unbounded scan (1): #042 `--pe-dir` = repo root times out on
  unbounded rglob count + copytree before any guard.
- Artifact (1, not a code violation): #028 valid_out_overwrite TIMEOUT.
  Standalone this completes rc0 in 2.7–3.8s wall under sibling load
  (0.27s CPU); strace shows a 2.8s stall in `close(out)` on the
  pre-existing inode (ext4 writeback), absent-out runs take 1.2s. Fixed
  incidentally by the FUZZFIX25 unlink-before-create (0.55–0.76s).

### rehearsal groups (37 code + 2 artifacts)

- argparse-rc2 (8): reh#006 unknown, #030 `--esp-mib=`, #033 `8=true`,
  #045 bigdigit, #056 float, #069 positional, #078 missing value,
  #100 abcint — all rc=2.
- out-alias (9): out == fd (plain #043, symlink #028, hardlink #063,
  dotdot #065), out == manifest (plain #068, symlink #070) all rc0 with
  input-changed (image overwrites the input); out inside work #002, inside
  staging #020, out == work esp.fat #089 (also wrong size) rc0-accepted.
- work/input overlap (3): work == input dir #023, work inside input dir
  #035 (input-changed), fd located at work/esp.fat #059 rc0-accepted.
- fifo-open (7 hangs): #009 fd symlink-to-fifo, #013 fd fifo, #090 manifest
  fifo (sha256/copy opens block; inputs were only `.exists()`-checked),
  #017 out fifo, #067 out symlink-to-fifo, #046 esp.fat fifo,
  #080 readme fifo.
- staging-collision (3, rc0 with staged content missing): #060 fd and
  manifest with same basename stage to the same work path (second copy2
  overwrites first); #042 fd named `README.txt` and #075 manifest named
  `README.txt` collide with the generated readme at the same staged path.
- size-lie (1 flagged + 1 unflagged): #031 win-mib=-1 rc0 with wrong size
  (got=8410112 want=7374336; negative win size shrinks the layout formula
  but mkfs/GPT still build); #014 win-mib=0 rc0 unflagged (formula size
  coincidentally matches). No positivity validation existed.
- special symlink sentinel writes (6, rc0): #015 work/input symlink to
  sentinel dir (sentinel-dir-write, staged contents missing), #051 readme
  symlink, #095 staged-fd symlink, #097 esp.fat symlink, #077 out symlink
  and #085 out hardlink to sentinel.
- Artifacts (2, not code violations): #001 content_mut_pad TIMEOUT (same
  kind rc0 in 15 sibling cases pre-fix and postfix; load spike), #082
  bad_cli_help rc0 false-flag (fuzzer ran rehearsal staged-content check
  on a `--help` invocation; fuzzer bug fixed before postfix, `--help`
  rc=0 clean on both scripts).

### Non-violations of note

Invalid sizes otherwise fail clean rc1 (winpe below-minimum pairs, all huge
lies via size checks / Q-overflow in the try; reh esp=0/-1 and huge lies
rc1). Missing/dir/unreadable inputs, broken symlinks, parents that are
files/fifos/ro dirs, long300 components, PATH-stripped (tool check rc1),
deep out/work paths (valid a/b/c/d/e rc0), unicode and long255 names rc0.
Content mutations are opaque payloads (rc0) on both targets except the
#001 load artifact. Three expect-rc0 winpe cases return clean rc1 both
pre- and post-fix (oracle-compliant refusals, unchanged by FUZZFIX25):
valid_lowercase (mmd fails: synthesized `EFI/BOOT` duplicates lowercase
`efi` on case-insensitive FAT), valid_weird (mcopy fails on newline
filename), readonly_pe (staging PermissionError into 0555 dirs copied by
copytree). No pre-fix case wrote outside its scratch case dir except
through the sentinel/alias paths above; the real `out/` spot-check was
unchanged in every run.

## Limits

Seeds synthetic (no real PE tree/FD/manifest in workspace; payloads opaque
to both builders), valid sizes capped small vs production (winpe 40MiB,
reh 9MiB). Moderate-huge size lies excluded by the generator guard.
Single-shot cases only: no concurrent mid-build mutation of inputs, so
the known rehearsal post-build re-sha sibling (FUZZFIX4 limits) is not
exercised. A clean (special-file-free) huge pe tree as `--pe-dir` would
still scan/copy slowly enough to trip the 2s oracle; the special-file
scan only refuses trees containing special files. The first reh diagnostic
run predated two fuzzer-oracle fixes (sentinel reset per case, `--help`
content-check pop); affected flags are the two artifacts itemized above
and no group depends on them.

## Deliverables

`FUZZ25-AUDIT.md` (this file), `FUZZFIX25-AUDIT.md`,
`scripts/test-fuzzfix25.py`, `logs/phase-fuzzfix25-run-winpe-prefix.log`,
`logs/phase-fuzzfix25-run-reh-prefix.log`. The fuzzer lived in scratch
(`tmp/phase-fuzzfix25/fuzz25.py`, FUZZ4 precedent) and is removed with
the scratch dir; postfix/baseline/harness logs are FUZZFIX25's.
