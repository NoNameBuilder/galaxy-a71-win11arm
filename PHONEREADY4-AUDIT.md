# PHONEREADY4-AUDIT — PHONE-READY.md re-validated (static only, no doc edits)

Lane PHONEREADY4. Static only: NO doc edits (PHONE-READY.md untouched),
NO device ops, NO builds, NO emulation/QEMU ever. Python reads only
(`nice -n 10`, ≤60s per run); git read-only. Scratch ONLY
`tmp/phase-phoneready4/` (seed copy, self-cleaned, verified absent).
Logs `logs/phase-phoneready4-*.log`. Harness `scripts/test-phoneready4.py`.
Deliverables only: this audit, `scripts/test-phoneready4.py`,
`logs/phase-phoneready4-*.log`.

Sources read live: `PHONE-READY.md` live (52 lines, GUIDE44
`:48-52` S1/S2 fold), `PHONEREADY3-AUDIT.md` (`RUNBOOK-CURRENT`),
`PHOTOREC3-AUDIT.md` (`PHOTO-CURRENT`), `PITGATE2-AUDIT.md`
(STOP rc2), `DEVSESS4-AUDIT.md` (`SPEC-CURRENT`), plus
`GUIDE44-AUDIT.md` cap/sha forms quoted below.

## Verdict in one line

RUNBOOK-CURRENT — no STALE token found. S1 supply-source-found and
S2 AP-present tokens are live in PHONE-READY `:48-52` exactly as
GUIDE44 folded them, cap kept (lines <=52 (got 52)), and the
user-step / BOOT-gate lines `:1-47` still match DEVSESS4
`SPEC-CURRENT` and PITGATE2 STOP-rc2 wording. STALE list: empty.

## Live facts (measured this lane)

```text
HEAD (git rev-parse, read-only): 6fddf1ff67c655cfd2b5851734c6d0db7f347e01
PHONE-READY.md: 52 lines, 4724 B, sha256 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe
git status/diff for PHONE-READY.md: clean, 0 B diff vs HEAD
```

Live sha/bytes/lines are byte-identical to GUIDE44-AUDIT "after"
(`651c755c…fa90ebe`, 52 lines, 4724 B, step 7 `:48-52`) and to
PHONEREADY3-AUDIT measured live value, despite HEAD having moved
since PHONEREADY3 (`7c05f151…`) and DEVSESS4 (`99f10af5…`).

## Checks

