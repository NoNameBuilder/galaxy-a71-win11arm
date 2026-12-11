# LZ4-AUDIT — heimdall .lz4 support from local evidence only (lane LZ4Q)

## Verdict

LZ4Q_VERDICT=UNKNOWN

HEIMHELP_APPENDIX_LZ4_OCC=0
FLASHCMD_LZ4_OCC=0
BINARY_LZ4_COUNT=0
TOP_MD_LZ4_OCC=100
TOP_MD_HIT_LINES=77
ACPI_MD_LZ4_OCC=0

Local evidence does not prove heimdall handles `.lz4` directly, and does
not prove the opposite. Prior record stands: `boot.img.lz4` (17972985
bytes) present in the AP tar, plain `boot.img` absent
(`STOCKREADY2-AUDIT.md`, `APVERIFY-AUDIT.md` §3), and "Whether heimdall
handles .lz4 directly: UNKNOWN — not claimed here"
(`STOCKREADY2-AUDIT.md`). No emulation/QEMU, no builds, no heimdall
device commands, no network in this lane. Python harness only
(`nice -n 10`), bounded reads (every scanned file ≤10MB; no file
skipped for size), scratch only `tmp/phase-lz4q/` (cleaned at end).

## 1. Token census (python, bounded reads)

Method: case-insensitive `lz4` occurrences counted with
`re.findall` per line. Scopes: HEIMHELP help appendix, FLASHCMD-AUDIT,
repo `*.md` at top level, `acpi/`. Excluded: `logs/`, `tmp/`, `out/`,
`vendor/`. Per-file counts for every scanned file:
`logs/phase-lz4q-probe.log` (top + acpi `*.md`) and
`logs/phase-lz4q-probe2.log` (all acpi files). `LZ4-AUDIT.md` itself
was created after the census and is excluded from the top-level count.

| Scope | Files | lz4 occurrences | Hit lines | Hit files |
|---|---:|---:|---:|---:|
| HEIMHELP-AUDIT help appendix (lines 171–259, from `## Appendix A`) | 1 section | 0 | 0 | 0 |
| HEIMHELP-AUDIT whole file | 1 | 0 | 0 | 0 |
| FLASHCMD-AUDIT whole file | 1 | 0 | 0 | 0 |
| FLASHCMD-AUDIT appendix (from line 171) | 1 section | 0 | 0 | 0 |
| Repo `*.md` top level | 232 | 100 | 77 | 11 |
| `acpi/*.md` | 110 | 0 | 0 | 0 |
| `acpi/` all files (110 `.md` + 14 `.dsl` + 7 `.aml`) | 131 | 0 | 0 | 0 |

Top-level `*.md` counts for files with hits (all other 221 top-level
files: 0 occurrences each, per-file list in probe log):

| File | Occurrences | Hit lines |
|---|---:|---:|
| `APVERIFY-AUDIT.md` | 20 | 18 |
| `CLEANUP-AUDIT.md` | 1 | 1 |
| `FD10-REPORT.md` | 2 | 1 |
| `README.md` | 1 | 1 |
| `RECOVERYALT-AUDIT.md` | 32 | 16 |
| `RESEARCH.md` | 3 | 2 |
| `STOCK-READY.md` | 2 | 1 |
| `STOCKAP-AUDIT.md` | 1 | 1 |
| `STOCKBOOT-AUDIT.md` | 25 | 24 |
| `STOCKHUNT-AUDIT.md` | 8 | 7 |
| `STOCKREADY2-AUDIT.md` | 5 | 5 |
| **Total** | **100** | **77** |

Every hit context line is quoted verbatim in Appendix A, grouped by
file. HEIMHELP appendix and FLASHCMD-AUDIT have no hit lines to quote
(0 occurrences). `acpi/` has no hit lines (0 occurrences in all 131
files, byte-pattern scanned in probe2).

