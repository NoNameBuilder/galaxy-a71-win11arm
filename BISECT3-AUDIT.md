# BISECT3-AUDIT — BISECT-PROTOCOL.md re-validated post GUIDE45+SHAFIX52 (static only)

Lane BISECT3. LIGHT only: NO EMULATION/QEMU ever, NO builds, NO device
ops, NO doc edits. Python reads / existing-harness runs only
(`nice -n 10`, ≤60s each). Scratch ONLY `tmp/phase-bisect3/`
(seed copy, self-cleaned, verified absent at end). Git read-only.
Logs `logs/phase-bisect3-*.log`. Harness `scripts/test-bisect3.py`.
Deliverables only: this audit (`BISECT3-AUDIT.md`),
`scripts/test-bisect3.py`, `logs/phase-bisect3-*.log`.

Sources read live: `GUIDE45-AUDIT.md` (BISECT AP fold, 6 lines :62,
:67-69, :74-75), `SHAFIX52-AUDIT.md` (bisectproto FIXED 53/0),
`BISECT-PROTOCOL.md` live (543 lines, sha256
`6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585`),
`DEVSESS3-AUDIT.md` (context note + STALE flag row :91),
`PITGATE2-AUDIT.md` (STOP rc2), `STOCKZIP1-AUDIT.md` (`AP-PRESENT: YES`).

## Verdict in one line

`SPEC-CURRENT`: 0 stale tokens in `BISECT-PROTOCOL.md` at HEAD
`3e1bd6fa3311565dfdea996cb86f5771c17e11ce` (GUIDE45 commit; `git diff
HEAD -- BISECT-PROTOCOL.md` empty, 0 B). GUIDE45 fold live at :62-75,
BOOT gate untouched, Stage steps unchanged vs DEVSESS3/PITGATE2.
Execution stays STOP (PITGATE2 dump 389B rc2): spec-current ≠ flash GO.

## Existing harness runs (verbatim rc, NO edits; logs/phase-bisect3-old-*.log)

| Harness | rc | Verbatim result |
|---|---|---|
| `scripts/test-bisectproto.py` | 0 | `RESULT passes=53 fails=0` (`logs/phase-bisect3-old-bisectproto.log`) — matches SHAFIX52 post-fix 53/0 |
| `scripts/test-guide45.py` | 0 | `RESULT passes=19 fails=0 scratch_absent=True` / `OVERALL PASS` (`logs/phase-bisect3-old-guide45.log`) |
| `scripts/test-pitgate2.py` | 0 | `RESULT PASS: 0 failure(s), 43 checks`; live parser `rc=2 stdout='BOOT-SIZE-NOT-FOUND\n'` (`logs/phase-bisect3-old-pitgate2.log`) |

## Token table (check → live source → verdict)

| # | Check | Live source quote | Verdict |
|---|---|---|---|
| 1 | AP present token (`AP-PRESENT: YES`) | `BISECT-PROTOCOL.md:62` "- **BOOT overwrite risk — stock AP present (`AP-PRESENT: YES`).**" (= GUIDE45 "After" :62; SHAFIX52 quote) | MATCH |
| 2 | Meta AP name | `BISECT-PROTOCOL.md:67` "`AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`" (= GUIDE45 :67) | MATCH |
| 3 | Present-locally size 5853721210 | `BISECT-PROTOCOL.md:68-69` "is **present / locally now (5853721210 B)**" (= GUIDE45 :68-69). On disk: `STOCKZIP1-AUDIT.md` "`AP-PRESENT: YES`" §1 :52 AP zip `5853721210` B, §4 :197; live stat this lane `size=5853721210` (`logs/phase-bisect3-live.log`) | MATCH |
| 4 | Restored-from-AP wording | `BISECT-PROTOCOL.md:74-75` "until stock / BOOT is restored from the AP file" (= GUIDE45 :74-75) | MATCH |
| 5 | Stale AP-absent tokens absent | `stock AP is absent` 0, non-meta `…_MULTI_CERT.tar.md5.zip` 0, `present locally yet` 0, `Until it arrives` 0 in `BISECT-PROTOCOL.md` (grep this lane, `logs/phase-bisect3-stale.log`; test-guide45 stale-absent PASS x4) | MATCH (fold landed) |
| 6 | BOOT gate line untouched | `BISECT-PROTOCOL.md:63` verbatim: Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash. (= GUIDE45-preserved gate; SHAFIX52 "BOOT gate `:63` untouched"). Same line again at `:541`. File 543 lines, sha256 `6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585` = SHAFIX52 recorded sha; `git diff HEAD` empty | MATCH |
| 7 | SHAFIX52 fix current | `test-bisectproto.py` DOC_TOKENS now assert meta name + `stock AP present (\`AP-PRESENT: YES\`)` + `present locally now (5853721210 B)`; live run `RESULT passes=53 fails=0` rc0 (above) | MATCH |
| 8 | Stage steps vs DEVSESS3 | Stage 0 `:142`, Stage 1 `:163` "FD2 bisect image (always first)" 1517568 B, `heimdall print-pit > tmp/phase-flash-pit.txt` `:193`, Require print-pit rc 0 `:197`, `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` `:200`, `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` `:221`, Require rc 0 / `BOOT upload successful` `:224`, no reboot command `:228`, Stage 1.5 `:261`, Stage 2 `:313` "ONLY if Stage 1 outcome is (B)", Stage 3 `:364` — same lines/content DEVSESS3 rows 9-11,19,24-27 cite (GUIDE45 was 6-line in-place, 543 lines kept, so numbering preserved) | MATCH |
| 9 | Stage steps vs PITGATE2 | Gate `:63` (row 6); candidate sizes table `:17-27` (1488896/1517568/1533952/1542144/1564672 B) = PITGATE2 §4 out/ stats; live dump still 389B (`mtime_ns=1797012606081462440` = PITGATE2 value), parser rc2 `BOOT-SIZE-NOT-FOUND` exit 2, no `parsed_int` (`logs/phase-bisect3-old-pitgate2.log`); web `16384 × 4096 = 67108864` B clears arithmetically, measured-dump-governs → STOP all. BISECT same-session print-pit/pit-parse ≤ compare `:190-216`, `:219` intact | MATCH (STOP unchanged) |

