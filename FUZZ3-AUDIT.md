# FUZZ3-AUDIT — Python-only mutational fuzz pass 3 on stage-drivers.py + extract-stock-drivers.py (report only, no fixes)

Caps compliance: Python stdlib fuzzer only, host scripts via subprocess under
`nice -n 10`, per-case timeout 2s, fuzz_cases_wall_s=32.6, total_wall_s=38.3
(cases + minimization, limit 45s). No QEMU, Wine, unicorn, AFL, syzkaller,
emulator, build, or compile anywhere. Fuzzer subprocesses ran only the two
target scripts (stage-drivers.py itself spawns git/patch internally, as
documented in its own method). Scratch only `tmp/phase-fuzz3/`, removed
post-run (harness asserts absent). No git ops by the fuzzer. No target files
modified; real `vendor/` tree read-only (seed copies into scratch).

## Targets, contracts, seeds

1. `scripts/stage-drivers.py [OUT] [--out DIR] [--src DIR] [--manifest PATH]
   [--dsdt PATH] [--extra-patch PATH ...]` and `--verify` mode. Observed rc
   contract {0 OK/VERIFY PASS, 1 FAIL/SystemExit or verify mismatch, 2
   argparse}. Method: scratch copy only — seed `src` is a pure-Python
   reverse-derived pristine subset of the real tree: the 13 patch-target INFs
   copied from `vendor/drivers/` (real manifest `out/driver-manifest.json`
   shows all 13 already patched there, so the post-patch tree cannot be the
   staging seed directly), each patch's hunks reversed in decoded UTF-16LE
   text and re-encoded UTF-16LE+BOM with CRLF to match patch context.
   Seed bytes=1060162 (≤10MB cap). No vendor file written. Baseline
   (not counted): `--src <scratch>/src --dsdt acpi/extra-audio.dsl` rc=0,
   13 INFs staged, 13 patched, all 6 patches applied via git apply;
   `--verify` baseline rc=0 `VERIFY PASS: 13 INFs`. DSDT seed =
   `acpi/extra-audio.dsl` (2249B, smallest DSL with Device/HID shapes);
   verify seed manifest = baseline staging manifest (25378B).
   Allocation: verify_manifest 30, verify_inf 10, stage_inf 20, stage_dsdt
   15, stage_extra 10, stage_cli 15.
2. `scripts/extract-stock-drivers.py <xbl.img> <outdir>` — reads nested FV
   (gzip(outer) -> inner `_FVH` FV -> FFS files), writes `<base>.efi/.depex`
   + generated INF per matched driver and RawFiles beside outdir. Observed
   rc contract {0 all 42 found, 1 usage/no-FV/missing-drivers SystemExit}.
   Seed: no real `xbl.img` exists in this tree
   (`artifacts/android/partitions/full-20261202/xbl.img` absent), so seed is
   built in scratch purely from the target's own format/driver tables
   (imported `DRIVERS`/`RAWFILES` constants): synthetic FV 65544B
   (`_FVH` at 0x28, length at 0x20, header_len 56, ext 0) carrying all 42
   drivers (UI+PE32+DEPEX sections, kind 0x07) + 3 raw-file FFS entries,
   gzip-wrapped in a 1833B image. Baseline rc=0 `extracted 42 drivers,
   missing 0`. Allocation: image_gz 35, fv_structured 35, garbage 15,
   bad_path 15.

## Method / oracle

Deterministic RNG seed 20261214 (`random.Random(20261214)`). Mutation kinds:
bitflip, byteflip, truncate, insert, insert_token, zero_span, length_lie
(digit-run lies incl. 4301–4800-digit runs on text/JSON; u16/u64 field lies
on FV header), manifest type lies (top-level/infs/entry shape), dsdt_hrv_huge
curated (4301-digit `_HRV`), FV structured lies (length/ext/header_len/
signature-move/file-size lies, re-gzipped), curated bad CLI/path values.
One component mutated per case, rest pristine seed. Oracle per case:
terminates ≤2s, rc in contract, no `Traceback` in stderr, stdout+stderr
≤ cap and produced files ≤ cap. Caps checked every case:
stage_cap_bytes=4194304 ext_cap_bytes=1048576 stdout_cap_bytes=1000000.
No hang (max dur stage 0.622s, extract 0.293s), no oversize, no badrc:
all 55 violations are why=traceback.