What the repo hits do show: `.lz4` is Samsung packaging inside the AP
and BL tars (`APVERIFY-AUDIT.md` §3 lists the 12 AP entries, entry 1
`boot.img.lz4` 17972985 bytes; `STOCKBOOT-AUDIT.md` lists the 21 BL
`.lz4` members), and repo records repeatedly say to decompress
`boot.img.lz4` before hashing/flashing (e.g. `STOCKBOOT-AUDIT.md`,
`RECOVERYALT-AUDIT.md`, `STOCKHUNT-AUDIT.md` — verbatim lines in
Appendix A). No repo `*.md` hit records a `heimdall flash` of a `.lz4`
file succeeding or failing on device. The only heimdall-relevant hit is
`STOCK-READY.md:36`: "Whether heimdall handles `.lz4` directly:
UNKNOWN — not claimed here" (Appendix A).

## 2. Heimdall binary strings check (local binary read only)

- Binary: `/usr/bin/heimdall`, 108736 bytes (`HEIMHELP-AUDIT.md` §1:
  `v2.2.2`, same path/size). Readable.
- Method: python read of the binary bytes, case-insensitive search for
  `b'lz4'` (`data.lower().count(b"lz4")` with offsets enumerated,
  bounded: count + ≤5 printable contexts).
- Result: BINARY_LZ4_COUNT=0. No offsets, therefore no printable
  contexts to quote (≤5 allowed, 0 exist).

This is evidence about the shipped binary's byte content only. No
claim about internal runtime handling is made from string absence
alone (see §3).

## 3. Verdict reasoning

| Hypothesis | Local evidence needed | Present? |
|---|---|---|
| SUPPORTED | Help enumerating `.lz4`, a binary `lz4` string, a repo record of a successful `.lz4` heimdall flash, or a device test | None: help appendix 0, FLASHCMD 0, binary 0, no repo hit records a `.lz4` flash |
| UNSUPPORTED | Help stating plain-only / rejecting `.lz4`, an explicit binary refusal string, or a documented failed `.lz4` flash | None: help states only the generic flash form `[--<partition name> <filename> ...]` with no format restriction (`HEIMHELP-AUDIT.md` Appendix A; `FLASHCMD-AUDIT.md` §2) |
| UNKNOWN | Positive evidence absent both ways | Yes — exactly the local record |

Help absence does not prove unsupported. Precedent in this repo: the
literal `--BOOT` token is likewise absent from all help text (0 hits),
yet prior device flashes prove `BOOT` is the correct partition instance
— "Help-absence ≠ disproof; device success ≠ help enumeration"
(`FLASHCMD-AUDIT.md` §4). The same logic applies here in reverse: the
generic `<filename>` placeholder neither enumerates `.lz4` nor forbids
it, and 0 binary `lz4` bytes likewise neither proves a decompression
path exists nor proves none does. Only a device test could settle
runtime behaviour, and no device command was run in this lane.

Therefore: **UNKNOWN** (canonical verdict token at top).

## 4. Recovery implication spec

### UNKNOWN / UNSUPPORTED branch (this lane's verdict is UNKNOWN)

Stock AP restore route = Odin on Windows, words from `STOCKAP-AUDIT.md`
§3, verbatim, no invented steps: "in Odin on a Windows host, load each
package file into the slot matching its own filename prefix (BL file
to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file
to CSC slot), exact-variant files only, then use Odin's flash
control. Prefix-to-slot is the naming convention; no temporal slot
order is asserted."

The separate repo-proven heimdall pattern is boot-only after
extraction (`STOCKAP-AUDIT.md` §3: `heimdall flash --BOOT
out/stock-boot-DXB1.img` after extracting `boot.img` from the AP tar);
`APVERIFY-AUDIT.md` §6 records that extraction + lz4 decompress step
was NOT done there and is not claimed ready. Direct heimdall flashing
of `boot.img.lz4` is not specified or claimed under UNKNOWN.

### Hypothetical SUPPORTED branch (not this lane's verdict)

If a future lane's evidence supported `.lz4`, the heimdall route words
would still be gated on a device test: the generic syntax
`heimdall flash --<partition name> <filename>` (`FLASHCMD-AUDIT.md`
§2) with a `.lz4` filename instance, proven only by an actual device
flash. No claim is made here; this branch is spec only.

## 5. Harness

`scripts/test-lz4q.py` (stdlib only, local reads only):

