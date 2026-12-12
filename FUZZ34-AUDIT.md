# FUZZ34-AUDIT — fuzz of scripts/wim-stage.py (first fuzz of this tool)

Lane FUZZFIX34, seed 20261246, nice -n 10, per-case timeout 2s, no emulation/builds/real ISO/WIM.

## Identity / interface (quoted from live tool)

- Exact path/name as tasked: `scripts/wim-stage.py`. Start sha256
  `1d4825c7c6347450959b9ccfbbcdfcd20c23efb70012b1b7aa51d2bd23a83042` (215 lines).
- Docstring contract (L14-17 orig): `apply --wim X --index N --out DIR`,
  `inject --tree DIR --drivers DIR`, `update --tree DIR --wim X [--index N] [--out-wim Y]`;
  `--index` is `type=int, default=1` on apply (orig L197) and update (orig L207).
- Index guard orig: only `if a.index < 1: FAIL --index must be >= 1` (apply L75-77, update L160-162).
  No upper bound vs WIM image count.
- Member path handling orig: **none in this script**. Apply is one subprocess call
  `wimlib-imagex apply <wim> <index> <out> --no-acls` (orig L86); update builds a
  wimlib command file next to the target WIM (orig L178-182). The script contains
  no WIM parser, no member-path join, no decompression. Traversal/decompress-bomb
  classes inside a crafted WIM binary are `wimlib-imagex` 1.14.5's domain, reached
  here only as bytes fed to wimlib (see Limits).
- Size guards orig: none in script (no size caps anywhere in file).
- SUITEFIX2 boundary (SUITEFIX2-AUDIT.md L46-48): "the preinj product leg stays
  harness-side: index selection is owned by `scripts/wim-stage.py apply --index`
  L197"; current builder CLI `--iso/--out/--execute/--allow-small-iso/--size-bytes/--force`
  has no `--wim-index` (builder rejects it rc1/recognized-by-argparse-group in that lane).
- PRODIMG1 boundary (PRODIMG1-AUDIT.md L133-138): prodimg is stdlib GPT-only —
  "ISO/WIM/ESD payload handling is beyond this stdlib-only tool ... apply
  `install.wim` to an NTFS Windows partition (wimlib+ntfs-3g host step)". WIM
  extraction is NOT implemented in prodimg; wim-stage is the separate owner.
  FUZZFIX28-AUDIT.md contains no WIM/wim-stage surface (grep: no matches).

## Fixtures / method

Real synthetic WIMs generated with host `wimlib-imagex capture/append --compress=none`
(same method as scripts/test-wim-stage.py): 1-image `one.wim`, 2-image `two.wim`
(index-2 leg), plus `sym.wim` whose source tree carries an absolute symlink, a
relative `../../../sentinel-outside` symlink, and a dir-symlink to a sentinel dir
holding `pwned.txt`. All payloads ≤ ~20 KiB. Applied trees via wimlib directly for
inject/update setups. Per-case sentinel dirs + fixture-tree hash snapshots
(`snap()`: relpath → kind/sha/link-target, symlinks not followed); shared fixtures
hash-compared before/after every case; tool subprocess timeout 2s, cwd=case dir.
Scratch only `tmp/phase-fuzzfix34/` (removed at lane end, verified absent).
Real `out/` never referenced (read-only honored; nothing written there).

Oracle: rc ∈ {0} for valid templates, {1} for refusals, {2} argparse-group for CLI
parse cases (incl. `--help` rc0), {0,1,2} only for explicitly `any` templates;
no Traceback; no timeout; no sentinel/fixture change; refusals leave watched
tree/WIM/out-dir unchanged; rc0 extracted files hash-equal to fixture tree.

## Counts (169 case-functions, seed 20261246, pre-fix run 14.2s)

