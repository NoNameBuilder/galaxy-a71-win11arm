# DISPPROXYINF1-AUDIT — staged Graphics INF/driver basename census (GPU priority)

Lane DISPPROXYINF1. LIGHT, read-only trees, no builds/device/network/QEMU.
Python stdlib `os.walk` + CI basename census only (no INF content opened,
0 content rows), `nice -n 10`, ≤45s wall HARD cap (live census 0.56s,
census log). Scratch only `tmp/phase-dispproxyinf1/` (self-cleaned by
harness, verified absent post-cleanup, §4).
Logs: `logs/phase-dispproxyinf1-census.log` (+ harness logs §4).

## Prior quotes (read-first)

SRMDAT1 Graphics scope (`SRMDAT1-AUDIT.md` §1, verbatim):
`| GPU13-Graphics | /home/signalss/galaxy-a71-win11arm/vendor/drivers/Drivers/Graphics | 31 | ZERO | ZERO |`
— 31 files live there (the 27 `.sys`/`.dll` below plus `.cat`/`.inf`/`.mbn`
payloads). SRMDAT1 §3 companions: CI-exact `paneldriver.sys` ZERO,
`bridgedriver.sys` ZERO, `qcdispproxy.sys` ZERO in every §1 scope
(GPU13-Graphics + 10 WIFI3 trees, §3 table).

GPU19SYSROOTU1 (`GPU19SYSROOTU1-AUDIT.md` §1, verbatim decoded UTF-16LE
strings): `\SystemRoot\System32\drivers\qcdispproxy.sys` @0x18a7c0,
`\SystemRoot\System32\drivers\paneldriver.sys` @0x18b270,
`\SystemRoot\System32\drivers\bridgedriver.sys` @0x18b330; plus
`\SystemRoot\system32\qcdxsrmstore.dat` x2 @0x142fd0 / @0x143030.

GPU13SUCALL1 scope (`GPU13SUCALL1-AUDIT.md` §1):
"`vendor/drivers/Drivers/Graphics/**/*.sys|*.dll` — sole subdir `DXKM/`,
**27 files** (1 `.sys` + 26 `.dll`)". This lane's primary scope is that
Graphics dir widened to all files (31, SRMDAT1 basis above).

## Verdict: DISPPROXYINF-BASENAMES-NAMED

In the Graphics scope (`/home/signalss/galaxy-a71-win11arm/vendor/drivers/Drivers/Graphics`,
31 files, sole subdir `DXKM/` with 31 files, root 0 files) the staged
basenames are exactly **1 INF** and **1 SYS** (§1–§2): `qcdx7150.inf`
and `qcdxkm7150.sys`. No INF or SYS basename in Graphics contains any
of panel/proxy/bridge/display (CI substring): flagged x0/x0. The DXKM
trio `paneldriver.sys` / `bridgedriver.sys` / `qcdispproxy.sys` is ZERO
CI-exact in Graphics and re-verified ZERO per name across all 11
SRMDAT1 scopes live (§3), matching SRMDAT1 §3.

## 1. INF basename census — Graphics scope (live actuals, ≤60-row cap)

