# PHONEREADY53-AUDIT — PHONE-READY.md re-validated (static only, no doc edits)

Lane PHONEREADY53. Static only: NO doc edits (PHONE-READY.md untouched),
NO device ops, NO builds, NO emulation/QEMU ever. Python reads only
(`nice -n 10`, ≤60s per run); git read-only. Scratch ONLY
`tmp/phase-phoneready53/` (seed copy, self-cleaned, verified absent).
Logs `logs/phase-phoneready53-*.log`. Harness `scripts/test-phoneready53.py`.
Deliverables only: this audit, `scripts/test-phoneready53.py`,
`logs/phase-phoneready53-*.log`.

Sources read live: `PHONE-READY.md` live (52 lines),
`PHONEREADY52-AUDIT.md` (`RUNBOOK-CURRENT`
@`084b8602c93b7afb3c05d294901737e15c15b150`, short `084b860`),
`STOCKREADY55-AUDIT.md` (`RUNBOOK-CURRENT`, `STALE: 0`
@`675777aca4a5e95bbbb20a860ea43317ce3c2fcd`, short `675777a`),
`PHOTOREC51-AUDIT.md` (`PHOTO-CURRENT` @ probe HEAD
`5a3fd42a9b6881da75b1e794daf1f53ade8be223`, short `5a3fd42`),
`DEVSESS53-AUDIT.md` (`SPEC-CURRENT`
@`7fe8a5e2a3f1c98255cf861d20526f6ed666fa51`, short `7fe8a5e`).

## Verdict in one line

RUNBOOK-CURRENT — no STALE token found. S1 supply-source-found and
S2 AP-present tokens are live in PHONE-READY `:48-52` exactly as
folded before, cap kept (lines <=52 (got 52)), and the
user-step / BOOT-gate / PIT STOP / photo lines `:1-47` still match
DEVSESS53 `SPEC-CURRENT` @`7fe8a5e2a3f1c98255cf861d20526f6ed666fa51`
(short `7fe8a5e`) and PHOTOREC51 `PHOTO-CURRENT`. STALE list: empty.
Not RUNBOOK-STALE. Probe HEAD
`e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (short `e3a889c`) at
audit-write probe time; PHONE-READY diff vs all prior probe HEADs
empty (`logs/phase-phoneready53-git.log`).

## Live facts (measured this lane)

```text
HEAD (git rev-parse, read-only): e3a889c3ea8739e3022764b65fe7e9b6d64bb15f
HEAD short: e3a889c
PHONE-READY.md: 52 lines, 4724 B, sha256 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe
git status PHONE-READY.md: clean (no porcelain line for it)
PIT dump (stat only, parser not re-run): size=389 mtime_ns=1797012606081462440 Entry#=0
Downloads listdir/stat only: DL_CP_CSC_DXB1_COUNT=0, DL_CP_CSC_ANY_COUNT=0, AP 5853721210 B, BL 50958440 B
STOCK-READY.md: 42 lines, sha256 4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0
PHOTO-INTAKE.md: 48 lines, sha256 3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb
scripts/pit-parse.py: 6666 B, sha256 d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572
out/Mu-a71-boot-bisect.img: 1517568 B, sha256 c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82
```

HEAD probe is `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (short `e3a889c`),
moved since PHOTOREC51 probe HEAD
`5a3fd42a9b6881da75b1e794daf1f53ade8be223` (short `5a3fd42`) and
DEVSESS53 probe HEAD `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` (short `7fe8a5e`),
STOCKREADY55 probe HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (short `675777a`),
same as PHONEREADY52 probe HEAD
`084b8602c93b7afb3c05d294901737e15c15b150` (short `084b860`) in chain,
prior `23b1aab30056216d645b9d2b0308b74334e4c622` (short `23b1aab`),
`b05a20147283bc93b26ea093abdf3135f4655439` (short `b05a201`),
`31625b10a5c3c1c4945df1c90d28f764ba30c9ce` (short `31625b1`),
`954e2cfba64019f82c70ec0ead31e60fdf25ffc0` (short `954e2cf`),
`c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` (short `c9a00b1`).
git diff vs `e3a889c` worktree, `5a3fd42`, `7fe8a5e`, `675777a`, `084b860`, `23b1aab`, `b05a201`, `31625b1`, `954e2cf`, `c9a00b1`
over `PHONE-READY.md` = empty
(`logs/phase-phoneready53-git.log`, `logs/phase-phoneready53-live.log`).

