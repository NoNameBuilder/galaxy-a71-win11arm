# WIFI9SHM1 audit — QcSkExt7150.exe SHMBridge + pil-image API strings census (phase-wifi9shm1)

Lane WIFI9SHM1. Python stdlib strings only (ASCII `[\x20-\x7e]{4,}` +
UTF-16LE `(?:[\x20-\x7e]\x00){4,}`, WIFI7PIL1/WIFI8TZ1 method), `nice -n 10`,
≤30s/run. No builds, no device, no network, no QEMU, no disassemblers.
Binary read-only (sha spot-checked in census + harness, identical).
Scratch only `tmp/phase-wifi9shm1/` (seed copy, removed, verified absent).
Evidence read first: `WIFI8TZ1-AUDIT.md` (exe sha/size, W2 window @`0x12510`
with `call_pil_init_image_api_ns` @`0x12540`, SHMBridge exists/create/add
errors @`0x12560`/`0x125c8`/`0x12600`, proc-id literals ×0; W1/W2/W3 offsets),
`WIFI7PIL1-AUDIT.md` (exe PIL ×62 / TZ ×38, `pil_init_image_api_ns` @`0x18198`,
`.mbn`/`wlanmdsp` ×0), `WIFI1-AUDIT.md` §4 (qcsubsys→PIL-TZ→MPSS
`wlanmdsp.mbn` load unproven). Harness: `scripts/test-wifi9shm1.py`.
Logs: `logs/phase-wifi9shm1-*.log`.

## Verdict (answer first)

**WIFI9SHM-SEQUENCE-NAMED** (per-window tables §2) **with gaps listed**
(§4). Full-binary census: CI `SHMBridge` ×43 (A×43/U×0), CI `shm`/`SHM`
×45 (A×45/U×0), `call_pil` ×5, `pil_init` ×10, `image_api` ×3,
`pil_image` ×0 (actual form is `pil_init_image` ×4), `peripheral` ×0,
`subsystem` ×7 — all UTF-16LE ×0. The ±128B windows name a load sequence
in file order: failure finding SHMBridge map node → `Received SMC
TZ_PIL_INIT_ID for proc 0x%llx` → `call_pil_init_image_api_ns` → valid
SHMBridge already exists error. **No firmware filename string exists**:
`.mbn`/`.img`/`.elf` ×0 each in both encodings, and lowercase proc names
`mpss`/`wcnss`/`adsp`/`modem` ×0 each — proc identity is only the numeric
`0x%llx` format parameter, as in WIFI8TZ1.

## 1. Binary + full strings census (actuals, live)

| Binary (staged path) | Size B | sha256 (live) | strings |
|---|---|---|---|
| `vendor/drivers/Drivers/SOC/HexagonLoader/QcSkExt7150.exe` | 151800 | `6a0a2d71d19da0a5d9c8ce76b97ec792bc2980bc18ff5945e31b6a54a24d1b81` | 1294 (1250 A + 44 U) |

Counts = case-insensitive (CI) substring hits over extracted strings,
split by encoding (A = ASCII, U = UTF-16LE), WIFI7PIL1/WIFI8TZ1 method.
Windows (§2) = strings whose start offset lies in `[center−128, center+128]`.

