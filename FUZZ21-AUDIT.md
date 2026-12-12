# FUZZ21-AUDIT — GPT-structure fuzz of scripts/make-gpt.py (fresh seed, report + evidence for FUZZFIX21)

Caps compliance: Python stdlib only, all runs `nice -n 10`, per-case timeout 2s.
No QEMU/emulation, no builds. Scratch only `tmp/phase-fuzzfix21/` (harness
removes it, asserts absent). Never wrote real `out/` images. Executed outputs
≤64 MiB by size; real allocation sparse (rc0 outputs alloc=20480 B in logs).
Fuzz cases wall pre-fix `fuzz_wall_s=27.6`, post-fix rerun `fuzz_wall_s=20.8`
(both ≤45s; logs `logs/phase-fuzzfix21-run-pre.log` / `-run-post.log`).

Start sha256 (actual, matches expected): scripts/make-gpt.py
703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0
End sha256 (after FUZZFIX21 same-lane fix): scripts/make-gpt.py sha256 8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff

VERDICT VIOLATIONS-FOUND (pre-fix; fixed in FUZZFIX21-AUDIT.md)

## Writer interface and contract (quoted, pre-fix lines)

CLI only: `scripts/make-gpt.py <out> --size-mib N [--esp-mib N]` (default
esp 512). There is no partition-spec API: LBAs, entry count and names are
computed/hardcoded, so prompt classes "overlap / duplicate names / >128
entries / oversize names" map to esp/size arithmetic and to the internal
`entry()` helper (probed separately below).

Entry/header writing (pre-fix lines 17-26):
`entry()` packs `<16s16sQQQ` then `name.encode("utf-16-le")[:72].ljust(72, b"\0")`;
`header()` packs `<8sIIIIQQQQ16sQIII` with `EFI PART`, rev `0x00010000`,
header size 92, first_usable 34, last_usable `total-34`, then
`ent_lba, 32, 128, ent_crc` (declared geometry 32 entries x 128 B), CRC
computed over the 92-byte header with CRC field zero, inserted at offset 16.

Alignment / partition math (pre-fix lines 38-48): `total = size_mib*2048`
sectors; `esp_first, esp_last = 34, 34 + esp_mib*2048 - 1`;
`win_first, win_last = esp_last+1, total-35`; `win_last <= win_first` ->
too-small rc1; `max(esp_last, win_first, win_last, total-1) > 2^64-1` ->
too-large rc1. Entries array `ljust(128*32)` = 4096 B (32x128), ESP then
Windows, both at primary (LBA2) and backup (`total-33`) seeks; backup
header at `total-1`. PMBR at 446: type EE, start 1, count
`min(total-1, 0xFFFFFFFF)`, `55 aa` signature.

Contract (actual): rc0 success prints
`{p}: {size} MiB ESP=[...] Windows=[...]`; rc1 clean `SystemExit` messages
(`esp-mib must be >= 0` pre-fix, `image too small`, `image too large`,
`cannot create output parent dir`, `cannot write output`); rc2 argparse
(missing/invalid/unknown args; `--help` rc0). No other rc observed.

## Consumer expectations (quoted)

`scripts/deploy-winpe-pe.py`: `SECTOR = 512` (line 28), docstring "GPT format
matches scripts/make-gpt.py (512 B sectors, 128-byte entries, header crc32 +
entries crc32)". `parse_header` honors header-declared `num`/`ent_size`
(58 <= size, 0 < num <= 16384). `parse_entries` (lines 100-101) refuses
`first > last or last > last_usable` — an inverted entry is unparseable.
WINPEPUSH1 slice math: pe 1638332 sectors = 838825984 B; synthetic deployed
geometry ESP[34,262177] userdata[262178,458785] pe[458786,2097117].

## Method

Deterministic `random.Random(20261233)` (seed=20261233). Generated 173
cases: valid12, esp0_overlap8, too_small12, negative8, overflow_or_huge15,
cli_malformed24, out_path fixtures14 (nested/dir/blocker-parent/existing/
symlinks incl. loop/readonly/long+unicode+space names/empty/dot),
random_pair80. Executed 159; 14 predicted-success >64 MiB cases refused by
generator math (not executed, no allocation), incl. size 128/1024 esp0 and
mid-range huge sparse lies (2^31..2^32 MiB). Plus 13 internal `entry()` API
probes (names). Per-case oracle: ≤2s, rc in {0,1,2}, no Traceback, rc0
alloc ≤64 MiB, out resolved inside scratch, and (B) independent GPT reparse
(header CRC recompute prim+bak, entries CRC, prim entries == backup entries,
backup ent_lba=total-33, PMBR, ranges within [34,total-34], pairwise
no-overlap, first<=last, name round-trip/padding, declared 32x128 geometry,
file size == total*512). (C) Consumer subset: `deploy-winpe-pe.py` dry-run
on curated esp0 outputs + every 3rd rc0 (cap 60); parseable iff INFO line
printed (load_gpt succeeded) with clean rc0/rc1.

