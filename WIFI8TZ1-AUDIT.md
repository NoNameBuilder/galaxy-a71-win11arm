# WIFI8TZ1 audit — QcSkExt7150.exe TZ_PIL_INIT context windows (phase-wifi8tz1)

Lane WIFI8TZ1. Python stdlib strings only (ASCII `[\x20-\x7e]{4,}` +
UTF-16LE `(?:[\x20-\x7e]\x00){4,}`, WIFI7PIL1 method), `nice -n 10`,
≤30s/run. No builds, no device, no network, no QEMU, no disassemblers.
Binary read-only (sha spot-checked in census + harness, identical).
Scratch only `tmp/phase-wifi8tz1/` (census + seed copy, removed,
verified absent). Evidence read first: `WIFI7PIL1-AUDIT.md` §2b
(`TZ_PIL_INIT_ID(0x%llx)` @`0x11c40`, `for proc 0x%llx` @`0x12510`,
SCM ×1 @`0x117a0`, TZ ×38, PIL ×62, FRAGMENT-OR-FORMAT),
`WIFI1-AUDIT.md` §4 (qcsubsys→PIL-TZ→MPSS `wlanmdsp.mbn` load unproven;
WCNSS/MPSS claims), `GPU2SYS1-AUDIT.md` (VedPil method/background;
VedPil ×0 here too). Harness: `scripts/test-wifi8tz1.py`.
Logs: `logs/phase-wifi8tz1-*.log`.

## Verdict (answer first)

**WIFI8TZ-INITSEQUENCE-NAMED** (per-window tables §2–§5) **with gaps
listed** (§6). The ±256B string windows name an init sequence in file
order: W1 = `Received SMC TZ_PIL_INIT_ID` → success/error pair
(`TZ_PIL_INIT_ID(0x%llx)`), then the next SMC case
`TZ_PIL_AUTH_RESET_ID`; W2 = `Received SMC TZ_PIL_INIT_ID for proc
0x%llx` → `call_pil_init_image_api_ns` → SHMBridge already-exists /
create / add-to-map error strings. **No literal proc/subsys id string**
(`MPSS`/`WCNSS`/`MDSP`/`ADSP`/`GPU`/`SUBSYS`) occurs in either PIL
window (or the SCM window): proc identity exists only as numeric format
parameters `0x%llx` / `0x%x` (W1 `%llx` ×5, W2 `%llx` ×4 + `%x` ×3;
`%d` ×0 in all windows). Which numeric id is WCNSS/MPSS cannot be derived
from strings — WIFI1/WIFI7PIL1 unproven link unchanged.

## 1. Binary + token relocation (actual offsets, live)

| Binary (staged path) | Size B | sha256 (live) | strings |
|---|---|---|---|
| `vendor/drivers/Drivers/SOC/HexagonLoader/QcSkExt7150.exe` | 151800 | `6a0a2d71d19da0a5d9c8ce76b97ec792bc2980bc18ff5945e31b6a54a24d1b81` | 1294 (1250 A + 44 U) |

Token counts = CI substring hits over extracted strings (WIFI7PIL1
method). Windows = strings whose start offset lies in
`[center−256, center+256]` (W3: `±128`).

| Token (CI) | Hits | Offsets (actual) |
|---|---:|---|
| `TZ_PIL_INIT_ID(0x%llx)` | 2 | `0x11c40`, `0x11c90` |
| `TZ_PIL_INIT_ID` | 5 | `0x11c18`, `0x11c40`, `0x11c90`, `0x12510`, `0x12708` |
| `for proc 0x%llx` | 5 | `0x12510`, `0x12560`, `0x12708`, `0x12b78`, `0x12d10` |
| `SCM` | 1 | `0x117a0` |
| `TZ` | 38 | (WIFI7PIL1 count reconfirmed) |
| `PIL` | 62 | (WIFI7PIL1 count reconfirmed) |
| `SUBSYS` | 20 | binary-wide only; first `0x11f50` `INFO: Received SMC TZ_PIL_IS_SUBSYS_SUPPORTED_ID.` — between W1 and W2, in neither window |
| `GPU` | 2 | binary-wide only: `0x18520 'gpu_ucode_set_state'`, `0x2354f 'GPupA'` — in neither window |
| `MPSS` / `WCNSS` / `MDSP` / `ADSP` | 0 / 0 / 0 / 0 | absent binary-wide |
| `VedPil` / `wlanmdsp` / `.mbn` | 0 / 0 / 0 | absent binary-wide (unchanged) |

Both anchor tokens re-located at exactly the WIFI7PIL1 offsets
(`0x11c40`, `0x12510`); no offset drift.

## 2. Window W1 — ±256B around `0x11c40` (8 runs, range `[0x11b40,0x11d40]`)

All runs ASCII. Quoted verbatim (`faliure`-style misspellings none here):

