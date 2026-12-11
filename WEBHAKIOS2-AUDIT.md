# WEBHAKIOS2-AUDIT — hakios post-7f8ded7 commit enumeration (web only)

Scope: web fetch only. No emulation/QEMU, no builds, no binary downloads,
no git ops (no clone/fetch in repo). Webfetch only (2 fetches, cap ≤6).
Scratch only `tmp/phase-webhakios2/` (seed copy, deleted at end).
Logs `logs/phase-webhakios2-*.log`. Date: 2026-12-12.
Prior count-only baseline: `WEBHAKIOS-AUDIT.md` F3 (`Commits 98`,
`Files changed 171`, permalink head `e16149a`, titles rendered `Loading`;
Mu-Silicium `Status.md` blob body unrendered there).

## 1. Fetch log (in order tried)

| ID | URL | Status | Result |
|---|---|---|---|
| F1 | https://api.github.com/repos/NoNameBuilder/hakios/compare/7f8ded7...HEAD | OK (JSON payload returned; HTTP code not shown by fetch tool) | `status: ahead`, `ahead_by: 98`, `total_commits: 98`, `commits` array length 98 (no truncation gap: array length equals total); permalink `https://github.com/NoNameBuilder/hakios/compare/NoNameBuilder:7f8ded7...NoNameBuilder:e16149a` |
| F2 | https://raw.githubusercontent.com/Project-Silicium/Mu-Silicium/main/Status.md | OK (text payload returned; full saved output parsed) | Mu-Silicium `Status.md` at repo/path stated in WEBHAKIOS-AUDIT F4 (`Project-Silicium/Mu-Silicium`, `main/Status.md`); no A71 line (see §4) |

Fallback commits-page fetch (step 2 in lane brief) not needed: F1 succeeded
and was not truncated/paginated (`total_commits: 98` = array length 98).

## 2. Enumerated range / count

- `ENUM-FOUND-98`
- Base (exclusive): `7f8ded7158576897706146550454d9d08b5d2837`
  (`a71: ramdisk builder optionally carries DARWIN_JOBS + xpc plists`,
  2026-12-10T18:58:45Z per F1 base_commit)
- Head (inclusive): `e16149a92b6a666df0356ed06bb10ea2e389a557` (prefix `e16149a`)
- Range: `7f8ded7...e16149a` / `7f8ded7...HEAD` at fetch time
- Count: 98 commits (`ahead_by: 98`, `total_commits: 98`, array length 98)
- First enumerated: `ec42a8faaf563170256cc8602b7c45c55a732b9f`
  2026-12-10T19:53:12Z; last enumerated: `e16149a92b6a666df0356ed06bb10ea2e389a557`
  2026-12-11T21:53:15Z
- Subjects below = first line of each `commit.message` only, verbatim.

## 3. Hunt — matching subjects (verbatim)

Hunt tokens as written (case-insensitive substring, subjects only):
`DxeCore` / `GCD` / `MemoryMap` / `Heap` / `memmap` / `Windows` / `A71` /
`hang` / `assert` / `fix-boot` (literal hyphenated token).

Primary-token matches: 7 subjects, all via `A71`; other primary tokens 0.
Non-matching (primary literal tokens): 91 of 98.

Supplementary split reading: if `fix-boot` is read as components `fix` and
`boot`, substring hits add 13 further unique subjects (fix: 9 hits incl.
`fixture`/`framefix`/`timerfix` substrings; boot: 7 hits). Union table below
lists EVERY subject matching primary tokens OR split components (20 unique),
tagged per token. Non-matching (split union): 78 of 98.

Chronological (F1 array order, oldest first):

