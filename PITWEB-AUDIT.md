# PITWEB-AUDIT — heimdall print-pit format from upstream source (host-only)

## Verdict: upstream format FOUND — parser FAIL proven, minimal fix applied, PASS

Real `heimdall print-pit` format was UNKNOWN locally per `PITPARSE-AUDIT.md`
and `PITPARSE2-AUDIT.md` (6 synthetic variants), and no field format is
stated in v2.2.2 help per `HEIMHELP-AUDIT.md`. Upstream source resolves it:
`print-pit` delegates to `Interface::PrintPit`, which prints, per entry,
`Partition Block Size/Offset:` and `Partition Block Count:` **before**
`Partition Name:`. On a synthetic sample built strictly from that quoted
template (label `UPSTREAM-TEMPLATE` below), the old parser returned the
*next* entry's block count (`65536`, RECOVERY) instead of BOOT's `32768`
— proven mismatch (`logs/phase-pitweb-prefix.log`). Minimal fix to
`scripts/pit-parse.py` only (entry-header boundary + obsolete-field
guard, §3); BOOT_0 decoy rejection and exit-2 contract kept. Post-fix the
upstream-template sample parses BOOT `32768`, and the existing harness
passes 37/37 (`logs/phase-pitweb-postfix.log`,
`logs/phase-pitweb-pitparse.log`). No device commands, no builds, no
binary downloads — source text via web only.

## 1. Web queries + upstream quotes

