# SRMDAT1-AUDIT — `qcdxsrmstore.dat` staged-file hunt (GPU priority)

Lane SRMDAT1. LIGHT, read-only trees, no builds/device/network/QEMU.
Python stdlib only (`os.scandir` walk + name-match + sha spot on the
GPU19 control), `nice -n 10`, ≤45s wall HARD cap (live walk 0.58s,
census log). Scratch only `tmp/phase-srmdat1/` (self-cleaned by harness,
verified absent post-cleanup, §4).
Logs: `logs/phase-srmdat1-census.log` (+ harness logs §4).

## Prior quotes (read-first)

GPU19SYSROOTU1 (`GPU19SYSROOTU1-AUDIT.md` §1, verbatim decoded strings):
`\SystemRoot\system32\qcdxsrmstore.dat` x2 — @0x142fd0 [0x142fd0,0x14301a)
and @0x143030 [0x143030,0x14307a), len 37 each; companions
`\SystemRoot\System32\drivers\qcdispproxy.sys` @0x18a7c0,
`\SystemRoot\System32\drivers\paneldriver.sys` @0x18b270,
`\SystemRoot\System32\drivers\bridgedriver.sys` @0x18b330. Binary spot:
`vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys`, 2875504 B,
sha256 `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`
(re-verified live by harness §4).

