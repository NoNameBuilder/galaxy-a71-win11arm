# SHAFIX75-AUDIT — scripts/test-hangsynth109.py + scripts/test-assets141.py HEALTH146 FAIL-STATE already resolved, no edit

Lane SHAFIX75. Python harness only (`nice -n 10`, ≤60s each).
No emulation/QEMU ever, no builds/compiles, git read-only. Scratch only
`tmp/phase-shafix75/` (removed, verified absent below).
Edited: NOTHING in subject harnesses/audits (`scripts/test-hangsynth109.py`,
`acpi/HANGSYNTH109-AUDIT.md`, `scripts/test-assets141.py`,
`ASSETS141-AUDIT.md`, `HEALTH146-AUDIT.md` untouched — no proven bug).
Logs: `logs/phase-shafix75-*.log`.
Deliverables: `SHAFIX75-AUDIT.md`, `scripts/test-shafix75.py`,
`logs/phase-shafix75-*.log`.

HEAD: HEALTH146 start/turns `a978ebad7b1bcfffa6ca84c35cf84f5949951e99`, end
`253b0e49796818e2684e4449d04b18ab2a030281` (inter-lane PUSH210 move between
turns and endprobe); HEAD current this lane
`253b0e49796818e2684e4449d04b18ab2a030281` (prerun→poll→STEP0/stable reruns
identical); HEAD end this lane `9b82943028066302ccad63b343d586807c9932da`
(inter-lane PUSH210 move landed after stable reruns, at postcleanup tail).

## Verdict

`scripts/test-hangsynth109.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern).
`scripts/test-assets141.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern).
HEALTH146 ran each subject before its final script+audit pair landed (timelines
below): hangsynth109 interim script 10320 B demanding 3 tokens absent from the
final audit, final script 10166 B landed 4398394104 ns after the HEALTH146
turn log; assets141 final audit+script landed 6062213468 ns after the
HEALTH146 turn log, adding the two 139 margin tokens at audit line 289. Both
subject lanes reported PASS rc0 post-cleanup at delivery (hangsynth109
PASS-L5 folded PITGATE21; assets141 PASS 1079/1079). Stable reruns rc0 twice
now (STEP0) plus twice post-poll for each subject on settled files at HEAD
`253b0e49796818e2684e4449d04b18ab2a030281`. Bug NOT proven, no edit.
Settled audits never edited.

## HEALTH146 claims (verbatim)

`scripts/test-hangsynth109.py` rc1 (`logs/phase-health146-test-hangsynth109.py.log`):

`FAIL`
` - MISSING token: STOCKSESS25-AUDIT.md`
` - MISSING token: DEVSESS23-CARRIED-V107-FOLDED-SPEC-CURRENT-455AC0A-STALE0-FLASH-STOP-UNCHANGED`
` - MISSING token: Execution stays gated (spec-ready ≠ executed)`
`rc 1`

`scripts/test-assets141.py` rc1 (`logs/phase-health146-test-assets141.py.log`):

`FAIL 139 start margin in audit :: missing '538951680'`
`FAIL 139 end margin in audit :: missing '542367744'`
`RESULT FAIL 1077/1079`

HEALTH146 classification verbatim (`HEALTH146-AUDIT.md`):
`| scripts/test-hangsynth109.py | 1 | FAIL - MISSING token: STOCKSESS25-AUDIT.md; FAIL - MISSING token: DEVSESS23-CARRIED-V107-FOLDED-SPEC-CURRENT-455AC0A-STALE0-FLASH-STOP-UNCHANGED; FAIL - MISSING token: Execution stays gated (spec-ready ≠ executed) | logs/phase-health146-test-hangsynth109.py.log |`
`| scripts/test-assets141.py | 1 | FAIL 139 start margin in audit :: missing '538951680'; FAIL 139 end margin in audit :: missing '542367744' | logs/phase-health146-test-assets141.py.log |`
`FAIL-STATE: 2` — hangsynth109 rc1 `MISSING token: STOCKSESS25-AUDIT.md`
(plus the two further MISSING lines above; counted FAIL-STATE at turn, no
retry); assets141 rc1 `FAIL 139 start margin in audit :: missing '538951680'`
and `FAIL 139 end margin in audit :: missing '542367744'`, `RESULT FAIL 1077/1079`
(counted FAIL-STATE at turn, no retry).
Traceback count 0 there (`Traceback count: 0.`); grep Traceback in both
HEALTH146 subject logs: 0 / 0.

