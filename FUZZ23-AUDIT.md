# FUZZ23-AUDIT — archive-traversal deep fuzz of scripts/extract-stock-drivers.py (pre-fix)

Caps compliance: Python stdlib only, `nice -n 10`, per-case timeout 2s,
fuzz loop wall_s=25.5 (≤45s), gen_plus_loop_wall_s=26.1. No
emulation/QEMU/build/network. Synthetic archives only, generated with
python `zipfile`/`tarfile`/`gzip` inside scratch `tmp/phase-fuzzfix23/`
(removed post-run). No real Downloads AP/BL zip extracted — none read
at all this lane. Extractor binary under test never wrote outside
scratch except by the defects below (all inside scratch case dirs).

## Target, hashes, contracts

- `scripts/extract-stock-drivers.py`, start sha256
  `c437d61a6c55d35d981f9087e33945dfe11641cb1eae6659f4673e691dc50916`
  (live, matches FUZZFIX3 pin). End sha256 (post-fix, FUZZFIX23-AUDIT)
  `dc738dd0d50464b4e453e72ede936020e479701bc0176d3ca2464d952bd520a4`.
- Actual job (read first): NOT a zip/tar extractor. It parses an
  `xbl.img`: scans for gzip magic `\x1f\x8b\x08`, decompresses, finds
  inner FV (`_FVH`, u64 length at +0x20), iterates FFS files
  (UI/PE32/DEPEX/raw sections), writes per matched driver
  `<out>/<directory>/<base>.efi|.depex|.inf` and raw files to
  `out.parent / rel` (verbatim pre-fix `target = out.parent / rel`,
  old :208; rel from hardcoded `RAWFILES`).
- Member filter + out-path join (pre-fix, quoted): output names never
  come from the archive. `if name in DRIVERS and kind == 0x07 and pe:
  found[name] = (g, pe, dep)` (old :178), then
  `d = out / directory; (d / f'{base}.efi').write_bytes(pe)` (old
  :189-191) where `(directory, base, inf_name)` is the hardcoded
  `DRIVERS[name]` tuple; raws match `fname == name` against hardcoded
  `RAWFILES` keys and write to `out.parent / rel`. No `zipfile`/
  `tarfile` import or use anywhere in the script.
- rc contract {0, 1}: 0 = all 42 drivers found (`extracted 42
  drivers, missing 0: none`); 1 = usage line / `FAIL: ...` /
  `no DXE firmware volume found in this image` / missing-drivers
  exit(1) after partial in-zone writes. No other rc legitimate.
- STOCKZIP1 context: AP tar 12 entries, BL tar 21 entries, members
  `.lz4` (`xbl.elf.lz4` etc.) — those containers are unpacked by
  other lanes/Odin; this extractor consumes the already-unpacked
  `xbl.img` inner FV. Zip/tar fuzz below therefore feeds those
  containers AS the image argument (bytes scan) plus, for the real
  format, FV/FFS-level member lies inside a synthetic gzip FV.
- FUZZ3 groups revisited: image-open (old :166 read_bytes),
  out-mkdir (old :171), innerfv-unpack (old :119 struct.error,
  fixed FUZZFIX3). FUZZFIX3 extract baseline subset: synthetic FV
  65544B (`_FVH`@0x28, length@0x20, header_len 56, ext 0) carrying
  all 42 drivers + 3 raw files, gzip-wrapped — baseline rc0
  `extracted 42 drivers, missing 0: none` (FUZZ3 §2, FUZZFIX3 :15,:64).
  This lane's valid control is that same 65544B construction.

## Method / oracle

Deterministic RNG seed 20261235 (`random.Random(20261235)`), 154
cases: zip/tar traversal+symlink+hardlink+pax+embed-valid (28),
FV collisions/deep/count (15), bombs/size-lies (8), truncated/CRC/
encrypted-flag (12), empty/garbage (9), FV structured lies (18),
RNG mutations of valid image (36), CLI/env (28). Valid control
replaces every 25th case (indices 0,25,50,75,100,125,150): rc0 +
all 42 `.efi`/`.depex`/`.inf` contents + 3 raws verified byte-exact.

