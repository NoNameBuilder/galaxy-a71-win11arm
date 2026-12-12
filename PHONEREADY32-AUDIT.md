# PHONEREADY32-AUDIT — PHONE-READY.md re-validated (static only, no doc edits)

Lane PHONEREADY32. Static only: NO doc edits (PHONE-READY.md untouched),
NO device ops, NO builds, NO emulation/QEMU ever. Python reads only
(`nice -n 10`, ≤60s per run); git read-only. Scratch ONLY
`tmp/phase-phoneready32/` (seed copy, self-cleaned, verified absent).
Logs `logs/phase-phoneready32-*.log`. Harness `scripts/test-phoneready32.py`.
Deliverables only: this audit, `scripts/test-phoneready32.py`,
`logs/phase-phoneready32-*.log`.

Sources read live: `PHONE-READY.md` live (52 lines),
`PHONEREADY31-AUDIT.md` (`RUNBOOK-CURRENT`
@`9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`, short `9f6aa7f`, also `9f6aa7f4`),
`STOCKREADY34-AUDIT.md` (`RUNBOOK-CURRENT`, `STALE: 0`
@`a3078cf82f89862211c657b8a780f5773d711774`, short `a3078cf`),
`PHOTOREC30-AUDIT.md` (`PHOTO-CURRENT` @ probe HEAD
`922e45fc4ac9995de5bff6fe60388457b6404590`, short `922e45f`),
`DEVSESS32-AUDIT.md` (`SPEC-CURRENT`
@`7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f`, short `7d53cd4`).

## Verdict in one line

RUNBOOK-CURRENT — no STALE token found. S1 supply-source-found and
S2 AP-present tokens are live in PHONE-READY `:48-52` exactly as
folded before, cap kept (lines <=52 (got 52)), and the
user-step / BOOT-gate / photo lines `:1-47` still match DEVSESS32
`SPEC-CURRENT` @`7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` (short `7d53cd4`)
and PHOTOREC30 `PHOTO-CURRENT`. STALE list: empty. Not RUNBOOK-STALE.

## Live facts (measured this lane)

```text
HEAD (git rev-parse, read-only): 922e45fc4ac9995de5bff6fe60388457b6404590
HEAD short: 922e45f
PHONE-READY.md: 52 lines, 4724 B, sha256 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe
git status PHONE-READY.md: clean (no porcelain line for it)
PIT dump (stat only, parser not re-run): size=389 mtime_ns=1797012606081462440 Entry#=0
Downloads listdir/stat only: DL_CP_CSC_DXB1_COUNT=0, AP 5853721210 B, BL 50958440 B
```

HEAD moved since PHONEREADY31 `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`
(short `9f6aa7f`, also `9f6aa7f4`) through STOCKREADY34
`a3078cf82f89862211c657b8a780f5773d711774` (short `a3078cf`),
DEVSESS32 `7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` (short `7d53cd4`),
PHOTOREC30 probe `922e45fc4ac9995de5bff6fe60388457b6404590` (short `922e45f`),
and prior `abaa5edc9a314386a75e4422dfe3fca5ed8b737c` (short `abaa5ed`),
`a2aa749d164da4df6faaab91f65fe6ef3becaf55` (short `a2aa749`),
`106f87e2628c54c5cf884cc8444c5c431adb8d8d` (short `106f87e`)
to `922e45fc4ac9995de5bff6fe60388457b6404590` (short `922e45f`), with no
PHONE-READY change; git diff `9f6aa7f..HEAD`, `a3078cf..HEAD`,
`7d53cd4..HEAD`, `922e45f..HEAD`, `abaa5ed..HEAD`, `a2aa749..HEAD`,
`106f87e..HEAD` over `PHONE-READY.md` = empty
(`logs/phase-phoneready32-git.log`, `logs/phase-phoneready32-live.log`).

Live sha/bytes/lines are byte-identical to PHONEREADY31-AUDIT "live facts"
(`651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`, 52 lines, 4724 B, step 7 `:48-52`),
despite HEAD having moved since PHONEREADY31
(`9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`, short `9f6aa7f`)
to `922e45fc4ac9995de5bff6fe60388457b6404590` (short `922e45f`).

## Checks

