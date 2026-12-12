# PHONEREADY21-AUDIT — PHONE-READY.md re-validated (static only, no doc edits)

Lane PHONEREADY21. Static only: NO doc edits (PHONE-READY.md untouched),
NO device ops, NO builds, NO emulation/QEMU ever. Python reads only
(`nice -n 10`, ≤60s per run); git read-only. Scratch ONLY
`tmp/phase-phoneready21/` (seed copy, self-cleaned, verified absent).
Logs `logs/phase-phoneready21-*.log`. Harness `scripts/test-phoneready21.py`.
Deliverables only: this audit, `scripts/test-phoneready21.py`,
`logs/phase-phoneready21-*.log`.

Sources read live: `PHONE-READY.md` live (52 lines GUIDE44),
`PHONEREADY20-AUDIT.md` (`RUNBOOK-CURRENT` @`67566c6d297be3c4ddb700d1294692d533bcf411`, short `67566c6`),
`PHOTOREC19-AUDIT.md` (`PHOTO-CURRENT`),
`PITGATE19-AUDIT.md` (STOP rc2), `DEVSESS21-AUDIT.md`
(`SPEC-CURRENT` @`329b31ec857478b29510eb0e336f76d547dc5f0b`, short `329b31e`).

## Verdict in one line

RUNBOOK-CURRENT — no STALE token found. S1 supply-source-found and
S2 AP-present tokens are live in PHONE-READY `:48-52` exactly as
GUIDE44 folded them, cap kept (lines <=52 (got 52)), and the
user-step / BOOT-gate lines `:1-47` still match DEVSESS21
`SPEC-CURRENT` @`329b31ec857478b29510eb0e336f76d547dc5f0b` (short `329b31e`)
and PITGATE19 STOP-rc2 wording. STALE list: empty.

## Live facts (measured this lane)

```text
HEAD (git rev-parse, read-only): 3a13fea440d8c50295ae8aafbf9112c0821d7a5f
HEAD short: 3a13fea
PHONE-READY.md: 52 lines, 4724 B, sha256 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe
git status PHONE-READY.md: clean (no porcelain line for it; sibling audits untracked ??, pre-existing)
PIT dump (stat only, parser not re-run): size=389 mtime_ns=1797012606081462440 Entry#=0
```

Live sha/bytes/lines are byte-identical to GUIDE44-AUDIT "after"
(`651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`, 52 lines, 4724 B, step 7 `:48-52`), to
PHONEREADY20-AUDIT measured live value, despite HEAD having moved
since PHONEREADY20 (`67566c6d297be3c4ddb700d1294692d533bcf411`, short `67566c6`)
to `3a13fea440d8c50295ae8aafbf9112c0821d7a5f` (short `3a13fea`).
Git diff over `PHONE-READY.md` from `67566c6d297be3c4ddb700d1294692d533bcf411`
(PHONEREADY20/DEVSESS20 HEAD, short `67566c6`),
`329b31ec857478b29510eb0e336f76d547dc5f0b` (DEVSESS21/PITGATE19 HEAD, short `329b31e`),
and `977939417929662d845c80a97eacc12ce922d913` (PHONEREADY19 HEAD, short `9779394`)
to HEAD `3a13fea440d8c50295ae8aafbf9112c0821d7a5f` (short `3a13fea`) = empty (live log `logs/phase-phoneready21-live.log`).

## Checks

