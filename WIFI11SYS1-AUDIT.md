# WIFI11SYS1 audit — qcpil7150.sys SHM-client census (phase-wifi11sys1)

Lane WIFI11SYS1. Python stdlib strings only (ASCII `[\x20-\x7e]{4,}` primary,
UTF-16LE `(?:[\x20-\x7e]\x00){4,}` cross-check, WIFI7PIL1/WIFI10SHMTAIL1
method), `nice -n 10`, ≤30s/run. No builds, no device, no network, no QEMU,
no disassemblers. Binary read-only (sha spot-checked live + harness,
identical). Scratch only `tmp/phase-wifi11sys1/` (seed copy, removed,
verified absent). Evidence read first: `WIFI10SHMTAIL1-AUDIT.md` (exe tail
`map-node@0x124d0`, `call_pil_init_image_api_ns@0x12540`, exists →
`faliure creating` → `faliure adding … into map` → call-failure →
`created sucessfully`; proc values `0x%llx`/`0x%x` only, no literal
filename/proc), `WIFI7PIL1-AUDIT.md` (sys path/sha/size below, PIL ×21 /
TZ ×5, `PIL-TZ Interface published`@`0x25f18`, `for image %s`@`0x1ac00`),
`WIFI1-AUDIT.md` (§4 qcsubsys→PIL-TZ→MPSS `wlanmdsp.mbn` load unproven).
Harness: `scripts/test-wifi11sys1.py`. Logs: `logs/phase-wifi11sys1-*.log`.

## Verdict (answer first)

**WIFI11SYS-NO-SHM-TOKENS** (counts basis, §1–§3). Sys binary live
size/sha **MATCH** WIFI7PIL1. ASCII `SHM` ×0, `shm` ×0, `shared` ×0,
`pil_init` ×0, `call_pil` ×0, `peripheral` ×0, `.mbn` ×0 (UTF-16LE CI ×0
for every census token too). The exe-side SHMBridge exists/create/add/
map-node success-error phrases have **no sys-side counterparts** (§3):
`exists`/`creating`/`created`/`adding`/`node`/`bridge` all ×0; the only
`add`/`map` substring hits are three `Mm*` import names. Windows (§2) do
evidence sys's own image-format mechanism — five `for image %s` Error
lines — but that is not an SHM bridge window, so the bridge-evidenced
verdict is not met. Closest non-SHM line: `Request to share subsystem
memory … for image %s` ×1 @`0x1ace8` (quoted §3; `share` ×1 ≠ `shared` ×0).

## 1. Binary + full ASCII census (actuals, live)

| Binary (staged path) | Size B | sha256 (live) | vs WIFI7PIL1 |
|---|---|---|---|
| `vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.sys` | 180496 | `5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826` | **MATCH** |

Strings extracted: 1392 total (ASCII 1325 + UTF-16LE 67) — matches
WIFI7PIL1 string count. Cross-check anchors intact: CI `PIL` ×21, CI `TZ`
×5 (A+U), `PIL-TZ Interface published` @`0x25f18` ×1 (A).

Counts = ASCII runs (string-hits) containing the token. Exact-case and
case-insensitive (CI) both given where the case split matters.

| Token | ASCII exact runs | ASCII CI runs | Offsets (exact/CI, live) |
|---|---:|---:|---|
| `SHM` / `shm` | 0 / 0 | 0 | — none |
| `shared` (`Shared`/`SHARED` exact also 0) | 0 | 0 | — none (`share` alone ×1, §3) |
| `map` (lowercase) / `Map` / `MAP` | 1 / 2 / 0 | 3 | CI: `0x2661c`, `0x26702`, `0x268f2` (all `Mm*` imports, §3) |
| `pil_init` (`PIL_INIT` exact also 0) | 0 | 0 | — none |
| `call_pil` | 0 | 0 | — none |
| `image` (lowercase) / `Image` / `IMAGE` | 15 / 2 / 0 | 16 | exact-lower: `0x1a6f8`, `0x1aa20`, `0x1aad8`, `0x1ab48`, `0x1abb0`, `0x1ac00`, `0x1ac70`, `0x1ace8`, `0x1ad60`, `0x1adc8`, `0x1ae00`, `0x1ae60`, `0x1aea8`, `0x1af00`, `0x1af98`; CI adds `0x1a8a8` (`ImageFileObject`) |
| `peripheral` (`Peripheral`/`PERIPHERAL` exact also 0) | 0 | 0 | — none |
| `wcnss` / `WCNSS` | 0 / 1 | 1 | `0x1cfb8` (upper only) |
| `mpss` / `MPSS` | 0 / 0 | 0 | — none |
| `adsp` / `ADSP` | 0 / 1 | 1 | `0x1cfa8` (upper only) |
| `modem` / `MODEM` (`Modem` exact 0) | 0 / 1 | 1 | `0x1cf98` (upper only) |
| `.mbn` / `.MBN` | 0 / 0 | 0 | — none |

