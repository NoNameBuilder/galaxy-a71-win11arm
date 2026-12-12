# PHONEREADY48-AUDIT — PHONE-READY.md re-validated (static only, no doc edits)

Lane PHONEREADY48. Static only: NO doc edits (PHONE-READY.md untouched),
NO device ops, NO builds, NO emulation/QEMU ever. Python reads only
(`nice -n 10`, ≤60s per run); git read-only. Scratch ONLY
`tmp/phase-phoneready48/` (seed copy, self-cleaned, verified absent).
Logs `logs/phase-phoneready48-*.log`. Harness `scripts/test-phoneready48.py`.
Deliverables only: this audit, `scripts/test-phoneready48.py`,
`logs/phase-phoneready48-*.log`.

Sources read live: `PHONE-READY.md` live (52 lines),
`PHONEREADY47-AUDIT.md` (`RUNBOOK-CURRENT`
@`2651c077c5e64a976ab8f81b47167e13b2d0c94b`, short `2651c07`),
`STOCKREADY50-AUDIT.md` (`RUNBOOK-CURRENT`, `STALE: 0`
@`052739acc5e0033be362b0cd9f55ceedf240a307`, short `052739a`;
prior `2651c077c5e64a976ab8f81b47167e13b2d0c94b`, short `2651c07`,
`1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`, short `1e2bc1a`,
`c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`, short `c4c2eed`),
`PHOTOREC46-AUDIT.md` (`PHOTO-CURRENT` @ probe HEAD
`1c025a60d27608f4427fccb4072dd4f9fe483401`, short `1c025a6`, 48-line PHOTO;
DEVSESS48 probe `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2`, short `83b26d7`),
`DEVSESS48-AUDIT.md` (`SPEC-CURRENT`
@`83b26d76eb5294a1666d985582b7bcd3c1f9f8b2`, short `83b26d7`).

## Verdict in one line

RUNBOOK-CURRENT — no STALE token found. S1 supply-source-found and
S2 AP-present tokens are live in PHONE-READY `:48-52` exactly as
folded before, cap kept (lines <=52 (got 52)), and the
user-step / BOOT-gate / photo lines `:1-47` still match DEVSESS48
`SPEC-CURRENT` @`83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (short `83b26d7`)
and PHOTOREC46 `PHOTO-CURRENT`. STALE list: empty. Not RUNBOOK-STALE.
Probe HEAD `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` (short `e28abd0`)
at audit-write probe time; PHONE-READY diff vs all prior probe HEADs empty.

## Live facts (measured this lane)

```text
HEAD (git rev-parse, read-only): e28abd0a2b9e58a7cf0b262728c19a219999fe2e
HEAD short: e28abd0
PHONE-READY.md: 52 lines, 4724 B, sha256 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe
git status PHONE-READY.md: clean (no porcelain line for it)
PIT dump (stat only, parser not re-run): size=389 mtime_ns=1797012606081462440 Entry#=0
Downloads listdir/stat only: DL_CP_CSC_DXB1_COUNT=0, DL_CP_CSC_ANY_COUNT=0, AP 5853721210 B, BL 50958440 B
STOCK-READY.md: 42 lines, sha256 4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0
PHOTO-INTAKE.md: 48 lines, sha256 3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb
scripts/pit-parse.py: 6666 B, sha256 d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572
out/Mu-a71-boot-bisect.img: 1517568 B, sha256 c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82
```

HEAD probe is `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` (short `e28abd0`),
moved since PHOTOREC46 probe HEAD `1c025a60d27608f4427fccb4072dd4f9fe483401` (short `1c025a6`),
PHONEREADY47 probe HEAD
`2651c077c5e64a976ab8f81b47167e13b2d0c94b` (short `2651c07`),
STOCKREADY50 probe HEAD `052739acc5e0033be362b0cd9f55ceedf240a307` (short `052739a`),
DEVSESS48/PHOTOREC46 probe HEAD `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (short `83b26d7`),
DEVSESS47 probe HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (short `1e2bc1a`),
PHONEREADY46/STOCKREADY49 probe HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (short `c4c2eed`),
PHONEREADY45/STOCKREADY48 probe HEAD `90108f5aabf8acbd276bb27956e3c9510a58f085` (short `90108f5`),
DEVSESS46 probe HEAD `efb36023bb45727d245b83479d39736c3a5250cd` (short `efb3602`),
PHONEREADY44/STOCKREADY47 probe HEAD `cf409d2e149c0891a872f258aa3ba640863dab27` (short `cf409d2`),
PHONEREADY43/STOCKREADY46 probe HEAD `5052183091236757247c70d546acdd4816f83e7a` (short `5052183`),
DEVSESS44/PHOTOREC42 probe HEAD `a054e7cbd894af1e6326720647ec171a6dc00c55` (short `a054e7c`),
PITGATE42/STOCKSESS46 probe HEAD `168450908fcc009dd38e9354535186e448ae90c5` (short `1684509`),
PHOTOREC43 probe HEAD `02b8b911b30f575552769d24127ce2cc0b00c618` (short `02b8b91`),
OUTCOMERC7 probe HEAD `093a3aec29c966d0f660da13fcca2df228e27078` (short `093a3ae`),
BISECT3 HEAD `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` (short `3e1bd6f`).
git diff vs `e28abd0`, `1c025a6`, `2651c07`, `052739a`, `83b26d7`, `1e2bc1a`, `c4c2eed`, `90108f5`, `efb3602`, `cf409d2`, `02b8b91`,
`5052183`, `a054e7c`, `1684509`, `3e1bd6f` over `PHONE-READY.md` = empty
(`logs/phase-phoneready48-git.log`, `logs/phase-phoneready48-live.log`).

