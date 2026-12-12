# PHONEREADY30-AUDIT — PHONE-READY.md re-validated (static only, no doc edits)

Lane PHONEREADY30. Static only: NO doc edits (PHONE-READY.md untouched),
NO device ops, NO builds, NO emulation/QEMU ever. Python reads only
(`nice -n 10`, ≤60s per run); git read-only. Scratch ONLY
`tmp/phase-phoneready30/` (seed copy, self-cleaned, verified absent).
Logs `logs/phase-phoneready30-*.log`. Harness `scripts/test-phoneready30.py`.
Deliverables only: this audit, `scripts/test-phoneready30.py`,
`logs/phase-phoneready30-*.log`.

Sources read live: `PHONE-READY.md` live (52 lines),
`PHONEREADY29-AUDIT.md` (`RUNBOOK-CURRENT`
@`9a483dfe1cec786fc26dc355e25907ff7e03d99b`, short `9a483df`),
`STOCKREADY32-AUDIT.md` (`RUNBOOK-CURRENT`, `STALE: 0`
@`67187280a58b5349dda8b4e67b6e7c73b024ab10`, short `6718728`),
`PHOTOREC28-AUDIT.md` (`PHOTO-CURRENT` @ probe HEAD
`abaa5edc9a314386a75e4422dfe3fca5ed8b737c`, short `abaa5ed`; subject
`DEVSESS30` @`0c07af97866a1133a8acaa23a5c8ae37c56579ac`, short `0c07af9`),
`DEVSESS30-AUDIT.md` (`SPEC-CURRENT`
@`0c07af97866a1133a8acaa23a5c8ae37c56579ac`, short `0c07af9`).

## Verdict in one line

RUNBOOK-CURRENT — no STALE token found. S1 supply-source-found and
S2 AP-present tokens are live in PHONE-READY `:48-52` exactly as
GUIDE44 folded them, cap kept (lines <=52 (got 52)), and the
user-step / BOOT-gate / photo lines `:1-47` still match DEVSESS30
`SPEC-CURRENT` @`0c07af97866a1133a8acaa23a5c8ae37c56579ac` (short `0c07af9`)
and PHOTOREC28 `PHOTO-CURRENT`. STALE list: empty. Not RUNBOOK-STALE.

## Live facts (measured this lane)

```text
HEAD (git rev-parse, read-only): abaa5edc9a314386a75e4422dfe3fca5ed8b737c
HEAD short: abaa5ed
PHONE-READY.md: 52 lines, 4724 B, sha256 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe
git status PHONE-READY.md: clean (no porcelain line for it)
PIT dump (stat only, parser not re-run): size=389 mtime_ns=1797012606081462440 Entry#=0
```

HEAD moved since PHONEREADY29 `9a483dfe1cec786fc26dc355e25907ff7e03d99b`
(short `9a483df`) through STOCKREADY32 `67187280a58b5349dda8b4e67b6e7c73b024ab10`
(short `6718728`), DEVSESS30 subject
`0c07af97866a1133a8acaa23a5c8ae37c56579ac` (short `0c07af9`), and
PHOTOREC28 probe `abaa5edc9a314386a75e4422dfe3fca5ed8b737c` (short `abaa5ed`)
to `abaa5edc9a314386a75e4422dfe3fca5ed8b737c` (short `abaa5ed`), with no
PHONE-READY change; git diff `9a483df..HEAD`, `6718728..HEAD`,
`0c07af9..HEAD`, `b0ba53a..HEAD`, `ec580bf..HEAD`,
`74dc6b1..HEAD`, `e4a8442..HEAD`, `ef72667..HEAD`, `2a64f82..HEAD`,
`15978e1..HEAD`, and `48d6104..HEAD` over `PHONE-READY.md` = empty
(`logs/phase-phoneready30-git.log`, `logs/phase-phoneready30-live.log`).
Retained prior heads: `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f` / `b0ba53a`,
`ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` / `ec580bf`,
`74dc6b17baab25dfb168ef098eaaa00c2b8c5807` / `74dc6b1`,
`e4a84422b318396791844ca5145c050a64f6d06d` / `e4a8442`,
`ef72667ca6c1926331402b69b3ece30be2c56a0f` / `ef72667`,
`2a64f82874cc876a5285328833c4f2f6d7e3f73a` / `2a64f82`,
`15978e1ad645d28ea456b66d77dfd1746214739e` / `15978e1`,
`48d610439d81755b8c3f5e5fc09e04e59b72aecb` / `48d6104`.