| Token (CI substring) | A | U | Total | Offsets (actual) |
|---|---:|---:|---:|---|
| `SHMBridge` | 43 | 0 | 43 | `0x11830`, `0x11958`, `0x11a88`, `0x122e6`, `0x12300`, `0x123d8`, `0x123f0`, `0x12430`, `0x12450`, `0x124d0`, `0x12560`, `0x125c8`, `0x12600`, `0x12690`, `0x126c8`, `0x127f8`, `0x12890`, `0x128e0`, `0x12ae8`, `0x12c00`, `0x12c50`, `0x12ca0`, `0x13e60`, `0x167f0`, `0x16840`, `0x168a0`, `0x168f8`, `0x16a60`, `0x16b88`, `0x16c08`, `0x16c20`, `0x16c70`, `0x16d60`, `0x16dd0`, `0x16e10`, `0x16e30`, `0x17660`, `0x176c0`, `0x17710`, `0x17760`, `0x178d0`, `0x17af0`, `0x17b40` |
| `shm` (CI; identical hit set for token `SHM`) | 45 | 0 | 45 | SHMBridge set above plus `0x16ba0`, `0x16d28` |
| `call_pil` | 5 | 0 | 5 | `0x12540`, `0x12738`, `0x12988`, `0x12b58`, `0x12d48` |
| `pil_init` | 10 | 0 | 10 | `0x11c18`, `0x11c40`, `0x11c90`, `0x12510`, `0x12540`, `0x12560`, `0x12650`, `0x12708`, `0x18198`, `0x18250` |
| `image_api` | 3 | 0 | 3 | `0x12540`, `0x12650`, `0x18198` |
| `pil_image` | 0 | 0 | 0 | absent — token ×0 in both encodings |
| `pil_init_image` (clarifier; actual form present) | 4 | 0 | 4 | `0x12540`, `0x12650`, `0x18198`, `0x18250` |
| `peripheral` | 0 | 0 | 0 | absent — token ×0 in both encodings (also `Peripheral`/`PERIPHERAL` ×0 exact) |
| `subsystem` | 7 | 0 | 7 | `0x12840`, `0x128e0`, `0x12bb0`, `0x12c00`, `0x12ca0`, `0x14108`, `0x18170` |

Exact-case clarifications (same extraction, case-sensitive substring):

- `SHMBridge` exact ×42 A/×0 U; the 43rd CI hit is `CreateShmBridge` @`0x16b88`
  (`ShmBridge` exact ×1).
- `shm` exact lowercase ×0; `SHM` exact ×44 A (the ×42 `SHMBridge` strings
  plus `SHM bridge` @`0x16ba0` and `SHM Bridge` @`0x16d28` — see
  strings below); `Shm` exact ×1 A (`CreateShmBridge` @`0x16b88` only).
  CI `shm` ×45 = ×42 exact-`SHMBridge` + `CreateShmBridge` + the 2 spaced
  `SHM bridge`/`SHM Bridge` strings:
  `0x16ba0 A '%s: ERROR: Invalid input arguments to create SHM bridge (uSize:0x%x Addr:0x%llx puHandle:0x%llx).'`,
  `0x16d28 A '%s: ERROR:Failure creating SHM Bridge for SKExtension'`.
- `pil_init` exact lowercase ×4 A (`0x12540`, `0x12650`, `0x18198`, `0x18250`);
  the other ×6 CI hits are the uppercase `TZ_PIL_INIT_ID` / `PIL_INIT_ID`
  family. `pil_init_image`/`pil_init_image_api_ns` exact lowercase ×4/×3 A.
- `subsystem` exact lowercase ×6 A; the 7th CI hit is `Subsystem` @`0x14108`
  `'ERROR: Subsystem 0x%x: state: 0x%x'` (`SUBSYSTEM` exact ×0).

Token detail worth naming (all ASCII): `call_pil_*_api_ns` family ×5 =
`call_pil_init_image_api_ns` @`0x12540`, `call_pil_auth_reset_api_ns`
@`0x12738`, `call_pil_mem_area_api_ns` @`0x12988`,
`call_pil_unlock_area_api_ns` @`0x12b58`, `call_pil_set_state_api_ns`
@`0x12d48`. Standalone API names outside the §2 windows:
`pil_init_image_api_ns` @`0x18198`, `pil_init_image_to_tz` @`0x18250`.

## 2. Windows ±128B (first 3 SHMBridge hits + first pil_init-image hit)

Centers are the first three CI `SHMBridge` hits (`0x11830`, `0x11958`,
`0x11a88` — identical under exact `SHMBridge`) and the first CI
`pil_init_image` hit (`0x12540`, `call_pil_init_image_api_ns`). 16 runs
total (≤30), listed in file (load-sequence) order. All runs ASCII.

