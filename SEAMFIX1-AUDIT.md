# SEAMFIX1-AUDIT — prodimg↔deploy `pe` integration-seam fix

Verdict: **SEAM CLOSED (REHEARSAL-PASS, all steps).**
LIGHT only, no emulation/QEMU, no builds, no real ISO/device. Python
stdlib only, `nice -n 10`, ≤60 s/run, streaming. Scratch only
`tmp/phase-seamfix1/` for this lane's harness/manual runs, removed and
verified absent at end. (Existing self-cleaning harnesses
`test-prod-rehearse2` / `test-winpedeploy1` / `test-prodimg-payload`
use their own designated scratch dirs transiently and clean up —
noted where run.)

Deliverables: `SEAMFIX1-AUDIT.md` (this file),
`scripts/test-seamfix1.py`, `logs/phase-seamfix1-*.log`, fixed
`scripts/make-production-image.py`, updated
`scripts/test-prodimg-payload.py`, `scripts/test-prod-rehearse2.py`
expectations. Also necessarily updated (see §Design note):
`scripts/rehearse-production.py` (its STEP3/5/6 expectations encoded
the old pre-created-pe layout; without this the chain cannot PASS)
and `scripts/test-prodimg1.py` test-b (order/pe-bytes assert).

## Seam restated

PRODREHEARSE2: steps 1-3, 5-6 PASS, step4 deploy rc1
`FAIL pe partition already exists; refusing (idempotency guard)`.
Prodimg pre-created `pe` zeroed; deploy is `pe` owner per TEST-GUIDE
(it creates `pe` by shrinking `userdata` by 1638332 sectors =
838825984 B). The two owners collided: push worked on prodimg's `pe`
slice (windows slice sha `23259340…`), but deploy could never run.

## prodimg sha start/end (concurrent FUZZFIX8 rule)

- Start (snapshotted, re-read immediately before editing):
  `edd8c0ea1639acb01c67588a120d763cbd40ff40b3e9194e9b9222bcdaf475c5`
  — matches PRODPAYLOAD1 end sha; FUZZFIX8 `_Parser` preserved.
  No concurrent flip occurred (start sha == expected; edit integrated
  on that exact content).
- End (fixed): `5770ae88eff50208cab7171dad598be73d1c3cb9976319d11bb63e0c6994f391`
  — supersedes `edd8c0ea…`; push lanes must update their pins.
- deploy-winpe-pe.py / push-winpe-contents.py: unchanged (deploy
  `20ffb34f866193a5c65a29bc0cd4bc8be4da23983902ecb1fbbe714169f244e9`,
  push per PRODREHEARSE2 read-only use).

## Design (chosen fix)

`scripts/make-production-image.py` stops pre-creating the `pe` GPT
entry. Everything else identical: payload copy (raw ISO bytes copy
only, streaming, slice-verify), refusals, ESP marker, window rule
`window = min(ISO size, Windows capacity)` (oversize refused rc1,
never truncated; success window = whole ISO, token `5242880` in
synthetic tests, `slice-verify=OK`).

New layout on `--execute`: ESP + Windows + userdata. Dry-run plan
text states: `pe` created later by `scripts/deploy-winpe-pe.py`
shrinking userdata (plan line `INFO pe: no pe GPT entry created by
this tool; pe … is created later by scripts/deploy-winpe-pe.py …`),
then contents via `scripts/push-winpe-contents.py`. LIMIT/DONE lines
updated to match; no `pe` slice is written or zeroed as a partition
(the future pe region is part of zeroed userdata). `PE_SECTORS`
constant retained for the reservation math.

Design note: `scripts/rehearse-production.py` STEP3 expected the old
4-entry plan, STEP5 used the old pe offset, STEP6 expected the old
final table — all three necessarily updated to the new layout (and
its workdir rule now also accepts `tmp/phase-seamfix1/`). Without
this, VERIFY step 4 (full chain REHEARSAL-PASS) is impossible.
`scripts/test-prodimg1.py` test-b similarly asserted the old plan
order/`pe` bytes; updated to the new order (see regressions).

## Layout math old-vs-new (512 B sectors)

| | Old (edd8c0ea…) | New (5770ae88…) |
|---|---|---|
| ESP | [34,1048609] 1048576s | same |
| Windows | [1048610,1058849] 10240s (5 MiB synth ISO) | same |
| pe (prodimg) | [1058850,2697181] 1638332s = 838825984 B | **no entry** |
| userdata (prodimg) | [2697182,2699229] 2048s (min) | [1058850,2699229] 1640380s = PE 1638332 + remainder min 2048 |
| min total | 34+1048576+10240+1638332+2048+34 = 2699264s = 1382023168 B | **identical total** (pe space reserved inside userdata) |

At other `--size-bytes`/ISO sizes the same identity holds:
`min_total = 34 + ESP + Windows + (PE_SECTORS + MIN_USERDATA) + 34`,
userdata = remainder including the future pe region, so deploy's
rule `userdata >= 1638332 + 2048` is met exactly at minimum size.

After deploy (chosen synthetic size 1382023168 B): userdata shrinks
by exactly 1638332 → [1058850,1060897] 2048s; pe = [1060898,2699229]
1638332s = 838825984 B, offset 543179776 B, GPT free slot idx 3.
This is the `[458786,2097117]`-class geometry from WINPEDEPLOY1
(same shrink math, different carrier size) — actual LBAs above.

