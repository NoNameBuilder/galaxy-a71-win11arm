# FUZZ11-AUDIT — post-SEAMFIX layout fuzz of scripts/make-production-image.py

Lane FUZZFIX11 (combined fuzz+fix). LIGHT only, Python stdlib only,
`nice -n 10`, per-case timeout 2s, fuzz wall ≤45s, no emulation/QEMU/Wine/
unicorn/AFL/syzkaller, no builds, no network. Synthetic ISO/GPT in scratch
only `tmp/phase-fuzzfix11/` (removed at lane end, verified absent).
Streaming sizes ≤16 MiB ISO in executes; sparse-huge ISOs by truncate/stat
only. FUZZ8's 152-case pre-seamfix set not repeated: this surface is the
SEAMFIX1 layout edges only.

## Start/end sha (actual, re-read before edit)

- Start: `5770ae88eff50208cab7171dad598be73d1c3cb9976319d11bb63e0c6994f391`
  (`logs/phase-fuzzfix11-startsha.log`) — exactly the SEAMFIX1 end sha.
- End (after this lane's one-message fix, see FUZZFIX11-AUDIT.md):
  `da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49`.
  Push lanes must update pins (test-prodimg-payload audit-token source
  still points at SEAMFIX1-AUDIT.md and now fails only that pin check).

## Layout constants quoted (scripts/make-production-image.py)

```python
SECTOR = 512
ESP_SECTORS = 512 * 2048            # 512 MiB
PE_SECTORS = 1638332                # 838825984 B, deploy SHRINK_SECTORS
MIN_USERDATA_SECTORS = 2048         # deploy MIN_REMAINDER_SECTORS (1 MiB)
TAIL_SECTORS = 34
DEFAULT_TOTAL_SECTORS = 32768 * 2048
MIN_ISO_BYTES = 524288001           # refuse ISO size <= 524288000 B
esp_first = 34
esp_last = esp_first + ESP_SECTORS - 1
win_first = esp_last + 1
win_last = win_first + win_sectors - 1
ud_first = win_last + 1
ud_last_min = ud_first + PE_SECTORS + MIN_USERDATA_SECTORS - 1
min_total_sectors = ud_last_min + 1 + TAIL_SECTORS
ud_last = total_sectors - 1 - TAIL_SECTORS
```

i.e. `min_total = 34 + 1048576 + win_sectors + 1640380 + 34` sectors;
userdata minimum including future pe = `1638332 + 2048 = 1640380` sectors.
For the 5 MiB synthetic ISO (win 10240s): min = 2699264s = 1382023168 B.
Window rule (PRODPAYLOAD1): `window = min(ISO size, Windows capacity)`;
ISO > capacity refused rc1 preflight, never truncated; success copies
whole ISO.

## Method / oracle

Deterministic RNG seed 20261223 (`random.Random(20261223)`), runner in
scratch `tmp/phase-fuzzfix11/fuzz11.py` (removed post-run). Independent
model recomputed every case from the constants above; per case: ≤2s,
rc ∈ {0,1} (argparse normalized rc1 per FUZZFIX8 `_Parser`, line 79-82),
no `Traceback`, no output >1 MiB, plan == model geometry (totals, per-part
LBA), refused cases leave out absent or sha/size unchanged, dry-runs write
nothing, ISO files sha-unchanged at end (`iso_untouched=1`). Successful
executes: independent GPT re-parse (PMBR, header/entry CRC, LBAs), assert
names exactly `[ESP, Windows, userdata]` — NO pe entry ever — userdata
≥1640380s, file size == planned total, windows-slice sha == ISO window sha.

Case allocation (163 total, new surface only):
sizewalk 20 (ISO 1048576/5242880/5242881/16777216 B × size-bytes at
min±2,±1,0,+1,+2 sectors), sizeodd 6 (0, 512, min−1B non-multiple,
min+1B, 1, −512), wincap 12 (windows-bytes at capacity ±1B and sector
boundaries incl. 2 execute refusals), isowin 2 (ISO ±1B vs exact-sector
capacity), sparse 12 (10 GiB and 2 GiB truncate-sparse ISOs: capacity
refusal dry+execute, below-min execute, plan dry, RNG-jittered sizes),
floor 3 (524288000 refuse / 524288001 plan / below-min non-multiple),
out-relations 5 (out==ISO execute, `./` form, symlink form, missing
parents inside ISO dir, parent-is-file), force/noforce 3 (non-GPT
sentinel dry-unchanged, no-force dry+execute refusal), arg garbage 16
(size/windows syntax, 0/negative, missing values, dry+execute conflict,
2^63/2^64 dry plans), huge-exec 1 (2^63 size-bytes execute must fail
clean), trailing-garbage 12 (appended 1B…100000B: capacity refusal +
plan), RNG jitter 52 (ISO × windows-bytes × size-bytes combos around
min), execute section 19 (8 paired dry+execute specs, trailing-garbage
execute, force-overwrite-non-GPT execute).

## Results (final rerun, seed 20261223)

```
total_cases=163 rc0=80 rc1=83
executes=10 gpt_checked=10 slice_checked=10 plan_checked=80
violations=0
fuzz_cases_wall_s=17.1
VERDICT CLEAN
```

`logs/phase-fuzzfix11-rerun.log`. Max case duration 0.503s (execute),
dry max 0.161s, timeouts 0. All 10 executes: GPT re-parse == plan, no pe,
userdata ≥1640380s, windows slice sha == ISO sha. All oversize/below-min/
sparse-huge refusals pre-write (out absent or unchanged), sparse-huge
refused by stat in ~0.06s with no allocation. Out==ISO refused in string,
`./`, and symlink forms with ISO sha unchanged. `--force` on existing
non-GPT file: dry-run leaves it unchanged; execute overwrites with valid
GPT (execute #10).

Trailing garbage — actual vs spec: appended bytes are simply part of the
ISO file (window = whole file). With default capacity (ceil) the garbage
is copied into the Windows slice (slice sha == sha of file incl. garbage,
case exec_trailg PASS); with `--windows-bytes` == original size it refuses
rc1 `exceeds Windows partition capacity`. This matches the PRODPAYLOAD1
window rule exactly; no copy-prefix truncation path exists or was taken.

Filesystem-full simulation: skipped per lane spec (no /dev/full execute).
Probe (`logs/phase-fuzzfix11-probes.log`): `--out /dev/full --execute
--force` and `--out /dev/null` both refuse rc1 at
`out parent /dev is not writable` before any write — clean, no traceback.

## Finding (1, minor, fixed same lane — see FUZZFIX11-AUDIT.md)

Below-minimum refusal message parenthetical mislabels the Windows sector
source when `--windows-bytes` is explicit: numbers were exact
(2701312s = 34+1048576+12288+1640380+34) but text said
`(ISO 5242880 B ceil/512)` while 12288 sectors came from
`--windows-bytes 6291456`. Minimized repro (pre-fix, verbatim in probes log):

```
FAIL --size-bytes 1382023168 B (2699264 sectors) below minimum 1383071744 B (2701312 sectors) = 34 front + ESP 1048576 + Windows 12288 (ISO 5242880 B ceil/512) + userdata_min_incl_future_pe 1640380 (pe 1638332 created later by scripts/deploy-winpe-pe.py + userdata remainder min 2048) + 34 tail
rc=1
```
argv: `--iso <5MiB synthetic> --out <scratch> --allow-small-iso --dry-run
--windows-bytes 6291456 --size-bytes 1382023168`. Guard math itself was
correct in all 163 cases; only the label was wrong. Fixed same lane.

Not a violation (documented timing limit): a valid execute at exactly
minimum size runs 1.74–2.04s standalone (3 probes,
`logs/phase-fuzzfix11-exec1probe*.log`) because line 310 sha256-hashes the
whole ≤2 GiB image (`OUT ... sha256=...`); at default size (32 GiB sparse)
the hash is skipped (`SKIPPED-large-image`) and executes take 0.13–0.61s.
Per FUZZ8 precedent the fuzz executes use default size to stay inside the
2s oracle; minimum-size execute GPT correctness is covered verbatim by
the SEAMFIX1/PRODPAYLOAD baselines below (no 2s cap there). No tool change
for this — not a layout defect.

Runner-side notes (not tool violations): run1 crashed on a runner
IndexError for missing `--size-bytes` value and run2 mis-expected
windows-bytes 5242879 as refusal (it ceils to the same 10240 sectors,
capacity 5242880 ≥ ISO, so rc0 is correct) and run3 hit the min-size
execute timing above; all corrected in the runner, final rerun CLEAN.
Logs kept: `logs/phase-fuzzfix11-run1.log` … `-run4.log`, `-rerun.log`.

## Limits

Huge valid executes (multi-GiB windows capacity / ISO >16 MiB copies)
unfuzzed by the ≤64 MiB streaming cap — dry plans for 2^63/2^64 sizes and
10 GiB sparse ISOs are covered, copies are not. Filesystem-full mid-write
skipped (state above). GPT re-parse in runner mirrors make-gpt layout
conventions (34 front / 34 tail), independent CRC/name/LBA checks.
