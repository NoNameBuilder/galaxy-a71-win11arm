# PHONEREADY45-AUDIT — PHONE-READY.md re-validated (static only, no doc edits)

Lane PHONEREADY45. Static only: NO doc edits (PHONE-READY.md untouched),
NO device ops, NO builds, NO emulation/QEMU ever. Python reads only
(`nice -n 10`, ≤60s per run); git read-only. Scratch ONLY
`tmp/phase-phoneready45/` (seed copy, self-cleaned, verified absent).
Logs `logs/phase-phoneready45-*.log`. Harness `scripts/test-phoneready45.py`.
Deliverables only: this audit, `scripts/test-phoneready45.py`,
`logs/phase-phoneready45-*.log`.

Sources read live: `PHONE-READY.md` live (52 lines),
`PHONEREADY44-AUDIT.md` (`RUNBOOK-CURRENT`
@`cf409d2e149c0891a872f258aa3ba640863dab27`, short `cf409d2`),
`STOCKREADY47-AUDIT.md` (`RUNBOOK-CURRENT`, `STALE: 0`
@ probe `cf409d2e149c0891a872f258aa3ba640863dab27`, short `cf409d2`;
prior `e49d1e39c00f724de7ab3d487144a3ec11a6e409`, short `e49d1e3`,
`5052183091236757247c70d546acdd4816f83e7a`, short `5052183`),
`PHOTOREC43-AUDIT.md` (`PHOTO-CURRENT` @ probe HEAD
`02b8b911b30f575552769d24127ce2cc0b00c618`, short `02b8b91`, 48-line PHOTO),
`DEVSESS45-AUDIT.md` (`SPEC-CURRENT`
@`02b8b911b30f575552769d24127ce2cc0b00c618`, short `02b8b91`).

## Verdict in one line

RUNBOOK-CURRENT — no STALE token found. S1 supply-source-found and
S2 AP-present tokens are live in PHONE-READY `:48-52` exactly as
folded before, cap kept (lines <=52 (got 52)), and the
user-step / BOOT-gate / photo lines `:1-47` still match DEVSESS45
`SPEC-CURRENT` @`02b8b911b30f575552769d24127ce2cc0b00c618` (short `02b8b91`)
and PHOTOREC43 `PHOTO-CURRENT`. STALE list: empty. Not RUNBOOK-STALE.
Probe HEAD `90108f5aabf8acbd276bb27956e3c9510a58f085` (short `90108f5`)
at audit-write probe time; PHONE-READY diff vs all prior probe HEADs empty.

## Live facts (measured this lane)

```text
HEAD (git rev-parse, read-only): 90108f5aabf8acbd276bb27956e3c9510a58f085
HEAD short: 90108f5
PHONE-READY.md: 52 lines, 4724 B, sha256 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe
git status PHONE-READY.md: clean (no porcelain line for it)
PIT dump (stat only, parser not re-run): size=389 mtime_ns=1797012606081462440 Entry#=0
Downloads listdir/stat only: DL_CP_CSC_DXB1_COUNT=0, DL_CP_CSC_ANY_COUNT=0, AP 5853721210 B, BL 50958440 B
STOCK-READY.md: 42 lines, sha256 4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0
PHOTO-INTAKE.md: 48 lines, sha256 3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb
scripts/pit-parse.py: 6666 B, sha256 d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572
out/Mu-a71-boot-bisect.img: 1517568 B, sha256 c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82
```