## Repro now (verbatim, STEP0 twice + stable twice)

| harness | run | rc | log | result |
|---|---|---|---|---|
| `scripts/test-hangsynth109.py` | 1 (STEP0) | 0 | `logs/phase-shafix75-rerun1-hangsynth109.log` | `PASS hangsynth109: chain PASS-L5, D109-01 PITGATE21-folded gate words flash STOP unchanged, residuals/tree/obsolete confirmed` |
| `scripts/test-hangsynth109.py` | 2 (STEP0) | 0 | `logs/phase-shafix75-rerun2-hangsynth109.log` | `PASS hangsynth109: chain PASS-L5, D109-01 PITGATE21-folded gate words flash STOP unchanged, residuals/tree/obsolete confirmed` |
| `scripts/test-hangsynth109.py` | stable-1 (post-poll) | 0 | `logs/phase-shafix75-stable1-hangsynth109.log` | `PASS hangsynth109: chain PASS-L5, D109-01 PITGATE21-folded gate words flash STOP unchanged, residuals/tree/obsolete confirmed` |
| `scripts/test-hangsynth109.py` | stable-2 (post-poll) | 0 | `logs/phase-shafix75-stable2-hangsynth109.log` | `PASS hangsynth109: chain PASS-L5, D109-01 PITGATE21-folded gate words flash STOP unchanged, residuals/tree/obsolete confirmed` |
| `scripts/test-assets141.py` | 1 (STEP0) | 0 | `logs/phase-shafix75-rerun1-assets141.log` | `RESULT PASS 1079/1079` |
| `scripts/test-assets141.py` | 2 (STEP0) | 0 | `logs/phase-shafix75-rerun2-assets141.log` | `RESULT PASS 1079/1079` |
| `scripts/test-assets141.py` | stable-1 (post-poll) | 0 | `logs/phase-shafix75-stable1-assets141.log` | `RESULT PASS 1079/1079` |
| `scripts/test-assets141.py` | stable-2 (post-poll) | 0 | `logs/phase-shafix75-stable2-assets141.log` | `RESULT PASS 1079/1079` |

Hangsynth109 rerun-1/rerun-2 logs identical sha256
`7f5a6bc0410195bf19e34290015f0ae5a8559d917aef1e36554e9881a0034c41`,
1021 B; stable-1/stable-2 identical sha256
`eae671038204b4d970674df674e126f0a209f4e295756b01e0b73c06b9e779f5`,
1020 B (1 B diff is the `rc1=0` vs `rc=0` trailer only).
Assets141 logs 50182 B (reruns) / 50181 B (stable) differ only by volatile
`DF_FREE_LIVE` printed-not-asserted values and set-ordering of PASS lines;
result+rc identical. rc1 does NOT reproduce on stable files + current HEAD
`253b0e49796818e2684e4449d04b18ab2a030281` for either subject.

## Diagnosis: pre-final tails (diag log)

Stable settled files (`logs/phase-shafix75-prerun.log`,
`logs/phase-shafix75-poll.log` 4 polls ~1 s apart,
`logs/phase-shafix75-diag.log`; sha/size/mtime identical prerun→poll→
stable reruns, HEAD identical):

- `scripts/test-hangsynth109.py` sha256
  `7f3518d551ebfdac8bacccdd9d093e1ec905cf2761651084b4c76e5843fa6b09`,
  size `10166 B`, mtime_ns `1797050467706822268`.
