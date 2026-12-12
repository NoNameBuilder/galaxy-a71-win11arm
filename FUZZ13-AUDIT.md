# FUZZ13-AUDIT — combined fuzz of scripts/flash-plan.py (pre-fix findings)

Caps compliance: PYTHON-ONLY stdlib, `nice -n 10`, per-case timeout 2s, fuzz
wall ≤45s (pre-fix run 27.9s), NO EMULATION/QEMU, NO builds, **NO
heimdall/adb execution ever** — the tool executes nothing by design and the
PATH-stub oracle recorded **0 stub calls** across all runs. Live
`scripts/flash-a71-boot.sh` and `out/` images read-only (hashed before/after,
unchanged — proof below); all mutations on scratch copies under
`tmp/phase-fuzzfix13/` only, removed and verified absent at lane end.

## Start / end shas

| file | start sha256 | end sha256 |
|---|---|---|
| `scripts/flash-plan.py` | `3cfea4fa87d59ffedb07bdba4bfff620a873145cc03b97e03b6ac6d88b8ae913` | `0009fe0fd5af7351ead7ff1e3615581c4628a96b1ca0defc4234d7aa0bd4a034` (fixed; see FUZZFIX13-AUDIT.md) |
| `scripts/flash-a71-boot.sh` | `12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5` | identical (never modified) |
| `out/Mu-a71-boot-bisect.img` (1517568 B) | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` | identical |
| `out/Mu-a71-boot15-fd15.img` (1564672 B) | `d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed` | identical |
| `out/Mu-a71-boot16-fd16.img` (1564672 B) | `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a` | identical |

Img-sha proof: fuzz logs print `imgs_before`/`imgs_after` (bisect/boot15/
boot16) and `bash_after` for every run (`logs/phase-fuzzfix13-fuzz-pre.log`,
`-fuzz-post.log`) — all values identical before/after; harness
`production files untouched` check PASSes on the same set.

## Table-resolution method (read from live script)

`ROOT = Path(__file__).resolve().parent.parent`;
`TABLE_FILE = ROOT / "scripts" / "flash-a71-boot.sh"` — resolved relative to
the planner file itself, never cwd, not hardcoded. Scratch-tree (B) cases are
therefore feasible by mirroring `scripts/` in scratch and copying both files
there. Original parse (pre-fix):

```python
TABLE_RE = re.compile(r'^\s*([A-Za-z0-9_.-]+\.img)\)\s+EXPECTED="([0-9a-f]{64})"', re.M)
# whole-file findall over the .sh text; conflicting dups / zero entries -> rc2
```

15 entries parsed from the live table (FLASHPLAN1-AUDIT lists them; bisect
`c4ff708b…` first). Static check: no `subprocess`/`os.system`/`Popen` in the
planner (only the words in printed text); dynamic stub oracle below.

## Method

Deterministic RNG seed `20261225`; **263 cases** total, every run
`nice -n 10 python3 <planner> <args>`, timeout 2s, PATH fronted with scratch
stub `heimdall`/`adb` scripts that append to a stub log (oracle: zero calls).
Driver lived in scratch only (removed at cleanup; this audit + logs are the
record).

- **Lane A — live table, read-only (166 cases):** `A` 66 deterministic +
  `RA` 60 random + `RC` 40 random garbage.
  Deterministic A: bisect/boot15/boot16 text+`--json` rc0 controls; flipped
  byte copy (same basename) rc1; truncated/empty/one-byte/random copies rc1;
  directory-as-img, FIFO, symlink (known-name rc0 / diff-name rc1 / loop
  rc1), unreadable (chmod 000) rc1; spaces-in-dir rc0 / spaces-in-name rc1;
  dash-leading name with/without `--`; sparse 3 GiB and 9 MiB known-name;
  newline/UTF-8/bad-UTF-8 filenames; trailing-slash, `.`/`..`/`/`,
  `/dev/null`, `-`, empty-string arg, 4000-char arg; cwd-elsewhere absolute
  and `../../../out/…` relative; garbage args (`--bogus`, `--json=x`,
  `--json=true`, `--Json`, `-x`, `--img=`, extra/duplicate positionals, `-h`/
  `--help` variants, dup `--json`, `--` forms; abbrevs `--jso`/`--j` probed
  with no expectation).
  Random RA: correct/flipped/truncated/random/empty content × known/unknown
  basenames, optional `--json`/`--`/cwd moves, semantic rc expectation.
  Random RC: 1–4 tokens from a garbage pool, generic oracle only.
- **Lane B — scratch table (97 cases):** `B` 37 deterministic + `RB` 60
  random (one mutation each from 12 kinds, optional CRLF). Mutations on a
  scratch copy of `flash-a71-boot.sh` with a scratch copy of the planner:
  valid control, dup-same, dup-conflict (bisect and boot15), uppercase /
  mixed-case / truncated-63 / extended-65 / extended-128 / non-hex-at-63 sha,
  missing quotes, missing `;;`, junk after `;;`, trailing spaces, table
  missing/empty/invalid-UTF-8/is-directory, CRLF and CR-only tables,
  `#`-prefixed fake entries (outside and inside the case block, real entry
  removed), bare fake entry outside the case block (real removed; all
  entries removed), garbage lines inside the block, entry deleted,
  valid-different sha, tab indent, no-space `)EXPECTED=`, uppercase
  basename, custom entry inside the block (table authoritative, rc0),
  `esac` removed, case-header removed, all-sha uppercase.

