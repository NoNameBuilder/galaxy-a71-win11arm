# PITPARSE3-AUDIT — pit-parse.py upstream-template regression fixtures F1-F5 (host-only)

## Verdict: 5/5 PASS — no bug, parser NOT edited

Built 5 fixtures strictly from the upstream template quoted in
`PITWEB-AUDIT.md` §1-2 (label `UPSTREAM-TEMPLATE`): per entry
`--- Entry #N ---` header, `Partition Block Count:` **before**
`Partition Name:`, with `File Offset (Obsolete):` /
`File Size (Obsolete):` lines between count and name, under the
`Entry Count:` / `Unknown 1:` … `Unknown 8:` header block. All counts
invented, never device data. Current `scripts/pit-parse.py`
(sha256 `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
the PITWEB post-fix build) parsed every fixture as expected, so no
proven failure and no edit. Old harnesses still rc0 (below).

## 1. Fixtures — expected vs actual (per fixture)

Harness runs parser via `nice -n 10` subprocess on each fixture
(`logs/phase-pitparse3-harness.log`, rc0, 43 checks, 0 failures):

| Fixture | Layout (Block Count before Name) | Expected | Actual |
|---|---|---|---|
| F1 | RECOVERY 65536, **BOOT 32768**, MODEM 131072 | rc0 `parsed_int=32768` | rc0 `raw_token=32768 parsed_int=32768`, size_line `Partition Block Count: 32768` — PASS |
| F2 | **BOOT 16384** first, RECOVERY 65536, MODEM 131072 | rc0 `parsed_int=16384` (its own, distinct) | rc0 `raw_token=16384 parsed_int=16384` — PASS |
| F3 | BOOTLOADER 8192, BOOT_0 16384, **BOOT 32768** last | rc0 exact BOOT `32768` | rc0 `raw_token=32768 parsed_int=32768`; decoys 8192/16384 absent — PASS |
| F4 | CRLF (`\r\n`) version of F1 | rc0 `parsed_int=32768` | rc0 `raw_token=32768 parsed_int=32768` — PASS |
| F5 | RECOVERY 65536, MODEM 131072 only, no BOOT | rc2 `BOOT-SIZE-NOT-FOUND` | rc2, token on stdout+stderr, no traceback — PASS |

Each found case also asserts rc0, verbatim `Partition Name: BOOT` and
`Partition Block Count: <expected>` lines, decoy counts absent
(F1/F4: RECOVERY 65536 and MODEM 131072; F2: 65536/131072; F3: 8192/16384).

## 2. Bug? No — parser unchanged

No fixture failed, so the task's edit condition (proven failure only)
never fired. `scripts/pit-parse.py` sha256 before/after = post-fix
`d3ed18c8…271b572` above; harness asserts parser hash untouched.
Entry-boundary (`ENTRY_RE`) + obsolete-field guard from PITWEB hold
for middle/first/last BOOT positions, decoy names, and CRLF input.

## 3. Harnesses

- New: `scripts/test-pitparse3.py` (stdlib, subprocess `nice -n 10`
  per fixture; generates F1-F5 in `tmp/phase-pitparse3/fixtures/`,
  self-cleans every exit). Default PASS rc0, 43 checks
  (`logs/phase-pitparse3-harness.log`), plus post-cleanup rerun PASS
  rc0 (`logs/phase-pitparse3-harness-postclean.log`).
- Seed: `--seed` renames F1's `Partition Name: BOOT` → `BOOT_0` in its
  tmp copy → parser rc2 `BOOT-SIZE-NOT-FOUND` → found-assert FAIL →
  harness rc1 expected (`logs/phase-pitparse3-seed.log`,
  `logs/phase-pitparse3-seed-postclean.log`).
- Old: `scripts/test-pitparse.py` PASS rc0, 37/37
  (`logs/phase-pitparse3-pitparse.log`); `scripts/test-pitweb.py`
  PASS rc0, 15/15 (`logs/phase-pitparse3-pitweb.log`). Run although
  parser unedited, for the rc record.

## 4. Deliverables / cleanup

- Deliverables: this audit (`PITPARSE3-AUDIT.md`),
  `scripts/test-pitparse3.py`, `logs/phase-pitparse3-*.log`.
  `scripts/pit-parse.py` NOT edited (no proven bug) — not re-delivered.
- Scratch `tmp/phase-pitparse3/` deleted by harness, verified absent
  before post-clean reruns and at end (`logs/phase-pitparse3-cleanup.log`).
  No emulation/QEMU, no builds, no heimdall device commands, no git ops.