Oracle per case (≤2s): rc ∈ {0,1}; no `Traceback`; sentinel trees
(case dir outside allowed out zone + `scratch/_sentinel/` + scratch
root shallow listing) hashed before/after — any change = CRITICAL
`traversal`; input image hash unchanged; refuse cases (no-FV/cap/
unsafe) must leave allowed zone listing unchanged (`refuse_write`);
expansion must be capped (policy found: none, see bomb group).

## Results (pre-fix, logs/phase-fuzzfix23-run-prefix.log)

- cases=154 violations=58 (52 cases with ≥1 kind; kinds overlap)
- kinds: `refuse_write=49 traceback=4 traversal=4 input_modified=1`
- rc_dist pre-fix {'0': 52, '1': 102}; VERDICT VIOLATIONS-FOUND

### Member-name traversal: NONE by construction

Zip traversal names (`../evil.txt`, `../../evil`, `/abs/evil.txt`,
`..\\evil.txt`, `a/../../evil`, `C:\\evil`, `//evil`, deep
60-level), tar absolute/`../`/backslash names, tar symlink/hardlink
members, pax `path: ../evil`, zip symlink members, encrypted-flag
and CRC-patched zips: all rc1 `no DXE firmware volume found` (or
rc0 when a stored member contained a valid gzip FV — cases
zip-embed-*, tar-embed-trav, zip-deep-embed, encflag-embed — in
which case extraction went only to hardcoded dict paths; zero
evil files created, sentinel clean). FV UI names `../ScmDxe`,
`ScmDxe/../evil`, `/ScmDxe`, deep `x/x/.../ScmDxe`: ignored (exact
`name in DRIVERS` match fails), valid set still rc0. Member counts
10000 (zip tiny members; FV pad entries; FV evil entries): clean
rc within 2s. Duplicate member collisions: zip dup names both
orders rc0 safe; FV dup `ScmDxe` last-wins for drivers, first-wins
for raws (pre-fix semantics, in-zone only, not a violation).

Minimized member tables:

- case001 zip stored: `[('../../evil', b'PWNED'), ('ok.txt', b'ok')]`
  → rc1 no-DXE (only empty out dir created; refuse_write group).
- case010 zip stored: `[('../evil', VALID_IMAGE), ('note.txt', b'hi')]`
  → rc0, 42 drivers to `out/<dir>/...`, no `case010/evil` file.
- case018 tar: `[SYMTYPE 'link'->'../../outside', REG 'link/evil'=b'PWNED']`
  → rc1 no-DXE. Tar parser never invoked by extractor.
- case031 FV: valid 42 + extra FFS UI `'../ScmDxe'` PE `EVILPE`
  → rc0, extra ignored.

### G1 refuse-write-before-parse (49 entries)

