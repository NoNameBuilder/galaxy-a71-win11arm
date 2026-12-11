# PITPARSE4-AUDIT — pit-parse.py BINARY-LITERAL-TEMPLATE fixtures A/B (host-only)

## Verdict: 2/2 PASS — no bug, parser NOT edited

Built fixtures A/B strictly from `HEIMBIN-AUDIT.md` quoted local-binary
literals (label `BINARY-LITERAL-TEMPLATE`, `%d`/`%s` filled, no other
literal invented): `--- PIT Header ---`, `--- Entry #%d ---` @0x14626,
`Partition Block Count: %d` @0x146f2 before `Partition Name: %s`
@0x14743, `Partition Block Size/Offset: %d` (literal proven in binary;
its runtime position is not proven per HEIMBIN §3 caveat — fixture
places it before Block Count, parser excludes Block Size lines in any
position). Counts synthetic/invented, never device data. Current
`scripts/pit-parse.py` (sha256
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
unchanged from PITPARSE3 post-fix) parsed both fixtures as expected,
so no proven failure and no edit. Old harnesses not rerun: edit
condition never fired (task reruns them only if edited).

## 1. Fixtures — expected vs actual

Harness runs parser via `nice -n 10` subprocess on each fixture
(`logs/phase-pitparse4-harness.log`, rc0, 30 checks, 0 failures):

| Fixture | Layout (Block Count before Name) | Expected | Actual |
|---|---|---|---|
| A | `--- PIT Header ---`; Entry #0 RECOVERY 65536, Entry #1 BOOT **32768** (Block Count first, then Name), Entry #2 MODEM 131072 decoy; each entry has a `Partition Block Size/Offset: 512` line | rc0 `parsed_int=32768` | rc0 `raw_token=32768 parsed_int=32768`, size_line `Partition Block Count: 32768` — PASS |
| B | A + BOOT_0 entry (count 111) immediately before BOOT, entries renumbered | rc0 exact BOOT `32768`, 111 rejected | rc0 `raw_token=32768 parsed_int=32768`; 111/65536/131072/512 absent — PASS |

Each found case also asserts rc0, verbatim `Partition Name: BOOT` and
`Partition Block Count: 32768` lines, decoy counts absent (A:
65536/131072; B: 111/65536/131072), Size/Offset 512 absent, no traceback.

## 2. Bug? No — parser unchanged

No fixture failed, so the edit condition (proven failure only) never
fired. `scripts/pit-parse.py` sha256 before/after =
`d3ed18c8…271b572` above; harness asserts parser hash untouched.
Exit-2 contract and BOOT_0 rejection hold under the binary-literal
template (seed below).

## 3. Harness

- New: `scripts/test-pitparse4.py` (stdlib, subprocess `nice -n 10`
  per fixture; generates A/B in `tmp/phase-pitparse4/fixtures/`,
  self-cleans every exit). Default PASS rc0, 30 checks
  (`logs/phase-pitparse4-harness.log`), plus post-cleanup rerun PASS
  rc0 (`logs/phase-pitparse4-harness-postclean.log`).
- Seed: `--seed` renames fixture A's `Partition Name: BOOT` →
  `BOOT_0` in its tmp copy → parser rc2 `BOOT-SIZE-NOT-FOUND` →
  found-assert FAIL → harness rc1 expected
  (`logs/phase-pitparse4-seed.log`,
  `logs/phase-pitparse4-seed-postclean.log`).
- Old: `scripts/test-pitparse.py` / `scripts/test-pitparse3.py` /
  `scripts/test-pitweb.py` not rerun (parser unedited; rerun
  conditional on a proven-fix edit, which did not occur).

## 4. Deliverables / cleanup

- Deliverables: this audit (`PITPARSE4-AUDIT.md`),
  `scripts/test-pitparse4.py`, `logs/phase-pitparse4-*.log`.
  `scripts/pit-parse.py` NOT edited (no proven bug) — not re-delivered.
- Scratch `tmp/phase-pitparse4/` deleted by harness, verified absent
  before post-clean reruns and at end
  (`logs/phase-pitparse4-cleanup.log`). No emulation/QEMU, no builds,
  no heimdall execution or binary read (literals taken from
  HEIMBIN census only), no git ops.