### W1 — ±128B around `0x11830` (5 runs, range `[0x117b0,0x118b0]`)

```
0x117f0 A '1.0.2160.0000'
0x11800 A 'INFO: TRUSTLET %s LAUNCHED WITH VERSION %s.'
0x11830 A '%s: ERROR: Received duplicate SHMBridge SMC from TrEE.'
0x11868 A '%s: ERROR: Validating AddressRanges Failed.'
0x118a0 A '%s: ERROR: Failure mapping HWIO regions to SKExtension(error code:0x%x).'
```

### W2 — ±128B around `0x11958` (4 runs, range `[0x118d8,0x119d8]`)

```
0x118f0 A '%s: ERROR: Failure processing assign rules in ACPI(error code:0x%x).'
0x11938 A 'INFO: Resuming from hibernate.'
0x11958 A '%s: ERROR: Failure destroying trustlet SHMBridge on resume'
0x119a0 A '%s: ERROR: The donated memory region in resume path does not match with the original donation (cur-base:0x%llx cur-size:0x%llx orig-base:0x%llx orig-size:0x%llx.'
```

### W3 — ±128B around `0x11a88` (3 runs, range `[0x11a08,0x11b08]`)

```
0x11a48 A 'ERROR: Failure releasing donated memory to HLOS(err:0x%llx).'
0x11a88 A '%s: ERROR: Failure creating SHMBridge(err:0x%x).'
0x11ac0 A 'INFO: SMC Id TZ_TREE_SKEXT_INFO_ID(0x%llx) successfully completed in SKExt.'
```

### W4 — ±128B around `0x12540` first `pil_init_image` hit (4 runs, range `[0x124c0,0x125c0]`)

```
0x124d0 A '%s: ERROR: Failure finding SHMBridge map node(proc:0x%llx).'
0x12510 A 'Received SMC TZ_PIL_INIT_ID for proc 0x%llx.'
0x12540 A 'call_pil_init_image_api_ns'
0x12560 A '%s: ERROR: A valid SHMBridge already exists for proc 0x%llx, PIL_INIT_ID call made before teardown.'
```

Just past W4's window end (`0x125c0`): the create/add failures named in
WIFI8TZ1 W2 — `0x125c8 A '%s: ERROR: faliure creating SHMBridge (retval:0x%x).'`
(`faliure` sic), `0x12600 A '%s: ERROR: faliure adding SHMBridge info into map.(retval:0x%x).'`,
then `0x12650 A '%s: ERROR: Failure calling pil_init_image_api_ns(retval:0x%x).'`
All three exist binary-wide but start outside the ±128B W4 window.

## 3. Image-path tokens + proc-name strings

Firmware filename extension tokens (CI substring hits over extracted
strings, per encoding) — exact list is empty for each:

| Token | A | U | Total | Strings |
|---|---:|---:|---:|---|
| `.mbn` | 0 | 0 | 0 | ×0 — no `.mbn` filename string |
| `.img` | 0 | 0 | 0 | ×0 — no `.img` filename string |
| `.elf` | 0 | 0 | 0 | ×0 — no `.elf` filename string |

Proc-name lowercase variants (CI counts; exact lowercase counts identical):

| Token | A (CI) | U (CI) | Total | Exact lowercase |
|---|---:|---:|---:|---:|
| `mpss` | 0 | 0 | 0 | 0 |
| `wcnss` | 0 | 0 | 0 | 0 |
| `adsp` | 0 | 0 | 0 | 0 |
| `modem` | 0 | 0 | 0 | 0 |

CI ×0 also covers the uppercase variants (`MPSS`/`WCNSS`/`ADSP`/`MODEM`
×0), matching WIFI8TZ1. No image filename and no named proc exists in the
exe; the only image/proc carriers remain format parameters (`%s`/`%x`/
`0x%llx`), unchanged from WIFI7PIL1/WIFI8TZ1.