- `acpi/HANGSYNTH109-AUDIT.md` sha256
  `80831504dbd869a0920e6cad780a37824440bc57d06da9c4d88bbb03f1a428e3`,
  size `53276 B`, mtime_ns `1797050442661572359`.
- `scripts/test-assets141.py` sha256
  `2bc2a9b7dc5ce9a84f5d9222c6cce2740b0ab0762a702c9435abefa7c5bd0733`,
  size `33480 B`, mtime_ns `1797050469907293197`.
- `ASSETS141-AUDIT.md` sha256
  `5c2f4b5a4da201aa8df79edfe99730710bca0e2073898ebb4990ad8afaa73e4c`,
  size `49383 B`, mtime_ns `1797050469905660720`.
- `HEALTH146-AUDIT.md` sha256
  `95d2949e74e1204d9e939f2cce6365d7b4951332889c5347a7289e20932f50ba`,
  size `19573 B`, mtime_ns `1797050576946912169`.
- `logs/phase-health146-test-hangsynth109.py.log` sha256
  `c8e90d4ea1f8af3913106367bf0affb59ae022cd5b91d2d1c4a06c8afa6d4345`,
  size `1261 B`, mtime_ns `1797050463308428164`.
- `logs/phase-health146-test-assets141.py.log` sha256
  `00b5c259e1eb03a5851865a9b2df99ef019eb3053d7a469ecc4f67a68257e869`,
  size `50384 B`, mtime_ns `1797050463843447252`.

Timeline hangsynth109 (mtime_ns `logs/phase-shafix75-diag.log`): final audit
`1797050442661572359`; HEALTH146 turn log `1797050463308428164` (script
`10320 B` at turn per HEALTH146 log line `PRESENT 10320 scripts/test-hangsynth109.py`);
final script `1797050467706822268`, `4398394104` ns (~4.4 s) after HEALTH146
log, size `10166 B` (154 B smaller; HEALTH146 audit lines 106/133 record
`10320 B` at turn, `10166 B` at end probe); subject-lane harness log
`1797050469877843930` (`2171021662` ns after final script) PASS; subject
postclean log `1797050479424939190` PASS. All files untracked (`??`) at HEAD
`253b0e49796818e2684e4449d04b18ab2a030281` at prerun/poll.

Token logic quoted (`scripts/test-hangsynth109.py:57-58`
`for tok in TOKENS:` / `if tok not in t: errs.append(f"MISSING token: {tok}")`;
`scripts/test-hangsynth109.py:61`
`if "STOCKSESS25-FOLDED" in t: errs.append("BAD stocksess25 folded token at v109 (absent)")`).
Final audit line 137:
`STOCKSESS25 disposition (ABSENT at snapshot) likewise adds no harness to either set`.
Diag counts in final script/audit: `STOCKSESS25-AUDIT.md` script 0 / audit 0;
`DEVSESS23-CARRIED-V107-FOLDED-SPEC-CURRENT-455AC0A-STALE0-FLASH-STOP-UNCHANGED`
script 0 / audit 0; `Execution stays gated (spec-ready ≠ executed)` script 0 /
audit 0. The interim 10320 B script demanded exactly those 3 tokens (HEALTH146
log shows exactly those 3 MISSING lines, Traceback 0); the final 10166 B script
dropped them to match the already-landed final audit (STOCKSESS25 ABSENT by
design, line 61 above). Bug NOT proven, no edit — weakening the final token
list would falsely PASS an audit missing its required tokens.