## Results

- stage_cases=100 extract_cases=100 total_cases=200
- violations_stage=43 violations_extract=12 violations_total=55
- rc_dist_stage: rc=0x28, rc=1x69, rc=2x3. rc_dist_extract: rc=0x6, rc=1x94.
- distinct_signatures=17 distinct_root_causes=11
- VERDICT VIOLATIONS-FOUND

Violations verbatim (stderr_head is first stderr line; full sig in run log):

- case stage#004 kind=insert rc=1 why=traceback sig=<frozen codecs>:325|UnicodeDecodeError stderr_head='Traceback (most recent call last):'
- case stage#006 kind=manifest_huge_int rc=1 why=traceback sig=decoder.py:361|ValueError stderr_head='Traceback (most recent call last):'
- case stage#010 kind=manifest_huge_int rc=1 why=traceback sig=decoder.py:361|ValueError stderr_head='Traceback (most recent call last):'
- case stage#013 kind=manifest_type_lie rc=1 why=traceback sig=stage-drivers.py:615|AttributeError stderr_head='Traceback (most recent call last):'
- case stage#016 kind=manifest_type_lie rc=1 why=traceback sig=stage-drivers.py:615|AttributeError stderr_head='Traceback (most recent call last):'
- case stage#018 kind=insert rc=1 why=traceback sig=stage-drivers.py:119|UnicodeDecodeError stderr_head='Traceback (most recent call last):'
- case stage#022 kind=insert_token rc=1 why=traceback sig=stage-drivers.py:119|UnicodeDecodeError stderr_head='Traceback (most recent call last):'
- case stage#028 kind=zero_span rc=1 why=traceback sig=decoder.py:363|json.decoder.JSONDecodeError stderr_head='Traceback (most recent call last):'
- case stage#029 kind=manifest_type_lie rc=1 why=traceback sig=stage-drivers.py:615|AttributeError stderr_head='Traceback (most recent call last):'
- case stage#030 kind=manifest_huge_int rc=1 why=traceback sig=decoder.py:361|ValueError stderr_head='Traceback (most recent call last):'
- case stage#031 kind=manifest_huge_int rc=1 why=traceback sig=decoder.py:361|ValueError stderr_head='Traceback (most recent call last):'
- case stage#033 kind=insert_token rc=1 why=traceback sig=stage-drivers.py:119|UnicodeDecodeError stderr_head='Traceback (most recent call last):'
- case stage#035 kind=dsdt_hrv_huge rc=1 why=traceback sig=stage-drivers.py:275|ValueError stderr_head='Traceback (most recent call last):'
- case stage#037 kind=manifest_huge_int rc=1 why=traceback sig=decoder.py:361|ValueError stderr_head='Traceback (most recent call last):'
- case stage#040 kind=byteflip rc=1 why=traceback sig=<frozen codecs>:325|UnicodeDecodeError stderr_head='Traceback (most recent call last):'
- case stage#043 kind=dsdt_hrv_huge rc=1 why=traceback sig=stage-drivers.py:275|ValueError stderr_head='Traceback (most recent call last):'
- case stage#045 kind=insert_token rc=1 why=traceback sig=stage-drivers.py:119|UnicodeDecodeError stderr_head='Traceback (most recent call last):'
- case stage#046 kind=manifest_type_lie rc=1 why=traceback sig=stage-drivers.py:636|KeyError stderr_head='Traceback (most recent call last):'
- case stage#048 kind=dsdt_hrv_huge rc=1 why=traceback sig=stage-drivers.py:275|ValueError stderr_head='Traceback (most recent call last):'
- case stage#050 kind=dsdt_hrv_huge rc=1 why=traceback sig=stage-drivers.py:275|ValueError stderr_head='Traceback (most recent call last):'
- case stage#052 kind=insert_token rc=1 why=traceback sig=stage-drivers.py:119|UnicodeDecodeError stderr_head='Traceback (most recent call last):'
- case stage#053 kind=cli6 rc=1 why=traceback sig=__init__.py:771|IsADirectoryError stderr_head='Traceback (most recent call last):'
- case stage#055 kind=manifest_type_lie rc=1 why=traceback sig=stage-drivers.py:615|TypeError stderr_head='Traceback (most recent call last):'
- case stage#056 kind=dsdt_hrv_huge rc=1 why=traceback sig=stage-drivers.py:275|ValueError stderr_head='Traceback (most recent call last):'
- case stage#057 kind=manifest_type_lie rc=1 why=traceback sig=stage-drivers.py:615|TypeError stderr_head='Traceback (most recent call last):'
- case stage#059 kind=insert rc=1 why=traceback sig=<frozen codecs>:325|UnicodeDecodeError stderr_head='Traceback (most recent call last):'
- case stage#061 kind=insert_token rc=1 why=traceback sig=stage-drivers.py:119|UnicodeDecodeError stderr_head='Traceback (most recent call last):'
- case stage#062 kind=cli7 rc=1 why=traceback sig=__init__.py:771|IsADirectoryError stderr_head='Traceback (most recent call last):'
- case stage#066 kind=insert_token rc=1 why=traceback sig=stage-drivers.py:119|UnicodeDecodeError stderr_head='Traceback (most recent call last):'
- case stage#067 kind=cli8 rc=1 why=traceback sig=__init__.py:1011|FileExistsError stderr_head='Traceback (most recent call last):'
- case stage#068 kind=manifest_type_lie rc=1 why=traceback sig=stage-drivers.py:615|AttributeError stderr_head='Traceback (most recent call last):'
- case stage#069 kind=truncate rc=1 why=traceback sig=decoder.py:361|json.decoder.JSONDecodeError stderr_head='Traceback (most recent call last):'
- case stage#074 kind=manifest_huge_int rc=1 why=traceback sig=decoder.py:361|ValueError stderr_head='Traceback (most recent call last):'
- case stage#077 kind=manifest_type_lie rc=1 why=traceback sig=stage-drivers.py:615|TypeError stderr_head='Traceback (most recent call last):'
- case stage#080 kind=cli12 rc=1 why=traceback sig=shutil.py:778|NotADirectoryError stderr_head='Traceback (most recent call last):'
- case stage#081 kind=dsdt_hrv_huge rc=1 why=traceback sig=stage-drivers.py:275|ValueError stderr_head='Traceback (most recent call last):'
- case stage#084 kind=byteflip rc=1 why=traceback sig=<frozen codecs>:325|UnicodeDecodeError stderr_head='Traceback (most recent call last):'
- case stage#085 kind=manifest_huge_int rc=1 why=traceback sig=decoder.py:361|ValueError stderr_head='Traceback (most recent call last):'
- case stage#086 kind=manifest_huge_int rc=1 why=traceback sig=decoder.py:361|ValueError stderr_head='Traceback (most recent call last):'
- case stage#089 kind=manifest_type_lie rc=1 why=traceback sig=stage-drivers.py:615|TypeError stderr_head='Traceback (most recent call last):'
- case stage#094 kind=byteflip rc=1 why=traceback sig=<frozen codecs>:325|UnicodeDecodeError stderr_head='Traceback (most recent call last):'
- case stage#097 kind=manifest_huge_int rc=1 why=traceback sig=decoder.py:361|ValueError stderr_head='Traceback (most recent call last):'
- case stage#100 kind=insert_token rc=1 why=traceback sig=decoder.py:361|json.decoder.JSONDecodeError stderr_head='Traceback (most recent call last):'
- case extract#009 kind=badpath3 rc=1 why=traceback sig=__init__.py:1011|NotADirectoryError stderr_head='Traceback (most recent call last):'
- case extract#025 kind=badpath1 rc=1 why=traceback sig=__init__.py:771|IsADirectoryError stderr_head='Traceback (most recent call last):'
- case extract#026 kind=badpath2 rc=1 why=traceback sig=__init__.py:1011|FileExistsError stderr_head='Traceback (most recent call last):'
- case extract#042 kind=badpath0 rc=1 why=traceback sig=__init__.py:771|FileNotFoundError stderr_head='Traceback (most recent call last):'
- case extract#045 kind=badpath3 rc=1 why=traceback sig=__init__.py:1011|NotADirectoryError stderr_head='Traceback (most recent call last):'
- case extract#054 kind=badpath0 rc=1 why=traceback sig=__init__.py:771|FileNotFoundError stderr_head='Traceback (most recent call last):'
- case extract#063 kind=badpath3 rc=1 why=traceback sig=__init__.py:1011|NotADirectoryError stderr_head='Traceback (most recent call last):'
- case extract#078 kind=badpath0 rc=1 why=traceback sig=__init__.py:771|FileNotFoundError stderr_head='Traceback (most recent call last):'
- case extract#086 kind=badpath2 rc=1 why=traceback sig=__init__.py:1011|FileExistsError stderr_head='Traceback (most recent call last):'
- case extract#090 kind=badpath0 rc=1 why=traceback sig=__init__.py:771|FileNotFoundError stderr_head='Traceback (most recent call last):'
- case extract#096 kind=byteflip rc=1 why=traceback sig=extract-stock-drivers.py:119|struct.error stderr_head='Traceback (most recent call last):'
- case extract#100 kind=fv_sig_move rc=1 why=traceback sig=extract-stock-drivers.py:119|struct.error stderr_head='Traceback (most recent call last):'