| kind | count | content |
|---|---|---|
| A index lies (apply) | 18 | 0/-1/-999/999/10^30/hex/float/empty/`1_0`/`+1`/`01`/space-padded, idx2-of-2, idx3-of-2, duplicate flags both orders, missing (default 1) |
| B WIM bytes | 48 | truncations 0/10/208B/half/99%/−1B (6), 36 seeded byte-flip mutations, garbage empty/text/random-4KiB (3), `--wim` is dir (1), `--wim` is fifo no-hang (1), symlink-member WIM (1) |
| D apply fs | 9 | out=file/non-empty/dangling-symlink/symlink→file/symlink→empty-dir(ok)/parent-is-file/deep-missing-parents(ok)/out==wim/unreadable-out-dir |
| E inject | 22 | valid, name-collision rename, tree/sys32/drivers missing, drivers=file, no-inf, dest=file/dest=symlink→sentinel/dest=dangling, pkg fifo, pkg broken symlink, pkg file-symlink, pkg dir-symlink, pkg symlink cycle, repo=file, repo symlink-escape ×2, drivers==tree overlap, drivers-ancestor overlap, `.git` skip, unreadable subdir |
| F update | 24 | valid in-place/--out-wim/deep-parent, idx0, idx999 (copy+in-place), idx2-of-2, idx3-of-2, wim/tree/repo missing-or-empty, --out-wim=file-dir/parent-file/==wim/symlink→wim/existing-file, wim in read-only dir, pkg newline name, pkg space+quote name, pkg symlink-escape, pkg broken-only, repo=file, pkg fifo |
| G CLI parse | 8 | no-args/bad-subcommand/missing/unknown/extra → rc2 group; `--help`/`apply --help` → rc0 |
| H token soup | 40 | seeded random arg tokens over all subcommands (update always on case copies) |

Pre-fix result: `cases=169 violations=29 elapsed=14.2s` (logs/phase-fuzzfix34-pre.log).
One of the 29 is a fuzzer bug (`HARNESS-EXC` setting `_sent` attr on Path in
e-dest-is-symlink setup; case never ran pre-fix — fixed in fuzzer, PASS post-fix;
its pre-fix behavior is the same `shutil.rmtree(symlink)` path proven by
e-dest-is-file/e-dest-dangling). 28 tool violation lines, grouped in FUZZFIX34-AUDIT.md.
No TIMEOUTs pre-fix: Python 3.14 `copytree` rejects fifos with `shutil.Error`
instead of hanging (still a Traceback + partial copy). No corrupt-accepts: all 36
byte flips either refused rc1 or extracted byte-identical (0 mismatched-file notes).
Symlink-member WIM: wimlib extracted all 3 links as links inside out, sentinel intact.

## Limits (precise, honest partial on wimlib-owned paths)

1. **WIM-internal parser paths unfuzzable through this tool**: LZX/XPRESS member
   decompression, decompress-bomb declared sizes, overlapping WIM resource offsets,
   hostile member names (`../evil`, absolute, backslash) inside a crafted WIM
   binary, entry-count lies in the metadata table. This script has zero parser
   code; coverage here is mutations/truncations fed *through* the tool to
   wimlib-imagex 1.14.5 apply/info. A hostile-WIM corpus would fuzz wimlib, not
   wim-stage, and needs a crafted-WIM generator (not the `capture` fixtures above).
2. Member-traversal via *symlink members* WAS reachable and tested (sym.wim):
   wimlib extracts them as symlinks inside `--out`; nothing written through them
   by apply. The tool-side write-through risk is inject/update following
   symlinks in a staged tree — tested and violated pre-fix (see FUZZFIX34).
3. Update command-file newline injection: crafted pkg names (`evil\ndelete`,
   `RealPkg x\ndelete 1\nz`) were attempted. wimlib aborts the whole command file
   parse ("Not enough arguments" / "Missing closing quote", rc255→tool rc1,
   WIM unchanged) before any injected line executes. No exploitation observed;
   explicit newline refuse added anyway as defense (see FUZZFIX34).
4. TOCTOU races (swap path between check and use) not tested; single-user CLI.
5. argparse rc2 retained as the {2} group per oracle contract; `--help` rc0.
