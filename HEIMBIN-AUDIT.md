# HEIMBIN-AUDIT — local `/usr/bin/heimdall` v2.2.2 print-pit format strings (binary read-only)

## Verdict: MATCHES-MASTER — load-bearing per-entry templates present verbatim; header differs (see §4)

Local binary `/usr/bin/heimdall` (v2.2.2 per `HEIMHELP-AUDIT.md`), read
as bytes only (Python, `nice -n 10`, ≤60s; binary never executed — no
`--help`, no `print-pit`, no device commands), contains the master
per-entry format literals from `PITWEB-AUDIT.md` verbatim:
`--- Entry #%d ---`, `Partition Block Count: %d` before
`Partition Name: %s` with the `(Obsolete)` lines between them, and
`Partition Block Size/Offset: %d` present elsewhere in the file.
`HEIM22-AUDIT.md` verdict `UNREACHABLE-2.2.2` (no v2.2.2 source ref
upstream; tags `v1.4.2`…`v1.1.1` only) is thus superseded for the
per-entry templates by direct binary evidence. The PIT header section
differs from master (`Unknown 1: %d`…`Unknown 8: %d` absent; §4) —
irrelevant to `scripts/pit-parse.py` (§5). Parser NOT edited this lane
(spec only). `.rodata` ordering caveat in §3: file-offset order is
inference about runtime print order, not proof.

## 1. Binary identity

- Path: `/usr/bin/heimdall`
- Size: `108736` bytes (<10MB, ≪50MB abort cap; no STOP)
- sha256: `f343252891dd34e0d22591d60aa111815d30b007b13ca80a8602e6f823cd0699`
- sha256 prefix (harness token): `f343252891dd`
- Method: Python `pathlib` read of the file bytes, `hashlib.sha256`;
  printable runs = maximal `[\x20-\x7e]{4,}` (len≥4, ASCII 0x20–0x7E).
  Total runs extracted: 1224. Logs: `logs/phase-heimbin-extract.log`,
  `logs/phase-heimbin-cluster.log`, `logs/phase-heimbin-census2.log`.
- Note on trailing newlines: bytes `0x0A` (`\n`) and `0x00` are outside
  0x20–0x7E, so runs end before the format-string `\n`. Raw-byte checks
  confirm e.g. `Partition Block Count: %d\n` count=1 and the entry
  string's raw surroundings `\n\x00\n\n` before / `\n\x00` after
  `--- Entry #%d ---` (i.e. the C literal `"\n\n--- Entry #%d ---\n"`
  of master, cluster log).

## 2. Hits — runs containing `Partition`, `Entry #`, or `Block Count` (case-sensitive)

8 hit runs. No run was truncated at the 200-char display cap (longest
hit run 178 chars); full runs verbatim:

| # | Offset (dec) | Offset (hex) | Run verbatim |
|---|---|---|---|
| 0 | 83494 | 0x14626 | `--- Entry #%d ---` |
| 1 | 83698 | 0x146f2 | `Partition Block Count: %d` |
| 2 | 83779 | 0x14743 | `Partition Name: %s` |
| 3 | 89458 | 0x15d72 | `Description: Flashes one or more firmware files to your phone. Partition names` |
| 4 | 90256 | 0x16090 | `std::vector<_Tp, _Alloc>::reference std::vector<_Tp, _Alloc>::back() [with _Tp = PartitionFile; _Alloc = std::allocator<PartitionFile>; reference = PartitionFile&]` |
| 5 | 90864 | 0x162f0 | `Partition "%s" does not exist in the specified PIT.` |
| 6 | 90920 | 0x16328 | `std::vector<_Tp, _Alloc>::reference std::vector<_Tp, _Alloc>::back() [with _Tp = PartitionFlashInfo; _Alloc = std::allocator<PartitionFlashInfo>; reference = PartitionFlashInfo&]` |
| 7 | 92272 | 0x16870 | `Partition Block Size/Offset: %d` |