Old order: `out.mkdir(parents=True, exist_ok=True)` (:171) BEFORE
`fv = inner_fv(image)` (:175). Every no-FV garbage/empty/truncated-
noFV/length-lie/zip/tar-as-image case created the empty out dir
(and `cli-out-emptystr-valid` wrote drivers into cwd,
`cli-out-eq-image-parent` wrote into the image's own dir): rc1 but
allowed-zone listing changed. 43 refuse-only + overlaps with
G2 (4), G3 (1), G4 (1) + case129/132 refuse-only = 49 entries.
Zero-found FV cases (fv-count-evil, fv-empty-entries, fv-ext-60000)
also created out with no writes at all.

### G2 symlink traversal in out tree (4 traversal, CRITICAL)

Pre-planted symlinks inside out are followed by
`d.mkdir(exist_ok=True)` / `write_bytes` with no containment check:

- case144 `out/TzDxe -> case144/sentinel_dir`, valid image → rc0,
  writes `sentinel_dir/ScmDxe.efi/.depex`, `ScmDxeLA.inf`,
  `TzDxe.*` outside out.
- case145 `out/AdcDxe/AdcDxe.efi -> case145/sentinel.txt`
  (content `SENTINEL`) → rc0, sentinel overwritten with PE bytes.
- case146 `case146/RawFiles -> _sentinel/rawtarget` → rc0, 3 raw
  files written into sentinel rawtarget (out.parent zone escape).
- case147 `RawFiles/SecParti.cfg -> _sentinel/outside.txt` → rc0,
  sentinel file overwritten.

Note: `out` itself being a symlink (case148) or out path via a
symlinked parent (case137) is caller-intended destination — rc0,
not counted.

### G3 write-path tracebacks (4)

Uncaught `d.mkdir`/`write_bytes`/`write_text` (old :190-196, :209):

- case140 driver dir `out/TzDxe` is a regular file → FileExistsError
  traceback (also refuse_write: earlier sorted drivers written).
- case141 leaf `out/AdcDxe/AdcDxe.efi` is a directory →
  IsADirectoryError traceback.
- case142 out dir chmod 0555 → PermissionError traceback at mkdir.
- case143 driver dir `out/AdcDxe` chmod 0555 → PermissionError
  traceback at write.

### G4 input modified (1)

case133 image placed at `out/TzDxe/ScmDxe.efi` (valid FV bytes) →
rc0 overwrites the input file itself, contradicting docstring
"Read only: the input image is never modified" (old :13).
`cli-out-eq-image` (out == image path) was clean rc1 (mkdir on
existing file, FUZZFIX3-wrapped) — equality safe, containment not.

### G5 decompression bomb: no cap policy found (0 counted entries)

Old :114 `zlib.decompressobj(31).decompress(image[i:])` — no
`max_length`, per candidate and cumulative. Evidence:
case040 `b'PB' + gzip(100MB zeros, level1)` → rc1 clean but probe
(logs/phase-fuzzfix23-bomb-prefix.log) child_maxrss_KiB=219428,
dur 0.48s (full 100MB expansion allocated). Case041 FV+100MB zeros
→ rc0 after full expansion. Case043 120× gzip(3MB zeros)
candidates → rc1 after re-expanding every candidate (360MB
logical). Declared-size lie zip (central file_size patched to
500000000): ignored (no zip parser) rc1. CRC-corrupt gzip trailer:
zlib raises → candidate discarded rc1 (clean). Truncated gzip:
partial decompress tolerated, FV-length check fails closed rc1.

Non-violations of note: FV length lies (0, 0x10000, 0xFFFFFFFF),
`_FVH` at 0x10/0x28-short payloads, header_len/ext lies, FFS/
section size lies, odd-UTF16 UI, embedded-zero UI, kind≠0x07,
missing PE, subset FV — all rc∈{0,1} no traceback (FUZZFIX3
bounds hold); 36 RNG mutations clean; existing-out sentinel file
preserved on valid rc0 (#138) and garbage rc1 (#139); out-is-file /
parent-is-file clean rc1 (FUZZFIX3 tokens preserved).

## Limits

Fuzzer/adversary model is per-task: zip/tar containers fed as image
bytes (extractor has no such parser — by-construction proof plus
empirical embeds), FV/FFS member lies in the real format, CLI/out
forms, pre-planted symlinks/permissions in out. Symlink races
(TOCTOU between check and write) out of scope. Gzip candidate scan
is `image.find(magic)` — a valid FV stream buried after >64MiB of
junk candidates now fails closed post-fix (cap), stated in
FUZZFIX23. Real xbl.img absent in tree; synthetic 65544B FV per
FUZZ3/FUZZFIX3 method used throughout (PE payloads are stubs).

Deliverables: this audit, FUZZFIX23-AUDIT.md,
`logs/phase-fuzzfix23-run-prefix.log`,
`logs/phase-fuzzfix23-bomb-prefix.log`.