Gate line verbatim (row 6, outside table for exactness):

```text
Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash.
```

## STALE flag (verbatim) + current status

DEVSESS3-AUDIT.md:91 STALE-search row, verbatim:

> `is **not` + `present locally yet**` (`BISECT-PROTOCOL.md:68-69`,
> split across lines: "is **not / present locally yet**. Until it
> arrives…") | STILL LIVE in `BISECT-PROTOCOL.md` Safety — contradicts
> `PHONE-READY.md:48-50` `AP-PRESENT: YES`. Flagged verbatim as a
> live-source-vs-live-source context stale, NOT a DEVSESS1 token

Current status: RESOLVED, no longer live in `BISECT-PROTOCOL.md`.
GUIDE45 (the successor doc lane DEVSESS3 named) replaced exactly that
wording (:62, :67-69, :74-75); this lane grep finds
`present locally yet` 0 and `Until it arrives` 0 in BISECT live
(`logs/phase-bisect3-stale.log`), and rows 1-5 above MATCH.

Context only — NOT BISECT stale (do not flip verdict):

- Non-meta AP name still live in `TEST-GUIDE.md:540`
  (`…_MULTI_CERT.tar.md5.zip`, grep this lane) and AP-absent prose at
  `TEST-GUIDE.md:356`. Outside `BISECT-PROTOCOL.md` scope; SHAFIX52
  deliberately keeps `TEST-GUIDE AP filename` asserting the non-meta
  name vs `TEST-GUIDE.md` (SOURCE_TOKENS, PASS rc0 above). Same
  context class DEVSESS3 row for `TEST-GUIDE.md:540` recorded.
- `BISECT-PROTOCOL.md:506` cross-ref verbatim: "until stock BOOT is
  restored from the exact AP file named in Safety (`TEST-GUIDE.md`
  GUIDE2 §3 download spec)" — the Safety-named file (meta, row 2) is
  the exact file; the TEST-GUIDE section pointer is unchanged
  GUIDE45-scope-excluded wording, no AP-absent token. Context only.
- DEVSESS3 other STALE rows: `It is not present locally yet`
  (PHONE-READY, ABSENT there), `SUPPLY-SOURCE-FOUND` absent (NO —
  present), gate loosening (NO — gate rows 6,9 intact).

Stale count in `BISECT-PROTOCOL.md`: 0. Verdict `SPEC-CURRENT`,
not `SPEC-STALE`.

## Harness / seed / cleanup

- `scripts/test-bisect3.py` (stdlib only, `nice -n 10`, ≤60s):
  asserts tokens in this audit — `AP-PRESENT: YES`, `67108864`,
  `SPEC-CURRENT`, `5853721210`, meta AP name, BISECT sha256
  `6048c64b…6585`, `543 lines`, BOOT gate line verbatim,
  `present locally yet` + `STILL LIVE in \`BISECT-PROTOCOL.md\` Safety`
  (verbatim flag), `RESULT passes=53 fails=0`, `tmp/phase-bisect3/`,
  `test-bisect3`, `BOOT-SIZE-NOT-FOUND` — plus live BISECT tokens
  (rows 1-9), stale-absent x4, lines ==543. Scratch only
  `tmp/phase-bisect3/`, self-cleaned every exit.
- Seed `--seed`: copies this audit into `tmp/phase-bisect3/`, flips
  token `AP-PRESENT: YES` → `AP-PRESENT: NO` in the copy, validates
  copy → FAIL rc1 expected; production audit untouched.
- Logs: `logs/phase-bisect3-live.log`,
  `logs/phase-bisect3-stale.log`,
  `logs/phase-bisect3-old-bisectproto.log` (rc0),
  `logs/phase-bisect3-old-guide45.log` (rc0),
  `logs/phase-bisect3-old-pitgate2.log` (rc0),
  `logs/phase-bisect3-harness.log` (PASS rc0),
  `logs/phase-bisect3-seed.log` (FAIL rc1 expected), post-cleanup
  reruns and `logs/phase-bisect3-cleanup.log` (scratch absent).

Deliverables only: this audit (`BISECT3-AUDIT.md`),
`scripts/test-bisect3.py`, `logs/phase-bisect3-*.log`. No doc edited,
no harness edited, no device ops in this lane.
