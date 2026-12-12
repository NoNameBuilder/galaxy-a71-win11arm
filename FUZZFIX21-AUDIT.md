# FUZZFIX21-AUDIT — fixes for FUZZ21 GPT-structure violations in scripts/make-gpt.py

Caps compliance: Python stdlib only, `nice -n 10`, per-case timeout 2s.
No QEMU/emulation, no builds (`compile()` syntax check only, no pycache
written by this lane). Scratch only `tmp/phase-fuzzfix21/`, removed by
harness (asserts absent). Never wrote real `out/` images.

VERDICT FIXED

Start sha256: 703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0
scripts/make-gpt.py sha256 8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff

## Fixes (exact final line ranges, scripts/make-gpt.py)

1. esp0 inverted/overlapping entry (FUZZ21 violation 1; was guard line 34
   `esp_mib < 0`, esp math line 40: esp=0 -> ESP=[34,33], Windows first=34).
   Fix lines 37-38: `if a.esp_mib < 1: raise SystemExit(f"esp-mib must be
   >= 1: {a.esp_mib}")` — esp=0 now refuses rc1 clean before any mkdir/file
   creation. This reverses FUZZFIX2's deliberate esp=0-preserved choice:
   deeper independent+consumer validation proves esp=0 output is
   unparseable (`first > last`, deploy `out of bounds`), so preserving it
   would keep shipping a broken GPT. Audited chains (writer default esp
   512, synthetic esp 128, builder esp values >=1) are unaffected.
2. `entry()` silent name truncation (FUZZ21 violation 2, API-only; was
   line 19 `name.encode("utf-16-le")[:72]`). Fix lines 17-22: encode first,
   then `if len(enc) > 72 or "\0" in name: raise ValueError("GPT entry name
   too long (>36 UTF-16 code units) or contains NUL: ...")`, and pad the
   untruncated encoding. Oversize/astral-boundary/NUL names now reject
   instead of silently mangling or splitting a surrogate pair; lone
   surrogates still raise UnicodeEncodeError from the encode.
   name_oversize=GUARDED-REJECT-VALUEERROR
   CLI behavior unchanged (hardcoded names `"ESP"`/`"Windows"` are legal).

No other changes: size/overflow math (too-small, >2^64-1 sector guard,
truncate OverflowError catch, mkdir/open catches from FUZZFIX2) verified
fresh-seed and left untouched.

## Repro pre -> post

- esp0 minimized: pre rc0 `1 MiB ESP=[34,33] Windows=[34,2013]` +
  `entry0-inverted:[34,33]` + deploy FAIL out-of-bounds -> post rc1
  `esp-mib must be >= 1: 0`, no output file, no Traceback.
- API names: pre `'A'*37` silently decodes to `'A'*36`, `x*35+emoji`
  undecodable, `'A\0B'` -> `'A'` (api_violations=6) -> post all
  GUARDED-REJECT ValueError; legal 36-unit names (36x'A', 36x'é',
  18 emoji, 'ESP', '') still OK (api_violations=0).

## Rerun (seed 20261233, same generator/oracle)

`logs/phase-fuzzfix21-run-post.log`: cases_executed=159 cases_math_skipped=14
rc=0x43 rc=1x100 rc=2x16 (pre: rc=0x50 rc=1x93 rc=2x16; the 7 esp0 rc0s became rc1)
violations_cli=0 write_bug=0 tracebacks=0 timeouts=0 badrc=0
api_probes=13 api_violations=0 consumer_checked=15 consumer_parse_failures=0
violations_total=0 VERDICT NONE-FOUND fuzz_wall_s=20.8

## Baselines post-fix

| Check | Result |
|---|---|
| valid8 `--size-mib 8 --esp-mib 1` | rc0 ESP=[34,2081] Windows=[2082,16349], independent reparse errs=[] |
| WINPEREAL1 geometry `--size-mib 1024 --esp-mib 128` (sparse, alloc=20480) | rc0 ESP=[34,262177] Windows=[262178,2097117]; deploy dry-run PLAN userdata [262178,458785], pe [458786,2097117] |
| test-winpepush1 synthetic-build spot | reproduced in-lane by `scripts/test-fuzzfix21.py` (rename Windows->userdata + CRC patch + deploy dry-run ranges PASS); the other harness not executed — its scratch `tmp/phase-winpepush1/` is outside this lane cap |
| overlap-input spot | `--esp-mib 0` rc1 clean, `esp-mib must be >= 1`, no file: overlap_input=REFUSED-RC1-CLEAN |
| name-oversize spot | `entry('A'*37)` ValueError: name_oversize=GUARDED-REJECT-VALUEERROR |

## Deliverables

`FUZZFIX21-AUDIT.md` (this file), `FUZZ21-AUDIT.md`,
`scripts/test-fuzzfix21.py`, `logs/phase-fuzzfix21-*.log`, fixed
`scripts/make-gpt.py` (sha above). Harness tokens:
cases_executed=159 cases_math_skipped=14, violations_total=0,
VERDICT FIXED, VERDICT NONE-FOUND, fuzz_wall_s=20.8,
overlap_input=REFUSED-RC1-CLEAN, name_oversize=GUARDED-REJECT-VALUEERROR.
