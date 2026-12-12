# PHONEREADY8-AUDIT — PHONE-READY.md re-validated (static only, no doc edits)

Lane PHONEREADY8. Static only: NO doc edits (PHONE-READY.md untouched),
NO device ops, NO builds, NO emulation/QEMU ever. Python reads only
(`nice -n 10`, ≤60s per run); git read-only. Scratch ONLY
`tmp/phase-phoneready8/` (seed copy, self-cleaned, verified absent).
Logs `logs/phase-phoneready8-*.log`. Harness `scripts/test-phoneready8.py`.
Deliverables only: this audit, `scripts/test-phoneready8.py`,
`logs/phase-phoneready8-*.log`.

Sources read live: `PHONE-READY.md` live (52 lines, GUIDE44
`:48-52` S1/S2 fold), `PHONEREADY7-AUDIT.md` (`RUNBOOK-CURRENT`
@`1012d9218b5cd65384d8b5bf00e735eff4133cba`, short `1012d92`),
`PHOTOREC6-AUDIT.md` (`PHOTO-CURRENT`),
`PITGATE6-AUDIT.md` (STOP rc2), `DEVSESS8-AUDIT.md`
(`SPEC-CURRENT` @`5697ab052c771dddb8291590d781476292344283`,
short `5697ab0`), plus `GUIDE44-AUDIT.md` cap/sha forms quoted below.

## Verdict in one line

RUNBOOK-CURRENT — no STALE token found. S1 supply-source-found and
S2 AP-present tokens are live in PHONE-READY `:48-52` exactly as
GUIDE44 folded them, cap kept (lines <=52 (got 52)), and the
user-step / BOOT-gate lines `:1-47` still match DEVSESS8
`SPEC-CURRENT` @`5697ab0` and PITGATE6 STOP-rc2 wording. STALE list:
empty.

## Live facts (measured this lane)

```text
HEAD (git rev-parse, read-only): c0e2c639188cbcc371b5e4228f37469c50739356
HEAD short: c0e2c63
PHONE-READY.md: 52 lines, 4724 B, sha256 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe
git status/diff for PHONE-READY.md: clean, 0 B diff vs HEAD
```

Live sha/bytes/lines are byte-identical to GUIDE44-AUDIT "after"
(`651c755c…fa90ebe`, 52 lines, 4724 B, step 7 `:48-52`) and to
PHONEREADY7-AUDIT measured live value, despite HEAD having moved
since PHONEREADY7 (`1012d9218b5cd65384d8b5bf00e735eff4133cba`)
and DEVSESS8 (`5697ab052c771dddb8291590d781476292344283`).
Git diff over `PHONE-READY.md` from `1012d92` (PHONEREADY7 HEAD)
and `5697ab0` (DEVSESS8 HEAD) to HEAD `c0e2c63` = empty (live log).

## Checks