## Regressions updated (each stated)

1. `scripts/test-prodimg-payload.py`: `pe`-zeroed assert →
   `no-pe-entry` (GPT names == ESP/Windows/userdata, no pe in plan)
   + `userdata-covers-future-pe-region` (sectors == 1638332+2048,
   starts at Windows_last+1, plan states pe created later by deploy)
   + `userdata-slice-zeroed-incl-future-pe` (whole userdata incl.
   future pe region zeroed). GPT re-parse `want` drops `pe`.
   Audit-token source moved PRODPAYLOAD1-AUDIT.md →
   SEAMFIX1-AUDIT.md (current sha authority; old audit pins the
   superseded sha by design). Minimum-total-bytes token unchanged
   (1382023168).
2. `scripts/test-prodimg1.py` (PRODIMG1 tests a-e): test-b —
   order `["ESP","Windows","userdata"]`, minimum userdata derived
   from `minimum_total_bytes` == 1640380 sectors (defaulttotal plan
   userdata bytes are the 32 GiB remainder), `838825984` +
   `deploy-winpe-pe.py`/`created later` in plan text. Test-c marker
   assert corrected to ESP start (stale since PRODPAYLOAD1: Windows
   slice start now holds raw ISO bytes, placeholder marker is ESP);
   a/d/e unaffected. Harness now ALL PASS.
3. `scripts/test-prod-rehearse2.py`: SEAM expectation → full PASS.
   EXPECTED_ENTRY final table now userdata idx2 [1058850,1060897]
   2048s then pe idx3 [1060898,2699229] 1638332s; verdict requires
   rc0 REHEARSAL-PASS + STEP4-PASS (pe created by deploy), asserts
   no INTEGRATION-SEAM; both fresh runs must be PASS. Seed token
   1058850→1058851 unchanged.
4. `scripts/rehearse-production.py` (necessary, see Design note):
   STEP3 expects no-pe plan, STEP4 requires deploy rc0 + final
   geometry, STEP5 pe offset = 1060898×512, STEP6 expects final
   table; seam branch removed; workdir also under
   `tmp/phase-seamfix1/`.

## Verify results (actual)

Synthetic ISO 5242880 B ≤64 MiB class, deterministic pattern (as
PRODREHEARSE2); windows slice sha == ISO sha on success.

| # | Check | Result |
|---|---|---|
| 1 | prodimg --execute rc0 → GPT NO pe; windows slice sha == ISO sha | PASS (`test-seamfix1` seg1; `slice-verify=OK`) |
| 2 | deploy --execute rc0 → pe [1060898,2699229] 1638332s/838825984 B; userdata shrunk exactly 1638332 to 2048s | PASS (seg2) |
| 3 | push --execute synthetic pe-image (65536 B) → slice sha match, sentinels clean, windows unchanged | PASS (seg3) |
| 4 | Full chain `scripts/rehearse-production.py` fresh → REHEARSAL-PASS | PASS (see quote below) |
| 5 | Baselines: updated PRODPAYLOAD harness PASS; REHEARSE1 (test-winpedeploy1, deploy unchanged) PASS; prodimg dry-run plan rc0; oversize / ISO==out / no-force refusals rc1 unchanged | PASS (logs below) |
| 6 | FUZZFIX8 surface: bad-arg → rc1 not rc2, no traceback | PASS (`bad-arg-rc1-not-rc2` in harness; `_Parser` untouched) |

Harness `scripts/test-seamfix1.py`: seg1-3 above plus dry-run /
oversize / ISO==out / no-force / bad-arg checks and audit-token
checks (tokens `5242880`, `slice-verify`, `push-winpe-contents.py`,
`raw ISO bytes copy only`, `zeroed`, prodimg sha). Seed (`--seed`):
flips prodimg sha first hex digit in a tmp copy of this audit →
token check fires, harness `OVERALL FAIL (seed expected-fail run)`
rc1 (`logs/phase-seamfix1-seed.log`). Post-cleanup rerun PASS
(`logs/phase-seamfix1-harness-postclean.log`); scratch
`tmp/phase-seamfix1` absent after every run (harness checks).

Actual counts: `test-seamfix1.py` 30 checks PASS (twice: harness +
post-cleanup); `test-prod-rehearse2.py` 38 checks PASS
(`VERDICT mode=PASS`, run1==run2); `test-prodimg1.py` ALL PASS;
`test-winpedeploy1.py` rc0 (in baseline log, with rehearse2-seed
rc1-by-design at step3, dry-run rc0, bad-arg rc1).

Logs: `logs/phase-seamfix1-harness.log`,
`logs/phase-seamfix1-seed.log`,
`logs/phase-seamfix1-harness-postclean.log`,
`logs/phase-seamfix1-rehearse.log`,
`logs/phase-seamfix1-prodimg-payload.log`,
`logs/phase-seamfix1-prodimg1.log`,
`logs/phase-seamfix1-rehearse2.log`,
`logs/phase-seamfix1-baseline.log`.

## rehearse-production PASS quote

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

## Limits

unchanged from PRODPAYLOAD1: raw ISO bytes copy only; ESP holds only
a placeholder marker (no FAT32, no EFI files), Windows slice is raw
ISO bytes (not an applied install), pe contents only via the
separate push step after deploy creates the partition, userdata
zeroed. Not bootable production Windows by this chain alone.
Synthetic contents only in all tests; no real ISO/device touched.