- Default: asserts audit tokens (canonical verdict token exactly
  once, `boot.img.lz4`, `17972985`, Odin-words tokens), and
  recomputes live: HEIMHELP appendix `lz4` count, FLASHCMD whole-file
  count, and `/usr/bin/heimdall` binary `lz4` count, asserting the
  audit states the recomputed values (`HEIMHELP_APPENDIX_LZ4_OCC=0`,
  `FLASHCMD_LZ4_OCC=0`, `BINARY_LZ4_COUNT=0`). Internal seed check:
  flipping the verdict token in memory must be rejected.
- `--seed`: copies this audit to `tmp/phase-lz4q/LZ4-AUDIT-seed.md`,
  flips the canonical verdict token's value to the SUPPORTED word in
  the copy, validates the copy → FAIL rc1 expected; seed copy removed.
- `<path>`: validates an audit copy instead of the production audit.

Results are in `logs/phase-lz4q-*.log`.

## 6. Deliverables / cleanup

- `LZ4-AUDIT.md` — this file.
- `scripts/test-lz4q.py` — harness above.
- `logs/phase-lz4q-probe.log`, `logs/phase-lz4q-probe2.log`,
  `logs/phase-lz4q-harness.log`, `logs/phase-lz4q-seed.log`,
  `logs/phase-lz4q-appendixcheck.log`, `logs/phase-lz4q-postclean.log`.
- Scratch `tmp/phase-lz4q/` deleted at lane end, verified absent
  (postclean log).

## Appendix A — every top-level `*.md` hit context line (verbatim)

HEIMHELP appendix, FLASHCMD-AUDIT, and `acpi/` have 0 hits (nothing to
quote). Top-level hits, grouped by file with `file:line:` prefixes:

### `APVERIFY-AUDIT.md` — 20 occurrences, 18 hit lines

```text
APVERIFY-AUDIT.md:7: `boot.img.lz4`: YES, first tar entry, 17972985 bytes.
APVERIFY-AUDIT.md:12: BOOT_IMG_LZ4=boot.img.lz4:17972985
APVERIFY-AUDIT.md:81: | 1 | `boot.img.lz4` | 17972985 |
APVERIFY-AUDIT.md:82: | 2 | `recovery.img.lz4` | 31707720 |
APVERIFY-AUDIT.md:83: | 3 | `dtbo.img.lz4` | 870998 |
APVERIFY-AUDIT.md:84: | 4 | `userdata.img.lz4` | 1568179110 |
APVERIFY-AUDIT.md:85: | 5 | `persist.img.lz4` | 1651 |
APVERIFY-AUDIT.md:86: | 6 | `misc.bin.lz4` | 2530 |
APVERIFY-AUDIT.md:87: | 7 | `vbmeta.img.lz4` | 3339 |
APVERIFY-AUDIT.md:88: | 8 | `vbmeta_samsung.img.lz4` | 2588 |
APVERIFY-AUDIT.md:89: | 9 | `metadata.img.lz4` | 1287 |
APVERIFY-AUDIT.md:90: | 10 | `super.img.lz4` | 4963065115 |
APVERIFY-AUDIT.md:95: `boot.img.lz4` present? **YES, entry 1, 17972985 bytes**
APVERIFY-AUDIT.md:96: (`BOOT_IMG_LZ4=boot.img.lz4:17972985`). Note the recorded size is the
APVERIFY-AUDIT.md:97: .lz4 member size inside the tar; no decompressed boot size is claimed.
APVERIFY-AUDIT.md:142: - `boot.img` inside AP tar? Plain `boot.img`: NO. `boot.img.lz4`: YES
APVERIFY-AUDIT.md:146:   boot.img from the AP tar). That extraction + lz4 decompress step is
APVERIFY-AUDIT.md:158:   AP tar first-entry token (`boot.img.lz4:17972985`), audit tokens
```

### `CLEANUP-AUDIT.md` — 1 occurrences, 1 hit lines

```text
CLEANUP-AUDIT.md:56: | tmp/stockxbl/x/ (xbl.elf.lz4) | 2752506 |
```

### `FD10-REPORT.md` — 2 occurrences, 1 hit lines

```text
FD10-REPORT.md:19:   (`xbl.elf.lz4` → lz4 -d), sha256 abd42e71…
```

### `README.md` — 1 occurrences, 1 hit lines

