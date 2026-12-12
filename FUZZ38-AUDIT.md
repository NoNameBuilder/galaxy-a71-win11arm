# FUZZ38-AUDIT — combined PYTHON-ONLY fuzz of scripts/flash-plan.py (fresh seed 20261250)

Caps: LIGHT only, `nice -n 10` on every subprocess, per-case timeout 2s,
fuzz wall pre 30.8s / post 26.6s (limit 45s). NO EMULATION/QEMU, no builds,
NO real heimdall/flash: `flash-plan.py` imports no subprocess (prints plans
only) and stub `heimdall`/`adb` were first in PATH for every case logging
to a scratch stub log — stub calls 0 in pre and post runs. Live
`flash-a71-boot.sh` was run dry-run only in lane C (valid scratch PIT,
default dry-run). Scratch ONLY `tmp/phase-fuzzfix38/` (table mutations on a
scratch `scripts/` mirror; img copies synthetic/scratch; real `out/` imgs
read-only). Scratch removed, verified absent (harness logs).

## Start/end shas and live counts (table grew mid-lane — concurrent session)

- `scripts/flash-plan.py`: start `0009fe0fd5af7351ead7ff1e3615581c4628a96b1ca0defc4234d7aa0bd4a034`
  (FUZZFIX13 end state, as briefed) → end `1daed88121c271ef4ad2f075f63eab20e2754f4e1185fa82441267d462d31ef7`
  (fix in FUZZFIX38-AUDIT).
- `scripts/flash-a71-boot.sh`: lane-start `12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5`
  (15 entries) → end `bbbe0cf70ac81f0c4703cc1a3fdfab504ef2b991c7702adb0f937e2b8c7be637`
  (16 entries). The +1 line (`Mu-hakios-orig.img`, sha `82aad9fb…`) was added
  by a concurrent session during this lane (file mtime 17:22, between the
  pre and post runs; pre log header records the 15-entry snapshot and
  `real_files_unchanged=0` for exactly this reason, post log records the
  stable 16-entry table with `real_files_unchanged=1`). This lane did not
  modify the flash script.
- `TEST-GUIDE.md` sha `b4f7c08bf53798bae37f159f4a5cbf3eedf04ed61dc1a1bbcccc31e9c488f54d`
  unchanged by this lane (read-only). `scripts/pit-parse.py` sha
  `b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930` unchanged.
