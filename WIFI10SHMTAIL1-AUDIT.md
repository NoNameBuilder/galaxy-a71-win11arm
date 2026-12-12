# WIFI10SHMTAIL1 audit — QcSkExt7150.exe SHMBridge create/add tail (phase-wifi10shmtail1)

Lane WIFI10SHMTAIL1. Python stdlib strings only (ASCII `[\x20-\x7e]{4,}` +
UTF-16LE `(?:[\x20-\x7e]\x00){4,}`, WIFI9SHM1/WIFI8TZ1 method), `nice -n 10`,
≤30s/run. No builds, no device, no network, no QEMU, no disassemblers.
Binary read-only (sha spot-checked live + harness, identical).
Scratch only `tmp/phase-wifi10shmtail1/` (seed copy, removed, verified absent).
Evidence read first: `WIFI9SHM1-AUDIT.md` (exe sha/size `151800` /
`6a0a2d71d19da0a5d9c8ce76b97ec792bc2980bc18ff5945e31b6a54a24d1b81`,
SHMBridge CI ×43, W4 ±128B @`0x12540` runs `0x124d0`/`0x12510`/`0x12540`/`0x12560`,
create/add tail outside W4 @`0x125c8`/`0x12600`/`0x12650`),
`WIFI8TZ1-AUDIT.md` (W2 ±256B @`0x12510`, 9 runs `0x12430`–`0x12600`,
`faliure` sic). Harness: `scripts/test-wifi10shmtail1.py`.
Logs: `logs/phase-wifi10shmtail1-*.log`.

## Verdict (answer first)

**WIFI10SHMTAIL-SEQUENCE-COMPLETE** (full ordered tail, §3; front-edge
context §4). Both anchors re-located live at exactly the WIFI9SHM1 headline
offsets — `Failure finding SHMBridge map node` @`0x124d0` and
`call_pil_init_image_api_ns` @`0x12540` — **MATCH, no drift**. Extended window
`[0x124d0-256, 0x12540+1024]` = `[0x123d0, 0x12940]` holds 23 runs (§2, ≤60),
crossing the old W4 end `0x125c0` after just one tail run (`0x12560` exists).
Ordered tail after `call_pil_init_image_api_ns`: already-exists (`0x12560`) →
faliure creating (`0x125c8`) → faliure adding … into map (`0x12600`) → failure
calling `pil_init_image_api_ns` (`0x12650`) → faliure deleting (`0x12690`) →
failure deleting … from map (`0x126c8`) → `Finished SMC TZ_PIL_INIT_ID`
(`0x12708`), then the next AUTH_RESET handler through `Finished SMC
TZ_PIL_AUTH_RESET_ID` @`0x12940` (exactly the window end; next run `0x12988`
is the following `call_pil_mem_area_api_ns` handler). `destroy`/`resume`
runs in the tail: ×0 each. No literal proc/image filename: proc values are
`0x%llx`/`0x%x` only, and `%s` in the window is the `'%s: '` log prefix only
(§4).

## 1. Binary + anchor relocation (actuals, live)

| Binary (staged path) | Size B | sha256 (live) |
|---|---|---|
| `vendor/drivers/Drivers/SOC/HexagonLoader/QcSkExt7150.exe` | 151800 | `6a0a2d71d19da0a5d9c8ce76b97ec792bc2980bc18ff5945e31b6a54a24d1b81` |

| Anchor string | Live offset | WIFI9SHM1 headline | Result |
|---|---|---|---|
| `%s: ERROR: Failure finding SHMBridge map node(proc:0x%llx).` | `0x124d0` A | `0x124d0` (W4 first run) | MATCH |
| `call_pil_init_image_api_ns` | `0x12540` A | `0x12540` (W4 third run, exact ×1) | MATCH |

`call_pil_init_image_api_ns` exact-case hits binary-wide: ×1 A @`0x12540`
(unchanged). Extended window = runs whose start offset lies in
`[0x123d0, 0x12940]` inclusive (256B before map-node hit to 1024B after
pil-init hit). WIFI9SHM1 W4 = `[0x124c0, 0x125c0]` (±128B @`0x12540`).