GPU13SUCALL1 scope quote (`GPU13SUCALL1-AUDIT.md` §1): "`vendor/drivers/
Drivers/Graphics/**/*.sys|*.dll` — sole subdir `DXKM/`, **27 files**
(1 `.sys` + 26 `.dll`)". This lane widens that subset to **all files**
under `vendor/drivers/Drivers/Graphics/` recursive (31 files live:
the 27 `.sys`/`.dll` plus `.cat`/`.inf`/`.mbn` payloads) — a superset
of the GPU13 scope, GPU priority first row below.

WIFI3 loose-file method quote (`WIFI3-AUDIT.md` §1): "`fd --no-ignore
-i -t f '<pattern>' <scope>` per pattern … hashes via stdlib sha256",
scope table (10 trees, 264393 files at that time). This lane reuses
the same 10 scope trees with the stdlib equivalent (task-mandated
`os.walk`/name-match family): iterative `os.scandir`, case-insensitive
filename match, `.git` pruned at any depth, top-level `Build` pruned
only in the `a71/uefi` scope (per WIFI3 quote), symlink dirs not
followed, this lane's scratch `tmp/phase-srmdat1/` excluded.

## Verdict: SRMDAT-NOT-ON-DISK

No file named `qcdxsrmstore.dat` (case-insensitive exact) and no file
with `srmstore` in its stem exists in any scope (§1): ZERO per scope.
No companion `paneldriver.sys` / `bridgedriver.sys` / `qcdispproxy.sys`
(CI exact) exists in any scope either (§3): ZERO per name. The `.dat`
path DXKM carries as a UTF-16LE string (GPU19 x2) has no staged file
anywhere scoped; DXKM's three `.sys` service paths likewise name files
absent from the staged trees.

## 1. Filename census per scope (live actuals, ≤45s)

Pattern (stated): CI exact `qcdxsrmstore.dat`, OR CI stem-contains —
lowercased filename stem (before final `.`) contains `srmstore`.
Counts = live files walked per scope (method above); galaxy count is a
census snapshot (concurrent lanes add root files; harness asserts
≥ floor, §4 — zero-hit lists are asserted exact).

| Scope | Dir | Files | dat CI-exact | stem `srmstore` |
|---|---|---|---|---|
| GPU13-Graphics | `/home/signalss/galaxy-a71-win11arm/vendor/drivers/Drivers/Graphics` | 31 | ZERO | ZERO |
| WIFI3-galaxy | `/home/signalss/galaxy-a71-win11arm` | 32392 | ZERO | ZERO |
| WIFI3-a71-mainline | `/home/signalss/a71-mainline` | 183026 | ZERO | ZERO |
| WIFI3-a71-uefi | `/home/signalss/a71/uefi` (excl. top `Build`, `.git`) | 19064 | ZERO | ZERO |
| WIFI3-hakios | `/home/signalss/a71/hakios` | 1816 | ZERO | ZERO |
| WIFI3-hakios-devices | `/home/signalss/a71/hakios-devices` | 1742 | ZERO | ZERO |
| WIFI3-artifacts | `/home/signalss/a71/artifacts` | 5 | ZERO | ZERO |
| WIFI3-UniXNU | `/home/signalss/a71/UniXNU` | 14212 | ZERO | ZERO |
| WIFI3-UniXNU-sweet | `/home/signalss/a71/UniXNU-sweet` | 62 | ZERO | ZERO |
| WIFI3-xnu | `/home/signalss/a71/xnu-12377-hakios` | 11477 | ZERO | ZERO |
| WIFI3-xnu-deps | `/home/signalss/a71/xnu-12377-hakios-deps` | 17611 | ZERO | ZERO |

WIFI3-scope total (GPU13 row is a subset of WIFI3-galaxy, not added):
**281407 files**. Positive controls walked live (harness §4):
`qcdxkm7150.sys` in GPU13-Graphics, `wlanmdsp.mbn` + `test-srmdat1.py`
in WIFI3-galaxy — the walk does find real staged names.

## 2. Found-row sha/magic spot

None applicable: 0 found rows (≤3-file full-sha256 branch and >3-file
size+first-4KiB branch in the task both unused). No file → no size,
no sha256, no first-8B magic hex to quote (`magic: NA-none-found`).

## 3. Paneldriver companion spot (same scopes, §1 walk)

CI-exact filenames `paneldriver.sys`, `bridgedriver.sys`,
`qcdispproxy.sys` — the exact basenames of the GPU19 `.sys` hits
@0x18b270 / @0x18b330 / @0x18a7c0. Result in every §1 scope:
`paneldriver.sys` ZERO, `bridgedriver.sys` ZERO, `qcdispproxy.sys`
ZERO (0 paths, so 0 size/sha rows). DXKM references all three as
`\SystemRoot\System32\drivers\…` service ImagePaths (GPU19 §2 W2/W3)
but no staged copy exists under any scoped tree.

## 4. Harness

`scripts/test-srmdat1.py` (stdlib only, `nice -n 10`, ≤45s/run): live
re-walk of the same 11 scope rows (GPU13-Graphics + 10 WIFI3 trees,
same prune rules) asserting dat/stem/companion hit lists exactly
empty, per-scope file counts ≥ §1 census floors (281407-basis floors
embedded; GPU13-Graphics exact ==31, read-only staged tree), positive
controls (`qcdxkm7150.sys`, `wlanmdsp.mbn`, `test-srmdat1.py` walked),
DXKM control live size 2875504 + full sha256
`02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`
(GPU19 MATCH), and this audit's tokens (verdict `SRMDAT-NOT-ON-DISK`,
`\SystemRoot\system32\qcdxsrmstore.dat`, offsets 0x142fd0/0x143030/
0x18a7c0/0x18b270/0x18b330, all companion names). `--seed` flips the
verdict token (all occurrences, `SRMDAT-NOT-ON-DISK`→`SRMDAT-XOT-ON-DISK`)
in a tmp copy under `tmp/phase-srmdat1/` → FAIL rc1 (expected).
Scratch self-cleaned in all modes; post-cleanup default run PASS rc0
with scratch absent.
Logs: `logs/phase-srmdat1-census.log`,
`logs/phase-srmdat1-harness.log`,
`logs/phase-srmdat1-harness-seed.log`,
`logs/phase-srmdat1-harness-postcleanup.log`.

## 5. Gaps

- Scoped only: `.git` internals, `a71/uefi/Build`, symlink-dir targets,
  and trees outside the GPU13+WIFI3 quotes were not walked; a
  `qcdxsrmstore.dat` inside those would not be seen. Verdict basis is
  exactly §1 scopes/counts.
- Runtime fabrication: whether DXKM constructs the `.dat` name at
  runtime, expects it provisioned by installer/INF copy, or tolerates
  its absence is not decided by a filename census (needs code/INF
  analysis, out of scope).
- Content search: files embedding the bytes `qcdxsrmstore.dat` under a
  different filename (e.g. an INF/catalog) were not content-scanned;
  this lane is filename-only per task.
