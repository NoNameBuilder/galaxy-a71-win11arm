# FUZZ28-AUDIT — payload-copy boundary + SEAM layout fuzz of `scripts/make-production-image.py`

Lane FUZZFIX28 (combined fuzz+fix; companion FUZZFIX28-AUDIT.md for the
fix/rerun/baselines). LIGHT only, Python stdlib only, `nice -n 10`,
per-case timeout 2s, fuzz wall ≤45s, deterministic RNG seed 20261240.
NO EMULATION/QEMU, NO builds, NO real ISO read as payload (synthetic
payloads in scratch only, ≤16 MiB streamed executes / 32 MiB sparse
stat+dry only), NO writes to real `out/` images (`out/a71-winpe.img`
read-only, never touched). Scratch only `tmp/phase-fuzzfix28/`,
removed and verified absent at lane end.

## Start/end sha (actual, re-read before edit)

- Start: `da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49`
  (`logs/phase-fuzzfix28-startsha.log`) — exactly the FUZZFIX11 end sha;
  FUZZFIX14 confirmed prodimg itself untouched there.
- End (after this lane's two minimal fixes, see FUZZFIX28-AUDIT.md):
  `24ad2d4334c9c62850addd8477e066d7db62b2aa0c3c913211a6b1219690abb7`.
  Push lanes must update pins (test-prodimg-payload audit-token source
  still points at SEAMFIX1-AUDIT.md; see baselines).

## Capacity math quoted (scripts/make-production-image.py)

```python
SECTOR = 512
ESP_SECTORS = 512 * 2048            # 512 MiB = 1048576
PE_SECTORS = 1638332                # 838825984 B, deploy SHRINK_SECTORS
MIN_USERDATA_SECTORS = 2048         # deploy MIN_REMAINDER_SECTORS (1 MiB)
TAIL_SECTORS = 34
DEFAULT_TOTAL_SECTORS = 32768 * 2048
MIN_ISO_BYTES = 524288001           # refuse ISO size <= 524288000 B
win_sectors = ceil(windows_bytes/512) if --windows-bytes else ceil(ISO/512)
win_capacity = win_sectors * SECTOR
if ist.st_size > win_capacity: REFUSE rc1 (never truncated)
esp_first=34; win_first=1048610; ud_first=win_last+1
min_total = 34 + ESP 1048576 + Windows + (1638332+2048=1640380 userdata_min_incl_future_pe) + 34 tail
window = min(ISO size, Windows capacity)  # success copies whole ISO
```

Canonical 5 MiB synthetic (win 10240s): min_total 2699264s = 1382023168 B.
SEAMFIX1 geometry after deploy on that carrier: userdata shrinks exactly
1638332 → [1058850,1060897] 2048s, pe = [1060898,2699229] 1638332s
= 838825984 B (prodimg itself creates NO pe entry; pe created later by
`scripts/deploy-winpe-pe.py` shrinking userdata — seam scope).

Payload-copy boundary rule checked ±1B: with `--windows-bytes C`
(capacity C when C a multiple of 512), ISO C−1 and C pass (execute rc0,
slice = ISO padded with zeros to capacity), ISO C+1 refuses rc1
preflight, no out written. Non-multiple `--windows-bytes C−1` ceils to
the same sectors (capacity C); `--windows-bytes C+1` ceils to capacity
C+512. Default windows: capacity = ceil(ISO/512)*512 ≥ ISO always.

## Method / oracle

Runner `tmp/phase-fuzzfix28/fuzz28.py` (scratch, removed post-run).
Independent model recomputed per case from the constants above
(expected rc, plan totals/LBAs, GPT parts, userdata ≥1640380, file
size == total). Per case: ≤2s (process-group kill on timeout), rc ∈
{0,1} (argparse rc2 normalized rc1 by `_Parser`, FUZZFIX8; `--help`
rc0), NO `Traceback`, NO output >1 MiB. Refusals: fresh out absent,
sentinel out sha unchanged, watched ISO sha unchanged (all alias
cases). Successful executes: independent GPT re-parse (names exactly
`[ESP, Windows, userdata]`, no pe, no degenerate first>last part),
windows-slice sha256 == source ISO sha256 padded with zeros to
capacity. Executes use explicit `--size-bytes 2147745792`
(2 GiB+256 KiB, >2 GiB so the whole-image sha256 tail is skipped as in
production default-size executes; keeps sparse small under the ≤2s
cap). Minimum-total executes are covered by the SEAMFIX1 baselines
below, not timed here (FUZZFIX11 timing note: min-size execute hashes
the whole ≤2 GiB image, 1.74–2.04s standalone).

Case allocation (220 total, seed 20261240; deeper than FUZZFIX11's
163 — payload-boundary ±1B at capacity in execute mode, alias forms,
mid-copy truncation, surrogate/newline names):

- A1 boundary 34: caps 512/1024/4194304/5242880 × ISO cap−1/cap/cap+1
  dry+execute (24), non-multiple windows dry (8), non-multiple
  windows executes (2: wb=C−1 ISO=C; wb=C+1 ISO=C+512).
- A2 default-windows 10: sizes 1…5242881 dry (8), executes 513/4097 (2).
- A3 zero ISO 5: no-allow dry, allow dry/execute, allow+wb=512
  dry/execute.
- A4 sparse-hole payloads 6: 16 MiB sparse (patterns at start/mid/end)
  windows=16 MiB dry+execute (slice sha over holes), cap−512 dry+execute
  refusal; 32 MiB sparse dry cap/cap−512 (stat-only class).
- A5 payload lies 13: chmod-000 ISO dry/execute, dir ISO, FIFO ISO
  dry+execute (≤2s no-hang), symlink-loop ISO, dangling ISO,
  `/dev/null`, `/dev/zero`, ISO under authority-000 dir, symlink→valid
  dry, symlink-chain→valid execute.
- A6 payload==out aliases 14 (ISO sha watched, `execute --force`):
  same path dry+execute, `./`, `../`, relative-vs-absolute, `//`,
  symlink file, 2-hop symlink chain, symlinked parent dir, hardlink
  execute + hardlink other-dir dry, ISO-is-symlink/out-is-real,
  relative-target symlink, `/proc/self/fd/<fd>` (pass_fds).
- A7 exotic names 9: non-UTF8 (surrogateescape) ISO dry+execute,
  surrogate out dry+execute, surrogate missing ISO, surrogate bogus
  arg; space in ISO name dry, newline in ISO name dry, space in out
  name execute.
- B1 geometry 30: size-bytes 0/negative/1/511/512/513/min−1024/min−512/
  min−1B/min/min±512/min+1B/default dry (15), explicit-size execute (1),
  2^63 execute refusal (1), huge dry sizes 2^63/2^64/2^63−512/10^30 (4),
  huge windows dry 2^62/2^63 (2) + huge execute refusal (1),
  windows-bytes 0/−512/−1/1/511/513 dry (6).
- B2 RNG jitter 18: seeded ISO × windows-bytes × size-bytes combos
  around min, model-expected rc, some executes.
- B3 arg garbage + env 25: unknown/missing args, bad int forms
  (abc/float/hex/empty/+0/underscore/5000-digit/negative `=`/space),
  positional, dry+execute conflict, `--help`/`-h` rc0, env
  unset/valid/plan-checked/empty/`--iso ""` fallback/dir/override.
- B4 out relations 26: parent missing/file/symlink/loop, out is
  dir/fifo, sentinel no-force (unchanged), sentinel force dry
  (unchanged) + force execute, sentinel force+oversize/below-min
  (unchanged), readonly sentinel force execute (unchanged), readonly
  parent, dangling-symlink out dry (target absent) + execute,
  symlink→sentinel force execute, symlink-loop out dry+execute
  (link preserved), 300-char basename dry+execute, `--out=`/`--out .`.
- P patched-copy mid-copy 5 (see below).
- R real-script race truncation 3 (see below).
- C chain compat 22: 10 prodimg executes (varied ISO/windows, incl.
  16 MiB) → `deploy-winpe-pe.py` dry-run parse each (rc0, `PLAN pe
  new entry` + `1638332` tokens; pe absent in prodimg output, deploy
  accepts/creates), plus 2 deploy executes on scratch verifying pe
  geometry = old userdata tail, userdata shrunk exactly 1638332.

Mid-copy truncation method (stated): a real-driver race is
nondeterministic, so P cases use a scratch copyroot
(`tmp/phase-fuzzfix28/copyroot/scripts/` = copy of
`make-production-image.py` as-run + make-gpt.py copy, so its `ROOT` resolves inside scratch) with only
two injections: copy chunk 1 MiB→4096, and a one-shot
`os.truncate(iso, …)` after N copied bytes (quarter→half,
1 MiB-before-end→window−1, →0, half→half), plus P5 corrupting one
out-slice byte between payload copy and slice-verify read. Expected:
rc1, partial out removed, no traceback. (Injection must fire more
than the 131072 B default buffer before end — see runner notes in
FUZZFIX28-AUDIT.md.) R cases truncate the real ISO at 30/80/150 ms
after launch with a loose oracle only (rc∈{0,1}, no traceback, rc1 ⇒
no partial out): observed rc0 (truncated before stat / after copy),
rc1 (mid-copy short), rc1 — copy-short guard held whenever the
truncation landed during the copy. `payload modified mid-run`
(content change at same size) skipped per lane spec — stated limit:
the streamed slice-verify compares against bytes actually copied, so
same-size content mutation during copy is outside this oracle.

Hardcoded-geometry note: ESP/PE/min-userdata are code constants, not
CLI input; all CLI-exposed geometry (windows-bytes/size-bytes,
incl. overlap-forcing combos: huge windows + small explicit total ⇒
below-minimum refusal with exact numbers) is fuzzed vs the model
above. No constant-patched copy cases were run — mutating constants
would test the copy, not the shipped geometry.

Runner-code notes (not tool violations, logs kept): run1/run2
crashes were runner bugs (patched copies truncated the shared cached
ISO; P2 trigger inside the 131072 B buffered-reader prefetch window
legitimately copies buffered bytes; 32 MiB sparse execute is
2.3–2.9s standalone under neighbours' load, demoted to dry). Final
runner (run5/rerun identical case set) is the evidence below.

## Results (pre-fix, seed 20261240, `logs/phase-fuzzfix28-run5.log`)

```
total_cases=220
rc_dist={0: 107, 1: 113}
gpt_checked=30 slice_checked=30 plan_checked=85 exec_ok=30
max_dur_s=1.439
violations=8
fuzz_cases_wall_s=39.7
VERDICT VIOLATIONS-FOUND
```

8 violations = 2 bugs (4 cases each; fixed same lane, see
FUZZFIX28-AUDIT.md). Everything else held: all ±1B capacity boundary
executes/drys, all 14 alias forms refused rc1 with ISO sha unchanged
(hardlink/symlink/parent-link/`/proc/self/fd` already guarded by
`resolve()`+`samefile`), FIFO/dir/unreadable/`/dev/*` payloads rc1
≤2s, sentinel outs untouched on every preflight refusal, huge-size
execute rc1 clean with out absent, loop/longname outs execute rc1
clean, all 30 successful executes GPT+slice verified, chain: deploy
dry rc0 on all 10 prodimg outputs (pe created from userdata tail,
no pe entry required in prodimg output), 2 deploy executes exact.

### Bug 1 — empty ISO produces invalid 0-sector Windows partition (A3 ×4)

Minimized repro (pre-fix, `--allow-small-iso`):
```
$ : > zero.iso
$ prodimg --iso zero.iso --out o.img --allow-small-iso --execute   # rc0
PLAN Windows LBA [1048610,1048609] sectors=0 ...
$ deploy-winpe-pe.py o.img --dry-run                               # rc1
FAIL primary entry 1 ('Windows') out of bounds: [1048610,1048609] last_usable=67108830
```
`ceil(0/512)=0` sectors ⇒ GPT entry first>last; prodimg rc0 emitted
an image the SEAM chain (deploy) refuses (probe3,
`logs/phase-fuzzfix28-probe3.log`). Default-windows path only:
explicit `--windows-bytes 512` has 1 sector, so that form's GPT was
valid pre-fix, but an empty payload is still a nonsense payload
(copy window 0). One guard, `st_size==0` after the small-ISO floor
check, refuses both forms rc1 and leaves the no-allow-small-iso
below-floor message unchanged — see FUZZFIX28-AUDIT.md. (`--windows-bytes <= 0` was already refused, so the explicit path could never make a 0-sector part.)

### Bug 2 — non-UTF8 (surrogateescape) path names falsely refused (A7 ×4)

Minimized repro (pre-fix): ISO/out filename containing byte `0xFF`
(valid on Linux, arrives as surrogate `\udcff` in argv):
```
FAIL clean error (no traceback): 'utf-8' codec can't encode character '\udcff' in position 67: surrogates not allowed   # rc1
```
Valid surrogate-named ISO dry-run and execute, and surrogate out
dry+execute, all rc1 (no traceback leaked — the `__main__` catch-all
converted the `UnicodeEncodeError` from `print` under strict stdout
to a clean rc1, and execute wrote nothing). Mirror of FUZZFIX14's
rehearse-production F2; prodimg lacked the stdout/stderr
`backslashreplace` reconfigure those sibling fixes added.

## Limits

- Payload content mutated mid-run at same size: skipped (lane spec);
  streamed verify hashes bytes actually copied.
- Real mid-copy truncation: deterministic evidence is the
  patched-copy class P1–P5 (identical copy/verify logic, injected
  truncation/corruption); real-script races R0–R2 are timing samples
  with a loose oracle, outcomes above.
- Executes at exactly minimum total (whole-image sha256 tail) not
  timed under the 2s cap; covered by SEAMFIX1/rehearse baselines.
  Fuzz executes use `--size-bytes 2147745792` (see Method).
- Transient >2s execute timeouts under neighbour-lane load (host
  load average ≈20–26 during this lane): rerun1 had one
  (A1-4194304-eq-exec, 2.052s); standalone probes of that exact
  config: 0.742/0.958/1.272s (`logs/phase-fuzzfix28-timingprobe4.log`).
  Documented timing artifact, not a tool defect (FUZZFIX11 precedent);
  final rerun CLEAN is quoted in FUZZFIX28-AUDIT.md.
- No real ISO read; `out/a71-winpe.img` never used as out or payload.