## 2. Extended window — 23 runs in file order (W4 boundary marked)

All runs ASCII. `-- W4 start 0x124c0` / `-- W4 end 0x125c0` mark the
WIFI9SHM1 ±128B window edges inside the extended window.

```
0x123d8 A 'GetSHMBridgeID'
0x123f0 A '%s: WARN: Cannot find SHMBridges for given proc_type (0x%llx).'
0x12430 A 'RemoveFromSHMBridgeMap'
0x12450 A '%s: ERROR: Remove API called before adding any SS->SHMBridge map entries.'
0x124a0 A '%s: INFO: Deleting Node 0x%llx proc 0x%x'
-- W4 start 0x124c0 (WIFI9SHM1 ±128B around 0x12540 begins)
0x124d0 A '%s: ERROR: Failure finding SHMBridge map node(proc:0x%llx).'
0x12510 A 'Received SMC TZ_PIL_INIT_ID for proc 0x%llx.'
0x12540 A 'call_pil_init_image_api_ns'
0x12560 A '%s: ERROR: A valid SHMBridge already exists for proc 0x%llx, PIL_INIT_ID call made before teardown.'
-- W4 end 0x125c0 (runs above this line: §2 tail starts just outside W4)
0x125c8 A '%s: ERROR: faliure creating SHMBridge (retval:0x%x).'
0x12600 A '%s: ERROR: faliure adding SHMBridge info into map.(retval:0x%x).'
0x12650 A '%s: ERROR: Failure calling pil_init_image_api_ns(retval:0x%x).'
0x12690 A '%s: ERROR: faliure deleting SHMBridge (retval:0x%x).'
0x126c8 A '%s: ERROR: failure deleting SHMBridge from map (retval:0x%x).'
0x12708 A 'Finished SMC TZ_PIL_INIT_ID for proc 0x%llx.'
0x12738 A 'call_pil_auth_reset_api_ns'
0x12760 A '%s: INFO: Received SMC TZ_PIL_AUTH_RESET_ID for proc_type 0x%llx.'
0x127b0 A '%s: ERROR: Failure retrieving bridge node to get mem area info.'
0x127f8 A '%s: INFO: SHMBridge created sucessfully for proc:0x%llx'
0x12840 A '%s: ERROR: Failure bringing subsystem (0x%llx) out of reset (err code:0x%x).'
0x12890 A '%s: ERROR: faliure deleting SHMBridge from ret_valmap (retval:0x%x).'
0x128e0 A '%s: ERROR: Cannot find SHMBridge info for the subsystem(internal error) proc:0x%llx.'
0x12940 A '%s: INFO: Finished SMC TZ_PIL_AUTH_RESET_ID for proc_type 0x%llx.'
```

W4 subset inside the extended window = exactly the 4 WIFI9SHM1 W4 runs
(`0x124d0`, `0x12510`, `0x12540`, `0x12560`). Pre-W4 extended runs: 5
(`0x123d8`–`0x124a0`). Post-W4 tail runs: 14 (`0x125c8`–`0x12940`, starting
`0x8` past W4 end). Window end `0x12940` is itself a run start; next run
after the window is `0x12988 'call_pil_mem_area_api_ns'` (+`0x48`).

## 3. Tail sequence after `call_pil_init_image_api_ns` (file order)

16 tail runs including the pil-init anchor itself (15 strictly after it).
Categories flag keyword runs; format tokens are `%s`/`%llx`/`%x`/`%d`
occurrences in the run verbatim. `faliure`/`sucessfully` sic.

