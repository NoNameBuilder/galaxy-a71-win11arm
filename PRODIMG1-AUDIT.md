# PRODIMG1-AUDIT — production image assembler (stdlib-only, honest limits)

Lane PRODIMG1. LIGHT only, no emulation/QEMU, no builds/compiles, no
downloads. Python stdlib only, `nice -n 10`, ≤60s/run. Scratch only
`tmp/phase-prodimg1/`, removed at lane end (verified absent). Tests write
scratch outputs only — never a real `out/` production image.

Deliverables: `scripts/make-production-image.py` (this lane),
`scripts/test-prodimg1.py`, `PRODIMG1-AUDIT.md`,
`logs/phase-prodimg1-*.log`.

## Verdict

Tool ready for layout/GPT assembly and clean refusal. With no ISO it
refuses rc1 (current real state, below). With a synthetic ISO it plans
(dry-run, rc0) and executes a real GPT (primary+backup, CRC-correct)
with placeholder markers. Payload copy is NOT done and NOT claimed:
IMPLEMENTATION-LIMIT (see §4).

## 1. Sources read (actual on disk)

| Source | sha256 / fact |
|---|---|
| `scripts/make-winpe-image.py` | `61d55170d74d03366d2fcc08368f1952949447a3196344a72c30e14660ae5b65` (FUZZFIX4; baseline rc0 41943040B per lane spec) |
| `scripts/make-gpt.py` | `703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0` (hardened) |
| `scripts/deploy-winpe-pe.py` | landed on disk; `pe` = 1638332 sectors = 838825984 B, remainder rule ≥2048 sectors |
| `scripts/push-winpe-contents.py` | landed on disk; imports deploy parser, slice-only push (documented follow-up, not used here) |
| `config/a71.env` | var NAMES only: `A71_STOCK_XBL`, `MU_EDK2_DIR`, `MU_SILICIUM_SRC`, `A71_CLANG_BIN`; no `WIN11ARM_ISO` (grep count 0); file git-ignored (`.gitignore:6`), untracked, untouched |
| `TEST-GUIDE.md` Step 3 | production builder gated on user-supplied ISO; §3 (L557-582): validate makes no filename/size/magic check; ISO must contain `EFI/Microsoft/Boot/bootmgfw.efi` + `sources/install.wim` |

Prior builder note: on-disk `scripts/make-production-image.py` before this
lane was sha `22b41a0346fd47803ea448abf603d056521c3a2f1f62ed867a1c78ac426ca5ab`
(29210 B, `logs/phase-prodimg1-prior.log`), a subprocess-based builder
(xorriso/7z/mtools/mkfs.ntfs/wimlib). This lane replaces it at the same
path per the stdlib-only spec. Its old regression
`scripts/test-production-image.py` (sha `93be8318…0e7d2`) is outside this
lane's deliver list and was NOT run; CLI compatibility with it is not
claimed.

### ISO-absent history (latest validate audits, quoted)

Latest VERIFY audit on disk (`VERIFY4-AUDIT.md` §2, 2026-12-11), verbatim:

```
FAIL  iso-present  WIN11ARM_ISO unset (expected until user supplies ISO)
FAILURES: iso-present
```

sole FAIL, rc1. Newer `HEALTH4-AUDIT.md` (2026-12-12) records the same
fixture line inside a passing test-verify2 harness. Live rerun this lane
(`logs/phase-prodimg1-validate.log`, read-only):

```
FAIL  iso-present  WIN11ARM_ISO unset (expected until user supplies ISO)
FAILURES: iso-present
rc=1
```

**ISO-absent current-state verdict: real ISO absent.** `WIN11ARM_ISO`
unset in `config/a71.env` (names-only read) and in the test environment.
The production image cannot be built for real until the user supplies a
Windows 11 ARM64 ISO and sets `WIN11ARM_ISO` (config line for
`validate.py`, env/`--iso` for the builder).

## 2. Spec (`scripts/make-production-image.py`)

`--iso PATH --out PATH [--size-bytes N] [--dry-run] [--execute] [--force]`,
stdlib only. Default (no `--execute`) is dry-run. GPT primitives reused,
not forked: imports `scripts/make-gpt.py` by path (`crc`/`entry`/`header`),
asserts its `SECTOR`/`ESP_TYPE`/`WIN_TYPE` constants match; import failure
is a clean FAIL (no duplicated writer).

Preflight — all rc1, clean `FAIL ...`, no traceback, nothing written:

- ISO unset (no `--iso` and env `WIN11ARM_ISO` unset → `WIN11ARM_ISO unset`)
- ISO missing / stat fails / not a regular file / not readable
- ISO size < floor (below)
- `--out` parent missing, not a directory, or not writable
- `--out` exists without `--force`; `--out` == ISO refused
- `--size-bytes` negative or not a multiple of 512
- `--size-bytes` below the layout minimum (math below)
- `--dry-run` + `--execute` together

ISO floor: repo `validate.py` and the old builder have **no** size check.
The only stated size class on disk is ISOHUNT's `>500MiB` (`>524288000` B)
hunt threshold (`ISOSPEC-AUDIT.md`, `TEST-GUIDE.md` L556). Adopted floor:
refuse ISO size `< 524288001` B (`MIN_ISO_BYTES`), source stated here and
in the tool. This is a floor adopt­ed from the hunt spec, not a repo
builder minimum — none exists.