Root causes (count; representative signature -> target call site). Signature
last frames in stdlib (pathlib/codecs/json/shutil) map to the target line
that invoked them:

- verify-manifest-parse (17): uncaught `json.loads(read_text)` at
  `scripts/stage-drivers.py:614` in `cmd_verify`. Raises
  UnicodeDecodeError on invalid-UTF-8 byte mutations (<frozen codecs>:325),
  JSONDecodeError on truncated/bitflipped JSON (decoder.py:361/363), and
  ValueError "Exceeds the limit (4300 digits)" on 4301-digit size lies
  (decoder.py:361|ValueError, 9 cases).
- verify-manifest-shape (9): unvalidated manifest structure at
  `scripts/stage-drivers.py:615` (`manifest.get("infs", [])` dict-comp on
  `e["path"]`) — AttributeError on non-dict manifest (4), TypeError on
  string/dict infs iteration (4); sibling `scripts/stage-drivers.py:636`
  KeyError `entries[rel]["sha256_after"]` when entry lacks the key (1).
- stage-inf-decode (7): strict UTF-16 decode at
  `scripts/stage-drivers.py:119` (`raw.decode("utf-16")` in `decode_inf`,
  called from `apply_patch:182`) — UnicodeDecodeError on odd-length/
  inserted-byte INF mutations in the src tree.