Live sha/bytes/lines are byte-identical to PHONEREADY29-AUDIT "live facts"
(`651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`, 52 lines, 4724 B, step 7 `:48-52`),
despite HEAD having moved since PHONEREADY29
(`9a483dfe1cec786fc26dc355e25907ff7e03d99b`, short `9a483df`)
to `abaa5edc9a314386a75e4422dfe3fca5ed8b737c` (short `abaa5ed`).

## Checks

| # | Check | Live evidence | Verdict |
|---|---|---|---|
| S1 | Supply-source token live in PHONE-READY? | `:51` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)` (count 1) + exact `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` (WEBSTOCK2 §1 S2 `.tar.md5` forms; verdict `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`); `:52` still-absent `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `slot readiness 2/4` (STOCKZIP1 §4) + `user download same-package needed`; STOCKREADY32 `RUNBOOK-CURRENT` `STALE: 0` @`67187280a58b5349dda8b4e67b6e7c73b024ab10` (short `6718728`) carries same L40 supply tokens, `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`, `42 lines` | CURRENT — supply found ≠ on disk; no gate loosening |
| S2 | AP-present token live in PHONE-READY? | `:48` `Exact file on disk now (`AP-PRESENT: YES`)` (count 1; token form as found: `` `AP-PRESENT: YES` ``); `:49` meta name `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`; `:50` `It is present locally now (5853721210 B)` (STOCKZIP1 §1/§4 AP zip size + `AP-PRESENT: YES`); STOCKREADY32 R5 `BL-PRESENT: YES, AP-PRESENT: YES` + same 5853721210 B AP zip; DEVSESS30 row 36 `AP-PRESENT: YES` / `5853721210` live | CURRENT |
| CAP | Line cap ≤52? | 52 lines (got 52): lines <=52 (got 52), `==52` unchanged (GUIDE44 replaced `:48-52` 5-for-5 in place). Cap token form `lines <=52 (got 52)` is the GUIDE44/PHONEREADY29 audit/harness form, checked in GUIDE44-AUDIT + PHONEREADY29-AUDIT + this audit, not a PHONE-READY line (0× verbatim in PHONE-READY live, `logs/phase-phoneready30-live.log`) | CURRENT |
| USER | User steps vs DEVSESS30 unchanged? | `:5` SM-A715F only / battery ≥50%; `:9-13` FD10 photo-first, do-not-reflash; `:17-23` VolDn+Power off, blue SM-A715F Download screen, `adb reboot download` alt; `:24-27` USB data + tell agent "ready", `adb --version`/`heimdall version`, sha `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (1517568 B) else STOP; `:36-40` FULL-screen photo, PHOTO-INTAKE form, `(A)/(B)/(C)`; `:46-47` hung VolDn+Power ~10 s — all MATCH DEVSESS30 rows 1-8, 28-33 (verdict `SPEC-CURRENT` @`0c07af97866a1133a8acaa23a5c8ae37c56579ac`, short `0c07af9`); row 36 context quotes PHONE `:48-50` `AP-PRESENT: YES` / `5853721210` live, ruled `RUNBOOK-CURRENT` in PHONEREADY29 | CURRENT |
| GATE | BOOT gate / PIT STOP unchanged? | `:29-35` same-session `heimdall print-pit > tmp/phase-flash-pit.txt`, require rc 0 + `--- Entry #`, `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`, `BOOT raw_token=... parsed_int=...`, stated conversion, `Gate: img size must be ≤ BOOT size else STOP — do not flash.`, `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`; `:41-45` STOP rules; `:39` `BOOT upload successful` + no reboot command / phone reboots itself. PIT live state (`size=389`, `mtime_ns=1797012606081462440`, 0 `Entry #`, parser `rc=2` `BOOT-SIZE-NOT-FOUND`, `67108864` web-only, `measured-dump-governs`, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`) still yields STOP-all (live re-stat this lane: `size=389`, 0 `Entry #`, parser not re-run, reads only; DEVSESS30 row 35 same `size=389`/`rc=2` STOP); PHONE `:32` eyeball line is record-for-report only, read with `:30` rc0-requirement and `:33-34` stated-conversion ≤ gate (DEVSESS30 row 34 composite MATCH) — never a flash GO | CURRENT |
| PHOTO | Photo intake step vs PHOTOREC28? | `:36-40` photograph FULL screen top-to-bottom/no crop, send photo, `Fill PHOTO-INTAKE.md (one form per flash + boot)`, agent transcribes hex verbatim last-line-first, records outcome class `(A)/(B)/(C)` — matches PHOTOREC28 `PHOTO-CURRENT` (PHOTO-INTAKE 48 lines, sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`) intake use (`BOOT-SIZE-NOT-FOUND` §1 gate field, `MemoryBaseAddress=`/`Exception at` §2 discriminators recorded by agent, not phone steps); PHOTOREC28 2 MISSING context gaps (fd12 §5 field, standalone `(A1)` §5 label) are PHOTO-INTAKE gaps-not-stale, not PHONE-READY steps | CURRENT |

## STALE search (verbatim, absent = not stale)

| Stale candidate (verbatim) | In PHONE-READY live? |
|---|---|
| `It is not present locally yet` | NO — count 0, absent (replaced by `It is present locally now (5853721210 B)`) |
| `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` (non-meta AP name) | NO — count 0, absent (only `_meta_OS13` form present) |
| `SUPPLY-SOURCE-FOUND` absent / supply tokens missing (pre-GUIDE44 S1) | NO — count 1, full form at `:51` |
| Lines > 52 | NO — 52 (got 52) |
| Gate loosening (BOOT `≤` gate / STOP lines removed) | NO — `:34,:42` ≤ STOP lines intact |

No STALE verbatim token to list. Verdict is RUNBOOK-CURRENT,
not RUNBOOK-STALE. STALE list: empty.

## Harness / seed / cleanup

- `scripts/test-phoneready30.py` (stdlib only, `nice -n 10` ≤60s):
  asserts PHONE-READY tokens `SUPPLY-SOURCE-FOUND` (full form,
  count ≥1) + exact CP/CSC/HOME_CSC `.tar.md5` tokens +
  `CP-PRESENT: NO` / `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO`
  / `slot readiness 2/4`, `AP-PRESENT: YES` (form as found
  `` `AP-PRESENT: YES` ``) + meta AP name +
  `5853721210`, stale non-meta AP name + `It is not present
  locally yet` absent, user-step/gate tokens (DEVSESS30/PIT forms
  above), cap `lines <=52 (got 52)` + `==52`, live
  sha256 `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`,
  source-audit tokens (PHONEREADY29 `RUNBOOK-CURRENT`
  @`9a483dfe1cec786fc26dc355e25907ff7e03d99b` short `9a483df`,
  STOCKREADY32 `RUNBOOK-CURRENT` `STALE: 0`
  @`67187280a58b5349dda8b4e67b6e7c73b024ab10` short `6718728`,
  PHOTOREC28 `PHOTO-CURRENT`
  @`abaa5edc9a314386a75e4422dfe3fca5ed8b737c` short `abaa5ed`
  + PHOTO sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`,
  DEVSESS30 `SPEC-CURRENT`
  @`0c07af97866a1133a8acaa23a5c8ae37c56579ac` short `0c07af9`,
  `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f` short `b0ba53a`,
  `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` short `ec580bf`,
  `74dc6b17baab25dfb168ef098eaaa00c2b8c5807` short `74dc6b1`,
  `e4a84422b318396791844ca5145c050a64f6d06d` short `e4a8442`,
  GUIDE44 cap/sha tokens), plus this audit's tokens (incl. live
  HEAD `abaa5edc9a314386a75e4422dfe3fca5ed8b737c` short `abaa5ed`).
  Env `PHONEREADY30_PHONE=<path>` overrides phone path.
- Seed `--seed`: copies PHONE-READY.md to
  `tmp/phase-phoneready30/`, flips `SUPPLY-SOURCE-FOUND` ->
  `SUPPLY-SOURCE-LOST` in the copy, validates copy -> FAIL rc1
  expected; production untouched (sha re-checked in harness);
  scratch self-cleaned every exit.
- Logs: `logs/phase-phoneready30-live.log` (git HEAD/status +
  stats/probe), `logs/phase-phoneready30-git.log` (git diffs),
  `logs/phase-phoneready30-harness.log` (PASS rc0),
  `logs/phase-phoneready30-seed.log` (FAIL rc1 expected),
  post-cleanup reruns `logs/phase-phoneready30-harness-postclean.log`
  / `logs/phase-phoneready30-seed-postclean.log`, and
  `logs/phase-phoneready30-cleanup.log` (scratch absent verified).

Deliverables only: `PHONEREADY30-AUDIT.md` (this file),
`scripts/test-phoneready30.py`, `logs/phase-phoneready30-*.log`.
No other doc edited; PHONE-READY.md untouched.