Tokens pre-fix: cases_executed=159 cases_math_skipped=14 cases_generated=173 api_probes=13
rc=0x50 rc=1x93 rc=2x16 tracebacks=0 timeouts=0 badrc=0
violations_cli=7 write_bug=7 api_violations=6 violations_total=13
consumer_checked=21 consumer_parse_failures=6

## Violations (pre-fix)

1. WRITE-BUG esp-mib=0 inverted/overlapping ESP entry (7 CLI cases:
   #012 size1, #013 size2, #014 size3, #015 size8, #016 size16, #017 size64,
   #167 random size32; all `--esp-mib 0`). Writer rc0 prints
   `ESP=[34,33] Windows=[34,...]`: esp_last=33 < esp_first=34, and
   win_first=34 collides with ESP first LBA. Independent reparse:
   `entry0-inverted:[34,33]`. Consumer agrees — deploy rc1, no INFO,
   `FAIL primary entry 0 ('ESP') out of bounds: [34,33] last_usable=...`
   (6/6 curated esp0 consumer-checked; random #167 caught by B).
   Minimized (re-verified): `make-gpt.py <out> --size-mib 1 --esp-mib 0`
   -> rc0 `ESP=[34,33] Windows=[34,2013]`, entry0-inverted. Root cause:
   guard was `esp_mib < 0` (pre-fix line 34); FUZZFIX2 deliberately kept
   esp=0 rc0, but structural validation now proves its output is
   consumer-unparseable. Overlap-input verdict post-fix:
   overlap-input refuse rc1 clean (`esp-mib must be >= 1: 0`, no file).
2. API-only silent name mangle in `entry()` (6 probes, NOT CLI-reachable):
   names >72 UTF-16 bytes silently truncated (`'A'*37`, `'A'*100`,
   `'é'*37`, emoji*19), `'x'*35+emoji` truncates mid-surrogate-pair leaving
   an undecodable entry name, and `'A\0B'` round-trips as `'A'`.
   Minimized: `entry(..., 'A'*37)` decodes back to `'A'*36`.
   name_oversize=NOT-REACHABLE-VIA-CLI — CLI names are hardcoded
   `"ESP"`/`"Windows"`; in-repo library callers of `entry()` pass fixed
   short names (ESP/Windows/pe/userdata). Lone-surrogate names already
   raised UnicodeEncodeError from `.encode("utf-16-le")`.

Non-violations of note: overflow sector counts >2^64-1 refuse rc1
`image too large` before any file; byte counts >=2^63 refuse rc1
`cannot write output ... Python int too large to convert to C long`
(empty out file created inside scratch, alloc 0; oracle only requires
successful outputs validate); negative/zero/too-small rc1 clean; 5000-digit
ints, floats, hex, unknown/missing flags rc2 clean; `1_0`/`+8`/` 8`/`08`
parse as ints (argparse `int()`) and produce valid GPTs; out dir/blocker/
loop/readonly/long-name rc1 clean; unicode/space/symlink/existing-file
outs inside scratch rc0 and validate. No tracebacks, timeouts, bad rc,
or >64 MiB allocations in any executed case.

## Baselines (pre-fix, in fuzz logs; repeated post-fix)

- valid8: `--size-mib 8 --esp-mib 1` rc0 ESP=[34,2081] Windows=[2082,16349],
  independent reparse errs=[].
- WINPEREAL1 geometry (sparse, alloc=20480): `--size-mib 1024 --esp-mib 128`
  rc0 ESP=[34,262177] Windows=[262178,2097117]; deploy dry-run rc0 prints
  PLAN userdata -> [262178,458785], pe [458786,2097117]. baseline_ok=True.
- test-winpepush1.py itself not executed (its own scratch
  `tmp/phase-winpepush1/` is outside this lane's scratch-only cap); its
  synthetic geometry is reproduced in-lane by harness
  `scripts/test-fuzzfix21.py` (rename Windows->userdata with CRC patch,
  deploy dry-run asserts the same shrunk/pe ranges).

## Limits

14 huge predicted-success cases math-skipped (writer would sparse-truncate;
not run per ≤64 MiB cap) — overflow-refuse ranges were run and refuse by
math. Consumer check is a subset (21 pre / 15 post), not all rc0. NUL and
lone-surrogate argv tokens are not execve-encodable, so those name classes
were probed via the `entry()` API only. Validator honors header-declared
32x128 geometry (as deploy does); a first validator draft wrongly assumed
128 entries — corrected and pre-fix run repeated before conclusions (this
log is the corrected run).

## Deliverables

`FUZZ21-AUDIT.md` (this file), `FUZZFIX21-AUDIT.md`,
`scripts/test-fuzzfix21.py`, `logs/phase-fuzzfix21-run-pre.log`,
`logs/phase-fuzzfix21-run-post.log`, harness logs, fixed
`scripts/make-gpt.py`.