Hits 0,1,2,7 are print-pit templates. Hits 3–6 are not print-pit
output fields: 3 is flash help text (matches `HEIMHELP-AUDIT.md`),
4 and 6 are C++ template-symbol strings containing `PartitionFile` /
`PartitionFlashInfo`, 5 is a PIT-lookup error message.

`%` tokens in the same run as a needle: hits 0 (`%d`), 1 (`%d`),
2 (`%s`), 5 (`%s`), 7 (`%d`). Percent-runs in the same cluster
(±128 bytes of a hit, cluster log): `Entry Count: %d` (83409, 0x145d1),
`Unknown string: %s` (83426), `CPU/bootloader tag: %s` (83446),
`Logic unit count: %d` (83470), `Binary Type: %d (` (83513),
`Device Type: %d (` (83548), `Identifier: %d` (83599),
`Attributes: %d (` (83615), `Update Attributes: %d` (83658),
`File Offset (Obsolete): %d` (83725), `File Size (Obsolete): %d`
(83753), `Flash Filename: %s` (83799), `FOTA Filename: %s` (83819) —
all present verbatim as master per-entry literals (except the four
header lines, §4).

### Census (raw byte occurrences)

| Token | Count | First offset (dec / hex) |
|---|---|---|
| `Partition Name` | 1 | 83779 / 0x14743 |
| `Partition Block Count` | 1 | 83698 / 0x146f2 |
| `Entry #` | 1 | 83498 / 0x1462a (inside `--- Entry #%d ---` at 83494) |
| `--- Entry #` | 1 | 83494 / 0x14626 |
| `Block Count` | 1 | 83708 / 0x146fc |
| `Partition Block Count: %d` | 1 | 83698 / 0x146f2 |
| `Partition Name: %s` | 1 | 83779 / 0x14743 |
| `--- Entry #%d ---` | 1 | 83494 / 0x14626 |
| `Partition` (all) | 11 | 83698 / 0x146f2 (rest: inside hits 2–7 runs §2) |

## 3. Order analysis + `.rodata` caveat

Contiguous print-pit cluster in file order (offsets dec):
`--- PIT Header ---` 83389, `Entry Count: %d` 83409, `Unknown string: %s`
83426, `CPU/bootloader tag: %s` 83446, `Logic unit count: %d` 83470,
`--- Entry #%d ---` 83494, `Binary Type: %d (` 83513, `Unknown` 83537,
`Device Type: %d (` 83548, `OneNAND`/`File/FAT`/`All (?)` 83566–83587,
`Identifier: %d` 83599, `Attributes: %d (` 83615, `Update Attributes: %d`
83658, `FOTA, Secure`/`FOTA` 83680/83693, `Partition Block Count: %d`
83698, `File Offset (Obsolete): %d` 83725, `File Size (Obsolete): %d`
83753, `Partition Name: %s` 83779, `Flash Filename: %s` 83799,
`FOTA Filename: %s` 83819 (full dump: `logs/phase-heimbin-cluster.log`).

- Load-bearing comparison: `Partition Block Count:` run offset
  (83698, 0x146f2) < `Partition Name:` run offset (83779, 0x14743) —
  true, with `(Obsolete)` runs (83725, 83753) between them, exactly
  the master order. Entry header (83494) precedes both.
- Exception: `Partition Block Size/Offset: %d` (92272, 0x16870) is NOT
  in this cluster's file order — it sits isolated after libusb licence
  text, far from 83698 where master order would place it (before
  Block Count). Its literal is present verbatim; its runtime position
  relative to Block Count is not determined by this evidence.
- **Caveat (inference labelled):** strings order in `.rodata` ≠ proven
  runtime order. Compiler/linker string placement, merging, and
  section concatenation from multiple objects can reorder literals
  (as the 92272 anomaly demonstrates). File-offset order within one
  contiguous cluster is suggestive of source order, and Block Count
  < Name within the cluster matches master, but runtime print order
  is NOT proven without execution or disassembly — both out of scope
  for this lane (caps: no execution, binary read only).