- stage-dsdt-hrv-int (6): `int(m.group(1), 0)` at
  `scripts/stage-drivers.py:275` in `resolve_hrv` on a 4301-digit `_HRV`
  value — ValueError int-digit-limit (all 6 kind=dsdt_hrv_huge).
- stage-dsdt-dir-read (1, cli6): `path.read_text` at
  `scripts/stage-drivers.py:286` in `parse_dsdt` with `--dsdt` a directory
  — IsADirectoryError (pathlib __init__.py:771).
- stage-manifest-dir-write (1, cli7): `manifest_path.write_text` at
  `scripts/stage-drivers.py:592` with `--manifest` a directory —
  IsADirectoryError (pathlib __init__.py:771).
- stage-manifest-parent-mkdir (1, cli8): `manifest_path.parent.mkdir` at
  `scripts/stage-drivers.py:591` with a regular-file parent —
  FileExistsError (pathlib __init__.py:1011).
- stage-out-rmtree-file (1, cli12): `shutil.rmtree(out)` at
  `scripts/stage-drivers.py:457` in `fresh_tree` with `--out` an existing
  regular file inside tmp/ — NotADirectoryError (shutil.py:778).
- ext-image-open (5): `image_path.read_bytes()` at
  `scripts/extract-stock-drivers.py:160` — FileNotFoundError missing image
  (4, badpath0) / IsADirectoryError image is a directory (1, badpath1).
