# SHAFIX52-AUDIT — fix scripts/test-bisectproto.py stale AP asserts post GUIDE45 BISECT fold

Lane SHAFIX52. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles. Scratch only
`tmp/phase-shafix52/` (removed, verified absent below).
Edited ONLY: `scripts/test-bisectproto.py`.
Logs: `logs/phase-shafix52-*.log`.

HEAD: `b8e4ece84c0993c56f4427569741788a10cbe5e0` at repro, post-fix,
seed, post-cleanup and cleanup (`logs/phase-shafix52-prehash.log` /
`logs/phase-shafix52-cleanup.log`). GUIDE45 fold measured live in
`BISECT-PROTOCOL.md:62-75` (543 lines, sha256
`6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585`,
unchanged by this lane; `M` in git status is the GUIDE45 edit itself):

```text
- **BOOT overwrite risk — stock AP present (`AP-PRESENT: YES`).** Every flash below is
  Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash.
  `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`
  (`TEST-GUIDE.md` GUIDE2 §3, `RECOVERYALT-AUDIT.md`), is **present
  locally now (5853721210 B)**. Until stock BOOT is restored from it, the phone may not boot
  you accept the phone staying unbootable-to-Android until stock
  BOOT is restored from the AP file.
```

(GUIDE45-AUDIT.md §Fix "After": `:62` AP-present, `:67` meta name,
`:68-69` present-locally-now `5853721210 B`, `:74-75` restored-from-AP;
BOOT gate `:63` untouched. AP on disk `5853721210` B per
`STOCKZIP1-AUDIT.md` via GUIDE45.)

## Repro (pre-fix, verbatim; `logs/phase-shafix52-repro.log`)

| harness | rc | fails (verbatim) |
|---|---|---|
| `scripts/test-bisectproto.py` | 1 | `FAIL doc token: stock AP filename`; `FAIL doc token: stock AP absent warning`; `RESULT passes=50 fails=2`, `RC=1` |
| `scripts/test-pit.py` (record only, NOT touched) | 1 | `FAIL a71-winpe.img size == 67108864 (64 MiB) :: 1677721600`, `RESULT FAIL: 1 failure(s), 19 checks`, `RC=1` (`logs/phase-shafix52-pit.log`) |

Matches GUIDE45-AUDIT.md related-harnesses table verbatim
(bisectproto post-GUIDE45 rc1, 50 passes, exactly its 2 stale asserts;
`test-pit.py` rc1 pre-existing both sides, unrelated). Pre-fix sha256
`b22ba5923d1858c96184fa74bd9750f85cfae40bc6593a2d93b3f918596dcf74`
(`logs/phase-shafix52-prehash.log`).

## Classification: LIVE-GUARD → FIXED; OBSOLETE-BY-DESIGN considered, rejected

Decision rule (TRIAGE2, via SHAFIX49/50/51-AUDIT.md §Classification):
"LIVE-GUARD (asserts current living-doc state, no census-date/catalog/
TOTAL pin): fix stale tokens minimal to measured live values → FIXED.
SNAPSHOT-CENSUS: NO edit → OBSOLETE-BY-DESIGN".

- `scripts/test-bisectproto.py` — LIVE-GUARD for the 2 AP fails.
  Docstring pre-fix: "Asserts BISECT-PROTOCOL.md tokens … against the
  source audits/reports and live out/ artifacts (sha256 + size)" — an
  explicit live section naming the living doc + live artifacts, with
  no census-date/catalog/TOTAL pin for the AP tokens. Only
  `DOC_TOKENS` pins the living `BISECT-PROTOCOL.md` AP wording
  (`AP_NAME` non-meta + `stock AP is absent`; the FD2/heimdall-detect/
  not-a-fix gate tokens and live artifact sha/size checks PASS
  unchanged). Hence updating the live pins does not rewrite any
  snapshot audit assertion. Same pattern as SHAFIX49/50/51.

## Fix (minimal, measured-live GUIDE45 `:62,67-69` only)

`scripts/test-bisectproto.py` (184 → 190 lines, 8 insertions / 2 deletions,
`logs/phase-shafix52-diff.log`):

- Added `AP_META` = meta AP name (`…_MULTI_CERT_meta_OS13.tar.md5.zip`,
  GUIDE45 `:67` live) with comment that `AP_NAME` is kept only for
  `SOURCE_TOKENS` vs `TEST-GUIDE.md` GUIDE2 (`:540`, still non-meta live).
- `DOC_TOKENS`: `(AP_NAME, "stock AP filename")` →
  `(AP_META, "stock AP filename (GUIDE45 meta)")`.
- `DOC_TOKENS`: `("stock AP is absent", "stock AP absent warning")` →
  `("stock AP present (\`AP-PRESENT: YES\`)", "stock AP present warning
  (GUIDE45)")` (GUIDE45 `:62` live) plus
  `("present locally now (5853721210 B)", "stock AP present locally size
  (GUIDE45)")` (GUIDE45 `:68-69` live; +1 check).

Preserved unchanged: all gate asserts (`only if FD2 passes`,
`heimdall detect`, `not a fix`, outcome (A)/(B)/(C)/(D), MemoryBaseAddress/
MemoryProfileInit/`:529`/`Gcd2791` candidates, Stage 0-3), all
`SOURCE_TOKENS` incl. `TEST-GUIDE AP filename` still asserting non-meta
`AP_NAME` vs `TEST-GUIDE.md:540`, live artifact sha/size checks
(bisect/boot11/boot10), and harness built-in `--seed` (`(B)`→`(Z)`)
path. `BISECT-PROTOCOL.md` BOOT gate `:63` untouched (doc not edited
by this lane).

## Verification

| run | result | log |
|---|---|---|
| bisectproto repro (pre-fix) | `FAIL doc token: stock AP filename`; `FAIL doc token: stock AP absent warning`; `RESULT passes=50 fails=2`, rc1 | `logs/phase-shafix52-repro.log` |
| pit (pre-existing record only) | `FAIL a71-winpe.img size == 67108864 (64 MiB) :: 1677721600`, rc1, not touched | `logs/phase-shafix52-pit.log` |
| bisectproto post-fix | `RESULT passes=53 fails=0`, rc0 | `logs/phase-shafix52-postfix.log` |
| AP-PRESENT seed (tmp copy of BISECT-PROTOCOL.md in `tmp/phase-shafix52/`, `AP-PRESENT: YES`→`AP-PRESENT: NO`, `--doc` redirected at copy) | `FAIL doc token: stock AP present warning (GUIDE45)`, `RESULT passes=52 fails=1`, rc1, production sha unchanged `6048c64b…` | `logs/phase-shafix52-seed.log` |
| post-cleanup bisectproto | `RESULT passes=53 fails=0`, rc0 | `logs/phase-shafix52-postclean.log` |

## Cleanup

Scratch `tmp/phase-shafix52/` removed, verified absent
(`logs/phase-shafix52-cleanup.log` `SCRATCH_ABSENT_OK` +
`tmp_phase_shafix52_absent=yes`, re-verified in post-cleanup log
`SCRATCH_ABSENT_OK`); `tmp/phase-bisectproto/` absent. Post-fix harness
sha256 `3525dc0cfea0046ebd2af01fce6f9e60383819f113979c45077a5cce6a3a0a7b`.
Deliverables only: edited `scripts/test-bisectproto.py`,
`SHAFIX52-AUDIT.md`, `logs/phase-shafix52-*.log`.