```
0x11b40 A 'PROFILE:: HYP_MEM_PROTECT_ASSIGN : Took %lld usec'
0x11b80 A 'ERROR: Processing SMC Id 0x%llx failed in process_hyp_mem_protect_assign.'
0x11bd0 A 'INFO: HYP_MEM_PROTECT_ASSIGN (0x%llx) successfully completed in SKExt.'
0x11c18 A 'INFO: Received SMC TZ_PIL_INIT_ID.'
0x11c40 A 'INFO: SMC Id TZ_PIL_INIT_ID(0x%llx) successfully completed in SKExt.'
0x11c90 A 'ERROR: SMC Id TZ_PIL_INIT_ID(0x%llx) failed with error code 0x%x.'
0x11cd8 A 'INFO: Received SMC TZ_PIL_AUTH_RESET_ID.'
0x11d10 A 'INFO: SMC Id TZ_PIL_AUTH_RESET_ID(0x%llx) successfully completed in SKExt.'
```

Just outside: `0x11b10 A 'INFO: Received SMC HYP_MEM_PROTECT_ASSIGN.'`
(−0x130 from center) before, and
`0x11d60 A 'ERROR: SMC Id TZ_PIL_AUTH_RESET_ID(0x%llx) failed with error code 0x%x.'`
(+0x120 from center, 0x20 past window end) after — W1 cuts the
AUTH_RESET case mid-pattern.

## 3. Window W2 — ±256B around `0x12510` (9 runs, range `[0x12410,0x12610]`)

All runs ASCII:

```
0x12430 A 'RemoveFromSHMBridgeMap'
0x12450 A '%s: ERROR: Remove API called before adding any SS->SHMBridge map entries.'
0x124a0 A '%s: INFO: Deleting Node 0x%llx proc 0x%x'
0x124d0 A '%s: ERROR: Failure finding SHMBridge map node(proc:0x%llx).'
0x12510 A 'Received SMC TZ_PIL_INIT_ID for proc 0x%llx.'
0x12540 A 'call_pil_init_image_api_ns'
0x12560 A '%s: ERROR: A valid SHMBridge already exists for proc 0x%llx, PIL_INIT_ID call made before teardown.'
0x125c8 A '%s: ERROR: faliure creating SHMBridge (retval:0x%x).'
0x12600 A '%s: ERROR: faliure adding SHMBridge info into map.(retval:0x%x).'
```

(`faliure` sic in both quoted strings.) Just outside (+0x140 from
center): `0x12650 A '%s: ERROR: Failure calling pil_init_image_api_ns(retval:0x%x).'`,
then the handler close `0x12708 A 'Finished SMC TZ_PIL_INIT_ID for proc 0x%llx.'`
(+0x1f8) — both outside the ±256B window.

## 4. Proc + format tokens per window

CI substring hits per window (literal id strings first, then formats):

| Token | W1 @`0x11c40` ±256 (8 runs) | W2 @`0x12510` ±256 (9 runs) | W3 SCM @`0x117a0` ±128 (6 runs, §5) |
|---|---|---|---|
| `MPSS` | 0 | 0 | 0 |
| `WCNSS` | 0 | 0 | 0 |
| `MDSP` | 0 | 0 | 0 |
| `ADSP` | 0 | 0 | 0 |
| `GPU` | 0 | 0 | 0 |
| `SUBSYS` | 0 | 0 | 0 |
| `proc` (substring) | 1 — `Processing` @`0x11b80` only; no standalone proc clause | 4 — `proc 0x%x` @`0x124a0`, `(proc:0x%llx)` @`0x124d0`, `for proc 0x%llx` @`0x12510`, `for proc 0x%llx` @`0x12560` | 0 |
| `PIL` / `TZ` / `SMC` | 5 / 5 / 6 | 3 / 1 / 1 | 0 / 0 / 1 |
| `%llx` | 5 | 4 | 0 |
| `%x` | 1 | 3 | 0 |
| `%lld` | 1 | 0 | 0 |
| `%s` | 0 | 6 | 5 |
| `%d` | 0 | 0 | 0 |
| format total | 7 | 13 | 5 |

Per-run format detail: W1 — `%lld` @`0x11b40`; `%llx` @`0x11b80`,
`0x11bd0`, `0x11c40`, `0x11c90`, `0x11d10`; `%x` (error code) @`0x11c90`.
W2 — `%s` prefix ×6 (`0x12450`, `0x124a0`, `0x124d0`, `0x12560`,
`0x125c8`, `0x12600`); `%llx` @`0x124a0`, `0x124d0`, `0x12510`,
`0x12560`; `%x` @`0x124a0` (proc), `0x125c8`, `0x12600` (retval).
W3 — `%s` ×5 only (`0x11768` ×2, `0x117a0`, `0x11800` ×2).