Oracle per case: rc ∈ {0,1,2}; no `Traceback` in stdout+stderr; stub-call
delta 0; `--json` (as an actual flag) rc0 must `json.loads` with
`table_match=true` and 8 steps, rc1 must `json.loads`; semantic rc where
deterministic. Violations by kind pre-fix (hardened-spec expectations:
malformed candidate table lines → rc2, entries outside the case block
ignored, sparse-huge refused rc1 before hashing):

| kind | count | case IDs |
|---|---|---|
| TIMEOUT (sparse 3 GiB hashed >2s, harness-killed) | 2 | A019, A020 |
| TABLE-SILENT-DROP (upper/mixed/trunc63/nonhex/no-quotes entry silently dropped → rc1 unknown, 14 entries) | 13 | B006–B008, B011, B012; RB002, RB003, RB014, RB015, RB024, RB044, RB054, RB055 |
| extended sha (65/128) silently dropped → rc1 (log label MALFORMED-SHIFTED) | 6 | B009, B010; RB004, RB016, RB037, RB038 |
| FALSE-MATCH-COMMENT (bare fake entry outside case block counted; real removed → rc0 table_match) | 7 | B023, B025; RB009, RB021, RB025, RB057, RB059 |
| MALFORMED-ACCEPTED (missing `;;` / junk after `;;` / table `esac` or case-header removed → still rc0) | 12 | B013, B014, B033, B034; RB010, RB022, RB027, RB031, RB039, RB042, RB049, RB050 |
| no-space `)EXPECTED=` silently dropped (bash-valid form → rc1) | 1 | B030 |
| **total pre-fix violations** | **41** | 263 cases, stub calls 0 |

No case produced a Traceback, an rc outside {0,1,2}, a stub call, or a JSON
parse failure on a genuine `--json` plan/refusal in either lane. Correct
fail-closed behaviors confirmed pre-fix: `#`-prefixed fake entries ignored
(rc1 when real removed), conflicting duplicates rc2, missing/empty/binary/
directory table rc2, flipped/truncated/empty/directory/FIFO/unreadable rc1,
garbage-arg rc2 (help rc0).

## Minimized repros (`logs/phase-fuzzfix13-repro.log`, pre-fix planner)

- **R1 extended-65** (`EXPECTED="<bisect_sha>a"`): rc1, *14 entries parsed* —
  line silently dropped; the `^`-anchored + closing-quote regex cannot match
  a 65-hex token, so the diagnostic says "basename not in table", never
  "table malformed".
- **R2 uppercase bisect sha**: rc1, 14 entries — same silent drop; planner
  cannot distinguish a corrupted table from an unknown image.
- **R3 missing `;;`** on the bisect line: **rc0 table_match=true** — malformed
  table accepted (bash itself would syntax-error on that case line).
- **R4 bare fake in comments** (real bisect line removed, bare
  `Mu-a71-boot-bisect.img) EXPECTED="<correct>" ;;` left under a `#` comment
  header): **rc0 table_match=true, 15 entries** — whole-file regex counts
  comment text outside the `case` block as authoritative table.
- **R5 sparse 3 GiB** known-name: **TIMEOUT** at 2s (hashing streamed zeros);
  no size pre-refusal existed.

Non-violation observations (recorded, rc-clean): argparse abbreviations
`--jso`/`--j` act as `--json` (rc0); single-dash-leading filename is treated
as positional by argparse (rc1 unknown, no `--` needed); trailing slash on
the img path is stripped by `pathlib` (rc0, arg echoed with slash);
`-h`/`--help` override `--json` and print text help rc0; broken-pipe probe
(`--json | head -c 10`) produced empty stderr, no Traceback noise.

## Deliverables (this lane)

`FUZZ13-AUDIT.md` (this file), `FUZZFIX13-AUDIT.md`,
`scripts/test-fuzzfix13.py`, `scripts/flash-plan.py` (fixed),
`logs/phase-fuzzfix13-fuzz-pre.log`, `logs/phase-fuzzfix13-fuzz-post.log`,
`logs/phase-fuzzfix13-repro.log`, `logs/phase-fuzzfix13-harness.log`,
`logs/phase-fuzzfix13-seed.log`, `logs/phase-fuzzfix13-harness-postclean.log`.
Scratch `tmp/phase-fuzzfix13/` removed and verified absent.