Timeline assets141 (mtime_ns `logs/phase-shafix75-diag.log`): HEALTH146 turn
log `1797050463843447252`; final audit `1797050469905660720`
(`6062213468` ns, ~6.1 s, after HEALTH146 log); final script
`1797050469907293197` (`6063845945` ns after HEALTH146 log, `1632477` ns after
audit); subject-lane harness log `1797050470112846275` PASS 1079/1079;
subject postclean log `1797050477173916730` PASS. HEALTH146 recorded script
`33480 B` at turn and audit PRESENT `49383 B` at end probe; current sizes
identical `33480 B` / `49383 B` — the pair simply had not landed final at
turn, landed seconds later, and has not changed since. HEALTH146 landing
note lines 55-56: `scripts/test-hangsynth109.py` and
`scripts/test-assets141.py` landed between prerun and their turns.

Token logic quoted (`scripts/test-assets141.py:17` BASES ends
`['139 start', 7980871680, 538951680], ['139 end', 7984287744, 542367744],`;
`scripts/test-assets141.py:70-75`
`for label, base, margin in BASES:` /
`pairs.append((str(margin), f'{label} margin'))` /
`for tok, name in pairs: check(f"{name} in audit", tok in t, f"missing {tok!r}")`).
Final audit line 289 substring:
`139 start margin +538951680; 139 end margin +542367744;`.
Diag counts in final audit/script: `538951680` audit 1 / script 1;
`542367744` audit 1 / script 1. At HEALTH146 turn the pre-final audit lacked
the line-289 margin tokens, so exactly those 2 checks failed (1077/1079, no
other FAIL lines, Traceback 0); the final audit landed ~6.1 s later with
line 289 and PASS 1079/1079. Weakening/removing the margin checks would
falsely PASS a pre-final audit missing its 139 baselines; bug NOT proven,
no edit.

HEAD-move note: HEALTH146 turns all at `a978ebad7b1bcfffa6ca84c35cf84f5949951e99`
(prerun→turns stable); inter-lane move to
`253b0e49796818e2684e4449d04b18ab2a030281` landed between turns and endprobe
(HEALTH146 lines 42-45), after both subject turns — so HEAD-move is not the
cause of the turn fails, but current HEAD differs from turn HEAD; both
subjects PASS rc0 x2 at HEAD `253b0e49796818e2684e4449d04b18ab2a030281` on
stable files anyway; a further inter-lane move to
`9b82943028066302ccad63b343d586807c9932da` (PUSH210) landed after the stable
reruns, at the postcleanup tail (see postcleanup log tail).

## Seed + post-cleanup

- Seed: tmp copy in `tmp/phase-shafix75/seed-SHAFIX75-AUDIT.md` with token
  `TRANSIENT-RACE` flipped to `TRANSIENT-RACX` (all occurrences) validated
  FAIL rc1 (`logs/phase-shafix75-seed.log`); production audit untouched.
  Subject seeds each FAIL rc1 on tmp copies only: hangsynth109 copy
  `tmp/phase-shafix75/seed-HANGSYNTH109-AUDIT.md` with `PASS-L5` flipped to
  `PASS-L9` via `HANGSYNTH109_AUDIT` (`MISSING token: PASS-L5`, rc1,
  `logs/phase-shafix75-seed-hangsynth109.log`); assets141 proj copy
  `tmp/phase-shafix75/proj-assets141/ASSETS141-AUDIT.md` with
  `DF_FREE 7970516992` flipped to `DF_FREE 7970516993` (exactly
  `FAIL df token as found in audit :: missing 'DF_FREE 7970516992'`,
  `RESULT FAIL 1078/1079`, rc1, `logs/phase-shafix75-seed-assets141.log`).
  Production audits untouched (sha256 unchanged, diag/prerun above).
- Post-cleanup: scratch removed first, then
  `scripts/test-shafix75.py` PASS rc0, `scripts/test-hangsynth109.py`
  PASS rc0 and `scripts/test-assets141.py` PASS (`RESULT PASS 1079/1079`)
  rc0 (`logs/phase-shafix75-postcleanup.log`, contains
  `SCRATCH_ABSENT_OK`).

Scratch `tmp/phase-shafix75/` removed and verified absent.