Scope dir (verbatim): `/home/signalss/galaxy-a71-win11arm/vendor/drivers/Drivers/Graphics`
Files walked: **31**. Extension census over those 31: `.dll` x26,
`.mbn` x2, `.cat` x1, `.inf` x1, `.sys` x1 (26+2+1+1+1=31; the 26+1
matches GPU13's 27 `.sys`/`.dll`).

`*.inf` CI census: occurrences **1**, distinct CI basenames **1**.
Full sorted basename list (stated cap ≤60 rows; actual 1 row):

| # | INF basename (verbatim case) | Rel path in scope | panel/proxy/bridge/display flagged? |
|---|---|---|---|
| 1 | qcdx7150.inf | DXKM/qcdx7150.inf | NO |

Flagged INF rows (CI substring panel|proxy|bridge|display):
**ZERO — empty list**. Per-token Graphics INF counts: panel x0,
proxy x0, bridge x0, display x0.

## 2. SYS basename census — Graphics scope (live actuals, ≤20-row cap)

Same scope dir and 31-file walk. `*.sys` CI census: occurrences **1**,
distinct CI basenames **1**. Full list (for completeness):

| # | SYS basename (verbatim case) | Rel path in scope | panel/proxy/bridge/display flagged? |
|---|---|---|---|
| 1 | qcdxkm7150.sys | DXKM/qcdxkm7150.sys | NO |

Token-flagged SYS rows (panel|proxy|bridge|display, CI substring),
quoted full list (stated cap ≤20 rows; actual 0 rows): **(empty) ZERO**.
Per-token Graphics SYS counts: panel x0, proxy x0, bridge x0,
display x0.

## 3. DXKM trio re-verify — this census basis + SRMDAT1 cross-check

GPU19 strings above name three `\SystemRoot\System32\drivers\…` service
paths. CI-exact basename counts per name:

| Basename | GPU19 string @offset | Graphics (this census) | SRMDAT1 §3 (quoted) | Live 11-scope re-verify |
|---|---|---|---|---|
| qcdispproxy.sys | \SystemRoot\System32\drivers\qcdispproxy.sys @0x18a7c0 | 0 | ZERO | 0 |
| paneldriver.sys | \SystemRoot\System32\drivers\paneldriver.sys @0x18b270 | 0 | ZERO | 0 |
| bridgedriver.sys | \SystemRoot\System32\drivers\bridgedriver.sys @0x18b330 | 0 | ZERO | 0 |

11 SRMDAT1 scopes live re-walked for the trio (same prune rules as
SRMDAT1: `.git` pruned any depth, top-level `Build` pruned only in
a71/uefi, this lane's scratch excluded; file counts are SRMDAT1 §1
floors — galaxy snapshots drift upward, harness asserts ≥ floor,
trio lists asserted exactly empty; census-log snapshot per-scope
INF/SYS occurrences and flagged lists are in the census log only):

| Scope | Dir (verbatim) | SRMDAT1 files (floor) |
|---|---|---|
| GPU13-Graphics | /home/signalss/galaxy-a71-win11arm/vendor/drivers/Drivers/Graphics | 31 |
| WIFI3-galaxy | /home/signalss/galaxy-a71-win11arm | 32392 |
| WIFI3-a71-mainline | /home/signalss/a71-mainline | 183026 |
| WIFI3-a71-uefi | /home/signalss/a71/uefi | 19064 |
| WIFI3-hakios | /home/signalss/a71/hakios | 1816 |
| WIFI3-hakios-devices | /home/signalss/a71/hakios-devices | 1742 |
| WIFI3-artifacts | /home/signalss/a71/artifacts | 5 |
| WIFI3-UniXNU | /home/signalss/a71/UniXNU | 14212 |
| WIFI3-UniXNU-sweet | /home/signalss/a71/UniXNU-sweet | 62 |
| WIFI3-xnu | /home/signalss/a71/xnu-12377-hakios | 11477 |
| WIFI3-xnu-deps | /home/signalss/a71/xnu-12377-hakios-deps | 17611 |

WIFI3-scope total on SRMDAT1 basis: **281407 files** (GPU13 row is a
subset of WIFI3-galaxy, not added). Census-log snapshot (live at
census run, incl. overlap): INF occurrences 3369 / distinct CI 1622,
SYS occurrences 179 / distinct CI 83 across the 11 scopes; broad
flagged SYS distinct x4, all bridge-token (`QCDiagBridge.sys`,
`qcccidbridge7150.sys`, `qcdplbridge7150.sys`, `qcrmnetbridge7150.sys`,
galaxy scope) — none in Graphics. Verdict basis remains §1–§2 exact
Graphics lists plus trio ZERO above.

## 4. Harness

`scripts/test-dispproxyinf1.py` (stdlib only, `os.walk`, `nice -n 10`,
≤45s/run): live re-census asserting Graphics exact (31 files; INF
basenames CI == [`qcdx7150.inf`]; SYS CI == [`qcdxkm7150.sys`];
INF/SYS flagged lists exactly empty; extension census
{`.dll` 26, `.inf` 1, `.sys` 1, `.cat` 1, `.mbn` 2}; trio CI-exact
x0 each), the same 11 SRMDAT1 scopes for §3 (file floors above,
trio x0 per scope, positive controls `qcdxkm7150.sys` in Graphics,
`wlanmdsp.mbn` + `test-dispproxyinf1.py` in galaxy), and this audit's
tokens (verdict `DISPPROXYINF-BASENAMES-NAMED`, Graphics dir, GPU19
`\\SystemRoot` path strings @0x18a7c0/0x18b270/0x18b330 and
`\SystemRoot\system32\qcdxsrmstore.dat` @0x142fd0/0x143030, all
basenames above). `--seed` flips the verdict token (all occurrences,
`DISPPROXYINF-BASENAMES-NAMED`→`DISPPROXYINF-BASENAMES-XAMED`) in a
tmp copy under `tmp/phase-dispproxyinf1/` → FAIL rc1 (expected).
Scratch self-cleaned in all modes; post-cleanup default run PASS rc0
with scratch absent.
Logs: `logs/phase-dispproxyinf1-census.log`,
`logs/phase-dispproxyinf1-harness.log`,
`logs/phase-dispproxyinf1-harness-seed.log`,
`logs/phase-dispproxyinf1-harness-postcleanup.log`.

## 5. Gaps

- Name census only: INF *contents* were not parsed (0 rows opened,
  within the >2-row cap prohibition in reverse) — whether
  `qcdx7150.inf` references the trio/`.dat` internally, copies them,
  or registers the GPU19 services is not decided here (§3 is
  filename absence only, same limitation as SRMDAT1 §5).
- Scoped only: `.git` internals, `a71/uefi/Build`, symlink-dir targets
  (`os.walk` default, not followed), and trees outside the SRMDAT1
  11 scopes were not walked for the trio; §1–§2 basis is Graphics.
- Consumer binding: which registry/service entry consumes each GPU19
  path remains code/data-flow territory (GPU19 §5), untouched here.
