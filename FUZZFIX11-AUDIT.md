# FUZZFIX11-AUDIT — fix + rerun + baselines (lane FUZZFIX11)

Companion to FUZZ11-AUDIT.md (full method/results). This file records the
fix, the clean rerun, and verbatim baselines.

## Fix (one line, message text only)

`scripts/make-production-image.py` below-minimum refusal (layout math,
`win_sectors` source label). Before:

```python
f"+ Windows {win_sectors} (ISO {ist.st_size} B ceil/512) "
```

After:

```python
f"+ Windows {win_sectors} ({('--windows-bytes ' + str(a.windows_bytes) + ' B') if a.windows_bytes is not None else ('ISO ' + str(ist.st_size) + ' B')} ceil/512) "
```

No guard math changed: the refuse condition
`total_sectors < min_total_sectors` with
`min_total = 34 + ESP 1048576 + Windows + userdata_min_incl_future_pe 1640380 + 34`
(canonical 5 MiB synthetic minimum 1382023168 B = 2699264 sectors)
already refused every below-floor size with exact byte/sector numbers in
all fuzz cases (verified at min−2,−1 sectors and min±1B across 4 ISO
sizes and the explicit-windows probe). Sparse-huge ISOs were already
refused by stat (`ist.st_size > win_capacity`, ~0.06s, out absent) before
any copy; no new guard was needed. Default-windows message text is
byte-identical to before (PRODIMG1 test-e still passes verbatim).

Sha: start `5770ae88eff50208cab7171dad598be73d1c3cb9976319d11bb63e0c6994f391`
→ end `da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49`.

## Rerun (seed 20261223, post-fix)

```
total_cases=163 rc0=80 rc1=83
executes=10 gpt_checked=10 slice_checked=10 plan_checked=80
violations=0
fuzz_cases_wall_s=17.1
VERDICT CLEAN
seed 20261223
```

(`logs/phase-fuzzfix11-rerun.log`; pre/post identical case set.)

## Baselines (verbatim, post-fix)

SEAMFIX1 chain — `scripts/rehearse-production.py` (scratch
`tmp/phase-prod-rehearse2/run1`, removed after; `logs/phase-fuzzfix11-baseline-rehearse.log`):

```
STEP4-PASS rc=0 pe created by deploy
STEP5-PASS rc=0 pe slice sha match, sentinels=4 unchanged, windows unchanged
ENTRY idx=0 name=ESP first=34 last=1048609 sectors=1048576
ENTRY idx=1 name=Windows first=1048610 last=1058849 sectors=10240
ENTRY idx=2 name=userdata first=1058850 last=1060897 sectors=2048
ENTRY idx=3 name=pe first=1060898 last=2699229 sectors=1638332
STEP6-PASS rc=0 final GPT table printed, matches plan
REHEARSAL-PASS steps=6
```

PRODPAYLOAD harness — `scripts/test-prodimg-payload.py`
(`logs/phase-fuzzfix11-baseline-payload.log`): all 17 live checks PASS
(floor refusal, dry-run plan-only/unchanged, execute rc0/PAYLOAD line/
size, GPT re-parse `[('ESP',34,1048609),('Windows',1048610,1058849),('userdata',1058850,2699229)]`,
no-pe-entry, userdata-covers-future-pe-region ud_sectors=1640380,
windows-slice sha == source, ESP marker, userdata zeroed incl future pe,
no-force/oversize/ISO==out refusals). Sole FAIL: `audit-tokens
bad=['script-sha256']` — the harness pins the current prodimg sha in
SEAMFIX1-AUDIT.md (`5770ae88…`), superseded by `da27d318…` in this lane;
pin must move to this audit in a follow-up lane (same pattern as
SEAMFIX1's token-source move). `OVERALL FAIL (1 fail)`, rc1, token only.

PRODIMG1 a–e — `scripts/test-prodimg1.py`
(`logs/phase-fuzzfix11-baseline-prodimg1.log`): `ALL PASS`, rc0
(a iso-absent/env/floor rc1, b dry plan order ESP/Windows/userdata
min_ud=1640380, c execute GPT re-parse + size/sha, d no-force rc1,
e undersize rc1 with exact numbers).

Harness `scripts/test-fuzzfix11.py`: live spots (below-min rc1
exact-numbers message incl. the fixed `--windows-bytes` label, execute
GPT no-pe + userdata ≥1640380 + slice sha, plan token/total), audit
tokens from this file. `--seed` flips the sha token in a tmp copy →
FAIL rc1. Post-cleanup rerun PASS. Scratch `tmp/phase-fuzzfix11/`
removed and verified absent at lane end (other lanes' baseline scratch
`tmp/phase-prod-rehearse2`, `tmp/phase-prodimg-payload` also removed).

Logs: `logs/phase-fuzzfix11-startsha.log`, `-run1.log`…`-run4.log`,
`-rerun.log`, `-probes.log`, `-exec1probe1..3.log`,
`-baseline-rehearse.log`, `-baseline-payload.log`,
`-baseline-prodimg1.log`, `-harness.log`, `-seed.log`,
`-harness-postclean.log`, `-cleanup.log`.
