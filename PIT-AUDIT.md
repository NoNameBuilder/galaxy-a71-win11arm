# PIT-AUDIT — BOOT capacity + WinPE `pe` plan vs PIT (host-only, NEGATIVE-absent)

## Verdict: NEGATIVE-absent — no usable PIT dump on host

No PIT entries exist in any host record. The only dump file,
`tmp/phase-flash-pit.txt` (389 B, sha256
`5288ab756353bcacc01b8d3742390ae637891cf1d8bca3cc30c094cf6784b45b`),
is a failed Heimdall connection log (raw lines quoted below): 0
`Entry #` blocks, no BOOT/RECOVERY/SYSTEM/USERDATA rows to parse.
Snapshot copy made first this lane: `tmp/phase-pit/pit-snapshot.txt`
(identical sha256; scratch removed at lane end, see cleanup log).

Device check (detect only, phone not disturbed): `heimdall detect`
→ `ERROR: Failed to detect compatible download-mode device.`,
exit 1 (`logs/phase-pit-detect.log`). Device is NOT in Download
mode, so `heimdall print-pit` was NOT run, per tasking. All device
partition sizes below are therefore UNKNOWN; only requirements and
exact formulas are stated. Nothing was flashed, no device ops.

## Raw dump lines (verbatim, tmp/phase-flash-pit.txt, 14 lines)

```
Heimdall v2.2.2

Copyright (c) 2010-2017 Benjamin Dobell, Glass Echidna https://glassechidna.com.au
Copyright (c) 2021-2024 Henrik Grimler
This software is provided free of charge. Copying and redistribution is encouraged.

Initialising connection...
Detecting device...
Claiming interface...
Initialising protocol...
ERROR: Protocol initialisation failed!

Releasing device interface...

```

## Parser spec (heimdall print-pit text)

Strict parse used by `scripts/test-pit.py`: an entry starts at
`Entry #<n>`; name from `Name:` (or `Partition Name:`); block count
from `Block Count:` (or `Partition Block Size/Count: <bs> / <bc>`);
block size from `Block Size:` (default 512). Bytes per partition =
blocks × 512 (× block_size when the dump states a different size).
Names below would be taken case-exact from a real dump; none exist yet.

## Device table (from dump): all UNKNOWN — absent

| Partition (required name) | Blocks (dump) | Block size | Bytes = blocks×512 | Status |
|---|---:|---:|---:|---|
| BOOT | — | — | UNKNOWN | absent (0 entries parsed) |
| RECOVERY | — | — | UNKNOWN | absent |
| SYSTEM | — | — | UNKNOWN | absent |
| USERDATA | — | — | UNKNOWN | absent |

## BOOT fit: requirement only (margin uncomputable until dump exists)

Real image sizes on host (`out/`, stat-verified by harness):

| Image | Bytes | Blocks ×512 (exact) |
|---|---:|---:|
| `out/Mu-a71-boot10.img` (current flash) | 1533952 | 2996 |
| `out/Mu-a71-boot9.img` | 1533952 | 2996 |
| `out/Mu-a71-boot.img` (boot8) | 1519616 | 2968 |
| `out/Mu-a71-boot-bisect.img` | 1517568 | 2964 |

- Requirement: BOOT bytes ≥ 1533952, i.e. BOOT blocks × 512 ≥ 1533952,
  i.e. BOOT block count ≥ 2996 blocks. Heimdall flash of boot9/boot10
  already succeeded on device (project history), but the partition
  block count itself is not recorded anywhere on host — fit is
  device-proven by that flash, not PIT-proven. This audit does not
  invent a margin.
- Margin formula for the next dump: `margin = BOOT_bytes − 1533952`;
  `margin % = margin / BOOT_bytes × 100`. Both need the real BOOT
  block count.
- FD11 bound: same pack format (header v1, page 2048). Observed
  packed sizes are all 15xxxxx: 1517568–1533952 B (boot8/boot9/boot10/
  bisect). FD11 expected in the same ≤1533952 B / ≤2996-block bound,
  but that is an expectation, not a proof — the built FD11 image
  must be stat-verified (`size ≤ BOOT_bytes`) before any flash.

## WinPE `pe` plan math (numbers only; userdata size UNKNOWN)