Top counts: `image` CI ×16 runs (15 exact-lowercase; the 16th CI-only run
is `0x1a8a8 'Error: TreeDirectPerformUnlockXpu: ImageFileObject is NULL.'`),
then `map` CI ×3 (Mm imports only), then the three upper-case-only
subsystem-table singletons `MODEM`@`0x1cf98` / `ADSP`@`0x1cfa8` /
`WCNSS`@`0x1cfb8` (0x10-spaced neighbours, WIFI7PIL1 §2a). Lowercase
`wcnss`/`mpss`/`adsp`/`modem` are each ×0 — the subsystem names exist
upper-case only, `mpss` in neither case.

## 2. Windows ±128B — SHM (none) + `for image %s` (relocated)

SHM windows: **none** — first two `SHM`/`shm` hits do not exist (×0 ASCII
exact, ×0 UTF-16LE CI). No window fabricated.

`for image %s` exact substring re-located live ×5: `0x1ab48`, `0x1abb0`,
`0x1ac00`, `0x1ac70`, `0x1ace8`. Window = runs (A+U extraction) whose start
offset lies in `[center−128, center+128]`; every window run is ASCII.
Two centres are quoted so both the first hit and the WIFI7PIL1 headline
hit are pinned: Window A @ first hit `0x1ab48`, Window B @ headline
`0x1ac00`. Total entries 6 (3+3), distinct runs 5, ≤25. Format tokens
per run verbatim (`%llx` ×0 in both windows).

```
-- Window A [0x1aac8, 0x1abc8] center 0x1ab48 (first for-image hit)
0x1aad8 A 'Successfully intiated call to unlock XPU protected memory for image with GUID (partial): %X failed'  [%X]
0x1ab48 A '%s: Error: Tree initialization for ELF file authentication failed with status 0x%X for image %s'  [%s %X %s]
0x1abb0 A '%s: Error: Tree ELF image authentication failed with status 0x%X for image %s'  [%s %X %s]
-- Window B [0x1ab80, 0x1ac80] center 0x1ac00 (WIFI7PIL1 headline hit)
0x1abb0 A '%s: Error: Tree ELF image authentication failed with status 0x%X for image %s'  [%s %X %s]
0x1ac00 A '%s: Error: Request to unlock subsystem memory, TZ processor ID: %d failed with status 0x%X for image %s'  [%s %d %X %s]
0x1ac70 A '%s: Error: Request to define relocatable subsystem memory, TZ processor ID: %d failed with status 0x%X for image %s'  [%s %d %X %s]
```

Image-format context (from the runs above): in the four `%s`-prefixed
lines the image name is the trailing `%s` after `for image ` — a format
parameter, never a literal (no filename follows it; `.mbn` ×0 binary-wide,
§1). The leading `%s:` is the log prefix; status is `0x%X`; the two
distinctive lines carry the proc as `TZ processor ID: %d` (`0x1ac00`,
`0x1ac70`) — sys-side proc is `%d`, matching neither the exe's `0x%llx`
proc values nor any SHM string. Just outside Window B sits the fifth
for-image sibling `0x1ace8` (center+`0xe8`, `0x68` past the window end),
quoted in §3; `0x1ab48` (Window A centre) sits `0x38` before Window B's
start. Five `for image %s` lines total, all `Error:` lines — sys-internal
failure formatting, not a sys→exe request string.

## 3. Bridge class — sys→exe request strings (present quoted / ABSENT)

Token groups mirroring the exe-side WIFI10 tail sequence, ASCII CI runs
in `qcpil7150.sys` unless quoted otherwise.

