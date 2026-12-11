# BISECTFIX audit — test-bisectproto ASSERTSCAN token drift (lane BISECTFIX)

Host-only harness edit + grep sweep. No device ops, no git ops.
Only project file edited: `scripts/test-bisectproto.py`.
Scratch only `tmp/phase-bisectfix/` (deleted at end, verified absent).
`BISECT-PROTOCOL.md` unchanged (sha before == after, see §5).

## 1. Repro (pre-fix)

`python3 scripts/test-bisectproto.py` → **51 PASS / 1 FAIL, rc1**
(`logs/phase-bisectfix-repro-pre.log`), identical to GUIDE5 pre/post
(`logs/phase-guide5-existing-pre.log`):

```
FAIL source: ASSERTSCAN Gcd2791 text (acpi/ASSERTSCAN-AUDIT.md)
RESULT passes=51 fails=1
```

Expected (harness `SOURCE_TOKENS`, pre-fix):
`ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded`
Actual in `acpi/ASSERTSCAN-AUDIT.md`:
`ASSERT [DxeCore] Gcd.c(2518): Length >= MinimalMemorySizeNeeded`

## 2. Ground truth

`acpi/ASSERTSCAN-AUDIT.md` grep (`logs/phase-bisectfix-ground-truth.log`):
`:2518` screen text at lines 26, 188, 265; `:2791` only as prior
source numbering at line 39. Verbatim:

> Line numbers below are **binary immediates** (AArch64 disassembly of
> the FD10 inner PEs, §3 method note) — this corrects the prior
> `Gcd.c(2791)` (FD10-tree source numbering; binary passes **2518**).

`acpi/GAP529-AUDIT.md` §5 (lines 102–104), verbatim 2 lines:

> Screen line numbers are **binary immediates** (ASSERTSCAN §1):
> `Gcd2518` not 2791 (2791 = FD10-tree source numbering; shipped code
> prints 2518, both FDs verified).

## 3. Fix

`scripts/test-bisectproto.py` `SOURCE_TOKENS` only: expected token
`Gcd.c(2791)` → `Gcd.c(2518)`, label `ASSERTSCAN Gcd2791 text` →
`ASSERTSCAN Gcd2518 text`, plus 4-line comment citing binary-vs-source
numbering (ASSERTSCAN §1/§3; GAP529 §5).

`DOC_TOKENS` deliberately keeps `Gcd.c(2791)`: it checks
`BISECT-PROTOCOL.md`, which is unchanged in this lane and still carries
the source-numbered candidate text verbatim (lines 90, 186) — that doc
token PASSes and changing it would break the harness against the
unchanged doc. Syncing `BISECT-PROTOCOL.md` screen text to `:2518` is
a separate doc lane, out of scope here.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-bisectproto.py` | PASS rc0, 52/52 | `logs/phase-bisectfix-harness.log` |
| `python3 scripts/test-bisectproto.py --seed` | FAIL rc1 as required: `FAIL seed:doc token: outcome class B` (outcome `(B)`→`(Z)` stripped in harness's own `tmp/phase-bisectproto/` copy, self-deleted), `PASS seed: production doc untouched`, RESULT seed passes=52 fails=1 | `logs/phase-bisectfix-seed.log` |
| post-cleanup rerun | PASS rc0, 52/52 | `logs/phase-bisectfix-harness-postclean.log` |

## 4. Sweep — other `2791` expected tokens in `scripts/test-*.py`

`grep -rn 2791 scripts/test-*.py` (post-fix, `logs/phase-bisectfix-sweep.log`):
4 files. Report only — fixed ONLY `test-bisectproto.py` this lane.

| Harness | Line | Token kind | Run result | Stale? |
|---|---|---|---|---|
| `scripts/test-guide2.py` | 22 | expected `ASSERT [DxeCore] Gcd.c(2791): …` vs `TEST-GUIDE.md` | PASS rc0, 32/32 (`logs/phase-bisectfix-sweep-test-guide2.log`) | Semantically stale vs ASSERTSCAN binary `:2518`, but PASSes because `TEST-GUIDE.md:344,414` still carries `2791` screen text. Follow-up: doc+harness sync together. |
| `scripts/test-readme2.py` | 48 (+9 docstring) | expected `Gcd.c:2791` vs `README.md` | PASS rc0 (`logs/phase-bisectfix-sweep-test-readme2.log`) | Semantically stale, PASSes because `README.md:29` still carries `2791`. Follow-up: doc+harness sync together. |
| `scripts/test-assertscan.py` | 78 | label only: `"Gcd.c:2791 (FD10 tree)"` for binary literal `Length >= MinimalMemorySizeNeeded` | FAIL rc1, 1 failed: `FD11 sha256 == recorded` (`logs/phase-bisectfix-sweep-test-assertscan.log`) | Not a stale expected token — label accurately names FD10-tree source numbering and the binary-literal token PASSes. The FD11 sha mismatch is unrelated to `2791` drift; listed for follow-up. |
| `scripts/test-bisectproto.py` | 49–50 (doc), 81–87 (fixed source) | doc token `2791` vs unchanged `BISECT-PROTOCOL.md` PASS; source token now `2518` vs ASSERTSCAN PASS | PASS rc0 | Fixed (source side). Doc side awaits a `BISECT-PROTOCOL.md` sync lane. |

## 5. BISECT-PROTOCOL.md unchanged

sha256 before == after ==
`c9fa9a5c102a858788ef85c29e412ab97cc444c3cd2589540200bf7e9b07ae75`
(`logs/phase-bisectfix-sha.log`).

## 6. Cleanup / deliverables

`tmp/phase-bisectfix/` removed, verified absent; harness's seed
scratch `tmp/phase-bisectproto/` self-deleted by seed mode, verified
absent. Post-cleanup harness rerun PASS rc0 (above). Deliverables:
edited `scripts/test-bisectproto.py`, this audit,
`logs/phase-bisectfix-*.log`. No device ops, no git ops.
