# RUNBOOK2-AUDIT — PHONE-READY seed run + consistency

Lane caps honoured: no QEMU, no builds, no git ops. Runs: `nice -n 10 timeout 60`.
Only candidate edit file: `PHONE-READY.md` — unchanged (no mismatch proven, below).

## 1. Harness PASS

- `python3 scripts/test-runbook.py` → rc0, 42/42 PASS.
- Log: `logs/phase-runbook2-pass.log` (`RESULT passes=42 fails=0`, `rc=0`).

## 2. Seed FAIL (previously skipped in RUNBOOK-AUDIT.md)

- `python3 scripts/test-runbook.py --seed` → rc1 (expected FAIL).
- Flips `Volume Down + Power` → `Volume Up + Power` (all occurrences) in a tmp copy.
- `RESULT seed passes=40 fails=3` — failing tokens: button words verbatim,
  `Volume Down + Power ~10 s`, `Volume Down + Power until`.
- Production doc untouched: script check PASS + external `sha256sum -c` on
  pre-seed hash OK (scratch copy, since removed).
- Note: script hardcodes its own transient scratch `tmp/phase-runbook/`
  (seed copy removed by script itself; verified absent after run). This
  lane's scratch was only `tmp/phase-runbook2/` (checker + before-hash).
- Log: `logs/phase-runbook2-seed.log` (`rc=1`).

## 3. Consistency: PHONE-READY commands/buttons vs BISECT-PROTOCOL / TEST-GUIDE

Whitespace-normalised (bold-stripped for phrases). Log: `logs/phase-runbook2-consistency.log`.

All 7 backtick spans in PHONE-READY verbatim in ≥1 source:

| PHONE-READY span | Source |
|---|---|
| `heimdall detect` | BISECT L180; TEST L444/L502 |
| `heimdall print-pit > tmp/phase-flash-pit.txt` | BISECT L187; TEST L503 |
| `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` | BISECT L193 |
| `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` | BISECT L208; TEST L461 |
| `BOOT upload successful` | BISECT L211 |
| `--BOOT` | BISECT/TEST passim |
| AP filename (exact) | BISECT L61; TEST L514 |

Button/phrase tokens all PASS (≥1 source): `Volume Down + Power`,
`Volume Down + Power ~10 s` (TEST), `VolDn+Power`, `for 10 seconds`,
`Volume Down + Power until` (TEST), `blue Download Mode screen showing
model SM-A715F` (BISECT L174-175), `Do not press Power, Volume, or any
button` (BISECT L141), `Do not unplug/replug` (BISECT L141), `do not
reflash boot10/boot11 just to recreate Stage 0`, `Stage 0 skipped —
phone already off`, `FD2 first`, `whole screen, top to bottom`,
`img size must be ≤ BOOT size else STOP` (BISECT L204), `SM-A715F only`,
`USB data cable (not charge-only), plugged directly into the computer`
(TEST L51-52), `positive heimdall detect` (TEST L447),
`not present locally yet`, `may not boot Android after a --BOOT flash`
(TEST), `CSC/OJM-only or BL-only files cannot restore the boot
partition` (TEST L518-519).

Checker artefacts, not mismatches:

- `battery at least 50%`: checker FAIL only on case — PHONE-READY L5
  sentence-start `Battery at least 50%.` vs BISECT L54 mid-sentence
  lower-case `battery at least 50%`. Same words/number; no edit.
- Non-command phone-step wording absent from sources (orchestration,
  not commands/buttons): `FULL screen, top to bottom` (sources: `whole
  screen`), `tell agent "ready"`, `warning screen` (already flagged in
  RUNBOOK-AUDIT.md; the verbatim `blue Download Mode screen…` wording
  follows it on the same line). No proven command/button mismatch → no edit.

## 4. Final record

- `PHONE-READY.md`: unchanged, 48 lines,
  sha256 `d25c2439f9407a16b1d4d6a6b2a142938839cd1bff9a68f86434b40b33b94325`.
- Scratch `tmp/phase-runbook2/` and script scratch `tmp/phase-runbook/`
  removed; both verified absent.
- Deliverables: `PHONE-READY.md`, `RUNBOOK2-AUDIT.md` (this),
  `logs/phase-runbook2-pass.log`, `logs/phase-runbook2-seed.log`,
  `logs/phase-runbook2-consistency.log`.
