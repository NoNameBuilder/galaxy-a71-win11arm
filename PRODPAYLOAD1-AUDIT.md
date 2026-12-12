# PRODPAYLOAD1-AUDIT — real payload copy in make-production-image.py

Lane PRODPAYLOAD1. LIGHT only, no emulation/QEMU, no builds, no real ISO
(synthetic ISO files in scratch only). Python stdlib only, `nice -n 10`,
≤60 s/run, streaming copies (1 MiB chunks; test payloads 5–6 MiB).
Scratch only `tmp/phase-prodimg-payload/`, removed at lane end (verified
absent). Prior lane PUSH341 abandoned per redirect: no commit, no push
made by this session (HEAD still `b3659f83b404a10d5e95f233d6d9a82e2ff3f22a`
at lane start; its poll logs/scratch deleted).

## Start/end sha (concurrent-lane rule)

- `scripts/make-production-image.py` at lane start: sha256
  `560573a6c1a3d1563ef1a20b464afd08d51f5e8c57fc6c1183c8f7ffb85f0140`
  (11241 B) — HEAD blob `35874ee4…` (11091 B) plus FUZZFIX8's uncommitted
  `_Parser` clean-rc1 change (7 insertions, 1 deletion). Read in full
  before editing; that `_Parser` change is preserved verbatim in the diff.
- At end (after this lane's edits, re-checked before harness): sha256
  `edd8c0ea1639acb01c67588a120d763cbd40ff40b3e9194e9b9222bcdaf475c5`
  (14719 B, git diff vs HEAD 91 insertions / 20 deletions incl. FUZZFIX8).

## Design (what --execute now does)

Sources read: `PRODIMG1-AUDIT.md` §3–§4 (GPT+layout real, payload was the
documented-but-not-implemented step) and `TEST-GUIDE.md` Step 3 (production
builder gated on user ISO; layout ESP + Windows + pe + userdata).

- GPT/layout unchanged: ESP 1048576 sectors, pe 1638332 sectors, userdata
  remainder ≥2048 sectors, 34 front + 34 tail sectors, make-gpt.py
  primitives reused. Windows partition default capacity unchanged:
  `ceil(ISO/512)` sectors. New optional `--windows-bytes N` sets the
  Windows partition capacity explicitly (`ceil(N/512)` sectors).
- Window rule: `window = min(ISO size, Windows capacity)`. If the ISO is
  larger than the Windows capacity the tool REFUSES rc1 in preflight
  ("exceeds Windows partition capacity … refusing, never a truncated
  copy") — so on every successful execute, window = whole ISO file. The
  copy is bounded by the window; a short read raises a build failure and
  the partial image is removed (existing cleanup path).
- Copy: seek-write at the Windows partition offset only, streaming
  1 MiB chunks from the ISO, `flush` + `os.fsync`, then sha256
  slice-verify: expected = sha256(source window + zero pad to capacity),
  actual = sha256(windows slice read back via a separate rb handle);
  mismatch → FAIL rc1, partial image removed, `slice-verify=OK` printed
  only on pass.
- ESP: placeholder marker sector kept, exact prior bytes
  (`A71PRODIMG1 PLACEHOLDER partition=ESP …`) at ESP start. No FAT32
  formatting and no EFI files are written.
- pe: left zeroed — no marker, no contents. Interface: contents are
  pushed separately afterwards into the pe slice only via
  `scripts/push-winpe-contents.py` (the documented follow-up from
  PRODIMG1 §4 / TEST-GUIDE Step 2); this tool never writes the pe slice.
- userdata: zeroed, no marker.
- Dry-run unchanged: plan only (now incl. `PLAN payload window_bytes=…`),
  writes nothing.
- Refusals (all clean rc1, nothing written): ISO == out (existing),
  ISO size > Windows capacity (new), out exists without `--force`
  (existing), plus all PRODIMG1 preflights. `--allow-small-iso` (new,
  default off) bypasses only the >500MiB ISO floor for synthetic/test
  ISOs; without it a 5 MiB ISO is still refused rc1 (harness-checked).

## Tests (actual)

Manual runs (synthetic deterministic ISO 5242880 B, sha256
`853c1abd3775ea8662bf8da68de3bb2499e3805154c6b3c25a6e996cb8e465d5`,
`logs/phase-prodimg-payload-mkiso.log`):

- No flag: floor refusal rc1, no output (`…-floor.log`).
- Dry-run with `--allow-small-iso`: rc0, plan printed
  (minimum_total_bytes=1382023168 for the 5 MiB ISO), nothing written
  (`…-dryrun.log`).
- Execute `--size-bytes 1382023168`: rc0 in 2.8 s, sparse output
  (`PAYLOAD … window_bytes=5242880 capacity_bytes=5242880 sha256=853c1abd… slice-verify=OK`;
  whole-image OUT sha `602aeec3…` differs per run — uuid4 GPT GUIDs),
  `logs/phase-prodimg-payload-execute.log`.

Harness `scripts/test-prodimg-payload.py` (live, scratch
`tmp/phase-prodimg-payload/test/`, self-cleaning): floor refusal, dry-run
plan-only + sentinel-unchanged, execute rc0/PAYLOAD line/size, independent
GPT re-parse (header+entries CRC, name/first/last == plan), windows slice
sha256 == ISO sha256, sentinels outside the windows slice (ESP marker
present, pe slice sha == sha256 of 838825984 zero bytes, userdata slice
zeroed, PMBR sig), out-exists-no-force rc1 unchanged, oversize ISO
(6291456 B vs `--windows-bytes 5242880`) rc1 with out absent and sentinel
untouched, ISO==out rc1 unchanged, audit tokens (incl. script sha256).
Seed: `--seed` flips the script-sha token in a tmp copy of this audit →
FAIL rc1 (`logs/phase-prodimg-payload-seed.log`). Pass:
`logs/phase-prodimg-payload-pass.log`; post-cleanup rerun PASS:
`logs/phase-prodimg-payload-rerun.log`.

## Limits (exact boundary)

raw ISO bytes copy only: the Windows partition receives the raw bytes of
the ISO file (whole ISO when it fits, which is the only successful case),
not an extracted/applied Windows installation. Still out of scope and
NOT done: FAT32 formatting of ESP / copying `EFI/Microsoft` (bootmgfw.efi,
BCD), NTFS formatting of Windows, `install.wim`/`install.esd` extraction
or apply (wimlib host step), pe contents (separate
`scripts/push-winpe-contents.py` slice push; pe stays zeroed until then).
The execute output is therefore a correctly-partitioned image with a raw
ISO payload in the Windows slice and a placeholder ESP marker — not a
bootable production Windows image by itself. Window is defined by the
preflight stat size; an ISO mutated mid-copy fails short-copy/mismatch
cleanly rather than copying unbounded.

## Deliverables (this lane)

- `scripts/make-production-image.py` (modified; FUZZFIX8 `_Parser` kept)
- `scripts/test-prodimg-payload.py`
- `PRODPAYLOAD1-AUDIT.md` (this file)
- `logs/phase-prodimg-payload-*.log`

Caps: LIGHT only, no emulation/QEMU, no builds/compiles, no real ISO;
harness `nice -n 10`, ≤60 s.
