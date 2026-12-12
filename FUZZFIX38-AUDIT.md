# FUZZFIX38-AUDIT — fix for FUZZ38 silent-drop-malformed class

Companion: `FUZZ38-AUDIT.md` (fuzz method, counts, pre-fix violations).
Caps held: LIGHT, `nice -n 10`, per-case 2s, wall ≤45s, PYTHON-ONLY,
no QEMU/builds, no real heimdall/flash (stub PATH, 0 calls), scratch only
`tmp/phase-fuzzfix38/`, removed + verified absent at end.

## Fix (minimal, `scripts/flash-plan.py` only)

Pre-fix candidate gate was exact-adjacency + case-sensitive, so spacing/
case/punctuation variants of a table row were silently dropped (shorter
table, targeted rc1 instead of rc2 malformed):

```diff
-TABLE_CAND_RE = re.compile(r'\.img\)\s*EXPECTED=')
+TABLE_CAND_RE = re.compile(r'(?i)\.img|expected')  # any .img/EXPECTED mention, any spacing/case: entry attempt
```

Plus docstring (+4/-3 lines total, `git diff` in lane log): non-strict
block lines are now any spacing/case variant of `.img`/`EXPECTED` tokens.
Strict `TABLE_RE`, case-block scoping, comment skipping, conflicting-
duplicate rc2, and 8MiB stat-before-hash cap unchanged. Any non-comment
`.img`/`expected` mention (any case) inside the case block that fails the
strict anchored form now raises `ValueError` → rc2, never silent drop.

No guide-token fix: `TEST-GUIDE.md` untouched (sha
`b4f7c08bf53798bae37f159f4a5cbf3eedf04ed61dc1a1bbcccc31e9c488f54d`).
Its candidate table (6 rows) stays subset-equal to the live sh table.
Guide prose `(15 entries,` stale vs concurrent 16-entry sh table — left
to owning lane (prefer-none rule).

## Shas

- `scripts/flash-plan.py`: `0009fe0fd5af7351ead7ff1e3615581c4628a96b1ca0defc4234d7aa0bd4a034` → `1daed88121c271ef4ad2f075f63eab20e2754f4e1185fa82441267d462d31ef7`
- `scripts/flash-a71-boot.sh`: `12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5` (15) → `bbbe0cf70ac81f0c4703cc1a3fdfab504ef2b991c7702adb0f937e2b8c7be637` (16, concurrent `Mu-hakios-orig.img` row; not this lane)
- `scripts/pit-parse.py`: `b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930` unchanged
- `scripts/test-fuzzfix38.py`: `d94260114b798d11f7d29a7b3b3b66e9d446af948636c33428ebae0e04b93ecd`

## Minimized repro (`logs/phase-fuzzfix38-repro.log`)

Byte-exact pre-fix reconstruction (sha `0009fe0f…`, `reconstruction_exact=1`)
vs fixed planner, scratch copies only, bisect `.img)` → `.img )`:

- pre-fix rc1 `PLAN-REFUSE unknown-sha … (15 entries parsed` (16-entry table, row dropped)
- post-fix rc2 `malformed known-sha table line: 'Mu-a71-boot-bisect.img ) EXPECTED=…'`

Fixed planner imports no subprocess (`import subprocess` absent).

## Rerun, same seed 20261250 (`logs/phase-fuzzfix38-fuzz-post.log`)

262 cases (grown 16-entry table: 2 controls + A 176 + B 56 + C 28),
rc_dist `{0: 70, 1: 94, 2: 98}`, **violations 0**, wall 26.6s,
stub_calls 0, real_files_unchanged 1. All 10 pre-fix A-MAL variants
(space_before_paren, space_around_eq, lowercase_label, uppercase_ext,
uppercase_name, missing_close_paren, missing_ext, label_extra_char,
split_entry, equals_missing) now rc2 malformed; valid whitespace/CRLF
forms still rc0; comments still skipped; header/table-missing/binary
still rc2.

Baselines (`logs/phase-fuzzfix38-baselines.log`): planner entries token
16 == live sh rows; guide candidates 6 subset-equal; bisect rc0 sha
`c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82`,
boot16 rc0 `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a`,
hakios rc0, flash dry KNOWN MATCH rc0, stub 0.

Agreement post-fix: 28/28 (16 real rc0/rc0 + 12 refuse/refuse; sparse16
cap-vs-sha reason differs, rc agrees). No divergence.

## Harness (`scripts/test-fuzzfix38.py`, seed 20261250 lane)

- Default PASS 18 checks: guide-subset token, bisect/boot16 rc0 + exact
  shas + entries token, scratch malformed-copy (space-before-paren) rc2
  token, sparse >8MiB rc1 oversize, stub 0, production untouched.
  `logs/phase-fuzzfix38-harness.log`
- `--seed` FAIL rc1 expected: scratch-only flip `c4ff708b→04ff708b` →
  plan rc1 PLAN-REFUSE unknown-sha; production untouched.
  `logs/phase-fuzzfix38-seed.log`
- Post-cleanup rerun PASS 18 checks. `logs/phase-fuzzfix38-harness-postclean.log`
- Scratch `tmp/phase-fuzzfix38/` absent after every run.

## Residuals retained (by design, FUZZFIX13)

Targeted row deletion / one-char sha flip → rc1 fail-closed (table
authoritative). Stat-before-hash TOCTOU growth race. Planner stricter
than bash on trailing-comment forms (fail-closed rc2).