Live sha/bytes/lines are byte-identical to PHONEREADY52-AUDIT "live facts"
(`651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`, 52 lines, 4724 B, step 7 `:48-52`),
despite HEAD having moved since PHONEREADY52
(`084b8602c93b7afb3c05d294901737e15c15b150`, short `084b860`)
to probe `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (short `e3a889c`).

## Checks

| # | Check | Live evidence | Verdict |
|---|---|---|---|
| S1 | Supply-source token live in PHONE-READY? | `:51` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)` (count 1) + exact `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` (WEBSTOCK2 `.tar.md5` forms; STOCKREADY55 record `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`); `:52` still-absent `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `slot readiness 2/4` + `user download same-package needed`; STOCKREADY55 `RUNBOOK-CURRENT` `STALE: 0` @`675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (short `675777a`) carries same supply tokens, `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`, `42 lines`, `DL_CP_CSC_DXB1_COUNT=0`, `DL_CP_CSC_ANY_COUNT=0` | CURRENT — supply found ≠ on disk; no gate loosening |
| S2 | AP-present token live in PHONE-READY? | `:48` `Exact file on disk now (`AP-PRESENT: YES`)` (count 1; token form as found: `` `AP-PRESENT: YES` ``); `:49` meta name `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`; `:50` `It is present locally now (5853721210 B)`; STOCKREADY55 R5 `BL-PRESENT: YES, AP-PRESENT: YES` + same 5853721210 B AP zip (50958440 B BL); DEVSESS53 row 36 `AP-PRESENT: YES` / `5853721210` live; PHONEREADY52 same `AP-PRESENT: YES` tokens; live Downloads stat this lane AP 5853721210 B / BL 50958440 B, `DL_CP_CSC_DXB1_COUNT=0`, `DL_CP_CSC_ANY_COUNT=0` | CURRENT |
| CAP | Line cap ≤52? | 52 lines (got 52): lines <=52 (got 52), `==52` unchanged. Cap token form `lines <=52 (got 52)` is the audit/harness form, checked in PHONEREADY52-AUDIT + this audit, not a PHONE-READY line (0× verbatim in PHONE-READY live, `logs/phase-phoneready53-live.log`) | CURRENT |
| USER | User steps vs DEVSESS53 unchanged? | `:5` SM-A715F only / battery ≥50%; `:9-13` FD10 photo-first, do-not-reflash; `:17-23` VolDn+Power off, blue SM-A715F Download screen, `adb reboot download` alt; `:24-27` USB data + tell agent "ready", `adb --version`/`heimdall version`, sha `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (1517568 B) else STOP; `:36-40` FULL-screen photo, PHOTO-INTAKE.md form, `(A)/(B)/(C)`; `:46-47` hung VolDn+Power ~10 s — all MATCH DEVSESS53 rows 1-8, 28-33 (verdict `SPEC-CURRENT` @`7fe8a5e2a3f1c98255cf861d20526f6ed666fa51`, short `7fe8a5e`); row 36 context quotes PHONE `:48-50` `AP-PRESENT: YES` / `5853721210` live | CURRENT |
| GATE | BOOT gate / PIT STOP unchanged? | `:29-35` same-session `heimdall print-pit > tmp/phase-flash-pit.txt`, require rc 0 + `--- Entry #`, `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`, `BOOT raw_token=... parsed_int=...`, stated conversion, `Gate: img size must be ≤ BOOT size else STOP — do not flash.`, `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`; `:41-45` STOP rules; `:39` `BOOT upload successful` + no reboot command / phone reboots itself. PIT live state (`size=389`, `mtime_ns=1797012606081462440`, 0 `Entry #`, parser `rc=2` `BOOT-SIZE-NOT-FOUND`, `67108864` web-only, `measured-dump-governs`, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`) still yields STOP-all (live re-stat this lane: `size=389`, 0 `Entry #`, parser not re-run, reads only; DEVSESS53 row 35 same `size=389`/`rc=2` STOP); PHONE `:32` eyeball line is record-for-report only, read with `:30` rc0-requirement and `:33-34` stated-conversion ≤ gate — never a flash GO | CURRENT |
| PHOTO | Photo intake step vs PHOTOREC51? | `:36-40` photograph FULL screen top-to-bottom/no crop, send photo, `Fill PHOTO-INTAKE.md (one form per flash + boot)`, agent transcribes hex verbatim last-line-first, records outcome class `(A)/(B)/(C)` — matches PHOTOREC51 `PHOTO-CURRENT` (PHOTO-INTAKE.md 48 lines, sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`) intake use (§1 `BOOT-SIZE-NOT-FOUND` gate field, §2 `MemoryBaseAddress=`/`Exception at` discriminators recorded by agent, not phone steps); PHOTOREC51 2 MISSING context gaps (fd12 §5 field, standalone `(A1)` §5 label) are PHOTO-INTAKE gaps-not-stale, not PHONE-READY steps | CURRENT |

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

- `scripts/test-phoneready53.py` (stdlib only, `nice -n 10` ≤60s):
  asserts PHONE-READY tokens `SUPPLY-SOURCE-FOUND` (full form,
  count ≥1) + exact CP/CSC/HOME_CSC `.tar.md5` tokens +
  `CP-PRESENT: NO` / `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO`
  / `slot readiness 2/4`, `AP-PRESENT: YES` (form as found
  `` `AP-PRESENT: YES` ``) + meta AP name +
  `5853721210`, stale non-meta AP name + `It is not present
  locally yet` absent, user-step/gate/PIT STOP/photo tokens
  (DEVSESS53/PHOTOREC51 forms above), cap `lines <=52 (got 52)` +
  `==52`, live sha256
  `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`,
  source-audit tokens (PHONEREADY52 `RUNBOOK-CURRENT`
  @`084b8602c93b7afb3c05d294901737e15c15b150` short `084b860`,
  STOCKREADY55 `RUNBOOK-CURRENT` `STALE: 0`
  @`675777aca4a5e95bbbb20a860ea43317ce3c2fcd` short `675777a`,
  PHOTOREC51 `PHOTO-CURRENT`
  @`5a3fd42a9b6881da75b1e794daf1f53ade8be223` short `5a3fd42`
  + PHOTO sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`,
  DEVSESS53 `SPEC-CURRENT`
  @`7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` short `7fe8a5e`,
  PHONEREADY52-chain probe `23b1aab30056216d645b9d2b0308b74334e4c622` short `23b1aab`,
  STOCKSESS53 probe `b05a20147283bc93b26ea093abdf3135f4655439` short `b05a201`,
  PHONEREADY50 probe `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` short `31625b1`,
  STOCKREADY53 probe `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` short `954e2cf`,
  DEVSESS51/PHOTOREC49 probe `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` short `c9a00b1`),
  plus this audit's tokens (incl. probe
  HEAD `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` short `e3a889c`).
  Env `PHONEREADY53_PHONE=<path>` overrides phone path.
- Seed `--seed`: copies PHONE-READY.md to
  `tmp/phase-phoneready53/`, flips `SUPPLY-SOURCE-FOUND` ->
  `SUPPLY-SOURCE-LOST` in the copy, validates copy -> FAIL rc1
  expected; production untouched (sha re-checked in harness);
  scratch self-cleaned every exit.
- Logs: `logs/phase-phoneready53-live.log` (stats/probe),
  `logs/phase-phoneready53-git.log` (git HEAD/status + diffs),
  `logs/phase-phoneready53-harness.log` (PASS rc0),
  `logs/phase-phoneready53-seed.log` (FAIL rc1 expected),
  post-cleanup reruns `logs/phase-phoneready53-harness-postclean.log`
  / `logs/phase-phoneready53-seed-postclean.log`, and
  `logs/phase-phoneready53-cleanup.log` (scratch absent verified).

Deliverables only: `PHONEREADY53-AUDIT.md` (this file),
`scripts/test-phoneready53.py`, `logs/phase-phoneready53-*.log`.
No other doc edited; PHONE-READY.md untouched.