```text
README.md:305:   `a8415df5…` MATCH; 21 `.lz4` partitions inventoried
```

### `RECOVERYALT-AUDIT.md` — 32 occurrences, 16 hit lines

```text
RECOVERYALT-AUDIT.md:67: BL tar members (context only, 21, all `.lz4`; full sizes in
RECOVERYALT-AUDIT.md:69: `abl.elf.lz4`, `xbl.elf.lz4`, `xbl_config.elf.lz4`, `tz.mbn.lz4`,
RECOVERYALT-AUDIT.md:70: `hyp.mbn.lz4`, `devcfg.mbn.lz4`, `aop.mbn.lz4`, `bksecapp.mbn.lz4`,
RECOVERYALT-AUDIT.md:71: `cmnlib.mbn.lz4`, `cmnlib64.mbn.lz4`, `keymaster64.mbn.lz4`,
RECOVERYALT-AUDIT.md:72: `qupv3fw.elf.lz4`, `sec.elf.lz4`, `apdp.mbn.lz4`, `msadp.mbn.lz4`,
RECOVERYALT-AUDIT.md:73: `storsec.mbn.lz4`, `vaultkeeper.mbn.lz4`, `NON-HLOS.bin.lz4`,
RECOVERYALT-AUDIT.md:74: `dspso.bin.lz4`, `uefi_sec.mbn.lz4`, `vbmeta.img.lz4`.
RECOVERYALT-AUDIT.md:75: Relevant versions/context: `abl.elf.lz4` 1194380 B, `xbl.elf.lz4` 2752506 B,
RECOVERYALT-AUDIT.md:76: `xbl_config.elf.lz4` 23169 B. No version strings are in member names.
RECOVERYALT-AUDIT.md:87:   inside tar, `boot.img` (commonly stored `boot.img.lz4` — decompress
RECOVERYALT-AUDIT.md:90: - `vbmeta.img.lz4` in AP: general Samsung packaging knowledge only,
RECOVERYALT-AUDIT.md:92:   Do not flash vbmeta under this spec. (BL tar `vbmeta.img.lz4`, 3339 B,
RECOVERYALT-AUDIT.md:101: 2. Unzip AP zip → inner `.tar.md5`. Extract tar → `boot.img.lz4`
RECOVERYALT-AUDIT.md:102:    (or `boot.img` if stored plain). Lz4-decompress to
RECOVERYALT-AUDIT.md:119:    Host must hold zip + inner tar + `boot.img.lz4` + decompressed
RECOVERYALT-AUDIT.md:200:    `boot.img.lz4` → decompress → header/sha verify → Heimdall `--BOOT` flash spec ready.
```

### `RESEARCH.md` — 3 occurrences, 2 hit lines

```text
RESEARCH.md:297: 21 partitions, all `.lz4`: abl, xbl, xbl_config, tz, hyp, devcfg, aop,
RESEARCH.md:301: `lz4 -dc xbl.elf.lz4` → 4,194,304 B ELF, sha256
```

### `STOCK-READY.md` — 2 occurrences, 1 hit lines

```text
STOCK-READY.md:36: Heimdall fact: no `--AP` token / AP slot; STOCKAP proven pattern is boot-only: `heimdall flash --BOOT out/stock-boot-DXB1.img`. AP tar itself is not heimdall-flashed. Boot in AP tar: previously pending APVERIFY — not claimed here; now verified `boot.img.lz4` (17972985 bytes) present, plain `boot.img` absent. Whether heimdall handles `.lz4` directly: UNKNOWN — not claimed here.
```

### `STOCKAP-AUDIT.md` — 1 occurrences, 1 hit lines

```text
STOCKAP-AUDIT.md:143:    inside the `.zip`. Inside that tar, `boot.img.lz4`/`boot.img` and
```

### `STOCKBOOT-AUDIT.md` — 25 occurrences, 24 hit lines

