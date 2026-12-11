# PITPARSE2-AUDIT — pit-parse.py robustness vs 6 NEW synthetic variants (host-only)

## Verdict: 6/6 variants PASS — no bug proven, parser NOT edited

Real `heimdall print-pit` format remains UNKNOWN per `PITPARSE-AUDIT.md`
(no recorded sample in repo; only failed-connection log
`tmp/phase-flash-pit.txt`). All sizes below are SYNTHETIC/invented,
labelled variants only, never device data. Partition names
BOOT/RECOVERY/SYSTEM/USERDATA from `PIT-AUDIT.md`.

Method: audit runner in scratch `tmp/phase-pitparse2/run_variants.py`
(deleted at lane end) wrote each variant file there and ran
`nice -n 10 python3 scripts/pit-parse.py <variant>` via subprocess,
asserting rc0, `raw_token=`/`parsed_int=`, verbatim BOOT line, decoy
absence, no traceback. Full variant contents + outputs:
`logs/phase-pitparse2-variants.log` (43 checks, rc0).

## Variant table

| ID | Labelled variant | BOOT shape (key lines) | Expected BOOT token | Got / rc | Verdict |
|---|---|---|---|---|---|
| V1 | colon table | `Partition: BOOT: 4194304` (after `BOOTLOADER: 99999999`, `BOOT_0: 88888888` rows) | `4194304` | `raw_token=4194304 parsed_int=4194304`, rc0 | PASS |
| V2 | space table with headers | header `Name BlockSize BlockCount`; row `BOOT 512 32768` | `32768` (BlockCount column; 512 skipped as <1000) | `32768/32768`, rc0 | PASS |
| V3 | `BOOT` uppercase size bytes | `BOOT 16777216 BYTES` (between `BOOT_0`/`BOOTLOADER ... BYTES` decoys) | `16777216` | `16777216/16777216`, rc0 | PASS |
| V4 | sectors variant (Block Count header) | `Name: BOOT` / `Block Size: 512` / `Block Count: 32768 sectors` | `32768` (Block Count token on that line) | `32768/32768`, rc0, size_line verbatim | PASS |
| V5 | CRLF endings | entry block, all 10 lines `\r\n` (crlf_count=10 in log), `Block Count: 2097152` | `2097152` | `2097152/2097152`, rc0 | PASS |
| V6 | leading INFO junk lines | 5 `INFO:` lines first (incl. `bootloader`/`BOOT_0`/`boot` + 99999999/88888888/77777777/1234567), then `Name: BOOT` / `Block Count: 8388608` | `8388608` | `8388608/8388608`, rc0 | PASS |

Mechanism per variant (parser read in `scripts/pit-parse.py`):
V1/V3 pass-2 standalone-token scan; V2 pass-2 with large-int ≥1000
skipping the 512 block-size column; V4 pass-1 exact `Name: BOOT` +
forward labelled `Block Count:` (trailing `sectors` word token carries
no value); V5 pass-1 after `splitlines()` strips `\r`; V6 pass-1 exact
name-field priority over earlier INFO junk, so junk numbers/`boot`
mentions never win.

Decoy contract held in every variant carrying them: `BOOT_0` and
`BOOTLOADER` sizes (99999999/88888888, plus V6 77777777/1234567) absent
from stdout. Exit-2 contract (`BOOT-SIZE-NOT-FOUND`, no traceback) not
exercised by these rc0 variants; re-proven by existing harness below
(negative fixture, live dump, missing file).

## Bug-fix decision

No proven failure → `scripts/pit-parse.py` NOT edited (per lane rule:
fix only proven failures, minimal, keep BOOT_0 decoy rejection + exit2).
`scripts/test-pitparse.py` NOT edited this lane; new asserts lived only
in the scratch audit-run above.

## Existing harness (regression, unchanged parser)

`nice -n 10 python3 scripts/test-pitparse.py` →
`logs/phase-pitparse2-harness.log`: PASS rc0, 37/37, incl. negative/
live/missing rc2 cases. Harness self-cleans `tmp/phase-pitparse/`.

## Deliverables / cleanup

- `PITPARSE2-AUDIT.md` (this file), `logs/phase-pitparse2-*.log`.
  No parser/harness edit.
- Scratch `tmp/phase-pitparse2/` deleted at lane end; proof +
  deliverable listing + parser/live-dump sha256 in
  `logs/phase-pitparse2-cleanup.log`. Pre-existing
  `tmp/phase-flash-pit.txt` untouched.
