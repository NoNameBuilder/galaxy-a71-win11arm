# HAKIOSPREP1 audit — original-hakios boot image wired into gated flash tooling

Integration only. No build, no flash, no device, no `--execute` in this lane.
Scratch only `tmp/phase-hakiosprep1/` (stub heimdall in scratch PATH, synthetic
PIT, flipped/oversize copies there; deleted after tests, verified absent).
Logs: `logs/phase-hakiosprep1-*.log`.

## Verdict

`HAKIOSPREP1-PASS` — `out/Mu-hakios-orig.img` re-verified live, added to the
known-sha case table in `scripts/flash-a71-boot.sh`, and both gated tools
(`flash-a71-boot.sh` dry-run and `flash-plan.py`) accept it by exact sha.
Stub flash calls total 0 in every leg. Device flash still requires the
same-session capture-pit gate below.

## Parse source (decides guide edit)

`scripts/flash-plan.py` is **script-driven, not guide-driven** (live lines):
docstring "the known-sha table is parsed from scripts/flash-a71-boot.sh text
at run time"; `TABLE_FILE = ROOT / "scripts" / "flash-a71-boot.sh"`;
`parse_table()` reads only the `case "$BASE" in ... esac` block of that file
(regex-scoped; comment at `TABLE_FILE`/`TABLE_RE`: "regex parse scoped to the
case "$BASE" block").

Therefore, per task conditionals: **only `scripts/flash-a71-boot.sh` was
edited; `TEST-GUIDE.md` was not edited** (no guide row). No concurrent-lane
timing issue from this lane: this lane did not edit `flash-plan.py`, and its
counts recompute live from the shell table on every run. (FUZZFIX38 may fuzz
`flash-plan.py` concurrently — a concurrent `TABLE_CAND_RE` change was in fact
visible in the final git diff, not made by this lane; the harness above passed
against the live parser, 16 entries. This lane makes no guide edit for it to race.)

## Image re-verify (`out/Mu-hakios-orig.img`)

Re-parsed in-lane (Android boot header v1, page 2048, gzip `decompressobj(31)`
stops at gzip EOF; FD file from HAKIOSORIG1 scratch is deleted, so embedded
FD is re-extracted img-internally and matched to the audit pins):

| Check | Live value | Expected (HAKIOSORIG1-AUDIT.md) |
|---|---|---|
| Size | 1488896 B | 1488896 B |
| sha256 (full) | `82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188` | `82aad9fb…07188` (prefix match, full match here) |
| Header | `ANDROID!` v1, page 2048, kernel_size 1483259 | v1 / 2048 / 1483259 |
| Kernel plain | 3146192 B = BootShim 464 + FD 3145728 | 3146192 B |
| BootShim sha256 | `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd` | `33465060…ce4bfd` |
| Embedded FD sha256 | `b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721` | `b908c665…eec721` — byte-equal to pinned FD sha |
| Gzip unused tail (DTB) | 388050 B, sha256 `451e5946f841fab9ad8b65b16e328e03560c64001c4d5600bcac3d016a023c14` | DTB sha `451e5946…a3d016a023c14` |
| `DXE Heap` bytes in FD | 3 | 3 (HAKIOSORIG1 verify log) |
| Size gate vs web BOOT hint | 1488896 <= 67108864 | <= 67108864 |

## Table edit (one line, existing format)

Basename token matches existing naming style (`Mu-*.img`, keyed by basename
in both tools). Added line verbatim in `scripts/flash-a71-boot.sh` (Gate 4
case table, after the `Mu-a71-boot-r09rev.img` entry, before `esac`):

```
  Mu-hakios-orig.img)        EXPECTED="82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188" ;;
```

No other table edits. `TEST-GUIDE.md` untouched (script-driven, above).

## Agreement (counts before/after, both parsers)

| Parser | Before | After |
|---|---|---|
| `scripts/flash-a71-boot.sh` case table (live regex count of `*.img) EXPECTED="<64hex>" ;;` lines) | 15 | 16 |
| `scripts/flash-plan.py` `parse_table()` (live, same file) | 15 (same source file; live-count recomputed) | 16 |

After: shell count == flash-plan parsed count == old+1 (16), dicts equal,
`Mu-hakios-orig.img -> 82aad9fb…07188` present in both.

## Dry-run gate tests (stub heimdall first in PATH, synthetic PIT)

Synthetic PIT: one `Entry #0`, `Name: BOOT`, `Block Count: 16384` (parser:
`scripts/pit-parse.py`) → `BOOT_bytes = 16384*4096 = 67108864`. Stub logs
every call; flash calls must stay 0. Never `--execute`.
Evidence: `logs/phase-hakiosprep1-dryrun.log`.

| Leg | Image / PIT | rc | Token (verbatim) | Stub flash |
|---|---|---:|---|---:|
| 1 orig dry-run | `out/Mu-hakios-orig.img` + synthetic PIT | 0 | `sha_gate=KNOWN MATCH expected=82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188`; `heimdall flash --BOOT out/Mu-hakios-orig.img`; `dry-run: nothing executed` | 0 |
| 2 unknown-sha | flipped-byte copy renamed `Mu-hakios-orig-flipped.img` | 1 | `REFUSE rc1: unknown sha (basename not in known table)` | 0 |
| 3 oversize | sparse 100 MiB (104857600 B) scratch copy, known basename | 1 | `REFUSE rc1: oversize img_size=104857600 > BOOT_bytes=67108864` + `STOP — do not flash.` | 0 |
| 4 junk PIT | garbage PIT, orig img | 2 | `BOOT-SIZE-NOT-FOUND`; `REFUSE rc2: PIT gate failed` | 0 |
| 5 baseline (FUZZFIX15 minimized spot) | `out/Mu-a71-boot16-fd16.img` known dry-run + synthetic PIT | 0 | `sha_gate=KNOWN MATCH expected=daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a` | 0 |
| 6 baseline | `python3 scripts/flash-plan.py out/Mu-a71-boot-bisect.img` | 0 | `table_match=true … (16 entries parsed from scripts/flash-a71-boot.sh)`, bisect sha `c4ff708b…cd5c82` | 0 (printer-only) |
| 7 new-entry plan | `python3 scripts/flash-plan.py out/Mu-hakios-orig.img` | 0 | `table_match=true basename=Mu-hakios-orig.img expected=82aad9fb…07188 (16 entries …)` | 0 (printer-only) |

Full FUZZFIX15 harness (`scripts/test-fuzzfix15.py`) was not run whole: its
audit/log needles pin the pre-edit 15-entry table; the minimized boot16
known-dry spot (leg 5) passed instead, per task allowance.

## Device-session next command (user + main agent gates; NOT run here)

Phone in Samsung Download mode, USB connected, project root, same session
(capture immediately before dry-run and execute; review gate lines between):

```bash
heimdall detect
bash scripts/capture-pit.sh --img out/Mu-hakios-orig.img
bash scripts/flash-a71-boot.sh out/Mu-hakios-orig.img
PITGO=1 bash scripts/flash-a71-boot.sh out/Mu-hakios-orig.img --execute
```

Stop on any `rc!=0` / `PIT-STOP` / sha or size refusal. NO flash was performed
this lane; phone / Download mode / real PIT remain user + main-agent gates.

## Harness

`scripts/test-hakiosprep1.py` (stdlib): live img sha/size + embedded FD/DTB
pins, audit tokens, shell-vs-plan table agreement (16, orig entry, added line
verbatim), stub-PATH dry-run legs rc0 KNOWN / flipped rc1 / oversize rc1 /
junk-PIT rc2 with `stub_flash=0`. `--seed`: flipped-byte scratch copy of
`Mu-hakios-orig.img` → FAIL rc1, scratch removed. Normal run self-cleans
`tmp/phase-hakiosprep1/`; post-cleanup PASS. Logs:
`logs/phase-hakiosprep1-dryrun.log`, `logs/phase-hakiosprep1-harness.log`,
`logs/phase-hakiosprep1-seed.log`.

## Files edited / delivered

- `scripts/flash-a71-boot.sh` — one known-sha line added (above).
- `HAKIOSPREP1-AUDIT.md` — this file.
- `scripts/test-hakiosprep1.py` — harness.
- `logs/phase-hakiosprep1-*.log` — dry-run + harness + seed logs.
- `TEST-GUIDE.md`, `scripts/flash-plan.py` — untouched (script-driven).
