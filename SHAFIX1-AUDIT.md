# SHAFIX1-AUDIT — stale FD sha fixes (test-boot11.py, test-fd11iasl.py)

Lane SHAFIX1. Host-only harness edits, only the 2 named scripts edited.
No device ops, no git ops. Own scratch only `tmp/phase-shafix1/`
(ground extractor + extracted FDs), deleted at end. Harness-internal
seed scratch dirs (`tmp/phase-boot11/`, `tmp/phase-fd11iasl/`) created
by `--seed` runs were also removed at cleanup; all three verified absent.
Sources: `HARNSWEEP-AUDIT.md` top stale list, `FD11BUILD2-AUDIT.md`,
`BOOT12PACK-AUDIT.md`, `BOOT11-AUDIT.md`.

## 1. Ground truth FIRST (live sha256, `logs/phase-shafix1-ground.log`)

Extraction per BOOT12PACK: Android v1 header (page 2048), kernel =
gzip stream (decompress to EOF, consumed reported) + DTB trailer;
plain = BootShim 464 B + FD.

| Artifact | Size | sha256 |
|---|---|---|
| live `out/SILICIUM_UEFI-windows11.fd` | 3145728 B | `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` |
| embedded FD in `out/Mu-a71-boot11.img` (img sha `592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17`, gzip consumed 1171173) | 3145728 B | `5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1` |
| embedded FD in `out/Mu-a71-boot12.img` (img sha `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5`, gzip consumed 1170907) | 3145728 B | `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` |

BootShim prefix sha in both: `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd`.
`boot12 embedded == live` (byte-equal). `boot11 embedded != live`:
1057976 differing bytes (matches BOOT12PACK/FD11BUILD2 record).
Heap raw in all three FDs: `DXE Heap\0` 2 / `DXE Heap Upper` 0.

## 2. Repro (pre-fix, verbatim FAIL asserts)

`python3 scripts/test-boot11.py` rc=1 (`logs/phase-shafix1-repro-boot11.log`), 2 fails / 32 checks:

```
FAIL chosen FD file sha256 == FD11 expected :: b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82
FAIL FD bytes after BootShim prefix == chosen FD (windows11.fd) :: payload_fd_sha=5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1 expected_fd_sha=b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82
RESULT FAIL: 2 failure(s), 32 checks
```

`python3 scripts/test-fd11iasl.py` rc=1 (`logs/phase-shafix1-repro-fd11iasl.log`), 2 fails:

```
FAIL  FD sha256 == embedded 5989059b...  b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82
FAIL  FVMAIN_COMPACT free == 1504392 (>=0)  got 1504608
RESULT: FAIL (2 failed: FD sha256 == embedded 5989059b..., FVMAIN_COMPACT free == 1504392 (>=0))
```

All other asserts in both harnesses passed pre-fix (incl. fd11iasl
historical build-log tokens in `logs/phase-fd11iasl-build.log`, untouched).

## 3. Fixes (sha expectations only, intent preserved)

### `scripts/test-boot11.py` — artifact truth = historical embedded FD

- `FD11_SHA` kept `5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1`
  (boot11's actual embedded FD, BOOT11-AUDIT); comment cites FD11BUILD2
  live rebuild `b6444567...` embedded in boot12.
- Removed FAIL against live `--fd` file: when live sha != `FD11_SHA`,
  harness prints a note (FD11BUILD2 overwrote live windows11.fd; boot11
  is historical) instead of failing `chosen FD file sha256` /
  `FD bytes ... == chosen FD`.
- Core assert retained/renamed: `payload FD sha256 == boot11 embedded
  FD11 expected (historical)` — full 3145728 B payload hash vs `FD11_SHA`.
- Byte-equality vs `--fd` asserted only if caller-supplied file sha
  == `FD11_SHA`. Boot11 img sha / gzip / DTB / shim constants unchanged.
  Check count 32 -> 30 in default (live FD) mode.

### `scripts/test-fd11iasl.py` — live FD truth = FD11BUILD2 rebuild

- `FD11_SHA` `5989059b...` -> `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`;
  labels/docstring updated, prior sha cited as boot11-only historical.
- `COMPACT_FREE` 1504392 -> 1504608 (FD11BUILD2 FVMAIN_COMPACT free,
  +216); label updated. Fallback-constant check prefix updated to `b6444567`.
- Script token, FV walk, DSDT, heap, and historical build-log asserts unchanged.

No other harness edited (HARNSWEEP remaining stale list untouched).

## 4. Post-fix verification

| Run | test-boot11.py | test-fd11iasl.py | Logs |
|---|---|---|---|
| default post-fix | PASS rc0, 0 fails / 30 checks | PASS rc0 | `logs/phase-shafix1-boot11.log`, `logs/phase-shafix1-fd11iasl.log` |
| `--seed` post-fix | FAIL rc1 expected (page_size flip detected, production untouched) | FAIL rc1 expected (2 failed: `-vw 6035` strip) | `logs/phase-shafix1-boot11-seed.log`, `logs/phase-shafix1-fd11iasl-seed.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `logs/phase-shafix1-boot11-postclean.log`, `logs/phase-shafix1-fd11iasl-postclean.log` |
| `--seed` post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `logs/phase-shafix1-boot11-seed-postclean.log`, `logs/phase-shafix1-fd11iasl-seed-postclean.log` |
| final default (after seed-scratch removal) | PASS rc0, 30 checks | PASS rc0 | `logs/phase-shafix1-boot11-final.log`, `logs/phase-shafix1-fd11iasl-final.log` |

## 5. Cleanup / deliverables

- `tmp/phase-shafix1/` (extractor + extracted FDs), `tmp/phase-boot11/`,
  `tmp/phase-fd11iasl/` deleted, verified absent (`logs/phase-shafix1-cleanup.log`).
- Deliverables: edited `scripts/test-boot11.py`, `scripts/test-fd11iasl.py`,
  this audit, `logs/phase-shafix1-*.log` (ground, repro ×2, default/seed,
  postclean default/seed, final default, cleanup).