**Proc ids found? No literal ids.** In W1/W2 the proc is carried only by
`0x%llx` (SMC id / proc) and `0x%x` (proc @`0x124a0`); no string in
either window spells MPSS, WCNSS, MDSP, ADSP, GPU (any case), or SUBSYS.
Binary-wide `SUBSYS` ×20 and `GPU` ×2 exist (§1) but sit outside both
windows (nearest SUBSYS `0x11f50`, between W1 and W2).

## 5. SCM window W3 — ±128B around `0x117a0` (6 runs, range `[0x11720,0x11820]`)

```
0x11748 A 'QcSkExt8180.exe'
0x11758 A 'DoSecureMode'
0x11768 A '%s: INFO: STARTING ETW LOGGING FOR QCSK EXTENSION: %s'
0x117a0 A '%s: ERROR: First SMC to SKExtension is not memory donate SMC from SCM driver.'
0x117f0 A '1.0.2160.0000'
0x11800 A 'INFO: TRUSTLET %s LAUNCHED WITH VERSION %s.'
```

Relation to PIL windows (file order + distances, all live):
W3 center `0x117a0` precedes W1 center `0x11c40` by `0x4a0` (1184 B)
and W2 center `0x12510` by `0xd70`; W1→W2 center distance `0x8d0`.
Windows are disjoint: W3 ends `0x11820`, W1 starts `0x11b40`
(gap `0x320`); W1 ends `0x11d40`, W2 starts `0x12410` (gap `0x6d0`).
W3 contains ×0 `PIL`/`TZ`/`proc` runs — the sole SCM hit couples `SMC`
+ `SCM driver` in a memory-donate bootstrap gate string, not a PIL-init
string. Preceding run just outside W3:
`0x116e0 A 'ERROR: Exception occurred in processing SMC (0x%llx) at address (0x%llx) with exception code(0x%x).'`

## 6. Init-sequence order (strings file order only — not execution proof)

Ordered run lists (§2/§3) are the evidence; reading them in offset order:

1. W1: HYP_MEM_PROTECT_ASSIGN profile/failure/success
   (`0x11b40`–`0x11bd0`), then `Received SMC TZ_PIL_INIT_ID`
   (`0x11c18`), success (`0x11c40`) / failure (`0x11c90`) pair, then
   `Received SMC TZ_PIL_AUTH_RESET_ID` (`0x11cd8`) + success (`0x11d10`).
2. W2: SHMBridge-map remove/delete logging (`0x12430`–`0x124d0`), then
   `Received SMC TZ_PIL_INIT_ID for proc 0x%llx` (`0x12510`),
   `call_pil_init_image_api_ns` (`0x12540`), already-exists error
   (`0x12560`), SHMBridge create failure (`0x125c8`), add-to-map
   failure (`0x12600`). Handler tail outside window: failure calling
   `pil_init_image_api_ns` (`0x12650`), `Finished SMC TZ_PIL_INIT_ID
   for proc 0x%llx` (`0x12708`).

File order names the sequence (received → call → bridge create/add →
finished; dispatch success/error pairs); it does not prove runtime
execution order or bind any numeric proc id to a named subsystem.

Gaps: (a) no literal proc/subsys id in any window (§4); (b) `%d` ×0 —
ids are `0x%llx`/`0x%x` only; (c) both windows cut their following case
(W1 AUTH_RESET error `0x11d60`; W2 call-failure/finished
`0x12650`/`0x12708`); (d) SCM gate (W3) is file-before both PIL windows
but strings-only adjacency cannot prove it gates them at runtime.

## 7. Harness

`scripts/test-wifi8tz1.py` (stdlib only, `nice -n 10`, ≤30s/run): live
exe size+sha pin; strings re-extraction (1294 total); token relocation
(`TZ_PIL_INIT_ID(0x%llx)` ×2 @`0x11c40`/`0x11c90`, `for proc 0x%llx` ×5,
`SCM` ×1 @`0x117a0`, TZ ×38, PIL ×62, SUBSYS ×20, GPU ×2,
MPSS/WCNSS/MDSP/ADSP ×0); exact ±256B window equality (W1 8 runs,
W2 9 runs) and ±128B SCM window (6 runs); per-window proc/format counts
(§4 table incl. `%d` ×0, literal-id ×0); distances
(`0x11c40−0x117a0 = 0x4a0`); outside-window tail strings
(`0x11d60`, `0x12650`, `0x12708`); this audit's tokens (verdict, sha,
quoted runs). `--seed` copies this audit into `tmp/phase-wifi8tz1/`,
flips `for proc 0x%llx.` → `for proc 0x%zzz.` in the copy → token check
must FAIL rc1 (expected). Scratch removed on exit in all modes. Logs:
`logs/phase-wifi8tz1-census.log` (pre-parse sha + windows, read-only),
`logs/phase-wifi8tz1-harness.log` (PASS rc0),
`logs/phase-wifi8tz1-seed.log` (FAIL rc1, expected),
`logs/phase-wifi8tz1-harness-postcleanup.log` (PASS rc0 after cleanup,
scratch absent).