| # | Check | Live evidence | Verdict |
|---|---|---|---|
| S1 | Supply-source token live in PHONE-READY? | `:51` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)` (count 1) + exact `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` (WEBSTOCK2 §1 S2 `.tar.md5` forms; verdict `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`); `:52` still-absent `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `slot readiness 2/4` (STOCKZIP1 §4) + `user download same-package needed` | CURRENT — supply found ≠ on disk; no gate loosening |
| S2 | AP-present token live in PHONE-READY? | `:48` `Exact file on disk now (`AP-PRESENT: YES`)` (count 1); `:49` meta name `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`; `:50` `It is present locally now (5853721210 B)` (STOCKZIP1 §1/§4 AP zip size + `AP-PRESENT: YES`) | CURRENT |
| CAP | Line cap ≤52? | 52 lines (got 52): lines <=52 (got 52), `==52` unchanged (GUIDE44 replaced `:48-52` 5-for-5 in place). Cap token form `lines <=52 (got 52)` is the GUIDE44/PHONEREADY20 audit/harness form, checked in GUIDE44-AUDIT + PHONEREADY20-AUDIT + this audit, not a PHONE-READY line (0× verbatim in PHONE-READY live, `logs/phase-phoneready21-live.log`) | CURRENT |
| USER | User steps vs DEVSESS21 unchanged? | `:5` SM-A715F only / battery ≥50%; `:9-13` FD10 photo-first, do-not-reflash; `:17-23` VolDn+Power off, blue SM-A715F Download screen, `adb reboot download` alt; `:24-27` USB data + tell agent "ready", `adb --version`/`heimdall version`, sha `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (1517568 B) else STOP; `:36-40` FULL-screen photo, PHOTO-INTAKE form, `(A)/(B)/(C)`; `:46-47` hung VolDn+Power ~10 s — all MATCH DEVSESS21 rows 1-8, 28-33 (verdict `SPEC-CURRENT` @`329b31ec857478b29510eb0e336f76d547dc5f0b`, short `329b31e`); row 36 context quotes PHONE `:48-50` `AP-PRESENT: YES` / `5853721210` live, ruled `RUNBOOK-CURRENT` in PHONEREADY20 | CURRENT |
| GATE | BOOT gate vs PITGATE19 (STOP rc2) unchanged? | `:29-35` same-session `heimdall print-pit > tmp/phase-flash-pit.txt`, require rc 0 + `--- Entry #`, `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`, `BOOT raw_token=... parsed_int=...`, stated conversion, `Gate: img size must be ≤ BOOT size else STOP — do not flash.`, `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`; `:41-45` STOP rules; `:39` `BOOT upload successful` + no reboot command / phone reboots itself. PITGATE19 live state (`size=389`, `mtime_ns=1797012606081462440`, parser `rc=2` `BOOT-SIZE-NOT-FOUND`, `67108864` web-only, `measured-dump-governs`, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`) still yields STOP-all (live re-stat this lane: `size=389`, 0 `Entry #`, parser not re-run, reads only; PITGATE19 same `size=389`/`rc=2` STOP); PHONE `:32` eyeball line is record-for-report only, read with `:30` rc0-requirement and `:33-34` stated-conversion ≤ gate (DEVSESS21 row 34 composite MATCH) — never a flash GO | CURRENT |
| PHOTO | Photo intake step vs PHOTOREC19? | `:36-40` photograph FULL screen top-to-bottom/no crop, send photo, `Fill PHOTO-INTAKE.md (one form per flash + boot)`, agent transcribes hex verbatim last-line-first, records outcome class `(A)/(B)/(C)` — matches PHOTOREC19 `PHOTO-CURRENT` (PHOTO-INTAKE 48 lines, sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`) intake use (`BOOT-SIZE-NOT-FOUND` §1 gate field, `MemoryBaseAddress=`/`Exception at` §2 discriminators recorded by agent, not phone steps); PHOTOREC19 2 MISSING context gaps (fd12 §5 field, standalone `(A1)` §5 label) are PHOTO-INTAKE gaps-not-stale, not PHONE-READY steps | CURRENT |

## STALE search (verbatim, absent = not stale)

| Stale candidate (verbatim) | In PHONE-READY live? |
|---|---|
| `It is not present locally yet` | NO — count 0, absent (replaced by `It is present locally now (5853721210 B)`) |
| `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` (non-meta AP name) | NO — count 0, absent (only `_meta_OS13` form present) |
| `SUPPLY-SOURCE-FOUND` absent / supply tokens missing (pre-GUIDE44 S1) | NO — count 1, full form at `:51` |
| Lines > 52 | NO — 52 (got 52) |
| Gate loosening (BOOT `≤` gate / STOP lines removed) | NO — `:34,:42` ≤ STOP lines intact |

No STALE verbatim token to list. Verdict is RUNBOOK-CURRENT,
not RUNBOOK-STALE.

## Harness / seed / cleanup

- `scripts/test-phoneready21.py` (stdlib only, `nice -n 10` ≤60s):
  asserts PHONE-READY tokens `SUPPLY-SOURCE-FOUND` (full form,
  count ≥1) + exact CP/CSC/HOME_CSC `.tar.md5` tokens +
  `CP-PRESENT: NO` / `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO`
  / `slot readiness 2/4`, `AP-PRESENT: YES` + meta AP name +
  `5853721210`, stale non-meta AP name + `It is not present
  locally yet` absent, user-step/gate tokens (DEVSESS21/PITGATE19
  forms above), cap `lines <=52 (got 52)` + `==52`, live
  sha256 `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`,
  source-audit tokens (PHONEREADY20 `RUNBOOK-CURRENT`
  @`67566c6d297be3c4ddb700d1294692d533bcf411` short `67566c6`,
  PHOTOREC19 `PHOTO-CURRENT`
  @`329b31ec857478b29510eb0e336f76d547dc5f0b` short `329b31e`
  + PHOTO sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`,
  PITGATE19 `size=389` / `rc=2` / `BOOT-SIZE-NOT-FOUND` /
  `67108864` / `measured-dump-governs` /
  `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` /
  `mtime_ns=1797012606081462440` /
  `329b31ec857478b29510eb0e336f76d547dc5f0b` short `329b31e`,
  DEVSESS21 `SPEC-CURRENT`
  @`329b31ec857478b29510eb0e336f76d547dc5f0b` short `329b31e`,
  `67566c6d297be3c4ddb700d1294692d533bcf411` short `67566c6`,
  `977939417929662d845c80a97eacc12ce922d913` short `9779394`,
  GUIDE44 cap/sha tokens), plus this audit's tokens (incl. live
  HEAD `3a13fea440d8c50295ae8aafbf9112c0821d7a5f` short `3a13fea`).
  Env `PHONEREADY21_PHONE=<path>` overrides phone path.
- Seed `--seed`: copies PHONE-READY.md to
  `tmp/phase-phoneready21/`, flips `SUPPLY-SOURCE-FOUND` ->
  `SUPPLY-SOURCE-LOST` in the copy, validates copy -> FAIL rc1
  expected; production untouched (sha re-checked in harness);
  scratch self-cleaned every exit.
- Logs: `logs/phase-phoneready21-live.log` (git HEAD/status +
  stats/probe), `logs/phase-phoneready21-harness.log` (PASS rc0),
  `logs/phase-phoneready21-seed.log` (FAIL rc1 expected),
  post-cleanup reruns `logs/phase-phoneready21-harness-postclean.log`
  / `logs/phase-phoneready21-seed-postclean.log`, and
  `logs/phase-phoneready21-cleanup.log` (scratch absent verified).

Deliverables only: `PHONEREADY21-AUDIT.md` (this file),
`scripts/test-phoneready21.py`, `logs/phase-phoneready21-*.log`.
No other doc edited; PHONE-READY.md untouched.
