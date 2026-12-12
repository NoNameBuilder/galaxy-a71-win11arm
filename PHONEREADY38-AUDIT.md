# PHONEREADY38-AUDIT — PHONE-READY.md re-validated (static only, no doc edits)

Lane PHONEREADY38. Static only: NO doc edits (PHONE-READY.md untouched),
NO device ops, NO builds, NO emulation/QEMU ever. Python reads only
(`nice -n 10`, ≤60s per run); git read-only. Scratch ONLY
`tmp/phase-phoneready38/` (seed copy, self-cleaned, verified absent).
Logs `logs/phase-phoneready38-*.log`. Harness `scripts/test-phoneready38.py`.
Deliverables only: this audit, `scripts/test-phoneready38.py`,
`logs/phase-phoneready38-*.log`.

Sources read live: `PHONE-READY.md` live (52 lines),
`PHONEREADY37-AUDIT.md` (`RUNBOOK-CURRENT`
@`45cb09838371c3630578f654411dc52fe5c5a62e`, short `45cb098`),
`STOCKREADY40-AUDIT.md` (`RUNBOOK-CURRENT`, `STALE: 0`
@`fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466`, short `fc7953c`),
`PHOTOREC36-AUDIT.md` (`PHOTO-CURRENT` @ probe HEAD
`9e99e450a89a692f4df4c74cdd0f9071b978b7bf`, short `9e99e45`),
`DEVSESS38-AUDIT.md` (`SPEC-CURRENT`
@`0a1a50d0490fe816f3232a587f84af70e4927d56`, short `0a1a50d`).

## Verdict in one line

RUNBOOK-CURRENT — no STALE token found. S1 supply-source-found and
S2 AP-present tokens are live in PHONE-READY `:48-52` exactly as
folded before, cap kept (lines <=52 (got 52)), and the
user-step / BOOT-gate / photo lines `:1-47` still match DEVSESS38
`SPEC-CURRENT` @`0a1a50d0490fe816f3232a587f84af70e4927d56` (short `0a1a50d`)
and PHOTOREC36 `PHOTO-CURRENT`. STALE list: empty. Not RUNBOOK-STALE.

## Live facts (measured this lane)

```text
HEAD (git rev-parse, read-only): 9e99e450a89a692f4df4c74cdd0f9071b978b7bf
HEAD short: 9e99e45
PHONE-READY.md: 52 lines, 4724 B, sha256 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe
git status PHONE-READY.md: clean (no porcelain line for it)
PIT dump (stat only, parser not re-run): size=389 mtime_ns=1797012606081462440 Entry#=0
Downloads listdir/stat only: DL_CP_CSC_DXB1_COUNT=0, DL_CP_CSC_ANY_COUNT=0, AP 5853721210 B, BL 50958440 B
STOCK-READY.md: 42 lines, sha256 4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0
PHOTO-INTAKE.md: 48 lines, sha256 3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb
scripts/pit-parse.py: 6666 B, sha256 d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572
out/Mu-a71-boot-bisect.img: 1517568 B, sha256 c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82
```

HEAD is `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (short `9e99e45`),
same as PHOTOREC36 probe HEAD. Prior: PHONEREADY37
`45cb09838371c3630578f654411dc52fe5c5a62e` (short `45cb098`),
STOCKREADY40 `fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466` (short `fc7953c`),
DEVSESS38 `0a1a50d0490fe816f3232a587f84af70e4927d56` (short `0a1a50d`),
PHONEREADY36 `627871049c702d252f444767e810e6df7c1eb1ca` (short `6278710`),
STOCKREADY39 `602e99cc7348bc19f929ecffda51e51e50c3ee0b` (short `602e99c`),
DEVSESS37 `284f6d29fdc953532a21600ef5806147f109bac4` (short `284f6d2`),
PHOTOREC35 `15b63f7062dd51c688103bc94a31935d64574298` (short `15b63f7`).
git diff `45cb098..HEAD`, `fc7953c..HEAD`, `9e99e45..HEAD`, `0a1a50d..HEAD`,
`6278710..HEAD`, `602e99c..HEAD`, `284f6d2..HEAD`, `15b63f7..HEAD`
over `PHONE-READY.md` = empty
(`logs/phase-phoneready38-git.log`, `logs/phase-phoneready38-live.log`).

Live sha/bytes/lines are byte-identical to PHONEREADY37-AUDIT "live facts"
(`651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`, 52 lines, 4724 B, step 7 `:48-52`),
despite HEAD having moved since PHONEREADY37
(`45cb09838371c3630578f654411dc52fe5c5a62e`, short `45cb098`)
to `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (short `9e99e45`).

