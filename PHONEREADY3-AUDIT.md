# PHONEREADY3-AUDIT — PHONE-READY.md re-validated after GUIDE44 S1/S2 fold (static only)

Lane PHONEREADY3. Static only: NO doc edits (PHONE-READY.md untouched),
NO device ops, NO builds, NO emulation/QEMU ever. Python reads only
(`nice -n 10`, ≤60s per run); git read-only. Scratch ONLY
`tmp/phase-phoneready3/` (seed copy, self-cleaned, verified absent).
Logs `logs/phase-phoneready3-*.log`.
Harness `scripts/test-phoneready3.py`.
Deliverables only: this audit, `scripts/test-phoneready3.py`,
`logs/phase-phoneready3-*.log`.

Sources read live: `GUIDE44-AUDIT.md` (PHONE-READY `:48-52` S1 supply +
S2 AP-present fold, 52/52),
`SHAFIX51-AUDIT.md` (phoneready2 LIVE-GUARD FIXED post-fix PASS,
`passes=100 fails=0`, live sha below quoted there),
`PHONE-READY.md` live, `WEBSTOCK2-AUDIT.md` (supply token
`WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`),
`STOCKZIP1-AUDIT.md` (`AP-PRESENT: YES` token),
`PITGATE2-AUDIT.md` (STOP rc2), `DEVSESS2-AUDIT.md`
(`SPEC-CURRENT`).

## Verdict in one line

RUNBOOK-CURRENT — no STALE token found. S1 supply-source-found and
S2 AP-present tokens are live in PHONE-READY `:48-52` exactly as
GUIDE44 folded them, cap kept (lines <=52 (got 52)), and the
user-step / BOOT-gate lines `:1-47` still match DEVSESS2
`SPEC-CURRENT` and PITGATE2 STOP-rc2 wording. STALE list: empty.

## Live facts (measured this lane)

```text
HEAD (git rev-parse, read-only): 7c05f151f2e9d278df7400ed230eb3ccae8faa78
PHONE-READY.md: 52 lines, 4724 B, sha256 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe
```
Live sha/bytes/lines are byte-identical to GUIDE44-AUDIT "after"
(`651c755c…fa90ebe`, 52 lines, 4724 B, step 7 `:48-52`) and to
SHAFIX51-AUDIT's measured live value (unchanged by that lane).

## Checks

| # | Check | Live evidence | Verdict |
|---|---|---|---|
| S1 | Supply-source token live in PHONE-READY? | `:51` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)` + exact `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` (WEBSTOCK2 §1 S2 `.tar.md5` forms; verdict `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`); `:52` still-absent `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `slot readiness 2/4` (STOCKZIP1 §4) + `user download same-package needed` | CURRENT — supply found ≠ on disk; no gate loosening |
| S2 | AP-present token live in PHONE-READY? | `:48` `Exact file on disk now (\`AP-PRESENT: YES\`)`; `:49` meta name `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`; `:50` `It is present locally now (5853721210 B)` (STOCKZIP1 §1/§4 AP zip size + `AP-PRESENT: YES`) | CURRENT |
| CAP | Line cap ≤52? | 52 lines (got 52): lines <=52 (got 52), `==52` unchanged (GUIDE44 replaced `:48-52` 5-for-5 in place) | CURRENT |
| USER | User steps vs DEVSESS2 unchanged? | `:5` SM-A715F only / battery ≥50%; `:9-13` FD10 photo-first, do-not-reflash; `:17-23` VolDn+Power off, blue SM-A715F Download screen, `adb reboot download` alt; `:24-27` USB data + tell agent "ready", `adb --version`/`heimdall version`, sha `c4ff708b…cd5c82` (1517568 B) else STOP; `:36-40` FULL-screen photo, PHOTO-INTAKE form, `(A)/(B)/(C)`; `:46-47` hung VolDn+Power ~10 s — all MATCH DEVSESS2 token rows 1-8, 28-33 (verdict `SPEC-CURRENT`) | CURRENT |
| GATE | BOOT gate vs PITGATE2 (STOP rc2) unchanged? | `:29-35` same-session `heimdall print-pit > tmp/phase-flash-pit.txt`, require rc 0 + `--- Entry #`, `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`, `BOOT raw_token=... parsed_int=...`, stated conversion, `Gate: img size must be ≤ BOOT size else STOP — do not flash.`, `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`; `:41-45` STOP rules; `:39` `BOOT upload successful` + no reboot command / phone reboots itself. PITGATE2 live state (`size=389`, parser `rc=2` `BOOT-SIZE-NOT-FOUND`) still yields STOP-all; PHONE `:32` eyeball line is record-for-report only, read with `:30` rc0-requirement and `:33-34` stated-conversion ≤ gate (DEVSESS2 row 34 composite MATCH) — never a flash GO | CURRENT |

## STALE search (verbatim, absent = not stale)

| Stale candidate (verbatim) | In PHONE-READY live? |
|---|---|
| `It is not present locally yet` | NO — absent (replaced by `It is present locally now (5853721210 B)`) |
| `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` (non-meta AP name) | NO — absent (only `_meta_OS13` form present) |
| `SUPPLY-SOURCE-FOUND` absent / supply tokens missing (pre-GUIDE44 S1) | NO — count 1, full form at `:51` |
| Lines > 52 | NO — 52 (got 52) |
| Gate loosening (BOOT `≤` gate / STOP lines removed) | NO — `:34,:42` ≤ STOP lines intact |

No STALE verbatim token to list. Verdict is RUNBOOK-CURRENT,
not RUNBOOK-STALE.

## Harness / seed / cleanup

- `scripts/test-phoneready3.py` (stdlib only, `nice -n 10` ≤60s):
  asserts PHONE-READY tokens `SUPPLY-SOURCE-FOUND` (full form,
  count ≥1) + exact CP/CSC/HOME_CSC `.tar.md5` tokens +
  `CP-PRESENT: NO` / `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO`
  / `slot readiness 2/4`, `AP-PRESENT: YES` + meta AP name +
  `5853721210`, stale non-meta AP name + `It is not present
  locally yet` absent, user-step/gate tokens (DEVSESS2/PITGATE2
  forms above), cap `lines <=52 (got 52)` + `==52`, live
  sha256 `651c755c…`, source-audit tokens (WEBSTOCK2 supply
  verdict, STOCKZIP1 present/absent tokens, PITGATE2 `size=389`
  / `rc=2` / `BOOT-SIZE-NOT-FOUND`, DEVSESS2 `SPEC-CURRENT`,
  GUIDE44/SHAFIX51 tokens), plus this audit's tokens.
  Env `PHONEREADY3_PHONE=<path>` overrides phone path.
- Seed `--seed`: copies PHONE-READY.md to
  `tmp/phase-phoneready3/`, flips `SUPPLY-SOURCE-FOUND` ->
  `SUPPLY-SOURCE-LOST` in the copy, validates copy -> FAIL rc1
  expected; production untouched (sha re-checked in harness);
  scratch self-cleaned every exit.
- Logs: `logs/phase-phoneready3-harness.log` (PASS rc0),
  `logs/phase-phoneready3-seed.log` (FAIL rc1 expected),
  post-cleanup reruns `logs/phase-phoneready3-postclean.log` /
  `logs/phase-phoneready3-seed-postclean.log`, and
  `logs/phase-phoneready3-cleanup.log` (scratch absent verified).

Deliverables only: `PHONEREADY3-AUDIT.md` (this file),
`scripts/test-phoneready3.py`, `logs/phase-phoneready3-*.log`.
No other doc edited; PHONE-READY.md untouched.