- Carrier spec: `out/a71-winpe.img` = 67108864 B = 64 MiB exactly
  = 131072 blocks ×512. Builder split (WINPE-AUDIT): ESP slice
  32 MiB + `pe` slice 32 MiB inside the 64 MiB carrier. The carrier
  is never flashed whole; on device the `pe` partition is created
  with recovery `parted` and the tree contents are pushed into it
  (TEST-GUIDE Step 2), so device `pe` size ≠ carrier size.
- Scenario A — `pe` sized exactly to the carrier:
  shrink userdata by 67108864 B = 64 MiB exactly.
  `userdata_new = userdata_old − 67108864 B`. userdata_old is
  UNKNOWN (no PIT), so the resulting userdata size cannot be stated.
- Scenario B — guide plan as written (WINPE-AUDIT rows 9–10,
  TEST-GUIDE Step 2): `mkpart userdata ext4 <Start> <End - 4GB>` then
  `mkpart pe fat32 <End - 4GB> <End>`. Read as 4 GiB:
  shrink = 4294967296 B = 4096 MiB, which is 4032 MiB more than the
  64 MiB carrier of Scenario A.
- GPT growth-direction caveat (MUST-VERIFY ON DEVICE): the sequence
  only frees tail space by ending the recreated `userdata` mid-disk
  and starting `pe` at that new end, with `pe` End = old userdata End
  (last usable LBA before the backup GPT header at disk end).
  Recreating `userdata` to the old End first, or letting `pe` End
  run past the old userdata End, overwrites/overlaps the backup
  header. Exact LBAs are UNKNOWN host-side — they come from the
  recovery `(parted) print` on device, checked twice before `rm`.

## Exact capture spec for user / next session (NOT executed here)

Phone in Samsung Download mode, USB data cable, from project root.
Detect first; only continue on a positive detect:

```
heimdall detect
heimdall print-pit > tmp/phase-flash-pit.txt
```

(Alternative equivalent form: `heimdall print-pit` with output
redirected to that file; `--file` is only for printing an already
saved PIT, not for fetching it.) Then re-run
`python3 scripts/test-pit.py`: with real entries present the harness
switches from NEGATIVE-absent to LIVE asserts (BOOT ≥ 1533952 B,
margin calc, USERDATA ≥ pe math).

## Harness proof (parser/math fixture — NOT device data)

`scripts/test-pit.py` (stdlib only) embeds a fixture PIT in
print-pit text shape; its block counts are invented and prove only
the parser and the arithmetic. Fixture table it parses:

| Fixture name | Blocks | Bytes (×512) |
|---|---:|---:|
| BOOT | 32768 | 16777216 |
| RECOVERY | 32768 | 16777216 |
| SYSTEM | 8388608 | 4294967296 |
| USERDATA | 209715200 | 107374182400 |

Fixture math (labelled FIXTURE in harness output, not the A71 PIT):
BOOT margin vs 1533952 = 15243264 B (90.8569% of fixture BOOT);
USERDATA − 64 MiB pe = 107307073536 B left (102336 MiB);
USERDATA − 4 GiB guide shrink = 103079215104 B left.

- Default run: NEGATIVE-absent asserts (0 live entries, ERROR line,
  this audit's verdict + capture command + detect guard, 1533952 /
  2996 requirement) + FIXTURE asserts + real `out/` size asserts.
- Seed (`--seed`): BOOT Block Count 32768 → 1000 (512000 B) in a
  `tmp/phase-pit/seed/` copy → BOOT-fit assert FAILs, exit 1
  (expected); live dump sha256 unchanged; seed dir self-removed.
- Logs: `logs/phase-pit-detect.log`, `logs/phase-pit-harness.log`,
  `logs/phase-pit-seed.log`, `logs/phase-pit-harness-postclean.log`,
  `logs/phase-pit-cleanup.log`. Post-cleanup harness re-run must
  PASS with `tmp/phase-pit/` absent.

## Deliverables / cleanup

- `PIT-AUDIT.md` (this file), `scripts/test-pit.py`,
  `logs/phase-pit-*.log`. No dump copy delivered (embedded table
  above; live dump remains the pre-existing `tmp/phase-flash-pit.txt`,
  untouched).
- Scratch `tmp/phase-pit/` deleted at lane end (verified in cleanup log).