## 4. Header difference vs master (quoted)

Master header (`PITWEB-AUDIT.md` §1): `Entry Count: %d`, then
`Unknown 1: %d` … `Unknown 8: %d`. Binary v2.2.2 cluster instead:
`--- PIT Header ---` (83389, 0x145bd), `Unknown string: %s` (83426),
`CPU/bootloader tag: %s` (83446), `Logic unit count: %d` (83470).
Raw census: `Unknown 1:`…`Unknown 8:` count=0 each;
`Unknown string: %s`, `CPU/bootloader tag: %s`, `Logic unit count: %d`,
`--- PIT Header ---` count=1 each (`logs/phase-heimbin-census2.log`).
So the whole print-pit output is not byte-identical to master; the
per-entry templates (§2/§3) are. Verdict `MATCHES-MASTER` is scoped
to those load-bearing per-entry templates named in this lane's
inputs; the header portion DIFFERS as quoted here.

## 5. Implication for `scripts/pit-parse.py` (spec only, NO edit)

- Current master-fix rules match the binary's per-entry literals:
  dashed `ENTRY_RE` (`^[\s\-]*entry\s*#\d+\b`) matches a runtime
  `--- Entry #<i> ---` line; `labelled_int`'s `obsolete` guard matches
  `File Offset (Obsolete): %d` / `File Size (Obsolete): %d` sitting
  between Block Count and Name; backward scan from `Partition Name:`
  reaches `Partition Block Count: %d` in the same entry.
- Header difference is harmless to the parser: it never reads
  `Unknown *` lines, and `--- PIT Header ---` does not match
  `ENTRY_RE` (no `entry #<digits>`), so no false entry boundary.
- `Partition Block Size/Offset: %d` at 92272: presence proven, runtime
  position unproven (§3 caveat). Parser already excludes Block Size
  lines in `labelled_int`, so either runtime position is harmless.
- No parser edit warranted or made. Remaining unproven step (future
  lane, spec only): one real `print-pit --file` sample run through the
  current parser to confirm runtime order (§3 caveat) end-to-end.

## 6. Harness (`scripts/test-heimbin.py`, stdlib)

- Default: asserts audit tokens — sha256 prefix `f343252891dd` (and
  full sha256), size `108736`, verdict `MATCHES-MASTER`, master
  literals `--- Entry #%d ---`, `Partition Block Count: %d`,
  `Partition Name: %s`, `Partition Block Size/Offset: %d`,
  hit offsets `83698`/`83779`, census counts, header-difference
  literals (`--- PIT Header ---`, `Unknown string: %s`), and parser
  tokens (`[\s\-]*entry`, `obsolete`). Scratch: `tmp/phase-heimbin/`,
  self-cleaned every exit.
- Seed `--seed`: copies this audit into `tmp/phase-heimbin/`, flips
  sha256 prefix `f343252891dd` → `f343252891de` in the copy, runs the
  token asserts against the copy → FAIL rc1 expected.
- Results: default PASS rc0 (`logs/phase-heimbin-harness.log`), seed
  FAIL rc1 expected (`logs/phase-heimbin-seed.log`), plus post-cleanup
  reruns (`logs/phase-heimbin-harness-postclean.log`,
  `logs/phase-heimbin-seed-postclean.log`).

## 7. Deliverables / cleanup

- Deliverables: this audit (`HEIMBIN-AUDIT.md`),
  `scripts/test-heimbin.py`, `logs/phase-heimbin-*.log`.
  `scripts/pit-parse.py` NOT edited.
- Scratch `tmp/phase-heimbin/` deleted, verified absent in
  `logs/phase-heimbin-cleanup.log`.