- Parse source (read from code): `flash-plan.py` line 19
  `TABLE_FILE = ROOT / "scripts" / "flash-a71-boot.sh"` — the guide is NOT
  the parse source. Both parsers (planner `parse_table()` and independent
  strict-regex extraction of the sh case block) agree: 15 entries at lane
  start, 16 at lane end. The guide CANDIDATE IMAGES table (lines 746-751)
  has 6 rows at start and end, all 6 subset-equal (name+sha) to sh entries
  in both snapshots — so planner-entries == guide-candidate-count is false
  by design (15/16 known-sha entries vs 6 current candidates); the control
  that holds is planner entries token == live sh case rows. Guide prose
  line 718 still says `(15 entries,` — now stale against the concurrent
  16-entry sh table; left unedited this lane (prefer-none rule; owning
  concurrent lane's token to update).
- Contract quoted (FUZZFIX13): exit 0 plan (table match), 1 PLAN-REFUSE
  (missing img, oversize, unknown-sha/sha mismatch), 2 usage/parse error;
  no Traceback ever. Table parse quoted: scoped to `case "$BASE" in … esac`,
  strict anchored `^\s*([A-Za-z0-9_.-]+\.img)\)\s*EXPECTED="([0-9a-f]{64})"\s*;;\s*$`,
  non-strict `.img) EXPECTED=` lines fail closed rc2, >8MiB stat-refused
  before hashing.

## Method (deterministic RNG seed 20261250)

Pre-fix driver run: 253 cases (2 controls + A 171 + B 53 + C-agreement 27
at the 15-entry snapshot), `logs/phase-fuzzfix38-fuzz-pre.log`.
Generic oracle per subprocess: ≤2s, rc ∈ {0,1,2}, no Traceback, output
bounded, stub-call delta 0 — all held in every case (max observed ~0.15s;
sparse oversize caps instant). Kind-specific expected rc/tokens asserted.

- A (scratch table copies of the actual parse source): per-entry row
  deletion, sha truncation (63/32/8/0), sha one-char flip, sha uppercase,
  `SIZE=` lies injected before `;;` (0/huge/non-numeric/negative/float/empty
  — the sh table has no size field; guide size columns are not parsed, so
  the sh-side token is the operative analogue), duplicate conflicting,
  duplicate identical, comment fake strict entries (same-name inside block;
  custom-name matching a synth file's sha, inside/outside/adjacent to the
  block), whitespace-valid variants (tabs/multi/no-space/trailing/CRLF),
  25 malformed variants, case-header variants, table missing/non-UTF8.
- B (img lies): 10 unknown-sha synth files (hashes computed in driver),
  truncated known-name copies (bisect/boot16 × 0/1/1024/half/size−1),
  flipped-byte copies, sparse >8MiB (8MiB+1…1GiB) and exact-8MiB, missing,
  directory (known/unknown names), empty (known/unknown), FIFO, broken
  symlink, symlink loop, symlink known-name→bisect (rc0), symlink
  unknown-name→bisect, chmod-0, `/dev/null`, space/unicode names, arg
  garbage (none/extra/flag/dash/--help), `--json` known/unknown.
- C (agreement subset): live planner vs live `flash-a71-boot.sh` dry-run
  (scratch valid PIT `parsed_int=16384`, stub heimdall PATH) on identical
  inputs; rc0-with-KNOWN-MATCH ≡ rc0 table_match, rc1 ≡ rc1.

## Results pre-fix: 253 cases, 10 violations (one class)

rc_dist (planner rc per case; agreement counted once by plan rc):
`{0: 67, 1: 102, 2: 84}`. Violations by kind: `A-malformed` 10/25 variants.
All other kinds clean, including B (oversize cap-before-hash held ≤2s on
every sparse form; FIFO did not block) and C (27/27 agree at snapshot).

### Violation class: silent-drop-malformed (spacing/case/punctuation variants bypass candidate regex)

`TABLE_CAND_RE = \.img\)\s*EXPECTED=` is case-sensitive and requires exact
`.img)` + `EXPECTED=` adjacency, so these targeted-row mutations are
silently dropped (targeted img rc1 unknown-sha with a 14-entries token at
the 15-entry snapshot — shorter table — instead of rc2 malformed; for a
non-targeted img the same mutation yields rc0 on the shorter table):

| case | variant | entry-line mutation |
|---|---|---|
| A-MAL-11 | space_before_paren | `.img ) EXPECTED=` |
| A-MAL-12 | space_around_eq | `EXPECTED =` |
| A-MAL-13 | lowercase_label | `expected=` |
| A-MAL-14 | uppercase_ext | `.IMG)` |
| A-MAL-15 | uppercase_name | whole name uppercased |
| A-MAL-16 | missing_close_paren | `.img EXPECTED=` |
| A-MAL-17 | missing_ext | `name) EXPECTED=` (no `.img`) |
| A-MAL-18 | label_extra_char | `EXPECTEDX=` |
| A-MAL-19 | split_entry | name`)` and `EXPECTED=…` on separate lines |
| A-MAL-24 | equals_missing | `EXPECTED "…"` (no `=`) |

Minimized repro (`logs/phase-fuzzfix38-repro.log`, byte-exact pre-fix
reconstruction sha `0009fe0f…`): bisect line `.img)` → `.img )` in a
scratch copy → pre-fix rc1 `PLAN-REFUSE unknown-sha … (15 entries parsed`
at the current 16-entry table (targeted row dropped), post-fix rc2
`malformed known-sha table line: 'Mu-a71-boot-bisect.img )    EXPECTED=…'`.
Safety impact: targeted requests still refuse (rc1, no wrong plan), but a
malformed table is misreported as unknown-sha and a shorter table silently
serves other images — violates the FUZZFIX13 fail-closed-rc2 contract.
Fix: FUZZFIX38-AUDIT (one-line candidate-regex broadening). Rerun: 0.

## Non-violation observations (asserted behaviour, pre and post)

- Row deletion (targeted): rc1 unknown-sha — fail-closed for the deleted
  row; no row remains to flag rc2 (FUZZFIX13 residual, retained).
- Sha one-char flip (still 64-hex): targeted rc1 sha-mismatch; the mutated
  table is authoritative by design.
- Duplicate identical tolerated rc0 (dict count unchanged); conflicting
  duplicate rc2. Comment fake entries never false-match (same-name comment
  → real entry wins rc0; custom comment matching a synth sha → rc1).
- Whitespace-valid forms and CRLF tables rc0; trailing comment/junk after
  `;;`, missing/single `;`, quote/hex/length corruptions rc2 (planner is
  stricter than bash on a few forms — fail-closed).
- Size guard is stat-before-hash (TOCTOU growth race retained from
  FUZZFIX13); exact-8MiB files hash and refuse by sha in ≤2s.

## Agreement (lane C, re-proven at grown table)

Pre: 27/27 agree (15 real rc0/rc0 KNOWN MATCH + 12 refuse/refuse).
Post (FUZZFIX38): 28/28 agree (16 real incl. `Mu-hakios-orig.img` rc0/rc0
+ 12 refuse/refuse: flipped bisect/boot16-renamed, truncated fd12, unknown
synth, empty known-name, missing, directory, sparse 16MiB — plan 8MiB cap
rc1 vs flash sha-mismatch rc1, reason differs rc agrees — sparse 100MiB,
symlink unknown/known, chmod-0). No divergence. FUZZ15's 18/18 spots are
subsumed by the 15-real + flipped subset at the post table.

## Deliverables

`FUZZ38-AUDIT.md` (this file), `FUZZFIX38-AUDIT.md`,
`scripts/test-fuzzfix38.py`, fixed `scripts/flash-plan.py`,
`logs/phase-fuzzfix38-fuzz-pre.log`, `logs/phase-fuzzfix38-fuzz-post.log`,
`logs/phase-fuzzfix38-repro.log`, `logs/phase-fuzzfix38-baselines.log`,
`logs/phase-fuzzfix38-harness.log`, `logs/phase-fuzzfix38-seed.log`,
`logs/phase-fuzzfix38-harness-postclean.log`. Scratch
`tmp/phase-fuzzfix38/` removed and verified absent.