| # | Offset | Category | Run (verbatim) | Formats |
|---|---|---|---|---|
| 0 | `0x12540` | anchor | `call_pil_init_image_api_ns` | — (none) |
| 1 | `0x12560` | exists + ERROR | `%s: ERROR: A valid SHMBridge already exists for proc 0x%llx, PIL_INIT_ID call made before teardown.` | `%s` `%llx` |
| 2 | `0x125c8` | create-fail (`creating`) + ERROR | `%s: ERROR: faliure creating SHMBridge (retval:0x%x).` | `%s` `%x` |
| 3 | `0x12600` | add-fail (`adding` … map) + ERROR | `%s: ERROR: faliure adding SHMBridge info into map.(retval:0x%x).` | `%s` `%x` |
| 4 | `0x12650` | call-fail + ERROR (`pil_init_image`) | `%s: ERROR: Failure calling pil_init_image_api_ns(retval:0x%x).` | `%s` `%x` |
| 5 | `0x12690` | delete-fail (`deleting`) + ERROR | `%s: ERROR: faliure deleting SHMBridge (retval:0x%x).` | `%s` `%x` |
| 6 | `0x126c8` | delete-from-map-fail + ERROR | `%s: ERROR: failure deleting SHMBridge from map (retval:0x%x).` | `%s` `%x` |
| 7 | `0x12708` | finished | `Finished SMC TZ_PIL_INIT_ID for proc 0x%llx.` | `%llx` |
| 8 | `0x12738` | next handler anchor | `call_pil_auth_reset_api_ns` | — (none) |
| 9 | `0x12760` | received (next handler) | `%s: INFO: Received SMC TZ_PIL_AUTH_RESET_ID for proc_type 0x%llx.` | `%s` `%llx` |
| 10 | `0x127b0` | node + ERROR | `%s: ERROR: Failure retrieving bridge node to get mem area info.` | `%s` |
| 11 | `0x127f8` | create-success (`created`) | `%s: INFO: SHMBridge created sucessfully for proc:0x%llx` | `%s` `%llx` |
| 12 | `0x12840` | ERROR (subsystem reset) | `%s: ERROR: Failure bringing subsystem (0x%llx) out of reset (err code:0x%x).` | `%s` `%llx` `%x` |
| 13 | `0x12890` | delete-from-map-fail + ERROR | `%s: ERROR: faliure deleting SHMBridge from ret_valmap (retval:0x%x).` | `%s` `%x` |
| 14 | `0x128e0` | ERROR (subsystem info) | `%s: ERROR: Cannot find SHMBridge info for the subsystem(internal error) proc:0x%llx.` | `%s` `%llx` |
| 15 | `0x12940` | finished (next handler) | `%s: INFO: Finished SMC TZ_PIL_AUTH_RESET_ID for proc_type 0x%llx.` | `%s` `%llx` |

