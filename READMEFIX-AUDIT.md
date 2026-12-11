# READMEFIX audit — test-readme6.py obsolete r08rev-negative assert fix

Lane READMEFIX. Python harness only (`nice -n 10`, ≤60s). No emulation/QEMU, no builds. Only edited project file: `scripts/test-readme6.py`. Scratch only `tmp/phase-readmefix/` (deleted, verified absent). Git read-only only (`git diff`).

## Repro — FAIL rc1 (`logs/phase-readmefix-repro.log`)

`nice -n 10 python3 scripts/test-readme6.py` → `RC=1`, sole failure:

```
[FAIL] no r08rev asset claim -- found r08rev asset claim
RESULT FAIL
```

Failing assert verbatim (`scripts/test-readme6.py:83-84`, pre-edit):

```python
    check("no r08rev asset claim", "Mu-a71-boot-r08rev.img" not in norm,
          "found r08rev asset claim")
```

Matches `README7-AUDIT.md:90`: post-edit `FAIL rc1 — sole failure: obsolete negative token 'no r08rev asset claim'` (r08rev now present per `R08FD2-AUDIT.md`); new `test-readme7.py` PASS there.

## Ground truth — README.md r08rev row (`logs/phase-readmefix-groundtruth.log`)

`README.md:160-169`:

```
  - `Mu-a71-boot-r08rev.img` (1564672 B, sha256
    `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb`,
    embedded FD sha256
    `676167cc503ae2de423cfbf50302fa9979af5c93dbee4821c0c2d0b3e680a1a3`;
    ⚠ oversize >1533952 B boot10 class, fit not claimed,
    `TEST-GUIDE.md` Boot image assets): B1-split R08-only asset,
    present host-side (`R08FD2-AUDIT.md`), flash gated on photo
    (BISECT-PROTOCOL Stage 3 B1) — **NOT a fix**. `TEST-GUIDE.md`
    r08rev row in flight at snapshot (GUIDE13 audit absent — not
    claimed landed).
```

Tokens: name `Mu-a71-boot-r08rev.img`, size `1564672 B`, sha-prefix `7518706f` (full `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb`). Corroborated `R08FD2-AUDIT.md:75`: `out/Mu-a71-boot-r08rev.img | 1564672 B | 7518706f…1868bb`.

## Edit — minimal, only that assert (`logs/phase-readmefix-diff.log`)

Absent-negative → present-token (name + size + sha-prefix) matching README current row. No other changes:

```diff
-    check("no r08rev asset claim", "Mu-a71-boot-r08rev.img" not in norm,
-          "found r08rev asset claim")
+    check("r08rev asset present", "Mu-a71-boot-r08rev.img" in norm and "1564672 B" in norm and "7518706f" in norm,
+          "missing r08rev asset claim")
```

## Harness results

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-readme6.py` (pre-edit repro) | FAIL rc1, sole `no r08rev asset claim` | `logs/phase-readmefix-repro.log` |
| `nice -n 10 python3 scripts/test-readme6.py` (post-edit) | PASS rc0, `[PASS] r08rev asset present` | `logs/phase-readmefix-harness.log` |
| `--seed` | FAIL rc1 (expected) | `logs/phase-readmefix-seed.log` |
| post-cleanup `nice -n 10 python3 scripts/test-readme6.py` | PASS rc0 | `logs/phase-readmefix-harness-postclean.log` |

Seed method: harness seed mode present (`--seed` strips `SHAFIX3-13 fixed 22 harnesses` in a tmp README copy, self-cleans its seed subdir) → FAIL rc1 on new-count assert, `RESULT FAIL (seed, expected)`. Used harness seed mode (no tmp-copy flip needed).

## Cleanup

- `tmp/phase-readmefix/` deleted; harness-seed leftover empty parent `tmp/phase-readme6/` (seed subdir self-cleaned) also removed. Verified absent (`logs/phase-readmefix-cleanup.log`); post-cleanup PASS rc0 above re-run after deletion.
- Logs: `logs/phase-readmefix-{repro,groundtruth,harness,seed,diff,cleanup,harness-postclean}.log`.
- Deliverables: `scripts/test-readme6.py` (edited, this one assert only), this audit, `logs/phase-readmefix-*.log`.