| # | Check | Live evidence | Verdict |
|---|---|---|---|
| S1 | Supply-source token live in PHONE-READY? | `:51` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)` (count 1) + exact `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` (WEBSTOCK2 §1 S2 `.tar.md5` forms; verdict `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`); `:52` still-absent `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `slot readiness 2/4` (STOCKZIP1 §4) + `user download same-package needed`; STOCKREADY34 `RUNBOOK-CURRENT` `STALE: 0` @`a3078cf82f89862211c657b8a780f5773d711774` (short `a3078cf`) carries same supply tokens, `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`, `42 lines` | CURRENT — supply found ≠ on disk; no gate loosening |
| S2 | AP-present token live in PHONE-READY? | `:48` `Exact file on disk now (`AP-PRESENT: YES`)` (count 1; token form as found: `` `AP-PRESENT: YES` ``); `:49` meta name `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`; `:50` `It is present locally now (5853721210 B)` (STOCKZIP1 §1/§4 AP zip size + `AP-PRESENT: YES`); STOCKREADY34 R5 `BL-PRESENT: YES, AP-PRESENT: YES` + same 5853721210 B AP zip; DEVSESS32 row 36 `AP-PRESENT: YES` / `5853721210` live | CURRENT |
| CAP | Line cap ≤52? | 52 lines (got 52): lines <=52 (got 52), `==52` unchanged. Cap token form `lines <=52 (got 52)` is the GUIDE44/PHONEREADY31 audit/harness form, checked in GUIDE44-AUDIT + PHONEREADY31-AUDIT + this audit, not a PHONE-READY line (0× verbatim in PHONE-READY live, `logs/phase-phoneready32-live.log`) | CURRENT |
| USER | User steps vs DEVSESS32 unchanged? | `:5` SM-A715F only / battery ≥50%; `:9-13` FD10 photo-first, do-not-reflash; `:17-23` VolDn+Power off, blue SM-A715F Download screen, `adb reboot download` alt; `:24-27` USB data + tell agent "ready", `adb --version`/`heimdall version`, sha `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (1517568 B) else STOP; `:36-40` FULL-screen photo, PHOTO-INTAKE.md form, `(A)/(B)/(C)`; `:46-47` hung VolDn+Power ~10 s — all MATCH DEVSESS32 rows 1-8, 28-33 (verdict `SPEC-CURRENT` @`7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f`, short `7d53cd4`); row 36 context quotes PHONE `:48-50` `AP-PRESENT: YES` / `5853721210` live | CURRENT |
| GATE | BOOT gate / PIT STOP unchanged? | `:29-35` same-session `heimdall print-pit > tmp/phase-flash-pit.txt`, require rc 0 + `--- Entry #`, `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`, `BOOT raw_token=... parsed_int=...`, stated conversion, `Gate: img size must be ≤ BOOT size else STOP — do not flash.`, `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`; `:41-45` STOP rules; `:39` `BOOT upload successful` + no reboot command / phone reboots itself. PIT live state (`size=389`, `mtime_ns=1797012606081462440`, 0 `Entry #`, parser `rc=2` `BOOT-SIZE-NOT-FOUND`, `67108864` web-only, `measured-dump-governs`, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`) still yields STOP-all (live re-stat this lane: `size=389`, 0 `Entry #`, parser not re-run, reads only; DEVSESS32 row 35 same `size=389`/`rc=2` STOP); PHONE `:32` eyeball line is record-for-report only, read with `:30` rc0-requirement and `:33-34` stated-conversion ≤ gate — never a flash GO | CURRENT |
| PHOTO | Photo intake step vs PHOTOREC30? | `:36-40` photograph FULL screen top-to-bottom/no crop, send photo, `Fill PHOTO-INTAKE.md (one form per flash + boot)`, agent transcribes hex verbatim last-line-first, records outcome class `(A)/(B)/(C)` — matches PHOTOREC30 `PHOTO-CURRENT` (PHOTO-INTAKE.md 48 lines, sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`) intake use (`BOOT-SIZE-NOT-FOUND` §1 gate field, `MemoryBaseAddress=`/`Exception at` §2 discriminators recorded by agent, not phone steps); PHOTOREC30 2 MISSING context gaps (fd12 §5 field, standalone `(A1)` §5 label) are PHOTO-INTAKE gaps-not-stale, not PHONE-READY steps | CURRENT |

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

- `scripts/test-phoneready32.py` (stdlib only, `nice -n 10` ≤60s):
  asserts PHONE-READY tokens `SUPPLY-SOURCE-FOUND` (full form,
  count ≥1) + exact CP/CSC/HOME_CSC `.tar.md5` tokens +
  `CP-PRESENT: NO` / `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO`
  / `slot readiness 2/4`, `AP-PRESENT: YES` (form as found
  `` `AP-PRESENT: YES` ``) + meta AP name +
  `5853721210`, stale non-meta AP name + `It is not present
  locally yet` absent, user-step/gate tokens (DEVSESS32/PIT forms
  above), cap `lines <=52 (got 52)` + `==52`, live
  sha256 `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`,
  source-audit tokens (PHONEREADY31 `RUNBOOK-CURRENT`
  @`9f6aa7f446d6d734eb48143b6feb99d0d99c5a52` short `9f6aa7f` also `9f6aa7f4`,
  STOCKREADY34 `RUNBOOK-CURRENT` `STALE: 0`
  @`a3078cf82f89862211c657b8a780f5773d711774` short `a3078cf`,
  PHOTOREC30 `PHOTO-CURRENT`
  @`922e45fc4ac9995de5bff6fe60388457b6404590` short `922e45f`
  + PHOTO sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`,
  DEVSESS32 `SPEC-CURRENT`
  @`7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` short `7d53cd4`,
  `abaa5edc9a314386a75e4422dfe3fca5ed8b737c` short `abaa5ed`,
  `a2aa749d164da4df6faaab91f65fe6ef3becaf55` short `a2aa749`,
  `106f87e2628c54c5cf884cc8444c5c431adb8d8d` short `106f87e`),
  plus this audit's tokens (incl. live
  HEAD `922e45fc4ac9995de5bff6fe60388457b6404590` short `922e45f`).
  Env `PHONEREADY32_PHONE=<path>` overrides phone path.
- Seed `--seed`: copies PHONE-READY.md to
  `tmp/phase-phoneready32/`, flips `SUPPLY-SOURCE-FOUND` ->
  `SUPPLY-SOURCE-LOST` in the copy, validates copy -> FAIL rc1
  expected; production untouched (sha re-checked in harness);
  scratch self-cleaned every exit.
- Logs: `logs/phase-phoneready32-live.log` (git HEAD/status +
  stats/probe), `logs/phase-phoneready32-git.log` (git diffs),
  `logs/phase-phoneready32-harness.log` (PASS rc0),
  `logs/phase-phoneready32-seed.log` (FAIL rc1 expected),
  post-cleanup reruns `logs/phase-phoneready32-harness-postclean.log`
  / `logs/phase-phoneready32-seed-postclean.log`, and
  `logs/phase-phoneready32-cleanup.log` (scratch absent verified).

Deliverables only: `PHONEREADY32-AUDIT.md` (this file),
`scripts/test-phoneready32.py`, `logs/phase-phoneready32-*.log`.
No other doc edited; PHONE-READY.md untouched.