| # | Check | Live evidence | Verdict |
|---|---|---|---|
| S1 | Supply-source token live in PHONE-READY? | `:51` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)` (count 1) + exact `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` (WEBSTOCK2 §1 S2 `.tar.md5` forms; verdict `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`); `:52` still-absent `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `slot readiness 2/4` (STOCKZIP1 §4) + `user download same-package needed` | CURRENT — supply found ≠ on disk; no gate loosening |
| S2 | AP-present token live in PHONE-READY? | `:48` `Exact file on disk now (\`AP-PRESENT: YES\`)` (count 1); `:49` meta name `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`; `:50` `It is present locally now (5853721210 B)` (STOCKZIP1 §1/§4 AP zip size + `AP-PRESENT: YES`) | CURRENT |
| CAP | Line cap ≤52? | 52 lines (got 52): lines <=52 (got 52), `==52` unchanged (GUIDE44 replaced `:48-52` 5-for-5 in place). Cap token form `lines <=52 (got 52)` is the GUIDE44/PHONEREADY3 audit/harness form, checked in GUIDE44-AUDIT + this audit, not a PHONE-READY line | CURRENT |
| USER | User steps vs DEVSESS4 unchanged? | `:5` SM-A715F only / battery ≥50%; `:9-13` FD10 photo-first, do-not-reflash; `:17-23` VolDn+Power off, blue SM-A715F Download screen, `adb reboot download` alt; `:24-27` USB data + tell agent "ready", `adb --version`/`heimdall version`, sha `c4ff708b…cd5c82` (1517568 B) else STOP; `:36-40` FULL-screen photo, PHOTO-INTAKE form, `(A)/(B)/(C)`; `:46-47` hung VolDn+Power ~10 s — all MATCH DEVSESS4 rows 1-8, 28-33 (verdict `SPEC-CURRENT` @`99f10af58291a209d548079b0be723a8c8e86e9a`); row 36 context quotes PHONE `:48-52` `AP-PRESENT: YES` / `SUPPLY-SOURCE-FOUND` / still-absent tokens live | CURRENT |
| GATE | BOOT gate vs PITGATE2 (STOP rc2) unchanged? | `:29-35` same-session `heimdall print-pit > tmp/phase-flash-pit.txt`, require rc 0 + `--- Entry #`, `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`, `BOOT raw_token=... parsed_int=...`, stated conversion, `Gate: img size must be ≤ BOOT size else STOP — do not flash.`, `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`; `:41-45` STOP rules; `:39` `BOOT upload successful` + no reboot command / phone reboots itself. PITGATE2 live state (`size=389`, parser `rc=2` `BOOT-SIZE-NOT-FOUND`) still yields STOP-all; PHONE `:32` eyeball line is record-for-report only, read with `:30` rc0-requirement and `:33-34` stated-conversion ≤ gate (DEVSESS4 row 34 composite MATCH) — never a flash GO | CURRENT |
| PHOTO | Photo intake step vs PHOTOREC3? | `:36-40` photograph FULL screen top-to-bottom/no crop, send photo, `Fill PHOTO-INTAKE.md (one form per flash + boot)`, agent transcribes hex verbatim last-line-first, records outcome class `(A)/(B)/(C)` — matches PHOTOREC3 `PHOTO-CURRENT` intake use (`BOOT-SIZE-NOT-FOUND` §1 gate field, `MemoryBaseAddress=`/`Exception at` §2 discriminators recorded by agent, not phone steps) | CURRENT |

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

- `scripts/test-phoneready4.py` (stdlib only, `nice -n 10` ≤60s):
  asserts PHONE-READY tokens `SUPPLY-SOURCE-FOUND` (full form,
  count ≥1) + exact CP/CSC/HOME_CSC `.tar.md5` tokens +
  `CP-PRESENT: NO` / `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO`
  / `slot readiness 2/4`, `AP-PRESENT: YES` + meta AP name +
  `5853721210`, stale non-meta AP name + `It is not present
  locally yet` absent, user-step/gate tokens (DEVSESS4/PITGATE2
  forms above), cap `lines <=52 (got 52)` + `==52`, live
  sha256 `651c755c…`, source-audit tokens (WEBSTOCK2 supply
  verdict, STOCKZIP1 present/absent tokens, PITGATE2 `size=389`
  / `rc=2` / `BOOT-SIZE-NOT-FOUND`, DEVSESS4 `SPEC-CURRENT`
  @`99f10af5…`, PHOTOREC3 `PHOTO-CURRENT`, PHONEREADY3
  `RUNBOOK-CURRENT`, GUIDE44 cap/sha tokens), plus this
  audit's tokens. Env `PHONEREADY4_PHONE=<path>` overrides
  phone path.
- Seed `--seed`: copies PHONE-READY.md to
  `tmp/phase-phoneready4/`, flips `SUPPLY-SOURCE-FOUND` ->
  `SUPPLY-SOURCE-LOST` in the copy, validates copy -> FAIL rc1
  expected; production untouched (sha re-checked in harness);
  scratch self-cleaned every exit.
- Logs: `logs/phase-phoneready4-live.log` (git HEAD/status +
  stats/probe), `logs/phase-phoneready4-harness.log` (PASS rc0),
  `logs/phase-phoneready4-seed.log` (FAIL rc1 expected),
  post-cleanup reruns `logs/phase-phoneready4-harness-postclean.log`
  / `logs/phase-phoneready4-seed-postclean.log`, and
  `logs/phase-phoneready4-cleanup.log` (scratch absent verified).

Deliverables only: `PHONEREADY4-AUDIT.md` (this file),
`scripts/test-phoneready4.py`, `logs/phase-phoneready4-*.log`.
No other doc edited; PHONE-READY.md untouched.