| Group (exe-side phrase class) | Sys counts | Class + evidence |
|---|---|---|
| exists (`already exists` / `exists` / `already`) | ×0 / ×0 / ×0 | **ABSENT** |
| create (`creating` / `created` / `create`) | ×0 / ×0 / ×0 | **ABSENT** |
| add into map (`adding` / `added`; `add` substring) | ×0 / ×0; `add` ×3 | **ABSENT as bridge phrase** — `add` ×3 are only the Mm imports `'MmGetSystemRoutineAddress'` @`0x26652`, `'MmAddPhysicalMemory'` @`0x266ba`, `'MmGetPhysicalAddress'` @`0x26762` (two are `Address` false positives) |
| map-node (`map` substring; `map node` / `node`) | `map` ×3; ×0 / ×0 | **ABSENT as bridge phrase** — `map` ×3 are only `'MmUnmapIoSpace'` @`0x2661c`, `'MmMapIoSpaceEx'` @`0x26702`, `'MmMapLockedPagesSpecifyCache'` @`0x268f2` |
| bridge failure/success phrases (`SHMBridge` / `bridge`; `Failure finding…`; `faliure`; `failure`; `finding`; `sucessfully` sic) | all ×0 | **ABSENT** |
| generic success/error (non-bridge) | `successfully` ×2; `Error` ×9 | Present but non-bridge: `successfully` @`0x1aad8` (XPU unlock, §2) + @`0x1ae60`; `Error` @`0x1a850`, `0x1a8a8`, `0x1a8e8`, `0x1a920` + the five `for image %s` lines (§2) — none mentions SHM/bridge/map-node |
| pil-init call (`pil_init` / `call_pil`, §1) | ×0 / ×0 | **ABSENT** — no sys counterpart to exe `call_pil_init_image_api_ns`@`0x12540` |
| share request (closest non-SHM) | `share` ×1; `shared` ×0 | Present, **not** SHM-bridge: `'%s: Error: Request to share subsystem memory failed with status 0x%X  for image %s'` @`0x1ace8` (two spaces before `for`, sic) — a TZ subsystem-memory error format with the trailing image `%s` (§2), no create/add/map-node vocabulary |

Reading (strings only): the sys string table carries none of the
SHMBridge vocabulary the exe logs (`exists`/`creating`/`adding`/
`created sucessfully`/map-node) — sys neither names the bridge nor
repeats the exe's create/add tail. If sys talks to the exe at all, the
string-visible channel is the PIL-TZ interface published @`0x25f18`
(`GUID_TREE_SK_INTERFACE` arrival @`0x25e88`, WIFI7PIL1 §2a) with
image/proc passed as `%s`/`%d` format parameters inside sys's own error
lines — strings cannot prove a nameless binary protocol, only this
literal absence. Verdict stays counts-basis: **WIFI11SYS-NO-SHM-TOKENS**.

## 4. Harness

`scripts/test-wifi11sys1.py` (stdlib only, `nice -n 10`, ≤30s/run): live
sys size+sha pin (MATCH WIFI7PIL1, 180496 B); string totals (1392 =
ASCII 1325 + UTF16 67) and PIL ×21 / TZ ×5 / `PIL-TZ Interface
published`@`0x25f18` anchors; §1 census asserts (exact + CI counts and
offsets for every token incl. `image` ×15/×16 lists, upper-only
`WCNSS`/`ADSP`/`MODEM` ×1 each, rest ×0); UTF-16LE CI ×0 for all census
tokens; §2 SHM-window absence + `for image %s` ×5 relocation, Window A
`[0x1aac8,0x1abc8]` and Window B `[0x1ab80,0x1ac80]` exact 3-run equality
with per-run format tokens; §3 bridge-group asserts (ABSENT groups ×0,
`add`/`map` Mm-import verbatim runs, generic `successfully` ×2 / `Error`
×9 offsets, share line @`0x1ace8`); this audit's tokens (verdict, sha,
quoted runs). `--seed` copies this audit into `tmp/phase-wifi11sys1/`,
flips `for image %s` → `for image %z` in the copy → token check must
FAIL rc1 (expected). Scratch removed on exit in all modes; normal mode
asserts scratch absent. Logs: `logs/phase-wifi11sys1-census.log`
(pre-parse sha + census/windows, read-only),
`logs/phase-wifi11sys1-harness.log` (PASS rc0),
`logs/phase-wifi11sys1-seed.log` (FAIL rc1, expected),
`logs/phase-wifi11sys1-harness-postcleanup.log` (PASS rc0 after cleanup,
scratch absent).