- ext-out-mkdir (5): `out.mkdir(parents=True, exist_ok=True)` at
  `scripts/extract-stock-drivers.py:162` — FileExistsError when outdir is
  an existing file (2, badpath2) / NotADirectoryError when outdir's parent
  is a file (3, badpath3).
- ext-innerfv-unpack (2): `struct.unpack_from('<Q', out, base + 0x20)` at
  `scripts/extract-stock-drivers.py:119` in `inner_fv`, executed before the
  `base >= 0` check on line 120 — struct.error when `_FVH` sits within the
  first 0x28 bytes of a short decompressed payload (garbage#096 byteflip,
  fv#100 fv_sig_move).

Non-violations of note: verify_inf 10/10 clean rc=1 (hash mismatch / missing
INF / extra INF all VERIFY FAIL without traceback); stage_extra 10/10 clean
(mutated pil-ext patch -> patch FAIL rc=1 SystemExit, or still-applies
rc=0); generic DSDT mutations 9/9 rc=0 (only the curated 4301-digit _HRV
trips); image_gz 35/35 clean rc=1 `no DXE firmware volume found` (gzip
integrity rejects compressed-stream mutations); fv_structured mostly clean
rc=1 missing-drivers (header_len/file-size/length lies fail closed; drawn
ext lies landed in-bounds); extract wrong-argc clean rc=1 doc line;
stage_cli argparse variants clean rc=2, missing--dsdt/empty--src clean
rc=1, missing extra-patch clean rc=0 PENDING skip.

## Minimization

First case per root-cause group, snapshot-restored mutated input, ≤2 evals
per group including verify (limit 10; see `logs/phase-fuzz3-minimize.log`
for per-try lines). File hex = mutated input bytes (role in FUZZ3 run log);
CLI hex = space-joined argv after the script name.

- MINIMIZED extract#009 root=ext-out-mkdir kind=badpath3 bytes=142
MINIMIZED_HEX extract#009 2f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a332f657874726163742f78626c2e696d67202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a332f657874726163742f626c6f636b65722d66696c652f737562
- MINIMIZED extract#025 root=ext-image-open kind=badpath1 bytes=126
MINIMIZED_HEX extract#025 2f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a332f65787472616374202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a332f657874726163742f636173652d6f7574
- MINIMIZED extract#096 root=ext-innerfv-unpack kind=byteflip bytes=24
MINIMIZED_HEX extract#096 1f8b08000000000002038b770bf30000ea02db5204000000
- MINIMIZED stage#004 root=verify-manifest-parse kind=insert bytes=1
MINIMIZED_HEX stage#004 ff
- MINIMIZED stage#013 root=verify-manifest-shape kind=manifest_type_lie bytes=2
MINIMIZED_HEX stage#013 5b5d
- MINIMIZED stage#018 root=stage-inf-decode kind=insert bytes=3
MINIMIZED_HEX stage#018 fffe3b
- MINIMIZED stage#035 root=stage-dsdt-hrv-int kind=dsdt_hrv_huge bytes=4357
MINIMIZED_HEX stage#035 44657669636520285453543029207b204e616d6520285f4849442c202251434f4d393939392229204e616d6520285f4852562c20393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393939393929207d0a
- MINIMIZED stage#053 root=stage-dsdt-dir-read kind=cli6 bytes=289
MINIMIZED_HEX stage#053 2d2d737263202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a332f73746167652f737263202d2d6f7574202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a332f73746167652f636173652d6f7574202d2d6d616e6966657374202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a332f73746167652f636173652d6d616e69666573742e6a736f6e202d2d64736474202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a332f7374616765
- MINIMIZED stage#062 root=stage-manifest-dir-write kind=cli7 bytes=282
MINIMIZED_HEX stage#062 2d2d737263202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a332f73746167652f737263202d2d6f7574202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a332f73746167652f636173652d6f7574202d2d6d616e6966657374202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a332f73746167652f6d616e69666573742d646972202d2d64736474202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f616370692f65787472612d617564696f2e64736c
- MINIMIZED stage#067 root=stage-manifest-parent-mkdir kind=cli8 bytes=291
MINIMIZED_HEX stage#067 2d2d737263202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a332f73746167652f737263202d2d6f7574202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a332f73746167652f636173652d6f7574202d2d6d616e6966657374202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a332f73746167652f626c6f636b65722d66696c652f6d616e2e6a736f6e202d2d64736474202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f616370692f65787472612d617564696f2e64736c
- MINIMIZED stage#080 root=stage-out-rmtree-file kind=cli12 bytes=296
MINIMIZED_HEX stage#080 2d2d737263202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a332f73746167652f737263202d2d6f7574202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a332f73746167652f6f75742d66696c652d626c6f636b6572202d2d6d616e6966657374202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f746d702f70686173652d66757a7a332f73746167652f636173652d6d616e69666573742e6a736f6e202d2d64736474202f686f6d652f7369676e616c73732f67616c6178792d6137312d77696e313161726d2f616370692f65787472612d617564696f2e64736c

Minimized shapes: stage#004 `ff` = 1-byte invalid-UTF-8 manifest;
stage#013 `5b5d` = `[]`; stage#018 `fffe3b` = UTF-16LE BOM + lone byte;
stage#035 = lone `Device (TST0)` block with `_HID "QCOM9999"` + 4301-digit
`_HRV`; extract#096 = 24B gzip of bare `_FVH` payload.

## Limits

Stage seed is reverse-derived, not the cloned pristine tree (absent in this
workspace; acquisition would need network clone, out of scope): vendor
post-patch INFs with patch hunks reversed in pure Python. Code paths
exercised are the same (decode -> git apply -> re-encode -> manifest ->
checklist) and baseline rc=0 with all 13 INFs patched. Extract seed is
synthetic (no real xbl.img in tree): FV/FFS layout follows the target's own
parser constants, PE32 payloads are 16B stubs — parser paths exercised are
inner_fv/files/sections + write-out, not real driver contents. Compressed-
stream mutations mostly die at gzip integrity (no-FV exit), so FV-internal
coverage comes from the structured/regzipped group. fv_ext_lie values drawn
this seed landed in-bounds (clean missing), so the `files()` ext-unpack
struct.error sibling (line 130, seen by code reading) was not triggered
this pass. 17 (target,last-frame|exc) signatures grouped into 11 root
causes by call site; minimization is representative-per-group (FUZZ1/FUZZ2
precedent), not per case. CLI minimized argv hexes carry absolute scratch
paths by construction. No coverage feedback, no grammar beyond the
JSON/DSLD/FV specials above.

## Deliverables

`FUZZ3-AUDIT.md` (this file), `scripts/test-fuzz3.py`,
`logs/phase-fuzz3-run.log`, `logs/phase-fuzz3-minimize.log`,
`logs/phase-fuzz3-harness.log` (seed rc1 + post-cleanup PASS appended).
Harness tokens: `stage_cases=100 extract_cases=100 total_cases=200`,
`violations_stage=43 violations_extract=12 violations_total=55`,
`VERDICT VIOLATIONS-FOUND`.