## 4. Sequence + gaps

File-order sequence named by §2 (strings order only — not execution proof):

1. Early SHMBridge cluster (W1–W3, `0x11830`–`0x11ac0`): `Received duplicate
   SHMBridge SMC from TrEE` → resume path (`Resuming from hibernate`,
   `Failure destroying trustlet SHMBridge on resume`, donated-memory
   mismatch) → `Failure releasing donated memory to HLOS` →
   `Failure creating SHMBridge(err:0x%x)` → `TZ_TREE_SKEXT_INFO_ID`
   success.
2. PIL-init cluster (W4, `0x124d0`–`0x12560`): `Failure finding SHMBridge
   map node(proc:0x%llx)` → `Received SMC TZ_PIL_INIT_ID for proc
   0x%llx` → `call_pil_init_image_api_ns` → `A valid SHMBridge already
   exists for proc 0x%llx, PIL_INIT_ID call made before teardown`; tail
   just outside W4: SHMBridge create failure (`0x125c8`), add-to-map
   failure (`0x12600`), `Failure calling pil_init_image_api_ns`
   (`0x12650`).

Gaps: (a) no `.mbn`/`.img`/`.elf` filename string (§3 ×0 each) — the image
name is never a literal; (b) no lowercase (or uppercase) proc-name string
`mpss`/`wcnss`/`adsp`/`modem` (§3 ×0 each) — which numeric proc id is
WCNSS/MPSS cannot be derived from strings; (c) `pil_image` as written ×0
and `peripheral` ×0 (§1) — the real tokens are `pil_init_image` ×4 and
`subsystem` ×7; (d) W4 cuts the create/add/call-failure tail (starts
`0x125c8`/`0x12600`/`0x12650`, §2 note); (e) file order names the sequence
but does not prove runtime execution order. WIFI1's unproven
qcsubsys→PIL-TZ→MPSS `wlanmdsp.mbn` link is unchanged.

## 5. Harness

`scripts/test-wifi9shm1.py` (stdlib only, `nice -n 10`, ≤30s/run): live
exe size+sha pin; strings re-extraction (1294 total, 1250 A + 44 U);
per-token/per-encoding CI counts (§1 table incl. `SHMBridge` A×43/U×0,
`shm`/`SHM` CI A×45/U×0, `call_pil` ×5, `pil_init` ×10, `image_api` ×3,
`pil_image` ×0, `pil_init_image` ×4, `peripheral` ×0, `subsystem` ×7);
exact-case clarifications (`SHMBridge` exact ×42, `shm` exact ×0,
`SHM` exact ×44, `Shm` ×1); token offsets (SHMBridge first-3
`0x11830`/`0x11958`/`0x11a88`, `pil_init_image` first `0x12540`, full
`call_pil`/`pil_init`/`image_api`/`subsystem` offset lists); exact ±128B
window equality (W1 5 runs, W2 4, W3 3, W4 4; 16 total ≤30); outside-W4
tail strings (`0x125c8`, `0x12600`, `0x12650`); firmware tokens
`.mbn`/`.img`/`.elf` ×0 per encoding; proc tokens
`mpss`/`wcnss`/`adsp`/`modem` ×0 per encoding (CI + exact lowercase);
this audit's tokens (verdict, sha, window runs). `--seed` copies this
audit into `tmp/phase-wifi9shm1/`, flips `call_pil_init_image_api_ns` →
`call_pil_init_image_api_nz` in the copy → token check must FAIL rc1
(expected). Scratch removed on exit in all modes. Logs:
`logs/phase-wifi9shm1-census.log` (pre-parse sha + census counts,
read-only), `logs/phase-wifi9shm1-harness.log` (PASS rc0),
`logs/phase-wifi9shm1-seed.log` (FAIL rc1, expected),
`logs/phase-wifi9shm1-harness-postcleanup.log` (PASS rc0 after cleanup,
scratch absent).
