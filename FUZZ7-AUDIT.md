# FUZZ7-AUDIT — Python-only mutational fuzz of deploy-winpe-pe.py + push-winpe-contents.py (report only)

Caps: LIGHT only, `nice -n 10`, per-case timeout 2s, fuzz_cases_wall_s=33.7
(limit 45s), total_wall_s=34.1. No QEMU/Wine/unicorn/AFL/syzkaller/emulation,
no builds. Synthetic GPT files only in scratch `tmp/phase-fuzz7/`, removed
post-run (harness asserts absent). No real image ever touched. No target
script modified by this lane (see FUZZFIX7-AUDIT.md: NONE-FOUND, no fixes).

## Targets

1. `scripts/deploy-winpe-pe.py IMAGE --pe-image P [--execute]` — shrinks
   `userdata`, creates `pe` slice (1638332 sectors), patches primary+backup
   GPT. Default dry-run. sha256 (unchanged):
   `20ffb34f866193a5c65a29bc0cd4bc8be4da23983902ecb1fbbe714169f244e9`
2. `scripts/push-winpe-contents.py IMAGE --pe-image P [--execute]` — writes
   pe-image bytes only inside existing `pe` slice, sha-verified. Default
   dry-run. sha256 (unchanged):
   `b3de2539b38b3cedf7144b77d2742c24c320f9b9cf35ded8de379d3427f055ca`

Seeds (synthetic, `scripts/make-gpt.py`, ESP 1MiB): small 6MiB
(`small-undep` Windows→`userdata`, `small-dep` Windows→`pe`, `small-win`
pristine) and large 802MiB (`large-undep`, `large-dep` via real
`deploy-winpe-pe.py --execute`; large userdata exactly 1640380 sectors =
minimum 1638332 shrink + 2048 remainder). Sparse extent copy per case.

## Method / oracle

Deterministic RNG seed 20261218 (`random.Random(20261218)`), rng_seed=20261218.
deploy_cases=102 push_cases=100 total_cases=202
dry_cases=178 execute_cases=24
Groups deploy: gpt_header 22, gpt_entry 13, truncate 10, deployed_seed 11,
fallback 5, large_seed 7, gpt_geom 9, cli_path 20, execute_refusal 2, random 3.
Groups push: pe_size 9, execute_valid 5, execute_refusal 7, gpt_mut 31,
gpt_geom 6, no_pe 5, truncate 9, large_seed 6, cli_path 17, random 5.

Mutations: GPT header/entry corruption (signatures, header CRC, entries CRC,
my_lba/alt_lba lies, last_usable lies 0/huge/small, ent_lba lies 0/huge/backup,
num 0/16385, hsize 91/93/512, rev lie, entry first>last, last>usable, first=0,
name lies incl. upper/unicode/surrogate/empty/long, dup entries, zero type,
stale-CRC flips prim/bak); truncations (0,100,511,512,1024,4096,mid,
-1 sector, -1 byte, 1500B execute); pe-image size lies (0, 1B, exact,
exact-512, over-512, 2GiB sparse huge); wrong names; `IMAGE==pe-image`
(same path, symlink, hardlink); directories/fifo/missing/unreadable/
readonly/symlink as image or pe-image; `--whole`, `--whole-disk`,
`--whole=...`, `--execute --dry-run`, no args, missing flag values, unknown
flags, extra positional, repeated `--pe-image`; geometry lies (num/ent_size
1,33,57,58,129,512,0,0xFFFFFFFF,16384 with CRCs re-fixed under geometry);
random byte flips in prim/bak GPT areas; zero spans.

Oracle per case: terminates ≤2s; rc in documented contract (0 dry/execute-ok,
1 clean refuse; argparse rc2 only with `usage:` in stderr — FUZZ4 precedent,
counted non-violation); NO `Traceback`; dry-run NEVER modifies file (sha256
before/after every dry case); execute cases sentinel bytes before/after pe
slice sha-checked (no writes outside slice); no hang/oversize
(stdout_cap_bytes=1000000, per_case_timeout_s=2, wall_cap_s=45);
max_case_s=0.132. Execute cases only on scratch copies; pass-parse structural
lies (e.g. backup ent_lba→primary, hsize>92) kept dry-only to avoid huge
`.bak-gpt`/allocation on execute. Large-seed dry cases limited (5/target) so
full 842MiB sha before/after fits the 45s wall.

## Results

- deploy_cases=102 push_cases=100 total_cases=202
- violations_deploy=0 violations_push=0 violations_total=0
- rc_dist_deploy: rc=0x2, rc=1x96, rc=2x4
- rc_dist_push: rc=0x22, rc=1x73, rc=2x5
- dry_cases=178 execute_cases=24
- max_case_s=0.132
- fuzz_cases_wall_s=33.7
- total_wall_s=34.1
- VERDICT NONE-FOUND

## Violations

NONE-FOUND. violations_total=0. No Traceback, no timeout, no dry-run write,
no outside-slice write, no sentinel breach, no unexpected new file, no
pe-image modification, no size change, no bad rc in any of 202 cases.

## Minimized repros

MINIMIZED none: no violations to minimize (violations_total=0)

## Limits

LIGHT Python-only mutational fuzz; oracle above only. rc=2 treated as
non-violation only when stderr contains `usage:` (argparse). Cases that
parse successfully despite structural lies (ent_lba→backup in prim only,
hsize 93/512 CRC-fixed, last_usable not exactly total-34, first_usable lie,
pe first=0, type/unique GUID flips) return rc=0 dry plan; execute behaviour
for those lies was intentionally not exercised (dry-only list in fuzzer
plan). Large-seed coverage is a subset (hash cost). Fuzzer itself scratch-only,
not delivered; `logs/phase-fuzz7-run.log` + `logs/phase-fuzz7-minimize.log`
are the evidence.