HEAD probe is `90108f5aabf8acbd276bb27956e3c9510a58f085` (short `90108f5`),
moved since DEVSESS45/PHOTOREC43 probe HEAD
`02b8b911b30f575552769d24127ce2cc0b00c618` (short `02b8b91`),
PHONEREADY44/STOCKREADY47 probe HEAD `cf409d2e149c0891a872f258aa3ba640863dab27` (short `cf409d2`),
STOCKREADY45 probe HEAD `b8c0526d6b57ea861315a1d973c8a16d2bd278f4` (short `b8c0526`),
PHONEREADY43/STOCKREADY46 probe HEAD `5052183091236757247c70d546acdd4816f83e7a` (short `5052183`),
DEVSESS44/PHOTOREC42 probe HEAD `a054e7cbd894af1e6326720647ec171a6dc00c55` (short `a054e7c`),
PITGATE42 probe HEAD `168450908fcc009dd38e9354535186e448ae90c5` (short `1684509`),
STOCKSESS45 probe HEAD `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (short `e49d1e3`),
DEVSESS43/PHOTOREC41 probe HEAD `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a` (short `b8ef0e6`),
PHONEREADY42 probe HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6` (short `8b5323c`),
and OUTCOMERC7 probe HEAD `093a3aec29c966d0f660da13fcca2df228e27078` (short `093a3ae`).
Prior retained: PHONEREADY41 `303e82028936ecff8c1f0aa0588822cfece1d4ce` (short `303e820`),
STOCKREADY44 `b87a07d649c86db12d5c660d68a6fdccafe02101` (short `b87a07d`),
STOCKREADY43 `665422da681519d4ce2d3dd39496efdf21e08213` (short `665422d`),
DEVSESS42 `812d238c0b2a8b1291003bcd96236df9684fac51` (short `812d238`),
DEVSESS41 `6fcbe888d16a76a77953317f0918697dbc47a608` (short `6fcbe88`),
PHONEREADY40 `046a34b9228f93cce79e75a876f78657bfd7aa2c` (short `046a34b`),
DEVSESS40 `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` (short `cc7d3b7`),
PHONEREADY39/STOCKREADY42 `5f90a4accbfacb0f80ce26c36d89a0763f912228` (short `5f90a4a`),
STOCKREADY41 `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` (short `f84f38c`),
DEVSESS39 `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` (short `feb60d1`),
PHONEREADY38 `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (short `9e99e45`),
PHOTOREC37 `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea` (short `8aa079a`),
DEVSESS38 `0a1a50d0490fe816f3232a587f84af70e4927d56` (short `0a1a50d`),
DEVSESS37 `284f6d29fdc953532a21600ef5806147f109bac4` (short `284f6d2`),
PHOTOREC35 `15b63f7062dd51c688103bc94a31935d64574298` (short `15b63f7`),
STOCKSESS41 `264f7b626ea32d810e3d61b95503499060a5b7e9` (short `264f7b6`).
git diff vs `90108f5`, `cf409d2`, `02b8b91`, `5052183`, `a054e7c`, `e49d1e3`, `b8c0526`, `b8ef0e6`, `8b5323c`, `303e820`, `b87a07d`, `812d238`, `665422d`, `264f7b6`, `6fcbe88`, `cc7d3b7`, `5f90a4a`,
`f84f38c`, `feb60d1`, `9e99e45`, `8aa079a`, `0a1a50d`, `284f6d2`, `15b63f7`, `1684509`, `093a3ae`,
`046a34b`
over `PHONE-READY.md` = empty
(`logs/phase-phoneready45-git.log`, `logs/phase-phoneready45-live.log`).

Live sha/bytes/lines are byte-identical to PHONEREADY44-AUDIT "live facts"
(`651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`, 52 lines, 4724 B, step 7 `:48-52`),
despite HEAD having moved since PHONEREADY44
(`cf409d2e149c0891a872f258aa3ba640863dab27`, short `cf409d2`)
to probe `90108f5aabf8acbd276bb27956e3c9510a58f085` (short `90108f5`).

## Checks

| # | Check | Live evidence | Verdict |
|---|---|---|---|
| S1 | Supply-source token live in PHONE-READY? | `:51` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)` (count 1) + exact `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` (WEBSTOCK2 `.tar.md5` forms; STOCKREADY47 record `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`); `:52` still-absent `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `slot readiness 2/4` + `user download same-package needed`; STOCKREADY47 `RUNBOOK-CURRENT` `STALE: 0` @`cf409d2e149c0891a872f258aa3ba640863dab27` (short `cf409d2`) carries same supply tokens, `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`, `42 lines`, `DL_CP_CSC_DXB1_COUNT=0` | CURRENT — supply found ≠ on disk; no gate loosening |
| S2 | AP-present token live in PHONE-READY? | `:48` `Exact file on disk now (`AP-PRESENT: YES`)` (count 1; token form as found: `` `AP-PRESENT: YES` ``); `:49` meta name `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`; `:50` `It is present locally now (5853721210 B)`; STOCKREADY47 R5 `BL-PRESENT: YES, AP-PRESENT: YES` + same 5853721210 B AP zip (50958440 B BL); DEVSESS45 row 36 `AP-PRESENT: YES` / `5853721210` live; live Downloads stat this lane AP 5853721210 B / BL 50958440 B, `DL_CP_CSC_DXB1_COUNT=0`, `DL_CP_CSC_ANY_COUNT=0` | CURRENT |
| CAP | Line cap ≤52? | 52 lines (got 52): lines <=52 (got 52), `==52` unchanged. Cap token form `lines <=52 (got 52)` is the audit/harness form, checked in PHONEREADY44-AUDIT + this audit, not a PHONE-READY line (0× verbatim in PHONE-READY live, `logs/phase-phoneready45-live.log`) | CURRENT |
| USER | User steps vs DEVSESS45 unchanged? | `:5` SM-A715F only / battery ≥50%; `:9-13` FD10 photo-first, do-not-reflash; `:17-23` VolDn+Power off, blue SM-A715F Download screen, `adb reboot download` alt; `:24-27` USB data + tell agent "ready", `adb --version`/`heimdall version`, sha `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (1517568 B) else STOP; `:36-40` FULL-screen photo, PHOTO-INTAKE.md form, `(A)/(B)/(C)`; `:46-47` hung VolDn+Power ~10 s — all MATCH DEVSESS45 rows 1-8, 28-33 (verdict `SPEC-CURRENT` @`02b8b911b30f575552769d24127ce2cc0b00c618`, short `02b8b91`); row 36 context quotes PHONE `:48-50` `AP-PRESENT: YES` / `5853721210` live | CURRENT |
| GATE | BOOT gate / PIT STOP unchanged? | `:29-35` same-session `heimdall print-pit > tmp/phase-flash-pit.txt`, require rc 0 + `--- Entry #`, `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`, `BOOT raw_token=... parsed_int=...`, stated conversion, `Gate: img size must be ≤ BOOT size else STOP — do not flash.`, `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`; `:41-45` STOP rules; `:39` `BOOT upload successful` + no reboot command / phone reboots itself. PIT live state (`size=389`, `mtime_ns=1797012606081462440`, 0 `Entry #`, parser `rc=2` `BOOT-SIZE-NOT-FOUND`, `67108864` web-only, `measured-dump-governs`, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`) still yields STOP-all (live re-stat this lane: `size=389`, 0 `Entry #`, parser not re-run, reads only; DEVSESS45 row 35 same `size=389`/`rc=2` STOP); PHONE `:32` eyeball line is record-for-report only, read with `:30` rc0-requirement and `:33-34` stated-conversion ≤ gate — never a flash GO | CURRENT |
| PHOTO | Photo intake step vs PHOTOREC43? | `:36-40` photograph FULL screen top-to-bottom/no crop, send photo, `Fill PHOTO-INTAKE.md (one form per flash + boot)`, agent transcribes hex verbatim last-line-first, records outcome class `(A)/(B)/(C)` — matches PHOTOREC43 `PHOTO-CURRENT` (PHOTO-INTAKE.md 48 lines, sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`) intake use (`BOOT-SIZE-NOT-FOUND` §1 gate field, `MemoryBaseAddress=`/`Exception at` §2 discriminators recorded by agent, not phone steps); PHOTOREC43 2 MISSING context gaps (fd12 §5 field, standalone `(A1)` §5 label) are PHOTO-INTAKE gaps-not-stale, not PHONE-READY steps | CURRENT |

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

- `scripts/test-phoneready45.py` (stdlib only, `nice -n 10` ≤60s):
  asserts PHONE-READY tokens `SUPPLY-SOURCE-FOUND` (full form,
  count ≥1) + exact CP/CSC/HOME_CSC `.tar.md5` tokens +
  `CP-PRESENT: NO` / `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO`
  / `slot readiness 2/4`, `AP-PRESENT: YES` (form as found
  `` `AP-PRESENT: YES` ``) + meta AP name +
  `5853721210`, stale non-meta AP name + `It is not present
  locally yet` absent, user-step/gate tokens (DEVSESS45/PIT forms
  above), cap `lines <=52 (got 52)` + `==52`, live
  sha256 `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`,
  source-audit tokens (PHONEREADY44 `RUNBOOK-CURRENT`
  @`cf409d2e149c0891a872f258aa3ba640863dab27` short `cf409d2`,
  STOCKREADY47 `RUNBOOK-CURRENT` `STALE: 0`
  @`cf409d2e149c0891a872f258aa3ba640863dab27` short `cf409d2`,
  prior `e49d1e39c00f724de7ab3d487144a3ec11a6e409` short `e49d1e3`,
  PHOTOREC43 `PHOTO-CURRENT`
  @`02b8b911b30f575552769d24127ce2cc0b00c618` short `02b8b91`
  + PHOTO sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`,
  DEVSESS45 `SPEC-CURRENT`
  @`02b8b911b30f575552769d24127ce2cc0b00c618` short `02b8b91`,
  `168450908fcc009dd38e9354535186e448ae90c5` / `1684509`,
  `5052183091236757247c70d546acdd4816f83e7a` / `5052183`,
  `a054e7cbd894af1e6326720647ec171a6dc00c55` / `a054e7c`,
  `093a3aec29c966d0f660da13fcca2df228e27078` / `093a3ae`,
  `303e82028936ecff8c1f0aa0588822cfece1d4ce` / `303e820`,
  `b87a07d649c86db12d5c660d68a6fdccafe02101` / `b87a07d`,
  `665422da681519d4ce2d3dd39496efdf21e08213` / `665422d`,
  `264f7b626ea32d810e3d61b95503499060a5b7e9` / `264f7b6`,
  `812d238c0b2a8b1291003bcd96236df9684fac51` / `812d238`,
  `6fcbe888d16a76a77953317f0918697dbc47a608` / `6fcbe88`,
  `046a34b9228f93cce79e75a876f78657bfd7aa2c` / `046a34b`,
  `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` / `cc7d3b7`,
  `5f90a4accbfacb0f80ce26c36d89a0763f912228` / `5f90a4a`,
  `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` / `f84f38c`,
  `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` / `feb60d1`,
  `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` / `9e99e45`,
  `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea` / `8aa079a`,
  `0a1a50d0490fe816f3232a587f84af70e4927d56` / `0a1a50d`,
  `284f6d29fdc953532a21600ef5806147f109bac4` / `284f6d2`,
  `15b63f7062dd51c688103bc94a31935d64574298` / `15b63f7`,
  `b8c0526d6b57ea861315a1d973c8a16d2bd278f4` / `b8c0526`,
  `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a` / `b8ef0e6`,
  `8b5323cad066a27b19a7bdfde76b8de566e48cd6` / `8b5323c`),
  plus this audit's tokens (incl. probe
  HEAD `90108f5aabf8acbd276bb27956e3c9510a58f085` short `90108f5`).
  Env `PHONEREADY45_PHONE=<path>` overrides phone path.
- Seed `--seed`: copies PHONE-READY.md to
  `tmp/phase-phoneready45/`, flips `SUPPLY-SOURCE-FOUND` ->
  `SUPPLY-SOURCE-LOST` in the copy, validates copy -> FAIL rc1
  expected; production untouched (sha re-checked in harness);
  scratch self-cleaned every exit.
- Logs: `logs/phase-phoneready45-live.log` (stats/probe),
  `logs/phase-phoneready45-git.log` (git HEAD/status + diffs),
  `logs/phase-phoneready45-harness.log` (PASS rc0),
  `logs/phase-phoneready45-seed.log` (FAIL rc1 expected),
  post-cleanup reruns `logs/phase-phoneready45-harness-postclean.log`
  / `logs/phase-phoneready45-seed-postclean.log`, and
  `logs/phase-phoneready45-cleanup.log` (scratch absent verified).

Deliverables only: `PHONEREADY45-AUDIT.md` (this file),
`scripts/test-phoneready45.py`, `logs/phase-phoneready45-*.log`.
No other doc edited; PHONE-READY.md untouched.