| # | sha prefix | date (committer, UTC) | token(s) | subject verbatim |
|---|---|---|---|---|
| 1 | ec42a8f | 2026-12-10T19:53:12Z | A71 | a71: ramdisk jobs to /dev/null, drop syslogd |
| 2 | 8482d62 | 2026-12-10T22:29:23Z | A71 | docs: consolidated A71 bring-up status |
| 3 | d6da981 | 2026-12-10T22:40:07Z | fix | workbench: sync stale loader test fixes (tz sign, %u) |
| 4 | 5df496b | 2026-12-10T22:43:07Z | A71 | a71: wifi-wcn3990 live wifi{} (radio-model 2, msa 0x97500000/0x180000) |
| 5 | a7d3482 | 2026-12-10T22:44:06Z | boot | docs mirror: sync boot-args.md (322 args) |
| 6 | cc2e937 | 2026-12-10T22:49:52Z | fix | docs: bringup.md second refresh (WiFi schema live, DCS/clocks-off, test fixes) |
| 7 | 45887cd | 2026-12-10T22:52:45Z | A71 | board mirror: panel-s6e3fa9 schema + a71 panel{} row |
| 8 | 2b7068f | 2026-12-10T23:28:58Z | fix, boot | test mirror: fixture refresh (sec_ts stub, mkboot, porting) |
| 9 | e430aa8 | 2026-12-11T05:49:57Z | boot | sec_ts mirror: touch_irq bootarg route select |
| 10 | 5daff9f | 2026-12-11T06:25:13Z | fix | wifi3990 hyp mirror: SMC extra-buffer layout fix |
| 11 | 12557df | 2026-12-11T07:13:57Z | fix | sec_ts mirror: irq_initialized publish-last race fix |
| 12 | 939ab6b | 2026-12-11T07:15:53Z | fix | docs: bringup.md fifth refresh (panel/touch-irq/wifi3990, race fix) |
| 13 | 789276b | 2026-12-11T15:03:42Z | A71, boot | loader: no second screen on device; A71 log to boot slack by default |
| 14 | 9e2e6e7 | 2026-12-11T16:19:14Z | fix | docs: record cand70/INHERITDIAG state, fix doc links |
| 15 | e22ae98 | 2026-12-11T17:32:26Z | fix | docs: record cand71 stall, diagmirror, framefix, candidates |
| 16 | a0caa28 | 2026-12-11T18:15:19Z | boot | docs: record cand76 boot result and post-firmware audits |
| 17 | b401f96 | 2026-12-11T18:41:08Z | A71 | board: add fail-closed rpmh placeholder for a71 wifi |
| 18 | b73a0e7 | 2026-12-11T18:48:07Z | boot | docs: record cand77 boot result and B2a gate root cause |
| 19 | 1a4556f | 2026-12-11T19:03:23Z | A71 | board: add blob-first rpmh fallback addresses for a71 wifi |
| 20 | b332bc9 | 2026-12-11T20:21:58Z | fix, boot | docs: record cand80v2 boot panic and timerfix-v3 pending |

Notes: `hang` substring does not match `hung-ring` subject
(`c56b9aa`, `workbench: scenario proving INHERITDIAG lands staged on hung-ring path`)
— not a `hang` hit and not in table. `fix` hits #8/#15/#20 are substrings
inside `fixture`/`framefix`/`timerfix`, listed verbatim so reader can judge.

## 4. Mu-Silicium Status.md — a71/Windows lines (F2)

Full F2 text searched: `A71` occurrences 0, `a71` occurrences 0,
`SM-A715` occurrences 0, `Galaxy A71` occurrences 0.
Verdict token: `STATUS-A71: ABSENT-IN-FETCHED-STATUS`

No A71 section and no A71 Windows line exists in fetched Status.md.
Nearest Snapdragon section mentioning the SM7150-class family (not A71
devices; do not conflate), verbatim:

- `<summary><b><strong>Snapdragon 730/730G/732G Devices</strong></b></summary>`
- `## Lenovo Tab P11 Pro` … `| Windows Boot       |             | ✅    |`
- `## Xiaomi Poco X3 NFC` … `| Windows Boot       |                   | ✅    |`
- `## Samsung Galaxy A52` … `| Windows Boot       |                   | ✅    |` (A52, not A71)

## 5. Verdict per hunt token

Scope for every verdict: ABSENT/FOUND in enumerated subjects only —
first lines of the 98 commit messages in F1, range
`7f8ded7158576897706146550454d9d08b5d2837` (exclusive) to
`e16149a92b6a666df0356ed06bb10ea2e389a557` (HEAD at fetch). Not a global claim.

- `ENUM-FOUND-98` — enumerated set size 98, range above (§2).
- `VERDICT-DxeCore: ABSENT-IN-ENUMERATED-98`
- `VERDICT-GCD: ABSENT-IN-ENUMERATED-98`
- `VERDICT-MemoryMap: ABSENT-IN-ENUMERATED-98`
- `VERDICT-Heap: ABSENT-IN-ENUMERATED-98`
- `VERDICT-memmap: ABSENT-IN-ENUMERATED-98`
- `VERDICT-Windows: ABSENT-IN-ENUMERATED-98`
- `VERDICT-A71: FOUND-7-IN-ENUMERATED-98` — quotes in §3 rows 1, 2, 4, 7, 13, 17, 19.
- `VERDICT-hang: ABSENT-IN-ENUMERATED-98`
- `VERDICT-assert: ABSENT-IN-ENUMERATED-98`
- `VERDICT-fix-boot: ABSENT-LITERAL-IN-ENUMERATED-98`
- `VERDICT-fix: FOUND-9-SUBSTRING-IN-ENUMERATED-98` (supplementary split component)
- `VERDICT-boot: FOUND-7-IN-ENUMERATED-98` (supplementary split component)

## 6. Harness / seed / logs

- `scripts/test-webhakios2.py` (stdlib only): asserts enumeration count
  token `ENUM-FOUND-98` as found, head token `e16149a`, fetch URLs F1–F2,
  range/full shas, all 20 matching subjects verbatim (§3), Status.md
  tokens (§4), and per-token verdict lines (§5).
- Seed `--seed`: copies this audit to `tmp/phase-webhakios2/`, flips
  `ENUM-FOUND-98` → `ENUM-ABSENT-98`, seeded verify must FAIL rc1;
  production audit untouched.
- Cleanup: `tmp/phase-webhakios2/` removed and verified absent; harness
  re-run PASS post-cleanup. Logs: `logs/phase-webhakios2-*.log`.