Live sha/bytes/lines are byte-identical to PHONEREADY47-AUDIT "live facts"
(`651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`, 52 lines, 4724 B, step 7 `:48-52`),
despite HEAD having moved since PHONEREADY47
(`2651c077c5e64a976ab8f81b47167e13b2d0c94b`, short `2651c07`)
to probe `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` (short `e28abd0`).

## Checks

| # | Check | Live evidence | Verdict |
|---|---|---|---|
| S1 | Supply-source token live in PHONE-READY? | `:51` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)` (count 1) + exact `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` (WEBSTOCK2 `.tar.md5` forms; STOCKREADY50 record `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`); `:52` still-absent `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `slot readiness 2/4` + `user download same-package needed`; STOCKREADY50 `RUNBOOK-CURRENT` `STALE: 0` @`052739acc5e0033be362b0cd9f55ceedf240a307` (short `052739a`) carries same supply tokens, `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`, `42 lines`, `DL_CP_CSC_DXB1_COUNT=0`, `DL_CP_CSC_ANY_COUNT=0` | CURRENT — supply found ≠ on disk; no gate loosening |
| S2 | AP-present token live in PHONE-READY? | `:48` `Exact file on disk now (`AP-PRESENT: YES`)` (count 1; token form as found: `` `AP-PRESENT: YES` ``); `:49` meta name `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`; `:50` `It is present locally now (5853721210 B)`; STOCKREADY50 R5 `BL-PRESENT: YES, AP-PRESENT: YES` + same 5853721210 B AP zip (50958440 B BL); DEVSESS48 row 36 `AP-PRESENT: YES` / `5853721210` live; live Downloads stat this lane AP 5853721210 B / BL 50958440 B, `DL_CP_CSC_DXB1_COUNT=0`, `DL_CP_CSC_ANY_COUNT=0` | CURRENT |
| CAP | Line cap ≤52? | 52 lines (got 52): lines <=52 (got 52), `==52` unchanged. Cap token form `lines <=52 (got 52)` is the audit/harness form, checked in PHONEREADY47-AUDIT + this audit, not a PHONE-READY line (0× verbatim in PHONE-READY live, `logs/phase-phoneready48-live.log`) | CURRENT |
| USER | User steps vs DEVSESS48 unchanged? | `:5` SM-A715F only / battery ≥50%; `:9-13` FD10 photo-first, do-not-reflash; `:17-23` VolDn+Power off, blue SM-A715F Download screen, `adb reboot download` alt; `:24-27` USB data + tell agent "ready", `adb --version`/`heimdall version`, sha `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (1517568 B) else STOP; `:36-40` FULL-screen photo, PHOTO-INTAKE.md form, `(A)/(B)/(C)`; `:46-47` hung VolDn+Power ~10 s — all MATCH DEVSESS48 rows 1-8, 28-33 (verdict `SPEC-CURRENT` @`83b26d76eb5294a1666d985582b7bcd3c1f9f8b2`, short `83b26d7`); row 36 context quotes PHONE `:48-50` `AP-PRESENT: YES` / `5853721210` live | CURRENT |
| GATE | BOOT gate / PIT STOP unchanged? | `:29-35` same-session `heimdall print-pit > tmp/phase-flash-pit.txt`, require rc 0 + `--- Entry #`, `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`, `BOOT raw_token=... parsed_int=...`, stated conversion, `Gate: img size must be ≤ BOOT size else STOP — do not flash.`, `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`; `:41-45` STOP rules; `:39` `BOOT upload successful` + no reboot command / phone reboots itself. PIT live state (`size=389`, `mtime_ns=1797012606081462440`, 0 `Entry #`, parser `rc=2` `BOOT-SIZE-NOT-FOUND`, `67108864` web-only, `measured-dump-governs`, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`) still yields STOP-all (live re-stat this lane: `size=389`, 0 `Entry #`, parser not re-run, reads only; DEVSESS48 row 35 same `size=389`/`rc=2` STOP); PHONE `:32` eyeball line is record-for-report only, read with `:30` rc0-requirement and `:33-34` stated-conversion ≤ gate — never a flash GO | CURRENT |
| PHOTO | Photo intake step vs PHOTOREC46? | `:36-40` photograph FULL screen top-to-bottom/no crop, send photo, `Fill PHOTO-INTAKE.md (one form per flash + boot)`, agent transcribes hex verbatim last-line-first, records outcome class `(A)/(B)/(C)` — matches PHOTOREC46 `PHOTO-CURRENT` (PHOTO-INTAKE.md 48 lines, sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`) intake use (§1 `BOOT-SIZE-NOT-FOUND` gate field, §2 `MemoryBaseAddress=`/`Exception at` discriminators recorded by agent, not phone steps); PHOTOREC46 2 MISSING context gaps (fd12 §5 field, standalone `(A1)` §5 label) are PHOTO-INTAKE gaps-not-stale, not PHONE-READY steps | CURRENT |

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

- `scripts/test-phoneready48.py` (stdlib only, `nice -n 10` ≤60s):
  asserts PHONE-READY tokens `SUPPLY-SOURCE-FOUND` (full form,
  count ≥1) + exact CP/CSC/HOME_CSC `.tar.md5` tokens +
  `CP-PRESENT: NO` / `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO`
  / `slot readiness 2/4`, `AP-PRESENT: YES` (form as found
  `` `AP-PRESENT: YES` ``) + meta AP name +
  `5853721210`, stale non-meta AP name + `It is not present
  locally yet` absent, user-step/gate tokens (DEVSESS48/PIT forms
  above), cap `lines <=52 (got 52)` + `==52`, live
  sha256 `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`,
  source-audit tokens (PHONEREADY47 `RUNBOOK-CURRENT`
  @`2651c077c5e64a976ab8f81b47167e13b2d0c94b` short `2651c07`,
  STOCKREADY50 `RUNBOOK-CURRENT` `STALE: 0`
  @`052739acc5e0033be362b0cd9f55ceedf240a307` short `052739a`,
  prior `90108f5aabf8acbd276bb27956e3c9510a58f085` short `90108f5`,
  `5052183091236757247c70d546acdd4816f83e7a` short `5052183`,
  `efb36023bb45727d245b83479d39736c3a5250cd` short `efb3602`,
  `cf409d2e149c0891a872f258aa3ba640863dab27` short `cf409d2`,
  PHOTOREC46 `PHOTO-CURRENT`
  @`1c025a60d27608f4427fccb4072dd4f9fe483401` short `1c025a6`
  + PHOTO sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`,
  DEVSESS48 `SPEC-CURRENT`
  @`83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` short `83b26d7`,
  `168450908fcc009dd38e9354535186e448ae90c5` / `1684509`,
  `a054e7cbd894af1e6326720647ec171a6dc00c55` / `a054e7c`,
  `02b8b911b30f575552769d24127ce2cc0b00c618` / `02b8b91`,
  `093a3aec29c966d0f660da13fcca2df228e27078` / `093a3ae`,
  `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` / `3e1bd6f`),
  plus this audit's tokens (incl. probe
  HEAD `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` short `e28abd0`,
  PHOTOREC46 probe `1c025a60d27608f4427fccb4072dd4f9fe483401` short `1c025a6`).
  Env `PHONEREADY48_PHONE=<path>` overrides phone path.
- Seed `--seed`: copies PHONE-READY.md to
  `tmp/phase-phoneready48/`, flips `SUPPLY-SOURCE-FOUND` ->
  `SUPPLY-SOURCE-LOST` in the copy, validates copy -> FAIL rc1
  expected; production untouched (sha re-checked in harness);
  scratch self-cleaned every exit.
- Logs: `logs/phase-phoneready48-live.log` (stats/probe),
  `logs/phase-phoneready48-git.log` (git HEAD/status + diffs),
  `logs/phase-phoneready48-harness.log` (PASS rc0),
  `logs/phase-phoneready48-seed.log` (FAIL rc1 expected),
  post-cleanup reruns `logs/phase-phoneready48-harness-postclean.log`
  / `logs/phase-phoneready48-seed-postclean.log`, and
  `logs/phase-phoneready48-cleanup.log` (scratch absent verified).

Deliverables only: `PHONEREADY48-AUDIT.md` (this file),
`scripts/test-phoneready48.py`, `logs/phase-phoneready48-*.log`.
No other doc edited; PHONE-READY.md untouched.
