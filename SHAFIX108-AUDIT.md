# SHAFIX108-AUDIT — HEALTH284 FAIL-STATE recheck `scripts/test-assets297.py` (assets297 repro rc1, trio-only fail, SUPERSEDED-BY-CLEANUP)

Lane SHAFIX108 (race-class investigation; edit ONLY if genuine FAIL reproduced NOW and harness genuinely broken; Python only `nice -n 10` ≤60s each, no QEMU/emulation, no builds/compiles, scratch only `tmp/phase-shafix108/`, removed at end).
Evidence: `logs/phase-shafix108-*.log`, never staged by this lane.

Verdict: SUPERSEDED-BY-CLEANUP-STOP-no-edit
GENUINE-FIX: none
No edit to `scripts/test-assets297.py` or `ASSETS297-AUDIT.md` (preserve snapshot record).

## HEALTH284 record (verbatim, quoted)

- `HEALTH284-AUDIT.md`: HEAD start/sweep-end `2093a462536e7c0b38b2ed21b71738c9fe4962f7`, PASS7 FAIL1 ABSENT4; compact `PASS7/FAIL1/ABSENT4-push322,hangsynth210,release276,tmpimage314`.
- FAIL-STATE harness (1): `scripts/test-assets297.py` FAIL rc1, `RESULT FAIL live`, not retried (`logs/phase-health284-test-assets297.py.log`).
- HEALTH284 assets297 log lines (verbatim): `DF_FREE_LIVE 7901208576`; `HEAD_SHORT_LIVE 2093a46`; `IMG_COUNT_LIVE 15`; `tmp/phase-fd10 LIVE isdir=False`; `tmp/phase-drivers2 LIVE isdir=False`; `tmp/phase-pack10 LIVE isdir=False`; `RESULT FAIL live`; `rc=1`.
- ASSETS297 snapshot context (brief): snapshot correct at snapshot time trio PRESENT HOLD (2026-12-12 ~13:41+02:00); user-ordered extreme cleanup after snapshot deleted `tmp/phase-fd10`+`tmp/phase-drivers2`+`tmp/phase-pack10` (+other phase dirs, 1367084995B) then stray `tmp/` root txt/log files. DF changed. ASSETS298 successor lane in-flight measuring post-cleanup.

## Repro NOW (once, verbatim)

- Command `nice -n 10 timeout 60 python3 scripts/test-assets297.py` run once: `logs/phase-shafix108-repro-assets297.log`.
- HEAD at repro: `6c13e0a8b84fbf0df949b245a05cc0a40f798135` (HEAD moved since HEALTH284 `2093a462536e7c0b38b2ed21b71738c9fe4962f7`; print-only in harness live()).
- assets297 repro rc=1 as found (state rc; assets297 does NOT PASS now): `rc=1`; `RESULT FAIL live`.
- Repro lines verbatim: `DF_FREE_LIVE 17371922432`; `DF_GATE_LIVE_MARGIN 9930002432`; `HEAD_SHORT_LIVE 6c13e0a`; `IMG_COUNT_LIVE 15`; `Mu-a71-boot-r09rev.img LIVE_SIZE 1564672`; `Mu-a71-boot12.img LIVE_SIZE 1564672`; `Mu-a71-boot12-fd12.img LIVE_SIZE 1564672`; `FEEDS_LIVE ['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`; `tmp/phase-fd10 LIVE isdir=False`; `tmp/phase-drivers2 LIVE isdir=False`; `tmp/phase-pack10 LIVE isdir=False`; `RESULT FAIL live`.
- No `RESULT FAIL missing=` line: audit token check passed, harness proceeded to `live()` (lines 43-45 of `scripts/test-assets297.py`).

## Per-check classification

| check (`scripts/test-assets297.py` live()) | NOW result | class |
|---|---|---|
| audit token `check(text)` (l.43-44) | PASS (no missing, proceeded to live) | not a fail |
| DF_FREE_LIVE print only (l.11-13); snapshot `DF_FREE 6399148032` -> HEALTH284 `DF_FREE_LIVE 7901208576` -> now `DF_FREE_LIVE 17371922432` | value changed, no fail gate on value | SUPERSEDED-BY-CLEANUP (informational) |
| HEAD_SHORT_LIVE print only (l.15-16) | `6c13e0a` now vs `2093a46` HEALTH284, no gate | SUPERSEDED-BY-CLEANUP (informational) |
| IMG_COUNT_LIVE 15 + img set match (l.17-18) | PASS live (no `IMG_SET_MISMATCH`) | PASS |
| trio img sizes 1564672 x3 (l.19-21) | PASS live | PASS |
| FEEDS_LIVE 2 + mu dir/link (l.22-26) | PASS live (no `MU_NOT_DIR`, no `LINK_BAD`) | PASS |
| `tmp/phase-fd10` isdir (l.27-29) | `tmp/phase-fd10 LIVE isdir=False` — sets ok=False | SUPERSEDED-BY-CLEANUP |
| `tmp/phase-drivers2` isdir (l.27-29) | `tmp/phase-drivers2 LIVE isdir=False` — sets ok=False | SUPERSEDED-BY-CLEANUP |
| `tmp/phase-pack10` isdir (l.27-29) | `tmp/phase-pack10 LIVE isdir=False` — sets ok=False | SUPERSEDED-BY-CLEANUP |
| SIBLING_LIVE prints (l.30-31) | print only, no fail gate (`PUSH322-AUDIT.md present=False` unchanged) | not a fail |

- Sole fail cause of `RESULT FAIL live` rc1: the three trio isdir checks l.27-29. All deleted by post-snapshot user-ordered cleanup. Snapshot historically correct.
- No check fails for a reason unrelated to cleanup: no genuine harness break reproduced NOW. GENUINE-FIX: none. NO edit to assets297 harness/audit.
- successor/status recheck: ASSETS298 lane (post-cleanup) supersedes snapshot measurements; this lane does not edit ASSETS297.

## Harness / seed / cleanup

- Harness: `scripts/test-shafix108.py` (stdlib only; asserts verdict token + assets297 repro rc=1 as found from `logs/phase-shafix108-repro-assets297.log` + trio currently absent; does NOT rerun or assert PASS for `scripts/test-assets297.py`; `<path>` validates that file instead).
- Logs: `logs/phase-shafix108-repro-assets297.log`, `logs/phase-shafix108-stat.log`, `logs/phase-shafix108-seed.log`, `logs/phase-shafix108-test-shafix108.log`, `logs/phase-shafix108-postcleanup.log`, `logs/phase-shafix108-cleanup.log`.
- Seed: flipped verdict token in tmp copy must FAIL rc1 (`ok   seed: flipped token SUPERSEDED-BY-CLEANUP-STOP-no-edit->SUPERSEDED-BY-CLEANUP-STOP-no-ediX rejected`); tmp seed copy under `tmp/phase-shafix108/` only, removed at end (`logs/phase-shafix108-seed.log`).
- Post-cleanup PASS: `scripts/test-shafix108.py` PASS rc0 (`RESULT PASS`) after tmp seed copy removed (`logs/phase-shafix108-postcleanup.log`); scratch `tmp/phase-shafix108/` removed, verify absent (`logs/phase-shafix108-cleanup.log`).
- SHAFIX108-AUDIT.md
- scripts/test-shafix108.py