## 3. Layout math (512 B sectors)

`make-gpt.py` conventions (read, not assumed): `SECTOR=512`, header
first-usable 34, partitions contiguous from LBA 34 — **no 1 MiB
alignment** in make-gpt.py (`esp_first = gap = 34`,
`win_first = esp_last+1`). This tool follows make-gpt exactly.

| Partition | Type | Sectors | Bytes | Source |
|---|---|---|---|---|
| ESP | ESP | 1048576 | 536870912 (512 MiB) | make-gpt `--esp-mib` default / build.sh |
| Windows | basic-data | ceil(ISO/512) | ISO size rounded up | placeholder sized for ISO |
| pe | basic-data | 1638332 | 838825984 | deploy-winpe-pe.py shrink spec |
| userdata | basic-data | remainder, ≥2048 | remainder | deploy remainder rule (1 MiB min) |

Overhead: 34 front sectors + 34 tail sectors (last partition sector =
total−35, per make-gpt `win_last = total-34-1`; backup entries+header in
tail). Minimum total sectors =
`34 + ESP + Windows + pe + 2048 + 34`.

Synthetic test numbers (ISO 524288001 B → Windows 1024001 sectors):
minimum = 3713025 sectors = **1901068800 B**; at that size userdata =
2048 sectors (1048576 B). Default total (no `--size-bytes`) = 32768 MiB
(67108864 sectors, build.sh/`validate.py` default), userdata remainder
63397887 sectors (32459718144 B, LBA [3710943,67108829] for the synthetic
ISO above). Execute plan for the synthetic minimum printed:

```
PLAN ESP LBA [34,1048609] sectors=1048576 bytes=536870912 offset=17408
PLAN Windows LBA [1048610,2072610] sectors=1024001 bytes=524288512 offset=536888320
PLAN pe LBA [2072611,3710942] sectors=1638332 bytes=838825984 offset=1061176832
PLAN userdata LBA [3710943,3712990] sectors=2048 bytes=1048576 offset=1900002816
```

## 4. Execute + IMPLEMENTATION-LIMIT

`--execute` writes: PMBR, primary+backup GPT headers/entries (make-gpt
primitives, entry area 32×128 B at LBA 2 and total−33), sparse file of
exactly `--size-bytes` (or default size), and one placeholder marker
sector (`A71PRODIMG1 PLACEHOLDER ... IMPLEMENTATION-LIMIT`) at each
partition start. Image sha256 printed for outputs ≤2 GiB
(`SKIPPED-large-image` above).

IMPLEMENTATION-LIMIT (honest): ISO/WIM/ESD payload handling is beyond
this stdlib-only tool — **no FAT32/NTFS formatting and no payload copy
is done or claimed**. Partition contents are documented follow-up steps:
format ESP FAT32 + copy `EFI/Microsoft` tree from the ISO (xorriso/7z
host step), apply `install.wim` to an NTFS Windows partition
(wimlib+ntfs-3g host step), push the `pe` slice via
`scripts/push-winpe-contents.py`. GPT + layout + sizing are real;
contents are placeholders sized for the ISO. Do not flash the execute
output as a bootable production image.

## 5. Tests a-e (actual)

Manual tool runs this lane (synthetic sparse ISO 524288001 B in scratch):

- (a) ISO absent: `--iso tmp/phase-prodimg1/nope.iso` →
  `FAIL ISO missing/unreadable: cannot stat ISO ...` rc1, no output.
  No `--iso` + env unset → `WIN11ARM_ISO unset ...` rc1 (harness).
  Tiny 1024 B ISO → below-minimum rc1 (harness).
- (b) dry-run synthetic ISO → rc0, full PLAN printed (default 32 GiB
  plan above), `DRY-RUN default: ... NOTHING written`, no out file.
- (c) `--execute --size-bytes 1901068800` → rc0, size 1901068800 B,
  manual-run sha256 `bfd567f90bf62c7ab06994750c60413d92c8e7208a1131529c9dac4f73fb1ef6`
  (uuid4 GPT GUIDs: sha differs per run; the harness run records its own
  sha in `logs/phase-prodimg1-harness.log`). Harness GPT re-parse
  (independent header/entries CRC + name/first/last) matched plan
  names/order/sizes; Windows placeholder marker verified.
- (d) re-run `--execute` on existing out without `--force` →
  `FAIL --out ... already exists ...` rc1, image unchanged.
- (e) `--size-bytes 1048576` → `FAIL ... below minimum 1901068800 B
  (3713025 sectors) = 34 front + ESP 1048576 + Windows 1024001 ...` rc1,
  no output.

Harness: `scripts/test-prodimg1.py` runs tests a-e LIVE in
`tmp/phase-prodimg1/test/` (plus tiny-ISO floor and config-name checks),
independent GPT re-parse, audit-token asserts. Seed: `--seed-only` flips
`838825984`→`838825999` in a tmp copy of this audit → FAIL rc1
(`logs/phase-prodimg1-seed.log`); default run does the same seed
sub-check in memory. Post-cleanup rerun PASS
(`logs/phase-prodimg1-harness-postcleanup.log`).

## 6. Cleanup

Scratch `tmp/phase-prodimg1/` removed at lane end, verified absent
(`logs/phase-prodimg1-cleanup.log`). No real `out/` production image was
written by any test. Logs: `logs/phase-prodimg1-*.log`.