Tail keyword census (15 runs strictly after `0x12540`, CI substring):
`exists` ×1 (`0x12560`); `creating` ×1 (`0x125c8`); `created` ×1 (`0x127f8`,
in the following AUTH_RESET handler's string block — file order only);
`adding` ×1 (`0x12600`; the other window `adding` @`0x12450` is pre-anchor);
`deleting` ×3 (`0x12690`, `0x126c8`, `0x12890`); `destroy` ×0; `resume` ×0;
`ERROR` ×10 in the tail (×1 `exists`, ×5 create/add/call/delete errors
`0x125c8`–`0x126c8`, ×1 node @`0x127b0`, ×3 @`0x12840`/`0x12890`/`0x128e0`).
Exact substring `create` ×1 in the tail = `created` @`0x127f8` only
(`creating` does not contain `create`). Format totals in the tail:
`%d` ×0 in every tail run and in the whole extended window.

Reading (strings file order only — not execution proof): exists-check →
create failure → add-to-map failure → pil-init call failure → delete
failures → `Finished … TZ_PIL_INIT_ID` closes this handler's string block;
the AUTH_RESET block that follows carries the only `created sucessfully`
string in the window. Strings order does not prove runtime order.

## 4. Map-node structure tokens + proc/image `%s` check (extended window only)

CI substring runs containing the token, window `[0x123d0, 0x12940]` (23 runs):

| Token | Runs | Offsets |
|---|---:|---|
| `SHMBridge` | 13 | `0x123d8`, `0x123f0`, `0x12430`, `0x12450`, `0x124d0`, `0x12560`, `0x125c8`, `0x12600`, `0x12690`, `0x126c8`, `0x127f8`, `0x12890`, `0x128e0` |
| `map` | 6 | `0x12430`, `0x12450`, `0x124d0`, `0x12600`, `0x126c8`, `0x12890` (`ret_valmap`) |
| `node` | 3 | `0x124a0`, `0x124d0`, `0x127b0` |
| `registry` | 0 | absent in window |

Format tokens, whole extended window: `%s` ×17 occurrences in 17 runs,
`%llx` ×11 in 11 runs, `%x` ×8 in 8 runs (excl. `%llx` text), `%d` ×0.

Proc/image-as-`%s` check: ×0 proc/image values carried by `%s`. Precisely:
`proc` runs in the window = ×10 (`0x123f0`, `0x124a0`, `0x124d0`, `0x12510`,
`0x12560`, `0x12708`, `0x12760`, `0x127f8`, `0x128e0`, `0x12940`); of these
8 also contain a `%s` — quoted exception shape: every `%s` in the window is
the leading `'%s: '` log prefix (17/17 runs start with `%s`), and in all
10 proc runs the text from `proc` onward carries the proc value as `0x%llx`
(×9) or `0x%x` (`0x124a0`), with no `%s` after the `proc` token. `image`
runs = ×2 (`0x12540` no format; `0x12650` `%s` prefix + `%x` retval, image
name is literal text `pil_init_image_api_ns`, not a `%s` argument) — ×0
image-as-`%s`. Literal firmware filename in window: `.mbn`/`.img`/`.elf`
×0 each, as binary-wide in WIFI9SHM1.

Front-edge context (outside the mandated window, named so the head cut is
exact): immediately before `0x123d0` sit `0x122e6 'q/AddToSHMBridgeMap'`,
`0x12300 '%s: ERROR: Failure allocating memory to store SHMBridge info.(err code:0x%x)'`,
`0x12350 '%s: INFO: Allocated Node 0x%llx proc 0x%x'`,
`0x12380 '%s: INFO: Added bridge map for proc_type:0x%llx base:0x%llx size:0x%llx handle:0x%llx.'`
(the Added-bridge-map run starts `0x50` before the window start). These are
predecessors the 256B head rule excludes by construction; the tail after
`0x12540` itself has no missing interval (window runs to the next handler
anchor at `0x12988`, §2).

## 5. Harness

`scripts/test-wifi10shmtail1.py` (stdlib only, `nice -n 10`, ≤30s/run): live
exe size+sha pin; anchor relocation (`0x124d0` map-node, `0x12540`
`call_pil_init_image_api_ns` exact ×1 — MATCH vs WIFI9SHM1); exact extended
window equality `[0x123d0,0x12940]` = 23 runs in file order (≤60) with W4
subset `[0x124c0,0x125c0]` = 4 runs and post-W4 start `0x125c8`; per-tail-run
format tokens (§3 table, `%d` ×0); tail keyword census (`exists`/`creating`/
`adding`/`created`/`deleting`/`destroy`×0/`resume`×0/`ERROR` counts and
offsets); window map-node counts (`SHMBridge`×13, `map`×6, `node`×3,
`registry`×0) and format totals (`%s`×17, `%llx`×11, `%x`×8, `%d`×0);
proc/image `%s` check (no `%s` after `proc`/`image` token in any window run,
`.mbn`/`.img`/`.elf` ×0 in window); this audit's tokens (verdict, sha, tail
runs). `--seed` copies this audit into `tmp/phase-wifi10shmtail1/`, flips
`call_pil_init_image_api_ns` → `call_pil_init_image_api_nz` in the copy →
token check must FAIL rc1 (expected). Scratch removed on exit in all modes;
post-cleanup PASS verifies scratch absent. Logs:
`logs/phase-wifi10shmtail1-census.log` (pre-parse sha + window, read-only),
`logs/phase-wifi10shmtail1-harness.log` (PASS rc0),
`logs/phase-wifi10shmtail1-seed.log` (FAIL rc1, expected),
`logs/phase-wifi10shmtail1-harness-postcleanup.log` (PASS rc0 after cleanup,
scratch absent).
