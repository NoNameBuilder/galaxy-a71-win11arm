# HANGRC1-AUDIT — HANGSYNTH60 re-validation post SHAFIX58 (static only, no edits)

Lane HANGRC1. Static only, no edits to target audit/harness, no emulation/QEMU, no builds.
Python harness runs only (`nice -n 10`, ≤60s). Scratch only `tmp/phase-hangrc1/` (removed, verified absent).
Logs: `logs/phase-hangrc1-*.log`. HEAD: `cc38b5bb577b829aeac3ee33512d49beff0aa393`.

Verdict: HANGSYNTH60-CURRENT

## Prior race (SHAFIX58)

- HEALTH89 at its turn: `scripts/test-hangsynth60.py` rc1, `FAIL  audit: token 'OUTCOME-CURRENT'` + `RESULT FAIL: 1` (`HEALTH89-AUDIT.md:61`, `logs/phase-health89-test-hangsynth60.log`), audit then `34482 B`.
- SHAFIX58-AUDIT.md: race resolved, harness untouched rc0. Completed audit `34573 B` (+91B: `34573-34482 = 91 B`), token-bearing segment landed after HEALTH89 turn. Live audit sha256 `1db44097609afe6109cc32107ea1bf1286632d1846a171850461b0a666b07219`, harness sha256 `9d5d24bc47057a5036280d177ee6c47289b52cba023615d2c6eb5fa67f60cc04` (unchanged pre/post SHAFIX58, still now).

## Repro now (verbatim)

| harness | rc | result | log |
|---|---|---|---|
| `scripts/test-hangsynth60.py` | 0 | `RESULT PASS` | `logs/phase-hangrc1-hangsynth60.log` |

## Checks

- Token `OUTCOME-CURRENT` live at `acpi/HANGSYNTH60-AUDIT.md:279` (count 1, `34573 B`):
  `D59-01 / STOCKSESS8 D58-01 / OUTCOMERC4 D57-02 (\`OUTCOME-CURRENT\`` (continues `:280` `` @`9c16c7472f13bdea40eab67cb9bec95db2085b72`, `DECISION-ROWS: 27` there) ``).
- Chain `PASS-L5` current: `acpi/HANGSYNTH60-AUDIT.md:42` `READINESS-CHAIN: PASS-L5`.
- Sibling `acpi/HANGSYNTH61-AUDIT.md` PRESENT at snapshot (`34892 B`, 423 lines, `scripts/test-hangsynth61.py` PRESENT `15588 B`, `tmp/phase-hangsynth61` ABSENT = lane cleaned, snapshot-or-absent): its `:40` `READINESS-CHAIN: PASS-L5`, base row quotes v60 `READINESS-CHAIN: PASS-L5` (`34573 B, 421 lines`). No chain flip vs v60.

STALE: none. No token stale, no chain stale.

## Harness

- `scripts/test-hangrc1.py` (stdlib): tokens `HANGSYNTH60-CURRENT`, `OUTCOME-CURRENT`, `PASS-L5`, `READINESS-CHAIN: PASS-L5`, `1db44097609afe6109cc32107ea1bf1286632d1846a171850461b0a666b07219`; live checks token at `:279` in `acpi/HANGSYNTH60-AUDIT.md` and HANGSYNTH61 snapshot-or-absent PASS-L5 match if present. Optional path arg validates that file instead.
- Seed flip: tmp copy in `tmp/phase-hangrc1/`, `OUTCOME-CURRENT` → `OUTCOME-STALE!`, must FAIL rc1 (`logs/phase-hangrc1-seed.log`).
- Post-cleanup rerun PASS rc0 (`logs/phase-hangrc1-postcleanup.log`).

## Cleanup

Scratch `tmp/phase-hangrc1/` removed, verified absent (`logs/phase-hangrc1-cleanup.log`).
Deliverables only: `HANGRC1-AUDIT.md`, `scripts/test-hangrc1.py`, `logs/phase-hangrc1-*.log`.