| # | Check | Live evidence | Verdict |
|---|---|---|---|
| S1 | Supply-source token live in PHONE-READY? | `:51` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)` (count 1) + exact `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` (WEBSTOCK2 §1 S2 `.tar.md5` forms; verdict `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`); `:52` still-absent `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `slot readiness 2/4` (STOCKZIP1 §4) + `user download same-package needed` | CURRENT — supply found ≠ on disk; no gate loosening |
| S2 | AP-present token live in PHONE-READY? | `:48` `Exact file on disk now (\`AP-PRESENT: YES\`)` (count 1); `:49` meta name `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`; `:50` `It is present locally now (5853721210 B)` (STOCKZIP1 §1/§4 AP zip size + `AP-PRESENT: YES`); DEVSESS8 row 36 quotes same `:48-51` tokens | CURRENT |
| CAP | Line cap ≤52? | 52 lines (got 52): lines <=52 (got 52), `==52` unchanged (GUIDE44 replaced `:48-52` 5-for-5 in place). Cap token form `lines <=52 (got 52)` is the GUIDE44/PHONEREADY7 audit/harness form, checked in GUIDE44-AUDIT + PHONEREADY7-AUDIT + this audit, not a PHONE-READY line | CURRENT |
| USER | User steps vs DEVSESS8 unchanged? | `:5` SM-A715F only / battery ≥50%; `:9-13` FD10 photo-first, do-not-reflash; `:17-23` VolDn+Power off, blue SM-A715F Download screen, `adb reboot download` alt; `:24-27` USB data + tell agent "ready", `adb --version`/`heimdall version`, sha `c4ff708b…cd5c82` (1517568 B) else STOP; `:36-40` FULL-screen photo, PHOTO-INTAKE form, `(A)/(B)/(C)`; `:46-47` hung VolDn+Power ~10 s — all MATCH DEVSESS8 rows 1-8, 28-33, 36 (verdict `SPEC-CURRENT` @`5697ab052c771dddb8291590d781476292344283`, short `5697ab0`); row 36 context quotes PHONE `:48-52` `AP-PRESENT: YES` / `SUPPLY-SOURCE-FOUND` / still-absent tokens live, ruled `RUNBOOK-CURRENT` in PHONEREADY7 | CURRENT |
| GATE | BOOT gate vs PITGATE6 (STOP rc2) unchanged? | `:29-35` same-session `heimdall print-pit > tmp/phase-flash-pit.txt`, require rc 0 + `--- Entry #`, `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`, `BOOT raw_token=... parsed_int=...`, stated conversion, `Gate: img size must be ≤ BOOT size else STOP — do not flash.`, `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`; `:41-45` STOP rules; `:39` `BOOT upload successful` + no reboot command / phone reboots itself. PITGATE6 live state (`size=389`, parser `rc=2` `BOOT-SIZE-NOT-FOUND`, `67108864` web-only, `measured-dump-governs`) still yields STOP-all; PHONE `:32` eyeball line is record-for-report only, read with `:30` rc0-requirement and `:33-34` stated-conversion ≤ gate (DEVSESS8 row 34 composite MATCH) — never a flash GO | CURRENT |
| PHOTO | Photo intake step vs PHOTOREC6? | `:36-40` photograph FULL screen top-to-bottom/no crop, send photo, `Fill PHOTO-INTAKE.md (one form per flash + boot)`, agent transcribes hex verbatim last-line-first, records outcome class `(A)/(B)/(C)` — matches PHOTOREC6 `PHOTO-CURRENT` intake use (`BOOT-SIZE-NOT-FOUND` §1 gate field, `MemoryBaseAddress=`/`Exception at` §2 discriminators recorded by agent, not phone steps); PHOTOREC6 2 MISSING context gaps (fd12 §5 field, standalone `(A1)` §5 label) are PHOTO-INTAKE gaps-not-stale, not PHONE-READY steps | CURRENT |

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

- `scripts/test-phoneready8.py` (stdlib only, `nice -n 10` ≤60s):
  asserts PHONE-READY tokens `SUPPLY-SOURCE-FOUND` (full form,
  count ≥1) + exact CP/CSC/HOME_CSC `.tar.md5` tokens +
  `CP-PRESENT: NO` / `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO`
  / `slot readiness 2/4`, `AP-PRESENT: YES` + meta AP name +
  `5853721210`, stale non-meta AP name + `It is not present
  locally yet` absent, user-step/gate tokens (DEVSESS8/PITGATE6
  forms above), cap `lines <=52 (got 52)` + `==52`, live
  sha256 `651c755c…`, source-audit tokens (PHONEREADY7
  `RUNBOOK-CURRENT` @`1012d92`, PHOTOREC6 `PHOTO-CURRENT`,
  PITGATE6 `size=389` / `rc=2` / `BOOT-SIZE-NOT-FOUND` / `67108864`
  / `measured-dump-governs`, DEVSESS8 `SPEC-CURRENT`
  @`5697ab052c771dddb8291590d781476292344283` short `5697ab0`,
  GUIDE44 cap/sha tokens), plus this audit's tokens (incl. live
  HEAD `c0e2c639188cbcc371b5e4228f37469c50739356` short `c0e2c63`).
  Env `PHONEREADY8_PHONE=<path>` overrides phone path.
- Seed `--seed`: copies PHONE-READY.md to
  `tmp/phase-phoneready8/`, flips `SUPPLY-SOURCE-FOUND` ->
  `SUPPLY-SOURCE-LOST` in the copy, validates copy -> FAIL rc1
  expected; production untouched (sha re-checked in harness);
  scratch self-cleaned every exit.
- Logs: `logs/phase-phoneready8-live.log` (git HEAD/status +
  stats/probe), `logs/phase-phoneready8-harness.log` (PASS rc0),
  `logs/phase-phoneready8-seed.log` (FAIL rc1 expected),
  post-cleanup reruns `logs/phase-phoneready8-harness-postclean.log`
  / `logs/phase-phoneready8-seed-postclean.log`, and
  `logs/phase-phoneready8-cleanup.log` (scratch absent verified).

Deliverables only: `PHONEREADY8-AUDIT.md` (this file),
`scripts/test-phoneready8.py`, `logs/phase-phoneready8-*.log`.
No other doc edited; PHONE-READY.md untouched.