```text
STOCKBOOT-AUDIT.md:32: | `abl.elf.lz4` | 1194380 |
STOCKBOOT-AUDIT.md:33: | `xbl.elf.lz4` | 2752506 |
STOCKBOOT-AUDIT.md:34: | `xbl_config.elf.lz4` | 23169 |
STOCKBOOT-AUDIT.md:35: | `tz.mbn.lz4` | 829007 |
STOCKBOOT-AUDIT.md:36: | `hyp.mbn.lz4` | 235374 |
STOCKBOOT-AUDIT.md:37: | `devcfg.mbn.lz4` | 20979 |
STOCKBOOT-AUDIT.md:38: | `aop.mbn.lz4` | 107425 |
STOCKBOOT-AUDIT.md:39: | `bksecapp.mbn.lz4` | 52034 |
STOCKBOOT-AUDIT.md:40: | `cmnlib.mbn.lz4` | 300079 |
STOCKBOOT-AUDIT.md:41: | `cmnlib64.mbn.lz4` | 352759 |
STOCKBOOT-AUDIT.md:42: | `keymaster64.mbn.lz4` | 143483 |
STOCKBOOT-AUDIT.md:43: | `qupv3fw.elf.lz4` | 21261 |
STOCKBOOT-AUDIT.md:44: | `sec.elf.lz4` | 3539 |
STOCKBOOT-AUDIT.md:45: | `apdp.mbn.lz4` | 3262 |
STOCKBOOT-AUDIT.md:46: | `msadp.mbn.lz4` | 3262 |
STOCKBOOT-AUDIT.md:47: | `storsec.mbn.lz4` | 9518 |
STOCKBOOT-AUDIT.md:48: | `vaultkeeper.mbn.lz4` | 875695 |
STOCKBOOT-AUDIT.md:49: | `NON-HLOS.bin.lz4` | 41544433 |
STOCKBOOT-AUDIT.md:50: | `dspso.bin.lz4` | 16088910 |
STOCKBOOT-AUDIT.md:51: | `uefi_sec.mbn.lz4` | 71794 |
STOCKBOOT-AUDIT.md:52: | `vbmeta.img.lz4` | 3339 |
STOCKBOOT-AUDIT.md:78: `boot.img.lz4` — lz4-decompress before hashing/flashing; the hash that
STOCKBOOT-AUDIT.md:97: Once the AP tarball is on host, `boot.img` extracted (lz4-decompressed if
STOCKBOOT-AUDIT.md:110:    (decompress `boot.img.lz4` first if that is the stored form), record
```

### `STOCKHUNT-AUDIT.md` — 8 occurrences, 7 hit lines

```text
STOCKHUNT-AUDIT.md:15: Inside it: `...tar.md5` tar, inside that `boot.img` (commonly `boot.img.lz4`,
STOCKHUNT-AUDIT.md:16: lz4-decompress before flashing) and `recovery.img`.
STOCKHUNT-AUDIT.md:22:   (plus `boot.img.lz4` tag), excluding `.git`, `node_modules`,
STOCKHUNT-AUDIT.md:25: - Name hits: 266 = `boot.img` 217 + `AP_` 38 + `boot*.lz4` 6 + `A715F` 4 + `A715F,boot.img` 1
STOCKHUNT-AUDIT.md:47: - Member filter: `A715F`, `DXB1`, leading `AP_`, `boot.img`, `boot.img.lz4`.
STOCKHUNT-AUDIT.md:62:   dspso/uefi_sec/vbmeta — all `.lz4`. No `boot.img`, no `recovery.img`.
STOCKHUNT-AUDIT.md:134: (lz4-decompress if stored as `boot.img.lz4`), parse header, record sha,
```

### `STOCKREADY2-AUDIT.md` — 5 occurrences, 5 hit lines

```text
STOCKREADY2-AUDIT.md:22:    - Now: `boot.img.lz4` (17972985 bytes) present, plain `boot.img` absent.
STOCKREADY2-AUDIT.md:23:      Source: APVERIFY §3 — AP tar 12 entries, `boot.img.lz4` entry 1,
STOCKREADY2-AUDIT.md:25:    - `Whether heimdall handles .lz4 directly: UNKNOWN — not claimed here.`
STOCKREADY2-AUDIT.md:26:      No heimdall/Odin procedure invented; no claim heimdall handles `.lz4`.
STOCKREADY2-AUDIT.md:47:   (`logs/phase-stockready2-harness.log`). Tokens: `boot.img.lz4`,
```
