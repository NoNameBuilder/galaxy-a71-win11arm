# FUZZFIX13-AUDIT — minimal fixes to scripts/flash-plan.py

Same caps as FUZZ13-AUDIT (PYTHON-ONLY, `nice -n 10`, no emulation/builds/
heimdall/adb execution; stub oracle 0 calls; live `flash-a71-boot.sh` and
`out/` images untouched, hashed before/after). Planner start sha
`3cfea4fa87d59ffedb07bdba4bfff620a873145cc03b97e03b6ac6d88b8ae913` → end sha
`0009fe0fd5af7351ead7ff1e3615581c4628a96b1ca0defc4234d7aa0bd4a034`.
`flash-a71-boot.sh` sha `12dcecb8…` unchanged start→end; bisect/boot15/boot16
img shas unchanged (proof in both fuzz logs, `imgs_before`==`imgs_after`).

## Fixes (only `scripts/flash-plan.py` changed)

1. **Oversize pre-refuse before hashing** — stat size first; if
   `size > MAX_IMG_BYTES` (8 MiB = 8388608) refuse rc1
   (`oversize image size=… > 8388608 (refused before hashing; known-sha imgs
   <=1564672B)`, JSON shape under `--json`) without reading the file.
   Rationale: every known-table image is ≤1564672 B (boot15/boot16 are the
   largest at 1564672 B); 8 MiB gives >5× headroom over all 15 entries while
   refusing multi-GiB sparse/huge inputs instantly. The 64 MiB web BOOT hint
   was deliberately not used as the threshold: the planner only ever passes
   images whose sha is in the ~1.5 MiB table, so anything larger cannot
   table-match today. Closes the R5/A019/A020 TIMEOUT class honestly (static
   sparse 3 GiB now rc1 in milliseconds — see post-fix log).
2. **Table parse hardening** — `parse_table()` now:
   - scopes to the `case "$BASE" in … esac` block of
     `flash-a71-boot.sh` (missing header or `esac` → ValueError → rc2);
     bare fake entries in comments outside the block are ignored (closes
     FALSE-MATCH-COMMENT class; B023/B025/RB-fakbare now rc1/rc2);
   - requires each entry line to match the strict anchored form
     `^\s*([A-Za-z0-9_.-]+\.img)\)\s*EXPECTED="([0-9a-f]{64})"\s*;;\s*$`
     (closing quote + `;;` + end-of-line; `\s*` also accepts the bash-valid
     no-space `)EXPECTED=` form, B030);
   - fails closed rc2 with `malformed known-sha table line: …` when a
     non-comment block line names a `.img) EXPECTED=` entry but does not
     match strictly (uppercase/mixed-case sha, 63/65/128-length sha,
     non-hex char, missing quotes, missing `;;`, trailing junk — closes
     TABLE-SILENT-DROP / extended-sha / MALFORMED-ACCEPTED classes);
   - skips blank and `#`-comment lines inside the block.
   Preserved: conflicting-duplicate → rc2, identical duplicate tolerated,
   zero entries → rc2, CRLF tables still parse (`splitlines`), table is
   still read live from the `.sh` text at run time (15 entries, verified
   rc0 controls). No change to plan text, JSON shape, or rc contract
   (0 plan / 1 refuse / 2 usage-parse; oversize joins rc1).

Not changed: `scripts/flash-a71-boot.sh`, any `out/` image, plan step
wording, `--json` shape. The planner still imports no subprocess and
executes nothing (stub oracle 0).

## Rerun (same seed 20261225, same driver, fixed planner)

`logs/phase-fuzzfix13-fuzz-post.log`: **263 cases, 0 violations, stub calls
0, wall 18.5s, RESULT CLEAN.** Lane split: A 66 + RA 60 + RC 40 live-table,
B 37 + RB 60 scratch-table. Pre-fix violations 41 → 0; the sparse-TIMEOUT
class closes via fix 1 (A019/A020 now instant rc1 oversize, no kill needed).
Evidence note: the pre-fix log was regenerated against a byte-identical
reconstruction of the start planner (sha-verified `3cfea4fa…`) mirrored into
a scratch `scripts/` tree, because the live file already carried the fix by
rerun time; post-fix log runs the live fixed planner (sha `0009fe0f…` in its
header). A concurrent session committed the fixed planner to git HEAD
(`7f0f6e3`) during this lane; content verified by sha256 throughout.

## Harness (`scripts/test-fuzzfix13.py`)

Default (**PASS, 27 checks**, `logs/phase-fuzzfix13-harness.log` +
post-cleanup rerun `logs/phase-fuzzfix13-harness-postclean.log`):

- FLASHPLAN1 baselines verbatim: bisect rc0 with exact sha, PITGO execute
  line, photograph/capture-pit/detect steps, size lines; boot16 rc0 exact
  sha; scratch flipped-copy rc1 unknown-sha; `--json` rc0 `json.loads`
  table_match=true sha/size/8 steps; nonexistent rc1 clean — all no
  Traceback.
- New spots: uppercase-sha scratch table → rc2 `malformed known-sha table
  line` token (B-lane feasible via scratch `scripts/` mirror; token printed
  `UPPERCASE-TABLE token: rc=2 malformed=True`); sparse 16 MiB known-name →
  rc1 oversize token; stub heimdall/adb zero calls; production files
  (bisect, boot16, planner, flash script) sha-unchanged.
- `--seed` (`logs/phase-fuzzfix13-seed.log`): bisect sha-prefix token
  `c4ff708b→04ff708b` flipped in the scratch table copy only → planner rc1
  PLAN-REFUSE unknown-sha, 6 checks, harness exits 1 as expected (seeded
  refusal detected). Scratch `tmp/phase-fuzzfix13/` self-cleaned every run;
  post-cleanup default PASS; final `ls`/`exists=False` verified absent.

## Residuals (stated honestly)

- Size guard is a stat-size check: a file that *grows* between stat and
  hashing (TOCTOU) is not re-checked — static huge/sparse inputs (the fuzz
  class) are refused instantly; a concurrently-growing file could still hash
  long. No known-table image approaches 8 MiB today; raising the threshold
  is a one-line change if a larger known image is ever added.
- Non-entry garbage lines inside the case block are ignored by the planner
  (bash would fail closed when actually run; the planner only prints the
  plan). CRLF/CR-only tables parse in the planner although bash would not
  run them — again the downstream `.sh` run remains the enforcement point.
- A bare line *inside* the case block with exact strict form is
  indistinguishable from a real entry (table is authoritative by design;
  B032 custom-entry rc0 is intended). Malformed lines without an
  `.img) EXPECTED=` token (e.g. entry deleted entirely) surface as rc1
  unknown-sha, not rc2 — fail-closed either way.

## Deliverables

`FUZZ13-AUDIT.md`, `FUZZFIX13-AUDIT.md` (this file),
`scripts/test-fuzzfix13.py`, fixed `scripts/flash-plan.py`,
`logs/phase-fuzzfix13-fuzz-pre.log`, `logs/phase-fuzzfix13-fuzz-post.log`,
`logs/phase-fuzzfix13-repro.log`, `logs/phase-fuzzfix13-harness.log`,
`logs/phase-fuzzfix13-seed.log`, `logs/phase-fuzzfix13-harness-postclean.log`.
Scratch `tmp/phase-fuzzfix13/` removed and verified absent.