## Checks

| # | Check | Live evidence | Verdict |
|---|---|---|---|
| S1 | Supply-source token live in PHONE-READY? | `:51` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)` (count 1) + exact `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` (WEBSTOCK2 `.tar.md5` forms; STOCKREADY40 record `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`); `:52` still-absent `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `slot readiness 2/4` + `user download same-package needed`; STOCKREADY40 `RUNBOOK-CURRENT` `STALE: 0` @`fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466` (short `fc7953c`) carries same supply tokens, `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`, `42 lines`, `DL_CP_CSC_DXB1_COUNT=0` | CURRENT — supply found ≠ on disk; no gate loosening |
| S2 | AP-present token live in PHONE-READY? | `:48` `Exact file on disk now (`AP-PRESENT: YES`)` (count 1; token form as found: `` `AP-PRESENT: YES` ``); `:49` meta name `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`; `:50` `It is present locally now (5853721210 B)`; STOCKREADY40 R5 `BL-PRESENT: YES, AP-PRESENT: YES` + same 5853721210 B AP zip (50958440 B BL); DEVSESS38 row 36 `AP-PRESENT: YES` / `5853721210` live; live Downloads stat this lane AP 5853721210 B / BL 50958440 B, `DL_CP_CSC_DXB1_COUNT=0`, `DL_CP_CSC_ANY_COUNT=0` | CURRENT |
| CAP | Line cap ≤52? | 52 lines (got 52): lines <=52 (got 52), `==52` unchanged. Cap token form `lines <=52 (got 52)` is the audit/harness form, checked in PHONEREADY37-AUDIT + this audit, not a PHONE-READY line (0× verbatim in PHONE-READY live, `logs/phase-phoneready38-live.log`) | CURRENT |
| USER | User steps vs DEVSESS38 unchanged? | `:5` SM-A715F only / battery ≥50%; `:9-13` FD10 photo-first, do-not-reflash; `:17-23` VolDn+Power off, blue SM-A715F Download screen, `adb reboot download` alt; `:24-27` USB data + tell agent "ready", `adb --version`/`heimdall version`, sha `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (1517568 B) else STOP; `:36-40` FULL-screen photo, PHOTO-INTAKE.md form, `(A)/(B)/(C)`; `:46-47` hung VolDn+Power ~10 s — all MATCH DEVSESS38 rows 1-8, 28-33 (verdict `SPEC-CURRENT` @`0a1a50d0490fe816f3232a587f84af70e4927d56`, short `0a1a50d`); row 36 context quotes PHONE `:48-50` `AP-PRESENT: YES` / `5853721210` live | CURRENT |
| GATE | BOOT gate / PIT STOP unchanged? | `:29-35` same-session `heimdall print-pit > tmp/phase-flash-pit.txt`, require rc 0 + `--- Entry #`, `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`, `BOOT raw_token=... parsed_int=...`, stated conversion, `Gate: img size must be ≤ BOOT size else STOP — do not flash.`, `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`; `:41-45` STOP rules; `:39` `BOOT upload successful` + no reboot command / phone reboots itself. PIT live state (`size=389`, `mtime_ns=1797012606081462440`, 0 `Entry #`, parser `rc=2` `BOOT-SIZE-NOT-FOUND`, `67108864` web-only, `measured-dump-governs`, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`) still yields STOP-all (live re-stat this lane: `size=389`, 0 `Entry #`, parser not re-run, reads only; DEVSESS38 row 35 same `size=389`/`rc=2` STOP); PHONE `:32` eyeball line is record-for-report only, read with `:30` rc0-requirement and `:33-34` stated-conversion ≤ gate — never a flash GO | CURRENT |
| PHOTO | Photo intake step vs PHOTOREC36? | `:36-40` photograph FULL screen top-to-bottom/no crop, send photo, `Fill PHOTO-INTAKE.md (one form per flash + boot)`, agent transcribes hex verbatim last-line-first, records outcome class `(A)/(B)/(C)` — matches PHOTOREC36 `PHOTO-CURRENT` (PHOTO-INTAKE.md 48 lines, sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`) intake use (`BOOT-SIZE-NOT-FOUND` §1 gate field, `MemoryBaseAddress=`/`Exception at` §2 discriminators recorded by agent, not phone steps); PHOTOREC36 2 MISSING context gaps (fd12 §5 field, standalone `(A1)` §5 label) are PHOTO-INTAKE gaps-not-stale, not PHONE-READY steps | CURRENT |

## STALE search (verbatim, absent = not stale)

| Stale candidate (verbatim) | In PHONE-READY live? |
|---|---|
| `It is not present locally yet` | NO — count 0, absent (replaced by `It is present locally now (5853721210 B)`) |
| `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` (non-meta AP name) | NO — count 0, absent (only `_meta_OS13` form present) |
| `SUPPLY-SOURCE-FOUND` absent / supply tokens missing (pre-fold S1) | NO — count 1, full form at `:51` |
| Lines > 52 | NO — 52 (got 52) |
| Gate loosening (BOOT `≤` gate / STOP lines removed) | NO — `:34,:42` ≤ STOP lines intact |

No STALE verbatim token to list. Verdict is RUNBOOK-CURRENT,
not RUNBOOK-STALE. STALE list: empty.

## Harness / seed / cleanup

- `scripts/test-phoneready38.py` (stdlib only, `nice -n 10` ≤60s):
  asserts PHONE-READY tokens `SUPPLY-SOURCE-FOUND` (full form,
  count ≥1) + exact CP/CSC/HOME_CSC `.tar.md5` tokens +
  `CP-PRESENT: NO` / `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO`
  / `slot readiness 2/4`, `AP-PRESENT: YES` (form as found
  `` `AP-PRESENT: YES` ``) + meta AP name +
  `5853721210`, stale non-meta AP name + `It is not present
  locally yet` absent, user-step/gate tokens (DEVSESS38/PIT forms
  above), cap `lines <=52 (got 52)` + `==52`, live
  sha256 `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`,
  source-audit tokens (PHONEREADY37 `RUNBOOK-CURRENT`
  @`45cb09838371c3630578f654411dc52fe5c5a62e` short `45cb098`,
  STOCKREADY40 `RUNBOOK-CURRENT` `STALE: 0`
  @`fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466` short `fc7953c`,
  `602e99cc7348bc19f929ecffda51e51e50c3ee0b` short `602e99c`,
  `627871049c702d252f444767e810e6df7c1eb1ca` short `6278710`,
  `284f6d29fdc953532a21600ef5806147f109bac4` short `284f6d2`,
  `15b63f7062dd51c688103bc94a31935d64574298` short `15b63f7`,
  PHOTOREC36 `PHOTO-CURRENT`
  @`9e99e450a89a692f4df4c74cdd0f9071b978b7bf` short `9e99e45`
  + PHOTO sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`,
  DEVSESS38 `SPEC-CURRENT`
  @`0a1a50d0490fe816f3232a587f84af70e4927d56` short `0a1a50d`),
  plus this audit's tokens (incl. live
  HEAD `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` short `9e99e45`).
  Env `PHONEREADY38_PHONE=<path>` overrides phone path.
- Seed `--seed`: copies PHONE-READY.md to
  `tmp/phase-phoneready38/`, flips `SUPPLY-SOURCE-FOUND` ->
  `SUPPLY-SOURCE-LOST` in the copy, validates copy -> FAIL rc1
  expected; production untouched (sha re-checked in harness);
  scratch self-cleaned every exit.
- Logs: `logs/phase-phoneready38-live.log` (git HEAD/status +
  stats/probe), `logs/phase-phoneready38-git.log` (git diffs),
  `logs/phase-phoneready38-harness.log` (PASS rc0),
  `logs/phase-phoneready38-seed.log` (FAIL rc1 expected),
  post-cleanup reruns `logs/phase-phoneready38-harness-postclean.log`
  / `logs/phase-phoneready38-seed-postclean.log`, and
  `logs/phase-phoneready38-cleanup.log` (scratch absent verified).

Deliverables only: `PHONEREADY38-AUDIT.md` (this file),
`scripts/test-phoneready38.py`, `logs/phase-phoneready38-*.log`.
No other doc edited; PHONE-READY.md untouched.