Query (websearch): `heimdall print-pit output format`. Top hit:
`Heimdall/heimdall/source/PrintPitAction.cpp at master ·
Benjamin-Dobell/Heimdall`
(https://github.com/Benjamin-Dobell/Heimdall/blob/master/heimdall/source/PrintPitAction.cpp).

Fetches (source text only, 3 total):

1. `https://raw.githubusercontent.com/Benjamin-Dobell/Heimdall/master/heimdall/source/PrintPitAction.cpp`
   — both branches delegate to the printer:
   `Interface::PrintPit(pitData);` (file branch and device branch).
2. `https://raw.githubusercontent.com/Benjamin-Dobell/Heimdall/master/heimdall/source/Interface.cpp`
   — contains `Interface::PrintPit` with the format strings below.
3. `https://raw.githubusercontent.com/Benjamin-Dobell/Heimdall/v2.2.2/heimdall/source/Interface.cpp`
   — **404**: no `v2.2.2` tag exists in Benjamin-Dobell/Heimdall (its
   master `Interface.cpp` carries `version = "v1.4.2"`; local v2.2.2 per
   `HEIMHELP-AUDIT.md` is a downstream fork). Quotes below are therefore
   upstream **master**, not proven byte-identical to the fork binary —
   stated as the limit of this evidence.

Verbatim format-string lines from `heimdall/source/Interface.cpp`,
`void Interface::PrintPit(const PitData *pitData)` (Benjamin-Dobell/Heimdall
master, URL in fetch 2 above):

```cpp
Interface::Print("Entry Count: %d\n", pitData->GetEntryCount());
Interface::Print("Unknown 1: %d\n", pitData->GetUnknown1());
Interface::Print("Unknown 2: %d\n", pitData->GetUnknown2());
Interface::Print("Unknown 3: %d\n", pitData->GetUnknown3());
Interface::Print("Unknown 4: %d\n", pitData->GetUnknown4());
Interface::Print("Unknown 5: %d\n", pitData->GetUnknown5());
Interface::Print("Unknown 6: %d\n", pitData->GetUnknown6());
Interface::Print("Unknown 7: %d\n", pitData->GetUnknown7());
Interface::Print("Unknown 8: %d\n", pitData->GetUnknown8());
Interface::Print("\n\n--- Entry #%d ---\n", i);
Interface::Print("Binary Type: %d (", entry->GetBinaryType());
Interface::Print("Device Type: %d (", entry->GetDeviceType());
Interface::Print("Identifier: %d\n", entry->GetIdentifier());
Interface::Print("Attributes: %d (", entry->GetAttributes());
Interface::Print("Update Attributes: %d", entry->GetUpdateAttributes());
Interface::Print("Partition Block Size/Offset: %d\n", entry->GetBlockSizeOrOffset());
Interface::Print("Partition Block Count: %d\n", entry->GetBlockCount());
Interface::Print("File Offset (Obsolete): %d\n", entry->GetFileOffset());
Interface::Print("File Size (Obsolete): %d\n", entry->GetFileSize());
Interface::Print("Partition Name: %s\n", entry->GetPartitionName());
Interface::Print("Flash Filename: %s\n", entry->GetFlashFilename());
Interface::Print("FOTA Filename: %s\n", entry->GetFotaFilename());
```

## 2. Format spec (exact line template `print-pit` emits)

```
Entry Count: <d>
Unknown 1: <d>
Unknown 2: <d>
Unknown 3: <d>
Unknown 4: <d>
Unknown 5: <d>
Unknown 6: <d>
Unknown 7: <d>
Unknown 8: <d>
<blank>
<blank>
--- Entry #<i> ---
Binary Type: <d> (<AP|CP|Unknown>)
Device Type: <d> (<OneNAND|File/FAT|MMC|All (?)|Unknown>)
Identifier: <d>
Attributes: <d> (<STL /Read/Write|Read-Only>)
Update Attributes: <d>[ (<FOTA[, Secure]|Secure>) ]
Partition Block Size/Offset: <d>
Partition Block Count: <d>
File Offset (Obsolete): <d>
File Size (Obsolete): <d>
Partition Name: <name>
Flash Filename: <name>
FOTA Filename: <name>
```
(repeated per entry, no trailing entry separator beyond the final `\n`)

Load-bearing order facts vs the local tolerant parser: (a) block
size/count lines **precede** `Partition Name:` in the same entry;
(b) entry headers are dashed — `--- Entry #<i> ---`; (c) fixed
`File Offset (Obsolete):` / `File Size (Obsolete):` lines sit between
`Partition Block Count:` and `Partition Name:`.

## 3. UPSTREAM-TEMPLATE sample + parser outcome

Synthetic sample built strictly from §2 (label `UPSTREAM-TEMPLATE`;
all numbers invented, never device data; BOOT size token `32768`,
decoys BOOTLOADER `8192` / RECOVERY-next-entry `65536`). Fixture lives
in the harness; BOOT entry verbatim:

```
--- Entry #1 ---
Binary Type: 0 (AP)
Device Type: 2 (MMC)
Identifier: 1
Attributes: 1 (Read/Write)
Update Attributes: 0
Partition Block Size/Offset: 512
Partition Block Count: 32768
File Offset (Obsolete): 0
File Size (Obsolete): 0
Partition Name: BOOT
Flash Filename: boot.img
FOTA Filename: 
```

Run: `nice -n 10 python3 scripts/pit-parse.py <fixture>` via subprocess.

- **Pre-fix (FAIL):** parser sha256
  `7d40fdb3fdbf4d4db5e28c12c8045a280b1a3b3f6ca9ccba086ea51eedc518f3`
  printed `BOOT raw_token=65536 parsed_int=65536` with
  `BOOT size_line: Partition Block Count: 65536` — i.e. RECOVERY's
  count, crossed over the `--- Entry #2 ---` boundary
  (`logs/phase-pitweb-prefix.log`). Root cause: `ENTRY_RE.match`
  anchored at `\s*entry…` never matches the dashed header, so
  `forward_size` (and `backward_labelled`) did not stop at entry
  boundaries for real upstream output. Latent companion defect:
  once the boundary holds, the backward scan from `Partition Name:`
  meets `File Size (Obsolete):` first, and `labelled_int`'s bare
  `size` word match would return that obsolete value instead of
  `Partition Block Count:`.
- **Minimal fix (only `scripts/pit-parse.py` edited):**
  1. `ENTRY_RE` → `(?i)^[\s\-]*entry\s*#\d+\b` (matches `--- Entry #N ---`).
  2. `labelled_int` returns `None` for any line containing `obsolete`
     (upstream `File Offset/Size (Obsolete)` is never the size).
  No other rule touched: BOOT_0/BOOTLOADER exact-token rejection,
  `Block Size:` exclusion, exit 2 `BOOT-SIZE-NOT-FOUND` all unchanged.
- **Post-fix (PASS):** parser sha256
  `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`
  printed `BOOT raw_token=32768 parsed_int=32768`,
  `BOOT line: Partition Name: BOOT`,
  `BOOT size_line: Partition Block Count: 32768`, rc0
  (`logs/phase-pitweb-postfix.log`).
- **Regression:** `nice -n 10 python3 scripts/test-pitparse.py` →
  PASS rc0, 37/37, including multi-decoy, negative/live/missing rc2
  (`logs/phase-pitweb-pitparse.log`).

Mismatch verdict: **PROVEN mismatch, fixed.** The parser's pass-1
backward-count path was designed for count-before-name dumps but its
entry boundary never recognised upstream dashed headers, so real
format output would have yielded the next partition's size.

## 4. Harness (`scripts/test-pitweb.py`, stdlib subprocess)

- Default: writes the `UPSTREAM-TEMPLATE` fixture (3 entries: BOOTLOADER
  decoy, BOOT, RECOVERY) into `tmp/phase-pitweb/`, runs
  `scripts/pit-parse.py` on it, asserts rc0, `raw_token=32768`,
  `parsed_int=32768`, verbatim `Partition Name: BOOT` +
  `Partition Block Count: 32768` lines, decoy/next-entry values absent,
  no traceback, and audit tokens (quoted format tokens
  `Partition Block Count: %d`, `Partition Name: %s`,
  `--- Entry #%d ---`, `Partition Block Size/Offset: %d`,
  `UPSTREAM-TEMPLATE`, `Interface::PrintPit`). Scratch self-cleans
  every exit.
- Seed `--seed`: renames the fixture's `Partition Name: BOOT` →
  `Partition Name: BOOT_0` in harness tmp → exact-token match fails →
  parser rc2 → found-asserts FAIL → harness exit 1 (expected).
- Results: default PASS rc0 (`logs/phase-pitweb-harness.log`), seed
  FAIL rc1 expected (`logs/phase-pitweb-seed.log`), plus post-cleanup
  reruns with scratch absent before the run
  (`logs/phase-pitweb-harness-postclean.log`,
  `logs/phase-pitweb-seed-postclean.log`).

## 5. Deliverables / cleanup

- Deliverables: this audit (`PITWEB-AUDIT.md`),
  `scripts/test-pitweb.py`, `logs/phase-pitweb-*.log`, and the proven
  minimal fix in `scripts/pit-parse.py`. No other files added.
- Scratch `tmp/phase-pitweb/` deleted, verified absent in
  `logs/phase-pitweb-cleanup.log`. Pre-existing
  `tmp/phase-flash-pit.txt` untouched.
